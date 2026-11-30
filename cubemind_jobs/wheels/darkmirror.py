"""C151 (PREREG_C151_DARK_MIRROR): the dark wall as an exact copy of the visible quiver, broken by ONE number r = v_D / v.
All three dilations follow: d_e = r; d_a from QED running with charged thresholds x r; d_p from the dark QCD scale (thresholds x r).
python darkmirror.py  -> control + scan"""
import math
MZ = 91.1876; ALPHA_S = 0.118; AINV0 = 137.036
MQ = dict(u=2.2e-3, d=4.7e-3, s=0.095, c=1.27, b=4.18, t=172.7)
FERM = [('e', 0.000511, 1, 1), ('mu', 0.1057, 1, 1), ('tau', 1.777, 1, 1), ('u', MQ['u'], 3, 4/9), ('c', MQ['c'], 3, 4/9),
        ('d', MQ['d'], 3, 1/9), ('s', MQ['s'], 3, 1/9), ('b', MQ['b'], 3, 1/9)]
def _nf(mu, scale): return sum(1 for m in MQ.values() if m*scale < mu)
def _run(ainv, mu_from, mu_to, scale, n=4000):
    """one-loop alpha_3^-1 from mu_from to mu_to (log steps), nf from the thresholds x scale; returns (ainv_end, mu_pole or None)"""
    l0, l1 = math.log(mu_from), math.log(mu_to); h = (l1 - l0)/n
    for i in range(n):
        mu = math.exp(l0 + (i + 0.5)*h); b0 = 11 - 2*_nf(mu, scale)/3
        new = ainv + b0/(2*math.pi)*h
        if new <= 0: return 0.0, math.exp(l0 + i*h - ainv/(b0/(2*math.pi)))
        ainv = new
    return ainv, None
def lam_qcd(r):
    mu0 = max(MZ, r*MQ['t'])*10
    a_hi, _ = _run(1/ALPHA_S, MZ, mu0, 1.0)                 # visible coupling up to where both sectors have 6 flavours
    _, pole = _run(a_hi, mu0, 1e-6, r, n=20000)             # dark coupling down with thresholds x r
    return pole
def dilations(r):
    L0 = lam_qcd(1.0); LD = lam_qcd(r)
    d_p = max(LD/L0*0.938, 3*MQ['u']*r)/0.938 if r != 1 else 1.0
    da_inv = AINV0 - sum(2*nc*q2/(3*math.pi)*min(math.log(r), max(0.0, math.log(MZ/m))) for _, m, nc, q2 in FERM)
    return dict(d_e=r, d_a=AINV0/da_inv, d_p=d_p, Lambda_vis=L0, Lambda_dark=LD)
def control():
    D = dilations(1.0); ok = all(abs(D[k] - 1) < 1e-9 for k in ('d_e', 'd_a', 'd_p')); L0 = D['Lambda_vis']
    return dict(PASS=ok and 0.05 < L0 < 0.5, Lambda_vis_GeV=L0, d=D)
if __name__ == '__main__':
    print('control', control())
    for r in (1, 10, 100, 1e3, 1e4, 1e5, 1e6):
        D = dilations(r); s = 5.3e7/((D['d_a']*D['d_e'])**2*D['d_p']); print(f"r {r:8.0e}  d_e {D['d_e']:.3g} d_a {D['d_a']:.3f} d_p {D['d_p']:.3g}  Lambda_D {D['Lambda_dark']:.3g}  sigma/m ~ {s:.3g} cm2/g")
