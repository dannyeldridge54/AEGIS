"""C69: scalar and quantum axes for the Pati-Salam sector (one-loop, SUSY).
Content above M_PS: 3[(4,2,1) + (4bar,1,2)] + 1 bidoublet (1,2,2) + breaking pair (4,1,2) + (4bar,1,2bar).
 b_4 = -12 + 6 + 2 = -4 ; b_L = -6 + 6 + 1 = 1 ; b_R = -6 + 6 + 1 + 4 = 5.   Below M_PS: MSSM (33/5, 1, -3), SUSY threshold at M_SUSY.
Matching at M_PS: a3 = a4, a2 = aL, a1^-1 = (3/5) aR^-1 + (2/5) a4^-1 (GUT-normalised hypercharge).
SCALAR axis: M_PS = the breaking VEV. Sp(1)_L, Sp(1)_R carry zero flux (c = 0) -> if their cycles have equal volume, g_L = g_R at M_s: solve M_PS.
QUANTUM axis: the running itself; checks: M_PS < M_s (perturbative breaking below the string scale), leptoquark bound M_PS > 2e3 TeV (K_L -> mu e),
alpha_4^-1(M_s) = Re T_A + c_A Re S >= 0 (c_A from the U(4) flux), all couplings perturbative."""
import math, json
from scipy.optimize import brentq
MZ = 91.1876; aem_inv = 127.951; s2w = 0.23122; as_ = 0.1180                       # PDG 2024/2026 MS-bar at MZ
a1i = (3/5)*(1 - s2w)*aem_inv; a2i = s2w*aem_inv; a3i = 1/as_
M_s = 1.699e16; M_SUSY = 1e13                                                      # board values (M_s = MP/sqrt(Vol); soft scale ~ 1e13, U13)
bSM = (41/10, -19/6, -7); bMS = (33/5, 1, -3); bPS = {'4': -4, 'L': 1, 'R': 5}
def run(ai, b, m1, m2): return ai - b/(2*math.pi)*math.log(m2/m1)
bPSns = {'4': -31/3, 'L': -3, 'R': -7/3}   # non-SUSY PS: gauge -11/3 C2, Weyl fermions 2/3 T, complex scalars 1/3 T (bidoublet + one (4,1,2))
def at_Ms(MPS):
    if MPS >= M_SUSY:
        lo = [run(a, b, MZ, M_SUSY) for a, b in zip((a1i, a2i, a3i), bSM)]
        mid = [run(a, b, M_SUSY, MPS) for a, b in zip(lo, bMS)]
        a4 = mid[2]; aL = mid[1]; aR = (mid[0] - (2/5)*a4)*(5/3)
        return dict(a4=run(a4, bPS['4'], MPS, M_s), aL=run(aL, bPS['L'], MPS, M_s), aR=run(aR, bPS['R'], MPS, M_s), aR_at_MPS=aR)
    lo = [run(a, b, MZ, MPS) for a, b in zip((a1i, a2i, a3i), bSM)]
    a4 = lo[2]; aL = lo[1]; aR = (lo[0] - (2/5)*a4)*(5/3)
    up = {k: run(v, bPSns[k], MPS, M_SUSY) for k, v in (('4', a4), ('L', aL), ('R', aR))}
    return dict(a4=run(up['4'], bPS['4'], M_SUSY, M_s), aL=run(up['L'], bPS['L'], M_SUSY, M_s), aR=run(up['R'], bPS['R'], M_SUSY, M_s), aR_at_MPS=aR)
f = lambda lm: at_Ms(10**lm)['aL'] - at_Ms(10**lm)['aR']
grid = [(lm, f(lm)) for lm in [x/10 for x in range(30, 162)]]
roots = [brentq(f, a, b) for (a, fa), (b, fb) in zip(grid, grid[1:]) if fa*fb < 0]
out = dict(inputs=dict(a1i=a1i, a2i=a2i, a3i=a3i, M_s=M_s, M_SUSY=M_SUSY), b_PS=bPS, roots_log10_MPS=roots)
for lm in roots:
    r = at_Ms(10**lm); out[f'MPS_{lm:.2f}'] = dict(**r, MPS=10**lm, leptoquark_ok=10**lm > 2e6, below_Ms=10**lm < M_s,
                                                    alpha_G_inv_LR=r['aL'], alpha4_inv=r['a4'], perturbative=min(r.values()) > 1)
print(json.dumps(out, indent=1, default=float)); json.dump(out, open('C69_ps_axes.json', 'w'), indent=1, default=float)
