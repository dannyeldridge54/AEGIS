"""Batch A (PREREG_D2315)."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, AEGIS)
os.chdir(AEGIS)
MP = 2.435e18
def a1():
    from tools.serapis_calc.pipeline import build
    from tools.janus_calc.core import Model, spectra3
    from tools.serapis_calc.nstar import Nstar
    out = {}
    for C in (1.1e-6, 1.25e-6):
        m, V, dV, p0 = build('serapis_e', C); M = Model(V, dV, p0, Nmax=4000); Ve = V(M.sol.sol(M.Nend)[0]); N = 50.0
        for _ in range(40):
            s = spectra3(M, N); ra = V(M.sol.sol(M.Nend - N)[0]) / Ve; N2 = Nstar(s['r'], ra, 8.94e8)
            if abs(N2 - N) < 1e-3: break
            N = N2
        s = spectra3(M, N2); out[str(C)] = dict(Nstar=N2, n_s=float(s['ns']), alpha_s=float(s['alpha_s']), beta_s=float(s['beta_s']))
    ok = all(abs(v['beta_s']) < 0.02 for v in out.values()); return dict(vals=out, verdict='LIMIT-OK' if ok else 'CHECK')
def a2():
    d = json.load(open('field_tests/results/YFORK/run2.json'))['runs']; N0 = d['0']['N_to_end']
    diffs = {k: v['N_to_end'] - N0 for k, v in d.items()}; Bd = max(abs(x) for x in diffs.values())
    dN = Bd * (1e-4 / 3e-2) ** 2; frac = (dN / 4.6e-5) ** 2
    return dict(diffs=diffs, bound_at_offset_0p03=Bd, dN_at_offset_1em4=dN, power_fraction=frac, verdict='PASS' if frac < 0.01 else 'FAIL')
def TR(Gamma, g): return (90 / (math.pi ** 2 * g)) ** 0.25 * math.sqrt(Gamma * MP)
def a4():
    Vinf = (4.9e15) ** 4; m = math.sqrt(Vinf) / (2 * MP); G = m ** 3 / MP ** 2; T = TR(G, 106.75)
    ok = 8.94e7 <= T <= 8.94e9 and T <= 3e9
    return dict(m_inflaton_GeV=m, Gamma_GeV=G, T_R_GeV=T, adopted=8.94e8, box=3e9, verdict='CONSISTENT' if ok else 'MISMATCH')
def a5():
    m = 2.6e5; G = m ** 3 / (4 * math.pi * MP ** 2); T = TR(G, 10.75); ratio = 2.5e-47 / ((math.pi ** 2 / 30) * 10.75 * (1e-3) ** 4)
    return dict(T_decay_GeV=T, lifetime_s=6.582e-25 / G, DE_over_rad_at_1MeV=ratio, verdict='PASS' if T > 5e-3 and ratio < 1e-3 else 'FAIL')
def a6():
    out = {}
    for M in (1e10, 1.84e11, 1e12):
        T = 1.66 * math.sqrt(106.75) * 4 * math.pi ** 3 * M ** 2 / MP; out[str(M)] = dict(T_dec_GeV=T, superpartners_in_bath=bool(T > 7e5))
    v = out[str(1.84e11)]['superpartners_in_bath']
    return dict(vals=out, verdict='MISS pending supersymmetric recount (12.8 GeV not self-consistent at M = M_N)' if v else 'non-SUSY count applies')
def a7():
    x = (80.4 / 2.5e5) ** 2; return dict(size=x, verdict='SM-equivalent' if x < 1e-4 else 'CHECK')
def run():
    out = dict(A1=a1(), A2=a2(), A3=dict(verdict='by reading: see note'), A4=a4(), A5=a5(), A6=a6(), A7=a7())
    json.dump(out, open('field_tests/results/d2315_batch_a.json', 'w'), indent=1, default=float)
    for k, v in out.items(): print(k, v['verdict'], {a: b for a, b in v.items() if a != 'verdict'})
if __name__ == '__main__': run()
