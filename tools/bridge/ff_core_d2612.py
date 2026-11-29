"""D2612 core (phase 1 + phase 2 from D2610/D2611): phase 1 = D2605 engine to m/H = 50; phase 2 = decaying fluids to the end."""
import json, math, hashlib
import numpy as np
from scipy.integrate import solve_ivp
src = open('tools/bridge/flipflop_d2605.py').read().split('def run(')[0]
G = {'__name__': 'm'}; exec(src, G)
pm, Vs, X, m2s, dVs, XB, PB, rmax, xm = G['pm'], G['Vs'], G['X'], G['m2s'], G['dVs'], G['XB'], G['PB'], G['rmax'], G['xm']
MP, HINF, VOL = 2.435e18, 4.96e12, 1.11e4
def gstar(T): return 106.75 if T > 170 else (86.25 if T > 80 else (61.75 if T > 1 else (17.25 if T > 0.15 else 10.75)))
TRH = 5e8; GINF = math.sqrt(math.pi**2*106.75/90)*TRH**2/MP/HINF
VW = json.load(open('field_tests/results/d2589_cascade13.json'))['V_windows']; DLO = max(v['lo'] for v in VW.values()); DHI = min(v['hi'] for v in VW.values())
def phase1(mu, delta, beta=1.5, k=1.0, method='Radau', rtol=1e-9, N0=-5.0):
    pinf = pm + math.sqrt(2/3)*delta
    s = lambda N: 0.0 if N < 0 else (N*N/(2*k) if N <= k else N - k/2); w = lambda N: -1.0 if N < 0 else -1.0 + min(1.0, N/k)
    def parts(N, f, fp):
        ri = 3*math.exp(-3*s(N)); e = math.exp(min(beta*(f - pinf)**2, 700)); V2 = mu*mu*Vs(X(f))/m2s; return ri, e, V2, (ri*e + V2)/(3 - fp*fp/2)
    def rhs(N, y):
        f, fp = y; ri, e, V2, H2 = parts(N, f, fp); rho = 3*H2; K = fp*fp*H2/2; eps = 1.5*((1 + w(N))*ri*e + 2*K)/rho
        return [fp, -(3 - eps)*fp - (ri*e*2*beta*(f - pinf) + mu*mu*dVs(f)/m2s)/H2]
    def stop(N, y): return math.sqrt(parts(N, y[0], y[1])[3]) - mu/50
    stop.terminal = True; stop.direction = -1
    sol = solve_ivp(rhs, [N0, 200], [pinf, 0.0], method=method, rtol=rtol, atol=rtol*1e-3, max_step=2e-3, events=stop)
    N, F, FP = sol.t, sol.y[0], sol.y[1]; P = [parts(n, f, fp) for n, f, fp in zip(N, F, FP)]
    H2 = np.array([p[3] for p in P]); ri = np.array([p[0] for p in P]); e = np.array([p[1] for p in P]); V2 = np.array([p[2] for p in P])
    K = FP**2*H2/2; rphi = K + V2; Eb = ri*(e - 1); Hh = np.sqrt(H2)
    last = N > N[0] + 0.9*(N[-1] - N[0]); held = bool(F.max() < PB) and abs(np.mean(F[last]) - pm)/math.sqrt(2/3) < 0.01
    # G3: half-periods vs pi H / m_eff at the same N
    late = np.where(N > N[0] + 0.7*(N[-1] - N[0]))[0]; d = F[late] - pm; zc = late[1:][np.diff(np.sign(d)) != 0]
    ratios = []
    for a, b in zip(zc[:-1], zc[1:]):
        Nm = 0.5*(N[a] + N[b]); i = (a + b)//2; h = 1e-4
        W = lambda f: ri[i]*math.exp(beta*(f - pinf)**2) + mu*mu*Vs(X(f))/m2s
        m2e = (W(pm + h) - 2*W(pm) + W(pm - h))/h**2
        if m2e > 0: ratios.append((N[b] - N[a])/(math.pi*Hh[i]/math.sqrt(m2e)))
    g3 = float(np.median(ratios)) if ratios else float('nan')
    win = (Hh <= 3*mu) & (Hh >= mu/3)
    corr = float(np.corrcoef(np.gradient(rphi[win], N[win]), np.gradient(Eb[win], N[win]))[0, 1]) if win.sum() > 10 else float('nan')
    return dict(held=held, rho_inf=float(ri[-1]*e[-1]), rho_phi=float(rphi[-1]), H=float(Hh[-1]), r1=float(rphi[-1]/(3*H2[-1])), G3_ratio=g3, G3=bool(abs(g3 - 1) < 0.1), mirror=corr, N_end=float(N[-1]))
def phase2(rinf, rphi, mu, Z=1.0, on=True):
    Gphi = (Z*Z + 1)*mu**3*(HINF/MP)**2/(48*math.pi); Ba = 1/(1 + Z*Z)
    rphi = rphi if on else 0.0
    def rhs(y, u):
        ri, rp, rr, rd = np.exp(u); H = math.sqrt((ri + rp + rr + rd)/3)
        return [-3 - GINF/H, -3 - Gphi/H, -4 + (GINF*ri + (1 - Ba)*Gphi*rp)/(H*rr), -4 + Ba*Gphi*rp/(H*rd)]
    tot0 = rinf + rphi; u0 = np.log([rinf, max(rphi, 1e-25*tot0), 1e-25*tot0, 1e-25*tot0])
    def done(y, u):
        ri, rp, rr, rd = np.exp(u); return math.log10((ri + rp)/(rr + rd + 1e-300)) + 12
    done.terminal = True; done.direction = -1
    sol = solve_ivp(rhs, [0, 400], u0, method='Radau', rtol=1e-8, atol=1e-10, events=done)
    ri, rp, rr, rd = np.exp(sol.y[:, -1]); y = sol.t[-1]
    T = (30*rr*HINF**2*MP**2/(math.pi**2*106.75))**0.25
    for _ in range(5): T = (30*rr*HINF**2*MP**2/(math.pi**2*gstar(T)))**0.25
    return dict(rr_a4=float(rr*math.exp(4*y)), rd=float(rd), rr=float(rr), T_end=float(T), status=int(sol.status), y_end=float(y))
def full(m32, delta, method='Radau', rtol=1e-9):
    mu = 0.348*m32/math.sqrt(VOL)/HINF; p1 = phase1(mu, delta, method=method, rtol=rtol)
    a = phase2(p1['rho_inf'], p1['rho_phi'], mu, on=True); b = phase2(p1['rho_inf'], p1['rho_phi'], mu, on=False)
    D = max(1.0, (a['rr_a4']/b['rr_a4'])**0.75) if b['rr_a4'] > 0 else float('nan')
    dN = (43/7)*(a['rd']/a['rr'])*(10.75/gstar(a['T_end']))**(1/3) + 0.134*D**(-4/3)
    r = dict(m32=m32, delta=delta, mu=mu, **{k: v for k, v in p1.items()}, D=D, dN=dN, T_end=a['T_end'], G2=bool(DLO <= dN <= DHI), G6=bool(D <= 1e3), category='hold/flip-flop-decays')
    r['ok'] = bool(r['held'] and r['G2'] and r['G6'])
    r['hash'] = hashlib.sha256(json.dumps(r, sort_keys=True, default=float).encode()).hexdigest()[:12]
    return r

