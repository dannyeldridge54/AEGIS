"""Radiative light-family masses for SM on D3 at dP3 in LVS (agentF, 2026-12-03).
Formula: BFPT hep-ph/9902443 Eq.(3) (= Crivellin-Girrbach 1002.0227 Eq.(13)):
  m_f = m_LR^2 * { (alpha_s/2pi) C_f M3 I(M3^2,m1^2,m2^2) + (alpha'/2pi) K M1 I(M1^2,m1^2,m2^2) }
  m_LR^2(11) = A_11 * v_q ;  A_11 = a * eps * m0 ;  M_lambda = r * m0 ; m0^2 I = f(r^2)
"""
import numpy as np
gs, W0, Vol, MP, tb, v = 0.1065, 3.79, 6.74e4, 2.435e18, 1.3, 174.0
MZ, MT = 91.1876, 172.7
m32 = np.sqrt(gs/(8*np.pi))*W0*MP/Vol
sb, cb = tb/np.sqrt(1+tb**2), 1/np.sqrt(1+tb**2)
vu, vd = v*sb, v*cb

def f(x):  # m^2 * I(x m^2, m^2, m^2), I(x,y,y) = [y - x + x ln(x/y)]/(x-y)^2 ; f(1)=1/2
    x = np.asarray(x, float)
    return np.where(abs(x-1) < 1e-6, 0.5, (1 - x + x*np.log(x))/np.where(abs(x-1)<1e-6,1,(x-1)**2))

def alpha_s(mu):  # 1-loop SM, nf=5 below mt, 6 above
    ia_t = 1/0.1179 + 23/(12*np.pi)*np.log(MT/MZ)
    return 1/(ia_t + 7/(2*np.pi)*np.log(mu/MT)) if mu > MT else 1/(1/0.1179 + 23/(12*np.pi)*np.log(mu/MZ))
def alpha_Y(mu): return 1/(98.4 - 41/(12*np.pi)*np.log(mu/MZ))
def eta_q(mu):   # m(MZ)/m(mu), 1-loop QCD, SM below soft scale
    return (alpha_s(MT)/alpha_s(mu))**(4/7)*(alpha_s(MZ)/alpha_s(MT))**(12/23)

data = dict(mu=1.27e-3, md=2.90e-3, me=0.487e-3, ms=55e-3, mb=2.86, mc=0.62, mt=171.7)  # MS-bar at M_Z (Xing-Zhang-Zhou 0712.1419 / 1112.3112 ballpark)

def predict(p, eps, a_u=1, a_d=1, a_e=1, r=1.0):
    m0 = m32*Vol**(-p)
    as_, aY, eta = alpha_s(m0), alpha_Y(m0), eta_q(m0)
    L = r*f(r**2)
    mu = (as_/(2*np.pi))*(4/3)*L*a_u*eps*vu*eta
    md = (as_/(2*np.pi))*(4/3)*L*a_d*eps*vd*eta
    me = (aY/(2*np.pi))*0.5*L*a_e*eps*vd           # pure bino, |Y_L Y_R| = 1/2 (Q=T3+Y); lepton running ~1
    return dict(m0=m0, alpha_s=as_, alpha_Y=aY, eta_q=eta, mu=mu, md=md, me=me)

out = []
out.append(f"m32 = {m32:.4e} GeV ; v_u = {vu:.1f}, v_d = {vd:.1f} GeV ; 1/sqrt(Vol) = {Vol**-0.5:.3e}, 1/Vol = {1/Vol:.3e}")
out.append(f"Conlon tree estimate v/Vol = {v/Vol*1e3:.2f} MeV")
rng = np.random.default_rng(1)
for p in (0.57, 1.0):
  for name, eps in (("1/sqrt(Vol)", Vol**-0.5), ("1/Vol", 1/Vol)):
    c = predict(p, eps)
    out.append(f"\np={p} eps={name}: m0={c['m0']:.3e} GeV alpha_s={c['alpha_s']:.4f} alpha_Y={c['alpha_Y']:.5f} eta_q={c['eta_q']:.3f}")
    out.append(f"  central (a=r=1): m_u={c['mu']*1e3:.3f} MeV  m_d={c['md']*1e3:.3f} MeV  m_e={c['me']*1e3:.4f} MeV"
               f"   ratios to data: u {c['mu']/data['mu']:.2f} d {c['md']/data['md']:.2f} e {c['me']/data['me']:.3f}")
    N = 200000
    a = np.exp(rng.uniform(np.log(1/3), np.log(3), (3, N))); r = np.exp(rng.uniform(np.log(1/3), np.log(3), N))
    s = predict(p, eps, a[0], a[1], a[2], r)
    for k in ("mu", "md", "me"):
        q = np.percentile(s[k], [16, 50, 84])*1e3
        fr = np.mean((s[k] > data[k]/2) & (s[k] < 2*data[k]))
        out.append(f"  {k}: 68% [{q[0]:.3g}, {q[2]:.3g}] MeV median {q[1]:.3g}; P(within x2 of data) = {fr:.2f}")
    # needed eps for central m_d
    out.append(f"  eps needed for m_d(MZ) (a=r=1): {eps*data['md']/c['md']:.3e}  = Vol^-{-np.log(eps*data['md']/c['md'])/np.log(Vol):.3f}")
# third-generation chain (LL13 x LR33 x RR31), degenerate 5-propagator factor 1/12
for p in (0.57, 1.0):
    m0 = m32*Vol**(-p); eps = Vol**-0.5
    mb_m0 = data['mb']/eta_q(m0)
    md3 = (alpha_s(m0)/(2*np.pi))*(4/3)*(1/12)*eps**2*mb_m0*(1+tb)*eta_q(m0)   # (A_b - mu tanb)/m0 ~ 1+tanb
    out.append(f"\nchain via b (p={p}, eps=1/sqrtVol): m_d ~ {md3*1e3:.2e} MeV (negligible)")
# Ratios
c = predict(0.57, Vol**-0.5)
out.append(f"\nratios (a's equal): m_u/m_d = tan(beta) = {tb} (data {data['mu']/data['md']:.2f}); m_e/m_d = {c['me']/c['md']:.3f} (p=.57), data {data['me']/data['md']:.3f}")
c = predict(1.0, Vol**-0.5)
out.append(f"   m_e/m_d (p=1) = {c['me']/c['md']:.3f}")
print("\n".join(out))
open('/tmp/claude-0/agentF/rad_masses_out.txt','w').write("\n".join(out)+"\n")
