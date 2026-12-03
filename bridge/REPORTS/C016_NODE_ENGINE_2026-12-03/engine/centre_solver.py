"""C433 centre-out solver + fourth-dial spec (PREREG_C433_CENTRE). Exact board spins (~0.05 s each); gears only explain."""
import os, sys, json, math, time, itertools, warnings
import numpy as np
from multiprocessing import Pool
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
BASE = dict(W0=3.789469254408236, g_s=0.10649071257958648, W0_from='flux')
_G = {}

def _init():
    import field as FD, ufe_engine as UE, wheel as WH
    g, d, der, src, where, F = FD.wire(UE.LEAD_CAND, over=dict(BASE))
    na = set(WH.CFG.get('applies', {}).get(F['source']['type'], {}).get('na', [])) | set(F.get('na', []))
    _G.update(FD=FD, UE=UE, WH=WH, na=na, where=where, d0=d)

def spin(job):
    """job = (over_masters, shifts) -> (job, OUT, EDGE, out_list)"""
    if not _G: _init()
    over, shifts = job
    try:
        g, d, *_ = _G['FD'].wire(_G['UE'].LEAD_CAND, over=dict(BASE, **over)); d = dict(d)
        for s, f in shifts.items(): d[s] = d[s]*f
        L, _ = _G['WH']._lights(g, d)
    except Exception as e: return job, 999, 999, [repr(e)[:120]]
    L = {k: v for k, v in L.items() if k not in _G['na']}
    out = sorted(k for k, v in L.items() if v == 'OUT'); return job, len(out), sum(v == 'EDGE' for v in L.values()), out

def string_dials():
    if not _G: _init()
    import node_station as N
    cat = set()
    try: cat = N.categorical()
    except Exception: pass
    return sorted(k for k, r in _G['where'].items() if r == 'string' and k not in cat and not k.startswith('knob_')
                  and isinstance(_G['d0'].get(k), (int, float)) and _G['d0'][k] not in (0, 0.0) and math.isfinite(float(_G['d0'][k])))

def pmap(P, jobs, prog=None):
    res = []
    for r in P.imap_unordered(spin, jobs, chunksize=8):
        res.append(r)
        if prog and len(res) % 200 == 0: prog(len(res), len(jobs))
    return res

def pareto(rows):
    out = []
    for r in sorted(rows, key=lambda r: (r['OUT'], r['EDGE'], r['size'])):
        if not any(o['OUT'] <= r['OUT'] and o['EDGE'] <= r['EDGE'] and o['size'] <= r['size'] for o in out): out.append(r)
    return out

def split(delta, gears):
    """delta: {dial: ln shift}; gears: {master: {dial: e}} -> reachable part, residual (4th dial gear spec)"""
    dials = sorted(set(delta) | {k for g in gears.values() for k in g}); ms = sorted(gears)
    G = np.array([[gears[m].get(k, 0.0) for m in ms] for k in dials]); D = np.array([delta.get(k, 0.0) for k in dials])
    dm, *_ = np.linalg.lstsq(G, D, rcond=None); res = D - G @ dm
    nd = float(np.linalg.norm(D)) or 1.0
    return dict(dm={m: float(x) for m, x in zip(ms, dm)}, residual={k: round(float(r), 4) for k, r in zip(dials, res) if abs(r) > 1e-6},
                frac=float(np.linalg.norm(res)/nd), reachable=bool(np.linalg.norm(res) < 0.1*nd))

def teeth(P):
    base = spin(({}, {})); ok_base = (base[1], base[2]) == (25, 15)
    S = string_dials(); ok_w = 'w0_thread' in S
    pl = spin(({}, {'w0_thread': 0.996})) if ok_w else None
    ok_plant = bool(pl) and not any(k.startswith('U63:scalar') for k in pl[3])
    import node_station as N; gears = N.centre_gears()
    D = {k: 0.01*v for k, v in gears['g_s'].items()}; sp = split(D, gears); ok_split = sp['frac'] < 1e-6
    jobs = [({'g_s': x}, {}) for x in (0.10, 0.11, 0.12)]
    one = sorted((r[0][0]['g_s'], r[1], r[2]) for r in map(spin, jobs)); two = sorted((r[0][0]['g_s'], r[1], r[2]) for r in P.map(spin, jobs))
    res = dict(base=ok_base, base_score=base[1:3], w0_thread_string=ok_w, planted=ok_plant, split=ok_split, parallel=one == two)
    return all(v for k, v in res.items() if k != 'base_score'), res, gears

def run(out='cloud_runs/C433_centre.json'):
    t0 = time.time(); R = {}; fn = os.path.join(HERE, out)
    save = lambda: json.dump(R, open(fn, 'w'), indent=1, default=str)
    def prog(stage):
        return lambda n, m: (R.__setitem__('progress', dict(stage=stage, done=n, of=m, t=round(time.time() - t0))), save())
    _init()
    with Pool(os.cpu_count(), initializer=_init) as P:
        ok, tr, gears = teeth(P); R['teeth'] = tr; R['gears'] = gears; save()
        if not ok: R['stopped'] = 'teeth failed'; save(); return R
        base = spin(({}, {})); R['base'] = dict(OUT=base[1], EDGE=base[2], out=base[3])
        # A centre map
        GS = np.exp(np.linspace(math.log(0.06), math.log(0.20), 29)); W0 = np.exp(np.linspace(math.log(0.5), math.log(50), 21)); PP = (0.5, 0.75, 1.0)
        jobs = [({'g_s': float(g), 'W0': float(w), 'p': p}, {}) for g in GS for w in W0 for p in PP]
        A = [dict(g_s=j[0]['g_s'], W0=j[0]['W0'], p=j[0]['p'], OUT=o, EDGE=e) for j, o, e, _ in pmap(P, jobs, prog('A'))]
        A.sort(key=lambda r: (r['OUT'], r['EDGE'])); R['A_best'] = A[:15]
        R['A_grid'] = A; save()
        cv = json.load(open(os.path.join(HERE, 'cloud_runs/C429/CURVE.json')))['values']['curve']
        vjobs = [({'g_s': v['g_s'], 'W0': v['W0'], 'p': p}, {}) for v in cv for p in PP]
        V = [dict(g_s=j[0]['g_s'], W0=j[0]['W0'], p=j[0]['p'], OUT=o, EDGE=e, out=ol) for j, o, e, ol in pmap(P, vjobs, prog('A-vacua'))]
        V.sort(key=lambda r: (r['OUT'], r['EDGE'])); R['A_vacua'] = V; save()
        # B fourth dial: singles
        S = string_dials(); F = 10.0**np.linspace(-3, 3, 25); R['string_dials'] = S
        sj = [({}, {s: float(f)}) for s in S for f in F]
        B1 = [dict(shift=j[1], OUT=o, EDGE=e, out=ol, size=sum(abs(math.log10(f)) for f in j[1].values())) for j, o, e, ol in pmap(P, sj, prog('B1'))]
        best_per = {}
        for r in B1:
            s = next(iter(r['shift']))
            if s not in best_per or (r['OUT'], r['EDGE'], r['size']) < (best_per[s]['OUT'], best_per[s]['EDGE'], best_per[s]['size']): best_per[s] = r
        top = sorted(best_per.values(), key=lambda r: (r['OUT'], r['EDGE'], r['size']))[:10]; R['B_singles_best'] = top; save()
        # pairs
        F2 = 10.0**np.linspace(-3, 3, 13); tops = [next(iter(r['shift'])) for r in top]
        pj = [({}, {a: float(fa), b: float(fb)}) for a, b in itertools.combinations(tops, 2) for fa in F2 for fb in F2]
        B2 = [dict(shift=j[1], OUT=o, EDGE=e, out=ol, size=sum(abs(math.log10(f)) for f in j[1].values())) for j, o, e, ol in pmap(P, pj, prog('B2'))]
        PA = pareto([r for r in B1 + B2 if (r['OUT'], r['EDGE']) < (base[1], base[2])]); R['B_pareto'] = PA; save()
        # C split
        for r in PA: r['split'] = split({k: math.log(v) for k, v in r['shift'].items()}, gears)
        R['B_pareto'] = PA
    R['seconds'] = round(time.time() - t0); save(); return R

def report(fn='cloud_runs/C433_centre.json', md='CENTRE_SOLVER.md'):
    R = json.load(open(os.path.join(HERE, fn))); L = ['# Centre-out solver and fourth-dial spec (C433)\n']
    L.append(f"Teeth: {R['teeth']}. Base (lead vacuum): OUT {R['base']['OUT']}, EDGE {R['base']['EDGE']}. Run {R.get('seconds')} s.\n")
    L.append('## A. Centre map (exact board; NOT vacua unless a real vacuum sits there)\n| g_s | W0 | p | OUT | EDGE |\n|---|---|---|---|---|')
    for r in R['A_best'][:10]: L.append(f"| {r['g_s']:.4f} | {r['W0']:.3g} | {r['p']} | {r['OUT']} | {r['EDGE']} |")
    L.append('\n## A. Real flux vacua (C429 CURVE, 51) scored on the board\n| g_s | W0 | p | OUT | EDGE |\n|---|---|---|---|---|')
    for r in R['A_vacua'][:10]: L.append(f"| {r['g_s']:.4f} | {r['W0']:.3g} | {r['p']} | {r['OUT']} | {r['EDGE']} |")
    L.append('\n## B. Fourth dial: best single shifts of one shared (string) value\n| dial | factor | OUT | EDGE | lights still OUT (count) |\n|---|---|---|---|---|')
    for r in R['B_singles_best']:
        (k, f), = r['shift'].items(); L.append(f"| {k} | {f:.3g} | {r['OUT']} | {r['EDGE']} | {len(r['out'])} |")
    L.append('\n## B+C. Pareto shifts and their split (centre-reachable part vs the new dial\'s gear spec)\n| shift | OUT | EDGE | reachable by centre? | residual = new-dial spec (ln) |\n|---|---|---|---|---|')
    for r in R.get('B_pareto', [])[:15]:
        sp = r.get('split', {}); L.append(f"| {', '.join(f'{k} x{v:.3g}' for k, v in r['shift'].items())} | {r['OUT']} | {r['EDGE']} | {sp.get('reachable')} ({sp.get('frac', 0):.2f}) | {', '.join(f'{k} {v:+.2f}' for k, v in sorted(sp.get('residual', {}).items(), key=lambda kv: -abs(kv[1]))[:5])} |")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'run'
    if c == 'report': print(report())
    else: run(); print(report())
