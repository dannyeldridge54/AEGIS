"""Phase 1: the volume released from the Kahler-coupled inflation hold (Route 1, D2604) into the two-term hold (D2605 engine) — exact derivatives; stops when m/H = MH_STOP (adiabatic switch)."""
import math
import numpy as np
from .. import solvers
from . import volume as Vm
MH_STOP = 200.0   # D2613: residual converges from m/H ~ 100 (r_osc); 20 was too early
def run(mu, delta, beta=1.5, k=1.0, N0=-1.0, method='Radau', rtol=1e-9, probes=False, bin_width=0.25):
    pinf = Vm.PHI_MIN + math.sqrt(2/3)*delta
    s = lambda N: 0.0 if N < 0 else (N*N/(2*k) if N <= k else N - k/2); w = lambda N: -1.0 if N < 0 else -1.0 + min(1.0, N/k)
    a2 = mu*mu/Vm.M2
    def parts(N, f, fp):
        ri = 3*math.exp(-3*s(N)); e = math.exp(min(beta*(f - pinf)**2, 700)); V2 = a2*Vm.V(f); return ri, e, V2, (ri*e + V2)/(3 - fp*fp/2)
    def rhs(N, y):
        f, fp = y; ri, e, V2, H2 = parts(N, f, fp); rho = 3*H2; K = fp*fp*H2/2; eps = 1.5*((1 + w(N))*ri*e + 2*K)/rho
        return [fp, -(3 - eps)*fp - (ri*e*2*beta*(f - pinf) + a2*Vm.dV(f))/H2]
    def stop(N, y): return math.sqrt(parts(N, y[0], y[1])[3]) - mu/MH_STOP
    stop.terminal = True; stop.direction = -1
    sol = solvers.integrate(rhs, [N0, 200], [pinf, 0.0], events=stop, method=method, rtol=rtol)
    N, F, FP = sol.t, sol.y[0], sol.y[1]; P = [parts(n, f, fp) for n, f, fp in zip(N, F, FP)]
    H2 = np.array([p[3] for p in P]); ri = np.array([p[0] for p in P]); e = np.array([p[1] for p in P]); V2 = np.array([p[2] for p in P])
    rphi = FP**2*H2/2 + V2; Eb = ri*(e - 1); Hh = np.sqrt(H2)
    last = N > N[0] + 0.9*(N[-1] - N[0])
    win = (Hh <= 3*mu) & (Hh >= mu/3)
    corr = float(np.corrcoef(np.gradient(rphi[win], N[win]), np.gradient(Eb[win], N[win]))[0, 1]) if win.sum() > 10 else float('nan')
    res_probes = None
    if probes:
        # twist (phase-space winding), curvature (m_eff^2/H^2), force (hold, bond, total; direction in/out), heat (Hubble friction, bond work)
        fb = -ri*e*2*beta*(F - pinf); fh = -a2*np.array([Vm.dV(f) for f in F]); ft = fb + fh
        curv = (a2*np.array([Vm.d2V(f) for f in F]) + ri*e*(2*beta + 4*beta*beta*(F - pinf)**2))/H2
        om = np.sqrt(np.clip(curv, 1e-30, None)); theta = np.unwrap(np.arctan2(FP/om, F - Vm.PHI_MIN))
        heat_fric = 3*FP**2*H2                      # energy per e-fold lost to expansion (per unit volume, scaled)
        bond_work = np.gradient(Eb, N)              # energy per e-fold into (+) or out of (-) the bond
        edges = np.arange(N[0], N[-1] + bin_width, bin_width); bins = []
        for lo, hi in zip(edges[:-1], edges[1:]):
            m = (N >= lo) & (N < hi)
            if m.sum() < 2: continue
            fdir = np.mean(np.sign(ft[m]*(Vm.PHI_MIN - F[m])))
            bins.append(dict(N_lo=float(lo), N_hi=float(hi), twist=float((theta[m][-1] - theta[m][0])/(2*np.pi)), curvature=float(np.median(curv[m])),
                             force_total=float(np.mean(np.abs(ft[m]))), force_bond_share=float(np.mean(np.abs(fb[m]))/(np.mean(np.abs(fb[m])) + np.mean(np.abs(fh[m])) + 1e-300)),
                             direction='in' if fdir > 0.2 else ('out' if fdir < -0.2 else 'oscillating'),
                             heat_friction=float(np.trapezoid(heat_fric[m], N[m])/np.mean(3*H2[m])), bond_work=float(np.trapezoid(bond_work[m], N[m])/np.mean(3*H2[m]))))
        res_probes = dict(total_twist_turns=float((theta[-1] - theta[0])/(2*np.pi)), bins=bins)
        if probes == 'raw':
            cb = ri*e*(2*beta + 4*beta*beta*(F - pinf)**2)/H2; ch = a2*np.array([Vm.d2V(f) for f in F])/H2
            res_probes['raw'] = dict(N=N, F=F, FP=FP, H=Hh, fb=fb, fh=fh, curv_bond=cb, curv_hold=ch, theta=theta, heat=heat_fric/(3*H2), bondwork=bond_work/(3*H2), pinf=pinf)
    return dict(probes=res_probes, r1=float(rphi[-1]/(3*H2[-1])), r_tot=float((rphi[-1] + Eb[-1])/(3*H2[-1])), r_osc=float((rphi[-1] + ri[-1]*(e[-1] - math.exp(beta*(Vm.PHI_MIN - pinf)**2)))/(3*H2[-1])), held=bool(F.max() < Vm.PHI_BARRIER) and abs(np.mean(F[last]) - Vm.PHI_MIN)/math.sqrt(2/3) < 0.01,
                rho_inf=float(ri[-1]*e[-1]), rho_phi=float(rphi[-1]), H=float(Hh[-1]), mirror=corr, N_end=float(N[-1]), nfev=int(sol.nfev), status=int(sol.status))
