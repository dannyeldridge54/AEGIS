import functools
"""The field mirror (Danny, 30 Nov): the program is laid out the way the field is.
  SOURCES   the geometry itself (fold or quiver + host): cycles, stacks, intersections, fluxes -> structural facts, computed, never typed in.
  MASTER    the few true choices (moduli and initial conditions): Vol or unification, W0, g_s, N_e, C_loop, theta_a, soft sign ...
  STRINGS   every other number flows from those along a coupling: Vol -> M_s; W0, Vol, g_s -> m32; m32, Vol, p -> soft masses; couplings -> running -> M_PS;
            M_PS -> monopole relic; inflation branch -> H_inf, r; geometry -> chi_eff, room, D3 budget ... (one thread per quantity, no duplicates).
  LENSES    the places where the field meets observation: each board unit is a lens (collider, flavour, CMB, BBN, galaxies, lab) reading the strings.
  COLLECTION all lenses at once: light counts, numeric pulls, and the honesty ledger (free master parameters vs data anchors).
    python field.py <candidate>      spin the whole field at once from its sources and master state
Every candidate in wheel_config.json gains 'master' (true choices) and 'source' (how its geometry facts are computed)."""
import json, os, sys, math, glob, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); CR = os.path.join(HERE, 'cloud_runs')
import wheel as WH
MP = 2.435e18

# ---------------- sources: geometry facts computed from the geometry ----------------
def _ring(key):
    h, O7 = key.split(':'); return pickle.load(open(f'{CR}/ring_cache/{h}_{O7}.pkl', 'rb'))
def o7_spin(c):
    """necessary spin test on the refined ring incl. copy classes: w2(O7) = D|_D mod 2 (CY) -> every D.D.D_j even."""
    st = c['state']; Ke = st['Ke']; o = st['O']
    import numpy as np; v = np.rint(Ke[o, o, :]).astype(int); return 1.0 if all(x % 2 == 0 for x in v) else 0.0
LOOP_LAMBDA_DP3 = math.sqrt(2)/(3*math.sqrt(6))   # dP3 cycle: vol term (sqrt2/3) kappa^(-1/2) tau^(3/2), kappa = 6 (C349: four toric dP3 divisors on the host in every phase; C350: two of them sit off the O7 of the board's flip -> an O(1) E3 with a = 2 pi; which one is the inflaton stays postulated)
def loop_beta(Vol, lam, a): return 1.5*a**-1.5*lam*math.log(Vol)**1.5   # 2604.07288 eq. (19)
def loop_r(Vol, W0, gs, lam, a, As, eK=1.0):
    """C344: r = 2 V0/(3 pi^2 A_s), V0 = beta Vhat/Vol^3, Vhat = g_s e^Kcs W0^2/(8 pi) (M_P = 1)"""
    return 2*loop_beta(Vol, lam, a)*gs*eK*W0**2/(8*math.pi)/Vol**3/(3*math.pi**2*As)
def loop_teeth():
    """the paper's benchmark (lambda = 1, beta = W0 = g_s e^Kcs = 2, Vol = 1743 N^(5/11), N = 52) must give its Table-1 r = 1.7-1.8e-5"""
    Vol = 1743*52**(5/11); r = 2*2*2*2**2/(8*math.pi)/Vol**3/(3*math.pi**2*2.1e-9); return 1.6e-5 <= r <= 1.9e-5, r

def dark_plasma_mass(dD_a, dD_e, dD_p, xi):
    """C328: omega_p of the dark plasma at dark recombination (GeV). T_vis = alpha_D^2 mu / 104 / xi (as U72); n_e = rho_DM(z) / m_H,D"""
    al = dD_a/137.035999; me = dD_e*0.51099895e-3; mp = dD_p*0.93827; mu = me*mp/(me + mp); T = al*al*mu/2/52/max(xi, 1e-30)
    z = T/2.348e-13; n = 0.12*1.0537e-5*(1 + z)**3/(mp + me)*(1.97327e-14)**3; return math.sqrt(4*math.pi*al*n/me)
def n_o3(weights, deg, k):
    import poles; return float(sum(1 for c in poles.fixed_components(weights, deg, k) if c['dim'] == 0))
@functools.lru_cache(maxsize=None)
def n_o3_toric(h, k):
    """C309 D1: isolated O3 count on the RESOLVED host from the toric tool (sieve.toric, cached), engine index k (0-based; flips x_k -> -x_k).
    Adopted only if clean: no O5 component, the same count in every phase; else -1 (not counted)."""
    try:
        e = [r for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hodge_all.json'))) if r['hash'] == h][0]
        from sieve import toric as TO; o = TO.analyse(e['w'], e['d'], flip=(k,), ntri=10, seed=309); ph = o['phases']
        n = {p['N_O3'] for p in ph}
        return float(n.pop()) if len(n) == 1 and not any(p['O5_present'] for p in ph) else -1.0
    except Exception: return -1.0
def source_quiver_dp3(spec):
    """C146 one host: SM-like quiver at the dP3 point (C122 18-field phase, C137 unique superpotential) on spec['host']; dark wall at the swapped dP1 pair."""
    import dpquiver as DQ
    host = spec['host']; h, O7 = host.split(':'); c = _ring(host); st = c['state']
    hod = json.load(open(f'{CR}/c90_index.json')).get(h, {}).get('hodge')
    if hod is None:
        for f in glob.glob(f'{CR}/C84_triangle_[01].json') + glob.glob(f'{CR}/C90tri_[01].json'):
            for r in json.load(open(f)):
                if r.get('hash') == h and r.get('hodge'): hod = r['hodge']
    sm = json.load(open(f'{CR}/C122_dPn_SM.json'))['dP3']; s18 = [x for x in sm if x['fields'] == int(spec.get('fields', 18))][0]['best'] if not spec.get('d7') else [x for x in sm if x['fields'] == int(spec.get('fields', 18)) and x['best']['D7_needed'] == int(spec['d7'])][0]['best']   # C405: dP3 quiver phase (fields, D7 budget) selectable
    triv = DQ.trivial_cycles(host, 3); shrink = {r['key']: r for r in json.load(open(f'{CR}/C121_shrink_dP3.json'))}.get(host, {})
    pairs = [l for l in st['lab'] if st['sig'][st['lab'].index(l)] != st['lab'].index(l)]
    return dict(kind='dP3', visible_local=1.0, quiver_singlets=1.0, higgs_genus=1.0, higgs_parity=1.0, yukawa_points=2.0, ps_vectorlike=1.0,
                Y_massless_clean=1.0 if any(t['trivial'] >= 1 for t in triv) else 0.0, ps_baryon_protected=1.0, fS_fold_over_v6=-1.0, thread_on_visible=0.0,
                visible_mode=2.0, NY_u=0.0, NY_d=0.0, quiver_D7_min=float(s18['D7_needed']), quiver_tadpole_solutions=1.0,
                chi_geom=2.0*(hod[1] - hod[0]), fold_room_whitney=c['room'], fold_h21m=st['bulk']/0.39 - 1, bulk_min=st['bulk'],
                dPn_available=1.0 if shrink.get('shrink_ratio', 0) > 1e3 else 0.0, fold_O7_spin=o7_spin(c), d7_tadpole_eff=1.0 if 2*s18['D7_needed'] <= c['room'] else 0.0,
                **vacuum_reach(host), dark_pair_present=1.0 if pairs else 0.0, N_O3=n_o3_toric(h, int(O7[1:])), quiver_higgs=min(1.0, float(s18['higgs'])))   # C430 NHIGGS: arrows -> at most 1 true pair (agent Z)   # C309 D1; C318 Higgs pairs
def vacuum_reach(host):
    """C399: folded measuring tools for the host (vacuum_reach.json); unmeasured hosts get -1 / 0 (honest holes, EDGE lights)"""
    t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vacuum_reach.json'))).get(host or '', {})
    return dict(vac_w0_point=float(t.get('vac_w0_point', 0.0)), vac_twin=float(t.get('vac_twin', 0.0)), vac_N_gs=float(t.get('vac_N_gs', -1.0)))
def source_quiver(spec):
    if spec.get('kind') == 'dP3': return source_quiver_dp3(spec)
    import quiver as Q
    assert Q.validate()['PASS'], 'quiver control failed'
    S = Q.pati_salam(); ok = [x for x in S if x['anomaly_ok']]
    out = dict(visible_local=1.0, quiver_singlets=1.0, higgs_genus=1.0, higgs_parity=1.0, yukawa_points=2.0,
               ps_vectorlike=1.0, Y_massless_clean=1.0, ps_baryon_protected=1.0, fS_fold_over_v6=-1.0, thread_on_visible=0.0,
               visible_mode=2.0, NY_u=0.0, NY_d=0.0,                      # D3 Pati-Salam quiver: no hypercharge flux exists (Y non-abelian)
               quiver_D7_min=float(min(x['D7'] for x in ok)) if ok else -1.0, quiver_tadpole_solutions=float(len(ok)))
    host = spec.get('host')
    if host:
        h, O7 = host.split(':'); c = _ring(host); st = c['state']
        hod = None
        for f in glob.glob(f'{CR}/C84_triangle_[01].json') + glob.glob(f'{CR}/C90tri_[01].json'):
            for r in json.load(open(f)):
                if r.get('hash') == h and r.get('hodge'): hod = r['hodge']
        if hod is None: hod = json.load(open(f'{CR}/c90_index.json')).get(h, {}).get('hodge')
        emb = {}
        for fn in ('C110_embed_shrink.json', 'C121_shrink_dP1.json', 'C121_shrink_dP2.json', 'C121_shrink_dP3.json'):
            if os.path.exists(f'{CR}/{fn}'): emb.update({r['key']: r for r in json.load(open(f'{CR}/{fn}'))})
        emb = emb.get(host, {})
        out.update(chi_geom=2.0*(hod[1] - hod[0]), fold_room_whitney=c['room'], fold_h21m=st['bulk']/0.39 - 1, bulk_min=st['bulk'],
                   dPn_available=1.0 if emb.get('P2') else 0.0, fold_O7_spin=o7_spin(c),
                   d7_tadpole_eff=1.0 if (ok and out['quiver_D7_min'] <= c['room']) else 0.0)
        if spec.get('weights'): out['N_O3'] = n_o3(spec['weights'], spec['degree'], int(O7[1:]))
    if host: out.update(vacuum_reach(host))
    return out
def source_fold(spec):
    c = _ring(spec['fold']); st = c['state']
    out = dict(fold_room_whitney=c['room'], fold_h21m=st['bulk']/0.39 - 1, bulk_min=st['bulk'], fold_O7_spin=o7_spin(c), visible_mode=1.0, NY_u=0.0, NY_d=0.0)
    if spec.get('weights'): out['N_O3'] = n_o3(spec['weights'], spec['degree'], int(spec['fold'].split(':')[1][1:]))
    out.update(spec.get('facts', {})); return out

# ---------------- strings: one thread per quantity ----------------
import functools
@functools.lru_cache(None)
def running_unify():
    """quiver: g4 = gL = gR at M_s (all D3 factors share the dilaton) -> (M_s, M_PS, alpha^-1) from the C69 running."""
    from scipy.optimize import brentq
    src = open(os.path.join(CR, 'c69_ps_axes.py')).read(); g = {}; exec(src[:src.index('f = lambda lm')], g); best = None
    for lMs in [x/40 for x in range(600, 760)]:
        g['M_s'] = 10**lMs; f = lambda lm: g['at_Ms'](10**lm)['aL'] - g['at_Ms'](10**lm)['aR']
        grid = [(lm, f(lm)) for lm in [x/10 for x in range(40, int(lMs*10))]]
        for (a, fa), (b, fb) in zip(grid, grid[1:]):
            if fa*fb < 0:
                lm = brentq(f, a, b); r = g['at_Ms'](10**lm); d = abs(r['a4'] - r['aL'])
                if best is None or d < best[0]: best = (d, 10**lMs, 10**lm, (r['a4'] + r['aL'] + r['aR'])/3)
    return dict(M_s=best[1], M_PS=best[2], alpha_inv=best[3], unif_resid=best[0])

import functools as _fts
def _REGF():   # C163 speed: the registry is read once per change of the file, not on every spin
    p = os.path.join(HERE, 'data_registry.json'); return _reg_at(p, os.path.getmtime(p))
@_fts.lru_cache(maxsize=4)
def _reg_at(p, mt): return json.load(open(p))
_YT_DENSE = {}
def _yt_hi_at(msoft):   # C233 speed: one dense RG solution M_t -> 1e19 per boundary (same ODE, same tolerances), read at any scale (was one solve per scale)
    import sys as _s, math as _m; _s.path.insert(0, __import__('os').path.join(__import__('os').environ.get('AEGIS_REPO') or __import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..')), *'tools/seed'.split('/'))); import mh as _mh
    from scipy.integrate import solve_ivp as _ivp
    key = tuple(_mh.Y0)
    if key not in _YT_DENSE: _YT_DENSE[key] = _ivp(_mh.beta, (_m.log(_mh.MT), _m.log(1e19)), list(_mh.Y0), rtol=1e-10, atol=1e-12, dense_output=True).sol
    return float(_YT_DENSE[key](_m.log(msoft))[3]) if msoft > _mh.MT else float(_mh.Y0[3])
def strings(master, src, branch):
    d = {}; _GS = master.get('g_s', 0.12 if src.get('kind') == 'dP3' else 0.38)   # C253 (referee): ONE g_s default for the whole field (dP3 branch used 0.12, the rest 0.38)
    if branch == 'quiver' and src.get('kind') == 'dP3':
        # C146: no Pati-Salam -> the volume comes from the LVS closure itself (chi of the host, g_s, W0; a = 2 pi, A = 1), not from PS unification
        chi_ = src['chi_geom']; gs_ = _GS; W0_ = master.get('W0', 10.0); a_ = 2*math.pi
        xi_ = abs(chi_)*1.2020569/(2*(2*math.pi)**3); ts_ = (xi_/(2*gs_**1.5))**(2/3); Vol_ = 3*W0_*math.sqrt(ts_)/(4*a_)*math.exp(a_*ts_)
        _Ms0 = __import__('scales').MS(Vol_, gs_); d.update(Vol=Vol_, M_s_in=_Ms0, M_PS=_Ms0, alpha_G_inv=float('nan'), d_a4_aL=0.0, ps_coupling_match=1.0, tau_s_LVS=ts_)
        # C148: sin^2 theta_W from the dP quiver at its singular point (equal couplings, k_Y = 1.123 from the dP3 hypercharge solution)
        Ms_ = _Ms0; Msoft_ = (math.sqrt(gs_/(8*math.pi))*W0_*MP/Vol_)*Vol_**(-master.get('p', 1.0))
        MX_ = Ms_*Vol_**(1/6) if master.get('winding_running') else Ms_; d['M_X_run'] = MX_   # C264: D3 at a singularity - running continues to the winding scale V^(1/6) M_s (0901.4350)
        t1_ = math.log(min(Msoft_, Ms_)/91.19)/(2*math.pi); t2_ = max(0.0, math.log(MX_/Msoft_))/(2*math.pi)
        _R = _REGF(); _a2 = _R['alpha2_inv_MZ'][0]; _a3 = 1/_R['alpha_s'][0]   # C151: anchors from the registry
        a2_ = _a2 - (-19/6)*t1_ - 1*t2_; a3_ = _a3 - (-7)*t1_ - (-3)*t2_; aG_ = (a2_ + a3_)/2
        aY_MZ = 1.123*aG_ + 11.0*t2_ + (41/6)*t1_   # C430 REFFIX R1: unnormalised alpha_Y^-1 runs with (5/3) b1
        if master.get('knob_tauY') is not None: aY_MZ += 2*0.25*master['knob_tauY']
        if master.get('tauY_loop'): d['tauY_loop_val'] = (gs_**2*Vol_*(master.get('loop_R') or 1.0))**(2/3); aY_MZ += 2*0.25*d['tauY_loop_val']   # C429 LOOPTAU: fibre (4,-1) at its loop minimum, c = 1/2   # C161 knob: D7 U(1) on a spare cycle, c = 1/2: k_Y aG -> k_Y aG + 2 c^2 tau
        d['sin2w_pred'] = (1/aY_MZ)/((1/aY_MZ) + 1/_a2); d['a23_split'] = abs(a2_ - a3_)/aG_; d['alpha_G_inv'] = aG_
        d['alphaEM_inv_MZ'] = _a2 + aY_MZ   # C176: alpha_EM^-1(M_Z) = alpha_2^-1 + alpha_Y^-1 from the field's own running
        # C159 (PREREG_C159_HYPERCHARGE_D7): weight still needed, and whether one D7 U(1) on an available cycle supplies it with an allowed coefficient c
        from scipy.optimize import brentq as _bq
        _sw = _R['sin2w_MZ'][0]; _run = 11.0*t2_ + (41/6)*t1_   # C430 REFFIX R1
        _fk = lambda k: (1/(k*aG_ + _run))/((1/(k*aG_ + _run)) + 1/_a2) - _sw
        try: _kn = _bq(_fk, 0.01, 20) if _fk(0.01)*_fk(20) < 0 else float('nan')   # C430 REF2 N1: physical bracket; nan only without a sign change
        except Exception: _kn = float('nan')
        d['kY_needed'] = _kn
        _need = (_kn - 1.123)*aG_/2; _cyc = dict(tau_s=ts_, tau_b=Vol_**(2/3), **({'knob_tauY': master['knob_tauY']} if master.get('knob_tauY') else {}), **({'tau_fibre_loop': d['tauY_loop_val']} if master.get('tauY_loop') else {})); best_ = (9.9, None)   # C161: a knob cycle joins the available cycles while turned
        for _c in (1/6, 1/3, 1/2, 2/3, 1.0, 1.5):
            for _nm, _t in _cyc.items():
                _dev = abs(_c**2*_t/_need - 1); best_ = min(best_, (_dev, f'c={_c:.3g} on {_nm}'))
        d['hyperD7_dev'] = best_[0]; d['hyperD7_best'] = best_[1]; d['tauY_needed_c1'] = _need
    elif branch == 'quiver':
        u = running_unify(); d['ps_coupling_match'] = 1.0 if u['unif_resid'] < 0.5 else 0.0; d.update(M_s_in=u['M_s'], M_PS=u['M_PS'], alpha_G_inv=u['alpha_inv'], d_a4_aL=u['unif_resid'], Vol=(__import__('scales').VOL_from_MX(u['M_s'], _GS) if master.get('winding_running') else __import__('scales').VOL_from_MS(u['M_s'], _GS)))   # C250: Vol from M_s in the locked convention (was (M_P/M_s)^2)
        if master.get('winding_running'): d['M_X_run'] = u['M_s']; d['M_s_in'] = __import__('scales').MS(d['Vol'], _GS)   # C264: the couplings meet at the winding scale M_X; the string scale sits V^(1/6) below it
    else: d.update(Vol=master['Vol'], M_s_in=__import__('scales').MS(master['Vol'], _GS), M_PS=master.get('M_PS', 6.55e12))
    Vol = d['Vol']
    # inflation branch -> H_inf, r (one thread)
    if master.get('inflation') == 'fibre':
        N = master.get('N_e', 58); ns = 0.970 + ((1 - 2/N - 9/N**2) - (1 - 2/58 - 9/58**2)); r = 6*(ns - 1)**2
        d['infl_ns'] = ns; d['infl_Nstar'] = N   # C430 FIBRE: U4 sees the fibre n_s
        try:
            import kmi_i as _KMI; _ko = _KMI.kmi(Vol, d.get('W0') or master.get('W0', 3.79), master.get('g_s') or _GS, abs(src.get('chi_geom', -72)), 'fibre')
            _a = float(_ko.get('A_s') or 'nan'); d['infl_As'] = _a/_REGF()['A_s'][0] if _a == _a and _a > 0 else 1e9   # nan/no solution -> wall
        except Exception: d['infl_As'] = 1e9
    elif master.get('inflation') == 'serapis':
        r = 5.37e-4      # C148 G42: the plateau inflaton's own prediction (D1637: r 5.33-5.42e-4 across the derived reheating band) - derived, not chosen
    elif master.get('inflation') == 'blowup':   # C227: Conlon-Quevedo blow-up inflaton at the field's own point (blowup.py); r, n_s, A_s/A_obs threaded
        import blowup as BU_; gs_b = _GS; W0_b = master.get('W0', 10.0); chi_b = abs(src.get('chi_geom', master.get('chi', 72.0))) or 72.0
        _Ns = master.get('N_e')
        if _Ns is None and Vol > 0:   # C245: N* from the matching equation at this field's own reheating (was fixed at 55)
            import sys as _s2; _s2.path.insert(0, __import__('os').path.join(__import__('os').environ.get('AEGIS_REPO') or __import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..')), *'tools/serapis_calc'.split('/'))); import nstar as _NS
            _m32b = math.sqrt(gs_b/(8*math.pi))*W0_b*MP/Vol; _mib = 2*_m32b*math.log(MP/_m32b); _Gb = (master.get('kappa_decay') or 1.0)*_mib**3/(8*math.pi*MP**2)
            _Trb = (90/(math.pi**2*228.75))**0.25*math.sqrt(_Gb*MP); _o0 = BU_.observables(Vol, W0_b, Nstar=55, npts=40000, gs=gs_b, chi=chi_b)
            try:   # C245 D1 (referee): iterate N* with r taken at N* itself, from 55, until |dN| < 0.05
                _Ns = float(_NS.Nstar(_o0['r'], 1.0, _Trb)) if _o0 and _o0['r'] > 0 else 55.0; d['infl_Nstar_converged'] = 0.0
                for _k in range(8):
                    _ok = BU_.observables(Vol, W0_b, Nstar=_Ns, npts=40000, gs=gs_b, chi=chi_b)
                    if not _ok or _ok['r'] <= 0: break
                    _Nn = float(_NS.Nstar(_ok['r'], 1.0, _Trb)); _dN = abs(_Nn - _Ns); _Ns = _Nn
                    if _dN < 0.05: d['infl_Nstar_converged'] = 1.0; break
            except (ValueError, ZeroDivisionError): _Ns = 55.0
        _Ns = _Ns or 55.0; d['infl_Nstar'] = _Ns
        _o = BU_.observables(Vol, W0_b, Nstar=_Ns, npts=40000, gs=gs_b, chi=chi_b) if Vol > 0 else None   # C228: 40k grid
        if _o: r = _o['r']; d['infl_ns'] = _o['n_s']; d['infl_As'] = _o['A_s']/_REGF()['A_s'][0]
        else: r = 1e-30; d['infl_ns'] = 0.5; d['infl_As'] = 1e9   # no slow-roll solution: a wall, not a crash
    elif master.get('inflation') == 'loopblowup':   # C266 H2: loop blow-up inflation (2403.04831; 2502.14953): n_s = 1 - 5/(4 N*), r = (9/8) phi*^2/N*^2, phi* = 0.06 N*^(7/22)
        import sys as _s3; _s3.path.insert(0, __import__('os').path.join(__import__('os').environ.get('AEGIS_REPO') or __import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..')), *'tools/serapis_calc'.split('/'))); import nstar as _NS3
        _m32L = math.sqrt(_GS/(8*math.pi))*master.get('W0', 10.0)*MP/Vol; _miL = 2*_m32L*math.log(MP/_m32L); _GL = (master.get('kappa_decay') or 1.0)*_miL**3/(8*math.pi*MP**2)
        _TrL = (90/(math.pi**2*228.75))**0.25*math.sqrt(_GL*MP); _cL = master.get('loop_phi_coeff') or 0.06; _rL = lambda N: (9/8)*(_cL*(N + 0.625)**(7/22))**2/(N + 0.625)**2; _NL = 52.0; d['infl_Nstar_converged'] = 0.0   # C286: e-folds counted from phi = 0 (N* + 0.625, the |eta| = 1 end); C344: phi* coefficient loop_phi_coeff toggleable (default 0.06, 2403.04831)
        for _k in range(30):
            try: _Nn = float(_NS3.Nstar(_rL(_NL), 1.0, _TrL))
            except (ValueError, ZeroDivisionError): break
            _dN = abs(_Nn - _NL); _NL = _Nn
            if _dN < 1e-3: d['infl_Nstar_converged'] = 1.0; break
        r = _rL(_NL)
        if master.get('loop_selfconsistent'):   # C344: r from the host's own V0 (2604.07288 eq. 7, 18, 19), not the paper's benchmark phi* = 0.06 N^(7/22)
            r = loop_r(Vol, master.get('W0', 10.0), _GS, master.get('loop_lambda') or LOOP_LAMBDA_DP3, master.get('loop_a') or 2*math.pi, _REGF()['A_s'][0])
            for _k in range(30):
                try: _Nn = float(_NS3.Nstar(r, 1.0, _TrL))
                except (ValueError, ZeroDivisionError): break
                _dN = abs(_Nn - _NL); _NL = _Nn
                if _dN < 1e-3: break
        d['infl_Nstar'] = _NL; d['infl_ns'] = 1 - 5/(4*(_NL + 0.625)); d['infl_As'] = 1.0; d['As_assumed'] = 1.0   # A_s normalisation not derived (b, LVS prefactor) - an assumption   # C286: n_s at N* + 0.625
    else: r = master.get('r', 4.0e-4)
    d.setdefault('infl_ns', 0.0); d.setdefault('infl_As', 0.0)
    H = math.sqrt(math.pi**2*_REGF()['A_s'][0]*r/2)*MP;  d.update(r_infl=r, H_INF=H)   # C280: A_s live from the registry
    # W0 -> m32 (one thread); soft masses follow from m32 in the lenses
    gs = _GS; W0 = master.get('W0', 10.0); d['m32'] = math.sqrt(gs/(8*math.pi))*W0*MP/Vol; d['W0'] = W0; d['W0_m'] = W0; d['gs_m'] = gs
    d['seq_power'] = master.get('p', 1.0); d['visible_p'] = master.get('p', 1.0)
    # chi_eff: the global geometry's own value (no longer a free dial)
    d['chi'] = src.get('chi_geom', master.get('chi', 24.0))
    # D3 budget threads
    budget = src['quiver_D7_min'] if branch == 'quiver' and src.get('quiver_D7_min', -1) > 0 else master.get('visible_budget', 12.0); d['visible_budget'] = budget
    walls = 2 if (any(master.get(k) is not None for k in ('dD_p', 'vD_ratio', 'dark_mismatch')) or master.get('dark_seed_3vol')) and master.get('dark_copy') != 'partial' else 1   # C429 W3: partial dark copy (D6) carries no D7 wall      # C146: a mirror dark wall needs its own copy of the visible quiver's charge
    d['walls'] = walls
    if 'fold_room_whitney' in src: d['room_left'] = src['fold_room_whitney'] - walls*budget; d['fold_tadpole'] = d['room_left']
    # monopole relic from M_PS (one thread)
    # Kibble relic only if PS breaks after inflation; same rule as U28 (M_PS > 3 H_inf and T_rh < M_PS -> diluted away)
    T_rh = master.get('T_rh') or 8.94e8
    if master.get('T_rh') is None and master.get('kappa_decay') is not None:
        _mi = 2*d['m32']*math.log(MP/d['m32']) if master.get('inflation') in ('blowup', 'loopblowup') else 0.866*H   # C234: the blow-up modulus mass, not 0.866 H_inf
        T_rh = (90/(math.pi**2*228.75))**0.25*math.sqrt(master['kappa_decay']*_mi**3/(8*math.pi*MP**2)*MP)
    inflated = d['M_PS'] > 3*H and T_rh < d['M_PS']
    d['Omega_mono_in'] = 0.0 if inflated else 2.74e8*(4*math.pi*d['M_PS']/math.sqrt(0.5))*104*(d['M_PS']/MP)**3
    # dark wall: gravity weighs both walls -> kappa_D fixed by Omega_m (C119)
    if (master.get('knob_dark_sign') or 1.0) < 0: master = dict(master, vD_ratio=1e-3)   # C162: dark EW unbroken until dark QCD
    if master.get('flavour_vev') and master.get('knob_kappa'):   # C323: eps_up, eps_down from one quiver flat direction (W = kappa Phi^n / M_s^(n-3); n = 4 up, 5 down; post-hoc postulate)
        import flatdir as FDV, scales as SCV; _ms = d['m32']*Vol**(-d['seq_power']); _Ms = SCV.MS(Vol, d.get('gs_m', _GS))
        master = dict(master, knob_eps_up=FDV.eps(_ms, _Ms, master['knob_kappa'], 4), knob_eps_down=FDV.eps(_ms, _Ms, master['knob_kappa'], 5)); d['knob_eps_up'] = master['knob_eps_up']; d['knob_eps_down'] = master['knob_eps_down']   # strings outrank the knob role in wire()
    if master.get('dark_seed_3vol'): master = dict(master, dark_mismatch=3.0/Vol); d['dark_mismatch_rail'] = 3.0/Vol   # C306: the seed as the threefold over the volume (post-hoc postulate)
    if master.get('vD_ratio') is None and master.get('dark_mismatch') is not None:   # C153: r from the soft scale, r = sqrt(Delta) M_soft / v
        master = dict(master, vD_ratio=math.sqrt(master['dark_mismatch'])*d['m32']*Vol**(-d['seq_power'])/246.0); d['vD_ratio'] = master['vD_ratio']
    if master.get('vD_ratio') is not None:   # C151 (PREREG_C151_DARK_MIRROR): exact quiver copy broken by one number -> the three dilations are strings
        import darkmirror as DM_; _D = DM_.dilations(master['vD_ratio']); master = dict(master, dD_e=_D['d_e'], dD_a=_D['d_a'], dD_p=_D['d_p'])
        d.update(dD_e=_D['d_e'], dD_a=_D['d_a'], dD_p=_D['d_p'], dD_h=master['vD_ratio'], LamD_ratio=_D['Lambda_dark']/_D['Lambda_vis'])
    if master.get('dD_p_set') is not None:   # C429 DGP D3: a partial dark copy has its own confining group -> its own dark proton (absent = unchanged)
        master = dict(master, dD_p=master['dD_p_set']); d['dD_p'] = master['dD_p_set']; d['LamD_ratio'] = master['dD_p_set']   # C430 REF2 R6: one dark scale
    if master.get('mu_tau_mirror'):   # C335: mu-tau reflection symmetry fixes the neutrino twist: sin^2 theta23 = 1/2, delta_CP = 270 deg
        d['knob_pmns23'] = 0.5; d['knob_nuCP'] = 270.0
    if master.get('hid_balance'):   # C331: hidden condensate at the balance point of the soft and string scales, Lambda = sqrt(m_soft M_s)
        import scales as SCH; _ms = d['m32']*Vol**(-d['seq_power']); _Ms = SCH.MS(Vol, d.get('gs_m', _GS)); d['knob_hid'] = math.sqrt(_ms*_Ms)/(MP*(master.get('W0', 10.0)/Vol**2)**(1/3))
    if master.get('dark_photon_plasma') and all(k in d for k in ('dD_a', 'dD_e', 'dD_p')):   # C328: dark photon mass = dark plasma frequency at dark recombination (the binding epoch)
        d['knob_mgD'] = dark_plasma_mass(d['dD_a'], d['dD_e'], d['dD_p'], master.get('xi_D') or 0.2)
    if 'dD_p' in master:
        R_ = _REGF(); d['kappa_D'] = (R_['omega_m'][0]/R_['omega_b'][0] - 1)/master['dD_p']
    # C140: reheating derived (D1637/D1641): inflaton mass m = 0.866 H_inf (plateau curvature V''/V = 1/4 at rho, 10D), Planck-suppressed decay
    # Gamma = kappa m^3/(8 pi M_P^2), T_rh = (90/(pi^2 g*))^(1/4) sqrt(Gamma M_P), g* = 228.75. kappa (decay strength) is an assumption dial.
    if master.get('T_rh') is None and master.get('kappa_decay') is not None:
        m_inf = 2*d['m32']*math.log(MP/d['m32']) if master.get('inflation') in ('blowup', 'loopblowup') else 0.866*H; G_ = master['kappa_decay']*m_inf**3/(8*math.pi*MP**2); d['T_rh'] = (90/(math.pi**2*228.75))**0.25*math.sqrt(G_*MP); d['m_inflaton'] = m_inf   # C234
    # C136: the dark-energy thread as a field: (w0, wa) come from its starting height through thread.py, not carried over
    if master.get('thread_amp') is not None:
        import thread as TH_
        h_ = master.get('h_thread', 0.688); _, inf_ = TH_.E_of(max(master['thread_amp'], 1e-6), 0.1402/h_**2, 2.469e-5*(1 + 0.2271*3.046)/h_**2)
        d['w0_thread'] = inf_['w0']; d['wa_thread'] = inf_['wa_eff']
        d['thread_static'] = 1.0 if abs(inf_['w0'] + 1) < 0.02 and abs(inf_['wa_eff']) < 0.05 else 0.0   # C150: derived from the field (no drift of alpha, mu, G today)
    # C150: top Yukawa above the superpartner scale from the Higgs RG engine (was a carried-over 0.55)
    try:
        import sys as _s; _s.path.insert(0, __import__('os').path.join(__import__('os').environ.get('AEGIS_REPO') or __import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', '..')), *'tools/seed'.split('/'))); import mh as _mh
        Msoft_ = d['m32']*d['Vol']**(-d['seq_power']); d['yt_hi'] = _yt_hi_at(float('%.12g' % min(Msoft_, 1e17)))   # C163 speed: cached
    except Exception: pass
    # C151: PS transition after inflation? Maximum temperature during reheating (Giudice-Kolb-Riotto): T_max = 0.8 g*^(-1/4) (T_rh^2 H_inf M_P)^(1/4).
    # If T_max < M_PS the PS symmetry is never restored after inflation -> no thermal PS transition at all -> no PS gravitational-wave signal (ps_first_order = 0, derived).
    if T_rh and H and d.get('M_PS'):
        Tm = 0.8*228.75**-0.25*(T_rh**2*H*MP)**0.25
        Tm2 = T_rh*(H/(math.sqrt(math.pi**2*228.75/90)*T_rh**2/MP))**0.25   # self-check: T_rh (H_inf/H(T_rh))^(1/4), same scaling
        d['T_max'] = max(Tm, Tm2); d['ps_restored'] = 1.0 if d['T_max'] > d['M_PS'] else 0.0
        if d['ps_restored'] == 0.0: d['ps_first_order'] = 0.0
    # C151: psi (the negative-space field of the fold-era construction) - a quiver candidate's spectrum is fixed by the quiver + closed strings;
    # no psi state exists there. Its light-field dark radiation is the modulus axion (dN_mod, U10) and the mirror wall (U48), both counted elsewhere.
    if src.get('kind') in ('dP3', 'Z3', 'dP1') or master.get('quiver') or 'quiver' in str(src.get('type', '')): d['psi_massive'] = 1.0
    # C155 (PREREG_C155_AFFLECK_DINE): matter asymmetry by Affleck-Dine along L Hu; the mechanism counts only if its validity checks hold
    try:
        import adgen as AD_; _y1 = master.get('y_nu1') or math.sqrt(2)*math.sqrt(4*math.pi/d['alpha_G_inv']); d['y_nu1'] = _y1   # C156 A1: quiver coupling at the singular point
        import moduli_dr as _MDad; _nH, _cs = _MDad.chan(d['m32'], Vol, d['seq_power'], src.get('quiver_higgs', 0.0), master.get('nH_quiver') or 0.0, master.get('sfermion_channel') or 0.0); _Td = _MDad.calc(d['m32'], Vol, T_rh, z=master.get('knob_zGM') or 1.0, nH=_nH, c_sf=_cs)['T_d']; T_AD = min(T_rh, _Td)   # C213 (T_AD not stored: T2 counts unread strings) (referee C211 #2): the volume modulus decays last - its entropy sets the AD yield (T_R -> min(T_rh, T_d))
        _a = AD_.ad(T_AD, d['m32']*Vol**(-d['seq_power']), M_N=(__import__('scales').MX if (master.get('AD_cut_winding') and master.get('winding_running')) else __import__('scales').MS)(Vol, d.get('gs_m', _GS)), mu=d['m32']/math.sqrt(Vol), y_nu1=_y1)   # C156 A2: heavy partner at M_s
        d['mnu1_pred_eV'] = _a['m_nu1_pred_eV']; d['AD_delta_needed'] = _a['delta_needed']
        if not master.get('nu1_cubic_Ms', 1.0): _a['valid'] = False   # C156 assumptions A1+A2 as one assumption dial (1 = adopted)
        d['rotation_mechanism'] = 1.0 if _a['valid'] else 0.0; d['mnu1_AD_max_eV'] = _a['m_nu1_max_eV']
        _n = float(master.get('AD_flat_n', 4.0)); _ms = d['m32']*Vol**(-d['seq_power'])   # C217: AD lift order (assumption dial) and the two-sided tuning chance
        _Mcut = (MP/Vol**(1/3)) if (master.get('AD_cut_winding') == 2 and master.get('winding_running')) else (__import__('scales').MX if (master.get('AD_cut_winding') and master.get('winding_running')) else __import__('scales').MS)(Vol, d.get('gs_m', _GS))   # C267: 2 = M_P/V^(1/3) as written in 1207.2771   # C266 H1 (pattern hypothesis) winding scale when on; C250 convention; C215 D1 (referee 4): the lift is cut off at the string scale, as the n = 4 route already is (was M_P)
        if _n > 4: _ph = min((_ms*_Mcut**(_n - 3))**(1/(_n - 2)), _Mcut); _Y1 = (8/23)*T_AD*_ph*_ph/(4*_ms*MP*MP); _dn = 8.7e-11/_Y1
        else: _dn = _a['delta_needed'] if _a['delta_needed'] is not None else 1e9
        _as = lambda x: math.asin(min(x, 1.0)); d['AD_tuning_P'] = (2/math.pi)*(_as(2*_dn) - _as(_dn/2)) if _dn/2 <= 1 else 0.0
    except Exception: __import__('sys').stderr.write('field: AD block failed (asymmetry lights fall back to OUT): ' + __import__('traceback').format_exc()[-300:] + '\n'); d['AD_tuning_P'] = 0.0   # C244 (referee 4): no silent drop
    # C161 knobs (default off): the dark share at reheating sets xi_D; the nu_3 partner sets m3; the AD CP phase
    if master.get('knob_branch') is not None:
        import darkmirror as DM2_; d['xi_D'] = DM2_.dark_radiation(master.get('vD_ratio') or d.get('vD_ratio') or 1e4, master['knob_branch'])['xi_today']
    if master.get('knob_MN3') is not None:
        _y = math.sqrt(8*math.pi/d['alpha_G_inv']) if d.get('alpha_G_inv') == d.get('alpha_G_inv') and d.get('alpha_G_inv') else 0.8
        d['nu_m3_knob'] = (_y*174)**2*(d['m32']/math.sqrt(Vol))/master['knob_MN3']**2*1e9
    if master.get('knob_cpAD') is not None and d.get('AD_delta_needed') is not None:
        d['rotation_mechanism'] = 1.0 if d['AD_delta_needed'] <= master['knob_cpAD'] and master.get('nu1_cubic_Ms', 1.0) else 0.0
    try:   # C430 REF3 N6b: the volume-modulus decay temperature, same inputs as U60
        import moduli_dr as _MDT; _nHT, _csT = _MDT.chan(d['m32'], Vol, d['seq_power'], src.get('quiver_higgs', 0.0), master.get('nH_quiver') or 0.0, master.get('sfermion_channel') or 0.0)
        d['T_d_moduli'] = _MDT.calc(d['m32'], Vol, d['T_rh'], z=master.get('knob_zGM') or 1.0, nH=_nHT, c_sf=_csT, nHD=0.0 if master.get('dark_copy') == 'partial' else None)['T_d'] if d.get('T_rh') else None
    except Exception: d['T_d_moduli'] = None
    if master.get('baryo_mech') == 'lepto' and d.get('T_rh') and d.get('m_inflaton'):   # C429 BARYO: the C3b leptogenesis route on the board
        import scales as SCB_
        _gsB = master.get('g_s') or _GS; _xiB = abs(src['chi_geom'])*1.2020569/(2*(2*math.pi)**3); _tsB = (_xiB/(2*_gsB**1.5))**(2/3)
        _tsB = master['lepto_tau_M'] if master.get('lepto_tau_M') is not None else 3.0*_tsB   # C430 TAUS: dP3 lambda -> SU(3) condensate reading, tau_s x3; a separate Majorana cycle is a dial
        _M1 = SCB_.MS(Vol, _gsB)*math.exp(-2*math.pi*_tsB); _eps = 3*_M1*0.05e-9/(8*math.pi*174.0**2)   # C430 TIERFIX: SUSY DI bound (8 pi), consistent with g* MSSM
        _th = _M1 >= 1e9 and d['T_rh'] >= _M1; _nt = d['m_inflaton'] > 2*_M1   # C430 THERMAL: a tiny M1 is not thermal leptogenesis
        _eta = (7.04*(8/23)*1e-2*_eps) if _th else (7.04*(8/23)*1.5*(d['T_rh']/d['m_inflaton'])*_eps if _nt else 0.0)   # C430 THERMAL: thermal = eps x efficiency ~1e-2 (ESTIMATE), no placeholder   # thermal: eta_max reaches eta_obs (C3b thermal_ok); C430: MSSM sphaleron 8/23
        _mm = d['m32']/math.sqrt(Vol); _Gm = 3*_mm**3/(48*math.pi*2.435e18**2); _Td = (90/(math.pi**2*106.75))**0.25*math.sqrt(_Gm*2.435e18)
        if d.get('T_d_moduli'): _Td = d['T_d_moduli']   # C430 REF2 N6: the board's own decay temperature   # C430 TIERFIX: volume-modulus late entropy
        _DB = 1 + (master.get('lepto_phi0') if master.get('lepto_phi0') is not None else 1.0)**2*d['T_rh']/(6*_Td); d['lepto_dilution'] = _DB
        _eta = _eta/_DB   # C430 THERMAL: dilution applies to both branches
        _eo = _REGF()['eta_B'][0]; d['lepto_M1'] = _M1; d['lepto_eta_max'] = _eta
        d['rotation_mechanism'] = 1.0 if _eta >= _eo else 0.0
        d['AD_tuning_P'] = (1 - (2/math.pi)*math.asin(_eo/_eta)) if _eta > _eo else 0.0
    if master.get('knob_MN2'):   # C162: heavy partner of nu_2
        _y2 = math.sqrt(8*math.pi/d['alpha_G_inv']) if d.get('alpha_G_inv') == d.get('alpha_G_inv') and d.get('alpha_G_inv') else 0.8
        d['nu_m2_knob'] = (_y2*174)**2*(d['m32']/math.sqrt(Vol))/master['knob_MN2']**2*1e9
    d.setdefault('nu_m2_knob', 0.0); d.setdefault('alphaEM_inv_MZ', 0.0); d.setdefault('LamD_ratio', 1.0)
    if master.get('knob_w0'): d['w0_thread'] = master['knob_w0']   # C162: dark energy not from the thread
    if master.get('knob_wa') is not None and master.get('knob_w0'): d['wa_thread'] = master['knob_wa']
    d['dd_slope_used'] = float(master.get('dd_slope', 1.2)); d['coupled_on'] = 1.0 if (master.get('coupled_de') or master.get('dark_drift')) else 0.0; d['coupled_dphi'] = 0.0; d['coupled_beta'] = float(master.get('dd_beta', -0.066)) if (master.get('coupled_de') or master.get('dark_drift')) else 0.0
    if master.get('coupled_de'):   # C364: the dark energy IS the coupled field (C360-C363): its (w0, wa) as the surveys read them, its own excursion for the scalar axion
        import coupled2 as _Q2
        _p = _Q2.project(_Q2.SHAPE_CODE[int(master.get('dd_shape', 0))], float(master.get('dd_slope', 1.2)), float(master.get('dd_beta', -0.066)), bool(master.get('dd_growing', 0)))
        if _p: d['w0_thread'], d['wa_thread'], d['coupled_dphi'] = _p['w0e'], _p['wae'], max(_p['dphi'], 1e-12)
    for k_ in KNOB_ARGS:   # C162: every knob reaches its unit (0 = off); C328: a value a rail derived above is kept
        if not ((k_ == 'knob_mgD' and master.get('dark_photon_plasma') and d.get('knob_mgD')) or (k_ == 'knob_hid' and master.get('hid_balance') and d.get('knob_hid')) or (k_ in ('knob_pmns23', 'knob_nuCP') and master.get('mu_tau_mirror') and d.get(k_))): d[k_] = master.get(k_) or 0.0
    for s_ in ('up', 'down', 'lepton'):
        d[f'knob_eps_{s_}'] = master.get(f'knob_eps_{s_}') or 0.0; d[f'knob_q_{s_}'] = master.get(f'knob_q_{s_}') or 0.0   # 0 = off (the memory layer stores floats)
    d.setdefault('nu_m3_knob', 0.0)
    if all(k_ in d for k_ in ('m32', 'Vol', 'T_rh')):   # C186 D1: the volume-modulus axion radiation is part of N_eff - counted, not only reported
        import moduli_dr as MD_; _nH2, _cs2 = MD_.chan(d['m32'], d['Vol'], d['seq_power'], src.get('quiver_higgs', 0.0), master.get('nH_quiver') or 0.0, master.get('sfermion_channel') or 0.0); d['dN_axion'] = MD_.calc(d['m32'], d['Vol'], d['T_rh'], z=d.get('knob_zGM') or 1.0, nH=_nH2, c_sf=_cs2)['dN_axion']
    # provenance threads
    _bv = 1.0 if master.get('beta_vol') is None else float(master['beta_vol']); d['vol_stab_inf'] = 1.0 if (master.get('infl_vol_coupling') and 0.15 <= _bv*Vol**(2/3) <= 0.742) else 0.0   # C430 REFFIX R2: agent-R window
    d['dark_higgs_pairs'] = 0.0 if master.get('dark_copy') == 'partial' else -1.0   # C429 DHIGGS: a partial dark copy has no dark Higgs (-1 = mirror: as many as ours)
    d['dark_U1_massless'] = float(master.get('dark_U1_massless') or 0.0); d['dark_qD_set'] = float(master.get('dark_qD_set') or 0.0)   # C429 AGENTS: U83 rail (0 = Stueckelberg U(1) at M_s)
    d['W0_explicit'] = 1.0 if master.get('W0_from') == 'flux' else 0.0
    d['dN_base'] = 0.0 if src.get('psi_massive', 1.0) >= 0.5 else 0.134
    return d

KNOB_ARGS = ('knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd', 'knob_pmns12', 'knob_pmns13', 'knob_pmns23', 'knob_nuCP', 'knob_beta', 'knob_W0flux', 'knob_NO3',
             'knob_EWSB', 'knob_M1', 'knob_hid', 'knob_n_dark', 'knob_Li7', 'knob_OmegaL', 'knob_S8', 'knob_zGM', 'knob_zD', 'knob_B', 'knob_mgD', 'knob_etaD')
ROLE_ORDER = ('master', 'registry', 'geometry', 'string', 'inherited', 'assumption', 'target', 'constant', 'inert', 'UNWIRED')
_SRC = {}
def wire(cand, quiet=False, over=None):
    """build every dial the lenses read from its role; anything without a role is UNWIRED (a hole in the field)."""
    import copy
    C = WH.CFG['candidates'][cand]; F = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v) for k, v in C['field'].items()}; roles = WH.CFG.get('dial_roles', {})   # C168: one-level copy (the nested values are never mutated)
    if over: F['master'].update(over)
    if cand not in _SRC: _SRC[cand] = source_quiver(F['source']) if F['source']['type'] == 'quiver' else source_fold(F['source'])
    src = _SRC[cand]
    der = strings(F['master'], src, F['source']['type'])
    if 'g' not in _SRC: _SRC['g'] = WH._board()
    g = _SRC['g']; d = WH._dials(g, None); R = _REGF()
    where = {}
    for k in list(d):
        ro = roles.get(k, {}).get('role')
        if k in F.get('inert', []): where[k] = 'inert'; continue
        if k in F.get('fixed', {}): d[k] = F['fixed'][k]; where[k] = 'assumption' if ro == 'assumption' else 'inherited'
        elif k in der: d[k] = der[k]; where[k] = 'string'
        elif k in src: d[k] = src[k]; where[k] = 'geometry'
        elif ro == 'registry': d[k] = R[roles[k]['key']][0]; where[k] = 'registry'
        elif ro == 'master':
            if F["master"].get(k) is not None: d[k] = F["master"][k]
            where[k] = 'master'
        elif ro: where[k] = ro
        else: where[k] = 'UNWIRED'
    # threads that are board inputs but not DIALS (e.g. H_INF was a board constant): the string must reach every lens that reads it
    if 'inputs' not in _SRC:
        _SRC['inputs'] = set()
        for n in g['B'].order: _SRC['inputs'] |= set(g['B']._io(n)[0])
    for k in der:
        if k not in d and k in _SRC['inputs']: d[k] = der[k]; where[k] = 'string'
    for k in F['master']:
        if F['master'][k] is not None: where.setdefault('master:' + k, 'master')
    return g, d, der, src, where, F
def spin_field(cand, quiet=False, over=None):
    g, d, der, src, where, F = wire(cand, over=over)
    L, o = WH._lights(g, d)
    na = set(WH.CFG.get('applies', {}).get(F['source']['type'], {}).get('na', [])) | set(F.get('na', [])); L = {k: v for k, v in L.items() if k not in na}
    # which dials does an applicable lens actually read
    B = g['B']; reads = {}
    for n in B.order:
        ins, _ = B._io(n)
        for i_ in ins: reads.setdefault(i_, set()).add(n.split()[0])
    app = {k.split(':')[0] for k in L}
    live = {k: r for k, r in where.items() if not k.startswith('master:') and reads.get(k, set()) & app}
    led = {r: sorted(k for k, v in live.items() if v == r) for r in ROLE_ORDER}
    lk = F.get('locked', {}); masters = sorted((set(k for k, v in F['master'].items() if v is not None and k != 'inflation') | set(led['master'])) - set(lk))
    Rn = len(_REGF())
    if not quiet:
        print(f'FIELD {cand}: {WH._count(L)}   (lenses not applicable to this branch: {len(na)})')
        print('  derived threads:', {k: (f'{v:.3g}' if isinstance(v, float) else v) for k, v in der.items()})
        print('  geometry facts :', {k: (f'{v:.3g}' if isinstance(v, float) else v) for k, v in src.items()})
        print(f'  LEDGER  free master choices: {len(masters)} {masters}')
        for r in ROLE_ORDER[1:]:
            if led[r] and r not in ('inert',): print(f'          {r:10s} {len(led[r]):2d}: {led[r]}')
        print(f'          registry anchors available: {Rn}')
        print('  OUT:', [k for k, v in L.items() if v == 'OUT'])
        print('  EDGE:', [k for k, v in L.items() if v == 'EDGE'])
        if led['UNWIRED']: print('  !! UNWIRED dials (holes):', led['UNWIRED'])
    return dict(L=L, der=der, src=src, ledger=led, masters=masters, d=d)

if __name__ == '__main__':
    spin_field(sys.argv[1] if len(sys.argv) > 1 else 'quiver_field')
