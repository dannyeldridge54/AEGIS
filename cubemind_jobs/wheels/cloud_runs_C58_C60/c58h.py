"""C58h: for the cheapest configs, find ONE Kahler point J (strict interior of the toric cone) solving both stacks' D-terms at once (LP)."""
import json, numpy as np, itertools
from scipy.optimize import linprog
exec(open('c58g.py').read().split('res = []')[0])           # reuse K, cands, C
out = []
for a, b, Na, Nb in ((3, 4, 3, 2), (4, 3, 2, 3), (5, 7, 3, 2)):
    found = None
    A = sorted(C[a], key=lambda t: t[0]); B = sorted(C[b], key=lambda t: t[0])
    for (ca, Fa), (cb, Fb) in itertools.product(A[:60], B[:60]):
        I = float(np.dot(K[a, b], Fa - Fb))
        if abs(abs(I) - 3) > 1e-9: continue
        tot = Na*ca + Nb*cb
        ra = rays @ np.tensordot(Fa, Kb[a], axes=(0, 0)); rb = rays @ np.tensordot(Fb, Kb[b], axes=(0, 0))
        lp = linprog(np.zeros(len(rays)), A_eq=np.vstack([ra, rb]), b_eq=[0, 0], bounds=[(1e-3, None)]*len(rays), method='highs')
        if lp.status == 0 and (found is None or tot < found['total']):
            found = dict(a=a, b=b, Na=Na, Nb=Nb, I=I, total=tot, Fa=Fa.tolist(), Fb=Fb.tolist(), J_lambda_min=float(lp.x.min()))
    out.append(found or dict(a=a, b=b, none=True)); print(out[-1] and {k: v for k, v in out[-1].items() if k not in ('Fa', 'Fb')})
json.dump(out, open('C58_joint_dterm.json', 'w'), indent=1)
