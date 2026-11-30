import json, os, sys
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
import epstein as E
S = [mp.mpf(1.5), mp.mpf(2), mp.mpc(0.5, 8.0397), mp.mpc(0.5, 14.1347), mp.mpc(0.7, 3), mp.mpc(0.3, 20)]
taus = [('rho', mp.mpc(-0.5, mp.sqrt(3)/2)), ('i', mp.mpc(0, 1)), ('0.2+1.1i', mp.mpc(0.2, 1.1)), ('-0.25+0.95i', mp.mpc(-0.25, 0.95)), ('1.7i', mp.mpc(0, 1.7))]
rows = []; ok = True
for nm, tau in taus:
    for s in S:
        v = [E.E_v1(tau, s), E.E_v2(tau, s)]; v3 = E.E_v3(tau, s)
        if v3 is not None: v.append(v3)
        ref = v[-1]; mag = abs(ref)
        dev = max(abs(a - ref) for a in v)
        good = (dev/mag <= 1e-9) if mag > 1e-6 else (dev <= 1e-12)
        ok &= good; rows.append(dict(tau=nm, s=str(s), E=mp.nstr(ref, 14), n_vectors=len(v), max_dev=float(dev), rel=float(dev/mag) if mag else None, TRIANGULATED=bool(good)))
        print(nm, mp.nstr(s, 8), mp.nstr(ref, 12), len(v), '%.1e' % float(dev/mag if mag else dev), good)
out = dict(rows=rows, verdict='PASS' if ok else 'FAIL', lock='PREREG_D2631_RH_R3A_EPSTEIN')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2631_rh_r3a.json'), 'w'), indent=1); print(out['verdict'])
