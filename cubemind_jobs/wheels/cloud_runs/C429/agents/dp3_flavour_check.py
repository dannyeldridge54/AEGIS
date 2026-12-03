"""agentG2: dP3 blow-up flavour check. (a) dp1 texture: m2/m3 vs r; (b) per-sector r targets from registry (M_Z);
(c) LVS exponents p_i = -ln r_i / ln Vol; (d) CKM from independent random vectors (is mixing predicted?)."""
import json, numpy as np, sys
sys.path.insert(0, '/home/claude/wheels_repo/cubemind_jobs/wheels')
R = json.load(open('/home/claude/wheels_repo/cubemind_jobs/wheels/data_registry.json')); g = lambda k: R[k][0]
def dp1(v, r, d=0.0):
    X, Y, Z = v; return np.array([[d, Z, -Y], [-r*Z, 0, r*X], [Y, -X, 0]], complex)
rng = np.random.default_rng(1)
# (a) ratio m2/m3 / r over random v
q = []
for _ in range(20000):
    v = rng.normal(size=3) + 1j*rng.normal(size=3); s = np.linalg.svd(dp1(v, 1e-2), compute_uv=False); q.append(s[1]/s[0]/1e-2)
q = np.array(q); print('(a) (m2/m3)/r over random v: median %.3f, 16-84%% %.3f-%.3f, max %.3f' % (np.median(q), *np.percentile(q, [16, 84]), q.max()))
# (b) targets
rt = dict(u=g('y_c')/g('y_t'), d=g('y_s')/g('y_b'), e=g('y_mu')/g('y_tau'))
V, gs, ts = 6.74e4, 0.1065, 1.8
print('(b) M_Z ratios', {k: round(x, 5) for k, x in rt.items()})
for k, x in rt.items():
    print('  %s: r=%.4g  t=r^2=%.3g  p=-ln r/ln V=%.3f  vs V^-1/2=%.4g V^-1/3=%.4g V^-1/4=%.4g gs^2=%.4g gs/2pi=%.4g' % (k, x, x*x, -np.log(x)/np.log(V), V**-.5, V**(-1/3), V**-.25, gs**2, gs/2/np.pi))
# look-elsewhere: fraction of random exponents p in [0.2,0.6] landing within 5% of a simple fraction n/8
fr = np.array([n/8 for n in range(1, 8)]); P = rng.uniform(0.2, 0.6, 100000)
hit = (np.min(np.abs(V**-P[:, None] / V**-fr[None, :] - 1), axis=1) < 0.05).mean(); print('(c) P(random r within 5%% of V^-n/8) = %.2f per sector -> all three: %.3f' % (hit, hit**3))
# (d) CKM with independent random vectors, r_u, r_d at targets
from fermion import ckm
def angles(Vm):
    s13 = abs(Vm[0, 2]); c13 = np.sqrt(1-s13**2); return np.arcsin(abs(Vm[0, 1])/c13), np.arcsin(abs(Vm[1, 2])/c13), np.arcsin(s13)
A = []
for _ in range(5000):
    vu = rng.normal(size=3)+1j*rng.normal(size=3); vd = rng.normal(size=3)+1j*rng.normal(size=3)
    Uu = np.linalg.svd(dp1(vu, rt['u']))[0]; Ud = np.linalg.svd(dp1(vd, rt['d']))[0]
    A.append(angles(Uu.conj().T @ Ud))
A = np.array(A); print('(d) random-vector CKM medians th12 %.2f th23 %.2f th13 %.2f; P(all within x2 of data) = %.4f' % (*np.median(A, 0), np.mean((abs(np.log(A/[0.227, 0.042, 0.0037])) < np.log(2)).all(1))))
