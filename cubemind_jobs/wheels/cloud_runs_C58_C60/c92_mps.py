"""C92 split ladder, PS step: both Sp(1)s carry zero flux and the same normalisation, so at M_s alpha_L^-1/alpha_R^-1 = vol(B)/vol(C) exactly (tree level).
Scan M_PS with the C69 one-loop running (SUSY above M_SUSY; non-SUSY PS band below) for the ratio window each candidate's D-term Kahler region allows."""
import json, math, numpy as np
src = open('c69_ps_axes.py').read(); exec(src[:src.index('f = lambda lm')])
C = json.load(open('C92_scalar_fit.json'))
grid = [10**(x/20) for x in range(60, 330)]
ratio = {m: at_Ms(m)['aL']/at_Ms(m)['aR'] for m in grid}
for c in C:
    lo, hi = c['volB_over_volC']; ok = [m for m, r in ratio.items() if lo <= r <= hi and m < M_s]
    c['M_PS_window'] = [min(ok), max(ok)] if ok else None
    c['ratio_reach'] = [min(ratio.values()), max(ratio.values())]
    print(c['hash'], c['O7'], 'vol(B)/vol(C) in [%.3f, %.3f]' % (lo, hi), '-> M_PS window', ['%.2e' % x for x in c['M_PS_window']] if ok else None)
print('aL/aR reachable by running (M_PS from 1e3 to M_s): [%.3f, %.3f]' % (min(ratio.values()), max(ratio.values())))
json.dump(C, open('C92_scalar_fit.json', 'w'), indent=1, default=float)
