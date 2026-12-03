"""kmi.py -- Kahler-moduli inflation INSIDE the UFE LVS vacuum (agentI).

Two models, both computed from the potential (no slow-roll formula assumed for n_s, r, A_s):
  'blowup' : Conlon-Quevedo hep-th/0509012 (+ BKPV hep-th/0612197 valley).  Three moduli: volume V,
             stabiliser blow-up tau_s, inflaton blow-up tau_n (two toric dP3 E3 cycles, a = 2 pi).
               U = P[ sum_i 8 a^2 A_i^2 sqrt(t_i) e^{-2 a t_i}/(3 lam V) - 4 a A_i W0 t_i e^{-a t_i}/V^2
                      + 3 xih W0^2/(4 V^3) ] + D/V^{n_up},     P = g_s/(8 pi),  xih = -chi zeta(3)/(2 (2pi)^3 g_s^{3/2})
             A_s (stabiliser prefactor) is solved so the UPLIFTED Minkowski minimum sits at the input Vol (exact
             stationary point, A_n = 1).  The inflaton valley: for each tau_n, U minimised over (V, tau_s) with D
             fixed; dU/dtau_n by the envelope theorem (analytic), d2U from its gradient; canonical
             dphi = sqrt(3 lam/(4 V(tau_n))) tau_n^{-1/4} dtau_n.
  'fibre'  : Cicoli-Burgess-Quevedo 0808.0691 on the K3 fibre (V = alpha sqrt(t1) t2, alpha = 1/2):
               U = P (W0^2/V^2)[ A/t1^2 - B/(V sqrt t1) + C t1/V^2 ] + const,  A = (g_s C1)^2,
               t1_min = (g_s^2 V loopR)^{2/3} (the repo's LOOPTAU convention, B = 4 C1^2/loopR),
               C = (g_s C2)^2 alpha^2  ->  V0 = P W0^2 C1^2 g_s^{-2/3} loopR^{-4/3} V^{-10/3},
               R = alpha^2 (C2/C1)^2 g_s^4 loopR^2,  canonical phi = (sqrt3/2) ln t1.
N* from Planck 2018 X eq.(47) (w = 0 to the LAST reheating, the volume modulus decay).
Units M_P = 2.435e18 GeV = 1.
"""
import math
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import cumulative_trapezoid

MP = 2.435e18
ZETA3 = 1.2020569031595942
A_OBS = 2.1e-9
NS_SPA, SNS_SPA = 0.9728, 0.0029      # CMB-SPA + DESI
NS_CMB, SNS_CMB = 0.9682, 0.0032      # CMB only
LAM_DP3 = math.sqrt(2)/(3*math.sqrt(6))   # field.py LOOP_LAMBDA_DP3 (D^3 = 6)


def xi_hat(chi, gs):
    return -chi*ZETA3/(2*(2*math.pi)**3)/gs**1.5


# ------------------------------------------------------------------ N* matching
def nstar(Vstar, Vend, T_rh, g=106.75, k=0.05, H0=67.4):
    """Planck 2018 X eq. 47; Vstar, Vend in M_P^4; T_rh in GeV; w = 0 between end and reheating."""
    rho_end = 1.5*Vend                                    # eps = 1 at the end: rho = V (1 + eps/3)/(1 - eps/3)... ~ 3/2 V
    rho_th = math.pi**2/30*g*(T_rh/MP)**4
    lnk = math.log(k/(H0/299792.458))
    return 67 - lnk + 0.25*math.log(Vstar**2/rho_end) + (1/12)*math.log(rho_th/rho_end) - (1/12)*math.log(g)


def T_of_gamma(G, g=106.75):
    return (90/(math.pi**2*g))**0.25*math.sqrt(G)*MP       # G in M_P units -> T in GeV


# ------------------------------------------------------------------ slow-roll read-out on a trajectory
def _readout(phi, U, dU, d2U, Nstar_fn, Ngrid_max=None):
    """phi increasing away from the minimum; dU, d2U are dU/dphi, d2U/dphi2.  Returns observables at N* (iterated)."""
    eps = 0.5*(dU/U)**2; eta = d2U/U
    bad = (np.maximum(eps, np.abs(eta)) >= 1) | (U <= 0)
    if not bad.any():
        i0 = 0
    else:
        i0 = np.where(bad)[0].max() + 1
    if i0 >= len(phi) - 5:
        return None
    ph, u, e, h = phi[i0:], U[i0:], eps[i0:], eta[i0:]
    N = cumulative_trapezoid(1/np.sqrt(2*np.maximum(e, 1e-300)), ph, initial=0.0)
    Vend = u[0]; Ns = 55.0
    for _ in range(40):
        if N[-1] < Ns:
            return dict(N_max=float(N[-1]), short=True)
        j = np.searchsorted(N, Ns); w = (Ns - N[j-1])/(N[j] - N[j-1]) if j > 0 else 0.0
        jj = max(j-1, 0)
        ip = lambda arr: arr[jj] + w*(arr[j] - arr[jj])
        Vs, es, hs, ps = ip(u), ip(e), ip(h), ip(ph)
        Nn = Nstar_fn(Vs, Vend)
        if abs(Nn - Ns) < 1e-3:
            Ns = Nn; break
        Ns = Nn
    return dict(N_star=float(Ns), A_s=float(Vs/(24*math.pi**2*es)), n_s=float(1 - 6*es + 2*hs), r=float(16*es),
                H=float(math.sqrt(Vs/3)*MP), V_star=float(Vs), V_end=float(Vend), phi_star=float(ps),
                dphi=float(ps - ph[0]), N_max=float(N[-1]), short=False, i_star=int(i0 + j))


# ------------------------------------------------------------------ blow-up model
class Blowup:
    def __init__(self, Vol, W0, gs, chi, lam=LAM_DP3, a=2*math.pi, a_s=None, lam_s=None, A_n=1.0, n_up=4/3, kappa_V=1.0, xih=None):
        self.Vol, self.W0, self.gs, self.lam, self.a, self.An, self.nup = Vol, W0, gs, lam, a, A_n, n_up
        self.a_s = a if a_s is None else a_s; self.lam_s = lam if lam_s is None else lam_s
        self.xih = xi_hat(chi, gs) if xih is None else xih
        self.P = gs/(8*math.pi); self.kappa_V = kappa_V
        self._vacuum()

    def x_of(self, t, V, a=None, lam=None):   # A e^{-a t} at the tau-stationary point (exact)
        a = self.a if a is None else a; lam = self.lam if lam is None else lam
        return 3*lam*self.W0*math.sqrt(t)*(a*t - 1)/(a*V*(4*a*t - 1))

    def F(self, V, ts, tn, As=None, An=None):
        W0 = self.W0
        As = self.As if As is None else As; An = self.An if An is None else An
        s = 0.0
        for A, t, a, lam in ((As, ts, self.a_s, self.lam_s), (An, tn, self.a, self.lam)):
            e = A*np.exp(-a*t)
            s = s + 8*a*a*e*e*np.sqrt(t)/(3*lam*V) - 4*a*e*W0*t/V**2
        return self.P*(s + 3*self.xih*W0**2/(4*V**3))

    def U(self, V, ts, tn):
        return self.F(V, ts, tn) + self.D/V**self.nup

    def _vacuum(self):
        V, a, W0 = self.Vol, self.a, self.W0; as_, ls = self.a_s, self.lam_s
        # inflaton cycle at its minimum: A_n e^{-a tn} = x(tn)
        g = lambda t: math.log(self.An) - a*t - math.log(self.x_of(t, V))
        self.tn0 = brentq(g, 1.0/a + 1e-6 + 0.3/a, 200.0)
        xn = self.x_of(self.tn0, V)

        def cond(ts):   # dF/dV + n_up F/V = 0 (uplifted Minkowski minimum at V)
            xs = self.x_of(ts, V, as_, ls); S = 0.0; F = 0.0
            for x, t, a, lam in ((xs, ts, as_, ls), (xn, self.tn0, self.a, self.lam)):
                S += -8*a*a*x*x*math.sqrt(t)/(3*lam*V**2) + 8*a*x*W0*t/V**3
                F += 8*a*a*x*x*math.sqrt(t)/(3*lam*V) - 4*a*x*W0*t/V**2
            S += -9*self.xih*W0**2/(4*V**4); F += 3*self.xih*W0**2/(4*V**3)
            return S + self.nup*F/V
        ts_grid = np.linspace(1.3/as_, 200, 4000)
        c = np.array([cond(t) for t in ts_grid]); idx = np.where(np.sign(c[:-1]) != np.sign(c[1:]))[0]
        if len(idx) == 0:
            raise ValueError('no LVS stationary point (xi too small for two blow-ups at this lam)')
        i = idx[0]; self.ts0 = brentq(cond, ts_grid[i], ts_grid[i+1])
        self.As = self.x_of(self.ts0, V, as_, ls)*math.exp(as_*self.ts0)
        self.N_s_equiv = 2*math.pi*self.ts0/(-math.log(self.x_of(self.ts0, V, as_, ls)))   # SU(N) rank giving A_s = 1
        self.D = 0.0; self.D = -self.F(V, self.ts0, self.tn0)*V**self.nup
        self.m32 = math.sqrt(self.P)*W0/V                    # e^{K/2} W0, P = g_s/8pi convention of the repo

    def ts_at(self, V, tn=None):   # stabiliser at fixed V (its own stationary condition)
        a = self.a_s; g = lambda t: math.log(self.As) - a*t - math.log(self.x_of(t, V, a, self.lam_s))
        return brentq(g, 1.3/a + 1e-9, 400.0)

    def valley(self, tn, Lc=None, w=0.6):
        """LOCAL volume minimum at fixed tau_n (tau_s on its own valley), searched near Lc (default the vacuum).
        The uplifted potential -> 0+ at V -> inf, so a global minimiser would wrongly pick the runaway edge."""
        f = lambda lv: self.U(math.exp(lv), self.ts_at(math.exp(lv)), tn)
        Lc = math.log(self.Vol) if Lc is None else Lc
        r = minimize_scalar(f, bounds=(Lc - w, Lc + w), method='bounded', options=dict(xatol=1e-11))
        hold = (Lc - 0.98*w < r.x < Lc + 0.98*w)
        if not hold:   # scan for any local minimum between the vacuum and 8 e-folds above it
            L0 = math.log(self.Vol); g = np.linspace(L0 - 1, L0 + 8, 300); u = np.array([f(x) for x in g])
            i = np.where((u[1:-1] < u[:-2]) & (u[1:-1] < u[2:]))[0]
            if len(i):
                k = i[0] + 1; r = minimize_scalar(f, bounds=(g[k-1], g[k+1]), method='bounded', options=dict(xatol=1e-11)); hold = True
        Vv = math.exp(r.x)
        return r.fun, Vv, self.ts_at(Vv), hold

    def m_volume(self):
        """canonical volume-modulus mass at the vacuum (chi = sqrt(2/3) ln V), along the tau_s valley."""
        h = 1e-3; L = math.log(self.Vol)
        u = [self.U(math.exp(l), self.ts_at(math.exp(l)), self.tn0) for l in (L - h, L, L + h)]
        d2 = (u[0] - 2*u[1] + u[2])/h**2          # d^2U/d(lnV)^2
        return math.sqrt(max(d2, 0)*1.5)          # d chi = sqrt(2/3) d lnV

    def stability(self):
        """CQ hep-th/0509012 eq.17 footnote: rho = (lam_n/a_n^1.5)/sum_{i incl n}(lam_i/a_i^1.5); need 9.5 ln(V) rho < 1.
        Numeric: plateau rise (tau_n -> inf at fixed V) over the uplifted volume barrier; > 1 = no volume minimum."""
        rho = (self.lam/self.a**1.5)/(self.lam/self.a**1.5 + self.lam_s/self.a_s**1.5)
        L0 = math.log(self.Vol); g = np.linspace(L0, L0 + 10, 160)
        f = lambda lv, tn: self.U(math.exp(lv), self.ts_at(math.exp(lv)), tn)
        bar = max(f(x, self.tn0) for x in g)
        return dict(rho=rho, cq_index=9.5*L0*rho, rise_over_barrier=f(L0, self.tn0*8 + 10)/bar)

    def trajectory(self, npts=600, tmax_fac=6.0, fixed_V=False):
        a = self.a
        t = np.linspace(self.tn0*1.02, self.tn0*tmax_fac + 20/a, npts)
        Uv = np.empty(npts); Vv = np.empty(npts); Tv = np.empty(npts); hold = True
        Lc = None
        for i, tn in enumerate(t):
            if fixed_V:   # CQ single-field limit: volume held at its vacuum value by fiat
                Vv[i] = self.Vol; Tv[i] = self.ts_at(self.Vol); Uv[i] = self.U(self.Vol, Tv[i], tn); continue
            Uv[i], Vv[i], Tv[i], h = self.valley(tn, Lc); hold &= h
            if not h:   # volume runs away: the plateau does not exist beyond this tau_n
                t, Uv, Vv, Tv = t[:i], Uv[:i], Vv[:i], Tv[:i]; break
            Lc = math.log(Vv[i])
        if len(t) < 3:
            return dict(t=t, phi=np.zeros(len(t)), U=Uv, dU=np.zeros(len(t)), d2U=np.zeros(len(t)), V=Vv, ts=Tv, hold=False)
        # envelope theorem: dU/dtn = partial_tn U at the valley point
        e = self.An*np.exp(-a*t)
        dUdt = self.P*(8*a*a*e*e*(1/(2*np.sqrt(t)) - 2*a*np.sqrt(t))/(3*self.lam*Vv) - 4*a*e*self.W0*(1 - a*t)/Vv**2)
        k = np.sqrt(3*self.lam/(4*Vv))*t**-0.25                      # dphi/dtn
        phi = cumulative_trapezoid(k, t, initial=0.0)
        dU = dUdt/k
        d2U = np.gradient(dU, phi, edge_order=2)
        return dict(t=t, phi=phi, U=Uv, dU=dU, d2U=d2U, V=Vv, ts=Tv, hold=bool(hold))


# ------------------------------------------------------------------ fibre model
class Fibre:
    def __init__(self, Vol, W0, gs, chi=None, alpha=0.5, C1=1.0, C2=1.0, loopR=1.0):
        self.Vol, self.W0, self.gs, self.alpha = Vol, W0, gs, alpha
        self.P = gs/(8*math.pi)
        self.t0 = (gs**2*Vol*loopR)**(2/3)
        self.R = alpha**2*(C2/C1)**2*gs**4*loopR**2
        self.V0 = self.P*W0**2*C1**2*gs**(-2/3)*loopR**(-4/3)*Vol**(-10/3)
        self.m32 = math.sqrt(self.P)*W0/Vol

    def trajectory(self, npts=20000, xmax=None):
        R = self.R; s3 = math.sqrt(3)
        if xmax is None:   # stop where the R-term turns the potential up steeply (eps back to ~1)
            xmax = math.log(4/R)/s3 + 1.5     # past where R e^{2x/s3} overtakes 4 e^{-x/s3}
        x = np.linspace(0.05, xmax, npts)
        E1, E4, E2 = np.exp(-x/s3), np.exp(-4*x/s3), np.exp(2*x/s3)
        f = 3 - R - 4*E1 + E4 + R*E2
        f1 = (4/s3)*E1 - (4/s3)*E4 + (2/s3)*R*E2
        f2 = -(4/3)*E1 + (16/3)*E4 + (4/3)*R*E2
        t1 = self.t0*np.exp(2*x/s3); t2 = self.Vol/(self.alpha*np.sqrt(t1))
        return dict(phi=x, U=self.V0*f, dU=self.V0*f1, d2U=self.V0*f2, t1=t1, t2=t2)

    def m_inflaton(self):
        return math.sqrt(4*self.V0)


# ------------------------------------------------------------------ front door
def _lights(As, ns):
    lq = abs(math.log(As/A_OBS)); lc = 0 if lq <= math.log(3) else (1 if lq <= math.log(10) else 2)
    z = abs(ns - NS_SPA)/SNS_SPA; ln = 0 if z <= 2 else (1 if z <= 3 else 2)
    return ln, lc


def _run(Vol, W0, gs, chi, model, kappa=1.0, **kw):
    if model == 'blowup':
        M = Blowup(Vol, W0, gs, chi, **kw); held = M.trajectory(npts=40)['hold']
        tr = M.trajectory(fixed_V=not held); tr['hold'] = held; st = M.stability()
        mV = M.m_volume(); m_inf = None
        # inflaton mass at its minimum ~ a tau_n m32 scale: numeric second derivative along tau_n at fixed (V, ts)
        h = 1e-4; tn = M.tn0
        u = [M.U(M.Vol, M.ts0, tn + d) for d in (-h, 0, h)]
        kk = math.sqrt(3*M.lam/(4*M.Vol))*tn**-0.25
        m_inf = math.sqrt(max((u[0] - 2*u[1] + u[2])/h**2, 0))/kk
        G_inf = kappa*m_inf**3*M.Vol/(16*math.pi)   # local (string-suppressed) decay to its own D7 sector; Cicoli-Mazumdar 1005.5076 scaling
        extra = dict(tau_s=M.ts0, tau_n=M.tn0, A_stab=M.As, N_s_equiv=M.N_s_equiv, xi_hat=M.xih, hold=tr['hold'],
                     observables_assume_V_held=not tr['hold'], **st,
                     Vol_infl_max=float(tr['V'].max()), Vol_infl_min=float(tr['V'].min()))
    else:
        M = Fibre(Vol, W0, gs, chi, **kw); tr = M.trajectory()
        mV = None; m_inf = M.m_inflaton(); G_inf = kappa*m_inf**3/(16*math.pi)   # gravitational-strength (bulk cycle)
        extra = dict(tau1_min=M.t0, R=M.R, V0=M.V0, V0_over_LVS_depth=M.V0/(0.75*M.P*xi_hat(chi, gs)*W0**2/(Vol**3*math.log(Vol))))
    # volume modulus: LVS m_V ~ m32^{3/2}-ish; for fibre use the LVS estimate m_V = sqrt(27 xih/(8 ...)) -> take m32/sqrt(Vol)*sqrt(ln Vol)
    if mV is None:
        mV = M.m32/math.sqrt(Vol)*math.sqrt(1.5*math.log(Vol))
    G_V = kappa*mV**3/(16*math.pi)
    T_inf = T_of_gamma(G_inf); T_V = T_of_gamma(G_V)
    T_last = min(T_inf, T_V)
    fn = lambda Vs, Ve: nstar(Vs, Ve, T_last)
    o = _readout(tr['phi'], tr['U'], tr['dU'], tr['d2U'], fn)
    if o is None or o.get('short'):
        return dict(ok=False, N_max=(o or {}).get('N_max', 0.0), m32=M.m32*MP, **extra), M, tr
    if model == 'fibre':
        j = o['i_star']; o.update(tau1_star=float(tr['t1'][j]), tau2_star=float(tr['t2'][j]))
    o.update(ok=True, m32=M.m32*MP, m_inf=m_inf*MP, m_V=mV*MP, T_rh_inflaton=T_inf, T_rh_volume=T_V, T_rh=T_last,
             H_over_m32=o['H']/(M.m32*MP), H_over_m32_32=(o['H']/MP)/M.m32**1.5, **extra)
    return o, M, tr


def vol_cobe(W0, gs, chi, model, lo=3e2, hi=3e8, **kw):
    """Vol at which A_s = 2.1e-9 for fixed W0 (log-bisection on ln(A_s/A_obs), monotone in Vol)."""
    def f(lv):
        o, _, _ = _run(math.exp(lv), W0, gs, chi, model, **kw)
        if not o['ok']:
            return float('nan')
        return math.log(o['A_s']/A_OBS)
    grid = np.linspace(math.log(lo), math.log(hi), 25); vals = np.array([f(g) for g in grid])
    ok = np.isfinite(vals); s = np.sign(vals)
    for i in range(len(grid) - 1):
        if ok[i] and ok[i+1] and s[i] != s[i+1]:
            return math.exp(brentq(f, grid[i], grid[i+1], xtol=1e-4))
    return float('nan')


def w0_cobe(Vol, gs, chi, model, lo=1e-3, hi=1e3, **kw):
    def f(lw):
        o, _, _ = _run(Vol, math.exp(lw), gs, chi, model, **kw)
        return math.log(o['A_s']/A_OBS) if o['ok'] else float('nan')
    grid = np.linspace(math.log(lo), math.log(hi), 25); vals = np.array([f(g) for g in grid])
    ok = np.isfinite(vals); s = np.sign(vals)
    for i in range(len(grid) - 1):
        if ok[i] and ok[i+1] and s[i] != s[i+1]:
            return math.exp(brentq(f, grid[i], grid[i+1], xtol=1e-4))
    return float('nan')


def kmi(Vol, W0, gs, chi, model='blowup', cobe=True, **kw):
    o, M, tr = _run(Vol, W0, gs, chi, model, **kw)
    out = dict(model=model, Vol=Vol, W0=W0, g_s=gs, chi=chi, **{k: v for k, v in o.items()})
    if not o['ok']:
        out.update(A_s=float('nan'), n_s=float('nan'), r=float('nan'), N_star=float('nan'), H=float('nan'),
                   light_ns=2, light_cobe=2, Vol_COBE=vol_cobe(W0, gs, chi, model, **kw) if cobe else float('nan'),
                   verdict='OUT: fewer than N* e-folds on the plateau at this Vol')
        return out
    ln, lc = _lights(o['A_s'], o['n_s'])
    out.update(light_ns=ln, light_cobe=lc)
    out['ns_pull_SPA'] = (o['n_s'] - NS_SPA)/SNS_SPA; out['ns_pull_CMB'] = (o['n_s'] - NS_CMB)/SNS_CMB
    if cobe:
        out['Vol_COBE'] = vol_cobe(W0, gs, chi, model, **kw)
        out['W0_COBE_at_Vol'] = w0_cobe(Vol, gs, chi, model, **kw)
        if np.isfinite(out['Vol_COBE']):
            oc, _, _ = _run(out['Vol_COBE'], W0, gs, chi, model, **kw)
            out['at_COBE'] = {k: oc.get(k) for k in ('A_s', 'n_s', 'r', 'N_star', 'H', 'm32', 'T_rh', 'H_over_m32_32', 'hold', 'tau1_star', 'tau2_star', 'V0_over_LVS_depth', 'cq_index')}
    else:
        out['Vol_COBE'] = float('nan')
    W = out.get('W0_COBE_at_Vol', float('nan'))
    reach = np.isfinite(W) and 0.1 <= W <= 100
    out['verdict'] = ('%s: A_s/A_obs = %.3g at Vol %.3g (light %d); n_s = %.4f (SPA pull %+.1f, light %d); r = %.2g; '
                      'COBE needs Vol = %.3g at W0 = %.3g, or W0 = %.3g at this Vol (%s natural window 0.1-100)'
                      % (model, o['A_s']/A_OBS, Vol, lc, o['n_s'], out['ns_pull_SPA'], ln, o['r'],
                         out['Vol_COBE'], W0, W, 'inside' if reach else 'outside'))
    if model == 'blowup':
        held = o['hold'] and o['cq_index'] < 1
        out['light_hold'] = 0 if held else 2
        out['verdict'] = ('%s | volume %s: CQ index 9.5 lnV rho = %.3g (need < 1), plateau/barrier = %.2f%s'
                          % ('IN-able' if held else 'OUT', 'HELD' if held else 'NOT HELD (runaway; observables are the fixed-V CQ limit)',
                             o['cq_index'], o['rise_over_barrier'], '') + ' | ' + out['verdict'])
    else:
        # fibre plateau vs LVS volume barrier (depth ~ (3/4) P xih W0^2/(V^3 ln V)), EFT: tau2* > 1, CKLQ H < m32^1.5
        held = out['V0_over_LVS_depth'] < 1 and o.get('tau2_star', 0) > 1
        out['light_hold'] = 0 if held else 2
        out['verdict'] = ('volume %s (V0/LVS depth %.2g, tau2* %.3g, H/m32^1.5 %.2g) | ' % ('HELD' if held else 'NOT HELD', out['V0_over_LVS_depth'], o.get('tau2_star', 0), o['H_over_m32_32'])) + out['verdict']
    return out


if __name__ == '__main__':
    import json, sys
    UFE = dict(Vol=6.74e4, W0=3.79, gs=0.1065, chi=-72)
    for m, kw in (('blowup', {}), ('blowup', dict(lam=1.0)), ('fibre', {})):
        try:
            o = kmi(UFE['Vol'], UFE['W0'], UFE['gs'], UFE['chi'], m, **kw)
        except Exception as ex:
            print(m, kw, 'ERROR', ex); continue
        print('==', m, kw); print(json.dumps({k: v for k, v in o.items()}, default=float, indent=1))
