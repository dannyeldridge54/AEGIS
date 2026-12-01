"""C197 (lock PREREG_C197): gold (pentagon) and silver (octagon) in the measured angles of nature, against random families."""
import json, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); PHI = (1 + 5**0.5)/2; DS = 1 + 2**0.5; d = math.degrees
def fam():
    G = sorted({18.0*k for k in range(1, 6)} | {d(math.atan(PHI**-n)) for n in range(1, 5)} | {d(math.atan(PHI**n)) for n in range(1, 5)} | {d(math.acos(PHI/2)), d(math.asin(1/(2*PHI)))})
    S = sorted({22.5*k for k in range(1, 5)} | {d(math.atan(DS**-n)) for n in range(1, 4)} | {d(math.atan(DS**n)) for n in range(1, 4)} | {d(math.acos(1/DS))})
    return dict(gold=[x for x in G if 0 < x <= 90], silver=[x for x in S if 0 < x <= 90])
def from_s2(s2, e): t = math.asin(math.sqrt(s2)); dt = e/(2*math.sqrt(s2*(1 - s2))); return d(t), d(dt)
def from_s(s, e): t = math.asin(s); return d(t), d(e/math.sqrt(1 - s*s))
def data():
    R = json.load(open(os.path.join(HERE, 'data_registry.json')))
    A = {'PMNS th12': from_s2(*R['theta12'][:2]), 'PMNS th23': from_s2(*R['s2th23'][:2]), 'PMNS th13': from_s2(*R['s2th13'][:2]),
         'CKM th12': from_s(*R['ckm_th12'][:2]), 'CKM th23': from_s(*R['ckm_th23'][:2]), 'CKM th13': from_s(*R['ckm_th13'][:2]), 'theta_W': from_s2(*R['sin2w_MZ'][:2])}
    P = {'delta_CP (PMNS)': (R['delta_CP'][0] % 180, R['delta_CP'][1]), 'delta (CKM)': (d(R['ckm_delta'][0]) % 180, d(R['ckm_delta'][1]))}
    return A, P
def hits(members, A, P):
    out = []
    for n, (x, e) in A.items():
        tol = max(2*e, 0.1); m = min(members, key=lambda y: abs(y - x))
        if abs(m - x) <= tol: out.append((n, round(x, 3), round(m, 3), round((x - m)/e, 2)))
    for n, (x, e) in P.items():
        tol = max(2*e, 0.1); cand = members + [180 - y for y in members]; m = min(cand, key=lambda y: abs(y - x))
        if abs(m - x) <= tol: out.append((n, round(x, 2), round(m, 2), round((x - m)/e, 2)))
    return out
def chance(size, A, P, N=20000, rng=random.Random(11)):
    s = sorted(len(hits([rng.uniform(0.01, 90) for _ in range(size)], A, P)) for _ in range(N)); return s[int(0.95*N)], sum(s)/N
def control():
    F = fam(); A = {f'a{i}': (x, 0.1) for i, x in enumerate(F['gold'][:7])}; P = {'p1': (F['gold'][0], 0.1), 'p2': (180 - F['gold'][1], 0.1)}
    h = len(hits(F['gold'], A, P)); p95, _ = chance(len(F['gold']), A, P, N=3000); return dict(score=h, ok=h == 9 and h > p95)
if __name__ == '__main__':
    print('control', control()); F = fam(); A, P = data(); out = {}
    print('measured:', {k: (round(v[0], 3), round(v[1], 3)) for k, v in {**A, **P}.items()})
    for nm in ('gold', 'silver'):
        h = hits(F[nm], A, P); p95, mean = chance(len(F[nm]), A, P); out[nm] = dict(members=[round(x, 3) for x in F[nm]], hits=h, score=len(h), random_p95=p95, random_mean=mean)
        print(f"\n{nm.upper()} ({len(F[nm])} angles): score {len(h)}/9 vs random p95 {p95} (mean {mean:.2f}) -> {'PATTERN' if len(h) > p95 else 'no pattern'}"); [print('   hit', x) for x in h]
    th, e = A['PMNS th12']
    for nm, pred in (('GR1 tan=1/phi', d(math.atan(1/PHI))), ('GR2 cos=phi/2', d(math.acos(PHI/2))), ('silver-1 tan=1/deltaS', d(math.atan(1/DS)))):
        out[nm] = dict(theta12_pred=pred, pull=(th - pred)/e); print(f'{nm}: theta12 {pred:.2f} deg vs JUNO {th:.2f}+-{e:.2f} -> {(th - pred)/e:+.1f} sigma')
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C197_angles.json'), 'w'), indent=1, default=float)
