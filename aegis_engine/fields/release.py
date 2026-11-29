"""Phase 1: the volume released from the Kahler-coupled inflation hold (Route 1, D2604) into the two-term hold (D2605 engine) — exact derivatives; stops when m/H = MH_STOP (adiabatic switch)."""
import math
import numpy as np
from .. import solvers
from . import volume as Vm
MH_STOP = 200.0   # D2613: residual converges from m/H ~ 100 (r_osc); 20 was too early
def run(mu, delta, beta=1.5, k=1.0, N0=-1.0, method='Radau', rtol=1e-9):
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
    return dict(r1=float(rphi[-1]/(3*H2[-1])), r_tot=float((rphi[-1] + Eb[-1])/(3*H2[-1])), r_osc=float((rphi[-1] + ri[-1]*(e[-1] - math.exp(beta*(Vm.PHI_MIN - pinf)**2)))/(3*H2[-1])), held=bool(F.max() < Vm.PHI_BARRIER) and abs(np.mean(F[last]) - Vm.PHI_MIN)/math.sqrt(2/3) < 0.01,
                rho_inf=float(ri[-1]*e[-1]), rho_phi=float(rphi[-1]), H=float(Hh[-1]), mirror=corr, N_end=float(N[-1]), nfev=int(sol.nfev), status=int(sol.status))
