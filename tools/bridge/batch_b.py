"""Batch B (PREREG_D2316): threshold from discrete N=2 content."""
import json, math, os, sys, cmath, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(AEGIS, 'tools', 'rings')); sys.path.insert(0, os.path.join(AEGIS, 'tools', 'bloom'))
import thresholds as TH
def eta(t):
    q = cmath.exp(2j * math.pi * t); p = 1
    for n in range(1, 200): p *= (1 - q ** n)
    return cmath.exp(2j * math.pi * t / 24) * p
RHO = complex(0.5, math.sqrt(3) / 2)
Er = -math.log(RHO.imag * abs(eta(RHO)) ** 4); Ei = -math.log(1.0 * abs(eta(1j)) ** 4)
def scan(E, f):
    rows = []
    for dr, di, tr, ti in itertools.product(range(4), range(4), range(3), range(3)):
        Bt = (9 / 7) * f * (E[0] * (tr - dr) + E[1] * (ti - di)); r = TH.evaluate(Bt, 0)
        rows.append(dict(d_rho=dr, d_i=di, t_rho=tr, t_i=ti, total=dr + di + tr + ti, Btilde=Bt, alpha_s=r['alpha_s'], pull=r['pull_as']))
    ok = [r for r in rows if abs(r['pull']) <= 1]; ok3 = sorted([r for r in ok if r['total'] <= 3], key=lambda r: (r['total'], abs(r['pull'])))
    return dict(n=len(rows), n_pass=len(ok), frac=len(ok) / len(rows), pass_le3=ok3, minimal=ok3[0] if ok3 else None)
def run():
    out = dict(E_rho=Er, E_i=Ei)
    lt = math.log(math.sqrt(20.15))
    out['P_weight0'] = scan((Er, Ei), 1); out['P_weight_m1'] = scan((Er, Ei), -1)
    out['S_weight0'] = scan((Er + lt, Ei + lt), 1)
    out['verdict'] = 'REACHABLE-DISCRETE' if out['P_weight0']['minimal'] or out['P_weight_m1']['minimal'] else 'NOT REACHABLE with this content'
    json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2316_batch_b.json'), 'w'), indent=1, default=float)
    print('E_rho', Er, 'E_i', Ei, 'verdict', out['verdict'])
    for k in ('P_weight0', 'P_weight_m1', 'S_weight0'):
        s = out[k]; print(k, 'pass', s['n_pass'], '/', s['n'], 'frac', round(s['frac'], 3), 'minimal', s['minimal'])
        for r in s['pass_le3'][:8]: print('   ', {a: (round(b, 4) if isinstance(b, float) else b) for a, b in r.items()})
if __name__ == '__main__': run()
