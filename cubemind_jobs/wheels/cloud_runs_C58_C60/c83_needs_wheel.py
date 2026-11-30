"""C83 needs wheel: every (fold, O7) on the gate ladder (corrected index, PREREG C81); compass over identifiers -> which shape properties carry a pair deeper."""
import json, glob, numpy as np
R = {(r['hash'], r['O7']): r for f in glob.glob('C81_stage3_*.json') for r in json.load(open(f))}
S = {(s['hash'], s['O7']): s for f in glob.glob('C66_screen_[0-9].json') for s in json.load(open(f))}
LAD = ['room>0', 'A_tadpole_ok', 'ABC_tadpole_BC_meet', 'breaking_curve', 'B_ok_for_SpR', 'IS0_nR3', 'budget', 'mixed_degrees', 'nL', 'PASS']
rows = []
for k, r in R.items():
    g = r.get('gate_counts', {}); d = 0
    if (r.get('room') or -1) > 0:
        d = 1
        for j, name in enumerate(LAD[1:-1], 2):
            if g.get(name, 0) > 0: d = j
            else: break
        if r.get('PASS3'): d = len(LAD)
    s = S.get(k, {})
    rows.append(dict(pair=f'{k[0][:4]}:{k[1]}', depth=d, stop=LAD[min(d, len(LAD) - 1)], room=r.get('room'), bulk=r.get('bulk'), h11=(s.get('hodge') or [None])[0],
                     h21=(s.get('hodge') or [None, None])[1], h11m=r.get('h11_minus'), h21m=r.get('h21_minus'), nspin=len(r.get('spin_refined') or []),
                     kmax=max(r.get('clusters', {'0': 0}).values()) if r.get('clusters') else 0, nclus=len(r.get('clusters') or {}), err=r.get('error', '')))
rows.sort(key=lambda x: -x['depth'])
from collections import Counter
print('stop gate (first gate failed):', Counter(x['stop'] for x in rows).most_common())
print('\ndeepest pairs:'); [print(x) for x in rows[:10]]
ids = ['room', 'bulk', 'h11', 'h21', 'h11m', 'h21m', 'nspin', 'kmax', 'nclus']
print('\ncompass (Spearman rho of depth vs identifier, and medians shallow | deep>=4):')
from scipy.stats import spearmanr
D = np.array([x['depth'] for x in rows])
for i in ids:
    v = np.array([x[i] if x[i] is not None else np.nan for x in rows], float); ok = ~np.isnan(v)
    rho = spearmanr(D[ok], v[ok]).correlation
    print(f'  {i:6s} rho {rho:+.2f}   shallow {np.nanmedian(v[D < 4]):7.1f} | deep {np.nanmedian(v[D >= 4]) if (D >= 4).any() else float("nan"):7.1f}')
json.dump(rows, open('C83_needs_wheel.json', 'w'), indent=1, default=str)
