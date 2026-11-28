"""Bridge Engine v1 (D2300; lock field_tests/rules/PREREG_D2300_BRIDGE_ENGINE.md). One registry of rows, every computable check in one pass."""
import json, math, os, sys, csv, cmath
from collections import Counter
import numpy as np
from scipy.special import kv
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(AEGIS, 'tools', 'rings')); sys.path.insert(0, os.path.join(AEGIS, 'tools', 'bloom'))
import thresholds as TH, rings as RG, bloom as BL
IMP = os.path.join(AEGIS, 'imports', 'layered_scalar_model_2026-11-28')
RHO = complex(0.5, math.sqrt(3) / 2)

def reduce_fd(t, it=10000):
    for _ in range(it):
        t = complex(t.real - round(t.real), t.imag)
        if abs(t) < 1 - 1e-12: t = -1 / t
        else: break
    return complex(abs(t.real), t.imag)          # fold the CP mirror so rho and rho-1 coincide
def equiv(a, b, tol=1e-9): return abs(reduce_fd(a) - reduce_fd(b)) < tol

def k1(): 
    r = TH.evaluate(0, 0); P = RG.one_pass(); pulls = {t['id']: BL.lnL_term(t)[1] for t in P['terms']}
    n1 = sum(abs(p) <= 1 for p in pulls.values()); n2 = sum(abs(p) <= 2 for p in pulls.values())
    return dict(lnL=r['lnL'], n_terms=len(pulls), n1=n1, n2=n2, pulls=pulls, verdict='PASS' if abs(r['lnL'] + 9.80) <= 0.02 else 'FAIL')
def k2():
    r = TH.evaluate(-3.54, 0); return dict(lnL=r['lnL'], alpha_s=r['alpha_s'], verdict='PASS' if abs(r['lnL'] + 0.88) <= 0.02 else 'FAIL')
def k3(N=6):
    rng = range(-N, N + 1); a = 0; c = 0; b = Counter(); tot = 0
    for r in rng:
        for s in rng:
            for u in rng:
                for v in rng:
                    det = r * v - s * u
                    if det == 0: continue
                    for U, tag in ((1j, 'i'), (RHO, 'rho')):
                        den = u * U + v
                        if abs(den) < 1e-12: continue
                        S = (r * U + s) / den
                        if S.imag <= 1e-12: continue
                        if tag == 'i':
                            tot += 1
                            if equiv(S, RHO): a += 1
                            if equiv(S, 1j): c += 1
                        elif equiv(S, RHO): b[abs(det)] += 1
    return dict(maps_tested_from_i=tot, i_to_rho=a, i_to_i=c, rho_to_rho_by_absdet=dict(sorted(b.items())),
                verdict='lock i->rho IMPOSSIBLE' if a == 0 else 'lock i->rho POSSIBLE')
def chain():
    N, Q, A0, M5 = 8, 1.6, 1.0, 0.20
    iv = A0 * Q ** np.arange(N - 1, dtype=float); cell = np.empty(N); cell[0] = iv[0] / 2; cell[-1] = iv[-1] / 2
    for j in range(1, N - 1): cell[j] = (iv[j - 1] + iv[j]) / 2
    B = np.zeros((N - 1, N))
    for j in range(N - 1): B[j, j] = -1; B[j, j + 1] = 1
    H = B.T @ np.diag(1 / iv) @ B + np.diag(cell * M5 ** 2); Kh = np.diag(1 / np.sqrt(cell)); m2, O = np.linalg.eigh(Kh @ H @ Kh)
    return np.sqrt(np.maximum(m2, 0)), O, cell, Q
def k4():
    m, O, cell, q = chain(); w = O[0, :] ** 2; w /= w.sum()
    rows = list(csv.DictReader(open(os.path.join(IMP, 'benchmark_modes.csv'))))
    dm = max(abs(m[i] - float(r['mass_times_a0'])) for i, r in enumerate(rows)); dw = max(abs(w[i] - float(r['endpoint_weight'])) for i, r in enumerate(rows))
    return dict(max_mass_diff=dm, max_weight_diff=dw, verdict='PASS' if dm < 1e-9 and dw < 1e-9 else 'FAIL')
def k5():
    m, O, cell, q = chain(); phi = O[:, 0] / np.sqrt(cell); phi = phi / phi[0]; ratios = (phi[1:] / phi[:-1]).tolist()
    ok = all(abs(r - 1 / q) <= 0.05 / q for r in ratios)
    return dict(adjacent_ratios=ratios, clockwork_ratio=1 / q, flatness=float(max(abs(phi - 1))), lowest_mass=float(m[0]), verdict='PASS' if ok else 'FAIL')
def k6():
    Q = dict(Q_inst_rho=math.exp(-math.pi * math.sqrt(3)), Q_inst_i=math.exp(-2 * math.pi), Q_gauge=(1 / 28) / (4 * math.pi), Q_tilt=8.0e-7, Q_string=2 / math.sqrt(3))
    v = {k: ('PASS' if x < 0.1 else 'FAIL') for k, x in Q.items()}
    return dict(values=Q, each=v, n_pass=sum(x == 'PASS' for x in v.values()), n=len(v), verdict='PASS' if all(x == 'PASS' for x in v.values()) else 'FAIL')
def sig(n): return sum(d ** -2.0 for d in range(1, n + 1) if n % d == 0)
def term(n, x, y): return 16 * math.pi * math.sqrt(y) * n * sig(n) * kv(1, 2 * math.pi * n * y) * math.cos(2 * math.pi * n * x)
Z3 = 1.2020569031595942; Z2 = math.pi ** 2 / 6
def E32(t, nmax=12): return 2 * Z3 * t.imag ** 1.5 + 4 * Z2 * t.imag ** -0.5 + sum(term(n, t.real, t.imag) for n in range(1, nmax + 1))
def k7():
    t = complex(0.3, 1.1); val = abs(E32(t) - E32(-1 / t, 60))
    if val > 1e-8: return dict(validation_diff=val, verdict='INVALID')
    out = dict(validation_diff=val); ok = True
    for name, p in (('rho', RHO), ('i', 1j)):
        ts = [term(n, p.real, p.imag) for n in range(1, 5)]; rs = [abs(ts[k + 1] / ts[k]) if ts[k] != 0 else float('nan') for k in range(3)]
        zero = 2 * Z3 * p.imag ** 1.5 + 4 * Z2 * p.imag ** -0.5
        out[name] = dict(terms=ts, ratios=rs, inst_over_zero=sum(term(n, p.real, p.imag) for n in range(1, 13)) / zero)
        ok = ok and all(r < 0.1 for r in rs)
    out['verdict'] = 'PASS' if ok else 'FAIL'; return out
def k8(K1):
    dmin = sum(k['n'] for k in BL.D['fitted_knobs']); dmax = dmin + 7
    return dict(n1=K1['n1'], n2=K1['n2'], n_terms=K1['n_terms'], dials_min=dmin, dials_max=dmax, score1_min_dials=K1['n1'] / dmin, score1_max_dials=K1['n1'] / dmax,
                score2_min_dials=K1['n2'] / dmin, score2_max_dials=K1['n2'] / dmax, verdict='DESCRIPTIVE')
def run():
    rows = json.load(open(os.path.join(HERE, 'rows.json'))); C = {}
    C['K1'] = k1(); C['K2'] = k2(); C['K3'] = k3(); C['K4'] = k4(); C['K5'] = k5(); C['K6'] = k6(); C['K7'] = k7(); C['K8'] = k8(C['K1'])
    by_bin = Counter(r['bin'] for r in rows); by = Counter((r['bin'], r['status']) for r in rows)
    out = dict(checks=C, counts_by_bin=dict(by_bin), counts=[dict(bin=b, status=s, n=n) for (b, s), n in sorted(by.items())],
               breakers=[r for r in rows if r['bin'] == 'BREAKER'], no_engine_test=[r['id'] for r in rows if not r['check'] and r['bin'] != 'X'],
               with_engine_test=[r['id'] for r in rows if r['check']])
    json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2300_bridge_engine.json'), 'w'), indent=1, default=float)
    print('BRIDGE ENGINE v1 —', len(rows), 'rows;', dict(by_bin))
    for k, v in C.items(): print(k, v['verdict'], {a: b for a, b in v.items() if a not in ('verdict', 'pulls')})
    print('pulls', {k: round(v, 2) for k, v in C['K1']['pulls'].items()})
    print('rows with an engine test:', len(out['with_engine_test']), '| span/support/breaker rows with none:', len(out['no_engine_test']))
    for (b, s), n in sorted(by.items()): print(f'  {b:8s} {s:12s} {n}')
if __name__ == '__main__': run()
