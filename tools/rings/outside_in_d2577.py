"""D2577 (PREREG_D2577_OUTSIDE_IN)."""
import hashlib, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '../..')
g = {'__file__': os.path.join(HERE, 'four_engine_d2576.py'), '__name__': 'fe'}
exec(open(os.path.join(HERE, 'four_engine_d2576.py')).read().split("F, itF = run(")[0], g)
N, D, P, V, DIALS, KEYS, XI = g['N'], g['D'], g['P'], g['V'], g['DIALS'], g['KEYS'], g['XI']
ref = json.load(open(os.path.join(ROOT, 'field_tests/results/d2576_four_engine.json')))['forward']['fixed_point']
# A. outside-in: two branches from the outer layers meet at the centre
s = dict(DIALS); s = N(s); s = D(s)       # branch L: negative space -> dark photon
s = P(s)                                   # branch R: positive space
s = V(s)                                   # centre (visible + observer point)
A = {k: dict(outside_in=s[k], d2576=ref[k], rel=abs(s[k]/ref[k] - 1) if ref[k] else abs(s[k])) for k in KEYS}
A_ok = all(v['rel'] < 1e-9 for v in A.values())
# volume-modulus mass estimate from the two-term balance: canonical phi = sqrt(2/3) ln Vol, m^2 = (3/2) Vol^2 V''(Vol); units m_3/2 = W0/Vol (overall normalisation flagged)
def Vv(x, W0=1.0): return W0**2*(-(3*XI/4)/x**3 + DIALS['c']/x**(10/3))
x0 = s['Vol']; h = 1e-4*x0; Vpp = (Vv(x0 + h) - 2*Vv(x0) + Vv(x0 - h))/h**2
k_mod = math.sqrt(max(1.5*x0**2*Vpp, 0))/(1/x0)*math.sqrt(x0)   # m_vol / (m_3/2/sqrt(Vol))
m32 = 2e6; m_vol = k_mod*m32/math.sqrt(x0)
TR_vol = (14e-3)*(m_vol/2.6e5)**1.5   # D2541 scaling from its lightest row (13.5-41.5 MeV at 2.6e5 GeV), lower end
# B. registry v2
tl = json.load(open(os.path.join(ROOT, 'geometry/field_timeline_v1.json')))
reg = []
for r in tl['all_particles']:
    r = dict(r)
    if r['name'] == 'negative-space psi': r['numbers'] = dict(DeltaNeff=s['dN'], g_dec=DIALS['g_dec'], source='D2576/D2577 computed')
    if r['name'] == 'dark photon A': r['numbers'] = dict(eps=s['eps'], f_ee=s['f_e'], cmb_p=s['p_ann'], source='computed (alpha_D 0.01, delta 1e-4, alpha_N 1e-3 chosen)')
    if r['name'] == 'volume modulus':
        r['mass_GeV'] = m_vol; r['mass_tag'] = 'ESTIMATE m ~ k m_3/2/sqrt(Vol), k = %.3g (normalisation flagged)' % k_mod; r['T_event_GeV'] = TR_vol; r['event'] = 'decays (reheats)'; r['event_tag'] = 'scaled from D2541'
        r['numbers'] = dict(Vol=s['Vol'], M_s=s['M_s'], c=DIALS['c'], xi=-XI)
    if r['name'] == 'inflaton tau': r['numbers'] = dict(n_s=s['n_s'], running=s['running'])
    r['hash'] = hashlib.sha256((str(r['connections']) + r['origin']).encode()).hexdigest()[:12]; reg.append(r)
# D. connection graph + prime catalogue
layer_of = {'negative-space psi': 'L1 negative space', 'dark photon A': 'L2 dark photon', 'dark particle X': 'L2 dark photon',
            'inflaton tau': 'L4 inner (string/scalar)', 'C0 axion': 'L4 inner (string/scalar)', 'volume modulus': 'L4 inner (string/scalar)', 'P^2 blow-up modulus': 'L4 inner (string/scalar)',
            'hidden U(4) gluons': 'L4 inner (string/scalar)', 'dark energy field phi': 'L4 inner (string/scalar)', 'gravitino': 'L4 inner (string/scalar)'}
order = ['L1 negative space', 'L2 dark photon', 'L3 centre (visible + observer)', 'L4 inner (string/scalar)', 'L5 positive space (loop layer; no particle yet)']
isprime = lambda n: n > 1 and all(n % k for k in range(2, int(n**0.5) + 1))
cum_pts, cum_edges, rows = set(), 0, []
for L in order:
    parts = [r for r in reg if layer_of.get(r['name'], 'L3 centre (visible + observer)') == L] if not L.startswith('L5') else []
    fields = {f for r in parts for f, v in r['connections'].items() if v}
    edges = sum(sum(r['connections'].values()) for r in parts)
    if L.startswith('L5'): fields = {'gravity/moduli'}; edges = 1   # the positive layer couples to the volume (one string, gravity/moduli)
    cum_pts |= {r['name'] for r in parts} | fields; cum_edges += edges
    row = dict(layer=L, particles=len(parts), fields=len(fields), points=len(parts) + len(fields), strings=edges, ends=2*edges, plus_ends=edges, minus_ends=edges,
               cum_points=len(cum_pts), cum_strings=cum_edges, cum_ends=2*cum_edges)
    row['prime'] = {k: isprime(v) for k, v in row.items() if isinstance(v, int) and k != 'plus_ends' and k != 'minus_ends'}
    rows.append(row)
seq = [r['cum_points'] for r in rows]
lat = [dict(pulse=p['pulse'], strings=p['strings_V'], plus=p['strings_V']//2, minus=p['strings_V']//2) for p in json.load(open(os.path.join(ROOT, 'field_tests/results/d2568_pulse_uncapped.json')))['pulses']]
out = dict(A_outside_in=A, A_pass=A_ok, volume_modulus=dict(k=k_mod, mass_GeV=m_vol, T_decay_GeV=TR_vol, BBN_safe=TR_vol > 5e-3, moduli_bound_30TeV=m_vol >= 3e4),
           connection_layers=rows, cum_points_sequence=seq, has_3_4_5=any(seq[i:i+3] == [3, 4, 5] for i in range(len(seq))), lattice_string_ends=lat)
json.dump(dict(registry=reg, fixed_point={k: s[k] for k in KEYS}, volume_modulus=out['volume_modulus']), open(os.path.join(ROOT, 'geometry/field_registry_v2.json'), 'w'), indent=1, default=float)
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2577_outside_in.json'), 'w'), indent=1, default=float)
print('A pass', A_ok, max(v['rel'] for v in A.values()))
print('volume modulus: k', round(k_mod, 3), 'mass', f'{m_vol:.3g}', 'GeV, decays ~', f'{TR_vol*1e3:.3g}', 'MeV', 'BBN-safe' if TR_vol > 5e-3 else 'BELOW BBN FLOOR')
for r in rows: print(r['layer'], {k: r[k] for k in ('particles', 'fields', 'points', 'strings', 'ends', 'cum_points', 'cum_strings')}, 'primes:', [k for k, v in r['prime'].items() if v])
print('cumulative points', seq, '3-4-5 step:', out['has_3_4_5'])
