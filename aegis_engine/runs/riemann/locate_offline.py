"""D2633 follow-up: locate one off-line zero of Lambda(tau, s) for tau = 1.25 i (the axis point with 6 off-line zeros to T = 30),
to confirm the argument-principle count is a genuine zero and not numerics. Grid |Lambda| on sigma in [0.55, 1.6], t in [1, 30],
take local minima, polish with mpmath.findroot, report zeros with |Re s - 1/2| > 1e-3 and |Lambda| < 1e-12 relative."""
import json, mpmath as mp, epstein as E
mp.mp.dps = 30
tau = mp.mpc(0, 1.25)
S = [0.55 + 0.05*k for k in range(22)]; T = [1 + 0.25*k for k in range(117)]
G = {(i, j): abs(E.lam_v1(tau, mp.mpc(s, t))) for i, s in enumerate(S) for j, t in enumerate(T)}
mins = [(i, j) for (i, j), v in G.items() if 0 < i < len(S) - 1 and 0 < j < len(T) - 1
        and all(v <= G[(i + a, j + b)] for a in (-1, 0, 1) for b in (-1, 0, 1))]
found = []
for i, j in mins:
    try:
        z = mp.findroot(lambda s: E.lam_v1(tau, s), mp.mpc(S[i], T[j]))
        scale = abs(E.lam_v1(tau, mp.mpc(z.real + 0.2, z.imag)))
        if abs(z.real - 0.5) > 1e-3 and abs(E.lam_v1(tau, z)) < 1e-12*scale and 1 <= z.imag <= 30:
            found.append(dict(re=float(z.real), im=float(z.imag), residual=float(abs(E.lam_v1(tau, z))/scale)))
    except Exception: pass
uniq = []
for f in found:
    if all(abs(f['re'] - u['re']) + abs(f['im'] - u['im']) > 1e-6 for u in uniq): uniq.append(f)
out = dict(tau='1.25i', grid_minima=len(mins), offline_zeros=uniq)
json.dump(out, open('../../../field_tests/results/d2633a_offline_located.json', 'w'), indent=1); print(json.dumps(out, indent=1))
