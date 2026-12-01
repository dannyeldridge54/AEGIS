"""C212 (lock PREREG_C212): fitted flavour powers vs simple fractions, with a chance baseline."""
import json, math, os, numpy as np
from fractions import Fraction
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(HERE, 'data_registry.json')))
S = [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(1), Fraction(5, 4), Fraction(4, 3), Fraction(3, 2)]
for cand, Vol in (('quiver_onehost', 4.5213e4), ('quiver_mirror', 6.6527e4)):
    lv = math.log(Vol); nIN = 0; rows = []
    for s, (a, c) in dict(up=('y_u', 'y_t'), down=('y_d', 'y_b'), lepton=('y_e', 'y_tau')).items():
        q = -math.log(R[a][0]/R[c][0])/lv; f = min(S, key=lambda x: abs(q - float(x))); dev = abs(q - float(f))*lv
        lt = 'IN' if dev <= 0.15 else ('EDGE' if dev <= 0.45 else 'OUT'); nIN += lt == 'IN'; rows.append(f'{s}: q {q:.4f} ~ {f} (dev {dev:.2f}) {lt}')
    r = np.random.default_rng(212).uniform(0.5, 1.5, 100000); pIN = float(np.mean(np.min(np.abs(r[:, None] - np.array([float(x) for x in S])[None, :]), axis=1)*lv <= 0.15))
    pb = sum(comb(3, k)*pIN**k*(1 - pIN)**(3 - k) for k in range(nIN, 4))
    print(cand, f'Vol {Vol:.3g}', '; '.join(rows), f'| chance IN per sector {pIN:.3f}, P(>= {nIN} IN of 3) = {pb:.3f}', 'PATTERN' if pb < 0.05 else 'no pattern')
