"""The field tree. 'built' = has an engine here; 'stub' = interface declared, physics still in older scripts or not yet built; 'hypothesis' = Danny's ideas, never promoted without a locked test with a null."""
from ..registry import Field, Goalpost, register
from .. import constants as K
register(Field('universe', None, status='built', notes='root; observer point = visible centre V (D2576)'))
# epochs (zoom level 1)
register(Field('inflation', 'universe', dials=dict(r=4e-4, A_s=2.10e-9), status='stub', notes='tau-fibre plateau E(tau,3/2); layered_d2516 engine (n_s, r, running)'))
register(Field('reheating', 'universe', dials=dict(T_rh=K.T_RH), status='built', notes='fields/decays.py (inflaton decay)'))
register(Field('moduli', 'universe', status='built', notes='holds of the compact space'))
register(Field('nucleosynthesis', 'universe', status='stub', notes='BBN via the visible-engine windows (D2589); next: an explicit network (D/H, Y_p, Li)'))
register(Field('late_universe', 'universe', status='stub', notes='dark energy thread, w0-wa (D2323)'))
# moduli sector (zoom level 2)
register(Field('volume', 'moduli', status='built', notes='fields/volume.py: two-term hold + Minkowski uplift (D2603b)',
               goalposts=[Goalpost('held_during_inflation', lambda o: o.get('held', False), 'D2603/D2604/D2605')]))
register(Field('volume_release', 'volume', status='built', notes='fields/release.py: Route-1 Kahler bond release; reproduces D2605 exactly (D2613); response curve D2614 (S4 heavy end 3%)'))
register(Field('visible_cycle', 'moduli', status='stub', notes='copy + visible E6/E8 racetrack (D2417/D2418, D2602a) — not yet a moving part'))
register(Field('fibre_tau', 'moduli', status='stub', notes='the rolling coupling; vacuum at rho (orbifold point)'))
register(Field('hidden_U4', 'moduli', status='stub', notes='hidden condensate, N_f = 2 (D2535a)'))
# four engines (zoom level 2, the field's two outer layers and centre)
for n, d in (('negative_space', 'N engine: dark-sector radiation 0.134'), ('dark_photon', 'D engine: mixing eps 8.1e-8'), ('visible', 'V engine: observer centre'), ('positive_space', 'P engine: volume / string scale')):
    register(Field(n, 'universe', status='stub', notes=d + ' (four_engine_d2576.py)'))
# particles (zoom level 3) — where the scalar field unfolds into matter
register(Field('proton', 'nucleosynthesis', status='stub', notes='QCD confinement; alpha_s threshold (D2316); zoom target: hadron masses from the gauge sector'))
register(Field('neutron', 'nucleosynthesis', status='stub', notes='n-p mass difference, lifetime (BBN input)'))
register(Field('electron', 'visible', status='stub', notes='lepton masses from the Koide/rung inputs (row F1)'))
register(Field('neutrinos', 'visible', status='stub', notes='seesaw, M1 ~ 1e11-1e12 GeV'))
register(Field('dark_matter', 'dark_photon', status='stub', notes='12.8 GeV asymmetric state (K1); wino withdrawn (D2596)'))
# hypotheses (never promoted without a locked test)
for h, d in (('H-quantum-antigravity', 'Danny 12:49: anti-gravity in the quantum layer — no test defined yet'),
             ('H-quantum-time', 'Danny 12:49: time-travel-like effects in the quantum layer — no test defined yet'),
             ('H-D2605-mirror', 'the hidden equal-and-opposite partner (seen: corr ~ -1 in D2605)'), ('H-D2606-centre', 'the central connection / straight thread'),
             ('H-D2607-helix', 'helix axis binding two strands'), ('H-D2608-zero-bracket', 'the (0) / flip per section (D2608, D2609)')):
    register(Field(h, 'universe', status='hypothesis', notes=d))
