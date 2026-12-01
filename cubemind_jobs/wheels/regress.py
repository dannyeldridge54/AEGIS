"""C169 regression suite: every unit's outputs at each live candidate's own settings, saved ('blessed') with the unit's code version and the registry hash.
check: a unit whose code AND data are unchanged but whose numbers moved -> FAIL (something drifted: non-determinism, a cache, a hidden input).
       a unit whose code or data changed -> its new numbers are reported and re-blessed (expected change, logged).
python regress.py check|bless [cand ...] -> cloud_runs/REGRESS_<cand>.json"""
import json, os, sys, hashlib, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH, squeeze as Q
HELPERS = ['darkmirror', 'sound', 'interlace', 'blowup', 'portal', 'moduli_dr', 'adgen', 'breath', 'particles', 'scalar_lens', 'chronometer', 'song', 'boltz', 'thread']   # C230
def snapshot(cand):
    g, d, *_ = FD.wire(cand); L, o = WH._lights(g, d); uv = Q.unit_versions(g)
    reg = hashlib.sha256(open(os.path.join(HERE, 'data_registry.json'), 'rb').read()).hexdigest()[:12]
    fld = hashlib.sha256(open(os.path.join(HERE, 'field.py'), 'rb').read()).hexdigest()[:12]
    hp = hashlib.sha256(b''.join(open(os.path.join(HERE, m + '.py'), 'rb').read() for m in HELPERS if os.path.exists(os.path.join(HERE, m + '.py')))).hexdigest()[:12]   # C230: helper modules the units call
    return dict(reg=reg, field=fld, helpers=hp, units={n.split()[0]: dict(version=uv.get(n.split()[0]), out={k: v for k, v in o[n].items() if isinstance(v, (int, float))}) for n in o})
def check(cand, bless=False):
    fn = os.path.join(HERE, 'cloud_runs', f'REGRESS_{cand}.json'); now = snapshot(cand)
    if bless or not os.path.exists(fn): json.dump(now, open(fn, 'w'), indent=1, default=float); return dict(blessed=True, drift=[], changed=[])
    old = json.load(open(fn)); drift, changed = [], []
    same_inputs = old['reg'] == now['reg'] and old['field'] == now['field'] and old.get('helpers') == now.get('helpers')   # C230: a helper-module change is an expected change, not drift
    for u, v in now['units'].items():
        o = old['units'].get(u)
        if not o: changed.append(f'{u} (new)'); continue
        moved = [k for k, x in v['out'].items() if k in o['out'] and not (x == o['out'][k] or (isinstance(x, float) and isinstance(o['out'][k], float) and (math.isnan(x) and math.isnan(o['out'][k]) or abs(x - o['out'][k]) <= 1e-9*max(abs(x), abs(o['out'][k]), 1e-300))))]
        if not moved: continue
        if o['version'] == v['version'] and same_inputs: drift.append(f'{u}: {moved[:4]}')
        else: changed.append(f'{u}: {moved[:4]}')
    if not drift: json.dump(now, open(fn, 'w'), indent=1, default=float)   # expected changes are re-blessed; drift is kept for inspection
    return dict(blessed=False, drift=drift, changed=changed, same_inputs=same_inputs)
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'check'; import breathe_all as BA
    for c in (sys.argv[2:] or BA.live_cands()):
        r = check(c, bless=(mode == 'bless')); print(f"{c}: {'BLESSED' if r['blessed'] else ('DRIFT ' + str(r['drift']) if r['drift'] else 'OK')}{'  expected changes: ' + str(r['changed'][:6]) if r.get('changed') else ''}")
