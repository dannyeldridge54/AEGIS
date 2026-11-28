"""Batch D (PREREG_D2318): dark-matter mass with SM bath vs supersymmetric bath, sequential freeze (X-number and B-L conserved after portal decoupling)."""
import json, os
import numpy as np
AEGIS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); Ng = 3
def solve(susy):
    wf = 3 if susy else 1                   # weight of a matter multiplet state
    wh = 6 if susy else 2                   # Higgs sector: SM one complex doublet (2); SUSY H_u and H_d multiplets (3 + 3) both proportional to +mu_h in Y-sum
    # hypercharge sum: per generation  q: 6*(1/6) mu_q ; u^c as u_R: 3*(2/3)(mu_q+mu_h) ; d_R: 3*(-1/3)(mu_q-mu_h) ; l: 2*(-1/2) mu_l ; e_R: (-1)(mu_l-mu_h)
    Yq = wf * Ng * (1 + 2 - 1); Yl = wf * Ng * (-1 - 1); Yh = wf * Ng * (2 + 1 + 1) + wh * 2 * 0.5   # Higgs: 2 components x Y=1/2 x weight
    A = np.array([[3, 1, 0, 0], [Yq, Yl, Yh, 0], [0, 1, 1, 2]], float)
    mq, ml, mh, mX = np.linalg.svd(A)[2][-1]
    B = wf * Ng * (2 * mq + (mq + mh) + (mq - mh))                # 3 colours x baryon number 1/3 = 1 per flavour state
    L = wf * Ng * (2 * ml + (ml - mh))
    nX = wf * 2 * mX                                              # Dirac fermion (2) [+ scalar partner in the SUSY bath via wf]
    BmL = B - L; Bfin = (28 / 79) * BmL
    return dict(B_over_BmL_at_decoupling=B / BmL, nX_over_BmL=nX / BmL, nX_over_Bfinal=abs(nX / Bfin), m_X_GeV=5.364 * 0.938272 / abs(nX / Bfin))
if __name__ == '__main__':
    sm = solve(False); su = solve(True)
    ok = abs(su['m_X_GeV'] - 12.8) < 0.2
    out = dict(SM_bath=sm, SUSY_bath=su, verdict='K2 returns to HAVE: 12.8 GeV holds with superpartners in the bath' if ok else 'K2 takes a new value')
    json.dump(out, open(os.path.join(AEGIS, 'field_tests', 'results', 'd2318_batch_d.json'), 'w'), indent=1, default=float)
    print(json.dumps(out, indent=1))
