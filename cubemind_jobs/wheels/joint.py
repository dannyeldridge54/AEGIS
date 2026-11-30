"""Joint score over the master state (C114). One number for the whole field, moved only through the true choices.
  score  S = sum over applicable lenses: IN 0, EDGE 4, OUT 16 (a 2-sigma / 4-sigma ladder; coarse but the same for every lens)
  ledger k = free master choices actually turned; AIC = S + 2k, BIC = S + k ln n (n = lenses)
  seeds     corners + axis ends + centre of the master box (log dials in log)
  breathe   coordinate descent with a step that grows on success and shrinks on failure (in/out)
  leave-one-out  return each master dial to its locked value: which lenses flip -> what that choice is spent on
python joint.py <candidate>   -> cloud_runs/C114_joint_<candidate>.json"""
import json, os, sys, math, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH
W = {'IN': 0, 'EDGE': 4, 'OUT': 16}
BOX = dict(r=(1e-5, 1e-3, 'log'), T_rh=(1e6, 1e12, 'log'), W0=(1e-2, 1e2, 'log'), g_s=(0.1, 0.6, 'lin'), theta_a=(0.01, 3.1, 'lin'),
           tanb_in=(2.0, 50.0, 'log'), mu_ratio=(0.5, 2.0, 'lin'), beta_dtheta=(0.0, 0.01, 'lin'), p=(0.5, 2.0, 'lin'), xi_D=(1e-3, 1.0, 'log'), vD_ratio=(1.0, 1e6, 'log'), dark_mismatch=(1e-14, 1.0, 'log'), dD_p=(1e-2, 1e3, 'log'), dD_e=(1e-1, 1e3, 'log'), dD_a=(1e-2, 1e2, 'log'), lamHD=(1e-4, 1.0, 'log'))
def score(cand, over):
    import scanner as SC_
    R = FD.spin_field(cand, quiet=True, over=over); L = SC_.dedupe(R['L'])
    return sum(W[v] for v in L.values()), L
def to_u(k, v):
    lo, hi, kind = BOX[k]; return (math.log(v/lo)/math.log(hi/lo)) if kind == 'log' else (v - lo)/(hi - lo)
def from_u(k, u):
    lo, hi, kind = BOX[k]; u = min(1, max(0, u)); return lo*(hi/lo)**u if kind == 'log' else lo + u*(hi - lo)
def run(cand):
    M0 = {k: v for k, v in WH.CFG['candidates'][cand]['field']['master'].items() if k in BOX and v is not None}
    lk = WH.CFG['candidates'][cand]['field'].get('locked', {}); keys = sorted(k for k in M0 if k not in lk); base, L0 = score(cand, {})
    # seeds: centre, axis ends, corners (corners capped at 2^6 by taking the 6 most sensitive dials later)
    seeds = [{k: from_u(k, 0.5) for k in keys}]
    for k in keys:
        for u in (0.0, 1.0): s = dict(M0); s[k] = from_u(k, u); seeds.append(s)
    for c in itertools.product((0.0, 1.0), repeat=min(len(keys), 6)):
        seeds.append({**M0, **{k: from_u(k, u) for k, u in zip(keys[:6], c)}})
    seeds.append(dict(M0))
    best = min(((score(cand, s)[0], s) for s in seeds), key=lambda t: t[0])
    # breathe from the best seed
    x = {k: to_u(k, best[1][k]) for k in keys}; S = best[0]; step = 0.25
    while step > 1/256:
        moved = False
        for k in keys:
            for sgn in (+1, -1):
                y = dict(x); y[k] = min(1, max(0, x[k] + sgn*step)); s, _ = score(cand, {kk: from_u(kk, uu) for kk, uu in y.items()})
                if s < S: S, x, moved = s, y, True
        step = step*1.5 if moved else step/2
    xbest = {k: from_u(k, u) for k, u in x.items()}; Sb, Lb = score(cand, xbest)
    # locked values sit outside the box (e.g. theta_a = 0 means 'tuned'): adopt any return-to-locked that lowers S
    for k in keys:
        y = dict(xbest); y[k] = M0[k]; s, L = score(cand, y)
        if s < Sb: xbest, Sb, Lb = y, s, L
    # leave-one-out: each choice back to its locked value
    loo = {}
    for k in keys:
        y = dict(xbest); y[k] = M0[k]; s, L = score(cand, y)
        loo[k] = dict(dS=s - Sb, flips=sorted(kk for kk in L if L[kk] != Lb.get(kk)))
    n = len(Lb); kfree = len(FD.spin_field(cand, quiet=True)['masters'])
    out = dict(candidate=cand, locked=dict(S=base, counts=WH._count(L0)), best=dict(S=Sb, counts=WH._count(Lb), master=xbest,
               OUT=[k for k, v in Lb.items() if v == 'OUT'], EDGE=[k for k, v in Lb.items() if v == 'EDGE']),
               k=kfree, n=n, AIC=Sb + 2*kfree, BIC=Sb + kfree*math.log(n), leave_one_out=loo, nseeds=len(seeds))
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', f'C114_joint_{cand}.json'), 'w'), indent=1, default=float)
    print(f"JOINT {cand}: locked S {base} {WH._count(L0)} -> best S {Sb} {WH._count(Lb)}   k {kfree}  n {n}  AIC {out['AIC']:.0f}  BIC {out['BIC']:.0f}  ({len(seeds)} seeds)")
    print('  best master:', {k: f'{v:.3g}' for k, v in xbest.items()})
    print('  OUT at best:', out['best']['OUT'])
    print('  leave-one-out (choice -> dS, lenses it is spent on):', {k: (v['dS'], v['flips']) for k, v in loo.items() if v['flips']})
    return out
if __name__ == '__main__':
    for c in (sys.argv[1:] or ['quiver_field', 'fold45_field']): run(c)
