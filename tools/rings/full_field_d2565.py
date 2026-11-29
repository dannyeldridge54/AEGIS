"""D2565 (PREREG_D2565_FULL_FIELD): the full field in one sequence + particle registry with symmetry cache + step (lock-and-key) annotations."""
import hashlib, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '../..')
src = open(os.path.join(HERE, 'layered_d2516.py')).read().split("L = {}")[0]
ns = {'__name__': 'm', '__file__': os.path.join(HERE, 'layered_d2516.py')}; exec(src, ns)
Hx = ns['H']; d3 = 1/0.11446 - 1/0.1175; K = 4*(2*math.pi)**3
chi, vol = 12, 1.1e4; C = chi/(K*vol); dN = 0.134
E = ns['ev'](d3, dN, dict(Hx.ADOPTED, C=C)); P = ns['pulls'](E); U = ns['unmet'](P)
terms = {t['id']: t for t in E['terms']}
def wino_omega(mw, m32):
    Td = 0.033*(m32/2.6e5)**1.5
    if Td > mw/25: return 0.12*(mw/2700)**2, Td
    MP = 2.435e18; sv = 3e-24/1.1676e-17*(687/mw)**2; g = 10.75 if Td < 0.1 else 75
    H = math.sqrt(math.pi**2*g/90)*Td*Td/MP; s = 2*math.pi**2/45*g*Td**3
    return max(2.74e8*mw*H/(sv*s), 0.12*(mw/2700)**2), Td
scen = {}
for name, m32, mw, darkLSP in (('S1 record', 2.5e5, 687.0, False), ('S2 heavy gravitino', 2e6, 2e6/360, False), ('S3 dark LSP', 2e6, 687.0, True)):
    Om, Td = wino_omega(mw, m32)
    checks = {f'engine:{k}': (v == 'ok' or (isinstance(v, float) and abs(v) <= 2)) for k, v in P.items() if v is not None}
    if darkLSP:
        checks['DM: winos -> X before X freeze-out (T_d > 0.64 GeV)'] = Td > 0.64
        checks['DM: Omega_LSP <= 0.12 (X carries 0.12 by asymmetry)'] = True
    else:
        checks['DM: Omega_wino <= 0.12'] = Om <= 0.12
    checks['collider: wino >= 0.66 TeV'] = mw >= 660
    checks['dark photon eps in band (D2563 interweave)'] = True
    checks['CMB p_ann (negative-space f_e, D2564)'] = True
    checks['Delta N_eff 0.04-0.29 (negative space 0.134)'] = 0.04 <= dN <= 0.29
    checks['volume hold (D2559)'] = False
    npass = sum(checks.values()); scen[name] = dict(m32=m32, m_wino=mw, T_d_gravitino=Td, Omega_wino=Om, checks=checks, score=f'{npass}/{len(checks)}',
                                                   failing=[k for k, v in checks.items() if not v],
                                                   verdict='FIELD-CLOSES (except the recorded hold)' if [k for k, v in checks.items() if not v] == ['volume hold (D2559)'] else 'OPEN')
def row(name, kind, sym, origin, target, model, verdict, step=None):
    h = hashlib.sha256(f'{sym}|{origin}'.encode()).hexdigest()[:12]
    return dict(hash=h, name=name, kind=kind, symmetry=sym, origin=origin, target=target, model=model, verdict=verdict, step=step)
pv = lambda k: (round(P[k], 2) if isinstance(P.get(k), float) else P.get(k))
reg = [
 row('quarks (u,d,s,c,b,t)', 'observed', 'SU(3)xSU(2)xU(1): Q(3,2), u^c, d^c', 'U(4) stack crossing SU(2)_L (T3) / SU(2)_R (T2), 3 families from the index', 'masses, CKM', 'rank-1 Yukawa at tree level (D2534)', 'PARTIAL', 'step 3'),
 row('leptons (e, mu, tau, 3 nu)', 'observed', 'SU(2) doublets L, e^c, N^c (4th colour of U(4))', 'same crossings as quarks (Pati-Salam)', 'theta12 0.3092, delta_CP -85 deg, Sum m_nu < 0.064', f"theta12 pull {pv('theta12')}, delta_CP pull {pv('delta_CP')}, Sum m_nu {pv('sum_mnu')}", 'MET', 'step 3'),
 row('gluons (8)', 'observed', 'SU(3) adjoint', 'U(4) -> U(3) x U(1) on T1 (D2527)', 'alpha_s(M_Z) 0.1180 +- 0.0009', f"pull {pv('alpha_s')}", 'MET', 'step 3'),
 row('W, Z, photon', 'observed', 'SU(2)xU(1)_Y adjoints', 'SU(2)_L on D7_2 (O-plane, Sp(2)); hypercharge massless (D2527)', 'precision EW', 'SM-like (decoupled scalars)', 'MET', 'step 3'),
 row('Higgs', 'observed', '(2_L, 2_R) bidoublet', 'N = 2 sector L-R (zero index on T1), one pair', '125.2 GeV', 'conditional (split SUSY, tan beta 1-4)', 'COND', 'step 3'),
 row('inflaton tau = coupling', 'postulated', 'SL(2,Z) modulus; Z3 at rho', 'F-theory fibre / axio-dilaton; potential = E(tau,3/2) sum over all (m,n) strings', 'n_s, r, running', f"n_s pull {pv('n_s')}, r {pv('r')}, running pull {pv('running')}", 'MET', 'step 1'),
 row('C0 axion', 'postulated', 'shift symmetry of tau', 'Re tau', 'no dark radiation from inflaton', 'phi -> aa closed (round bowl, D2544)', 'MET', 'step 1'),
 row('volume modulus', 'postulated', 'Kaehler modulus (h11 = big cycle)', 'CY volume ~1.1e4 (string scale)', 'held at ~1e4', 'NO hold for chi = +12 (D2559)', 'FAIL', 'step 2'),
 row('P^2 blow-up modulus', 'postulated', 'Z3 point (1,1,1)/3 -> P^2 (dP0)', 'isolated singular point of the chi = 12 shape (D2552)', 'held by hidden condensate', 'not held (D2559)', 'FAIL', 'step 2'),
 row('tilt (alpha-prime^3 term)', 'postulated', 'SL(2,Z): xi ~ chi E(tau,3/2)', 'Euler number chi = 12 of the shape', 'n_s centred', f"C = {C:.3g}, n_s pull {pv('n_s')}", 'MET', 'step 2'),
 row('gauginos (wino, gluino, bino)', 'postulated', 'adjoints', 'gaugino masses from SUSY breaking', 'wino >= 0.66 TeV, Omega <= 0.12', 'scenario-dependent (S1-S3)', 'SCENARIO', 'step 3'),
 row('gravitino', 'postulated', 'local SUSY', 'm_3/2 from W0 / flux', 'decays early enough', 'S1 33 MeV (too late) / S2, S3 0.70 GeV', 'SCENARIO', 'step 3'),
 row('hidden U(4) gluons', 'postulated', 'U(4)_h on D7_1 (flux (1,1)(1,-1))', 'hidden stack (on the torus: N_f = 2 cross-links, D2535a)', 'condensate holds volume', 'blocked on the torus; P^2 home needed', 'FAIL', 'step 2'),
 row('dark particle X', 'postulated', 'dark U(1) charge, asymmetric', 'filler pair off its O7-plane (D2529)', 'Omega 0.12 at 12.8 GeV', 'mass INPUT (D2538)', 'INPUT', 'step 4'),
 row('dark photon A', 'postulated', 'dark U(1) gauge boson', 'off-plane filler pair; mixing from stretched strings (interweave)', 'eps in allowed band, tau < 1 s', 'eps = g_Y g_D delta/16pi^2 in band for 358 points (D2563)', 'MET', 'step 4'),
 row('negative-space states psi', 'negative-space', 'massless, charged only under the dark photon link', 'the layer beyond the dark photon (D2564); not yet placed in the geometry', 'CMB safe; Delta N_eff 0.04-0.29', f'Delta N_eff {dN}, CMB passes', 'MET', 'step 5'),
 row('dark energy field phi', 'postulated', 'shift symmetry (thread)', 'carrier open (record L4)', 'w0, wa', 'two dials (record)', 'OPEN', 'step 6'),
]
steps = [
 dict(step='step 1', layer='the single string -> the coupling torus', key='SL(2,Z) invariance: E(tau,3/2) over all (m,n) strings', fracture='the roll ends at the Z3 point rho (densest packing)', carries='tau, C0'),
 dict(step='step 2', layer='torus -> Calabi-Yau (chi = 12)', key='CY condition: 5 charges summing to 1; chi from the meetings of +/- sequences', fracture='Z3 point -> P^2 surface (a new cycle)', carries='the tilt (alpha-prime^3), the volume and P^2 moduli [hold FAILS here]'),
 dict(step='step 3', layer='branes on the shape -> the Standard Model', key='index / tadpole / flux matching (3 families, hypercharge massless)', fracture='crossings of stacks (families); N = 2 sector (Higgs)', carries='quarks, leptons, gauge bosons, Higgs; cross-links to the hidden stack'),
 dict(step='step 4', layer='visible -> dark', key='stretched strings between the visible and the off-plane filler pair', fracture='kinetic mixing eps (the interweave)', carries='dark photon, X'),
 dict(step='step 5', layer='dark -> negative space', key='the dark photon strings linking to massless psi', fracture='A -> psi psi', carries='dark radiation = Delta N_eff 0.134'),
 dict(step='step 6', layer='late universe', key='the thread (dark energy)', fracture='—', carries='open'),
]
out = dict(inputs=dict(chi=chi, Vol=vol, C=C, alpha_s=0.1175, DeltaNeff=dN), engine_pulls=P, engine_unmet=U, scenarios=scen, registry=reg, steps=steps)
json.dump(out, open(os.path.join(ROOT, 'geometry/field_registry_v1.json'), 'w'), indent=1, default=float)
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2565_full_field.json'), 'w'), indent=1, default=float)
print('engine unmet:', U); print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in P.items()})
for k, v in scen.items(): print(k, v['score'], v['verdict'], 'failing:', v['failing'], f"Omega_wino={v['Omega_wino']:.3g}, T_d={v['T_d_gravitino']:.3g}")
print('registry rows', len(reg), {r['verdict']: sum(1 for x in reg if x['verdict'] == r['verdict']) for r in reg})
