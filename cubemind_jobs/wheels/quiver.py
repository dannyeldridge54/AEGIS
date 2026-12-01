"""Wheel module: D3-branes (+ D7_r) at the C^3/Z_3 singularity — the local, sequestered visible sector (p = 2) the C108 test asks for.
Rules (Aldazabal-Ibanez-Quevedo-Uranga hep-th/0005067, eqs. 3.6-3.9):
  gamma_{theta,3} = diag(I_n0, a I_n1, a^2 I_n2), gamma_{theta,7_r} = s_r diag(I_u0^r, a I_u1^r, a^2 I_u2^r), s_1 = s_2 = -1, s_3 = +1, a = e^{2 pi i/3}
  33: 3[(n0, n1b) + (n1, n2b) + (n2, n0b)]       37_r + 7_r3: (n0, u1b) + (n1, u2b) + (n2, u0b) + (u0, n1b) + (u1, n2b) + (u2, n0b)
  tadpole (3.9): Tr g7_3 - Tr g7_1 - Tr g7_2 + 3 Tr g3 = 0  <=>  x0 = x1 = x2 with x_i = u_i^3 + u_i^1 + u_i^2 + 3 n_i ... (signs s_r folded in below)
Validation: the paper's SM (n = 3,2,1; u^r = 0,1,2) and left-right (n = 3,2,2; u^r = 0,1,1) models must satisfy the tadpole.
Wheel lights: tadpole, 3 families (automatic on Z_3), Higgs bidoublets present, PS-breaking (4,1,2)+(4b,1,2b) available, chiral exotics, D7 count."""
import itertools, numpy as np, json, sys
A = np.exp(2j*np.pi/3); S = {1: -1, 2: -1, 3: +1}
def trg(v): return v[0] + A*v[1] + A*A*v[2]
def tadpole(n, u):  # u = {r: (u0, u1, u2)}
    t = sum(S[r]*trg(u[r]) for r in (1, 2, 3))   # gamma_7 traces carry the sign s_r
    t = (S[3]*trg(u[3])) - (S[1]*trg(u[1])) - (S[2]*trg(u[2])) + 3*trg(n)   # eq. 3.9 as written: Tr g7_3 - Tr g7_1 - Tr g7_2 + 3 Tr g3
    return abs(t) < 1e-9
def spectrum(n, u):
    fam = [(0, 1), (1, 2), (2, 0)]   # (n_i, n_{i+1} bar), 3 copies each
    s33 = {f'({n[i]},{n[j]}b)x3': 3 for i, j in fam}
    s37 = {}
    for r in (1, 2, 3):
        for i, j in ((0, 1), (1, 2), (2, 0)):
            if u[r][j]: s37[f'(n{i}={n[i]}, D7_{r}:u{j}={u[r][j]}b)'] = s37.get(f'(n{i}={n[i]}, D7_{r}:u{j}={u[r][j]}b)', 0) + 1
            if u[r][i]: s37[f'(D7_{r}:u{i}={u[r][i]}, n{j}={n[j]}b)'] = s37.get(f'(D7_{r}:u{i}={u[r][i]}, n{j}={n[j]}b)', 0) + 1
    # net chirality of D3 fundamentals from the 37 sector (must cancel the 33 sector's net for SU(n_i) anomaly freedom)
    net = [0, 0, 0]
    for r in (1, 2, 3):
        for i, j in ((0, 1), (1, 2), (2, 0)): net[i] += u[r][j]; net[j] -= u[r][i]
    net33 = [3*(n[1] - n[2]), 3*(n[2] - n[0]), 3*(n[0] - n[1])]   # fundamentals minus antifundamentals of SU(n_i) from 33
    return s33, s37, net, net33
def validate():
    sm = tadpole((3, 2, 1), {r: (0, 1, 2) for r in (1, 2, 3)}); lr = tadpole((3, 2, 2), {r: (0, 1, 1) for r in (1, 2, 3)})
    return dict(SM_321=sm, LR_322=lr, PASS=sm and lr)
def pati_salam(umax=4):   # C181: pure function of the rules -> stored on disk, keyed by this file's code
    import hashlib, inspect, os, pickle
    key = hashlib.sha256((inspect.getsource(trg) + inspect.getsource(tadpole) + inspect.getsource(spectrum) + inspect.getsource(_pati_salam) + repr(S) + str(umax)).encode()).hexdigest()[:16]
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', f'.ps_{key}.pkl')
    try: return pickle.load(open(fn, 'rb'))
    except Exception: pass
    out = _pati_salam(umax)
    try: pickle.dump(out, open(fn + '.tmp', 'wb')); os.replace(fn + '.tmp', fn)
    except Exception: pass
    return out
def _pati_salam(umax=4):
    n = (4, 2, 2); sols = []
    for flat in itertools.product(range(umax + 1), repeat=9):
        u = {1: flat[0:3], 2: flat[3:6], 3: flat[6:9]}
        if not tadpole(n, u): continue
        s33, s37, net, net33 = spectrum(n, u)
        anomaly_ok = all(net[i] + net33[i] == 0 for i in range(3))
        sols.append(dict(u=u, D7=sum(flat), anomaly_ok=anomaly_ok, net37=net, net33=net33))
    sols.sort(key=lambda s: s['D7']); return sols
if __name__ == '__main__':
    v = validate(); print('validation (paper models satisfy eq. 3.9):', v)
    if not v['PASS']: sys.exit('control failed: sign convention wrong - no verdict')
    S_ = pati_salam(); print('PS n = (4,2,2) tadpole solutions:', len(S_), ' anomaly-free:', sum(s['anomaly_ok'] for s in S_))
    for s in S_[:6]: print(' ', s)
    n = (4, 2, 2); s33, s37, net, net33 = spectrum(n, S_[0]['u']) if S_ else ({}, {}, [], [])
    print('33 sector (PS):', s33, ' = 3 x [(4,2b,1) left families + (1,2,2b) Higgs bidoublets + (2b... ,4b) right families]')
    json.dump(dict(validation=v, solutions=S_[:50]), open('cloud_runs/C109_quiver_Z3.json', 'w'), indent=1, default=str)
