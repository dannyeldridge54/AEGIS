"""D2314 global best fit (PREREG_D2314)."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(AEGIS, 'tools', 'rings')); sys.path.insert(0, os.path.join(AEGIS, 'tools', 'bloom'))
import rings as R, bloom as B, thresholds as TH
EXTRA = [dict(id='m_tau', kind='gauss', mu=1776.93, sigma=0.09, ours=1776.969), dict(id='w0', kind='gauss', mu=-0.84, sigma=0.06, ours=-0.79),
         dict(id='wa', kind='gauss', mu=-0.59, sigma=0.225, ours=-0.36)]
def lnL(T): return sum(B.lnL_term(t)[0] for t in T)
def card(T):
    rows = [dict(id=t['id'], kind=t['kind'], ours=t['ours'], data=(t.get('mu'), t.get('sigma')), pull=B.lnL_term(t)[1]) for t in T]
    two = [r for r in rows if r['kind'] == 'gauss']; one = [r for r in rows if r['kind'] != 'gauss']
    return dict(lnL=lnL(T), rows=rows, n_two=len(two), two_within_1=sum(abs(r['pull']) <= 1 for r in two), two_within_2=sum(abs(r['pull']) <= 2 for r in two),
                chi2_two=sum(r['pull'] ** 2 for r in two), one_sided_ok=sum(abs(r['pull']) < 1e-9 for r in one), n_one=len(one))
def run():
    best = None; best0 = None; scan = []
    for c in (0.8, 0.9, 1.0, 1.1, 1.2, 1.25, 1.3, 1.4):
        T = R.one_pass(C=c * 1e-6)['terms'] + EXTRA
        L0 = lnL(T); m = max(((lnL(TH.apply(T, b / 50.0)), b / 50.0) for b in range(-400, 101)))
        scan.append(dict(C=c * 1e-6, lnL_B0=L0, lnL_best=m[0], Btilde=m[1]))
        if best is None or m[0] > best[0]: best = (m[0], c * 1e-6, m[1], TH.apply(T, m[1]))
        if best0 is None or L0 > best0[0]: best0 = (L0, c * 1e-6, T)
    out = dict(scan=scan, best=dict(C=best[1], Btilde=best[2], **card(best[3])), best_no_threshold=dict(C=best0[1], **card(best0[2])), dials=12)
    json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2314_global_fit.json'), 'w'), indent=1, default=float)
    for s in scan: print({k: (round(v, 4) if isinstance(v, float) and abs(v) > 1e-3 else v) for k, v in s.items()})
    for name in ('best', 'best_no_threshold'):
        b = out[name]; print('\n', name, {k: b[k] for k in b if k != 'rows'})
        for r in b['rows']: print(f"  {r['id']:12s} {r['kind']:6s} ours {r['ours']:<12.6g} data {str(r['data']):26s} pull {r['pull']:+.2f}")
if __name__ == '__main__': run()
