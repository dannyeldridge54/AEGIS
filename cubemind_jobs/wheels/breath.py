"""The breathing cell (C119, lock PREREG_C119_BREATHING_CELL + deviations 1-2). Danny's model as stated; data enter only as the lenses at the end.
  walls       proton (x = +1) and dark proton (x = -1); centre x = 0 is the singularity / flip axis
  roof/floor  the electric field and the dark electric field, joined across the centre
  partners    every visible particle has a dark partner (dilated mirror copy), laced across the centre by its portal, as the Higgs is:
              photon-dark photon (eps), Higgs-dark Higgs (lambda_HD), neutrino-dark neutrino (theta2); quarks, leptons, W, Z ride those three; gravity laces all
  tissue      points between the walls; each measures its side's binding, condensation temperature, atom size (the cups)
  breath      from the perfect mirror (every dilation 1), each dial breathes out and in over +-3 decades
  fracture    wherever a light changes between neighbouring breath points, the interval is split and measured again, 6 levels deep
  lenses      dark matter amount, gravity (Omega_m h2), lensing (S8), extra radiation (N_eff), dark condensation timing, self-interaction, the three laces
python breath.py   -> cloud_runs/C119_breath.json ; lens U48 puts the cell on the board"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
_RC = {}
def REG():   # C168: read once per change of the file
    p = os.path.join(HERE, 'data_registry.json'); t = os.path.getmtime(p)
    if _RC.get('t') != t: _RC.update(t=t, R=json.load(open(p)))
    return _RC['R']
NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
MIRROR = dict(d_p=1.0, d_e=1.0, d_a=1.0, xi=1.0, kappa=1.0, eps=0.0, lam_HD=0.0, theta2=0.0)
SPECIES = ['up', 'down', 'strange', 'charm', 'bottom', 'top', 'electron', 'muon', 'tau', 'nu_e', 'nu_mu', 'nu_tau', 'photon', 'gluon', 'W', 'Z', 'Higgs', 'proton', 'neutron']
LACE = dict(photon='eps', Higgs='lam_HD', nu_e='theta2', nu_mu='theta2', nu_tau='theta2', gluon='gravity')
def lace_of(s): return LACE.get(s, {'electron': 'eps', 'muon': 'eps', 'tau': 'eps', 'proton': 'eps', 'W': 'lam_HD', 'Z': 'lam_HD'}.get(s, 'lam_HD'))
def side(x, P):
    """constants on the side of point x (mirror: each side takes its wall's constants)."""
    R = REG(); a = 1/R['alpha_inv'][0]; me = R['m_e_MeV'][0]*1e-3; mp = R['m_p_GeV'][0]
    if x >= 0: return dict(a=a, me=me, mp=mp, T=1.0)
    return dict(a=a*P['d_a'], me=me*P['d_e'], mp=mp*P['d_p'], T=P['xi'])
def tissue(P, n=9):
    pts = []
    for i in range(n):
        x = -1 + 2*i/(n - 1); s = side(x, P); mu = s['me']*s['mp']/(s['me'] + s['mp'])
        B = s['a']**2*mu*1e9/2; Tc = B/52; a0 = 1.97327e-14/(s['a']*mu)        # eV, eV, cm
        pts.append(dict(x=x, B_eV=B, Tc_eV=Tc, T_seen_eV=Tc/s['T'], a_cm=a0, wall='dark proton' if x == -1 else 'proton' if x == 1 else 'centre' if x == 0 else ''))
    return pts
def lenses(P):
    R = REG(); L = {}
    if P.get('gravity_match'): P = dict(P, kappa=(R['omega_m'][0]/R['omega_b'][0] - 1)/P['d_p'])   # gravity weighs both walls: kappa fixed by Omega_m
    def pl(p): return 0.0 if abs(p) <= 2 else 1.0 if abs(p) <= 3 else 2.0
    ratio = P['kappa']*P['d_p']; rc = R['omega_c'][0]/R['omega_b'][0]; src = rc*math.hypot(R['omega_c'][1]/R['omega_c'][0], R['omega_b'][1]/R['omega_b'][0])
    L['dark_amount'] = pl((ratio - rc)/src)
    wm = R['omega_b'][0]*(1 + ratio); L['gravity_omega_m'] = pl((wm - R['omega_m'][0])/R['omega_m'][1])
    t = tissue(P, 3); dark = t[0]; Tseen = dark['T_seen_eV']
    S8 = 0.832*(1 - 0.10*min(1.0, 0.8/Tseen))*(1 - P.get('knob_S8', 0.0));   # C162 knob: extra suppression
    _des = R['S8_DESY6'] if 'S8_DESY6' in R else R['S8_DESY3']; L['lensing_S8_DES'] = pl((S8 - _des[0])/_des[1]); L['lensing_S8_Planck'] = pl((S8 - R['S8_Planck'][0])/R['S8_Planck'][1])
    if 'S8_KiDSLegacy' in R: L['lensing_S8_KiDS'] = pl((S8 - R['S8_KiDSLegacy'][0])/R['S8_KiDSLegacy'][1])   # C327: independent cosmic-shear survey beside DES Y6 and Planck   # C154: newest DES (Y6)
    dN = 6.14*P['xi']**4 + P.get('dN_axion', 0.0); L['extra_radiation'] = pl((3.044 + dN - R['N_eff'][0])/R['N_eff'][1])
    L['dark_condensation'] = 0.0 if Tseen > 0.8 else (1.0 if Tseen > 0.8/3 else 2.0)
    sig_m = math.pi*dark['a_cm']**2/(R['m_p_GeV'][0]*P.get('mp_scale', 1.0)*P['d_p']*1.783e-24)
    L['self_interaction'] = 0.0 if sig_m <= 1 else (1.0 if sig_m <= 10 else 2.0)
    L['lace_photon_eps'] = 0.0 if P['eps'] <= 1e-9 else (1.0 if P['eps'] <= 1e-7 else 2.0)
    # C124 (deviation 3, found by the slit screen): the Higgs lace is resonant when the walls are degenerate: mixing angle theta = lam v v_D / |m_h^2 - m_hD^2 + i m_h G_h|,
    # BR(h -> dark) ~ sin^2 theta (capped at 1/2) plus the non-resonant piece
    mh = R['m_h'][0]; mhD = mh*P.get('d_h', P['d_p']); th = P['lam_HD']*246*246*P.get('d_h', P['d_p'])/abs(complex(mh**2 - mhD**2, mh*4.1e-3))
    br = min(0.5, math.sin(min(th, math.pi/4))**2) + P['lam_HD']**2*(246/mh)**2/(4*math.pi)*1e2
    L['lace_Higgs'] = 0.0 if br <= R['BR_h_inv_95'][0] else 2.0
    # C125 (deviation 4, found by the centre observer): neutrino lace is resonant when the dark neutrino is degenerate with ours (d_nu = 1).
    # Mixing mass^2 = 2 sqrt(theta2) m^2 (m = 0.05 eV); if it beats the split, the pair is pseudo-Dirac with maximal mixing and solar neutrinos would flip:
    # solar/SNO bound delta m^2 <~ 1e-12 eV^2 (approximate, labelled). Otherwise the plain theta2 rule.
    mnu = 0.05; dnu = P.get('d_nu', 1.0); spl = mnu*mnu*abs(1 - dnu*dnu); mixm = 2*math.sqrt(P['theta2'])*mnu*mnu
    if mixm >= spl: L['lace_neutrino'] = 0.0 if math.hypot(mixm, spl) <= 1e-12 else 2.0
    else: L['lace_neutrino'] = 0.0 if P['theta2'] <= 1e-3 else (1.0 if P['theta2'] <= 1e-2 else 2.0)
    vals = dict(Omega_D_over_b=ratio, omega_m=wm, S8=S8, dN_eff=dN, T_dark_condense_seen_eV=Tseen, sigma_over_m_cm2_g=sig_m, BR_h_dark=br)
    return L, vals
def score(L): return sum({0.0: 0, 1.0: 4, 2.0: 16}[v] for v in L.values())
BREATH = dict(d_p=(1e-3, 1e3, 'log'), d_e=(1e-3, 1e3, 'log'), d_a=(1e-3, 1e3, 'log'), xi=(1e-3, 1.0, 'log'), kappa=(1e-3, 1e3, 'log'),
              eps=(1e-12, 1e-5, 'log'), lam_HD=(1e-4, 1.0, 'log'), theta2=(1e-6, 1e-1, 'log'))
def val(k, u): lo, hi, _ = BREATH[k]; return lo*(hi/lo)**u
def breathe(P0, k, n=25, depth=6):
    """breathe dial k out and in; fracture every interval where a light changes."""
    pts = {}
    def meas(u):
        if u not in pts: P = dict(P0); P[k] = val(k, u); pts[u] = lenses(P)[0]
        return pts[u]
    us = [i/(n - 1) for i in range(n)]
    for u in us: meas(u)
    for _ in range(depth):
        us = sorted(pts); new = []
        for a, b in zip(us, us[1:]):
            if pts[a] != pts[b]: new.append((a + b)/2)
        if not new: break
        for u in new: meas(u)
    us = sorted(pts); best = min(score(pts[u]) for u in us); band = [u for u in us if score(pts[u]) == best]
    edges = []
    for a, b in zip(us, us[1:]):
        flips = [l for l in pts[a] if pts[a][l] != pts[b][l]]
        if flips: edges.append(dict(at=val(k, (a + b)/2), flips=flips))
    return dict(best=best, band=(val(k, min(band)), val(k, max(band))), edges=edges, points=len(pts))
def run():
    L0, v0 = lenses(MIRROR); out = dict(mirror=dict(lights={k: NAME[x] for k, x in L0.items()}, values=v0, tissue=tissue(MIRROR)))
    print('PERFECT MIRROR (every dilation 1):', {k: NAME[x] for k, x in L0.items()})
    print('  values:', {k: f'{x:.3g}' for k, x in v0.items()})
    print('  tissue (x from dark wall to proton wall):'); [print(f"    x {p['x']:+.2f} {p['wall']:12s} B {p['B_eV']:.3g} eV  condenses {p['Tc_eV']:.3g} eV (seen {p['T_seen_eV']:.3g})  size {p['a_cm']:.3g} cm") for p in out['mirror']['tissue']]
    # joint breath: seeds over the five dilations together (corners, axis ends, centre, then a scattered fill), then breathe each dial from the best
    import itertools, random
    rnd_ = random.Random(119); base = dict(MIRROR); base.update(eps=1e-12, lam_HD=1e-4, theta2=1e-6, gravity_match=1); K = ['d_p', 'd_e', 'd_a', 'xi']
    seeds = [dict(base)] + [dict(base, **{k: val(k, u) for k, u in zip(K, c)}) for c in itertools.product((0.0, 0.5, 1.0), repeat=4)]
    seeds += [dict(base, **{k: val(k, rnd_.random()) for k in K}) for _ in range(1500)]
    sc = sorted(((score(lenses(p)[0]), i) for i, p in enumerate(seeds)))
    P = dict(seeds[sc[0][1]]); out['seeds'] = dict(n=len(seeds), best=sc[0][0], n_best=sum(1 for s_, _ in sc if s_ == sc[0][0]))
    good = [seeds[i] for s_, i in sc if s_ == sc[0][0]]
    out['seed_family'] = {k: (min(p[k] for p in good), max(p[k] for p in good)) for k in K}
    print(f"JOINT SEEDS: {len(seeds)} cells, best score {sc[0][0]} reached by {out['seeds']['n_best']}")
    print('  family of best cells (range of each dilation):', {k: f'{a:.3g}..{b:.3g}' for k, (a, b) in out['seed_family'].items()})
    for rnd in (1, 2):
        out[f'breath_{rnd}'] = {}
        for k in [kk for kk in BREATH if kk != 'kappa']:
            b = breathe(P, k); out[f'breath_{rnd}'][k] = b
            lo, hi = b['band']; cur = P[k]
            if not (lo <= cur <= hi): P[k] = math.sqrt(lo*hi)
        print(f'BREATH {rnd}:')
        for k, b in out[f'breath_{rnd}'].items():
            print(f"  {k:7s} band {b['band'][0]:.3g} .. {b['band'][1]:.3g}  (score {b['best']}, {b['points']} pts)  edges: " + '; '.join(f"{e['at']:.3g} {e['flips']}" for e in b['edges'][:4]))
    P['kappa'] = (REG()['omega_m'][0]/REG()['omega_b'][0] - 1)/P['d_p']; Lf, vf = lenses(P); out['cell'] = dict(dials=P, lights={k: NAME[x] for k, x in Lf.items()}, values=vf, tissue=tissue(P))
    print('CELL AFTER TWO BREATHS:', {k: f'{x:.3g}' for k, x in P.items()})
    print('  lights:', {k: NAME[x] for k, x in Lf.items()}); print('  values:', {k: f'{x:.3g}' for k, x in vf.items()})
    print('  partners and laces:', {s: lace_of(s) for s in SPECIES})
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'C119_breath.json'), 'w'), indent=1, default=float)
    return out
def board_u48(xi_D, dD_p, dD_e, dD_a, kappa_D, eps_D, lamHD, theta2_D, dD_nu=1.0, dD_h=None, mp_scale=1.0, knob_S8=0.0, dN_axion=0.0):   # C151 D1: dark Higgs ratio
    L, v = lenses(dict(xi=xi_D, d_p=dD_p, d_e=dD_e, d_a=dD_a, kappa=kappa_D, eps=eps_D, lam_HD=lamHD, theta2=theta2_D, d_nu=dD_nu, d_h=dD_h if dD_h else dD_p, mp_scale=mp_scale, knob_S8=knob_S8, dN_axion=dN_axion))
    return {'light_' + k: x for k, x in L.items()}
if __name__ == '__main__' and len(sys.argv) == 1: run()

# ---------------- C123 centre pulse through two slits (Danny: pulse in the centre, split experiment going outwards) ----------------
def screen(P, v):
    """what the screen reads when the visible wall is dilated by v (probe only) and the dark wall by P: numbers that see one side or both."""
    R = REG(); a = 1/R['alpha_inv'][0]; me = R['m_e_MeV'][0]*1e-3; mp = R['m_p_GeV'][0]
    def atom(al, m_e, m_p):
        mu = m_e*m_p/(m_e + m_p); B = al*al*mu*1e9/2; return B, B/52, 1.97327e-14/(al*mu)
    Bv, Tv, av = atom(a*v, me*v, mp*v)
    Bd, Td, ad = atom(a*P['d_a'], me*P['d_e'], mp*P['d_p'])
    # laces (C124, mirror scaling as a probe: dark Higgs mass and vev scale with the dark proton dilation, dark neutrino with the dark electron one)
    mh, vev, Gh = R['m_h'][0], 246.0, 4.1e-3; mhD = mh*P.get('d_h', P['d_p'])/v*v; mhv = mh*v; vD = vev*P.get('d_h', P['d_p'])
    hmix = P['lam_HD']*vev*v*vD/abs(complex(mhv**2 - mhD**2, mhv*Gh))                       # Higgs-dark Higgs mixing angle (resonant at degeneracy)
    mnu, mnuD = 0.05*v, 0.05*P['d_e']/100
    nmix = math.sqrt(P['theta2'])*0.05/max(abs(mnu - mnuD), 1e-6)                            # neutrino-dark neutrino mixing (resonant at degeneracy)
    return dict(higgs_lace=hmix, neutrino_lace=nmix, visible_binding=Bv, dark_binding=Bd, ratio_dark_to_visible_mass=P['kappa']*P['d_p']/v,
                condense_gap=math.log10((Td/P['xi'])/Tv), size_ratio=ad/av, self_int=math.pi*ad**2/(mp*P['d_p']*1.783e-24))
def slits(amps=(-0.5, -0.3, -0.1, -0.03, 0.03, 0.1, 0.3, 0.5, 1.0)):
    """pulse amplitude a from the centre. both: visible and dark walls both dilate by (1 + a); left: visible only; right: dark only.
    interference = log response(both) - [log response(left) + log response(right)] per screen reading (0 = the two paths just add)."""
    P0 = dict(d_p=1.0, d_e=100.0, d_a=100.0, xi=0.2, kappa=5.36, eps=1e-12, lam_HD=1e-3, theta2=1e-6)
    base = screen(P0, 1.0); rows = []
    def dark(f): return dict(P0, d_p=P0['d_p']*f, d_e=P0['d_e']*f, d_a=P0['d_a']*f)
    for a in amps:
        f = 1 + a; both = screen(dark(f), f); left = screen(P0, f); right = screen(dark(f), 1.0)
        lg = lambda s, k: math.log10(abs(s[k])/abs(base[k])) if k != 'condense_gap' else s[k] - base[k]
        row = dict(a=a)
        for k in base:
            row[k] = dict(both=lg(both, k), left=lg(left, k), right=lg(right, k), interference=lg(both, k) - lg(left, k) - lg(right, k))
        rows.append(row)
    print('CENTRE PULSE through two slits (left = proton wall, right = dark wall); numbers are log10 shifts on the screen')
    for k in base:
        print(f'  {k}:')
        for r in rows:
            x = r[k]; tag = 'DARK FRINGE (paths cancel)' if abs(x['both']) < 1e-9 and (abs(x['left']) > 1e-6 or abs(x['right']) > 1e-6) else ('interference' if abs(x['interference']) > 1e-6 else '')
            print(f"    a {r['a']:+.2f}  both {x['both']:+.3f}  left {x['left']:+.3f}  right {x['right']:+.3f}  interference {x['interference']:+.3f}  {tag}")
    json.dump(rows, open(os.path.join(HERE, 'cloud_runs', 'C123_slits.json'), 'w'), indent=1)
    return rows
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'slits': slits()

# ---------------- C125 observer at the centre: flip-flop between the walls, layer by layer (Danny) ----------------
def observer(P, layers=8):
    """centre observer with a clock. Two-state system (visible state, dark partner), masses m and m d, mixing mass-squared 2 delta m (delta = lace x m):
    sin^2 2theta = (2 delta m)^2/((2 delta m)^2 + (m^2 (1 - d^2))^2); oscillation rate w = sqrt(...)/(2 E) [GeV], hbar = 6.582e-25 GeV s.
    Layers = decades of time out from the lens's own clock (Higgs: its lifetime; relic neutrinos: today's age, E ~ 1e-3 eV x 3 for the CnuB).
    Higgs decays while it flips: time-averaged flip = sin^2 2theta x x^2/(2 (1 + x^2)), x = w/Gamma_h.  Neutrino: flip at time t = sin^2 2theta sin^2(w t/2).
    Photon: both photons massless -> the mixing rotates away; the only leak is the millicharge eps (flip = eps^2)."""
    R = REG(); hb = 6.582e-25; out = {}
    m = R['m_h'][0]; dl = P['lam_HD']*246*246/m; d = P['d_p']; sp = m*m*(1 - d*d); mix = 2*dl*m
    s22 = mix*mix/(mix*mix + sp*sp) if (mix or sp) else 0.0; w = math.sqrt(mix*mix + sp*sp)/(2*m); x = w/4.1e-3
    out['Higgs'] = dict(sin2_2theta=s22, flips=[s22*x*x/(2*(1 + x*x))]*layers, clock='Higgs lifetime 1.6e-22 s')
    m = 0.05e-9; dl = math.sqrt(P['theta2'])*m; d = P.get('d_nu', 1.0); sp = m*m*(1 - d*d); mix = 2*dl*m; E = 3e-13
    s22 = mix*mix/(mix*mix + sp*sp) if (mix or sp) else 0.0; w = math.sqrt(mix*mix + sp*sp)/(2*E)
    ts = [4.35e17*10**(k - layers + 1) for k in range(layers)]
    out['neutrino'] = dict(sin2_2theta=s22, flips=[s22*math.sin(w*t/hb/2)**2 if w*t/hb < 50 else s22/2 for t in ts], clock='age of the universe, layers = decades back from today')
    out['photon'] = dict(sin2_2theta=0.0, flips=[P['eps']**2]*layers, clock='massless: rotates away; millicharge leak eps^2')
    for v in out.values(): v['containment'] = 1 - max(v['flips'])
    return out
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'observer':
    base = dict(d_p=1.0, d_e=100.0, d_a=100.0, xi=0.2, kappa=5.36, eps=1e-12, lam_HD=1e-6, theta2=1e-6)
    res = {}
    for tag, P in (('exact mirror, lam 1e-6', base), ('exact mirror, lam 1e-3', dict(base, lam_HD=1e-3)), ('walls split 10%', dict(base, d_p=1.1, lam_HD=1e-3)),
                   ('walls split 2x', dict(base, d_p=2.0, lam_HD=1e-3)), ('neutrino walls degenerate', dict(base, d_nu=1.0)), ('neutrino walls 2x apart', dict(base, d_nu=2.0))):
        o = observer(P); res[tag] = o
        print(f'{tag:28s} ' + '  '.join(f"{k}: max flip {max(v['flips']):.3g} contained {v['containment']:.3g}" for k, v in o.items()))
    json.dump(res, open(os.path.join(HERE, 'cloud_runs', 'C125_observer.json'), 'w'), indent=1)

# ---------------- C130 bounce between the mirror and the data (Danny: a wave bouncing back and forth, triangulating at the endpoints) ----------------
BK = ['d_p', 'd_e', 'd_a', 'xi', 'd_nu']          # log10 of each = 0 at the exact mirror
def cell(u, laces=(1e-12, 1e-6, 1e-20)):
    P = dict(zip(BK, [10**x for x in u])); P.update(eps=laces[0], lam_HD=laces[1], theta2=laces[2], gravity_match=1, kappa=1.0); return P
def sc(u):
    L, v = lenses(cell(u)); return score(L), L
REACH = dict(e=3, p=3)
def bounce(rounds=12, seed=7):
    import random
    rnd = random.Random(seed); u = [0.0]*len(BK); path = []
    s0, L0 = sc(u); path.append(dict(stroke='start: exact mirror', u=list(u), score=s0, out=[k for k, x in L0.items() if x == 2.0]))
    # the data end: best reachable score (joint seeds in log space around the mirror)
    best = (s0, list(u))
    for _ in range(4000):
        t = [rnd.uniform(-1, REACH['e']) if k in ('d_e', 'd_a') else rnd.uniform(-3, REACH['p']) if k == 'd_p' else rnd.uniform(-3, 0) if k == 'xi' else rnd.uniform(-1, 1) for k in BK]
        s, _ = sc(t)
        if s < best[0]: best = (s, t)
    target = best[0]
    for r in range(rounds):
        # data stroke: walk to the data end from where we are (coordinate moves that lower the score)
        s, _ = sc(u); step = 1.0
        while s > target and step > 1e-3:
            moved = False
            for i in range(len(BK)):
                for sg in (1, -1):
                    t = list(u); t[i] += sg*step; st, _ = sc(t)
                    if st < s: u, s, moved = t, st, True
            if not moved: step /= 2
        if s > target: u = list(best[1]); s = target
        path.append(dict(stroke=f'{r + 1} out to the data', u=list(u), score=s))
        # mirror stroke: slide every dial back toward the mirror as far as the score stays at the data end (bisection = triangulate the endpoint)
        walls = {}
        for i in sorted(range(len(BK)), key=lambda i: -abs(u[i])):
            lo, hi = 0.0, 1.0                                     # fraction of the way back to 0
            for _ in range(30):
                mid = (lo + hi)/2; t = list(u); t[i] = u[i]*(1 - mid)
                if sc(t)[0] <= target: lo = mid
                else: hi = mid
            t = list(u); t[i] = u[i]*(1 - lo); tb = list(u); tb[i] = u[i]*(1 - min(1.0, hi + 1e-6))
            Lin, Lout = sc(t)[1], sc(tb)[1]; walls[BK[i]] = [k for k in Lout if Lout[k] > Lin[k]]
            u = t
        s, L = sc(u); path.append(dict(stroke=f'{r + 1} back toward the mirror', u=list(u), score=s, walls=walls))
        if r > 0 and max(abs(a - b) for a, b in zip(path[-1]['u'], path[-3]['u'])) < 1e-4: break
    return path, target
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'bounce':
    if len(sys.argv) > 2: REACH.update(e=float(sys.argv[2]), p=float(sys.argv[3]))
    path, target = bounce()
    print(f'data end score {target} (0 = every lens IN, 16 = one OUT)')
    for p in path:
        print(f"  {p['stroke']:30s} score {p['score']:3d}  distance from mirror (dex) " + '  '.join(f'{k} {x:+.3f}' for k, x in zip(BK, p['u'])))
        if p.get('walls'): print('      walls hit sliding back: ' + '; '.join(f'{k}: {w}' for k, w in p['walls'].items() if w))
    fin = path[-1]; P = cell(fin['u']); L, v = lenses(P)
    print('SETTLED (smallest break from the mirror that the data allows):')
    print('  dark/visible:', {k: f'{10**x:.4g}' for k, x in zip(BK, fin['u'])}, ' kappa (gravity) %.3g' % ((REG()['omega_m'][0]/REG()['omega_b'][0] - 1)/P['d_p']))
    print('  lights:', {k: NAME[x] for k, x in L.items()}); print('  values:', {k: f'{x:.3g}' for k, x in v.items()})
    json.dump(dict(path=path, target=target), open(os.path.join(HERE, 'cloud_runs', 'C130_bounce.json'), 'w'), indent=1, default=float)
