"""C348 string census (Danny 17:23-17:24: strings between every layer, all the way through, to close the knob gaps).
For every fitted knob: every board value from every layer (never one the knob itself moves - that would be circular), its square root and
inverse, and every product and ratio of two values, is tried as the string that sets the knob. A candidate counts if it lands inside the
knob's measured window (C341 edges). Chance control: the same census on board values each scrambled by a random factor in [1/10, 10]
(same sizes, no physics) - real strings must beat that rate. The simplest in-window candidates are then put on the board in the knob's place
and kept only if every light stays IN. Vectorised (numpy, logs): all pairs at once. Output: candidates, NOT derivations - each needs a reason."""
import json, math, os
import numpy as np
REACH = 4.0; TOP = 12; SEED = 348

def _values(base, exclude):
    out = {}
    for k, v in base['values'].items():
        if k in exclude or k.startswith(('light_', 'pull_', 'margin_', 'knob_')) or isinstance(v, bool): continue
        if isinstance(v, (int, float)) and v == v and 1e-60 < abs(v) < 1e60: out[k] = abs(float(v))
    return out

def _hits(names, lv, lo, hi):
    """all candidates in [lo, hi] (log space): singles, sqrt, inverse, pair products and ratios"""
    res = []
    for tag, x in (('', lv), ('sqrt ', lv/2), ('1/', -lv)):
        for i in np.nonzero((x >= lo) & (x <= hi))[0]: res.append((1, f'{tag}{names[i]}'))
    P = lv[:, None] + lv[None, :]; R = lv[:, None] - lv[None, :]; iu = np.triu_indices(len(lv), 1)
    for i, j in zip(*np.nonzero((P >= lo) & (P <= hi))):
        if i < j: res.append((2, f'{names[i]} * {names[j]}'))
    for i, j in zip(*np.nonzero((R >= lo) & (R <= hi))):
        if i != j: res.append((2, f'{names[i]} / {names[j]}'))
    return res

def _count(lv, lo, hi):
    """the same count as len(_hits), without building the list (for the chance control)"""
    w = lambda x: (x >= lo) & (x <= hi)
    n = int(w(lv).sum() + w(lv/2).sum() + w(-lv).sum())
    P = w(lv[:, None] + lv[None, :]); n += int((P.sum() - w(2*lv).sum())//2)
    R = w(lv[:, None] - lv[None, :]); n += int(R.sum() - (len(lv) if lo <= 0 <= hi else 0))
    return n

def _value_of(expr, V):
    if expr.startswith('sqrt '): return math.sqrt(V[expr[5:]])
    if expr.startswith('1/'): return 1/V[expr[2:]]
    if ' * ' in expr: a, b = expr.split(' * '); return V[a]*V[b]
    if ' / ' in expr: a, b = expr.split(' / '); return V[a]/V[b]
    return V[expr]

def run(cand='quiver_onehost_lbu', state_file='cloud_runs/C191_fitall_quiver_onehost_lbu.json', out='cloud_runs/C348_census.json'):
    from sieve import core as CO, stepper as SP
    C = CO.Core(); st = json.load(open(state_file))['state']; base = C.evaluate(cand, st)
    km = json.load(open('cloud_runs/C341_knobmap.json'))['knobs']; rng = np.random.default_rng(SEED); res = {}
    keep = [l for l in base['scored'] if base['lights'][l] == 'IN']
    for k, p in km.items():
        rec = st.get('knob_' + k)
        if not isinstance(rec, (int, float)) or rec == 0 or k in ('W0flux',): continue
        e = p.get('edges') or {}; flo = (e.get('-1') or {}).get('factor') or 1/REACH; fhi = (e.get('1') or {}).get('factor') or REACH
        lo, hi = math.log(abs(rec)*flo), math.log(abs(rec)*fhi)
        V = _values(base, set(p.get('values', [])))
        V = {n: v for n, v in V.items() if abs(v/abs(rec) - 1) > 1e-6 and not (abs(abs(rec)/v - 1) < 1e-6)}   # copies of the knob itself (a dial that carries it) are circular
        names = sorted(V); lv = np.log(np.array([V[n] for n in names]))
        hits = _hits(names, lv, lo, hi); ctrl = [_count(lv + rng.uniform(-math.log(10), math.log(10), len(lv)), lo, hi) for _ in range(5)]
        hits.sort(key=lambda h: (h[0], abs(math.log(_value_of(h[1], V)) - math.log(abs(rec)))))
        verified = []
        for _, ex in hits[:TOP]:
            val = math.copysign(_value_of(ex, V), rec); s = dict(st, **{'knob_' + k: val}); ev = C.evaluate(cand, s)
            if all(ev['lights'].get(l) == 'IN' or l in SP.pending(ev) for l in keep): verified.append(dict(string=ex, value=val, ratio=val/rec))
        res[k] = dict(record=rec, window=(math.exp(lo), math.exp(hi)), n_values=len(names), hits=len(hits), control_mean=float(np.mean(ctrl)),
                      enrichment=len(hits)/max(np.mean(ctrl), 1e-9), simplest=[h[1] for h in hits[:TOP]], verified=verified)
    json.dump(res, open(out, 'w'), indent=1, default=float); return res

def teeth():
    """a planted string must be found: put a value equal to (a * b) of two named numbers in a fake window and check the census lists it"""
    names = ['a', 'b', 'c']; lv = np.log(np.array([2.0, 3.0, 7.0])); h = _hits(names, lv, math.log(5.99), math.log(6.01))
    ok1 = any(x[1] == 'a * b' for x in h); ok2 = _count(lv, math.log(5.99), math.log(6.01)) == len(h)
    return ok1 and ok2, dict(found=[x[1] for x in h], count_matches=ok2)

if __name__ == '__main__':
    import sys, time; os.environ.setdefault('WHEEL_NORECORD', '1')
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    t = time.time(); r = run()
    for k, x in sorted(r.items(), key=lambda kv: -kv[1]['enrichment']):
        print('%-7s hits %-7d chance %-9.1f x%-5.2f verified %d  e.g. %s' % (k, x['hits'], x['control_mean'], x['enrichment'], len(x['verified']), [v['string'] for v in x['verified'][:2]]))
    print('seconds', round(time.time() - t, 1))
