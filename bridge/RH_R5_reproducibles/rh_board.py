"""Riemann on the Potter's Wheel: every equation in the ladder is a wheel on one board."""
import json, math, os, sys
import numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'cubemind_jobs/wheels'))
import wheel_engine as W, epstein as E
dims = {}
B = W.Board(dims)
# equation wheels (as written)
B.add('RH1 knot split', 'E_rho = 6*(sqrt(3)/2)^s*Z*L', 'DERIVED', 'E(rho,s) = 6 (sqrt3/2)^s zeta L(chi_-3); D2629')
B.add('RH2 zero count', 'Nz = T/(2*π)*ln(T/(2*π*e)) + 7/8', 'DERIVED', 'Riemann-von Mangoldt smooth count')
B.add('RH3 GUE spacing', 'p = 32/π^2*sp^2*exp(-4*sp^2/π)', 'CONDITIONAL', 'Wigner surmise; R1 tests it')
B.add('RH4 Montgomery pair', 'R2 = 1 - (sin(π*u)/(π*u))^2', 'CONDITIONAL', 'pair correlation; R2')
B.add('RH5 Epstein N', 'NE = T/(2*π)*ln(T/(2*π*e)) + 7/8 + T/(2*π)*ln(q*T/(2*π*e))', 'DERIVED', 'zeta + L(chi_-q) count at a knot; D2634 PASS (rho 11 vs 11.5, i 13 vs 12.9)')
B.add('RH6 gamma amplification', 'amp = exp(π*T/2)', 'DERIVED', 'why lattice sums lose digits at height T (D2631)')
# engine wheels
def epstein_wheel(tx, ty, sig, t):
    v = E.E_v2(mp.mpc(tx, ty), mp.mpc(sig, t)); return dict(E_re=float(mp.re(v)), E_im=float(mp.im(v)))
B.add('RH7 Epstein E(tau,s)', engine=W.memoize(W.EngineWheel('RH7 Epstein E(tau,s)', ['tx', 'ty', 'sig', 't'], ['E_re', 'E_im'], epstein_wheel)), status='DERIVED', note='Chowla-Selberg V2; triangulated with the knot split to 1e-17 (D2631)')
def line_zeros(tx, ty, T):
    tau = mp.mpc(tx, ty); ts = np.arange(1.0, T, 0.05); sg = []
    for t in ts:
        v = E.E_v2(tau, mp.mpc(0.5, t))*mp.pi**(-mp.mpc(0.5, t))*mp.gamma(mp.mpc(0.5, t)); sg.append(float(mp.re(v)))
    return dict(on_line=int(sum(1 for a, b in zip(sg, sg[1:]) if a*b < 0)))
B.add('RH8 zeros on the line', engine=W.memoize(W.EngineWheel('RH8 zeros on the line', ['tx', 'ty', 'T'], ['on_line'], line_zeros)), status='OPEN', note='sign changes of the completed Lambda on Re s = 1/2 (R3b)')
B.set(q=3, s=1.5, Z=float(mp.zeta(1.5)), L=float(mp.dirichlet(1.5, [0, 1, -1])), T=30.0, sp=1.0, u=0.5, tx=-0.5, ty=math.sqrt(3)/2, sig=1.5, t=0.0)
s1 = B.spin(); out = dict(spin={k: v for k, v in s1['outputs'].items()}, unspun=s1['unspun'], links=[(l['src'].split()[0], l['dst'].split()[0], l['via'], l['kind']) for l in B.links()])
# compass on the board's core: knot split wheel vs Epstein engine wheel vs the v6 number
out['compass_E_rho_3_2'] = dict(V1_knot_split=s1['outputs']['RH1 knot split']['E_rho'], V2_epstein_engine=s1['outputs']['RH7 Epstein E(tau,s)']['E_re'], V3_v6=8.89274510040)
# zero count wheel vs RH8 at the knot (T = 30): smooth count of zeta + L should match sign changes
B.set(T=30.0); out['RH8_rho_T30'] = B.spin()['outputs'].get('RH8 zeros on the line')
B.set(tx=0.0, ty=1.0); out['RH8_i_T30'] = B.spin()['outputs'].get('RH8 zeros on the line')
B.set(tx=0.2, ty=1.1); out['RH8_offknot_0.2+1.1i_T30'] = B.spin()['outputs'].get('RH8 zeros on the line')
out['RH5_count_T30'] = 30/math.pi*math.log(30/(2*math.pi*math.e)) + 1
out['tilt'] = {k: v for k, v in W.tilt([B.wheels[n] for n in ('RH1 knot split', 'RH2 zero count', 'RH6 gamma amplification')], dict(B.values)).items()}
B.save(os.path.join(ROOT, 'field_tests/results/rh_board.json'))
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/rh_board_spin.json'), 'w'), indent=1, default=str)
for k, v in out.items(): print(k, v)
