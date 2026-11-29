"""D2534 (PREREG_D2534_SET2): per-torus indices of v6's visible sectors."""
import json, os
S = {'U4': [(1,0),(3,1),(3,-1)], 'L': [(0,1),(1,0),(0,-1)], 'R': [(0,1),(0,-1),(1,0)]}
img = lambda st: [(n, -m) for n, m in st]
S["L'"], S["R'"] = img(S['L']), img(S['R'])
I = lambda a, b: [na*mb - ma*nb for (na, ma), (nb, mb) in zip(S[a], S[b])]
out = {}
for a, b in [('U4','L'),('U4',"L'"),('U4','R'),('U4',"R'"),('L','R'),('L',"R'")]:
    t = I(a, b); p = t[0]*t[1]*t[2]; out[f'{a}-{b}'] = dict(per_torus=t, product=p, family_torus=[r+1 for r, x in enumerate(t) if abs(x) > 1])
fl = out['U4-L']['family_torus'] or out["U4-L'"]['family_torus']; fr = out['U4-R']['family_torus'] or out["U4-R'"]['family_torus']
out['left_family_torus'], out['right_family_torus'] = fl, fr
out['verdict'] = 'RANK-1' if fl and fr and set(fl).isdisjoint(fr) else 'RATIOS needed'
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../field_tests/results/d2534_family_tori.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
