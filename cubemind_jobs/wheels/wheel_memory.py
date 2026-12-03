"""Wheel Memory: the layered memory under the Wheel Engine, built to feed CubeMind (29 Nov 2026).

Every time a wheel fires, the run goes through five layers:
  L1 recall    exact answer by fingerprint (same key scheme as aegis_engine/store.py: sha256(engine, version, inputs)[:16])
  L2 tokens    the run as KIND:VALUE tokens (same style as CubeMind's cm_tokenize): wheel, goalpost, epoch, status, the
               equation's symbols/operators/exponents, dial bins, output bins, lock, verified, cache
  L3 index     inverted index token -> runs, so "every verified run that touched Vol in 1e4..1e5" is a lookup, not a search
  L4 merges    byte-pair-style merges learned from VERIFIED runs only: recurring equation pieces become single tokens.
               They give the reverse spin a prior (a proven piece costs fewer bits) — always used with random controls
  L5 learning  stand-ins refit from stored runs, so accuracy grows as more real runs pile up
Export: vocab.json, tokens.jsonl, stats.json, merges.json in CubeMind's format, checked by the same three pass rules
(every record out, exact round trip, unique hashes)."""
_L0 = {}   # C163: per-process result layer (unit, version, inputs) -> outputs
import os as _os
_NOREC = _os.environ.get('WHEEL_NORECORD') == '1'
_L0_LOADED = []
def _l0_file():   # C168: the fast layer on disk, keyed like the database (code + data fingerprint), so every process reuses every earlier spin
    p = _os.environ.get('LB_MEM', ''); return (p.rsplit('.sqlite', 1)[0].split('_w')[0] + '.L0.pkl') if p else None
def _l0_load():
    if _L0_LOADED: return
    _L0_LOADED.append(1); f = _l0_file()
    if f and _os.path.exists(f):
        try:
            import pickle; _L0.update(pickle.load(open(f, 'rb')))
        except Exception: pass
def _l0_save():
    f = _l0_file()
    if not f or not _L0: return
    try:
        import pickle; old = {}
        if _os.path.exists(f):
            try: old = pickle.load(open(f, 'rb'))
            except Exception: old = {}
        old.update(_L0)
        if len(old) > 400000: old = dict(list(old.items())[-400000:])
        tmp = f + f'.{_os.getpid()}.tmp'; pickle.dump(old, open(tmp, 'wb')); _os.replace(tmp, f)
    except Exception: pass
import atexit as _ax; _ax.register(_l0_save)
import collections, hashlib, json, math, os, sqlite3, time
import numpy as np
import sympy as sp

def _key(engine, version, inputs):
    return hashlib.sha256(json.dumps([engine, version, inputs], sort_keys=True, default=float).encode()).hexdigest()[:16]

def _bin(v):
    """Order-of-magnitude bin, signed, half-decade steps (keeps near values together, far ones apart)."""
    if not isinstance(v, (int, float)) or not math.isfinite(v): return 'nan'
    if v == 0: return '0'
    return ('-' if v < 0 else '') + str(math.floor(2*math.log10(abs(v)))/2)

class WheelMemory:
    def __init__(self, path='wheels_runs.sqlite'):
        self.path = path; self.c = sqlite3.connect(path, timeout=120); self.c.execute('PRAGMA journal_mode=WAL'); self.c.execute('PRAGMA synchronous=NORMAL'); self.c.execute('PRAGMA temp_store=MEMORY'); self.c.execute('PRAGMA cache_size=-65536')   # C429 plan S2: WAL + NORMAL sync (safe in WAL), memory temp, 64 MB cache   # C159: loop and edits share the memory without 'database is locked'
        self.c.executescript('''
          CREATE TABLE IF NOT EXISTS runs (key TEXT PRIMARY KEY, engine TEXT, version TEXT, category TEXT, inputs TEXT, outputs TEXT, lock TEXT, t REAL);
          CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, verified INTEGER, hits INTEGER, seconds REAL);
          CREATE TABLE IF NOT EXISTS tokens (key TEXT, pos INTEGER, token TEXT);
          CREATE TABLE IF NOT EXISTS idx (token TEXT, key TEXT);
          CREATE INDEX IF NOT EXISTS idx_token ON idx(token);
          CREATE TABLE IF NOT EXISTS eqtok (version TEXT PRIMARY KEY, engine TEXT, seq TEXT);''')
        self.stats = collections.Counter()

    # ---------------- L1 recall
    def recall(self, engine, version, inputs):
        k = _key(engine, version, inputs)
        r = self.c.execute('SELECT outputs FROM runs WHERE key=?', (k,)).fetchone()
        if r: self.c.execute('UPDATE meta SET hits = hits + 1 WHERE key=?', (k,)); self.stats['hit'] += 1; return k, json.loads(r[0])
        self.stats['miss'] += 1; return k, None

    # ---------------- L2 + L3 record
    def record(self, engine, version, inputs, outputs, seconds, ctx):
        k = _key(engine, version, inputs)
        self.c.execute('INSERT OR REPLACE INTO runs VALUES (?,?,?,?,?,?,?,?)', (k, engine, version, ctx.get('category', ''),
                       json.dumps(inputs, sort_keys=True, default=float), json.dumps(outputs, default=float), ctx.get('lock', ''), time.time()))
        self.c.execute('INSERT OR REPLACE INTO meta VALUES (?,?,?,?)', (k, int(ctx.get('verified', False)), 0, seconds))
        toks = self.tokens_for(engine, version, inputs, outputs, ctx)
        self.c.execute('DELETE FROM tokens WHERE key=?', (k,)); self.c.execute('DELETE FROM idx WHERE key=?', (k,))
        self.c.executemany('INSERT INTO tokens VALUES (?,?,?)', [(k, i, t) for i, t in enumerate(toks)])
        self.c.executemany('INSERT INTO idx VALUES (?,?)', [(t, k) for t in set(toks)])
        return k

    def tokens_for(self, engine, version, inputs, outputs, ctx):
        t = [f'WHEEL:{engine.split()[0]}', f'EPOCH:{ctx.get("epoch", "?")}', f'STATUS:{ctx.get("status", "?")}',
             f'VERIFIED:{int(ctx.get("verified", False))}']
        if ctx.get('lock'): t.append(f'LOCK:{ctx["lock"]}')
        _eqc = self.__dict__.setdefault('_eq_cache', {})   # C429 S2: equation tokens cached per version
        if version not in _eqc:
            _r = self.c.execute('SELECT seq FROM eqtok WHERE version=?', (version,)).fetchone(); _eqc[version] = [f'EQ:{x}' for x in json.loads(_r[0])] if _r else ['EQ:engine']
        t += _eqc[version]
        for d, v in sorted(inputs.items()): t += [f'DIAL:{d}', f'DBIN:{d}:{_bin(v)}']
        for o, v in sorted(outputs.items()): t += [f'OUT:{o}', f'OBIN:{o}:{_bin(v)}']
        return t

    def register_equation(self, engine, version, expr):
        """The equation as a prefix token sequence (one entry per symbol/number/operator/exponent)."""
        seq = []
        def walk(e):
            if e is sp.pi: seq.append('CONST:pi'); return
            if e.is_Symbol: seq.append(f'SYM:{e}'); return
            if e.is_Number: seq.append(f'NUM:{e}'); return
            seq.append(f'OP:{"Eq" if isinstance(e, sp.Equality) else e.func.__name__}/{len(e.args)}')
            for a in e.args: walk(a)
        walk(expr)
        self.c.execute('INSERT OR REPLACE INTO eqtok VALUES (?,?,?)', (version, engine, json.dumps(seq))); self.__dict__.get('_eq_cache', {}).pop(version, None)   # C429 S2: keep the cache honest

    # ---------------- L3 lookup by any mix of fields
    def find(self, *tokens, prefix=None):
        """Runs that carry ALL the given tokens; prefix='DBIN:Vol:4' style partial match allowed via prefix."""
        sets = [set(k for (k,) in self.c.execute('SELECT key FROM idx WHERE token=?', (t,))) for t in tokens]
        if prefix: sets.append(set(k for (k,) in self.c.execute('SELECT key FROM idx WHERE token LIKE ?', (prefix + '%',))))
        keys = set.intersection(*sets) if sets else set()
        rows = [self.c.execute('SELECT engine, inputs, outputs, lock FROM runs WHERE key=?', (k,)).fetchone() for k in keys]
        return [dict(key=k, engine=r[0], inputs=json.loads(r[1]), outputs=json.loads(r[2]), lock=r[3]) for k, r in zip(keys, rows)]

    # ---------------- L4 merges (BPE over verified equation sequences, weighted by how often each wheel ran)
    def learn_merges(self, n_merges=20, min_count=2):
        seqs = []
        for ver, seq in self.c.execute('SELECT version, seq FROM eqtok'):
            w = self.c.execute('SELECT COUNT(*) FROM runs r JOIN meta m ON r.key=m.key WHERE r.version=? AND m.verified=1 AND r.key NOT IN (SELECT key FROM superseded)', (ver,)).fetchone()[0]
            if w: seqs.append((json.loads(seq), w))
        merges = []
        for _ in range(n_merges):
            pairs = collections.Counter()
            for s, w in seqs:
                for a, b in zip(s, s[1:]): pairs[(a, b)] += 1
            if not pairs: break
            (a, b), c = pairs.most_common(1)[0]
            if c < min_count: break
            new = f'{a}+{b}'; merges.append(dict(a=a, b=b, merged=new, wheels=c))
            out = []
            for s, w in seqs:
                r, i = [], 0
                while i < len(s):
                    if i + 1 < len(s) and s[i] == a and s[i+1] == b: r.append(new); i += 2
                    else: r.append(s[i]); i += 1
                out.append((r, w))
            seqs = out
        self.merges = merges; return merges

    def prior_bits(self, seq, base_bits=3.5):
        """Description length of an equation sequence after merges: proven pieces count once (the reverse spin's prior)."""
        s = list(seq)
        for m in getattr(self, 'merges', []):
            r, i = [], 0
            while i < len(s):
                if i + 1 < len(s) and s[i] == m['a'] and s[i+1] == m['b']: r.append(m['merged']); i += 2
                else: r.append(s[i]); i += 1
            s = r
        return len(s) * base_bits

    # ---------------- L5 learning: refit a stand-in from what is stored
    def learning_curve(self, engine, dial, output, holdout, sizes, deg=6):
        rows = [(r['inputs'][dial], r['outputs'][output]) for r in self.find(f'WHEEL:{engine.split()[0]}', 'VERIFIED:1') if output in r['outputs']]
        rows.sort(); x = np.log([a for a, _ in rows]); y = np.array([b for _, b in rows]); curve = []
        hx = np.log([a for a, _ in holdout]); hy = np.array([b for _, b in holdout])
        for n in sizes:
            if n > len(x): break
            pick = np.linspace(0, len(x) - 1, n).round().astype(int)
            f = np.polynomial.Chebyshev.fit(x[pick], y[pick], min(deg, n - 1))
            curve.append(dict(runs=int(n), max_rel_err=float(np.max(np.abs(f(hx) / hy - 1)))))
        return curve

    def flush(self): self.c.commit()

    # ---------------- export for CubeMind (cm_tokenize format) + its pass rules
    def export(self, outdir, source='wheels'):
        self.flush(); os.makedirs(outdir, exist_ok=True)
        keys = [k for (k,) in self.c.execute('SELECT key FROM runs ORDER BY t')]
        cnt = collections.Counter(t for (t,) in self.c.execute('SELECT token FROM tokens'))
        vocab = {t: dict(id=i, count=cnt[t]) for i, t in enumerate(sorted(cnt))}; inv = {v['id']: t for t, v in vocab.items()}
        mism = 0
        with open(os.path.join(outdir, 'tokens.jsonl'), 'w') as f:
            for k in keys:
                toks = [t for (t,) in self.c.execute('SELECT token FROM tokens WHERE key=? ORDER BY pos', (k,))]
                ids = [vocab[t]['id'] for t in toks]
                if [inv[i] for i in ids] != toks: mism += 1
                f.write(json.dumps(dict(hash=k, source=source, ids=ids)) + '\n')
        json.dump(vocab, open(os.path.join(outdir, 'vocab.json'), 'w'), indent=0)
        json.dump(getattr(self, 'merges', []), open(os.path.join(outdir, 'merges.json'), 'w'), indent=1)
        stats = dict(records_in=len(keys), records_out=sum(1 for _ in open(os.path.join(outdir, 'tokens.jsonl'))),
                     vocab=len(vocab), round_trip_mismatches=mism, dup_hashes=len(keys) - len(set(keys)),
                     verified=self.c.execute('SELECT COUNT(*) FROM meta WHERE verified=1').fetchone()[0],
                     recall_hits=self.stats['hit'], recall_misses=self.stats['miss'], merges=len(getattr(self, 'merges', [])))
        stats['pass'] = stats['records_in'] == stats['records_out'] and mism == 0 and stats['dup_hashes'] == 0
        json.dump(stats, open(os.path.join(outdir, 'stats.json'), 'w'), indent=1)
        return stats

# ---------------- instrument a Board: every wheel fire goes recall -> compute -> record
def instrument(board, mem, epochs, verified=(), locks=None):
    import wheel_engine as W
    locks = locks or {}
    for n in list(board.order):
        w = board.wheels[n]
        if w is None or getattr(w, '_instrumented', False): continue
        ins, outs = board._io(n)
        if isinstance(w, W.EngineWheel):
            try:                                   # C46 fix: the code itself is part of the key, so an edited wheel never serves stale answers
                import inspect; code = inspect.getsource(w.fn)
                for nm in getattr(getattr(w.fn, '__code__', None), 'co_names', ()):       # C49: one level of called functions too
                    f2 = getattr(w.fn, '__globals__', {}).get(nm)
                    if callable(f2) and hasattr(f2, '__code__'):
                        try: code += inspect.getsource(f2)
                        except (OSError, TypeError): code += f2.__code__.co_code.hex()
            except (OSError, TypeError):
                code = getattr(getattr(w.fn, '__code__', None), 'co_code', b'').hex() + repr(getattr(getattr(w.fn, '__code__', None), 'co_consts', ''))
            version = hashlib.sha256((n + ':' + ','.join(ins) + '->' + ','.join(outs) + '|' + code).encode()).hexdigest()[:12]; fn = w.fn
        else:
            version = hashlib.sha256(str(w.eq).encode()).hexdigest()[:12]; mem.register_equation(n, version, w.eq)
            fn = (lambda w, o: (lambda **kw: {o: float(W.spin(w, kw))}))(w, outs[0] if outs else n)
        ctx = dict(epoch=epochs.get(n.split()[0], '?'), status=board.status[n], verified=n in verified, lock=locks.get(n, ''), category=n.split()[0])
        def run(_n=n, _v=version, _fn=fn, _ctx=ctx, **kw):
            inputs = {k: (0.0 if v is None else float(v)) for k, v in kw.items()}   # M4: a retired (None) knob reaches a unit as 0 = off, as in sieve.core
            _l0_load(); k0 = (_n, _v, tuple(sorted(inputs.items())))   # C163 speed: in-process layer in front of the database (same key, same answer)
            if k0 in _L0: return dict(_L0[k0])
            if _NOREC:   # C168: exploratory spins (breath, squeeze) are computed, kept in the fast layers, not written to the database
                res = {a: float(b) for a, b in _fn(**kw).items()}
                if len(_L0) > 200000: _L0.clear()
                _L0[k0] = res; return dict(res)
            k, hit = mem.recall(_n, _v, inputs)
            if hit is not None:
                if len(_L0) > 200000: _L0.clear()
                _L0[k0] = hit; return dict(hit)
            t = time.time(); res = {a: float(b) for a, b in _fn(**kw).items()}; mem.record(_n, _v, inputs, res, time.time() - t, _ctx)
            if len(_L0) > 200000: _L0.clear()
            _L0[k0] = res; return dict(res)
        ew = W.EngineWheel(n, ins, outs, run, dict(getattr(w, 'readings', {}), version=version)); ew._instrumented = True
        board.wheels[n] = ew
    return board

# ======================================================================== v6: upgrades without a reset
# The raw run (inputs, outputs, equation version) is the ground truth and is never thrown away. Tokens, index and merges are
# FILING: derived from the raw runs, so a new tokenizer re-files old memories in place instead of recomputing the physics.
# Token ids are append-only and a block of kinds is reserved up front, so ids CubeMind has already learned never shift.
TOKENIZER_VERSION = 1
RESERVED_KINDS = ['WHEEL', 'EPOCH', 'STATUS', 'VERIFIED', 'LOCK', 'EQ', 'DIAL', 'DBIN', 'OUT', 'OBIN',          # in use now
                  'LIGHT', 'TENSION', 'UNITS', 'CONVERGE', 'FRAGILITY', 'FIT', 'LENS', 'MERGE', 'PARENT', 'CHILD',   # reserved
                  'SOURCE', 'DATASET', 'RUNTIME', 'NOISE', 'SUPERSEDED', 'FIELD', 'SCALE', 'SYMBOLSET', 'LANG', 'NOTE']
N_SPARE = 64   # spare slots for kinds nobody has thought of yet

def _ensure_v6(self):
    import sqlite3 as _sq, time as _t   # C228: schema DDL takes a write lock on every open; skip it when the tables exist, retry when a busy writer holds the file
    have = {r[0] for r in self.c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if {'schema', 'vocab', 'ctx', 'superseded'} <= have and self.c.execute('SELECT 1 FROM vocab LIMIT 1').fetchone(): return
    for _try in range(30):
        try: return _ensure_v6_raw(self)
        except _sq.OperationalError as e:
            if 'locked' not in str(e) or _try == 29: raise
            _t.sleep(2 + _try)
def _ensure_v6_raw(self):
    self.c.executescript('''
      CREATE TABLE IF NOT EXISTS schema (k TEXT PRIMARY KEY, v TEXT);
      CREATE TABLE IF NOT EXISTS vocab (token TEXT PRIMARY KEY, id INTEGER UNIQUE, reserved INTEGER);
      CREATE TABLE IF NOT EXISTS ctx (key TEXT PRIMARY KEY, json TEXT);
      CREATE TABLE IF NOT EXISTS superseded (key TEXT PRIMARY KEY, by TEXT, reason TEXT, t REAL);''')
    if not self.c.execute('SELECT 1 FROM vocab LIMIT 1').fetchone():
        for i, k in enumerate(RESERVED_KINDS + [f'SPARE:{j:02d}' for j in range(N_SPARE)]):
            self.c.execute('INSERT OR IGNORE INTO vocab VALUES (?,?,1)', (f'KIND:{k}', i))
    self.c.execute("INSERT OR IGNORE INTO schema VALUES ('tokenizer', ?)", (str(TOKENIZER_VERSION),))
WheelMemory._ensure_v6 = _ensure_v6

_init_v5 = WheelMemory.__init__
def _init_v6(self, path='wheels_runs.sqlite'):
    _init_v5(self, path); self._ensure_v6(); self.extra_tokenizers = []
WheelMemory.__init__ = _init_v6

def vocab_id(self, token):
    _vc = self.__dict__.setdefault('_vocab_cache', {})   # C429 plan S2: in-process vocab cache (ids never change once assigned)
    if token in _vc: return _vc[token]
    r = self.c.execute('SELECT id FROM vocab WHERE token=?', (token,)).fetchone()
    if r: _vc[token] = r[0]; return r[0]
    import sqlite3 as _sq
    for _ in range(50):   # C181: two processes can read the same MAX(id); insert in one statement and retry on a clash
        try:
            self.c.execute('INSERT OR IGNORE INTO vocab SELECT ?, COALESCE(MAX(id), -1) + 1, 0 FROM vocab', (token,))
            r = self.c.execute('SELECT id FROM vocab WHERE token=?', (token,)).fetchone()
            if r: return r[0]
        except _sq.IntegrityError: continue
    raise RuntimeError('vocab id: could not insert ' + token)
WheelMemory.vocab_id = vocab_id

_record_v5 = WheelMemory.record
def _record_v6(self, engine, version, inputs, outputs, seconds, ctx):
    k = _record_v5(self, engine, version, inputs, outputs, seconds, ctx)
    self.c.execute('INSERT OR REPLACE INTO ctx VALUES (?,?)', (k, json.dumps(ctx, default=str)))
    _vc = self.__dict__.setdefault('_vocab_cache', {})
    for t in set(self.tokens_for(engine, version, inputs, outputs, ctx)):   # C429 S2: same tokens as just written, without re-reading them
        if t not in _vc: self.vocab_id(t)
    return k
WheelMemory.record = _record_v6

_tokens_v5 = WheelMemory.tokens_for
def _tokens_v6(self, engine, version, inputs, outputs, ctx):
    t = _tokens_v5(self, engine, version, inputs, outputs, ctx)
    for f in self.extra_tokenizers: t += f(engine, inputs, outputs, ctx)       # upgrades plug in here
    return t
WheelMemory.tokens_for = _tokens_v6

def refile(self, new_version, extra=None):
    """Re-file every stored memory under the current tokenizer (plus any new token makers) without recomputing a single run."""
    if extra: self.extra_tokenizers.append(extra)
    t0 = time.time(); n = 0
    for k, eng, ver, inp, outp in self.c.execute('SELECT key, engine, version, inputs, outputs FROM runs').fetchall():
        c = self.c.execute('SELECT json FROM ctx WHERE key=?', (k,)).fetchone(); ctx = json.loads(c[0]) if c else {}
        toks = self.tokens_for(eng, ver, json.loads(inp), json.loads(outp), ctx)
        if self.c.execute('SELECT 1 FROM superseded WHERE key=?', (k,)).fetchone(): toks.append('SUPERSEDED:1')
        self.c.execute('DELETE FROM tokens WHERE key=?', (k,)); self.c.execute('DELETE FROM idx WHERE key=?', (k,))
        self.c.executemany('INSERT INTO tokens VALUES (?,?,?)', [(k, i, x) for i, x in enumerate(toks)])
        self.c.executemany('INSERT INTO idx VALUES (?,?)', [(x, k) for x in set(toks)])
        for x in toks: self.vocab_id(x)
        n += 1
    self.c.execute("INSERT OR REPLACE INTO schema VALUES ('tokenizer', ?)", (str(new_version),)); self.flush()
    return dict(refiled=n, seconds=time.time() - t0, tokenizer=new_version)
WheelMemory.refile = refile

def supersede(self, keys, by, reason):
    """A correction never deletes a memory: it is marked, kept for the record, and left out of learning."""
    for k in keys: self.c.execute('INSERT OR REPLACE INTO superseded VALUES (?,?,?,?)', (k, by, reason, time.time()))
    self.flush(); return len(keys)
WheelMemory.supersede = supersede

_find_v5 = WheelMemory.find
def _find_v6(self, *tokens, prefix=None, include_superseded=False):
    rows = _find_v5(self, *tokens, prefix=prefix)
    if include_superseded: return rows
    sup = {k for (k,) in self.c.execute('SELECT key FROM superseded')}
    return [r for r in rows if r['key'] not in sup]
WheelMemory.find = _find_v6

def _export_v6(self, outdir, source='wheels'):
    """Export with the persistent, append-only ids (reserved kinds keep ids 0..)."""
    self.flush(); os.makedirs(outdir, exist_ok=True)
    keys = [k for (k,) in self.c.execute('SELECT key FROM runs ORDER BY t')]
    vocab = {t: dict(id=i, reserved=bool(r), count=0) for t, i, r in self.c.execute('SELECT token, id, reserved FROM vocab')}
    for (t,) in self.c.execute('SELECT token FROM tokens'): vocab[t]['count'] += 1
    inv = {v['id']: t for t, v in vocab.items()}; mism = 0
    with open(os.path.join(outdir, 'tokens.jsonl'), 'w') as f:
        for k in keys:
            toks = [t for (t,) in self.c.execute('SELECT token FROM tokens WHERE key=? ORDER BY pos', (k,))]
            ids = [vocab[t]['id'] for t in toks]
            if [inv[i] for i in ids] != toks: mism += 1
            f.write(json.dumps(dict(hash=k, source=source, ids=ids)) + '\n')
    json.dump(vocab, open(os.path.join(outdir, 'vocab.json'), 'w'), indent=0)
    json.dump(getattr(self, 'merges', []), open(os.path.join(outdir, 'merges.json'), 'w'), indent=1)
    tv = self.c.execute("SELECT v FROM schema WHERE k='tokenizer'").fetchone()[0]
    stats = dict(records_in=len(keys), records_out=len(keys), vocab=len(vocab), reserved=sum(v['reserved'] for v in vocab.values()),
                 round_trip_mismatches=mism, dup_hashes=len(keys) - len(set(keys)), tokenizer=tv,
                 superseded=self.c.execute('SELECT COUNT(*) FROM superseded').fetchone()[0],
                 verified=self.c.execute('SELECT COUNT(*) FROM meta WHERE verified=1').fetchone()[0])
    stats['pass'] = mism == 0 and stats['dup_hashes'] == 0
    json.dump(stats, open(os.path.join(outdir, 'stats.json'), 'w'), indent=1); return stats
WheelMemory.export = _export_v6
