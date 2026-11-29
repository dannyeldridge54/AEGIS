"""One run database (SQLite). Key = sha256 of (engine, version, sorted inputs). Cache-first: look up before computing. Every stored run self-registers in the catalogue."""
import hashlib, json, os, sqlite3, time
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'geometry', 'aegis_runs.sqlite')
def _con():
    c = sqlite3.connect(DB); c.execute('CREATE TABLE IF NOT EXISTS runs (key TEXT PRIMARY KEY, engine TEXT, version TEXT, category TEXT, inputs TEXT, outputs TEXT, lock TEXT, t REAL)'); return c
def put_bins(run_key, quantity_bins):
    with _con() as c:
        c.execute('CREATE TABLE IF NOT EXISTS bins (run_key TEXT, n_lo REAL, n_hi REAL, quantity TEXT, value REAL, direction TEXT)')
        for b in quantity_bins:
            for q, v in b.items():
                if q in ('N_lo', 'N_hi', 'direction'): continue
                c.execute('INSERT INTO bins VALUES (?,?,?,?,?,?)', (run_key, b['N_lo'], b['N_hi'], q, float(v), b.get('direction', '')))
def key(engine, version, inputs): return hashlib.sha256(json.dumps([engine, version, inputs], sort_keys=True, default=float).encode()).hexdigest()[:16]
def get(engine, version, inputs):
    with _con() as c:
        r = c.execute('SELECT outputs FROM runs WHERE key=?', (key(engine, version, inputs),)).fetchone()
    return json.loads(r[0]) if r else None
def put(engine, version, inputs, outputs, category='', lock=''):
    k = key(engine, version, inputs)
    with _con() as c:
        c.execute('INSERT OR REPLACE INTO runs VALUES (?,?,?,?,?,?,?,?)', (k, engine, version, category, json.dumps(inputs, sort_keys=True, default=float), json.dumps(outputs, default=float), lock, time.time()))
    return k
def cached(engine, version, category='', lock=''):
    def deco(fn):
        def wrap(**inputs):
            hit = get(engine, version, inputs)
            if hit is not None: return dict(hit, _cache='hit')
            out = fn(**inputs); put(engine, version, inputs, out, category, lock); return dict(out, _cache='miss')
        return wrap
    return deco
def query(category=None):
    with _con() as c:
        q = 'SELECT engine, category, inputs, outputs, lock FROM runs' + (' WHERE category LIKE ?' if category else '')
        return [dict(engine=e, category=cat, inputs=json.loads(i), outputs=json.loads(o), lock=l) for e, cat, i, o, l in c.execute(q, ((category + '%',) if category else ()))]
