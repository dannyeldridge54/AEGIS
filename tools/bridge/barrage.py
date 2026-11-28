"""Test barrage run 1 (PREREG_D2323)."""
import json, math, os, sys, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(AEGIS, 'tools', 'rings')); sys.path.insert(0, os.path.join(AEGIS, 'tools', 'bloom'))
import rings as R, bloom as B, thresholds as TH
DATA = os.path.join(AEGIS, 'field_tests', 'data', 'barrage')
def pdg_vals():
    import pdg; api = pdg.connect(); t = api.get_particle_by_name('tau-')
    th = api.get('S067P12').best_summary()
    return dict(edition=str(api.edition), m_tau=(t.mass * 1e3, t.mass_error * 1e3), theta12=(th.value, th.error_positive))
def r1(P):
    T0 = R.one_pass(C=1.1e-6)['terms'] + [dict(id='m_tau', kind='gauss', mu=P['m_tau'][0], sigma=P['m_tau'][1], ours=1776.969)]
    out = {}
    for name, bt in (('no_threshold', 0.0), ('fitted_Btilde', -3.54), ('one_doublet_pair', -3.27)):
        T = TH.apply(T0, bt); rows = [dict(id=t['id'], kind=t['kind'], ours=t['ours'], pull=B.lnL_term(t)[1]) for t in T]
        two = [r for r in rows if r['kind'] == 'gauss']; one = [r for r in rows if r['kind'] != 'gauss']
        g = {t['id']: t for t in T}; sh = (g['theta12']['ours'] - P['theta12'][0]) / P['theta12'][1]
        out[name] = dict(rows=rows, n_two=len(two), within1=sum(abs(r['pull']) <= 1 for r in two), within2=sum(abs(r['pull']) <= 2 for r in two),
                         chi2_two=sum(r['pull'] ** 2 for r in two), limits_ok=sum(abs(r['pull']) < 1e-9 for r in one), n_limits=len(one), theta12_pull_vs_PDG=sh, dials=12)
    return out
def r2():
    runs = json.load(open(os.path.join(DATA, 'pc_cosmology_results.json')))['runs']; out = {}; pref = 0
    for k, v in runs.items():
        d = v['W'] - v['L']; e = dict(W_minus_L=d, dAIC_W=d + 2, preferred=bool(d + 2 < 0)); pref += e['preferred']
        if 'C' in v: e.update(C_minus_L=v['C'] - v['L'], dAIC_C=v['C'] - v['L'] + 4, W_minus_C=v['W'] - v['C'])
        out[k] = e
    out['n_preferred'] = pref; out['n_sets'] = len(runs); return out
def interp(path, m):
    pts = [tuple(map(float, l.split()[:2])) for l in open(path) if l.strip() and not l.startswith('#')]; pts.sort()
    for (m0, s0), (m1, s1) in zip(pts, pts[1:]):
        if m0 <= m <= m1: return math.exp(math.log(s0) + (math.log(s1) - math.log(s0)) * (math.log(m) - math.log(m0)) / (math.log(m1) - math.log(m0)))
    return None
def r3():
    lim = {f[:-4]: interp(os.path.join(DATA, 'dd', f), 12.811) for f in sorted(os.listdir(os.path.join(DATA, 'dd')))}
    ok = {k: v for k, v in lim.items() if v}; best = min(ok, key=ok.get); s = ok[best]; f = math.sqrt(s / 1.3e-47)
    return dict(limits_cm2=lim, strongest=best, sigma=s, LZ2024_over_D1688=lim['LZ_2024'] / 1.3e-47, consistent=bool(1 / 1.5 <= lim['LZ_2024'] / 1.3e-47 <= 1.5),
                eps_ceiling={'0.3GeV': 3.5e-9 * f, '1GeV': 3.9e-8 * f, '5GeV': 9.7e-7 * f}, scale=f)
if __name__ == '__main__':
    P = pdg_vals(); out = dict(pdg=P, R1=r1(P), R2=r2(), R3=r3())
    json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2323_barrage_1.json'), 'w'), indent=1, default=float)
    print('PDG', P)
    for k, v in out['R1'].items():
        print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items() if a != 'rows'}); 
        print('   ', {r['id']: round(r['pull'], 2) for r in v['rows']})
    for k, v in out['R2'].items(): print(k, {a: (round(b, 2) if isinstance(b, float) else b) for a, b in v.items()} if isinstance(v, dict) else v)
    print(out['R3'])
