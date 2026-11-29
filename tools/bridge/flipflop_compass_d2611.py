"""D2611 (PREREG_D2611 = D2610 + compass standard): phase 1 = D2605 engine to m/H = 50; phase 2 = decaying fluids to the end."""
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
def phase1(mu, delta, beta=1.5, k=1.0, method='Radau', rtol=1e-9):
    pinf = pm + math.sqrt(2/3)*delta
    s = lambda N: 0.0 if N < 0 else (N*N/(2*k) if N <= k else N - k/2); w = lambda N: -1.0 if N < 0 else -1.0 + min(1.0, N/k)
    def parts(N, f, fp):
        ri = 3*math.exp(-3*s(N)); e = math.exp(min(beta*(f - pinf)**2, 700)); V2 = mu*mu*Vs(X(f))/m2s; return ri, e, V2, (ri*e + V2)/(3 - fp*fp/2)
    def rhs(N, y):
        f, fp = y; ri, e, V2, H2 = parts(N, f, fp); rho = 3*H2; K = fp*fp*H2/2; eps = 1.5*((1 + w(N))*ri*e + 2*K)/rho
        return [fp, -(3 - eps)*fp - (ri*e*2*beta*(f - pinf) + mu*mu*dVs(f)/m2s)/H2]
    def stop(N, y): return math.sqrt(parts(N, y[0], y[1])[3]) - mu/50
    stop.terminal = True; stop.direction = -1
    sol = solve_ivp(rhs, [-5, 200], [pinf, 0.0], method=method, rtol=rtol, atol=rtol*1e-3, max_step=2e-3, events=stop)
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

CYCLE = [('BDF', 1e-9), ('LSODA', 1e-9), ('DOP853', 1e-9), ('Radau', 1e-10), ('BDF', 1e-10), ('LSODA', 1e-10), ('DOP853', 1e-10)]
def analytic(m32, delta, Z=1.0):
    mu = 0.348*m32/math.sqrt(VOL)/HINF; mv = mu*HINF; r1 = (math.sqrt(2/3)*delta)**2/6
    G = (Z*Z + 1)*mv**3/(48*math.pi*MP**2); TR = (90/(math.pi**2*106.75))**0.25*math.sqrt(G*MP)
    for _ in range(5): TR = (90/(math.pi**2*gstar(TR)))**0.25*math.sqrt(G*MP)
    ratio = r1*TRH/TR; D = max(1.0, ratio); share = 1/(Z*Z) if ratio >= 1 else 1/(1 + Z*Z)
    dN = (43/7)*(10.75/gstar(TR))**(1/3)*share*min(1.0, ratio) + 0.134*D**(-4/3)
    return dict(r1=r1, D=D, dN=dN)
def compass(m32, delta, v1):
    v2 = analytic(m32, delta); rec = dict(m32=m32, delta=delta, rounds=[], Q={})
    Qs = ('r1', 'D', 'dN'); centre = None; nulls = 0
    for meth, rt in CYCLE:
        v3 = full(m32, delta, method=meth, rtol=rt)
        c = {q: float(np.median([v1[q], v2[q], v3[q]])) for q in Qs}
        move = max(abs(c[q] - centre[q])/abs(centre[q]) if centre and centre[q] else (0.0 if centre else 1.0) for q in Qs)
        nulls = nulls + 1 if (centre is not None and move < 0.01) else 0
        rec['rounds'].append(dict(method=meth, rtol=rt, V3={q: v3[q] for q in Qs}, centre=c, move=move, null=bool(centre is not None and move < 0.01)))
        centre = c
        if nulls >= 7: break
    for q in Qs:
        vals = dict(V1=v1[q], V2=v2[q], V3=rec['rounds'][-1]['V3'][q]); cen = centre[q]
        spread = max(abs(v - cen) for v in vals.values())/abs(cen) if cen else float('inf')
        arrows = {k: ('up' if vals[k] > vals['V1'] else ('down' if vals[k] < vals['V1'] else 'level')) for k in ('V2', 'V3')}
        out_v = max(vals, key=lambda k: abs(vals[k] - cen))
        rec['Q'][q] = dict(**vals, centre=cen, spread=spread, verdict='TRIANGULATED' if spread <= 0.10 else 'SPLIT', outlier=out_v if spread > 0.10 else None, arrows=arrows)
    rec['rotation'] = '7 null rounds' if nulls >= 7 else f"cycle exhausted (last move {rec['rounds'][-1]['move']:.3g})"
    rec['hash'] = hashlib.sha256(json.dumps(rec, sort_keys=True, default=float).encode()).hexdigest()[:12]; rec['category'] = 'hold/flip-flop-decays/compass'
    return rec
out = dict(V_window=[DLO, DHI], Gamma_inf_over_Hinf=GINF, runs=[], delta_max={}, compass=[])
def save(): json.dump(out, open('field_tests/results/d2611_flipflop_compass.json', 'w'), indent=1, default=float)
for m32 in (5e12, 2e13, 8.5e13, 3.5e14, 1.41e15):
    base = {}
    for dl in (0.01, 0.1):
        r = full(m32, dl); out['runs'].append(r); base[dl] = r['ok']; save()
        cp = compass(m32, dl, r); out['compass'].append(cp); save()
        print('compass', m32, dl, {q: (v['verdict'], round(v['spread'], 3), v['arrows']) for q, v in cp['Q'].items()}, cp['rotation'], flush=True)
        print({k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items() if k not in ('category',)}, flush=True)
    lo, hi = 0.0, 0.6
    if base[0.1]: lo = 0.1
    else: hi = 0.1
    if not base[0.01]: lo, hi = 0.0, 0.01
    else: lo = max(lo, 0.01)
    while hi - lo > 0.005:
        mid = (lo + hi)/2; r = full(m32, mid); out['runs'].append(r); save()
        print('bisect', m32, round(mid, 4), r['ok'], round(r['dN'], 4), round(r['D'], 3), flush=True)
        if r['ok']: lo = mid
        else: hi = mid
    out['delta_max'][f'{m32:.3g}'] = lo; save()
pts = [(r['delta'], r['r1']) for r in out['runs'] if r['r1'] > 0 and r['delta'] > 0]
if len(pts) > 2:
    n, lnA = np.polyfit(np.log([p[0] for p in pts]), np.log([p[1] for p in pts]), 1); out['fit_r1'] = dict(A=float(math.exp(lnA)), n=float(n))
b01 = [r for r in out['runs'] if r['delta'] == 0.01]
out['verdict'] = 'READY' if all(r['held'] and r['G2'] and r['G3'] and r['G6'] for r in b01) else 'NOT-READY: ' + '; '.join(f"{r['m32']:.2g}: " + ','.join(g for g, ok in (('G1', r['held']), ('G2', r['G2']), ('G3', r['G3']), ('G6', r['G6'])) if not ok) for r in b01 if not (r['held'] and r['G2'] and r['G3'] and r['G6']))
tri = all(all(v['verdict'] == 'TRIANGULATED' for v in c['Q'].values()) for c in out['compass'] if c['delta'] == 0.01)
if out['verdict'] == 'READY': out['verdict'] = 'READY-TRIANGULATED' if tri else 'READY-SPLIT'
save(); print('delta_max', out['delta_max'], 'fit', out.get('fit_r1'), out['verdict'])
