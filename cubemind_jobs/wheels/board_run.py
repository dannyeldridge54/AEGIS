"""Round 3: all 22 goalposts on one board, with the control panel. Run from the AEGIS repo root (U4 uses the repo's n_s engine)."""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wheel_engine as W
HERE = os.path.dirname(os.path.abspath(__file__)); out = {}

# ---- the repo's own n_s evaluator as an engine wheel (U4): C in -> n_s, running out
R = 'tools/rings'; src = open(os.path.join(R, 'four_engine_d2576.py')).read().split('F, itF =')[0]
E = {'__name__': 'm', '__file__': os.path.join(R, 'four_engine_d2576.py')}; exec(src, E)
d3 = 1/E['AS0'] - 1/E['DIALS']['alpha_s']
def u4(C, dN_eff):
    t = {x['id']: x for x in E['ns']['ev'](d3, dN_eff, dict(E['Hx'].ADOPTED, C=C))['terms']}
    return dict(n_s=t['n_s']['ours'], running=t['running']['ours'])
U4 = W.EngineWheel('U4 n_s, r, running', ['C', 'dN_eff'], ['n_s', 'running'], u4)

dims = {'chi': {}, 'Vol': {}, 'W0': {}, 'g_s': {}, 'C_K': {}, 'M_P': {'GeV': 1}, 'm32': {'GeV': 1}, 'm_vol': {'GeV': 1},
        'T_rh': {'GeV': 1}, 'm_inf': {'GeV': 1}, 'eps': {}, 'Br_N': {}, 'k_B': {}, 'r_mod': {}, 'Ginf': {'GeV': 1}, 'Gphi': {'GeV': 1}}
B = W.Board(dims)
G = [  # (name, equation or None, mark, note)  — marks are the board's, as reproduced this afternoon
 ('U1 knots/plateau', None, 'DERIVED', 'A1-A6; reproduced'),
 ('U2 founding step B1', None, 'OPEN', 'species-scale derivation'),
 ('U3 tilt', 'C = χ/(4(2π)³·Vol)', 'CONDITIONAL', 'D2615 reproduced'),
 ('U4 n_s, r, running', 'ENGINE', 'DERIVED', 'D2556/D2615 reproduced'),
 ('U5 volume mode', 'm_vol = 0.348·m32/√(Vol)', 'CONDITIONAL', 'D2617; beta from K(T_b,X) owed'),
 ('U6 hold alignment', None, 'REQUIREMENT', '<=2%..40% (D2614)'),
 ('U7 visible cycle', None, 'DECOUPLED', 'mass ratio >= 169 (D2617)'),
 ('U8 two couplings', None, 'OPEN', 'F-theory/dilaton split'),
 ('U9 gravitino', 'm32 = C_K·W0·M_P/Vol', 'CONDITIONAL', 'window 2.7e12-9.9e14 GeV (D2616)'),
 ('U10 ΔN_eff (modulus)', 'dN_mod = 1.65·r_mod·√(Ginf/Gphi)', 'CONDITIONAL', 'Z-mid predictor D2621'),
 ('U11 baryogenesis', 'Y_B = k_B·eps·Br_N·T_rh/m_inf', 'REQUIREMENT', 'proportionality only; k_B not fixed'),
 ('U12 Higgs Z', None, 'OPEN', 'magnetised-D7 Kahler metric'),
 ('U13 m_h', None, 'CONDITIONAL', '1706.00013'),
 ('U14 alpha_s threshold', None, 'CONDITIONAL', 'D2316'),
 ('U15 hidden condensate', None, 'OPEN', 'del Pezzo hidden stack'),
 ('U16 families', None, 'INPUT', 'corrections owed'),
 ('U17 dark matter', 'nX_B = 11/28', 'CONDITIONAL', 'holds if T_dec < T_rh'),
 ('U18 dark energy', None, 'OPEN', 'carrier'),
 ('U19 BBN', None, 'CONDITIONAL', 'PASS via ΔN_eff pulls; network owed'),
 ('U20 proton', None, 'STUB', 'lattice-informed estimate'),
 ('U21a Hodge counter', None, 'OPEN', 'blocks chi 18 + P^2 candidate'),
 ('U21 one fold', None, 'OPEN', 'explicit CY/F-theory'),
]
t = time.time()
for name, eq, mark, note in G:
    B.add(name, None if eq == 'ENGINE' else eq, mark, note, engine=U4 if eq == 'ENGINE' else None)
out['build_seconds'] = time.time() - t
C_K = math.sqrt(0.23/(8*math.pi)); M_P = 2.435e18; Vol = 1.111e4
B.set(chi=12, Vol=Vol, C_K=C_K, M_P=M_P, W0=1e14*Vol/(C_K*M_P), dN_eff=0.134)   # W0 chosen so m3/2 = 1e14 (inside the window); not derived
B.freeze('chi', 'M_P', 'C_K')   # topology and constants: not dials to turn

s = B.spin(); out['spin'] = dict(outputs=s['outputs'], unspun=s['unspun'])
out['n_s_check'] = dict(n_s=s['outputs']['U4 n_s, r, running']['n_s'], ref=0.9727437309422414)
out['links'] = B.links()
out['shadow'] = B.shadow_all()
out['tilt'] = {k: v for k, v in B.tilt().items() if k != 'J'}

# switches: strings off -> what still spins?
B.switch(auto_strings=False); out['strings_off_spun'] = sorted(B.spin()['outputs']); B.switch(auto_strings=True)
# add/remove/swap demo: swap U10 to its other written form (D2619 Z-mid, T_rh/T_R) and back
B.swap('U10 ΔN_eff (modulus)', 'dN_mod = 1.65·r_mod·T_rh/T_R'); out['swap_inputs'] = B._io('U10 ΔN_eff (modulus)')[0]
B.swap('U10 ΔN_eff (modulus)', 'dN_mod = 1.65·r_mod·√(Ginf/Gphi)')
# save / load round trip
p = B.save(os.path.join(HERE, 'goalpost_board.json')); B2 = W.Board.load(p, engines={U4.name: U4})
out['save_load_same_spin'] = B2.spin()['outputs'] == B.spin()['outputs']

# units fixer: drop M_P from the gravitino wheel on purpose
out['units_fix'] = W.units_fix('m32 = C_K·W0/Vol', dims, {'M_P': {'GeV': 1}})
out['units_ok'] = W.units_fix('m32 = C_K·W0·M_P/Vol', dims, {'M_P': {'GeV': 1}})

# sums and logs: hide U4's gap rule N* = N0 + (1/3) ln T_rh (D2619) in noisy data with a decoy dial
rng = np.random.default_rng(11); n = 80
T = 10**rng.uniform(6, 12, n); dec = rng.uniform(0.5, 2, n)
y = 50 + (1/3)*np.log(T) + rng.normal(0, 0.02, n)
t = time.time(); rs = W.reverse_sums(np.c_[T, dec], y, ['T_rh', 'decoy'], sigma=0.02); out['sums'] = dict(seconds=time.time()-t, **rs)
out['sums_coeff_form'] = W.recognise_constant(rs['coefficients'][1])
out['sums_null'] = W.reverse_sums(np.c_[T, dec], rng.normal(55, 1, n), ['T_rh', 'decoy'], sigma=0.02)

json.dump(out, open(os.path.join(HERE, 'board_run_results.json'), 'w'), indent=1, default=str)
print('build', round(out['build_seconds'], 2), 's')
print('spun', sorted(s['outputs'])); print('unspun', s['unspun'])
print('n_s', out['n_s_check'])
print('links', [(l['src'].split()[0], l['dst'].split()[0], l['via'], l['kind']) for l in out['links']])
print('load-bearing', {k: v for k, v in out['shadow'].items() if v['stops']})
print('tilt', out['tilt']['singular'], 'stiffest', out['tilt']['stiffest'], 'sloppiest', out['tilt']['sloppiest'])
print('strings off ->', out['strings_off_spun']); print('swap', out['swap_inputs'], '| save/load same', out['save_load_same_spin'])
print('units', out['units_fix'], out['units_ok'])
print('sums', rs['equation'], rs['verdict'], rs['look_elsewhere_p'], round(out['sums']['seconds'], 2), 's', rs['candidates'], 'candidates')
print('coef', out['sums_coeff_form']); print('null', out['sums_null']['equation'], out['sums_null']['verdict'], out['sums_null']['look_elsewhere_p'])
