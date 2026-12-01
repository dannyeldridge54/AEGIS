"""THE SIEVE - problem packs (SIEVE_MASTER_PLAN section 4; test T8). Any big set of problems: categorize everything, race the solvers
cheapest-first per category, keep for each item the best (score first, then simplicity), resumable, never backward.
A pack module (sieve/packs/<name>.py) defines:
  items(opts) -> iterable of (item_id, item)        features(item) -> dict (str values = categorical, numbers = numeric)
  SOLVERS = [(name, cost, fn(item) -> solution | None)]   score(item, sol) -> float (lower is better)   complexity(sol) -> float
  valid(item, sol) -> bool                           write(best, path) -> path (optional)            truth(item_id) -> answer (optional, for tests)
Unknown files: generic_features(path) sniffs size / kind / character statistics so anything can be categorized before an adapter exists."""
import os, sys, json, time, sqlite3, hashlib, importlib, math
from collections import defaultdict
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
STORE = os.path.join(HERE, 'cloud_runs', 'packs')

def generic_features(path):
    b = open(path, 'rb').read(65536); n = os.path.getsize(path); kind = 'binary'
    if b[:4] in (b'\x89PNG', b'GIF8') or b[:3] == b'\xff\xd8\xff': kind = 'image'
    else:
        try:
            s = b.decode('utf-8'); st = s.lstrip()[:1]
            kind = 'json' if st in '{[' else ('csv' if s.count(',') > s.count('\n') > 0 else 'text')
        except UnicodeDecodeError: pass
    arr = np.frombuffer(b, dtype=np.uint8) if b else np.zeros(1, np.uint8)
    return dict(kind=kind, size_log2=round(math.log2(max(n, 1)), 1), lines=b.count(b'\n'), byte_entropy=round(float(-sum(p*math.log2(p) for p in np.bincount(arr, minlength=256)/len(arr) if p > 0)), 2),
                digits=round(sum(c in b'0123456789' for c in b)/max(len(b), 1), 3))

def _db(name):
    os.makedirs(STORE, exist_ok=True); c = sqlite3.connect(os.path.join(STORE, f'{name}.sqlite')); c.execute('PRAGMA journal_mode=WAL')
    c.execute('CREATE TABLE IF NOT EXISTS best (item TEXT PRIMARY KEY, category TEXT, solver TEXT, score REAL, complexity REAL, solution TEXT, ts REAL, h TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS feat (item TEXT PRIMARY KEY, h TEXT, features TEXT)'); return c

def categorize(feats, max_k=50, seed=0):
    """exact signature of the categorical features, then k-means on the numeric ones inside each bucket (k by a BIC-like elbow)"""
    buckets = defaultdict(list)
    for iid, f in feats.items(): buckets[tuple(sorted((k, v) for k, v in f.items() if isinstance(v, str)))].append(iid)
    cats = {}
    for sig, ids in buckets.items():
        keys = sorted({k for i in ids for k, v in feats[i].items() if not isinstance(v, str)})
        name = '|'.join(f'{k}={v}' for k, v in sig) or 'all'
        if not keys or len(ids) < 8: cats.update({i: name for i in ids}); continue
        X = np.array([[float(feats[i].get(k, 0.0)) for k in keys] for i in ids]); X = (X - X.mean(0))/(X.std(0) + 1e-12)
        best = (None, None); rng = np.random.default_rng(seed)
        for k in range(1, min(max_k, len(ids)//4) + 1):
            C = X[rng.choice(len(ids), k, replace=False)]
            for _ in range(25):
                lab = np.argmin(((X[:, None, :] - C[None])**2).sum(-1), 1); C = np.array([X[lab == j].mean(0) if np.any(lab == j) else C[j] for j in range(k)])
            sse = float(((X - C[lab])**2).sum()); bic = len(ids)*math.log(sse/len(ids) + 1e-12) + k*X.shape[1]*math.log(len(ids))
            if best[0] is None or bic < best[0] - 1e-9: best = (bic, lab)
            else: break
        for i, l in zip(ids, best[1]): cats[i] = f'{name}#{l}'
    return cats

def solve(pack, sample=64, top=2, limit=None, opts=None, log=print):
    """the whole pipeline; returns the category report and totals"""
    P = importlib.import_module(f'sieve.packs.{pack}'); db = _db(pack); t0 = time.time(); opts = opts or {}
    items = dict(P.items(opts)) if limit is None else dict(list(P.items(opts))[:limit])
    feats = {}; cached = {r[0]: (r[1], r[2]) for r in db.execute('SELECT item, h, features FROM feat')}; H = {}
    for iid, it in items.items():
        h = hashlib.sha1(json.dumps(it, sort_keys=True, default=str).encode()).hexdigest(); H[iid] = h
        if iid in cached and cached[iid][0] == h: feats[iid] = json.loads(cached[iid][1])
        else: feats[iid] = P.features(it); db.execute('INSERT OR REPLACE INTO feat VALUES (?,?,?)', (iid, h, json.dumps(feats[iid])))
    db.commit(); cats = categorize(feats); bycat = defaultdict(list)
    for i, c in cats.items(): bycat[c].append(i)
    old = {r[0]: (r[1], r[2]) for r in db.execute('SELECT item, score, complexity, h FROM best') if r[0] in H and r[3] == H[r[0]]}   # a changed item voids its old best
    report = {}; improved = 0
    for c, ids in sorted(bycat.items(), key=lambda x: -len(x[1])):
        smp = ids[:sample]; race = []
        for name, cost, fn in sorted(P.SOLVERS, key=lambda s: s[1]):
            ok, sc, cx = 0, [], []
            for i in smp:
                s = fn(items[i])
                if s is not None and P.valid(items[i], s): ok += 1; sc.append(P.score(items[i], s)); cx.append(P.complexity(s))
            if ok: race.append((-(ok/len(smp)), float(np.mean(sc)), float(np.mean(cx)), name))
        race.sort(); chosen = [r[3] for r in race[:top]]
        for i in ids:
            best = None
            for name, cost, fn in P.SOLVERS:
                if name not in chosen: continue
                s = fn(items[i])
                if s is None or not P.valid(items[i], s): continue
                key = (P.score(items[i], s), P.complexity(s))
                if best is None or key < best[0]: best = (key, name, s)
            if best is None:   # the category's winners missed this item: fall back through every other solver, cheapest first
                for name, cost, fn in sorted(P.SOLVERS, key=lambda s_: s_[1]):
                    if name in chosen: continue
                    s = fn(items[i])
                    if s is None or not P.valid(items[i], s): continue
                    key = (P.score(items[i], s), P.complexity(s))
                    if best is None or key < best[0]: best = (key, name, s)
            if best is None: continue
            (sc, cx), name, s = best; o = old.get(i)
            if o is None or (sc, cx) < (o[0], o[1]):   # never backward
                db.execute('INSERT OR REPLACE INTO best VALUES (?,?,?,?,?,?,?,?)', (i, c, name, sc, cx, json.dumps(s, default=str), time.time(), H[i])); improved += 1
        db.commit()
        report[c] = dict(items=len(ids), solvers_ranked=[dict(solver=r[3], solved_fraction=-r[0], mean_score=r[1], mean_complexity=r[2]) for r in race], chosen=chosen)
    rows = [r for r in db.execute('SELECT item, category, solver, score, complexity, h FROM best') if r[0] in H and r[5] == H[r[0]]]
    tot = dict(items=len(items), solved=len(rows), total_score=float(sum(r[3] for r in rows)), mean_complexity=float(np.mean([r[4] for r in rows])) if rows else None,
               improved_this_run=improved, categories=len(bycat), seconds=round(time.time() - t0, 2))
    out = dict(pack=pack, totals=tot, categories=report)
    if hasattr(P, 'truth'):
        best = {r[0]: json.loads(s) for r in [(x[0],) for x in rows] for s in [db.execute('SELECT solution FROM best WHERE item=?', (r[0],)).fetchone()[0]]}
        hit = sum(1 for i, s in best.items() if P.truth(i, items[i], s)); out['truth'] = dict(recovered=hit, of=len(items), fraction=hit/max(len(items), 1))
    if hasattr(P, 'write'): out['submission'] = P.write({r[0]: r for r in rows}, os.path.join(STORE, f'{pack}_submission'))
    json.dump(out, open(os.path.join(STORE, f'{pack}_report.json'), 'w'), indent=1, default=str); return out
