import json, math, os, sys, random
import numpy as np, mpmath as mp
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE))); sys.path.insert(0, HERE)
import epstein as E
T = 30.0   # D2633 D3
def lam(tau, s): return E.lam_v1(tau, s)
def signs(tau, h):
    ts = np.arange(1.0, T, h); v = [float(mp.re(lam(tau, mp.mpc(0.5, t)))) for t in ts]
    return int(sum(1 for a, b in zip(v, v[1:]) if a*b < 0))
def argcount(tau, w=1.5):
    # walk the rectangle boundary counter-clockwise; refine steps where the phase jumps > 0.5 rad
    c = [mp.mpc(0.5 - w, 1), mp.mpc(0.5 + w, 1), mp.mpc(0.5 + w, T), mp.mpc(0.5 - w, T), mp.mpc(0.5 - w, 1)]
    tot = 0.0
    for a, b in zip(c, c[1:]):
        n = int(abs(b - a)/0.05) + 1; pts = [a + (b - a)*k/n for k in range(n + 1)]
        prev = lam(tau, pts[0]); i = 0
        while i < len(pts) - 1:
            nxt = lam(tau, pts[i + 1]); d = float(mp.arg(nxt/prev))
            if abs(d) > 0.5 and abs(pts[i + 1] - pts[i]) > 1e-4:
                pts.insert(i + 1, (pts[i] + pts[i + 1])/2); continue
            tot += d; prev = nxt; i += 1
    return tot/(2*math.pi)
def spot(tau):
    rnd = random.Random(3); dev = 0.0
    for _ in range(5):
        s = mp.mpc(rnd.uniform(0.3, 0.7), rnd.uniform(1, T)); a = E.E_v1(tau, s); b = E.E_v2(tau, s); dev = max(dev, float(abs(a - b)/abs(b)))
    return dev
def one(args):
    name, tx, ty = args; tau = mp.mpc(tx, ty)
    v1, v2, v3 = signs(tau, 0.05), signs(tau, 0.1), argcount(tau)   # D2633 D3: V2 grid 0.1
    on = int(np.median([v1, v2])); r = dict(tau=name, tx=tx, ty=ty, V1_signs_005=v1, V2_signs_0025=v2, V3_arg_total=round(v3, 3), on_line=on, off_line=round(v3) - on, spotcheck_rel=spot(tau))
    open(os.path.join(ROOT, 'field_tests/results/d2633_rh_r3b_partial.jsonl'), 'a').write(json.dumps(r) + '\n'); return r
if __name__ == '__main__':
    path = [(f'arc{k}', math.cos(math.radians(a)), math.sin(math.radians(a))) for k, a in enumerate(np.linspace(120, 90, 7))]
    path += [(f'axis{y}', 0.0, y) for y in (1.25, 1.5, 2.0, 3.0)]
    with ProcessPoolExecutor(2) as ex: rows = list(ex.map(one, path))
    first = next((r for r in rows if r['off_line'] > 0), None)
    out = dict(rows=rows, first_off_line=first, verdict='OFF-LINE ZEROS FOUND' if first else 'NULL (all on the line to T=30 for every tau)', lock='PREREG_D2633_RH_SWEEP_FIT_GEOM')
    json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2633_rh_r3b_sweep.json'), 'w'), indent=1)
    for r in rows: print(r)
    print(out['verdict'])
