"""D2331 crossing-content threshold (PREREG_D2331)."""
import json, os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(AEGIS, 'tools', 'rings')); sys.path.insert(0, os.path.join(AEGIS, 'tools', 'bloom'))
import thresholds as TH
B = {'(3,2)': (0.2, 3, 2), '3': (0.4, 0, 1), '2': (0.6, 1, 0)}
def c(names): 
    b1 = sum(B[n][0] for n in names); b2 = sum(B[n][1] for n in names); b3 = sum(B[n][2] for n in names); return b3 - 12 / 7 * b2 + 5 / 7 * b1
out = {}
for r in range(1, 4):
    for s in itertools.combinations(B, r):
        row = {}
        for lab, E in (('E_rho', 1.0335192759626157), ('E_i', 1.0546882809956721)):
            bt = E * c(s); e = TH.evaluate(bt, 0); row[lab] = dict(Btilde=bt, alpha_s=e['alpha_s'], pull=e['pull_as'])
        out['+'.join(s)] = dict(c=c(s), **row, passes=bool(abs(row['E_rho']['pull']) <= 1))
full = out['(3,2)+3+2']; res = dict(sets=out, n_pass=sum(v['passes'] for v in out.values()), n=len(out), verdict='PASS' if full['passes'] else 'FAIL')
json.dump(res, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2331_crossing.json'), 'w'), indent=1, default=float)
for k, v in out.items(): print(f"{k:12s} c={v['c']:+.4f}  E_rho: Btilde {v['E_rho']['Btilde']:+.3f} alpha_s {v['E_rho']['alpha_s']:.5f} pull {v['E_rho']['pull']:+.2f} | E_i pull {v['E_i']['pull']:+.2f}  {'PASS' if v['passes'] else ''}")
print('verdict', res['verdict'], 'passing sets', res['n_pass'], '/', res['n'])
