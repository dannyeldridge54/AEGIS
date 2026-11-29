"""D2587 (PREREG_D2587_FULL_WEB): all layers and goalposts at once, coupled, helix-zoomed to the end."""
import json, math, os, itertools, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'four_engine_d2576.py')).read().split('F, itF =')[0]
E = {'__name__': 'm', '__file__': os.path.join(HERE, 'four_engine_d2576.py')}; exec(src, E)
MP = 2.435e18; VOL = 1.11e4; MW = 687.0; SV0 = 3e-24/1.1676e-17
def gstar(T): return 228.75 if T > 3e3 else (106.75 if T > 170 else (86.25 if T > 80 else (61.75 if T > 1 else (17.25 if T > 0.15 else 10.75))))
def modulus(m32, x, a, f):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/MP**2; gaug = mv > 2*MW
    Gvis = unit*(12*(4/3)*x*x*(2 if gaug else 1) + 2*(4/3))/(128*math.pi); Gax = a*unit/(48*math.pi); T = 1.0
    for _ in range(40): T = (90/(math.pi**2*gstar(T)))**0.25*math.sqrt((Gvis + Gax)*MP)
    dN = (43/7)*(10.75/gstar(T))**(1/3)*Gax/Gvis + 0.134*f
    if T > MW/25: Om = 0.12*(MW/2700)**2
    else:
        g = gstar(T); H = math.sqrt(math.pi**2*g/90)*T*T/MP; s = 2*math.pi**2/45*g*T**3; Om = max(2.74e8*MW*H/(SV0*s), 0.12*(MW/2700)**2)
    return dict(m_vol=mv, T_R=T, dN=dN, Omega=Om, T_grav=0.033*(m32/2.6e5)**1.5)
# --- fixed layers (independent of the four dials) ---
base = dict(E['DIALS']); base = E['P'](E['D'](base))
G2 = 5e3 <= base['Vol'] <= 5e4; G3 = base['cmb_ok']
# --- V window in dN (G0), found once, checked against 200 samples ---
Vok = lambda d: not E['V'](dict(base, dN=d))['unmet']
def bis(lo, hi, tol=1e-9):
    pl = Vok(lo)
    while hi - lo > tol:
        m = (lo + hi)/2
        if Vok(m) == pl: lo = m
        else: hi = m
    return (lo + hi)/2
dlo, dhi = bis(0.0, 0.134), bis(0.134, 0.6)
random.seed(2587); samp = [random.uniform(0, 0.6) for _ in range(200)]
agree = sum(Vok(d) == (dlo <= d <= dhi) for d in samp)
G0 = (lambda d: dlo <= d <= dhi) if agree == 200 else Vok
LO = np.array([9, 0, 0.40, 0]); SP = np.array([4, 1, 0.60, 1])
def dials(u): v = LO + SP*np.asarray(u); return 10**v[0], v[1], v[2], v[3]
def check(u):
    m32, a, x, f = dials(u); M = modulus(m32, x, a, f)
    g = dict(G0=G0(M['dN']), G2=G2, G3=G3, G4_TR=M['T_R'] > 5e-3, G4_Om=M['Omega'] <= 0.12, G4_grav=M['T_grav'] > MW/25)
    marg = min(math.log10(M['T_R']/5e-3), (0.12 - M['Omega'])/0.12, math.log10(M['T_grav']/(MW/25)), min(M['dN'] - dlo, dhi - M['dN'])/(dhi - dlo))
    return all(g.values()), marg, g, M
# --- stage 1 ---
axes = [np.linspace(0, 1, n) for n in (17, 21, 25, 11)]
pts = []
for u in itertools.product(*axes):
    ok, mg, _, _ = check(u)
    if ok: pts.append((mg, u))
frac = len(pts)/np.prod([len(a) for a in axes])
edge_hits = {nm: any(u[i] in (0.0, 1.0) for _, u in pts) for i, nm in enumerate(['log_m32', 'a', 'x', 'f'])}
edge_lo = {nm: any(u[i] == 0.0 for _, u in pts) for i, nm in enumerate(['log_m32', 'a', 'x', 'f'])}
edge_hi = {nm: any(u[i] == 1.0 for _, u in pts) for i, nm in enumerate(['log_m32', 'a', 'x', 'f'])}
per_m = {}
for _, u in pts:
    k = f'{9 + 4*u[0]:.2f}'; m32, a, x, f = dials(u); r = per_m.setdefault(k, dict(a=[1, 0], x=[1, 0], f=[1, 0]))
    for nm, v in (('a', a), ('x', x), ('f', f)): r[nm] = [min(r[nm][0], v), max(r[nm][1], v)]
v6_in = {f'{lm}': check(((lm - 9)/4, 1.0, (0.722 - 0.4)/0.6, 1.0))[0] for lm in (9, 10, 11, 12, 13)}
# --- stage 2: helix zoom to the median ---
def zoom(c0, reverse=False):
    c = np.array(c0, float); span = np.ones(4); path = []
    for rnd in range(1, 41):
        grids = [np.clip(np.linspace(c[i] - span[i]/2, c[i] + span[i]/2, 9), 0, 1) for i in range(4)]
        if reverse: grids = [g[::-1] for g in grids]
        best = None
        for u in itertools.product(*grids):
            ok, mg, _, _ = check(u)
            if ok and (best is None or mg > best[0]): best = (mg, np.array(u))
        if best is None: break
        move = float(np.max(np.abs(best[1] - c))); c = best[1]; span /= 2; path.append(dict(round=rnd, margin=best[0], move=move))
        if move < 1e-4 and rnd > 1: break
    return c, path
res = dict(V_window=[dlo, dhi], V_window_samples_agree=f'{agree}/200', fixed=dict(Vol=base['Vol'], p_ann=base['p_ann'], G2=G2, G3=G3),
           stage1=dict(fraction=frac, n_pass=len(pts), edge_low=edge_lo, edge_high=edge_hi, per_m32=per_m), v6_point_inside=v6_in)
if not pts:
    res['verdict'] = 'EMPTY'
else:
    pts.sort(key=lambda t: -t[0]); start = pts[0][1]
    far = max(pts, key=lambda t: np.max(np.abs(np.array(t[1]) - np.array(start))))[1]
    cF, pF = zoom(start); cR, pR = zoom(far, reverse=True)
    conv = pF[-1]['move'] < 1e-4 and pR[-1]['move'] < 1e-4; same = float(np.max(np.abs(cF - cR))) < 1e-3
    ok, mg, goals, M = check(cF); m32, a, x, f = dials(cF)
    # G1 at the final point: forward and backward four-engine with the coupled dN
    def Nc(s): s['dN'] = M['dN']; return s
    Fp, _ = E['run']([Nc, E['D'], E['V'], E['P']], dict(Vol=1e4)); Bp, _ = E['run']([E['P'], E['V'], E['D'], Nc], dict(dN=0.12))
    G1 = all(abs(Fp[k]/Bp[k] - 1) < 1e-6 if Bp[k] else abs(Fp[k]) < 1e-12 for k in E['KEYS'])
    # boundary confirm from the centre along each dial
    edges = {}
    for i, nm in enumerate(['log_m32', 'a', 'x', 'f']):
        for side, end in (('low', 0.0), ('high', 1.0)):
            u_end = cF.copy(); u_end[i] = end
            if check(u_end)[0]: edges[f'{nm}_{side}'] = dict(edge=float((LO + SP*u_end)[i]), at_range_end=True); continue
            lo_, hi_ = cF[i], end
            while abs(hi_ - lo_) > 1e-6:
                mid = (lo_ + hi_)/2; um = cF.copy(); um[i] = mid
                if check(um)[0]: lo_ = mid
                else: hi_ = mid
            b = (lo_ + hi_)/2; d = 1e-4*(1 if end > b else -1)
            ui = cF.copy(); ui[i] = b - d; uo = cF.copy(); uo[i] = b + d
            edges[f'{nm}_{side}'] = dict(edge=float((LO + SP*np.array([b if j == i else 0 for j in range(4)]))[i]), at_range_end=False, confirmed=check(ui)[0] and not check(uo)[0])
    all_conf = all(e.get('confirmed', True) for e in edges.values())
    open_edges = [k for k, e in edges.items() if e['at_range_end']]
    Vfin = E['V'](dict(base, dN=M['dN']))
    res.update(centre=dict(m32=m32, a=a, x=x, f=f, margin=mg, goals=goals, G1_forward_backward=G1, modulus=M,
                           visible=dict(n_s=Vfin['n_s'], running=Vfin['running'], alpha_s=Vfin['alpha_s_out'], pull_DH=Vfin['pull_DH'], pull_Yp=Vfin['pull_Yp'], M_s=Vfin['M_s'], Vol=Vfin['Vol'])),
               zoom_forward=pF, zoom_reverse=pR, reverse_centre=dict(zip(['m32', 'a', 'x', 'f'], dials(cR))), converged=conv, reverse_agrees=same,
               edges=edges, edges_confirmed=all_conf, open_edges=open_edges)
    good = ok and G1 and conv and same and all_conf
    res['verdict'] = ('CLOSED-REGION' if not open_edges else 'OPEN-EDGE') if good else 'NOT-CLOSED'
json.dump(res, open(os.path.join(HERE, '../../field_tests/results/d2587_full_web.json'), 'w'), indent=1, default=float)
print(json.dumps({k: v for k, v in res.items() if k not in ('zoom_forward', 'zoom_reverse')}, indent=1, default=float))
print('zoom rounds F/R', len(res.get('zoom_forward', [])), len(res.get('zoom_reverse', [])))
