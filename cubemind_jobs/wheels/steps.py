"""C172 (PREREG_C172_STEP_SEARCH): hunt for hidden steps across the field. Exploratory: flags are hints with the chance level beside them."""
import json, os, sys, math, random
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH
MP = 2.435e18
def near_frac(x, qmax, tol=0.02):
    best = None
    for q in range(1, qmax + 1):
        p = round(x*q)
        if p == 0: continue
        if abs(x - p/q) <= tol*abs(p/q) and (best is None or q < best[1]): best = (p, q)
    return best
def chance(qmax, lo, hi, tol=0.02, n=20000):
    random.seed(1); return sum(1 for _ in range(n) if near_frac(random.uniform(lo, hi), qmax, tol)) / n
def scales(cand):
    F = WH.CFG['candidates'][cand]['field']; d = FD.strings(F['master'], FD._SRC.get(cand) or FD.wire(cand)[3], F['source']['type']); V = d['Vol']
    S = {'M_s': d.get('M_s_in'), 'M_PS (unif)': d.get('M_PS'), 'm_3/2': d['m32'], 'M_soft': d['m32']*V**(-d['seq_power']), 'H_inf': d.get('H_INF'), 'T_rh': d.get('T_rh') or None,
         'T_max': d.get('T_max'), 'mu_S (singlet)': d['m32']/math.sqrt(V), 'm_inflaton': 0.866*d['H_INF'] if d.get('H_INF') else None, 'v_D (dark EW)': (d.get('vD_ratio') or 0)*246 or None,
         'v (EW)': 246.0, 'm_t': 172.7, 'm_b': 4.18, 'm_tau': 1.777, 'm_c': 1.27, 'm_mu': 0.1057, 'm_s': 0.095, 'm_d': 0.0047, 'm_u': 0.0022, 'm_e': 0.000511, 'm_p': 0.938, 'Lambda_QCD': 0.2}
    try:
        c = {k: v for L in json.load(open(os.path.join(HERE, 'cloud_runs', f'C166_lungs_{cand}.json')))['layers'].values() for k, v in L['containers'].items()}
        for k in ('knob_MN3', 'knob_MN2'):
            if k in c: S[k.replace('knob_', '') + ' (container)'] = math.sqrt(c[k]['window'][0]*c[k]['window'][1])
    except Exception: pass
    return V, {k: v for k, v in S.items() if v}
def run():
    out = {}; ks = {}
    for cand in ('quiver_onehost', 'quiver_mirror'):
        V, S = scales(cand); ks[cand] = {k: -math.log(v/MP)/math.log(V) for k, v in S.items()}; out[cand] = dict(Vol=V, k=ks[cand])
    both = []
    for k in ks['quiver_onehost']:
        if k not in ks['quiver_mirror']: continue
        a, b = near_frac(ks['quiver_onehost'][k], 6), near_frac(ks['quiver_mirror'][k], 6)
        if a and b and a == b: both.append((k, f'{a[0]}/{a[1]}', round(ks['quiver_onehost'][k], 4), round(ks['quiver_mirror'][k], 4)))
    vals = [v for v in ks['quiver_onehost'].values()]
    out['volume_ladder'] = dict(hits_on_both=both, n_tested=len(vals), chance_one=chance(6, min(vals), max(vals)))
    # ratio ladder of the flavour hierarchies (data only)
    R = json.load(open(os.path.join(HERE, 'data_registry.json'))); y = lambda k: R[k][0]
    L = {'up lightest': math.log(y('y_u')/y('y_t')), 'down lightest': math.log(y('y_d')/y('y_b')), 'lepton lightest': math.log(y('y_e')/y('y_tau')),
         'up middle': math.log(y('y_c')/y('y_t')), 'down middle': math.log(y('y_s')/y('y_b')), 'lepton middle': math.log(y('y_mu')/y('y_tau'))}
    pairs = []
    ks_ = list(L); allr = []
    for i in range(len(ks_)):
        for j in range(i + 1, len(ks_)):
            r = L[ks_[i]]/L[ks_[j]]; r = r if r >= 1 else 1/r; allr.append(r); f = near_frac(r, 4)
            if f: pairs.append((ks_[i], ks_[j], round(r, 4), f'{f[0]}/{f[1]}'))
    out['ratio_ladder'] = dict(hits=pairs, n_tested=len(allr), chance_one=chance(4, 1.0, max(allr)), logs={k: round(v, 3) for k, v in L.items()})
    # R4 equal family steps: lightest = 2 x middle per sector
    out['R4_equal_steps'] = {s: round(L[f'{s} lightest']/L[f'{s} middle'], 3) for s in ('up', 'down', 'lepton')}
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C172_steps.json'), 'w'), indent=1, default=float); return out
if __name__ == '__main__':
    o = run()
    print('VOLUME LADDER (scale = M_P Vol^-k, same simple fraction on both candidates):', f"{len(o['volume_ladder']['hits_on_both'])}/{o['volume_ladder']['n_tested']} hits; chance per number on one candidate {o['volume_ladder']['chance_one']:.0%}")
    for h in o['volume_ladder']['hits_on_both']: print('   ', h)
    print('  all k (one-host):', {k: round(v, 3) for k, v in o['quiver_onehost']['k'].items()})
    print('RATIO LADDER (flavour log-hierarchies):', f"{len(o['ratio_ladder']['hits'])}/{o['ratio_ladder']['n_tested']} pairs; chance per pair {o['ratio_ladder']['chance_one']:.0%}")
    for h in o['ratio_ladder']['hits']: print('   ', h)
    print('R4 equal family steps (lightest/middle log ratio, rule says 2):', o['R4_equal_steps'])
