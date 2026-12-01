"""C192 (lock PREREG_C192): r from the LVS ladder - the dark wall untuned (Delta = 1) at its own sequestering power p_D."""
import json, os, sys, math
import lungs as LG, field as FD, darkmirror as DM
HERE = os.path.dirname(os.path.abspath(__file__)); LADDER = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0]
def run(cand):
    st = json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{cand}.json')))['state']; st = {k: v for k, v in st.items() if k != 'dark_mismatch'}
    g, d, der, *_ = FD.wire(cand); m32, Vol, p0 = d['m32'], d['Vol'], d['seq_power']; v = 246.0
    r0 = m32*Vol**(-p0)/v; _, d1, *_ = FD.wire(cand, over={'dark_mismatch': 1.0}); ctrl = abs(d1['dD_h']/r0 - 1) < 1e-9
    s_ref, L_ref = LG.score(cand, dict(st, dark_mismatch=1.0)); rows = []
    for p in LADDER:
        r = m32*Vol**(-p)/v; Dl = (r/r0)**2; s, L = LG.score(cand, dict(st, dark_mismatch=Dl)); D = DM.dilations(r)
        broke = sorted(k for k, x in L_ref.items() if x == 'IN' and L.get(k) != 'IN')
        rows.append(dict(p_D=p, r=r, dark_proton_GeV=D['d_p']*0.938, score=s, not_in=sum(x != 'IN' for x in L.values()),
                         U57={k: L.get(k) for k in ('U57:cores', 'U57:cores_ions', 'U57:plasma', 'U57:cluster')}, broke=broke, one_asym_needs_dp=5.4, d_p=D['d_p']))
    return dict(candidate=cand, control_r0=ctrl, r_at_seq=r0, rows=rows)
if __name__ == '__main__':
    out = {}
    for c in sys.argv[1:] or ['quiver_mirror', 'quiver_onehost']:
        o = run(c); out[c] = o; print(c, 'control', o['control_r0'], 'r(3/4) = %.3g' % o['r_at_seq'])
        for x in o['rows']: print('  p_D %.2f  r %.3g  m_pD %.3g GeV  score %s  notIN %d  %s  broke %s' % (x['p_D'], x['r'], x['dark_proton_GeV'], x['score'], x['not_in'], x['U57'], x['broke'][:5]))
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C192_derive_r.json'), 'w'), indent=1, default=float)
