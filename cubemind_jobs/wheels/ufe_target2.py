"""C429 TARGET2: steer on the numbers under each light (PREREG_C429_TARGET2)."""
import os, sys, json, math, itertools, collections
os.environ.setdefault('WHEEL_NORECORD', '1'); os.environ.setdefault('LB_TRACK', f'_t2{os.getpid()}')
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
import ufe_target as T1
FD, UE = T1.FD, T1.UE
ROOT = {'U42:': 'R1 flavour', 'U40:': 'R1 flavour', 'U53:': 'R3 hypercharge', 'U56:alpha_MZ': 'R3 hypercharge', 'U62:': 'R4 dark energy', 'U58:': 'R4 dark energy',
        'U59:': 'R4 dark energy', 'U63:': 'R4 dark energy', 'U60:': 'R4 volume-field decay', 'U48:extra_radiation': 'R4 volume-field decay', 'U22:': 'R5 hidden condensate',
        'U57:': 'R5 dark photon', 'U44:': 'R7 data tension (Li7)', 'U48:lensing_S8': 'R7 data tension (S8)', 'U36:': 'baryogenesis', 'U39:': 'LVS barrier',
        'U61:': 'IGMF', 'U65:': 'blow-up reference lens'}
def root(k): return next((v for p, v in ROOT.items() if k.startswith(p)), 'other')
def nums(extra):
    g, d, *_ = FD.wire(UE.LEAD_CAND, over=dict(T1.BASE, **extra)); Lx, o = FD.WH._lights(g, d)
    out = {}
    for u, v in o.items():
        uid = u.split()[0]
        for k, x in v.items():
            if isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and not k.startswith('light_'): out[(uid, k)] = float(x)
    return Lx, out
def main(outfn):
    M = T1.master0(); _, N0 = nums({}); T = T1.outs(T1.spin({})); pr = lambda *a: print('[TARGET2]', *a, flush=True)   # D1a: lights from spin_field
    tunits = {k.split(':')[0] for k in T}
    moves = [m for m in [('RAIL', k, v) for k, o in T1.RAILS.items() for v in o if v != M.get(k)]]
    for k, opts in T1.DIALS.items():
        v0 = M.get(k)
        if k == 'p': grid = [round(0.50 + 0.01 * i, 2) for i in range(51)]
        elif opts: grid = list(opts)
        elif v0: grid = [v0 * 10 ** (e / 3) for e in range(-6, 7) if e]
        else: grid = [1e-3, 1e-2, 0.1, 1.0]
        moves += [('DIAL', k, v) for v in grid if v != v0]
    pr(f'base {len(T)} OUT in units {sorted(tunits)}; {len(moves)} moves')
    touch = collections.defaultdict(list); single = {}
    def touched(ctx, m, Nb):
        try: _, Nn = nums(dict(ctx, **{m[1]: m[2]}))
        except Exception: return set()
        return {u for u in tunits if any(abs(Nn.get(key, 0) - x) > 0.01 * max(abs(x), 1e-12) for key, x in Nb.items() if key[0] == u)}
    for m in moves:
        L = T1.spin({m[1]: m[2]})
        if L is None: continue
        single[m] = T1.outs(L)
        for u in touched({}, m, N0): touch[u].append(m)
    cond = []                                                                # D1b: conditional touches - dials that act only when a rail is on
    for r in [m for m in moves if m[0] == 'RAIL']:
        try: _, Nr = nums({r[1]: r[2]})
        except Exception: continue
        for m in moves:
            if m[0] != 'DIAL': continue
            us = touched({r[1]: r[2]}, m, Nr)
            if us: cond.append((r, m, us))
    pr(f'conditional touches (dial acts with a rail on): {len(cond)}')
    tunits_l = tunits
    pr('moves touching each target unit:', {u: len({m[1] for m in ms}) for u, ms in touch.items()})
    pairs = {}
    for r, m, us in cond:
        L = T1.spin({r[1]: r[2], m[1]: m[2]})
        if L is None: continue
        o = T1.outs(L)
        if o < T: pairs[(r, m)] = o
    for u, ms in touch.items():
        for a, b in itertools.combinations(ms, 2):
            if a[1] == b[1] or (a, b) in pairs: continue
            L = T1.spin({a[1]: a[2], b[1]: b[2]})
            if L is None: continue
            o = T1.outs(L)
            if o < T: pairs[(a, b)] = o
    pr(f'pairs spun inside target units; {len(pairs)} pairs clear targets with no new OUT')
    bestpairs = sorted(pairs.items(), key=lambda kv: len(kv[1]))[:12]
    for (a, b), o in bestpairs: pr(f'  {a[0]} {a[1]}={a[2]} + {b[0]} {b[1]}={b[2]} -> {len(o)} OUT, cleared {sorted(T - o)}')
    def ascend(classes):
        cur = {}; curO = set(T); cands = [({m[1]: m[2]}, m[0]) for m in single if m[0] in classes] + [({a[1]: a[2], b[1]: b[2]}, a[0] if a[0] == b[0] else 'DIAL') for (a, b) in pairs if a[0] in classes and b[0] in classes]
        while True:
            best = None
            for mv, cls in cands:
                if any(k in cur for k in mv): continue
                L = T1.spin(dict(cur, **mv))
                if L is None: continue
                o = T1.outs(L)
                if o < curO and (best is None or len(o) < len(best[1])): best = (mv, o)
            if not best: return cur, curO
            cur.update(best[0]); pr(f'  ascent {"+".join(classes)}: {best[0]} -> {len(best[1])} OUT (cleared {sorted(curO - best[1])})'); curO = best[1]
    rs, ro = ascend(('RAIL',)); pr(f'after RAIL only: {len(ro)} OUT {rs}')
    ds, do = ascend(('RAIL', 'DIAL')); pr(f'after RAIL + DIAL: {len(do)} OUT {ds}')
    byroot = collections.defaultdict(list)
    for k in sorted(do): byroot[root(k)].append(k)
    pr('still OUT by root:', dict(byroot))
    json.dump(dict(base=sorted(T), touch={u: [list(m) for m in ms] for u, ms in touch.items()}, pairs=[[list(a), list(b), sorted(o)] for (a, b), o in bestpairs],
                   rail=rs, rail_OUT=sorted(ro), all=ds, all_OUT=sorted(do), by_root=byroot), open(outfn, 'w'), indent=1, default=str)
    pr(f'TARGET2JSON base {len(T)} -> rails {len(ro)} -> rails+dials {len(do)}')
if __name__ == '__main__': main(sys.argv[1])
