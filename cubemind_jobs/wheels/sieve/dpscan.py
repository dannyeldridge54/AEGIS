"""C349 (PREREG_C349_INFLATON_CYCLE): del Pezzo divisors on a weighted-projective CY host - the candidates for the blow-up inflaton.
For every prime toric divisor: D^3, c2.D, chi(O_D) = (2 D^3 + c2.D)/12; dP_n if chi = 1 and D^3 = 9 - n in 1..9. Diagonal test: D^2.D_j for j != D.
Every triangulation phase (up to ntri). Teeth: P(1,1,1,6,9)[18] has its P^2 = dP0 (D^3 = 9, c2.D = -6)."""
import json, os, math, itertools
import numpy as np

def scan(w, d, ntri=10, seed=349):
    from cytools import Polytope, config
    from sieve import toric as TO
    config.enable_experimental_features()
    M, rays = TO.wp_polytope(w, d); PN = Polytope(M.tolist()).dual(); pts = [tuple(map(int, p)) for p in PN.points()]
    tris = [PN.triangulate(backend='qhull')]
    try: tris += list(PN.random_triangulations_fast(N=ntri - 1, seed=seed, as_list=True))
    except Exception: pass
    phases = []
    for T in tris:
        X = T.get_cy(); K = {tuple(sorted(k)): int(v) for k, v in X.intersection_numbers(in_basis=False).items()}; c2 = X.second_chern_class(in_basis=False)
        pr = sorted(int(j) for j in X.prime_toric_divisors()) if hasattr(X, 'prime_toric_divisors') else list(range(1, len(pts)))
        rows = []
        for i in pr:
            D3 = K.get((i, i, i), 0); c2D = int(round(float(c2[i]))) if i < len(c2) else None
            if c2D is None: continue
            chi = (2*D3 + c2D)/12; dp = (chi == 1 and 1 <= D3 <= 9)   # Riemann-Roch on a CY: chi(O_D) = D^3/6 + c2.D/12 (DEVIATION D1)
            mix = {j: K.get(tuple(sorted((i, i, j))), 0) for j in pr if j != i}
            rows.append(dict(div=i, point=pts[i], D3=D3, c2D=c2D, chi_O=chi, dP=(9 - D3) if dp else None, D2Dj_nonzero=sum(1 for v in mix.values() if v)))
        phases.append(dict(chi=int(X.chi()), h11=int(PN.h11(lattice='N')), divisors=rows, dP=[r for r in rows if r['dP'] is not None]))
    return phases

def teeth():
    ph = scan((1, 1, 1, 6, 9), 18, ntri=1); ok = any(r['dP'] == 0 and r['D3'] == 9 and r['c2D'] == -6 for r in ph[0]['dP'])   # its P^2 = dP0 (DEVIATION D1)
    return ok, dict(dP_found=[(r['div'], r['dP'], r['D3'], r['c2D']) for r in ph[0]['dP']])

if __name__ == '__main__':
    import sys; os.environ.setdefault('WHEEL_NORECORD', '1')
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    e = [r for r in json.load(open(os.path.join(H, 'hodge_all.json'))) if r['hash'] == 'a723d5aa1c7b'][0]
    ok, tt = teeth(); print('teeth', ok, tt, flush=True)
    ph = scan(e['w'], e['d'])
    for p in ph: print('phase chi', p['chi'], 'h11', p['h11'], 'dP divisors', [(r['div'], 'dP%d' % r['dP'], 'D3=%d' % r['D3'], 'c2D=%d' % r['c2D'], 'mix %d' % r['D2Dj_nonzero']) for r in p['dP']])
    allp = [set(r['dP'] for r in p['dP']) for p in ph]; common = set.intersection(*allp) if allp else set()
    out = dict(teeth=dict(ok=ok, **tt), host=dict(w=e['w'], d=e['d']), phases=ph, dP_in_every_phase=sorted(common))
    json.dump(out, open(os.path.join(H, 'cloud_runs', 'C349_dpscan.json'), 'w'), indent=1, default=str); print('dP types in every phase:', sorted(common))
