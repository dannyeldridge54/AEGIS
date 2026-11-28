"""D2313 consolidated direction test (PREREG_D2313)."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); AEGIS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(AEGIS, 'tools', 'rings')); sys.path.insert(0, os.path.join(AEGIS, 'tools', 'bloom'))
import rings as R, bloom as B, thresholds as TH
PRICE = 0.5 * math.log(21)
def lnL(terms): return sum(B.lnL_term(t)[0] for t in terms)
def verdict(net): return 'WORTH IT' if net > 1 else ('NOT WORTH IT' if net < 0 else 'MARGINAL')
def run():
    out = {}; P0 = R.one_pass(); T0 = P0['terms']; L0 = lnL(T0)
    parts = {t['id']: B.lnL_term(t)[0] for t in T0}; out['baseline_lnL'] = L0
    out['part1'] = {k: dict(lnL=v, share=(v / L0 if L0 else 0)) for k, v in sorted(parts.items(), key=lambda kv: kv[1])}
    cand = {}
    def with_s(s): return R.one_pass(s_m32=s)['terms']
    Ts = {1.0: T0}
    best = max(((lnL(TH.apply(T0, b / 50.0)), b / 50.0) for b in range(-400, 101)))
    cand['a_Btilde'] = dict(best=best[1], gain=best[0] - L0, dials=1)
    sg = [0.5 * (4.0 ** (i / 60)) for i in range(61)]
    bs = max(((lnL(with_s(s)), s) for s in sg)); cand['b_s_m32'] = dict(best=bs[1], gain=bs[0] - L0, dials=1)
    bb = (-1e9, None, None)
    for s in [0.5 * (4.0 ** (i / 20)) for i in range(21)]:
        T = with_s(s); m = max(((lnL(TH.apply(T, b / 50.0)), b / 50.0) for b in range(-400, 101)))
        if m[0] > bb[0]: bb = (m[0], m[1], s)
    cand['c_Btilde_and_s_m32'] = dict(best=dict(Btilde=bb[1], s_m32=bb[2]), gain=bb[0] - L0, dials=2)
    cs = {}
    for C in (8.0e-7, 1.0e-6, 1.25e-6, 1.5e-6):
        P = R.one_pass(C=C); g = {t['id']: t for t in P['terms']}; cs[str(C)] = dict(lnL=lnL(P['terms']), n_s=g['n_s']['ours'], r=g['r']['ours'])
    cand['d_tilt_C'] = dict(scan=cs, gain=max(v['lnL'] for v in cs.values()) - L0, dials=0)
    tr = {}
    for T_R in (3.7e8, 8.94e8):
        P = R.one_pass(T_R=T_R); g = {t['id']: t for t in P['terms']}; tr[str(T_R)] = dict(lnL=lnL(P['terms']), n_s=g['n_s']['ours'])
    cand['e_T_R'] = dict(scan=tr, gain=max(v['lnL'] for v in tr.values()) - L0, dials=0)
    cand['f_theta12_perfect'] = dict(gain=-parts['theta12'], dials=1)
    for k, v in cand.items(): v['net'] = v['gain'] - PRICE * v['dials']; v['verdict'] = verdict(v['net']) if v['dials'] else 'SENSITIVITY ONLY'
    out['part2'] = cand
    w = [(v['net'], k) for k, v in cand.items() if v['dials'] and v['net'] > 1]
    out['direction'] = max(w)[1] if w else 'none: structural'
    json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2313_direction.json'), 'w'), indent=1, default=float)
    print('baseline lnL', round(L0, 3))
    for k, v in out['part1'].items(): print(f"  {k:12s} {v['lnL']:8.3f}  {100*v['share']:5.1f}%")
    for k, v in cand.items(): print(k, {a: (round(b, 3) if isinstance(b, float) else b) for a, b in v.items() if a != 'scan'}); 
    print('C scan', cs); print('T_R scan', tr); print('DIRECTION:', out['direction'])
if __name__ == '__main__': run()
