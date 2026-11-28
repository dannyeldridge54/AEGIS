"""D2339: both branches on one likelihood (PREREG_D2339)."""
import json, math, os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(AEGIS, 'tools', 'rings')); sys.path.insert(0, os.path.join(AEGIS, 'tools', 'bloom'))
import rings as R, bloom as B, thresholds as TH
MT = dict(id='m_tau', kind='gauss', mu=1776.93, sigma=0.09, ours=1776.969)
def lnL(T): return sum(B.lnL_term(t)[0] for t in T)
def pulls(T): return {t['id']: round(B.lnL_term(t)[1], 3) for t in T if t['kind'] == 'gauss'}
Cs = [round(0.50 + 0.02 * i, 2) for i in range(51)]
base = {c: R.one_pass(C=c * 1e-6)['terms'] + [MT] for c in Cs}
out = {}
for ver in ('c', 'f'):
    def prep(T):
        T = copy.deepcopy(T)
        if ver == 'f':
            for t in T:
                if t['id'] == 'n_s': t['mu'], t['sigma'] = 0.9707, 0.0040
        return T
    N = len(base[Cs[0]]); res = {}
    for name, grid, k in (('A', [b / 50.0 for b in range(-400, 101)], 12), ('AB', [-3.1006], 11), ('A0', [0.0], 11)):
        best = max(((lnL(TH.apply(prep(base[c]), b)), c, b) for c in Cs for b in grid))
        T = TH.apply(prep(base[best[1]]), best[2]); p = pulls(T)
        ours = {t['id']: t['ours'] for t in T if t['id'] in ('alpha_s', 'n_s', 'r', 'running')}
        res[name] = dict(C=best[1] * 1e-6, Btilde=best[2], lnL=best[0], chi2=sum(v * v for v in p.values()), dials=k,
                         score=best[0] - 0.5 * k * math.log(N), pulls=p, ours=ours)
    res['N'] = N; res['score_AB_minus_A'] = res['AB']['score'] - res['A']['score']; out[ver] = res
json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2339_both_fit.json'), 'w'), indent=1, default=float)
for ver in out:
    print('n_s version', ver, 'N', out[ver]['N'], 'score AB-A', round(out[ver]['score_AB_minus_A'], 3))
    for m in ('A', 'AB', 'A0'):
        r = out[ver][m]; print(' ', m, 'C %.2e B %.3f lnL %.3f chi2 %.2f score %.2f' % (r['C'], r['Btilde'], r['lnL'], r['chi2'], r['score']), r['ours'], r['pulls'])
