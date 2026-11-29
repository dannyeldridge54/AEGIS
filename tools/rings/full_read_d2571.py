"""D2571 (PREREG_D2571_FULL_READ): full read of the stable field — particles, connections, condensation timeline."""
import json, math
MP = 2.435e18; HBAR = 6.582e-25; ALPHA = 1/137.036
def gstar(T): return 228.75 if T > 3e3 else (106.75 if T > 170 else (86.25 if T > 80 else (61.75 if T > 1 else (17.25 if T > 0.15 else (10.75 if T > 5e-4 else 3.36)))))
def T_decay(G):
    T = 1e3
    for _ in range(40): T = (90/(math.pi**2*gstar(T)))**0.25*math.sqrt(G*MP)
    return T
Vinf = 4.63e15**4; m_inf = math.sqrt(Vinf/(4*MP**2))
m32 = 2e6; Td32 = 0.033*(m32/2.6e5)**1.5
eps = 1e-6; mA = 1.0; aN = 1e-3; GA = (ALPHA*eps**2 + aN)*mA/3; TdA = T_decay(GA)
F = ['SU(3)', 'SU(2)', 'U(1)_Y', 'dark U(1)', 'hidden U(4)', 'negative-space link', 'gravity/moduli']
P = [  # name, kind, mass GeV, mass tag, connections, origin, event, T_event GeV, event tag
 ('inflaton tau', 'postulated', m_inf, 'estimate (round bowl at rho)', ['gravity/moduli', 'SU(3)', 'SU(2)', 'U(1)_Y'], 'F-theory fibre; E(tau,3/2) over all strings', 'inflation ends, reheats', 8.9e8, 'record T_R (I12)'),
 ('C0 axion', 'postulated', m_inf, 'equal to inflaton (round bowl)', ['gravity/moduli'], 'Re tau', 'decays with the inflaton (phi -> aa closed)', 8.9e8, 'record'),
 ('hidden U(4) gluons', 'postulated', None, 'confine at Lambda_h', ['hidden U(4)'], 'hidden stack (torus: blocked; P^2 home needed)', 'confinement -> glueballs', 3e14, 'record 1e14-1e15 (D2529/30)'),
 ('volume modulus', 'postulated', None, 'UNKNOWN (hold fails, D2559)', ['gravity/moduli'], 'CY volume 1.1e4', 'held / decays', None, 'open'),
 ('P^2 blow-up modulus', 'postulated', None, 'UNKNOWN (hold fails)', ['gravity/moduli', 'hidden U(4)'], 'Z3 point -> P^2', 'held by condensate', None, 'open'),
 ('negative-space psi', 'negative-space', 0.0, 'massless', ['negative-space link'], 'beyond the dark photon (D2564)', 'dark sector decouples from visible', 3e3, 'above superpartners (D2564 assumption)'),
 ('gluino', 'postulated', 4.93e3, 'engine (record)', ['SU(3)'], 'U(3) gaugino', 'freeze-out / decays', 4.93e3/20, 'x_f = 20'),
 ('wino', 'postulated', 687.0, 'engine forward test', ['SU(2)'], 'SU(2)_L gaugino (non-AMSB in S3)', 'freeze-out, then decays into X', 687/20, 'x_f = 20'),
 ('gravitino', 'postulated', m32, 'S3', ['gravity/moduli'], 'local SUSY', 'decays (winos -> X)', Td32, 'computed'),
 ('squarks, sleptons', 'postulated', m32, '~m_3/2 (S3)', ['SU(3)', 'SU(2)', 'U(1)_Y'], 'scalar superpartners', 'decay early', m32/20, 'order of magnitude'),
 ('top quark', 'observed', 172.6, 'PDG input', ['SU(3)', 'SU(2)', 'U(1)_Y'], 'U(4)-SU(2) crossings (rank-1 Yukawa: the heavy one)', 'annihilates / decays', 172.6/20, 'standard'),
 ('W, Z', 'observed', 85.0, 'PDG (80.4/91.2)', ['SU(2)', 'U(1)_Y'], 'SU(2)_L on the O7-plane', 'massive at EW breaking', 160.0, 'standard (lattice)'),
 ('Higgs', 'observed', 125.2, 'PDG; model conditional', ['SU(2)', 'U(1)_Y'], 'L-R N = 2 sector', 'electroweak symmetry breaking (vev)', 160.0, 'standard'),
 ('dark particle X', 'postulated', 12.8, 'INPUT (asymmetric)', ['dark U(1)'], 'off-plane filler pair', 'freeze-out (asymmetric relic)', 12.8/25, 'x_f = 25'),
 ('dark photon A', 'postulated', mA, 'chosen 1 GeV (band 0.3-12.8)', ['dark U(1)', 'U(1)_Y', 'negative-space link'], 'off-plane pair; eps from stretched strings', 'decays to psi (and e+e- at eps^2)', TdA, f'computed, eps {eps}, alpha_N {aN}'),
 ('b, c quarks; tau', 'observed', 3.0, 'PDG (4.18, 1.27, 1.777)', ['SU(3)', 'SU(2)', 'U(1)_Y'], 'crossings (light families need corrections)', 'annihilate', 3.0/20, 'standard'),
 ('gluons -> hadrons', 'observed', 0.0, 'massless gauge', ['SU(3)'], 'U(4) -> U(3) x U(1)', 'QCD confinement', 0.155, 'standard (lattice)'),
 ('muon', 'observed', 0.1057, 'PDG', ['SU(2)', 'U(1)_Y'], 'crossings', 'annihilates', 0.1057/20, 'standard'),
 ('neutrinos', 'observed', 0.0588/3, 'Sum 0.0588 eV (model)', ['SU(2)', 'U(1)_Y'], 'L doublets + N at the i knot', 'decouple', 1.0e-3, 'standard'),
 ('electron', 'observed', 5.11e-4, 'PDG', ['SU(2)', 'U(1)_Y'], 'crossings', 'e+e- annihilation heats photons', 5.11e-4/3, 'standard'),
 ('nuclei (BBN)', 'observed', 0.938, 'proton', ['SU(3)', 'U(1)_Y'], 'bound states', 'deuterium bottleneck / BBN', 7e-5, 'standard'),
 ('photon / atoms', 'observed', 0.0, 'massless', ['U(1)_Y'], 'hypercharge massless (D2527)', 'recombination', 2.6e-10, 'standard (0.26 eV)'),
 ('dark energy field phi', 'postulated', None, 'extremely light', ['gravity/moduli'], 'carrier open', 'thaws today', 2.35e-13, 'T_CMB today'),
]
rows = []
for n, k, m, mt, con, org, ev, T, tt in P:
    rows.append(dict(name=n, kind=k, mass_GeV=m, mass_tag=mt, connections={f: (f in con) for f in F}, origin=org, event=ev, T_event_GeV=T, event_tag=tt))
tl = sorted([r for r in rows if r['T_event_GeV'] is not None], key=lambda r: -r['T_event_GeV'])
seq = {r['name']: r['T_event_GeV'] for r in rows}
known = [seq['Higgs'] > seq['gluons -> hadrons'] > seq['neutrinos'] > seq['nuclei (BBN)'] > seq['photon / atoms']]
s3 = Td32 > 12.8/20
out = dict(inflaton_mass_GeV=m_inf, gravitino_decay_T=Td32, darkphoton_decay_T=TdA, S3_gravitino_before_X_freezeout=s3, known_sequence_ok=all(known), timeline=tl, all_particles=rows, fields=F,
           unknown=[r['name'] for r in rows if r['T_event_GeV'] is None], verdict='CONSISTENT' if all(known) and s3 else 'CONTRADICTION')
json.dump(out, open('geometry/field_timeline_v1.json', 'w'), indent=1, default=float); json.dump(out, open('field_tests/results/d2571_full_read.json', 'w'), indent=1, default=float)
print('inflaton mass', f'{m_inf:.3g}', 'gravitino decay T', f'{Td32:.3g}', 'A decay T', f'{TdA:.3g}', 'S3 ordering', s3, 'known sequence', all(known), out['verdict'])
for r in tl: print(f"{r['T_event_GeV']:10.3g} GeV  {r['name']:22s} {r['event']:45s} via {[f for f, v in r['connections'].items() if v]}")
print('unknown:', out['unknown'])
