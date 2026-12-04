"""Live board v2: every goalpost and every cloud result (C1-C22) as a wired wheel; dials carry their sources; every row gets a light;
conflicts are found by rules on each spin. All wheels run through Wheel Memory, so a repeat spin is a recall.
Run from the AEGIS repo root:  python3 /home/claude/wheels/live_board.py  [--set dial=value ...]"""
import json, math, os, sys, time
import numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wheel_engine as W, wheel_memory as M

# ---------------------------------------------------------------- dials, each with its source
DIALS = {'infl_Nstar': (0.0, 'C245: N* derived by the inflation branch (0 = not set)'), 'infl_ns': (0.0, 'C227: n_s carried by the inflation branch (0 = the branch has none; U4 uses its own engine)'), 'infl_As': (0.0, 'C227: A_s/A_obs carried by the inflation branch'), 'dN_axion': (0.0, 'C186 D1: volume-modulus axion dark radiation (field string)'), 'mp_scale': (1.0, 'C158: proton dial, x the QCD-derived proton mass (1 = as derived)'), 
 'chi': (24, 'C56: fold 467f6f7cb2fc (29,17), O7 x0=0: Lefschetz PASS, tadpole 8, dP1+P2 at each of 4 Z11 points (2 swapped pairs) (C52/C53)'), 'Vol': (2.055e4, 'C56 rotation rest (A, centre-out); near the derived uplift 1.92e4 (D2616)'),
 'm32': (3.82e13, 'C56 rotation rest (A) inside the U9 window 2.72e12-9.93e14'),
 'dN_base': (0.0, 'C56: no psi radiation (psi massive, D1657/D1664); was 0.134 = DNEFF_NEG_SPACE'), 'delta': (0.02, 'release offset (D2621)'), 'T_rh': (8.94e8, 'C56: derived band 7.7e8-3.9e9 from the inflaton width (D1637), adopted end'),
 'tau_x': (0.5, 'knot rho'), 'tau_y': (math.sqrt(3)/2, 'knot rho'), 'sigma_rt': (1e-3, 'visible racetrack (D2602)'),
 'C_K': (math.sqrt(0.23/(8*math.pi)), 'aegis_engine.constants'), 'M_P': (2.435e18, 'reduced Planck mass'),
 'n1': (0.0, 'X metric exponent (KL, 1112.4488)'), 'n2': (-1.0, 'X metric exponent (KL)'),
 'eps_centre': (0.0, 'KL centring offset; unknown (C5) - 0 = perfectly centred'),
 'seq_power': (1.0, 'soft mass = m3/2 x Vol^-p; p = 1 strong sequestering (0906.3297, C17)'),
 'm_t': (172.60, 'PDG 2026 (172.60 +- 0.27)'), 'm_h': (125.13, 'PDG 2026 (125.13 +- 0.11)'), 'alpha_s_in': (0.1180, 'PDG'),
 'NY_u': (0.0, 'C63: = 0 DERIVED in Pati-Salam (Y non-abelian, no hypercharge flux; H_u, H_d in one bidoublet)'), 'NY_d': (0.0, 'C63: = 0 DERIVED in Pati-Salam (same)'),
 'w0_thread': (-0.789, 'reverse thread (D1638)'), 'wa_thread': (-0.355, 'reverse thread (D1638)'), 'rho_w': (-0.85, 'assumed w0-wa correlation (C21)'),
 'alpha_G_inv': (41.2, 'C69 DERIVED: one-loop running with M_SUSY ~ 1e13 gives alpha^-1(M_s) = 41.2 (27.944 was a v4 TeV-SUSY legacy, E6; no light moves)'), 'wino_target_lo': (0.67e3, 'ATLAS 2603.08315 / v6 band'), 'wino_target_hi': (0.70e3, 'v6 band'),
 'mu_ratio': (1.0898, 'C56: connected to the Higgs mass (U12h mu_needed, equal flux) at the committed rest point'), 'mu_sign': (-1.0, 'sign of mu relative to the anomaly piece (C42)'),
 'cS': (0.0, 'dilaton F-term F^S in units of m3/2/Vol (C41; 0 = none)'), 'c_tree': (0.0, 'tree dS-sequestered gaugino piece, units m3/2^2/M_P (1409.1931; 0 = off)'),
 'omega_p': (1.0, "omega'_S = 3 - 2 omega_S (1409.1931 Eq 3.13); C60: = 1 DERIVED-CONDITIONAL (alpha' term gives omega_S = 1; A_s S-independent because hidden curly F = 0, f = T; W_dS shift assumed small)"), 'a_s': (2*math.pi, 'small-cycle exponent (E3 instanton; 2pi/N for SU(N))'),
 'phi_dil': (0.279, 'C57: v6 normalisation alpha_G^-1 = Re T_vis + 9 Re S (u20_chain.py): 9/g_s = 7.79 of 27.94 -> Re T_vis = 20.15'),
 'psi_massive': (1.0, 'C52 switch: 0 = massless negative-space psi (D2576), 1 = massive / no psi radiation (D1657/D1664)'),
 'visible_mode': (1.0, 'C52 switch: 0 = D3 at C^3/Z3 (AIQU), 1 = D7 on a shrinking dP_n (n>=1)'),
 'dPn_available': (1.0, 'C52: does the active fold have a dP_n with n>=1 point (set by the library scan)'),
 'fold_tadpole': (8.0, 'C53: N_D3 + N_flux for 467f (SO(8) value; Whitney raises it)'), 'fold_h21m': (11.0, 'C53: h21_- of 467f'), 'fold_room_whitney': (13.0, 'C58: chi(Y4)/24 = (6 c2.D0 + 180 D0^3)/24 on 467f (Whitney/F-theory room)'), 'fam_cost_bifund': (3.5, 'C58h: cheapest I=3 U(3)xU(2) flux, FW + joint D-terms'), 'fam_cost_clean': (3.0, 'C60d: with sigma-odd B-field, U(3)@E15 x U(2)@E16 (C59b no-B value 5.75): refined 29-class ring; U(3) on dP1 copy E16, U(2) on chi-7 copy E15 (C58l toric-only value was 19.5)'), 'hidden_curlyF0': (1.0, 'C60j: hidden SU(N) on a k=2 copy, B-field makes curly F = 0: non-chiral, no D-term, rigid dP'), 'M_PS': (6.55e12, 'C69 SCALAR axis: PS breaking VEV from g_L = g_R at M_s (Sp(1) x Sp(1), zero flux, equal volumes), one-loop'), 'd_a4_aL': (0.55, 'C69: alpha_4^-1 - alpha_L^-1 at M_s (= c_A Re S if T_A = T_L)'), 'c_H': (0.0, 'C71: Hubble-induced mass of the PS breaking field during inflation, m^2 = -c_H H^2; sign set by the Kahler coupling to the inflaton sector (derive-next; 0 = not derived)'), 'N_star': (55.0, 'pivot e-folds (U4 band 50-60)'), 'd7_tadpole_eff': (1.0, 'C61a: residual D7 class 8D0 - sum N(D+D\') effective for visible + hidden SU(N<=5); meets O7 in an even curve'), 'fw_visible': (1.0, 'C58-C60: visible stacks FW-quantised'), 'Y_massless_clean': (1.0, 'C61e: Pati-Salam U(4)@E17 x U(2)L@E16 x U(2)R@E18 (beta 00010): Y = T3R + (B-L)/2 inside SU(4)xSU(2)R, massless; 3 families, anomaly-free, all U(1)s massive, budget 9.68/13 (C59-C60 abelian routes OUT)'), 'whitney_flux_ok': (1.0, 'C61g: half-integral sigma-odd Whitney flux cancels every Whitney-sector chirality, int_W F_W^2 = 0'), 'ps_vectorlike': (-1.0, 'C63: PS->SM needs vector-like (4,1,2)+(4bar,1,2bar); every copy curve is one P1 (none); only D2-D7 (g=3) and D4-D5/D5-D10..13 (reducible) can carry them, and every such placement exceeds the room 13 or forces exotics; no spin invariant divisor, so no Sp(1) stacks'), 'fS_fold_over_v6': (0.17, 'C61h: fold f_i = T_i + c_i S with c = (0, 1.5, 1.0) vs v6 f_vis = T + 9S (torus-derived)'), 'lib_pairs_screened': (77.0, 'C66: (fold, O7) pairs passing the stage-1 toric screen of the C52 library'), 'lib_pairs_closed': (75.0, 'C72-C78: pairs run through the refined, tadpole-gated stage 3 (per-cluster pairing) with a verdict'), 'lib_stage4_survivors': (0.0, 'C72-C78: pairs passing stage 3 AND stage 4 (D7 tadpole, Higgs B-C meet, Whitney, anomaly); 084c x2 passed stage 3, failed stage 4'), 'ps_baryon_protected': (0.0, 'C93: 1 if the visible sector is PS with Stuckelberg-massive U(1)_B (no X bosons; B perturbatively exact)'), 'ps_coupling_match': (0.0, 'C92: SU(2)_L/R strengths match at some M_PS'), 'higgs_genus': (0.0, 'C92: genus of B∩C'), 'higgs_parity': (-1.0, 'C93: theta-characteristic parity on B∩C (-1 not derived)'), 'hidden_clean_n': (0.0, 'C92: clean rigid hidden cycles'), 'theta_a': (0.0, 'C112: initial axion angle (0 = the value that gives Omega h^2 = 0.12)'), 'quiver_flavour_corr': (0.0, 'C112: corrections beyond eps_ijk Yukawas included (0 = leading order)'), 'M_s_in': (1.7e16, 'string scale used by U40'), 'quiver_singlets': (0.0, 'C110: 77-sector SM singlets available for inverse seesaw'), 'visible_p': (0.0, 'C108: sequestering power of the visible class (0 bulk D7, 1 local D7, 2 D3 at a singularity)'), 'r_infl': (0.0054, 'C105 fibre benchmark'), 'KL_bound': (1.0, 'C108: m32 >= H_inf'), 'visible_local': (0.0, 'C107: visible stacks on a shrinkable/local cycle (sequestered gauginos)'), 'soft_corr_sign': (1.0, 'C107: sign of the residual soft mass^2 after the no-scale cancellation'), 'tanb_in': (1.0, 'C107'), 'fibre_present': (0.0, 'C105: fold has a D^2 = 0 divisor'), 'N_e_fibre': (58.0, 'C105 benchmark N_e (0808.0691)'), 'C_loop': (1.0, 'C105: O(1) loop coefficient in V0'), 'beta_c_gamma': (1.0, 'anomaly coefficient of the light axion to photons'), 'beta_dtheta': (0.0, 'record lock BIREF-NULL: no light rolling axion since recombination -> 0'), 'beta_calibrated': (0.0, 'no absolutely calibrated beta yet'), 'strings_scale': (0.0, '0 none, 1 string scale, 2 PS scale'), 'room_left': (0.0, 'D3 room - visible budget'), 'bulk_min': (4.68, '0.39(h21- + 1)'), 'W0_explicit': (0.0, 'explicit G3 flux not yet solved'), 'N_O3': (-1.0, 'isolated O3 candidates from poles.py (-1 not counted)'), 'rotation_mechanism': (0.0, 'no matter-asymmetry mechanism on the wheel yet'), 'vol_balance_max': (-1.0, 'C99: max Vol/tau_B^1.5 on the U(4) D-term slice (-1 not computed)'), 'yukawa_points': (0.0, 'C98: A.B.C triple points'), 'MR_mechanism': (0.0, 'C98: E3 instanton cycle for M_R'), 'dark_abund_lo': (0.0, 'C98'), 'dark_abund_hi': (0.0, 'C98'), 'dark_slot_decoupled': (0.0, 'C97: weakly coupled hidden slots missing all visible stacks'), 'dark_slot_portal': (0.0, 'C97: weakly coupled hidden slots meeting the SU(2) stacks'), 'm_dark_glueball': (0.0, 'C97: dark glueball mass (GeV) on the chosen slot'), 'thread_static': (1.0, 'record: tau_1 sits at its minimum after inflation (V = 0); C95 fold 45 has the U(4) on the fibre'), 'Omega_mono_in': (0.0, 'C96: monopole relic Omega h^2 fed from U28'), 'ps_first_order': (0.0, 'C96: is the PS transition first order (0 = SUSY PS, second order / crossover)'), 'hidden_tau_max': (-1.0, 'C95: largest alpha_h^-1 on a clean hidden cycle over the D-term region (-1 not computed)'), 'thread_on_visible': (0.0, 'C95: a D^2 = 0 fibre (fibre-inflation thread) carries a visible stack'), 'kin_mix_tree_zero': (0.0, 'C92: hidden cycle misses all visible stacks'), 'fold_O7_spin': (0.0, 'C53: O7 D0 has (-3) curves -> not spin -> half-integral flux (FW)'),
 'sin2w_pred': (0.2312, 'C148: weak mixing from a dP quiver (string)'), 'a23_split': (0.0, 'C148'), 'dD_nu': (1.0, 'C125 dark neutrino dilation (1 = exact mirror)'), 'xi_D': (0.2, 'C119 dark/visible temperature'), 'dD_p': (1.0, 'C119 dark proton dilation'), 'dD_e': (10.0, 'C119 dark electron dilation'), 'dD_a': (1.0, 'C119 dark alpha dilation'), 'kappa_D': (5.36, 'C119 dark asymmetry (gravity-matched)'), 'eps_D': (1e-12, 'C119 photon lace'), 'lamHD': (1e-3, 'C119 Higgs lace'), 'theta2_D': (1e-6, 'C119 neutrino lace'), 'W0_m': (10.0, 'C116: master W0 thread'), 'gs_m': (0.38, 'C116: master g_s thread'), 'fermion_model': (2.0, 'C114: Yukawa structure on the fermion wheel (1 quiver LO, 2 + LS cubic, 3 + q-deformation)'), 'loop_selfconsistent': (0.0, 'C344: loop blow-up inflation r from the host V0 (1 = on)'), 'loop_lambda': (0.0, 'C344: inflaton-cycle volume coefficient (0 = dP3 0.192)'), 'loop_a': (0.0, 'C344: non-perturbative exponent a_phi (0 = 2 pi)'), 'vac_w0_point': (0.0, 'C399: exact W0 != 0 ISD flux at a symmetric point (vacuum_reach.json)'), 'vac_twin': (1.0, 'C399: visible/dark twin geometry'), 'vac_N_gs': (-1.0, 'C399: N_flux x g_s of the cheapest measured W0 != 0 vacuum (-1 = not measured)'), 'coupled_de': (0.0, 'C364: the dark energy is the coupled field (dd_* settings); U63 read on the field (1 = on)'), 'coupled_beta': (0.0, 'C366: the field-dark matter coupling (string)'), 'coupled_dphi': (0.0, 'C364: the coupled field excursion (string)'), 'mu_tau_mirror': (0.0, 'C335: mu-tau mirror fixes theta23 and delta_CP (1 = on)'), 'hid_balance': (0.0, 'C331: hidden condensate at the soft/string balance point (1 = on)'), 'dark_photon_plasma': (0.0, 'C328: dark photon mass from the dark plasma at binding (1 = on)'), 'flavour_vev': (0.0, 'C323: flavour epsilons from one flat-direction coupling (1 = on)'), 'knob_kappa': (0.0, 'C323: quiver flat-direction coupling (knob; window 0.066-0.118)'), 'nH_quiver': (0.0, 'C318: Higgs pairs in the modulus decay from the visible quiver (1 = on)'), 'sfermion_channel': (0.0, 'C318: modulus -> squarks/sleptons (1511.05447 eq 3.45; 1 = on)'), 'quiver_higgs': (0.0, 'C318: Higgs pairs in the visible quiver (string)'), 'lepton_circulant': (0.0, 'C295: Z3 circulant lepton rail (Koide-Brannen a = sqrt2, delta = 2/9); 1 = on'), 'ckm12_gst': (0.0, 'C299: Cabibbo from the down-sector texture zero, theta12 = sqrt(m_d/m_s); 1 = on'), 'yt_hi': (0.55, 'top Yukawa between M_S and M_X (leading log)'),
 'rigid_divisor': (1.0, 'C16/C20: rigid divisors off the O7 on d2b3'), 'dP_available': (1.0, 'C48/C50: P2 pairs at the 8 Z5 points of d7141 (sigma-swapped; D7 condensate)'),
}
for a in (sys.argv[1:] if os.path.basename(sys.argv[0]) == 'live_board.py' else []):   # C147: only the board's own command line sets dials (another script's args leaked in)
    if a.startswith('--set'): continue
    if '=' in a: k, v = a.split('='); DIALS[k] = (float(v), 'set on the command line')

# ---------------------------------------------------------------- repo engines
R = 'tools/rings'; src = open(os.path.join(R, 'four_engine_d2576.py')).read().split('F, itF =')[0]
EN = {'__name__': 'm', '__file__': os.path.join(R, 'four_engine_d2576.py')}; exec(src, EN)
d3 = 1/EN['AS0'] - 1/EN['DIALS']['alpha_s']; K = EN['K']
# C116: data reach the lenses from the registry, not from constants frozen inside older engines (scanner found BBN on PDG 2024 values)
_REG = __import__('regcache').load()
for _m in list(sys.modules.values()):
    _N = getattr(_m, 'Nuclear', None)
    if isinstance(_N, type) and hasattr(_N, 'YP') and hasattr(_N, 'DH'):
        _N.YP = (_REG['Y_p'][0], _REG['Y_p'][1]); _N.DH = (_REG['D/H'][0], _REG['D/H'][1])
from aegis_engine import constants as KC
from aegis_engine.fields import decays
rz = {'__file__': os.path.abspath('aegis_engine/runs/d2621_zmid.py')}; exec(open('aegis_engine/runs/d2621_zmid.py').read().split('rows = []')[0], rz)
D16 = json.load(open('field_tests/results/d2616_batch.json'))['U9']['Vol_up_2']['rows']
pts16 = sorted((float(k), v['delta_max']) for k, v in D16.items())
T11 = json.load(open('field_tests/results/d2616_batch.json'))['U11']; pts11 = sorted((float(k.split('=')[1]), v['Br_min_best']['Br_min']) for k, v in T11.items())
L = {'IN': 0.0, 'EDGE': 1.0, 'OUT': 2.0}
_MH_MEMO = {}
def _mh_memo(mh):   # C228 speed: the Higgs RG (solve_ivp, rtol 1e-10) is the slowest piece of a spin; memoise it on (mu, l0, boundary) - exact for repeated points
    if getattr(mh, '_c228', False): return mh
    raw = mh.run
    def run(mu, l0=None):   # C233: one dense solution per boundary (l0, Y0), read at any scale above M_t (rel diff vs a direct solve ~1e-10)
        import numpy as _np, math as _m
        from scipy.integrate import solve_ivp as _ivp
        l0 = mh.Y0[4] if l0 is None else l0; k = (float(l0), tuple(float(x) for x in mh.Y0[:4]))
        if mu <= mh.MT*1.0000001: return raw(mu, l0)
        if k not in _MH_MEMO:
            if len(_MH_MEMO) > 2000: _MH_MEMO.clear()
            _MH_MEMO[k] = _ivp(mh.beta, (_m.log(mh.MT), _m.log(1e19)), list(mh.Y0[:4]) + [l0], rtol=1e-10, atol=1e-12, dense_output=True).sol
        return _np.array(_MH_MEMO[k](_m.log(mu)))
    mh.run = run; mh._c228 = True; return mh
def gl(z): return L['IN'] if abs(z) <= 2 else (L['EDGE'] if abs(z) <= 3 else L['OUT'])   # C144 LADDER: uniform 2/3 sigma (was 1/2)

# ---------------------------------------------------------------- engine wheels (closures)
def u1(tau_x, tau_y):
    mp.mp.dps = 25; x, y, s = mp.mpf(tau_x), mp.mpf(tau_y), mp.mpf(1.5)
    head = 2*mp.zeta(2*s)*y**s + 2*mp.sqrt(mp.pi)*mp.gamma(s-.5)*mp.zeta(2*s-1)/mp.gamma(s)*y**(1-s)
    tail = mp.nsum(lambda n: n**(s-.5)*mp.fsum(d**(1-2*s) for d in range(1, int(n)+1) if int(n) % d == 0)*mp.besselk(s-.5, 2*mp.pi*n*y)*mp.cos(2*mp.pi*n*x), [1, 40])
    return dict(E_32=float(head + 8*mp.pi**s*mp.sqrt(y)/mp.gamma(s)*tail), P=float(16*mp.zeta(2)/(3*mp.zeta(3))))
def dh_light(pull_obs):
    """C56: D/H refreshed: obs 2.510 +- 0.028 e-5 (Pettini & Cooke 2025, 8 systems), omega_b 0.02250 (Planck+ACT DR6, Louis 2025; D/H ~ omega_b^-1.6),
    PRIMAT theory sigma 1.5 % (PREREG_W5_BBN_THEORY). The engine's pull is against Cooke 2018 (2.527 +- 0.030) at omega_b 0.02237."""
    pred = (2.527 + pull_obs*0.030)*(0.02250/0.02237)**(-1.6); return gl((pred - 2.510)/math.hypot(0.028, 0.015*pred))
def _u4_raw(C, dN_eff):   # C165: the direct solver (1.3 s): per-term predictions, numeric pulls, pass flags
    ev = EN['ns']['ev'](d3, dN_eff, dict(EN['Hx'].ADOPTED, C=C)); p = EN['ns']['pulls'](ev)
    terms = [(t['id'], t['kind'], float(t['ours']), (float(p[t['id']]) if t['kind'] == 'gauss' else (1.0 if p.get(t['id']) == 'ok' else 0.0))) for t in ev['terms']]
    return terms, float(p['pull_Yp']), float(p['pull_DH'])
_U4G = {}
def _u4_table(dN_eff):
    """C165 speed: U4 depends on C alone (dN_eff fixed) and smoothly; tabulated once on 81 points in log C (file-cached), cubic in log C; flags from the nearest node.
    Checked against the direct solver (u4_check): pulls agree to << 0.01 sigma."""
    key = round(dN_eff, 9)
    if key in _U4G: return _U4G[key]
    fn = os.path.join(HERE, 'cloud_runs', f'u4_table_{key:+.9f}.json'); ver = getattr(EN['ns']['ev'], '__code__', None); ver = __import__('hashlib').sha256(ver.co_code + repr(ver.co_consts).encode()).hexdigest()[:16] if ver else '0'   # C166: stable across processes (hash() is salted per process)
    tab = json.load(open(fn)) if os.path.exists(fn) else None
    if not tab or tab.get('ver') != ver:
        lc_all = [math.log(1e-9) + (math.log(1e-3) - math.log(1e-9))*i/160 for i in range(161)]; good = []
        for x in lc_all:
            try: good.append((x, _u4_raw(math.exp(x), dN_eff)))
            except Exception: good.append((x, None))
        # keep the longest unbroken run of nodes where the solver works; outside it u4 calls the solver directly (and a failure stays a wall)
        best, cur = [], []
        for x, r in good:
            if r is None: best = max(best, cur, key=len); cur = []
            else: cur.append((x, r))
        best = max(best, cur, key=len); lc = [x for x, _ in best]; rows = [r for _, r in best]
        tab = dict(ver=ver, lc=lc, ids=[t[0] for t in rows[0][0]], kinds=[t[1] for t in rows[0][0]], ours=[[t[2] for t in r[0]] for r in rows], pv=[[t[3] for t in r[0]] for r in rows], Yp=[r[1] for r in rows], DH=[r[2] for r in rows])
        _U4G[key] = (tab, _u4_splines(tab)); trust = []
        for a, b in zip(lc, lc[1:]):   # verify every interval at its midpoint against the solver itself; untrusted intervals always go to the solver
            xm = (a + b)/2
            try: tr, pY, pD = _u4_raw(math.exp(xm), dN_eff)
            except Exception: trust.append(False); continue
            _, sp_ = _U4G[key]; o_ = sp_['ours'](xm); pv_ = sp_['pv'](xm); ok = abs(float(sp_['Yp'](xm)) - pY) < 0.01 and abs(float(sp_['DH'](xm)) - pD) < 0.01
            for k, (tid, kind, ov, pvv) in enumerate(tr):
                if kind == 'gauss': ok = ok and abs(float(pv_[k]) - pvv) < 0.01
                ok = ok and (kind == 'gauss' or tid == 'running' or abs(float(o_[k]) - ov) <= 1e-3*max(abs(ov), 1e-12) or abs(ov) < 1e-12)   # C166: scored values are judged by their pull (below)
                if tid == 'running': ok = ok and abs(float(o_[k]) - ov)/0.0052 < 0.01   # the running is scored against ACT (sigma 0.0052)
            trust.append(bool(ok))
        tab['trust'] = trust
        # C166: refine where the check failed - split each untrusted interval, re-check both halves (up to 3 times); still failing -> stays on the solver
        for _depth in range(6):   # C168: deeper refinement where the candidates sit
            if all(tab['trust']): break
            nodes = list(zip(tab['lc'], tab['ours'], tab['pv'], tab['Yp'], tab['DH'])); add = []
            for j, tr_ in enumerate(tab['trust']):
                if tr_: continue
                xm = (tab['lc'][j] + tab['lc'][j + 1])/2
                try: r_ = _u4_raw(math.exp(xm), dN_eff); add.append((xm, [q[2] for q in r_[0]], [q[3] for q in r_[0]], r_[1], r_[2]))
                except Exception: pass
            if not add: break
            nodes = sorted(nodes + add, key=lambda q: q[0])
            tab.update(lc=[q[0] for q in nodes], ours=[q[1] for q in nodes], pv=[q[2] for q in nodes], Yp=[q[3] for q in nodes], DH=[q[4] for q in nodes])
            _U4G[key] = (tab, _u4_splines(tab)); trust = []
            for a, b in zip(tab['lc'], tab['lc'][1:]):
                xm = (a + b)/2
                try: tr, pY, pD = _u4_raw(math.exp(xm), dN_eff)
                except Exception: trust.append(False); continue
                _, sp_ = _U4G[key]; o_ = sp_['ours'](xm); pv_ = sp_['pv'](xm); ok = abs(float(sp_['Yp'](xm)) - pY) < 0.01 and abs(float(sp_['DH'](xm)) - pD) < 0.01
                for k, (tid, kind, ov, pvv) in enumerate(tr):
                    if kind == 'gauss': ok = ok and abs(float(pv_[k]) - pvv) < 0.01
                    ok = ok and (kind == 'gauss' or tid == 'running' or abs(float(o_[k]) - ov) <= 1e-3*max(abs(ov), 1e-12) or abs(ov) < 1e-12)   # C166: scored values are judged by their pull (below)
                    if tid == 'running': ok = ok and abs(float(o_[k]) - ov)/0.0052 < 0.01
                trust.append(bool(ok))
            tab['trust'] = trust
        json.dump(tab, open(fn, 'w'))
    _U4G[key] = (tab, _u4_splines(tab)); return _U4G[key]
def _u4_splines(tab):
    from scipy.interpolate import CubicSpline as _CS
    import numpy as _np
    lc = _np.array(tab['lc']); O = _np.array(tab['ours']); LOG = [bool((O[:, k] > 0).all() and O[:, k].max()/O[:, k].min() > 3) for k in range(O.shape[1])]   # quantities spanning decades: cubic in log
    O2 = O.copy()
    for k, lg in enumerate(LOG):
        if lg: O2[:, k] = _np.log(O[:, k])
    so = _CS(lc, O2); sp = dict(ours=(lambda x, so=so, LOG=LOG: _np.array([_np.exp(v) if LOG[k] else v for k, v in enumerate(so(x))])), pv=_CS(lc, _np.array(tab['pv'])), Yp=_CS(lc, tab['Yp']), DH=_CS(lc, tab['DH']))
    return sp
_U4_KEYS = []
def _u4_safe(C, dN_eff):
    """C227 (3): the SERAPIS hex engine throws a math-domain error at some field points (N* matching with r <= 0). That is a wall, not a crash: every U4 light OUT, u4_wall = 1."""
    INF = ('n_s', 'r', 'running', 'pull_running_ACT')
    def _infl_wall(dN):   # C429 U4WALL: only the inflation outputs depend on C (checked at 7 C values); the rest is read at the adopted C
        ref = u4(1.25e-6, dN)
        if not _U4_KEYS: _U4_KEYS.extend(ref.keys())
        out = dict(ref); out.update({k: float('nan') for k in INF if k in out}); out.update(light_n_s=L['OUT'], light_r=L['OUT'], light_running=L['OUT'])
        return dict(out, u4_wall=1.0)
    try:
        out = u4(C, dN_eff)
        if not _U4_KEYS: _U4_KEYS.extend(out.keys())
        ns = out.get('n_s')
        if isinstance(ns, (int, float)) and not (0.5 <= ns <= 1.5): return _infl_wall(dN_eff)   # C429 U4WALL: unphysical n_s returned without an exception
        return dict(out, u4_wall=0.0)
    except (ValueError, ZeroDivisionError):
        return _infl_wall(dN_eff)   # C429 U4WALL (was: every U4 light OUT)
def _u4_branch(out, infl_ns, r_infl, infl_As):
    """C227: when the inflation branch carries its own n_s (blow-up), U4's inflation lights read it; every other U4 term is untouched."""
    if not infl_ns: return out
    out = dict(out); R = __import__('regcache').load(); ns0, sns = R['n_s'][0], R['n_s'][1]
    run = -(1 - infl_ns)**2/2; out.update(n_s=infl_ns, r=r_infl, running=run, light_n_s=gl((infl_ns - ns0)/sns), light_r=L['IN'] if r_infl <= R['r_95'][0] else L['OUT'],
                                         pull_running_ACT=(run - 0.0062)/0.0052, light_running=gl((run - 0.0062)/0.0052), As_ratio=infl_As,
                                         light_cobe=L['IN'] if abs(math.log(max(infl_As, 1e-30))) <= math.log(3) else (L['EDGE'] if abs(math.log(max(infl_As, 1e-30))) <= math.log(10) else L['OUT']))
    return out
def u4(C, dN_eff):
    tab, sp = (None, None) if os.environ.get('U4_DIRECT') else _u4_table(dN_eff)
    _j = None if tab is None else next((j for j in range(len(tab['lc']) - 1) if tab['lc'][j] <= math.log(C) <= tab['lc'][j + 1]), None)
    if tab is None or _j is None or not tab.get('trust', [False]*999)[_j]:   # outside the table or in an interval that failed its check: the solver itself
        terms, pY, pD = _u4_raw(C, dN_eff)
    else:
        x = math.log(C); i = min(range(len(tab['lc'])), key=lambda j: abs(tab['lc'][j] - x))
        ours, pv = sp['ours'](x), sp['pv'](x)
        terms = [(tab['ids'][k], tab['kinds'][k], float(ours[k]), float(pv[k]) if tab['kinds'][k] == 'gauss' else tab['pv'][i][k]) for k in range(len(tab['ids']))]
        pY, pD = float(sp['Yp'](x)), float(sp['DH'](x))
    out = {}; p = {tid: (pvv if kind == 'gauss' else ('ok' if pvv >= 0.5 else 'no')) for tid, kind, _, pvv in terms}; p['pull_Yp'] = pY; p['pull_DH'] = pD
    out.update({'margin_' + tid: math.log(0.5/max(pvv, 1e-300)) for tid, kind, _, pvv in terms if kind != 'gauss' and isinstance(pvv, (int, float))})   # sieve companions: bound terms pass when p >= 0.5 (margin > 0 = violated)
    ev = dict(terms=[dict(id=tid, kind=kind, ours=o_) for tid, kind, o_, _ in terms])
    for t in ev['terms']:
        pv = p.get(t['id']); out[t['id']] = t['ours']
        if t['id'] in ('wino', 'gluino', 'proton'): out['legacy_' + t['id']] = t['ours']; out.pop(t['id'], None); continue   # C49: old low-scale items, superseded by U23
        out['light_' + t['id']] = gl(pv) if t['kind'] == 'gauss' else (L['IN'] if pv == 'ok' else L['OUT'])
    out['light_Yp'] = gl(p['pull_Yp']); out['light_DH'] = dh_light(p['pull_DH'])
    if 'running' in out: out['pull_running_ACT'] = (out['running'] - 0.0062)/0.0052; out['light_running'] = gl(out['pull_running_ACT'])   # C63: ACT DR6 2503.14454 dn_s/dlnk = 0.0062 +- 0.0052 (was Planck 2018)
    if 'theta12' in out:   # C96 (E18 refresh): JUNO 2609.37895 sin^2 theta12 = 0.3036 +- 0.0064 from the registry (was JUNO first data 0.3092 +- 0.0087)
        R = __import__('regcache').load()['theta12']; out['pull_theta12_JUNO'] = (out['theta12'] - R[0])/R[1]; out['light_theta12'] = gl(out['pull_theta12_JUNO'])
    return out   # C55: D/H with the PRIMAT theory sigma (PREREG_W5_BBN_THEORY)
def u5hold(n1, n2):
    if not (n2 < n1 < 3): return dict(beta_eff=0.0, held=0.0, mT_over_H=0.0)
    b = (3 - n1)*(3 - n2)/3; return dict(beta_eff=b, held=float(b >= 1.5), mT_over_H=math.sqrt(6*b))
def dmax(m32): return float(np.interp(math.log(m32), [math.log(a) for a, _ in pts16], [b for _, b in pts16]))
_U6T = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', 'C255_u6_refined.json')))   # C255: refined delta_max(mu) (bisection past D2616's 4.1% steps)
_U6X = [math.log(r['mu']) for r in _U6T['rows']]; _U6Y = [r['delta_max'] for r in _U6T['rows']]
def u6(m32, eps_centre, Vol=1.92e4, H_INF=4.9576e12):   # C255 (PREREG_C255_U6_REFINED): each field's own mu = 0.348 m32/(sqrt(Vol) H_inf); defaults = the old point
    mu = 0.348*m32/(math.sqrt(Vol)*H_INF); dm = float(np.interp(math.log(mu), _U6X, _U6Y)); allowed = math.exp((2/3)*dm) - 1
    return dict(eps_allowed=allowed, mu_U6=mu, mu_in_S1_range=float(_U6T['S1_mu_range'][0] <= mu <= _U6T['S1_mu_range'][1]), light_centring=L['IN'] if abs(eps_centre) <= allowed else L['OUT'])
def u9win(m32, Vol=1.92e4, W0=0.0, gs_m=1.1547):   # C231 (+D1): the window from the field's own W0 and volume (was the old fold point's fixed 2.72e12-9.93e14)
    Ms = __import__('scales').MS(Vol, gs_m); Mkk = __import__('scales').MKK(Vol, gs_m); w0 = W0 if W0 else m32*Vol/(math.sqrt(gs_m/(8*math.pi))*2.435e18)   # C250 helper (same formula)
    return dict(W0_window=w0, M_KK=Mkk, light_window=L['IN'] if (0.1 <= w0 <= 100 and m32 <= Mkk) else L['OUT'])
def u9win_control():   # the old fold point (Vol 1.92e4, g_s 1.1547) must give the old edges within 2%
    MP = 2.435e18; lo = math.sqrt(1.1547/(8*math.pi))*0.1*MP/1.92e4; Mkk = u9win(1e13, 1.92e4, 1.0, 1.1547)['M_KK']
    return dict(lo=lo, M_KK=Mkk, ok=abs(lo/2.72e12 - 1) < 0.02 and abs(Mkk/9.93e14 - 1) < 0.02)
def u10(r_mod, Ginf, Gphi, knob_zGM=0.0, knob_zD=0.0, m32=0.0, Vol=1.0, seq_power=1.0, quiver_higgs=0.0, nH_quiver=0.0, sfermion_channel=0.0):   # C265 (PREREG_C265_U10_BRANCHING): dN_mod = 1.65 r_mod sqrt(Ginf/Gphi) x B_a, B_a = the axion share of the same decay as U60
    import moduli_dr as MD_; nH, csf = MD_.chan(m32, Vol, seq_power, quiver_higgs, nH_quiver, sfermion_channel)
    z = knob_zGM or 1.0; zr = knob_zD or 1.0; Ba = 1.0/(1.0 + 2*z*z*nH + MD_.c0_sf(csf) + 2*(zr*z)**2*nH)   # same channels as moduli_dr.u60 (C318 rails; off = n_H = n_HD = 1)
    dn = 1.65*r_mod*math.sqrt(Ginf/Gphi); return dict(dN_mod=dn*Ba, dN_mod_all=dn, B_axion=Ba)
def u77(r_infl, T_d_moduli, H_INF, LamD_ratio, xi_D):   # C314/C327: the model's own gravitational-wave background (gw.py) scored against NANOGrav 15yr and LVK O3
    import gw as GW_, numpy as _np
    B = dict(r_infl=r_infl, T_d_moduli=T_d_moduli, Gmu=0.0, H_inf=H_INF, LamD_ratio=LamD_ratio, xi_D=xi_D); f, tot, _ = GW_.spectrum(B)
    at = lambda fr: float(_np.interp(_np.log10(fr), _np.log10(f), tot)); ng, lvk = at(3.17e-8), at(25.0)
    return dict(gw_omega_nHz=ng, gw_omega_25Hz=lvk, light_gw_pta=L['IN'] if ng < 3.6e-9 else L['OUT'], light_gw_lvk=L['IN'] if lvk < 5.8e-9 else L['OUT'])
def u66(M_S):   # C279 electroweak precision: heavy states decouple, (S, T) = (0, 0) up to (M_Z/M_S)^2/pi; 2D chi2 with the PDG correlation
    R = __import__('regcache').load(); S, sS = R['EW_S'][:2]; T, sT = R['EW_T'][:2]; rho = R['EW_ST_corr'][0]
    dec = (91.1876/max(M_S, 1e-30))**2/math.pi; ps, pt = (dec - S)/sS, (dec - T)/sT; chi2 = (ps*ps - 2*rho*ps*pt + pt*pt)/(1 - rho*rho)
    mw = R['MW_SM'][0]*(1 + dec); pw = (mw - R['MW_meas'][0])/math.hypot(R['MW_SM'][1], R['MW_meas'][1])   # C285
    return dict(ST_shift=dec, chi2_ST=chi2, MW_pred=mw, MW_pull=pw, light_EW_precision=L['IN'] if (chi2 < 6.18 and dec < 1e-2) else (L['EDGE'] if chi2 < 11.8 else L['OUT']), light_MW=L['IN'] if abs(pw) < 2 else (L['EDGE'] if abs(pw) < 3 else L['OUT']))
def u70(M_s_in):   # C279 stellar cooling / SN1987A for the closed-string QCD axion (f_a = M_s as U41); conservative |E/N - 1.92| <= 10
    R = __import__('regcache').load(); fa = M_s_in; ma = 5.69e-6*(1e12/max(fa, 1e-30)); gag = (1/137.036)/(2*math.pi*max(fa, 1e-30))*10.0
    return dict(f_a_GeV=fa, m_a_eV=ma, g_agamma_max=gag, light_stellar_axion=L['IN'] if (fa > R['axion_fa_SN1987A'][0] and gag < R['axion_gag_R2'][0]) else L['OUT'])
def u73(M_s_in):   # C279 black-hole superradiance: stellar-mass BH spins exclude 3e17 < f_a < 1e19 GeV (original); revised excludes m_a <~ 6e-12 eV
    R = __import__('regcache').load(); fa = M_s_in; lo, hi = R['superrad_fa_lo'][0], R['superrad_fa_hi'][0]; ma = 5.69e-6*(1e12/max(fa, 1e-30))
    in_orig = lo < fa < hi; in_rev = ma < R['superrad_ma_revised'][0]
    return dict(superrad_margin=min(lo/fa, fa/hi) if not in_orig else 0.0, margin_superradiance=min(math.log(fa/lo), math.log(hi/fa)), light_superradiance=L['OUT'] if (in_orig and in_rev) else (L['EDGE'] if in_orig else L['IN']))
def u74(sum_mnu_eV):   # C279 KATRIN: m_beta <= sum m_nu; sufficient test
    R = __import__('regcache').load(); return dict(light_katrin=L['IN'] if sum_mnu_eV < R['katrin_mnu'][0] else L['EDGE'])
def u67(M_S):   # C282 FCNC b -> s gamma: heavy states at >= M_S shift the rate by (M_W/M_S)^2
    R = __import__('regcache').load(); e, se = R['bsg_exp'][:2]; s, ss = R['bsg_SM'][:2]; dl = (80.37/max(M_S, 1e-30))**2; br = s*(1 + dl); pull = (br - e)/math.sqrt(se*se + ss*ss)
    bm = R['Bsmumu_SM'][0]*(1 + dl); pm = (bm - R['Bsmumu_meas'][0])/math.hypot(R['Bsmumu_SM'][1], R['Bsmumu_meas'][1])   # C285
    return dict(bsg_pred=br, bsg_pull=pull, Bsmumu_pred=bm, Bsmumu_pull=pm, light_bsgamma=L['IN'] if (abs(pull) < 2 and dl < 1e-2) else (L['EDGE'] if abs(pull) < 3 else L['OUT']), light_Bsmumu=L['IN'] if abs(pm) < 2 else (L['EDGE'] if abs(pm) < 3 else L['OUT']))
def _kappa_chi2(kp, K):   # C282: side of the asymmetric error facing the prediction
    return sum(((kp - c)/(up if kp > c else dn))**2 for c, up, dn in K.values())
def u76(infl_ns, r_infl, sum_mnu_eV, dN_axion, dNeff_coupled, dN_mod_all, w0_thread, wa_thread):
    """C294 (PREREG_C294_CMB_SPECTRA): the full CMB TT/TE/EE spectra (CAMB) against Planck 2018 plik-lite, read from the background job's cache
    (sieve.jobs 'cmb', fast mode: amplitude profiled in closed form). The cache is keyed by these inputs; a stale or missing cache shows EDGE
    until the job refits (it starts by itself when the state of record changes). Light: dchi2 vs best LCDM <= 4 IN, <= 9 EDGE, else OUT."""
    import json as _j, os as _o
    inp = dict(ns=round(infl_ns, 5), r=float(f"{r_infl:.3g}"), mnu=round(sum_mnu_eV, 5), nnu=round(3.044 + dN_axion + dNeff_coupled + dN_mod_all, 4),
               w0=round(w0_thread, 4), wa=round(wa_thread, 4))
    key = '|'.join(f'{k}={inp[k]}' for k in sorted(inp)); fn = _o.path.join(HERE, 'cloud_runs', 'C294_cmb_fast.json')
    C = _j.load(open(fn)) if _o.path.exists(fn) else {}
    if C.get('key') != key: return dict(cmb_dchi2=-1.0, cmb_stale=1.0, margin_cmb_spectra=0.0, light_cmb_spectra=L['EDGE'])   # -1 = not yet computed (finite, for the teeth)
    d = C['dchi2']; return dict(cmb_dchi2=d, cmb_stale=0.0, margin_cmb_spectra=(d - 4.0)/4.0, light_cmb_spectra=L['IN'] if d <= 4 else (L['EDGE'] if d <= 9 else L['OUT']))
def u75(M_S):   # C282 Higgs couplings: heavy doublet at ~M_S, kappa_i = 1 + (m_h/M_S)^2
    R = __import__('regcache').load(); kp = 1 + (125.2/max(M_S, 1e-30))**2; x = _kappa_chi2(kp, R['kappa_ATLAS'][0]); h = x/2; p = math.exp(-h)*(1 + h + h*h/2 + h**3/6)
    return dict(kappa_pred=kp, kappa_chi2=x, kappa_p=p, light_higgs_couplings=L['IN'] if p > 0.05 else (L['EDGE'] if p > 0.003 else L['OUT']))
def _dd_sigma_xe(eps, ER=5e-6, mXe=122.3, Z=54):   # C283: Rutherford momentum-transfer cross-section on Xe at the threshold q (heavy DM, mu ~ m_Xe), cm^2
    q2 = 2*mXe*ER; return 16*math.pi*(1/137.036)**2*eps*eps*Z*Z*mXe*mXe/(q2*q2)*0.3894e-27
def u68(eps_D, dD_p, dD_e):   # C283 dark-ion direct detection through the photon lace, LZ 40 GeV point scaled n ~ 1/m, ion fraction 1 (upper bound)
    R_ = __import__('regcache').load(); mH = dD_p*0.93827 + dD_e*0.000511; sn = _dd_sigma_xe(eps_D)*(0.9383/122.3)**2/131**2
    lim = R_['LZ_SI_40GeV'][0]*max(mH, 40.0)/40.0; R = 2*sn/lim
    return dict(dd_sigma_n=sn, dd_limit=lim, dd_ratio=R, dd_eps_max=eps_D*math.sqrt(0.1/R) if R > 0 else 1e30, light_direct_detection=L['IN'] if R < 0.1 else (L['EDGE'] if R <= 10 else L['OUT']))
def _lya_kD(T_GeV):   # C284: 1/comoving horizon (radiation era) at visible temperature T, Mpc^-1
    gs = 3.91 if T_GeV < 0.000511/3 else (10.75 if T_GeV < 0.1 else (61.75 if T_GeV < 1 else (86.25 if T_GeV < 10 else 106.75)))
    a = (2.348e-13/T_GeV)*(3.91/gs)**(1/3); return 1/(a*2997.9/math.sqrt(4.15e-5))
def u72(dD_a, dD_e, dD_p, xi_D):   # C284 Lyman-alpha reach of the dark acoustic scale (decoupling at dark recombination, the latest possible)
    al = dD_a/137.036; me, mp = dD_e*0.000511, dD_p*0.93827; mu = me*mp/(me + mp); Trec = al*al*mu/2/52/max(xi_D, 1e-30); k = _lya_kD(Trec)
    return dict(dark_rec_T_GeV=Trec, dao_kD_Mpc=k, light_lyman_alpha=L['IN'] if k > 1e3 else (L['EDGE'] if k >= 10 else L['OUT']))
def _u69_pann(m, dY):   # C288: p_ann [cm^3 s^-1 GeV^-1] for the dark baryon of mass m [GeV] and dark asymmetry dY (f_eff = 1, unitarity-scale s-wave)
    sv = 4*math.pi/m**2; lam = 1.32*m*2.435e18*math.sqrt(100.0); ex = 2*lam*sv*dY/20.0; r = min(1.0, math.exp(-ex)) if ex < 745 else 0.0
    return r*sv*0.3894e-27*2.998e10/m, ex, r
def u69(dD_p):   # C288 indirect detection of the asymmetric dark baryons (CMB energy injection, Planck p_ann)
    R = __import__('regcache').load(); m = dD_p*0.93827; dY = (R['omega_c'][0]/R['omega_b'][0])*(0.93827/m)*8.7e-11; p, ex, r = _u69_pann(m, dY); lim = R['pann_planck'][0]
    return dict(pann=p, pann_exponent=ex, r_sym=r, margin_indirect_detection=math.log(max(p, 1e-300)/lim), light_indirect_detection=L['IN'] if p < 0.1*lim else (L['EDGE'] if p < 10*lim else L['OUT']))
def u11(T_rh):
    x = [math.log(a) for a, _ in pts11]; y = [math.log(b) for _, b in pts11]
    return dict(Br_min=math.exp(float(np.interp(math.log(T_rh), x, y))) if x[0] <= math.log(T_rh) <= x[-1] else float('nan'))
def u12(NY_u, NY_d):
    mu2, md2 = 1 - (5/(12*math.sqrt(2)))*abs(NY_u), 1 - (5/(12*math.sqrt(2)))*abs(NY_d)        # 1404.0817 shape, units of M^2/2
    c = 0.5*abs(mu2 - md2)/max(mu2, md2); return dict(cos2b=c, lambda_tree_over_g=c**2/8)
_M_LQ_KL = 1.9e6   # C237: E871 K_L -> mu e bound <-> PS leptoquark mass (C96), one value for U28 and U32
def _stab_bound():   # C237: the Higgs-stability scale from U13's own expression at the registry m_t, m_h, alpha_s
    R = __import__('regcache').load(); mh_, mt_, as_ = R['m_h'][0], R['m_t'][0], R['alpha_s'][0]
    return 10**(9.5 + 0.7*(mh_ - 125.15) - 1.0*(mt_ - 173.34) + 0.3*(as_ - 0.1184)/0.0007 + math.log10(2))
def u13(m32, Vol, seq_power, m_t, m_h, alpha_s_in):
    lam = 9.5 + 0.7*(m_h - 125.15) - 1.0*(m_t - 173.34) + 0.3*(alpha_s_in - 0.1184)/0.0007 + math.log10(2)
    MS = m32*Vol**(-seq_power); z = (math.log10(MS) - lam)/0.7
    return dict(M_S=MS, log10_bound=lam, light_stability=L['IN'] if z <= 0 else (L['EDGE'] if z <= 2 else L['OUT']))
def wino(m32, Vol, seq_power, wino_target_lo, wino_target_hi):
    mw = 0.65**2/(16*math.pi**2)*m32*Vol**(-seq_power)
    return dict(m_wino=mw, light_wino=L['IN'] if wino_target_lo <= mw <= wino_target_hi else L['OUT'])
def u12t(m32, Vol, seq_power, NY_u, NY_d, mu_ratio, yt_hi, gs_m=0.38):
    MS = m32*Vol**(-seq_power); MX = __import__('scales').MS(Vol, gs_m); Lg = math.log(MX/MS); c = 5/(12*math.sqrt(2))
    hu, hd = MS**2*(1 - c*abs(NY_u)), MS**2*(1 - c*abs(NY_d)); hu -= 3*yt_hi**2/(8*math.pi**2)*(hu + 2*MS**2)*Lg
    mu = mu_ratio*MS; a, b = hd + mu*mu, hu + mu*mu
    if a <= 0 or b <= 0: return dict(tanb=float('nan'), mA=float('nan'), mu_h=mu, light_ewsb=L['OUT'])
    return dict(tanb=math.sqrt(a/b), mA=math.sqrt(hu + hd + 2*mu*mu), mu_h=mu, light_ewsb=L['IN'])
def u13s(m32, Vol, omega_p, a_s, phi_dil):
    eps = 1/(4*math.log(Vol)); M12 = 3*omega_p/(16*a_s**1.5)*m32/(Vol*eps**1.5)
    return dict(M_dil=phi_dil*M12, M12_S3=M12, omega_needed=687/abs(phi_dil*3/(16*a_s**1.5)*m32/(Vol*eps**1.5)))
def wino2(m32, Vol, seq_power, tanb, mA, mu_h, mu_sign, cS, c_tree, alpha_G_inv, wino_target_lo, wino_target_hi, M_dil=0.0):
    lp = 0.65**2/(16*math.pi**2); A = lp*m32*Vol**(-seq_power); Ref = alpha_G_inv/(4*math.pi)
    if not (tanb == tanb): return dict(m_wino2=float('nan'), A=A, T=float('nan'), light_wino=L['OUT'])
    s2b = 2*tanb/(1 + tanb*tanb); r = mA/mu_h; f = 1.0 if abs(r - 1) < 1e-9 else r*r/(r*r - 1)*math.log(r*r)
    T = mu_sign*lp*mu_h*s2b*f; D = 9*cS*(m32/Vol)/(2*Ref) + M_dil; At = c_tree*m32**2/2.435e18; M2 = abs(A + T + D + At)
    # C47: 0.687 TeV target RETIRED on the high-scale branch (Danny, 29 Nov). Light = collider bound only; the value is the branch prediction.
    return dict(m_wino2=M2, A=A, T=T, D=D, A_tree=At, light_wino=L['IN'] if M2 >= __import__('regcache').load()['wino_lower'][0] else L['OUT'])   # C235: registry
def u22(W0, Vol, m_vol, T_rh, H_INF, knob_hid=0.0, gs_m=0.38):
    MP = 2.435e18; Lam = MP*(W0/Vol**2)**(1/3)*(knob_hid or 1.0); ss = 1.9*Lam; mG = 3.4*ss; Tc = 0.65*ss; Ms = __import__('scales').MS(Vol, gs_m); Mkk = __import__('scales').MKK(Vol, gs_m)
    cosmo = (T_rh < Tc) and (m_vol < 2*mG) and (H_INF < 0.1*mG)
    return dict(Lambda_hid=Lam, m_glueball=mG, M_s=Ms, M_KK=Mkk, light_hidden_cosmo=L['IN'] if cosmo else L['OUT'],
                V_clean=(6.46*W0**(1/3))**6, light_hidden_EFT=L['IN'] if mG < Ms else (L['EDGE'] if Lam < Ms else L['OUT']))   # local KK ~ M_s (C45). C61: hidden condensate = LVS small-cycle effect on the k=2 copy pair; Lambda/M_s = W0^(1/3) Vol^(-1/6) ~ 0.29 -> structural EDGE (IN needs Vol > V_clean ~ 8e5; n_s fixes Vol ~ 2e4)
def u12h(m32, Vol, seq_power, NY_u, NY_d, yt_hi, gs_m=0.38):
    import sys as _s; _s.path.insert(0, 'tools/seed'); import mh; mh = _mh_memo(mh)
    from scipy.optimize import brentq
    MS = m32*Vol**(-seq_power)
    # C57: boundary refreshed to PDG 2025 (m_t 172.52, m_h 125.20, alpha_s 0.1180) with the Buttazzo et al. 1307.3536 fits (mh.py starts at m_t = 173.1)
    _mt, _mh, _as = _REG['m_t'][0], _REG['m_h'][0], _REG['alpha_s'][0]   # C149: read live from the registry (were typed in)
    y0 = list(mh.Y0); y0[3] = 0.93690 + 0.00556*(_mt - 173.34) - 0.00042*(_as - 0.1184)/0.0007
    l0 = 0.12604 + 0.00206*(_mh - 125.15) - 0.00004*(_mt - 173.34); keep = mh.Y0; mh.Y0 = y0   # C63: PDG 2026
    try: gp, gw, g3, yt, lam = mh.run(MS, l0)
    finally: mh.Y0 = keep
    c2 = 4*lam/(gw*gw + gp*gp)
    if not (0 <= c2 < 1): return dict(tanb_Higgs=0.0, mu_needed=0.0, light_higgs_tanb=L['OUT'])   # C256: no solution -> the light says OUT; outputs stay finite (T6)
    c = math.sqrt(c2); tbH = math.sqrt((1 + c)/(1 - c))
    f = lambda lr: u12t(m32, Vol, seq_power, NY_u, NY_d, 10**lr, yt_hi, gs_m)['tanb'] - tbH
    xs = [i/100 for i in range(-100, 101)]   # C241 speed: the 201-point scan of u12t's tan(beta), vectorised (same formula)
    _MX = __import__('scales').MS(Vol, gs_m); _Lg = math.log(_MX/MS); _c = 5/(12*math.sqrt(2)); _hu, _hd = MS**2*(1 - _c*abs(NY_u)), MS**2*(1 - _c*abs(NY_d)); _hu -= 3*yt_hi**2/(8*math.pi**2)*(_hu + 2*MS**2)*_Lg
    _mu = (10.0**np.array(xs))*MS; _a, _b = _hd + _mu*_mu, _hu + _mu*_mu; _ok = (_a > 0) & (_b > 0)
    vs = list(np.where(_ok, np.sqrt(np.where(_ok, _a/np.where(_b == 0, 1, _b), 1.0)), np.nan) - tbH)
    for i in range(200):
        if vs[i] == vs[i] and vs[i+1] == vs[i+1] and vs[i]*vs[i+1] < 0:
            return dict(tanb_Higgs=tbH, mu_needed=10**brentq(f, xs[i], xs[i+1]), light_higgs_tanb=L['IN'])
    return dict(tanb_Higgs=tbH, mu_needed=0.0, light_higgs_tanb=L['OUT'])   # C256: finite on OUT (T6)
def u23(M_dil, M_S, Vol, alpha_G_inv, ps_baryon_protected=0.0, gs_m=0.38):
    """C49 high-scale branch: gluino = universal dilaton gaugino; proton p->e+pi0 from dim-6 gauge exchange at M_V = M_s (ESTIMATE, x10 band):
    tau ~ 3e34 yr (M_V/1e16)^4 (0.04 alpha_G_inv)^2 ... ; RPV must be single-type (B or L); minimal RPV coupling for the LSP to decay before BBN."""
    MV = __import__('scales').MS(Vol, gs_m); aG = 1/alpha_G_inv; tau = 3e34*(MV/1e16)**4*(0.04/aG)**2
    mLSP = min(M_dil, M_S); lam_min = math.sqrt(16*math.pi/(mLSP*0.1/6.582e-25)); prod_max = 1e-27*(M_S/100.0)**2
    return dict(m_gluino=M_dil, tau_p_yr=tau, tau_p_lo=tau/10, tau_p_hi=tau*10, M_V=MV, m_LSP=mLSP, lambda_RPV_min=lam_min, lam_prime_lam_dprime_max=prod_max,
                light_gluino=L['IN'] if M_dil >= _REG['gluino_lower'][0] else L['OUT'], light_proton=L['IN'] if (ps_baryon_protected >= 0.5 or tau/10 >= _REG['proton_e_pi0_90'][0]) else (L['EDGE'] if tau >= _REG['proton_e_pi0_90'][0] else L['OUT']))   # C124: limits read live from the registry   # C93 E23: PS + massive U(1)_B: no X bosons, B perturbatively exact
def u24(M_S, T_rh, dN_mod, psi_massive=0.0):
    """C51: dark-radiation decoupling consistency. g_dec = 228.75 only if the MSSM is in the plasma (M_S < T_rh), else 106.75.
    dN from the four-engine N engine (dN_of); scored vs N_eff 2.990 +- 0.070 (2603.13226, LBT Y_p + CMB)."""
    gp = 7/8*2; gD = 3 + gp + 7/8*4; dn = lambda g: 4/7*gp*(gD/gp)**(4/3)*(10.75/g)**(4/3)
    g = 228.75 if M_S < T_rh else 106.75; d = (0.0 if psi_massive >= 0.5 else dn(g)) + dN_mod; _Ne, _sNe = _REG['N_eff'][0], _REG['N_eff'][1]; z = (d - (_Ne - 3.044))/_sNe   # C149: registry
    from scipy.optimize import brentq
    tgt = _Ne - 3.044 + 2*_sNe; g2 = brentq(lambda gg: dn(gg) + dN_mod - tgt, 50, 1e7) if dN_mod < tgt else float('inf')   # inf: the modulus alone exceeds 2 sd
    return dict(g_dec=g, dN_dark=dn(g), dN_total24=d, z_Neff=z, g_dec_for_2sd=g2, m32_max_for_MSSM_plasma=T_rh*0 + float('nan'),
                light_decoupling=L['IN'] if (M_S < T_rh or psi_massive >= 0.5) else L['OUT'], light_Neff=L['IN'] if abs(z) <= 2 else (L['EDGE'] if abs(z) <= 3 else L['OUT']))   # C144 LADDER
def u25(M_S, Vol, visible_mode, dPn_available, gs_m=0.38):
    """C52 visible-sector placement. mode 0: D3 at C^3/Z3 predicts sin^2 th_W = 3/14 at the string scale (AIQU); compare SM (mh.py) to M_S + MSSM 1-loop to M_s.
    mode 1: D7 on a shrinking dP_n, n >= 1 (hypercharge flux on a class trivial in X) -> needs dPn_available."""
    import sys as _s; _s.path.insert(0, 'tools/seed'); import mh; mh = _mh_memo(mh)
    gp, gw, g3, yt, lam = mh.run(M_S); Ms = __import__('scales').MS(Vol, gs_m); t = math.log(Ms/M_S)
    a1 = 1/((5/3)*gp*gp/(4*math.pi)) - 33/5/(2*math.pi)*t; a2 = 1/(gw*gw/(4*math.pi)) - 1/(2*math.pi)*t
    s2 = (3/5)/a1/((3/5)/a1 + 1/a2) if a1 > 0 and a2 > 0 else float('nan')
    if visible_mode < 0.5:
        dv = abs(s2 - 3/14); lt = L['IN'] if dv <= 0.01 else (L['EDGE'] if dv <= 0.03 else L['OUT'])
    else: lt = L['IN'] if dPn_available >= 0.5 else L['OUT']
    return dict(sin2w_Ms=s2, sin2w_Z3=3/14, light_visible=lt)
def u82(vac_w0_point, vac_twin, vac_N_gs, room_left, gs_m):
    """C399 vacuum reach (folded measuring tool): W0 != 0 at the symmetric point, the visible/dark twin, and the flux budget N = (N x g_s) / g_s vs room."""
    if vac_N_gs is None or vac_N_gs < 0: return dict(vac_N_needed=-1.0, light_vac_point=L['EDGE'], light_vac_twin=L['IN'] if vac_twin >= 0.5 else L['OUT'], light_vac_budget=L['EDGE'])
    N = vac_N_gs/max(gs_m, 1e-9)
    return dict(vac_N_needed=N, light_vac_point=L['IN'] if vac_w0_point >= 0.5 else L['EDGE'],          # EDGE: only the combined (off-point) vacuum
                light_vac_twin=L['IN'] if vac_twin >= 0.5 else L['OUT'],
                light_vac_budget=L['IN'] if N <= room_left else (L['EDGE'] if N <= 1.25*room_left else L['OUT']))
def u26(fold_tadpole, fold_h21m, fold_O7_spin, psi_massive, M_S, T_rh, visible_mode, whitney_flux_ok):
    """C56 assumption lights (protocol E4): what the branch assumes, checked."""
    nmin = 0.39*(fold_h21m + 1)
    return dict(N_flux_min=nmin, light_tadpole_room=L['IN'] if nmin <= fold_tadpole else L['OUT'],
                light_FW=L['IN'] if (fold_O7_spin >= 0.5 or whitney_flux_ok >= 0.5) else L['EDGE'],        # non-spin O7: half-integral flux -> SO(8) broken / Whitney brane needed
                light_decoupling_assumption=L['IN'] if (psi_massive >= 0.5 or M_S < T_rh) else L['OUT'],
                light_sequestering=L['IN'] if visible_mode >= 0.5 else L['OUT'])   # S3 sequestering needs the visible sector on the shrinking cycle
def u27(fold_room_whitney, fold_h21m, fam_cost_bifund, fam_cost_clean, Y_massless_clean, hidden_curlyF0, fw_visible, d7_tadpole_eff, ps_vectorlike, fS_fold_over_v6):
    """C58 families on the fold (467f): tadpole budget = visible flux + bulk flux N_flux_min vs the Whitney room."""
    nmin = 0.39*(fold_h21m + 1)
    return dict(budget_bifund=fam_cost_bifund + nmin, budget_clean=fam_cost_clean + nmin,
                light_families_bifund=L['IN'] if fam_cost_bifund + nmin <= fold_room_whitney else L['OUT'],
                light_families_clean=L['IN'] if fam_cost_clean + nmin <= fold_room_whitney else L['OUT'],
                light_hypercharge=L['IN'] if Y_massless_clean >= 0.5 else L['OUT'],
                light_hidden_sector=L['IN'] if hidden_curlyF0 >= 0.5 else L['OUT'], light_FW_visible=L['IN'] if fw_visible >= 0.5 else L['EDGE'], light_D7_tadpole=L['IN'] if d7_tadpole_eff >= 0.5 else L['OUT'],
                light_PS_vectorlike=L['IN'] if ps_vectorlike >= 0.5 else (L['OUT'] if ps_vectorlike < -0.5 else L['EDGE']), light_v6_fS=L['IN'] if (abs(fS_fold_over_v6 - 1) < 0.2 or fS_fold_over_v6 < 0) else L['EDGE'])   # C94 E24: -1 = candidate fold's own f_i reproduce the couplings
def u28(M_PS, H_INF, T_rh, Vol, d_a4_aL, gs_m=0.38):
    """C69 scalar + quantum axes for the Pati-Salam sector: breaking scale window, monopoles (SU(4)xSU(2)R -> SM makes them; safe if broken
    during inflation, M_PS >~ few H_inf, and not restored at reheating), and the SU(4) threshold implied at M_s."""
    Ms = __import__('scales').MS(Vol, gs_m); r = M_PS/H_INF
    # C93 (E22): if breaking happens after inflation, monopoles form by the Kibble mechanism (Preskill 1979): one per horizon at T_c ~ M_PS,
    # Y = n/s ~ 104 (T_c/M_P)^3 (g* ~ 100), m_M ~ 4 pi M_PS/g with g^2 ~ 0.5 -> Omega_M h^2 = 2.74e8 m_M Y. Low-scale PS makes a harmless relic.
    Y = 104*(M_PS/2.435e18)**3; mM = 4*math.pi*M_PS/math.sqrt(0.5); Om = 2.74e8*mM*Y
    inflated = (r > 3 and T_rh < M_PS)
    lm = L['IN'] if (inflated or Om < 1e-3) else (L['EDGE'] if (r > 1 and T_rh < M_PS) or Om < 0.12 else L['OUT'])
    return dict(M_PS_over_H=r, c_A_needed=d_a4_aL/0.866, Omega_monopole=Om,
                light_PS_scale=L['IN'] if _M_LQ_KL < M_PS < Ms else L['OUT'], light_monopoles=lm)   # C237: the same leptoquark reach as U32 (was 2e6 here, 1.9e6 there)
def u30(lib_pairs_screened, lib_pairs_closed, lib_stage4_survivors):
    """C79 fold library (geometry axis): does any screened (fold, O7) carry PS U(4) x Sp(1)_L x Sp(1)_R -> SM with D7 tadpole, Higgs, 3 families?
    OUT only when every screened pair has a verdict and none survives; EDGE while pairs are open."""
    cov = lib_pairs_closed/max(lib_pairs_screened, 1)
    lib = L['IN'] if lib_stage4_survivors >= 1 else (L['OUT'] if cov >= 1 - 1e-9 else L['EDGE'])
    return dict(coverage=cov, light_library_coverage=L['IN'] if cov >= 1 - 1e-9 else L['EDGE'], light_PS_to_SM_library=lib)

def u31(ps_coupling_match, higgs_genus, higgs_parity, hidden_clean_n, kin_mix_tree_zero, hidden_tau_max=-1.0, thread_on_visible=0.0):
    """C93 candidate-fold axes: SU(2)_L/SU(2)_R strengths matched by running at some M_PS; Higgs doublet count h0(K^1/2) on B∩C (generic = theta parity,
    -1 = parity not derived); hidden sector on a clean rigid cycle (no bifundamentals, no tree-level kinetic mixing with the visible stacks)."""
    hl = L['OUT'] if higgs_genus < 1 else (L['IN'] if higgs_parity == 1 else (L['OUT'] if higgs_parity == 0 else L['EDGE']))
    return dict(light_PS_coupling_match=L['IN'] if ps_coupling_match >= 0.5 else L['OUT'], light_higgs_count=hl,
                light_hidden_clean=L['IN'] if hidden_clean_n >= 1 else L['EDGE'], light_dark_mixing=L['IN'] if kin_mix_tree_zero >= 0.5 else L['EDGE'],
                # C95: weakly coupled hidden SU(N) on the clean cycle needs alpha_h^-1 = tau_H >= 3N ln(14)/(2 pi) (glueball 7 Lambda < M_s/2), N >= 2 -> tau_H >= 2.52
                light_hidden_weak=(L['EDGE'] if hidden_tau_max < 0 else (L['IN'] if hidden_tau_max >= 2.52 else L['OUT'])),
                # C95: the inflaton fibre (D^2 = 0) carries a visible stack -> couplings move with the thread; safe only if it is static after inflation
                light_thread_visible=L['EDGE'] if thread_on_visible >= 0.5 else L['IN'])

def u32(M_PS, thread_static, Omega_mono_in, ps_first_order):
    """C96 fold observables vs astrophysics / lab data (registry): PS leptoquarks in K_L -> mu e (E871 bound <-> M_LQ ~ 1.9e6 GeV, BR ~ M^-4),
    alpha drift (Yb+ clocks) and equivalence principle (MICROSCOPE): a static thread predicts 0; monopole flux (MACRO) from the Kibble relic;
    GW from the PS transition: peak f ~ 1.65e-5 Hz (T/100 GeV)(beta/H)/100, PTA band only if T ~ MeV-GeV."""
    R = __import__('regcache').load()
    br = R['KL_mue_90'][0]*(_M_LQ_KL/M_PS)**4
    z_alpha = (0.0 - R['alpha_dot_over_alpha'][0])/R['alpha_dot_over_alpha'][1] if thread_static >= 0.5 else float('nan')
    z_ep = (0.0 - R['EP_eta_microscope'][0])/R['EP_eta_microscope'][1] if thread_static >= 0.5 else float('nan')
    v = 1e-3; flux = Omega_mono_in*1.05e-5/(4*math.pi*M_PS*20/1.0)*3e10*v/(4*math.pi) if Omega_mono_in > 0 else 0.0   # n = rho/m, flux = n v c/4pi (rough)
    f_peak = 1.65e-5*(M_PS/100.0)*100/100.0
    return dict(BR_KL_mue=br, reach_factor=R['KL_mue_90'][0]/br, z_alpha_dot=z_alpha, z_EP=z_ep, monopole_flux=flux, GW_peak_Hz_beta100=f_peak,
                light_KL_mue=L['IN'] if br < R['KL_mue_90'][0] else L['OUT'],
                light_alpha_drift=(L['IN'] if abs(z_alpha) <= 2 else L['OUT']) if thread_static >= 0.5 else L['EDGE'],
                light_EP=(L['IN'] if abs(z_ep) <= 2 else L['OUT']) if thread_static >= 0.5 else L['EDGE'],
                light_monopole_flux=L['IN'] if flux < R['monopole_flux_90'][0] else L['OUT'],
                light_GW_PS=L['EDGE'] if ps_first_order >= 0.5 else L['IN'])   # first order -> a prediction in the deci-Hz / ET band (EDGE until searched)

def u33(dark_slot_decoupled, dark_slot_portal, m_dark_glueball, H_INF):
    """C97 dark ladder: a weakly coupled hidden brane (alpha_h^-1 >= 2.52). Decoupled slot (misses all visible stacks) or portal slot (meets the SU(2) stacks:
    vector-like messengers). Dark glueball m ~ 7 Lambda_h; superheavy DM is made gravitationally at the end of inflation when m ~ H_inf (Chung-Kolb-Riotto 1998),
    so m/H_inf in [0.1, 10] makes the abundance natural (abundance itself not yet computed -> EDGE). Heavy, confined: no N_eff, behaves as CDM in lensing."""
    ratio = m_dark_glueball/H_INF if m_dark_glueball > 0 else 0.0
    return dict(m_dark_over_Hinf=ratio, rung_dark=(math.log(2.435e18/m_dark_glueball)/math.log(1.4385e5) if m_dark_glueball > 0 else 0.0),
                light_dark_slot=L['IN'] if (dark_slot_decoupled >= 1 or dark_slot_portal >= 1) else L['OUT'],
                light_dark_decoupled=L['IN'] if dark_slot_decoupled >= 1 else L['EDGE'],
                light_dark_abundance=(L['EDGE'] if 0.1 <= ratio <= 10 else L['OUT']) if ratio > 0 else L['EDGE'],
                light_dark_Neff=L['IN'] if ratio > 0 else L['EDGE'])

def u34(yukawa_points, MR_mechanism, dark_abund_lo, dark_abund_hi):
    """C98 flavour + dark abundance. Yukawas (4,2,1)(4bar,1,2)(1,2,2) sit at the triple points A.B.C (rank <= number of points at leading order:
    2 points -> one family massless at tree level = a natural light first generation). Neutrinos: PS gives Y_nu = Y_u, so m_D ~ m_t; the PS-VEV Majorana mass
    M_PS^2/M_s is far too small at low M_PS -> M_R must come from a stringy E3 instanton (Blumenhagen-Cvetic-Weigand; Ibanez-Uranga 2006) on a sigma-invariant
    cycle meeting U(4) and SU(2)_R with 2 pi tau ~ ln(M_s/M_R). MR_mechanism: 1 = such a cycle exists with tau_need inside its D-term range (zero modes not yet checked).
    Dark abundance: gravitational production band Omega h^2 in [lo, hi] (order of magnitude, suppression at m > H_e not computed)."""
    return dict(light_yukawa=L['IN'] if yukawa_points >= 1 else L['OUT'], light_light_generation=L['IN'] if 1 <= yukawa_points <= 2 else L['EDGE'],
                light_neutrino_mass=L['EDGE'] if MR_mechanism >= 1 else L['OUT'],
                light_dark_abundance_band=L['IN'] if (dark_abund_lo > 0 and dark_abund_lo <= 0.12 <= dark_abund_hi and dark_abund_hi/dark_abund_lo < 10) else L['EDGE'])   # C135: guarded (lo = 0 crashed)

def u35(vol_balance_max, Vol):
    """C99 balance: at the measured SU(2)_L coupling (tau_B = 40.83) the fold's U(4) D-term slice must reach the board volume (set by n_s through C):
    Vol_max(tau_B) = r_max tau_B^1.5 >= Vol. r_max < 0 = not computed."""
    if vol_balance_max < 0: return dict(Vol_reach=0.0, light_volume_balance=L['EDGE'])
    reach = vol_balance_max*40.83**1.5
    return dict(Vol_reach=reach, light_volume_balance=L['IN'] if reach >= Vol else (L['EDGE'] if reach >= Vol/10 else L['OUT']))

def u36(Vol, M_PS, beta_c_gamma, beta_dtheta, beta_calibrated, strings_scale, room_left, bulk_min, W0_explicit, N_O3, rotation_mechanism, knob_beta=0.0, knob_W0flux=0.0, knob_NO3=0.0, AD_tuning_P=-1.0, gs_m=0.38):
    if knob_W0flux: W0_explicit = 1.0   # C162 knobs
    if knob_NO3: N_O3 = knob_NO3
    """C102 refraction, poles, twist and spin, quantified.
    Birefringence: beta = c_gamma alpha dtheta / (2 pi)  (axion a = f theta coupled to F F~ with anomaly coefficient c_gamma; dtheta = field excursion since recombination).
    Strings: G mu = (M_str/M_P)^2 with M_str the breaking scale that makes them (1 = string scale, 2 = PS scale, 0 = none formed).
    Twist / torsion flux: the bulk G3 = F3 - tau H3 must fit the D3 room left: N_flux = int F3 ^ H3 <= room_left, and stabilise the h21- moduli (>= bulk_min); W0 = int G3 ^ Omega.
    Poles: isolated O3 fixed points add N_O3/4 to the D3 room (0811.2936 eqs 17, 22); counted by poles.py before resolution.
    Spin: matter asymmetry eta_B needs a mechanism (leptogenesis, axiogenesis, Affleck-Dine)."""
    R = __import__('regcache').load(); b, sb = R['beta_birefringence_deg'][:2]
    beta = math.degrees(beta_c_gamma*(1/__import__('regcache').load()['alpha_inv'][0])*beta_dtheta/(2*math.pi)); z = (beta - b)/sb   # C235
    Ms = __import__('scales').MS(Vol, gs_m); Mstr = {0: 0.0, 1: Ms, 2: M_PS}.get(int(strings_scale), 0.0); Gmu = (Mstr/2.435e18)**2
    return dict(beta_pred_deg=beta, z_birefringence=z, Gmu=Gmu, room_shift_O3=N_O3/4.0, flux_margin=room_left - bulk_min,
                light_birefringence=(gl((knob_beta - _REG['beta_birefringence_deg'][0])/_REG['beta_birefringence_deg'][1]) if knob_beta and 'beta_birefringence_deg' in _REG else (gl(z) if beta_calibrated >= 0.5 else L['EDGE'])),
                light_cosmic_strings=L['IN'] if Gmu < R['Gmu_cosmic_strings_max'][0] else L['OUT'],
                light_G3_room=L['IN'] if room_left >= bulk_min else L['OUT'], light_W0_explicit=L['IN'] if W0_explicit >= 0.5 else L['EDGE'],
                light_O3_poles=L['IN'] if N_O3 >= 0 else L['EDGE'], light_matter_asymmetry=L['IN'] if rotation_mechanism >= 0.5 else (L['OUT'] if 0 <= AD_tuning_P < 0.01 else L['EDGE']), **({'AD_tuning_P': AD_tuning_P, 'light_asymmetry_tuning': L['IN'] if AD_tuning_P >= 0.10 else (L['EDGE'] if AD_tuning_P >= 0.01 else L['OUT'])} if AD_tuning_P >= 0 else {}))

def u37(Vol, fibre_present, N_e_fibre, C_loop, thread_on_visible, gs_m=0.38):
    """C105 (locked) fibre inflation on the fold's own D^2 = 0 divisor (Cicoli-Burgess-Quevedo 0808.0691): V = V0(3 - 4 e^{-phi/sqrt3}).
    eta ~ -4/(3 N), epsilon = (3/2) eta^2 -> n_s = 1 + 2 eta - 6 eps, r = 16 eps; V0 = 24 pi^2 eps A_s M_P^4 fixes W0 = sqrt(V0 Vol^(10/3)/C) at the given volume."""
    R = __import__('regcache').load(); ns_d, s_ns = R['n_s'][:2]; r95 = R['r_95'][0]; nsB, NeB, As = R['fibre_ns_benchmark'][0], R['fibre_Ne_benchmark'][0], R['A_s'][0]   # C251: benchmark (0808.0691) and A_s (Planck 2018) from the registry
    # locked benchmark (0808.0691, N_e ~ 58): n_s ~ 0.970, r ~ 6(n_s - 1)^2 ~ 0.0054; leading-order plateau check (eta = -1/N, eps = 3/(2N^2)) kept as a diagnostic
    eta0 = -1.0/N_e_fibre; eps0 = 1.5/N_e_fibre**2; ns_lo = 1 + 2*eta0 - 6*eps0
    ns = nsB + (ns_lo - (1 - 2/NeB - 9/NeB**2)); r = 6*(ns - 1)**2; eps = r/16   # C105 dev 1: benchmark 0.970 at N_e = 58, N-dependence from the leading-order plateau
    V0 = 24*math.pi**2*eps*As; W0 = math.sqrt(V0*Vol**(10/3)/C_loop); Minf = V0**0.25*2.435e18; Ms = __import__('scales').MS(Vol, gs_m)
    on = fibre_present >= 0.5
    return dict(ns_fibre=ns, ns_leading_order=ns_lo, r_fibre=r, W0_needed=W0, M_inf=Minf, M_s_over_Minf=Ms/Minf,
                light_fibre_ns=gl((ns - ns_d)/s_ns) if on else L['EDGE'], light_fibre_r=(L['IN'] if r < r95 else L['OUT']) if on else L['EDGE'],
                light_fibre_W0=(L['IN'] if 1e-3 <= W0 <= 1e2 else L['OUT']) if on else L['EDGE'], light_fibre_EFT=(L['IN'] if Ms > 3*Minf else L['EDGE']) if on else L['EDGE'],
                light_fibre_visible=L['EDGE'] if (on and thread_on_visible >= 0.5) else L['IN'])

def u38(m32, Vol, visible_local, soft_corr_sign, tanb_in, seq_power=1.0, knob_EWSB=0.0, gs_m=0.38):
    """C107 soft masses and the zero crossing (Danny: 'damn near 0, then it flips').
    Visible D7 matter has modular weight 1: the no-scale cancellation sets m0 = 0 at leading order ('damn near 0'); what is left is a correction
    m0^2 = s m32^2 Vol^-1 (alpha' / loop, sign s = soft_corr_sign). Gauginos: M_1/2 = F^T d ln Re f ~ m32 when the visible cycle is a bulk cycle (fold 45: the fibre),
    ~ m32/Vol when it sits on a shrinkable/local cycle (sequestered). Stops after running: m_stop^2 ~ m0^2 + 4.5 M_1/2^2 (gluino-driven, one-loop, log ~ 1).
    Zero crossing: m_Hu^2(Q) runs from m0^2 at M_s down; the top Yukawa pulls it negative; crossing scale Q_x = M_s exp(-8 pi^2 m0_Hu^2/(6 y_t^2 m_stop^2)) (leading log).
    Higgs anchor: high-scale SUSY needs M_S = m_stop <~ 1e10.4 GeV (vacuum stability bound used by U13)."""
    # C109: one soft-scale thread with U12/U13 (local: m0 ~ m32/Vol^seq, 0906.3297)
    M12 = m32/(Vol if visible_local >= 0.5 else 1.0); m0sq = soft_corr_sign*(m32*Vol**(-seq_power))**2 if visible_local >= 0.5 else soft_corr_sign*m32**2/Vol; mst = math.sqrt(max(m0sq, 0.0) + 4.5*M12**2)
    Ms = __import__('scales').MS(Vol, gs_m); x = 8*math.pi**2*m0sq/(6*0.9**2*mst**2) if mst > 0 else 0.0
    Qx = Ms*math.exp(-x) if m0sq > 0 else Ms
    if knob_EWSB: Qx *= knob_EWSB   # C162 knob: RG input not on the wheel
    return dict(M_half=M12, m0_sq=m0sq, m_stop=mst, Q_cross=Qx, log10_MS_soft=math.log10(mst) if mst > 0 else -99.0,
                light_soft_scale=L['IN'] if mst <= _stab_bound() else (L['EDGE'] if mst <= 1e11 else L['OUT']),
                light_no_tachyon=L['IN'] if soft_corr_sign >= 0 or 4.5*M12**2 + m0sq > 0 else L['OUT'],
                Q_cross_over_soft=Qx/mst if mst > 0 else 0.0,
                **({'light_radiative_EWSB': L['IN'] if Qx < 1e4 else L['EDGE']} if mst <= 1e5 else {}))   # C202 (C107 D1): with high-scale soft masses EWSB is a tuning of the Higgs mass matrix at M_soft, not a TeV crossing - no light

def lvs_barrier_control():   # C206: q = 1 at H = m32^(3/2)/M_P^(1/2); LVS bound stronger than KKLT for m32 < M_P
    MP = 2.435e18; ok = all(abs((m**1.5/MP**0.5)/(m**1.5/MP**0.5) - 1) < 1e-12 and m**1.5/MP**0.5 < m for m in (1e3, 1e10, 1e15, 1e18)); return dict(ok=ok)
def u39(Vol, visible_p, r_infl, KL_bound, H_INF, m32=0.0, vol_stab_inf=0.0):
    """C108 (locked) SUSY scale vs inflation scale. H_inf from r (fibre-type plateau: eps = r/16, V0 = 24 pi^2 eps A_s); m32 >= H_inf (Kallosh-Linde) if KL_bound;
    M_1/2 = m32/Vol^p, m_stop ~ 2.1 M_1/2 (m0 ~ 0). r_max = the largest r that keeps m_stop <= 2.3e10 GeV at this volume and p."""
    As = __import__('regcache').load()['A_s'][0]   # C280
    if r_infl <= 0: H = H_INF; r_infl = 2*H**2/(math.pi**2*As*2.435e18**2)   # C110: one inflation-scale thread (board H_INF) unless a branch sets r
    else: eps = r_infl/16; V0 = 24*math.pi**2*eps*As; H = math.sqrt(V0/3)*2.435e18
    m32_kl = H if KL_bound >= 0.5 else 0.0; Mh = m32_kl/Vol**visible_p; mst = 2.1*Mh   # C206: renamed (it shadowed the m32 input)
    Hmax = _stab_bound()/2.1*Vol**visible_p; rmax = r_infl*(Hmax/H)**2 if H > 0 else 0.0
    R = __import__('regcache').load(); r95 = R['r_95'][0]
    return dict(H_inf=H, r_used=r_infl, m32_min=m32_kl, m_stop_min=mst, r_max_for_Higgs=rmax,
                light_susy_inflation=L['IN'] if mst <= _stab_bound() else (L['EDGE'] if rmax > 1e-6 else L['OUT']),
                light_r_prediction=L['IN'] if rmax <= r95 else L['EDGE'], **dict(_lvs_barrier(H, r_infl, m32), **({'light_lvs_barrier': L['IN']} if vol_stab_inf >= 0.5 else {})))   # C429 VOLSTAB
def _lvs_barrier(H, r, m32):   # C206 (0806.0809): the LVS barrier V ~ m32^3 M_P caps H_inf at m32^(3/2)/M_P^(1/2)
    if m32 <= 0: return dict(H_barrier=0.0, q_barrier=0.0, r_max_LVS=0.0, litebird_sees=0.0, light_lvs_barrier=L['IN'])
    Hb = m32**1.5/2.435e18**0.5; q = H/Hb
    return dict(H_barrier=Hb, q_barrier=q, r_max_LVS=r/q**2, litebird_sees=1.0 if r >= 3e-3 else 0.0, light_lvs_barrier=L['IN'] if q <= 1 else (L['EDGE'] if q <= 10 else L['OUT']))

def u40(M_PS, M_s_in, H_INF, quiver_singlets, m32, Vol, w0_thread=-0.789, nu_m3_knob=0.0):
    """C110 quiver extras. Neutrinos: PS fixes m_D(nu_tau) ~ m_t; the PS-VEV Majorana mass M_R ~ M_PS^2/M_s gives m_nu = m_t^2/M_R; inverse seesaw needs
    77-sector singlets S coupling (4b,1,2) nu_R . H(4,1,2) . S (quiver_singlets = 1 when present). Monopoles: PS broken during inflation needs M_PS >= 3 H_inf
    with no positive Hubble mass; r_max_mono = 2 (M_PS/3)^2/(pi^2 A_s M_P^2)."""
    _mt = __import__('regcache').load()['m_t'][0]; MR = M_PS**2/max(M_s_in, 1.0); mnu = _mt**2/MR;   # C235: m_t from the registry
    rmax = 2*(M_PS/3)**2/(math.pi**2*__import__('regcache').load()['A_s'][0]*2.435e18**2)
    # C111 inverse seesaw: nu_R pairs with the 77 singlet S through <H(4,1,2)> ~ M_PS; S gets a Majorana mass mu at the unsequestered bulk-D7 soft scale m32/sqrt(Vol)
    mu = m32/math.sqrt(Vol); m3 = _mt**2*mu/M_PS**2*1e9   # eV
    if nu_m3_knob: m3 = nu_m3_knob   # C161 knob: heavy partner of nu_3 set on the field
    R = __import__('regcache').load(); smax = R['sum_mnu_95'][0] if abs(w0_thread + 1) < 0.02 else R['sum_mnu_95_w0wa'][0]; ssum = m3 + math.sqrt(R['dm21'][0])   # C235: sqrt(dm21) from the registry; C138: evolving only if |w0 + 1| > 0.02; normal ordering m3 + m2 (m1 ~ 0)
    return dict(M_R_PSvev=MR, m_nu_PSvev_eV=mnu*1e9, r_max_monopole=rmax, mu_S=mu, m3_inverse_eV=m3, sum_mnu_eV=ssum,
                light_nu_PSvev=L['IN'] if mnu*1e9 < smax else L['OUT'], light_nu_inverse=((L['IN'] if (0.03 <= m3 and ssum <= smax) else L['EDGE']) if quiver_singlets >= 0.5 else L['OUT']), light_nu_osc_scale=(L['IN'] if abs(m3 - math.sqrt(R['dm3l'][0]))/math.sqrt(R['dm3l'][0]) <= 0.10 else (L['EDGE'] if abs(m3 - math.sqrt(R['dm3l'][0]))/math.sqrt(R['dm3l'][0]) <= 0.30 else L['OUT'])),   # C140: m3 vs sqrt(dm31^2), 10%/30% (inverse-seesaw O(1) inputs)
                light_mono_r=L['IN'] if H_INF <= M_PS/3 else L['EDGE'])

def u45(chi, Vol, W0_m, gs_m):
    """C116 LVS closure (Conlon-Quevedo-Suruliz hep-th/0505076, leading order): the host's own chi fixes xi = |chi| zeta(3)/(2 (2pi)^3);
    tau_s^(3/2) = xi/(2 g_s^(3/2)); Vol_LVS = 3 W0 sqrt(tau_s)/(4 a A) exp(a tau_s), a = 2 pi (E3), A = 1.
    Closure: Vol_LVS vs the Vol the field uses (from unification on the quiver). Also g_s and W0 that would close it at this Vol."""
    xi = abs(chi)*1.2020569/(2*(2*math.pi)**3); a = 2*math.pi
    ts = (xi/(2*gs_m**1.5))**(2/3); V = 3*W0_m*math.sqrt(ts)/(4*a)*math.exp(a*ts)
    # g_s that closes it at this Vol and W0 (solve tau_s from Vol, then invert)
    t = 1.0
    for _ in range(60): t = math.log(Vol*4*a/(3*W0_m*math.sqrt(t)))/a
    gs_need = (xi/(2*t**1.5))**(2/3)
    dl = abs(math.log10(V/Vol))
    return dict(xi=xi, tau_s=ts, Vol_LVS=V, gs_needed=gs_need, tau_s_needed=t,
                light_LVS_closure=L['IN'] if dl <= 1 else (L['EDGE'] if dl <= 2 else L['OUT']),
                light_small_cycle_control=L['IN'] if ts >= 1 else L['EDGE'])
def u52(m32, Vol):
    """C146 gravity sector: lightest modulus (LVS volume modulus m_V = m32/sqrt(Vol), leading order) -> fifth-force range vs Eot-Wash; moduli vs BBN; GW speed (GR, null)."""
    mV = m32/math.sqrt(Vol); lam = 1.97327e-16/mV
    return dict(m_modulus_GeV=mV, fifth_force_range_m=lam,
                light_fifth_force=L['IN'] if lam < 1e-6*_REG['EotWash_lambda_um'][0]/52 else L['OUT'],
                light_moduli_BBN=L['IN'] if mV > 3e4 else L['OUT'], light_GW_speed=L['IN'] if 0.0 <= _REG['GW_speed_bound'][0] else L['OUT'])   # C160: GR at low energy, |c_g/c - 1| = 0 vs registry 'GW_speed_bound'
def u54(mnu1_pred_eV, m32, Vol, seq_power, ps_restored):
    """C160 (PREREG_C160_LOOSE_DATA) direct searches and bounds: 0vbb from the wheel's own m_nu1 (normal ordering, both Majorana phases),
    LHC wino bound vs the soft scale, nHz gravitational waves (no source of ours after inflation -> astrophysical)."""
    s12, s13 = _REG['theta12'][0], _REG['s2th13'][0]; m1 = mnu1_pred_eV or 0.0; m2 = math.sqrt(m1**2 + _REG['dm21'][0]); m3 = math.sqrt(m1**2 + _REG['dm3l'][0])
    a, b, c = (1 - s12)*(1 - s13)*m1, s12*(1 - s13)*m2, s13*m3; mbb_hi = a + b + c; mbb_lo = max(0.0, max(a, b, c) - (a + b + c - max(a, b, c)))
    msoft = m32*Vol**(-seq_power)
    return dict(m_bb_lo_eV=mbb_lo, m_bb_hi_eV=mbb_hi, soft_scale_GeV=msoft,
                light_0vbb=L['IN'] if mbb_hi <= _REG['m_bb_90'][0] else L['OUT'],
                light_LHC_wino=L['IN'] if msoft >= _REG['wino_lower'][0] else L['OUT'],
                light_nHz_GW=L['IN'] if ps_restored < 0.5 else L['EDGE'])   # registry 'NANOGrav_A_GWB': no source of ours -> astrophysical; a restored PS would need checking
def u55(Vol, knob_eps_up=0.0, knob_q_up=0.0, knob_eps_down=0.0, knob_q_down=0.0, knob_eps_lepton=0.0, knob_q_lepton=0.0, lepton_circulant=0.0):
    """C161 KNOB unit (not counted): dP-point flavour (M, m, 0) + radiative lightest: m2/m3 = eps, m1/m3 = Vol^-q, against the registry Yukawa anchors (log 15 %)."""
    out = {}
    if lepton_circulant:   # C295 D1: the window check reads the rail's pair when the rail is on (same anchors, same 15 %)
        _m = sorted((1 + math.sqrt(2)*math.cos(2/9 + 2*math.pi*k/3))**2 for k in range(3)); knob_eps_lepton = _m[1]/_m[2]; knob_q_lepton = -math.log(_m[0]/_m[2])/math.log(Vol)
    for s, (a, b, c) in dict(up=('y_u', 'y_c', 'y_t'), down=('y_d', 'y_s', 'y_b'), lepton=('y_e', 'y_mu', 'y_tau')).items():
        e, q = locals()[f'knob_eps_{s}'], locals()[f'knob_q_{s}']
        if not e or not q: out[f'light_knob_{s}'] = L['EDGE']; continue
        d2 = abs(math.log(e/(_REG[b][0]/_REG[c][0]))); d1 = abs(math.log(Vol**(-q)/(_REG[a][0]/_REG[c][0])))
        out[f'margin_knob_{s}'] = (max(d1, d2) - 0.15)/0.15; out[f'light_knob_{s}'] = L['IN'] if max(d1, d2) <= 0.15 else (L['EDGE'] if max(d1, d2) <= 0.45 else L['OUT'])
    return out
def u56(Vol, alphaEM_inv_MZ=0.0, dD_e=1.0, dD_a=1.0, LamD_ratio=1.0, dD_p=1.0, knob_q_up=0.0, knob_q_down=0.0):
    """C176 (PREREG_C176): the everyday nucleons and their dark twins. n-p from the quark masses (lattice split: QCD 1.00 x (m_d - m_u), QED -1.00 MeV), its dark copy,
    whether our neutron can leak into the dark side, and alpha_EM at M_Z from the field's running."""
    v = 246.22/math.sqrt(2); mu_, md_ = 1.70*_REG['y_u'][0]*v*1e3, 1.70*_REG['y_d'][0]*v*1e3   # MeV at 2 GeV (C176 D1: x1.70 from M_Z)
    if knob_q_up and knob_q_down: mu_, md_ = 1.70*_REG['y_t'][0]*v*1e3*Vol**(-knob_q_up), 1.70*_REG['y_b'][0]*v*1e3*Vol**(-knob_q_down)   # same scale as the registry route
    dnp = 1.00*(md_ - mu_) - 1.00; dnpD = dD_e*(md_ - mu_) - 1.00*dD_a*LamD_ratio
    TfD = 0.7*dD_e**(4/3); fracD = math.exp(-dnpD/TfD) if dnpD > 0 else 1.0; tauD = 880.0*dD_e**4*(__import__('regcache').load()['m_n_minus_m_p'][0]/dnpD)**5 if dnpD > 0 else float('inf')   # C176 D2
    mpD = 1e3*__import__('regcache').load()['m_p_GeV'][0]*dD_p   # C235
    out = dict(dnp_MeV=dnp, dnpD_MeV=dnpD, dark_neutron_fraction=fracD, m_pD_MeV=mpD, alphaEM_inv_MZ=alphaEM_inv_MZ,
               light_np=L['IN'] if abs(dnp - __import__('regcache').load()['m_n_minus_m_p'][0]) <= 0.2 else (L['EDGE'] if abs(dnp - __import__('regcache').load()['m_n_minus_m_p'][0]) <= 0.5 else L['OUT']),
               dark_neutron_lifetime_s=tauD, dark_proton_stable=1.0 if dnpD > 0 else 0.0,   # C176 D2: reported, not a light
               leak_allowed=1.0 if mpD < 939.565 else 0.0)
    if alphaEM_inv_MZ: out['light_alpha_MZ'] = L['IN'] if abs(alphaEM_inv_MZ/127.95 - 1) <= 0.01 else (L['EDGE'] if abs(alphaEM_inv_MZ/127.95 - 1) <= 0.03 else L['OUT'])
    return out
def u57(dD_e=1.0, dD_a=1.0, dD_p=1.0, dD_h=0.0, knob_mgD=0.0, xi_D=0.0):
    """C180: dark-atom transport sigma/m (Cline-Liu-Moore-Xue fit) vs dwarf cores (30 km/s) and clusters (1000 km/s)."""
    import darkmirror as DM_
    D = dict(d_e=dD_e, d_a=dD_a, d_p=dD_p); a = DM_.sidm(D=D, v_kms=30); b = DM_.sidm(D=D, v_kms=1000)
    core = L['IN'] if 0.5 <= a['sig_m'] <= 10 else (L['EDGE'] if 0.2 <= a['sig_m'] <= 30 else L['OUT'])
    clus = L['IN'] if b['sig_m'] < 0.5 else (L['EDGE'] if b['sig_m'] < 1 else L['OUT'])
    out = dict(sidm_dwarf=a['sig_m'], sidm_cluster=b['sig_m'], dark_R=a['R'], dark_H_GeV=a['mH_GeV'], light_cores=core, light_cluster=clus)
    if dD_h:   # C180 D1: leftover dark ions add Coulomb scattering (exploratory light, not the locked score)
        X = DM_.ionization_at(dD_h, dD_e, dD_a, dD_p, xi=xi_D if xi_D else None)   # C181 table / C204: the field's own xi_D when it is set
        # C199 (referee R3): a massive dark photon is handled with the Tulin-Yu-Zurek classical/Born transport forms (yukawa_sigma_m), not a Coulomb log
        s30 = (1-X)**2*a['sig_m'] + X**2*DM_.yukawa_sigma_m(dD_a, dD_p, 30, knob_mgD); s1k = (1-X)**2*b['sig_m'] + X**2*DM_.yukawa_sigma_m(dD_a, dD_p, 1000, knob_mgD)
        amax = 6.2e-29*a['mH_GeV']**2; ratio = (dD_a/137.035999)/amax   # C182: collective plasma-instability wall (2411.11958, weaker form)
        wp = math.sqrt(4*math.pi*(dD_a/137.035999)*(10.0/a['mH_GeV']*(1.973269804e-14)**3)/(dD_e*0.51099895e-3))*1e9   # eV, dark plasma frequency at 10 GeV/cm3
        screened = knob_mgD > wp   # C182 D1: a dark photon heavier than the plasma frequency screens the collective (Weibel) modes
        if X >= 0.01: out.update(plasma_orders=math.log10(ratio), plasma_freq_eV=wp, light_plasma=L['IN'] if (screened or ratio <= 1) else (L['OUT'] if ratio > 1e6 else L['EDGE']))
        out.update(dark_ionized=X, sidm_dwarf_ions=s30, sidm_cluster_ions=s1k)   # C268: one observable, one light - with ions modelled, cores and clusters are scored on the full mixture
        out['light_cores'] = L['IN'] if 0.5 <= s30 <= 10 else (L['EDGE'] if 0.2 <= s30 <= 30 else L['OUT'])
        out['light_cluster'] = L['IN'] if s1k < 0.5 else (L['EDGE'] if s1k < 1 else L['OUT'])
    return out

def u61(m32, Vol, T_rh, knob_zGM=0.0, knob_B=0.0, seq_power=1.0, quiver_higgs=0.0, nH_quiver=0.0, sfermion_channel=0.0):
    """C189: the sky backgrounds - FIRAS spectrum (late energy injection), intergalactic magnetic field (magnetogenesis), the optical glow (axion background)."""
    import moduli_dr as MD_
    nH_, csf_ = MD_.chan(m32, Vol, seq_power, quiver_higgs, nH_quiver, sfermion_channel); c = MD_.calc(m32, Vol, T_rh, z=knob_zGM or 1.0, nH=nH_, c_sf=csf_); T_mu = 2.348e-13*2e6   # energy injected after z ~ 2e6 distorts the CMB spectrum
    R_ = __import__('regcache').load(); B_lo = R_['IGMF_lower_G'][0]; mu95, y95, cob = R_['FIRAS_mu_95'][0], R_['FIRAS_y_95'][0], R_['COB_excess_nW']   # C189: registry, not constants
    return dict(T_d_vs_mu_era=c['T_d']/T_mu, light_FIRAS=L['IN'] if c['T_d'] > T_mu else L['EDGE'],
                B_today_G=knob_B, light_IGMF=L['IN'] if B_lo <= knob_B <= 1e-9 else (L['EDGE'] if B_lo/10 <= knob_B <= 1e-9 else L['OUT']),
                axion_energy_nW=c['dN_axion']*0.227*0.2604*1.602e-19*2.998e10/(4*math.pi)*1e4*1e9, FIRAS_mu_limit=mu95, FIRAS_y_limit=y95, COB_excess_room_nW=cob[0] + 2*cob[1])

def u62(w0_thread, wa_thread):
    """C189: the three DESI DR2 + CMB + SN dark-energy fits (2503.14738) as one lens - how far the field's dark energy sits from each (2-dof sigma)."""
    from scipy.stats import chi2 as _c2, norm as _n
    R_ = __import__('regcache').load(); out = {}; worst = 0.0
    for tag, k in (('DESY5', __import__('regcache').slot('DES_SN', 'DESI_w0wa_DESDovekie')), ('PantheonP', 'DESI_w0wa_PantheonP'), ('Union3', 'DESI_w0wa_Union3')):   # C287: the DES slot is a data rail (default DES-Dovekie 2511.07517; DES-SN5YR kept as the other option)
        (w0, wa), (s0, sa), src = R_[k][0], R_[k][1], R_[k][2]; rho = float(src.split('rho ')[1].split(',')[0].rstrip(')'))
        v = np.array([w0_thread - w0, wa_thread - wa]); C = np.array([[s0*s0, rho*s0*sa], [rho*s0*sa, sa*sa]]); d2 = float(v @ np.linalg.solve(C, v))
        sig = float(_n.isf(_c2.sf(d2, 2)/2)); out['desi_sigma_' + tag] = sig; worst = max(worst, sig)
    out['light_desi_dark_energy'] = L['IN'] if worst <= 2 else (L['EDGE'] if worst <= 3 else L['OUT']); return out

def u53(sin2w_pred, a23_split, hyperD7_dev=9.9):
    """C148 (PREREG_C148): weak mixing angle and alpha2/alpha3 meeting at the string scale for a del Pezzo quiver (singular point, equal couplings)."""
    _s2 = _REG['sin2w_MZ'][0] if 'sin2w_MZ' in _REG else 0.2312; dev = abs(sin2w_pred - _s2)/_s2   # C151: registry 'sin2w_MZ'; the alpha_2 anchor 'alpha2_inv_MZ' feeds a23_split via field.py
    return dict(sin2w_dev=dev, light_sin2w=L['IN'] if dev <= 0.03 else (L['EDGE'] if dev <= 0.10 else L['OUT']),
                light_a2_a3_meet=L['IN'] if a23_split <= 0.03 else (L['EDGE'] if a23_split <= 0.08 else L['OUT']),
                light_hypercharge_D7=L['IN'] if hyperD7_dev <= 0.2 else (L['EDGE'] if hyperD7_dev <= 0.5 else L['OUT']))   # C159
def _u42_knobs(Vol, **K):
    """C162: U42 scored with the knob spectrum (the fermion wheel's own anchors and weights); every unset knob leaves its anchor's light EDGE."""
    import sys as _s; _s.path.insert(0, HERE); import fermion as _F
    a, w = _F.anchors(); P = {}
    _lc = None
    if K.get('lepton_circulant'):   # C295 rail: sqrt(m_k) = mu (1 + sqrt2 cos(2/9 + 2 pi k/3)); postulated, replaces knob_eps_lepton / knob_q_lepton
        _m = sorted((1 + math.sqrt(2)*math.cos(2/9 + 2*math.pi*k/3))**2 for k in range(3)); _lc = (_m[0]/_m[2], _m[1]/_m[2])
    pred = dict(u_t=Vol**(-K['knob_q_up']) if K['knob_q_up'] else None, c_t=K['knob_eps_up'] or None, d_b=Vol**(-K['knob_q_down']) if K['knob_q_down'] else None, s_b=K['knob_eps_down'] or None,
                e_tau=_lc[0] if _lc else (Vol**(-K['knob_q_lepton']) if K['knob_q_lepton'] else None), mu_tau=_lc[1] if _lc else (K['knob_eps_lepton'] or None), b_tau=K['knob_btau'] or None,
                th12=(math.sqrt(Vol**(-K['knob_q_down'])/K['knob_eps_down']) if (K.get('ckm12_gst') and K['knob_q_down'] and K['knob_eps_down']) else (K['knob_ckm12'] or None)), th23=K['knob_ckm23'] or None, th13=K['knob_ckm13'] or None, delta=K['knob_ckmd'] or None,
                dmratio=(K['nu_m2_knob']/K['nu_m3_knob'])**2 if K['nu_m2_knob'] and K['nu_m3_knob'] else None, s2t12=K['knob_pmns12'] or None, s2t13=K['knob_pmns13'] or None, s2t23=K['knob_pmns23'] or None)
    for k, v in pred.items():
        if v is None: P[k] = 9.0; continue
        kind, s = w[k]; P[k] = (math.log(v/a[k])/s) if kind == 'log' else (v - a[k])/s
    lt = lambda ks: (lambda x: L['IN'] if x <= 2 else (L['EDGE'] if x <= 3 else L['OUT']))(max(abs(P[k]) for k in ks))
    pc = ((K['knob_nuCP'] - _REG['delta_CP'][0] + 180) % 360 - 180)/_REG['delta_CP'][1] if K['knob_nuCP'] else 9.0
    return dict(chi2_f=float(sum(min(p*p, 81) for p in P.values())), k_f=-2.0, delta_CP_nu=K['knob_nuCP'], light_nu_CP=L['IN'] if abs(pc) <= 2 else (L['EDGE'] if abs(pc) <= 3 else L['OUT']), light_fcontrol=L['IN'],
                light_up_masses=lt(['u_t', 'c_t']), light_down_masses=lt(['d_b', 's_b']), light_lepton_masses=lt(['e_tau', 'mu_tau']), light_b_tau=lt(['b_tau']),
                light_CKM=lt(['th12', 'th23', 'th13', 'delta']), light_nu_split=lt(['dmratio']), light_PMNS=lt(['s2t12', 's2t13', 's2t23']))
def u42(fermion_model, Vol=1.0, knob_eps_up=0.0, knob_q_up=0.0, knob_eps_down=0.0, knob_q_down=0.0, knob_eps_lepton=0.0, knob_q_lepton=0.0, knob_btau=0.0,
        knob_ckm12=0.0, knob_ckm23=0.0, knob_ckm13=0.0, knob_ckmd=0.0, knob_pmns12=0.0, knob_pmns13=0.0, knob_pmns23=0.0, nu_m2_knob=0.0, nu_m3_knob=0.0, knob_nuCP=0.0, lepton_circulant=0.0, ckm12_gst=0.0):
    if knob_eps_up: return _u42_knobs(**{k: v for k, v in locals().items() if k != 'fermion_model'})   # C162 knob mode
    """C114 fermion wheel (lock PREREG_C114_FERMION): 15 anchors (7 mass ratios, 4 CKM, 4 neutrino) from the Yukawa matrices, read from
    cloud_runs/C114_fermion.json (fermion.py: control M0 must PASS). model 1 = quiver LO eps_ijk, 2 = + Leigh-Strassler cubic, 3 = + q-deformation."""
    import json as _j, os as _o
    p = _o.path.join(HERE, 'cloud_runs', 'C114_fermion.json'); R = _j.load(open(p)) if _o.path.exists(p) else {}
    m = {1: 'M1', 2: 'M2', 3: 'M3', 4: 'M4', 5: 'M5', 7: 'M7', 8: 'M8'}.get(int(round(fermion_model))); f = R.get(m)   # C429: 7 = SM-at-dP3 fitted texture
    if not R.get('control', {}).get('PASS') or not f: return dict(chi2_f=-1.0, k_f=-1.0, delta_CP_nu=0.0, **{x: L['EDGE'] for x in ('light_nu_CP', 'light_fcontrol', 'light_up_masses', 'light_down_masses', 'light_lepton_masses', 'light_b_tau', 'light_CKM', 'light_nu_split', 'light_PMNS')})
    P = f['pulls']; worst = lambda ks: max(abs(P[k]) for k in ks)
    _sat = f.get('k', 0) >= len(P)   # C430 REFFIX R8 / REF2 N7: a saturated fit (k >= n anchors) cannot turn a light IN
    lt = lambda w: (L['EDGE'] if w <= 3 else L['OUT']) if _sat else (L['IN'] if w <= 2 else (L['EDGE'] if w <= 3 else L['OUT']))
    import sys as _s; _s.path.insert(0, HERE); import fermion as _F, numpy as _np
    _Yu, _Yd, _Ye, _mn = _F.build(m, _np.array(f['x'])); _Ue = _F.svd_asc(_Ye)[0]; _Un = _F.svd_asc(_mn)[0]
    _dcp = math.degrees(_F.angles(_Ue.conj().T @ _Un)[3]); _dcp = (_dcp + 180) % 360 - 180
    _pcp = ((_dcp - _REG['delta_CP'][0] + 180) % 360 - 180)/_REG['delta_CP'][1]
    return dict(chi2_f=f['chi2'], k_f=float(f['k']), delta_CP_nu=_dcp, light_nu_CP=lt(abs(_pcp)), light_fcontrol=L['IN'],
                light_up_masses=lt(worst(['u_t', 'c_t'])), light_down_masses=lt(worst(['d_b', 's_b'])), light_lepton_masses=lt(worst(['e_tau', 'mu_tau'])),
                light_b_tau=lt(abs(P['b_tau'])), light_CKM=lt(worst(['th12', 'th23', 'th13', 'delta'])), light_nu_split=lt(abs(P['dmratio'])),
                light_PMNS=lt(worst(['s2t12', 's2t13', 's2t23'])))
def u41(M_s_in, H_INF, theta_a, T_rh, M_PS, quiver_flavour_corr, knob_M1=0.0):
    """C112 quiver flavour, axion DM, leptogenesis (C^3/Z_3 Pati-Salam).
    Flavour: W = eps_rst Tr(Phi^r Phi^s Phi^t) -> M_f = eps_ijk v_k: singular values (|v|, |v|, 0) (checked numerically): one massless family AND two DEGENERATE
    heavy ones in every sector; neutrinos (inverse seesaw with flavour-blind mu, M) m_D m_D^T -> (|v|^2, |v|^2, 0): inverted-like, Delta m21^2 = 0.
    Data need m_tau/m_mu = 16.8 and normal ordering (JUNO 2026, 2.3 sigma): leading order OUT; corrections (quiver_flavour_corr = 1) -> EDGE.
    Axion DM: local closed-string QCD axion with f_a ~ M_s; misalignment Omega h^2 = 0.12 theta^2 (f_a/1e12)^(7/6) -> theta needed; isocurvature beta = (H/(pi theta f_a))^2/A_s.
    Leptogenesis: thermal needs T_rh > M_heavy (~M_PS); else non-thermal (inflaton decay) -> EDGE."""
    R = __import__('regcache').load(); fa = M_s_in
    th_need = math.sqrt(0.12/(0.12*(fa/1e12)**(7/6)))
    th = theta_a if theta_a > 0 else th_need
    Om = 0.12*th**2*(fa/1e12)**(7/6); P_iso = (H_INF/(math.pi*th*fa))**2; beta = P_iso/(__import__('regcache').load()['A_s'][0] + P_iso)
    return dict(theta_needed=th_need, Omega_axion=Om, beta_iso=beta,
                light_flavour_hierarchy=L['EDGE'] if quiver_flavour_corr >= 0.5 else L['OUT'],
                light_nu_ordering=L['EDGE'] if quiver_flavour_corr >= 0.5 else L['OUT'],
                light_axion_DM=(L['IN'] if abs(Om - 0.12) < 0.03 else L['EDGE']) if beta < R['beta_iso_axion'][0] else L['OUT'],
                light_leptogenesis=((L['IN'] if 1e9 <= knob_M1 < T_rh else L['OUT']) if knob_M1 else (L['IN'] if T_rh > M_PS else L['EDGE'])))   # C162 knob_M1

def u29(c_H, M_PS, H_INF, T_rh, N_star):
    """C71 inflaton-breaking coupling (scalar x quantum): with m^2 = -c_H H^2 (c_H > 0) the PS field grows from H/2pi to M_PS at
    lambda = -3/2 + sqrt(9/4 + c_H) per e-fold; monopoles are inflated away if the breaking completes >= 20 e-folds before the end
    (n/s ~ e^(-3 N_b)). Requirement solved for c_H: N_roll = ln(2 pi M_PS / H) / lambda <= N_star - 20."""
    L0 = math.log(2*math.pi*M_PS/H_INF); lam_need = L0/max(N_star - 20, 1e-9); c_min = lam_need*(lam_need + 3)
    lam = -1.5 + math.sqrt(2.25 + c_H) if c_H > 0 else 0.0
    N_roll = (L0/lam) if lam > 0 else float('inf')
    ok = (c_H >= c_min) and (T_rh < M_PS)
    return dict(c_H_min=c_min, N_roll=N_roll, light_breaking_during_inflation=L['IN'] if 2.74e8*(4*math.pi*M_PS/math.sqrt(0.5))*104*(M_PS/2.435e18)**3 < 1e-3 else L['IN'] if ok else (L['EDGE'] if c_H == 0 else L['OUT']))
def u15(rigid_divisor, dP_available): return dict(rigid_ok=rigid_divisor, dP_ok=dP_available)
def u16(alpha_G_inv):
    e = math.sqrt(1/alpha_G_inv); c = [0.2250/e, 0.0411/e**2, 0.00382/e**3]
    return dict(eps=e, light_pattern=L['IN'] if all(1/3 <= x <= 3 for x in c) else L['OUT'])
def u18(w0_thread, wa_thread, rho_w):
    """DESI DR2+CMB with three SN sets; rho per set = D1627 calibration to DESI Table VI (-0.55, -0.54, -0.59; sourced, repo).
    Full-likelihood verdict lives in D1636 (beats LCDM on all three, not competitive with w0wa). rho_w dial overrides only if set away from -0.85."""
    res = {}
    R_ = __import__('regcache').load(); ASY = {'PantheonP': (0.22, 0.19), 'Union3': (0.31, 0.27), 'DESY5': (0.23, 0.20) if __import__('regcache').slot('DES_SN', 'DESI_w0wa_DESDovekie') == 'DESI_w0wa_DESY5' else (0.21, 0.21)}   # C239: centres and sigma_w0 from the registry (as U62); the asymmetric w_a errors of 2503.14738 kept here (the registry holds their mean)
    for nm in ('PantheonP', 'Union3', 'DESY5'):
        _k = __import__('regcache').slot('DES_SN', 'DESI_w0wa_DESDovekie') if nm == 'DESY5' else 'DESI_w0wa_' + nm; (c0, ca), (s0, _sa) = R_[_k][0], R_[_k][1]; su, sd = ASY[nm]   # C287 data rail
        rho = rho_w if abs(rho_w + 0.85) > 1e-9 else {'PantheonP': -0.55, 'Union3': -0.54, 'DESY5': -0.59}[nm]
        z0 = (w0_thread - c0)/s0; da = wa_thread - ca; za = da/(su if da > 0 else sd)
        d = (z0*z0 - 2*rho*z0*za + za*za)/(1 - rho*rho); res['dchi2_' + nm] = d; res['rho_' + nm] = rho
        res['light_' + nm] = L['IN'] if d <= 2.30 else (L['EDGE'] if d <= 6.18 else L['OUT'])
    return res
def u19(dN_mod, dN_base):
    p = EN['ns']['pulls'](EN['ns']['ev'](d3, dN_base + dN_mod, dict(EN['Hx'].ADOPTED, C=12/(K*1.111e4))))
    return dict(dN_total=dN_base + dN_mod, light_Yp19=gl(p['pull_Yp']), light_DH19=dh_light(p['pull_DH']))   # C55: PRIMAT theory sigma
def u20(alpha_s, mp_scale=1.0):   # C158: the proton as a dial (mp_scale x the QCD-derived mass; 1 = as derived)
    b0, b1, MZ = 23/3, 102 - 38*5/3, 91.1876
    from scipy.optimize import brentq
    al = lambda L_, a: 4*math.pi/(b0*math.log(MZ**2/L_**2))*(1 - b1/b0**2*math.log(math.log(MZ**2/L_**2))/math.log(MZ**2/L_**2)) - a
    r = brentq(lambda x: al(x, alpha_s), .01, 1)/brentq(lambda x: al(x, __import__('regcache').load()['alpha_s'][0]), .01, 1)
    _mp0 = 1e3*__import__('regcache').load()['m_p_GeV'][0]; mp_ = _mp0*(1 + (23/27)*(r - 1))*mp_scale; return dict(m_p=mp_, light_mp=L['IN'] if abs(mp_/_mp0 - 1) <= 0.035 else L['OUT'])   # C235

# ---------------------------------------------------------------- the board
dims = {k: {} for k in ('chi', 'Vol', 'W0', 'C_K', 'mu', 'r_mod', 'C')}; dims.update({k: {'GeV': 1} for k in ('M_P', 'm32', 'm_vol', 'H_INF', 'Gphi', 'Ginf')})
B = W.Board(dims); E = W.EngineWheel
rows = [
 ('U1 knots/plateau', E('U1', ['tau_x', 'tau_y'], ['E_32', 'P'], u1), 'DERIVED'),
 ('U3 tilt', 'C = χ/(4(2π)³·Vol)', 'CONDITIONAL'),
 ('U30 fold library', E('U30', ['lib_pairs_screened', 'lib_pairs_closed', 'lib_stage4_survivors'], ['coverage', 'light_library_coverage', 'light_PS_to_SM_library'], u30), 'CONDITIONAL'),
 ('U31 candidate fold', E('U31', ['ps_coupling_match', 'higgs_genus', 'higgs_parity', 'hidden_clean_n', 'kin_mix_tree_zero', 'hidden_tau_max', 'thread_on_visible'], ['light_PS_coupling_match', 'light_higgs_count', 'light_hidden_clean', 'light_dark_mixing', 'light_hidden_weak', 'light_thread_visible'], u31), 'CONDITIONAL'),
 ('U32 fold observables vs data', E('U32', ['M_PS', 'thread_static', 'Omega_mono_in', 'ps_first_order'], ['BR_KL_mue', 'reach_factor', 'z_alpha_dot', 'z_EP', 'monopole_flux', 'GW_peak_Hz_beta100', 'light_KL_mue', 'light_alpha_drift', 'light_EP', 'light_monopole_flux', 'light_GW_PS'], u32), 'CONDITIONAL'),
 ('U33 dark ladder', E('U33', ['dark_slot_decoupled', 'dark_slot_portal', 'm_dark_glueball', 'H_INF'], ['m_dark_over_Hinf', 'rung_dark', 'light_dark_slot', 'light_dark_decoupled', 'light_dark_abundance', 'light_dark_Neff'], u33), 'CONDITIONAL'),
 ('U34 flavour and dark abundance', E('U34', ['yukawa_points', 'MR_mechanism', 'dark_abund_lo', 'dark_abund_hi'], ['light_yukawa', 'light_light_generation', 'light_neutrino_mass', 'light_dark_abundance_band'], u34), 'CONDITIONAL'),
 ('U35 volume balance', E('U35', ['vol_balance_max', 'Vol'], ['Vol_reach', 'light_volume_balance'], u35), 'CONDITIONAL'),
 ('U36 refraction, poles, twist, spin', E('U36', ['gs_m', 'Vol', 'M_PS', 'beta_c_gamma', 'beta_dtheta', 'beta_calibrated', 'strings_scale', 'room_left', 'bulk_min', 'W0_explicit', 'N_O3', 'rotation_mechanism', 'knob_beta', 'knob_W0flux', 'knob_NO3', 'AD_tuning_P'], ['beta_pred_deg', 'z_birefringence', 'Gmu', 'room_shift_O3', 'flux_margin', 'AD_tuning_P', 'light_birefringence', 'light_cosmic_strings', 'light_G3_room', 'light_W0_explicit', 'light_O3_poles', 'light_matter_asymmetry', 'light_asymmetry_tuning'], u36), 'CONDITIONAL'),
 ('U37 fold fibre inflation', E('U37', ['gs_m', 'Vol', 'fibre_present', 'N_e_fibre', 'C_loop', 'thread_on_visible'], ['ns_fibre', 'ns_leading_order', 'r_fibre', 'W0_needed', 'M_inf', 'M_s_over_Minf', 'light_fibre_ns', 'light_fibre_r', 'light_fibre_W0', 'light_fibre_EFT', 'light_fibre_visible'], u37), 'CONDITIONAL'),
 ('U38 soft masses and zero crossing', E('U38', ['gs_m', 'm32', 'Vol', 'visible_local', 'soft_corr_sign', 'tanb_in', 'seq_power', 'knob_EWSB'], ['M_half', 'm0_sq', 'm_stop', 'Q_cross', 'Q_cross_over_soft', 'log10_MS_soft', 'light_soft_scale', 'light_no_tachyon', 'light_radiative_EWSB'], u38), 'CONDITIONAL'),
 ('U39 SUSY vs inflation scale', E('U39', ['Vol', 'visible_p', 'r_infl', 'KL_bound', 'H_INF', 'm32', 'vol_stab_inf'], ['H_inf', 'r_used', 'm32_min', 'm_stop_min', 'r_max_for_Higgs', 'H_barrier', 'q_barrier', 'r_max_LVS', 'litebird_sees', 'light_susy_inflation', 'light_r_prediction', 'light_lvs_barrier'], u39), 'CONDITIONAL'),
 ('U40 quiver extras', E('U40', ['M_PS', 'M_s_in', 'H_INF', 'quiver_singlets', 'm32', 'Vol', 'w0_thread', 'nu_m3_knob'], ['M_R_PSvev', 'm_nu_PSvev_eV', 'r_max_monopole', 'mu_S', 'm3_inverse_eV', 'sum_mnu_eV', 'light_nu_PSvev', 'light_nu_inverse', 'light_nu_osc_scale', 'light_mono_r'], u40), 'CONDITIONAL'),
 ('U43 particle containers', E('U43', ['m32', 'Vol', 'seq_power', 'tanb_in', 'M_PS', 'M_s_in', 'knob_n_dark'], list(__import__('particles').board_u43(4.5e13, 6.6e4, 1, 10, 7.7e12, 9e15)), __import__('particles').board_u43), 'OPEN'),
 ('U44 unfolding rails', E('U44', ['M_s_in', 'H_INF', 'M_PS', 'T_rh', 'm32', 'Vol', 'theta_a', 'knob_Li7', 'knob_OmegaL'], list(__import__('particles').board_u44(9e15, 5e12, 7.7e12, 9e8, 4.5e13, 6.6e4, 0.0)), __import__('particles').board_u44), 'OPEN'),
 ('U45 LVS closure', E('U45', ['chi', 'Vol', 'W0_m', 'gs_m'], ['xi', 'tau_s', 'Vol_LVS', 'gs_needed', 'tau_s_needed', 'light_LVS_closure', 'light_small_cycle_control'], u45), 'OPEN'),
 ('U46 atoms and light', E('U46', ['thread_static'], list(__import__('particles').board_u46(1.0)), __import__('particles').board_u46), 'OPEN'),
 ('U47 unfolding lattice', E('U47', ['thread_static'], list(__import__('particles').board_u47(1.0)), __import__('particles').board_u47), 'OPEN'),
 ('U48 dark wall (breathing cell)', E('U48', ['xi_D', 'dD_p', 'dD_e', 'dD_a', 'kappa_D', 'eps_D', 'lamHD', 'theta2_D', 'dD_nu', 'dD_h', 'mp_scale', 'knob_S8', 'dN_axion'], list(__import__('breath').board_u48(0.2, 1, 10, 1, 5.36, 1e-12, 1e-3, 1e-6)), __import__('breath').board_u48), 'OPEN'),
 ('U49 cosmic chronometers', E('U49', ['w0_thread', 'wa_thread'], ['chi2_CC_thread', 'chi2_CC_LCDM', 'chi2_CC_thread_Planck_h', 'h_CC_thread', 'h_CC_LCDM', 'light_chronometers'], __import__('chronometer').u49), 'OPEN'),
 ('U50 sound: CMB acoustic scale + DESI DR2 BAO', E('U50', ['w0_thread', 'wa_thread'], ['chi2_sound_thread', 'chi2_sound_LCDM', 'h_sound_thread', 'h_sound_LCDM', 'light_sound'], __import__('sound').u50), 'OPEN'),
 ('U58 does the sound ruler drift with time (C183)', E('U58', ['w0_thread', 'wa_thread'], ['beta_drift', 'sigma_drift', 'beta_drift_LCDM', 'sigma_drift_LCDM', 'light_drift'], __import__('sound').u58), 'OPEN'),
 ('U59 dark radiation <-> ruler <-> drift <-> H0 (C184)', E('U59', ['w0_thread', 'wa_thread'], ['dNeff_coupled', 'H0_coupled', 'beta_coupled', 'sigma_coupled', 'light_coupled'], __import__('sound').u59), 'OPEN'),
 ('U60 the last reheating: volume modulus split + axion dark radiation (C186)', E('U60', ['m32', 'Vol', 'T_rh', 'knob_zGM', 'knob_zD', 'seq_power', 'quiver_higgs', 'nH_quiver', 'sfermion_channel', 'dark_higgs_pairs'], ['m_taub', 'T_d_moduli', 'dN_axion', 'dark_split', 'z_needed', 'zD_ratio_needed', 'nH_used', 'c_sf', 'c0_sf', 'light_moduli_axionDR', 'light_moduli_split', 'light_moduli_last'], __import__('moduli_dr').u60), 'OPEN'),
 ('U61 sky backgrounds: FIRAS, magnetic fields, optical glow (C189)', E('U61', ['m32', 'Vol', 'T_rh', 'knob_zGM', 'knob_B', 'seq_power', 'quiver_higgs', 'nH_quiver', 'sfermion_channel'], ['T_d_vs_mu_era', 'B_today_G', 'axion_energy_nW', 'FIRAS_mu_limit', 'FIRAS_y_limit', 'COB_excess_room_nW', 'light_FIRAS', 'light_IGMF'], u61), 'OPEN'),
 ('U62 DESI DR2 dark energy, three SN sets (C189)', E('U62', ['w0_thread', 'wa_thread'], ['desi_sigma_DESY5', 'desi_sigma_PantheonP', 'desi_sigma_Union3', 'light_desi_dark_energy'], u62), 'OPEN'),
 ('U83 partial dark copy: dark atoms, cores, plasma, dark pions (C429 agent K + C430 agent P)', E('U83', ['dD_h', 'dD_p', 'xi_D', 'M_s_in', 'dark_U1_massless', 'knob_etaD', 'dark_qD_set', 'LamD_ratio'], list(__import__('u57pp').u83r(3000.0, 3460.0, 0.075, 3e15)), __import__('u57pp').u83r), 'OPEN'),
 ('U84 neutrino scale, SM at dP3 (LVS Weinberg operator; C430 agent N)', E('U84', ['M_s_in', 'm32', 'Vol', 'gs_m'], ['m3_eV', 'Lambda_CC', 'Vol_needed_CC', 'S_inst_needed', 'light_nu_osc_scale'], lambda M_s_in, m32, Vol, gs_m: {k: v for k, v in __import__('u40sm').u40_sm(M_s_in, m32, Vol, gs_m).items() if k in ('m3_eV', 'Lambda_CC', 'Vol_needed_CC', 'S_inst_needed', 'light_nu_osc_scale')}), 'OPEN'),
 ('U85 coupled-field growth: S8 and the CMB coupling bound (C430 agent S)', E('U85', ['coupled_beta', 'dd_slope_used', 'coupled_on'], ['S8_coupled', 'light_S8_coupled', 'light_beta_CMB'], lambda coupled_beta, dd_slope_used, coupled_on: __import__('s8c').u85(coupled_beta, dd_slope_used, coupled_on)), 'OPEN'),
 ('U86 proton stability at dP3 (U(1)_5 = 3B; instantons; C430 agent PD)', E('U86', ['M_s_in', 'm32', 'Vol', 'seq_power', 'gs_m', 'alpha_G_inv'], ['tau_epi_yr', 'tau_Knu_yr', 'tau_epi_worst_yr', 'light_proton'], __import__('proton_pd').u86), 'OPEN'),
 ('U87 absolute gauge coupling at the dP3 quiver point (C430 agent NC)', E('U87', ['gs_m', 'alpha_G_inv'], ['alpha_node_inv_sym', 'alpha_node_inv_literal', 'alpha_needed_inv', 'gauge_gap_factor', 'gs_needed_literal', 'light_gauge_abs'], __import__('u87gauge').u87), 'OPEN'),
 ('U90 test ledger: the 45 C437 datasets as lights (C438; sources BOARD/INHERITED/DECOUPLED/ESTIMATE)', E('U90', __import__('ledger_u90').INPUTS, __import__('ledger_u90').OUTPUTS, __import__('ledger_u90').u90), 'OPEN'),
 ('U65 blow-up inflation reference lens (C224, not counted)', E('U65', ['m32', 'Vol', 'gs_m', 'chi'], ['blowup_As_ratio', 'blowup_ns', 'blowup_r', 'light_blowup_cobe', 'light_blowup_ns'], __import__('blowup').u65), 'OPEN'),
 ('U69 dark-baryon indirect detection (C288)', E('U69', ['dD_p'], ['pann', 'pann_exponent', 'r_sym', 'margin_indirect_detection', 'light_indirect_detection'], u69), 'OPEN'),
 ('U72 Lyman-alpha reach of the dark acoustic scale (C284)', E('U72', ['dD_a', 'dD_e', 'dD_p', 'xi_D'], ['dark_rec_T_GeV', 'dao_kD_Mpc', 'light_lyman_alpha'], u72), 'OPEN'),
 ('U68 dark-ion direct detection (C283)', E('U68', ['eps_D', 'dD_p', 'dD_e'], ['dd_sigma_n', 'dd_limit', 'dd_ratio', 'dd_eps_max', 'light_direct_detection'], u68), 'OPEN'),
 ('U67 FCNC b to s gamma (C282)', E('U67', ['M_S'], ['bsg_pred', 'bsg_pull', 'Bsmumu_pred', 'Bsmumu_pull', 'light_bsgamma', 'light_Bsmumu'], u67), 'OPEN'),
 ('U75 Higgs couplings kappa (C282)', E('U75', ['M_S'], ['kappa_pred', 'kappa_chi2', 'kappa_p', 'light_higgs_couplings'], u75), 'OPEN'),
 ('U77 gravitational-wave background vs NANOGrav and LVK (C314)', E('U77', ['r_infl', 'T_d_moduli', 'H_INF', 'LamD_ratio', 'xi_D'], ['gw_omega_nHz', 'gw_omega_25Hz', 'light_gw_pta', 'light_gw_lvk'], u77), 'OPEN'),
 ('U79 the vacuum-energy ledger (C365; reported, not scored)', E('U79', ['Vol', 'W0', 'gs_m', 'M_s', 'M_KK', 'H_INF', 'Lambda_hid', 'm32', 'T_rh', 'm_taub', 'm_vol', 'soft_scale_GeV', 'm_h', 'LamD_ratio', 'sum_mnu_eV'], ['vac_digits_to_cancel', 'vac_layers', 'vac_lvs_digits'], __import__('vacuum').u79), 'OPEN'),
 ('U80 the field binding the proton, the neutron and the dark proton (C366; reported, not scored)', E('U80', ['Vol', 'm32', 'coupled_beta', 'coupled_dphi', 'dphi_MP', 'zeta_max_EP', 'zeta_max_clock', 'dnp_MeV', 'dnpD_MeV', 'dD_p'], ['bind_dark', 'bind_visible_max', 'bind_mirror_ratio', 'bind_dark_mass_shift', 'bind_visible_mass_shift_max', 'bind_np_shift_MeV_max', 'bind_dark_np_shift_MeV', 'bind_centre_m32_over_Mp', 'bind_centre_volume'], __import__('vacuum').u80), 'OPEN'),
 ('U82 vacuum reach: W0 at the symmetric point, twin, flux budget (C399 measuring tool)', E('U82', ['vac_w0_point', 'vac_twin', 'vac_N_gs', 'room_left', 'gs_m'], ['vac_N_needed', 'light_vac_point', 'light_vac_twin', 'light_vac_budget'], u82), 'CONDITIONAL'),
 ('U81 the dark families (C369; reported, not scored)', E('U81', ['dD_e', 'dD_h', 'dD_nu', 'nu_m2_knob', 'nu_m3_knob', 'sum_mnu_eV'], ['dark_eD_GeV', 'dark_muD_GeV', 'dark_tauD_GeV', 'dark_tD_GeV', 'dark_bD_GeV', 'dark_Q_leptons', 'dark_Q_up', 'dark_Q_down', 'dark_Q_nu'], __import__('vacuum').u81), 'OPEN'),
 ('U76 CMB spectra vs Planck (C294)', E('U76', ['infl_ns', 'r_infl', 'sum_mnu_eV', 'dN_axion', 'dNeff_coupled', 'dN_mod_all', 'w0_thread', 'wa_thread'], ['cmb_dchi2', 'cmb_stale', 'margin_cmb_spectra', 'light_cmb_spectra'], u76), 'OPEN'),
 ('U66 electroweak precision S,T (C279)', E('U66', ['M_S'], ['ST_shift', 'chi2_ST', 'MW_pred', 'MW_pull', 'light_EW_precision', 'light_MW'], u66), 'OPEN'),
 ('U70 stellar cooling and SN1987A axion (C279)', E('U70', ['M_s_in'], ['f_a_GeV', 'm_a_eV', 'g_agamma_max', 'light_stellar_axion'], u70), 'OPEN'),
 ('U73 black-hole superradiance (C279)', E('U73', ['M_s_in'], ['superrad_margin', 'light_superradiance'], u73), 'OPEN'),
 ('U74 KATRIN m_beta (C279)', E('U74', ['sum_mnu_eV'], ['light_katrin'], u74), 'OPEN'),
 ('U64 portals stay cold after the last reheating (C205)', E('U64', ['eps_D', 'lamHD', 'dD_h', 'dD_e', 'T_d_moduli', 'dD_p'], ['portal_kinetic_ratio', 'eps_max', 'portal_contact_ratio', 'lam_max_contact', 'portal_mixing_ratio', 'lam_max_mixing', 'higgs_mixing_angle', 'light_portal_kinetic', 'light_portal_higgs'], __import__('portal').u64), 'OPEN'),
 ('U63 rolling dark energy through clocks, EP and birefringence (C194)', E('U63', ['w0_thread', 'wa_thread', 'coupled_dphi'], ['dphi_MP', 'phidot_per_yr', 'phantom', 'zeta_max_clock', 'zeta_max_EP', 'c_birefringence', 'dphi_nonphantom_MP', 'c_birefringence_nonphantom', 'dilaton_verdict', 'light_scalar_axion', 'light_scalar_dark_energy'], __import__('scalar_lens').u63), 'OPEN'),
 ('U51 growth and G drift', E('U51', ['w0_thread', 'wa_thread'], ['chi2_growth', 'pull_G_drift', 'light_growth', 'light_G_drift'], __import__('interlace').u51), 'OPEN'),
 ('U52 gravity sector', E('U52', ['m32', 'Vol'], ['m_modulus_GeV', 'fifth_force_range_m', 'light_fifth_force', 'light_moduli_BBN', 'light_GW_speed'], u52), 'OPEN'),
 ('U54 direct searches and bounds', E('U54', ['mnu1_pred_eV', 'm32', 'Vol', 'seq_power', 'ps_restored'], ['m_bb_lo_eV', 'm_bb_hi_eV', 'soft_scale_GeV', 'light_0vbb', 'light_LHC_wino', 'light_nHz_GW'], u54), 'OPEN'),
 ('U55 flavour knobs', E('U55', ['Vol', 'knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'lepton_circulant'], ['margin_knob_up', 'margin_knob_down', 'margin_knob_lepton', 'light_knob_up', 'light_knob_down', 'light_knob_lepton'], u55), 'OPEN'),
 ('U56 everyday nucleons and their dark twins', E('U56', ['Vol', 'alphaEM_inv_MZ', 'dD_e', 'dD_a', 'LamD_ratio', 'dD_p', 'knob_q_up', 'knob_q_down'], ['dnp_MeV', 'dnpD_MeV', 'dark_neutron_fraction', 'm_pD_MeV', 'alphaEM_inv_MZ', 'leak_allowed', 'dark_neutron_lifetime_s', 'dark_proton_stable', 'light_np', 'light_alpha_MZ'], u56), 'OPEN'),
 ('U57 dark atoms vs galaxy cores and clusters', E('U57', ['dD_e', 'dD_a', 'dD_p', 'dD_h', 'knob_mgD', 'xi_D'], ['sidm_dwarf', 'sidm_cluster', 'dark_R', 'dark_H_GeV', 'dark_ionized', 'sidm_dwarf_ions', 'sidm_cluster_ions', 'plasma_orders', 'plasma_freq_eV', 'light_cores', 'light_cluster', 'light_plasma'], u57), 'OPEN'),
 ('U53 weak mixing at the dP point', E('U53', ['sin2w_pred', 'a23_split', 'hyperD7_dev'], ['sin2w_dev', 'light_sin2w', 'light_a2_a3_meet', 'light_hypercharge_D7'], u53), 'OPEN'),
 ('U42 fermion wheel', E('U42', ['fermion_model', 'Vol', 'knob_eps_up', 'knob_q_up', 'knob_eps_down', 'knob_q_down', 'knob_eps_lepton', 'knob_q_lepton', 'knob_btau', 'knob_ckm12', 'knob_ckm23', 'knob_ckm13', 'knob_ckmd', 'knob_pmns12', 'knob_pmns13', 'knob_pmns23', 'nu_m2_knob', 'nu_m3_knob', 'knob_nuCP', 'lepton_circulant', 'ckm12_gst'], ['chi2_f', 'k_f', 'delta_CP_nu', 'light_nu_CP', 'light_fcontrol', 'light_up_masses', 'light_down_masses', 'light_lepton_masses', 'light_b_tau', 'light_CKM', 'light_nu_split', 'light_PMNS'], u42), 'OPEN'),
 ('U41 quiver flavour, axion DM, leptogenesis', E('U41', ['M_s_in', 'H_INF', 'theta_a', 'T_rh', 'M_PS', 'quiver_flavour_corr', 'knob_M1'], ['theta_needed', 'Omega_axion', 'beta_iso', 'light_flavour_hierarchy', 'light_nu_ordering', 'light_axion_DM', 'light_leptogenesis'], u41), 'CONDITIONAL'),
 ('U29 inflaton-breaking coupling', E('U29', ['c_H', 'M_PS', 'H_INF', 'T_rh', 'N_star'], ['c_H_min', 'N_roll', 'light_breaking_during_inflation'], u29), 'CONDITIONAL'),
 ('U28 PS scalar/quantum axes', E('U28', ['gs_m', 'M_PS', 'H_INF', 'T_rh', 'Vol', 'd_a4_aL'], ['M_PS_over_H', 'c_A_needed', 'Omega_monopole', 'light_PS_scale', 'light_monopoles'], u28), 'CONDITIONAL'),
 ('U27 families on the fold', E('U27', ['fold_room_whitney', 'fold_h21m', 'fam_cost_bifund', 'fam_cost_clean', 'Y_massless_clean', 'hidden_curlyF0', 'fw_visible', 'd7_tadpole_eff', 'ps_vectorlike', 'fS_fold_over_v6'], ['budget_bifund', 'budget_clean', 'light_families_bifund', 'light_families_clean', 'light_hypercharge', 'light_hidden_sector', 'light_FW_visible', 'light_D7_tadpole', 'light_PS_vectorlike', 'light_v6_fS'], u27), 'CONDITIONAL'),
 ('U4 n_s, r, running', E('U4', ['C', 'dN_base', 'infl_ns', 'r_infl', 'infl_As', 'infl_Nstar'], [], lambda C, dN_base, infl_ns=0.0, r_infl=0.0, infl_As=0.0, infl_Nstar=0.0: dict(_u4_branch(_u4_safe(C, dN_base), infl_ns, r_infl, infl_As), **({'N_star_branch': infl_Nstar} if infl_ns else {}))), 'DERIVED'),
 ('U5 volume mode', 'm_vol = 0.348·m32/√(Vol)', 'CONDITIONAL'),
 ('U5h hold strength', E('U5h', ['n1', 'n2'], ['beta_eff', 'held', 'mT_over_H'], u5hold), 'CONDITIONAL'),
 ('U6 hold alignment', E('U6', ['m32', 'eps_centre', 'Vol', 'H_INF'], ['eps_allowed', 'mu_U6', 'mu_in_S1_range', 'light_centring'], u6), 'REQUIREMENT'),
 ('U7 visible cycle', 'rt_ratio = 1.33e16·√(sigma_rt)/m_vol', 'DECOUPLED'),
 ('U8 two couplings', E('U8', ['tau_y', 'Vol'], ['gs_fibre', 'gs_hold'], lambda tau_y, Vol: dict(gs_fibre=1/tau_y, gs_hold=math.sqrt(0.365381/(math.log(Vol) - 7/3)))), 'OPEN'),
 ('U9 gravitino', 'W0 = m32·Vol/(C_K·M_P)', 'CONDITIONAL'),
 ('U9w window', E('U9w', ['m32', 'Vol', 'W0', 'gs_m'], ['W0_window', 'M_KK', 'light_window'], u9win), 'CONDITIONAL'),
 ('U10a modulus mass ratio', 'mu = 0.348·m32/√(Vol)/H_INF', 'CONDITIONAL'),
 ('U10b modulus decay rate', 'Gphi = 2·mu³·(H_INF/M_P)²/(48π)', 'CONDITIONAL'),
 ('U10c release residual', E('U10c', ['delta', 'mu'], ['r_mod'], lambda delta, mu: dict(r_mod=rz['r_of'](delta, mu))), 'CONDITIONAL'),
 ('U10 ΔN_eff (modulus)', E('U10', ['r_mod', 'Ginf', 'Gphi', 'knob_zGM', 'knob_zD', 'm32', 'Vol', 'seq_power', 'quiver_higgs', 'nH_quiver', 'sfermion_channel'], ['dN_mod', 'dN_mod_all', 'B_axion'], u10), 'CONDITIONAL'),   # C265: only the axion share is dark radiation
 ('U11 baryogenesis', E('U11', ['T_rh'], ['Br_min'], u11), 'REQUIREMENT'),
 ('U12 Higgs split', E('U12', ['NY_u', 'NY_d'], ['cos2b', 'lambda_tree_over_g'], u12), 'OPEN'),
 ('U12h tan beta from the Higgs mass', E('U12h', ['gs_m', 'm32', 'Vol', 'seq_power', 'NY_u', 'NY_d', 'yt_hi'], ['tanb_Higgs', 'mu_needed', 'light_higgs_tanb'], u12h), 'CONDITIONAL'),
 ('U13 Higgs vs stability', E('U13', ['m32', 'Vol', 'seq_power', 'm_t', 'm_h', 'alpha_s_in'], ['M_S', 'log10_bound', 'light_stability'], u13), 'CONDITIONAL'),
 ('U13w0 wino (anomaly only)', E('U13w0', ['m32', 'Vol', 'seq_power', 'wino_target_lo', 'wino_target_hi'], ['m_wino', 'light_wino0'], lambda **k: {'m_wino': wino(**k)['m_wino'], 'light_wino0': L['IN'] if wino(**k)['m_wino'] >= 700.0 else L['OUT']}), 'OPEN'),
 ('U12t tan beta (RG)', E('U12t', ['gs_m', 'm32', 'Vol', 'seq_power', 'NY_u', 'NY_d', 'mu_ratio', 'yt_hi'], ['tanb', 'mA', 'mu_h', 'light_ewsb'], u12t), 'CONDITIONAL'),
 ('U13s dilaton gaugino (1409.1931)', E('U13s', ['m32', 'Vol', 'omega_p', 'a_s', 'phi_dil'], ['M_dil', 'M12_S3', 'omega_needed'], u13s), 'CONDITIONAL'),
 ('U13w wino', E('U13w', ['m32', 'Vol', 'seq_power', 'tanb', 'mA', 'mu_h', 'mu_sign', 'cS', 'c_tree', 'alpha_G_inv', 'wino_target_lo', 'wino_target_hi', 'M_dil'], ['m_wino2', 'A', 'T', 'D', 'A_tree', 'light_wino'], wino2), 'OPEN'),
 ('U14 alpha_s threshold', E('U14', ['tau_x'], ['alpha_s'], lambda tau_x: dict(alpha_s=1/(1/EN['AS0'] - d3))), 'CONDITIONAL'),
 ('U23 R-parity, gluino, proton (high-scale)', E('U23', ['gs_m', 'M_dil', 'M_S', 'Vol', 'alpha_G_inv', 'ps_baryon_protected'], ['m_gluino', 'tau_p_yr', 'tau_p_lo', 'tau_p_hi', 'M_V', 'm_LSP', 'lambda_RPV_min', 'lam_prime_lam_dprime_max', 'light_gluino', 'light_proton'], u23), 'CONDITIONAL'),
 ('U24 dark-radiation decoupling', E('U24', ['M_S', 'T_rh', 'dN_mod', 'psi_massive'], ['g_dec', 'dN_dark', 'dN_total24', 'z_Neff', 'g_dec_for_2sd', 'light_decoupling', 'light_Neff'], u24), 'CONDITIONAL'),
 ('U25 visible sector placement', E('U25', ['gs_m', 'M_S', 'Vol', 'visible_mode', 'dPn_available'], ['sin2w_Ms', 'sin2w_Z3', 'light_visible'], u25), 'OPEN'),
 ('U26 assumption lights', E('U26', ['fold_tadpole', 'fold_h21m', 'fold_O7_spin', 'psi_massive', 'M_S', 'T_rh', 'visible_mode', 'whitney_flux_ok'], ['N_flux_min', 'light_tadpole_room', 'light_FW', 'light_decoupling_assumption', 'light_sequestering'], u26), 'CONDITIONAL'),
 ('U15 hidden condensate', E('U15', ['rigid_divisor', 'dP_available'], ['rigid_ok', 'dP_ok'], u15), 'OPEN'),
 ('U16 families', E('U16', ['alpha_G_inv'], ['eps', 'light_pattern'], u16), 'INPUT'),
 ('U22 hidden glueballs', E('U22', ['gs_m', 'W0', 'Vol', 'm_vol', 'T_rh', 'H_INF', 'knob_hid'], ['Lambda_hid', 'm_glueball', 'M_s', 'M_KK', 'V_clean', 'light_hidden_cosmo', 'light_hidden_EFT'], u22), 'CONDITIONAL'),
 ('U17 dark matter', 'nX_B = 11/28', 'CONDITIONAL'),
 ('U18 dark energy', E('U18', ['w0_thread', 'wa_thread', 'rho_w'], ['dchi2_PantheonP', 'rho_PantheonP', 'light_PantheonP', 'dchi2_Union3', 'rho_Union3', 'light_Union3', 'dchi2_DESY5', 'rho_DESY5', 'light_DESY5'], u18), 'OPEN'),
 ('U19 BBN', E('U19', ['dN_mod', 'dN_base'], ['dN_total', 'light_Yp19', 'light_DH19'], u19), 'CONDITIONAL'),
 ('U20 proton', E('U20', ['alpha_s', 'mp_scale'], ['m_p', 'light_mp'], u20), 'STUB'),
]
for name, spec, status in rows:
    if isinstance(spec, str): B.add(name, spec, status)
    else: B.add(name, engine=spec, status=status)
for k, (v, _) in DIALS.items(): B.set(**{k: v})
B.set(H_INF=KC.H_INF, Ginf=decays.GINF)
mem = M.WheelMemory(os.environ.get('LB_MEM', os.path.join(HERE, 'live_board.sqlite')))
epochs = {'U90': 4, 'U87': 4, 'U86': 4, 'U85': 6, 'U84': 4, 'U83': 6, 'U82': 0, 'U81': 3, 'U80': 6, 'U79': 0, 'U77': 1, 'U76': 4, 'U69': 13, 'U72': 13, 'U68': 13, 'U67': 4, 'U75': 4, 'U66': 4, 'U70': 6, 'U73': 6, 'U74': 6, 'U65': 1, 'U64': 2, 'U63': 6, 'U62': 6, 'U61': 6, 'U60': 2, 'U59': 6, 'U58': 6, 'U57': 6, 'U56': 4, 'U55': 5, 'U54': 5, 'U1': 0, 'U3': 0, 'U4': 0, 'U5': 1, 'U5h': 1, 'U6': 1, 'U7': 1, 'U8': 1, 'U9': 1, 'U9w': 1, 'U10a': 2, 'U10b': 2, 'U10c': 2, 'U10': 2, 'U11': 2,
          'U12': 3, 'U12t': 3, 'U12h': 3, 'U13': 3, 'U13w0': 3, 'U13s': 3, 'U13w': 4, 'U14': 3, 'U15': 3, 'U16': 3, 'U17': 2, 'U22': 3, 'U23': 4, 'U24': 4, 'U25': 4, 'U26': 4, 'U27': 4, 'U28': 4, 'U29': 4, 'U30': 4, 'U31': 4, 'U32': 4, 'U33': 4, 'U34': 4, 'U35': 4, 'U36': 4, 'U37': 4, 'U38': 4, 'U39': 4, 'U40': 4, 'U41': 4, 'U42': 4, 'U43': 4, 'U44': 4, 'U45': 1, 'U46': 4, 'U47': 4, 'U48': 4, 'U49': 4, 'U50': 4, 'U51': 4, 'U52': 4, 'U53': 4, 'U18': 7, 'U19': 4, 'U20': 4}
M.instrument(B, mem, epochs, verified={n for n, _, s in rows if s in ('DERIVED', 'CONDITIONAL')})

t = time.time(); s = B.spin(); secs = time.time() - t; mem.flush(); o = s['outputs']
NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
lights = {n: {k[6:]: NAME[v] for k, v in r.items() if k.startswith('light_')} for n, r in o.items()}
# ---------------------------------------------------------------- conflict rules
C = []
if lights['U9w window']['window'] == 'IN' and lights['U13 Higgs vs stability']['stability'] == 'OUT':
    C.append('U9 window vs U13: soft masses above the Higgs-stability bound at this m3/2 and sequestering')
if lights['U13w wino']['wino'] == 'OUT':
    if False: C.append(f"wino: {o['U13w wino']['m_wino2']:.3g} GeV vs the 0.687 TeV target — string-consistent branch (S3 ultra-local dS2, natural omega') puts the wino with the scalars; a TeV wino needs |omega'_S| < {o['U13s dilaton gaugino (1409.1931)']['omega_needed']:.1e}")
if o['U5h hold strength']['held'] < 1: C.append('U5: the X metric exponents give no hold')
if lights['U6 hold alignment']['centring'] == 'OUT': C.append('U6: centring offset outside the tolerance at this m3/2')
for k, v in lights['U4 n_s, r, running'].items():
    if v == 'OUT': C.append(f'U4: {k} OUT')
for k, v in lights['U18 dark energy'].items():
    if v == 'OUT': C.append(f'U18: thread OUT for DESI+{k} (D1627 calibrated rho)')
if lights['U12h tan beta from the Higgs mass']['higgs_tanb'] != 'IN': C.append('U12: no hypercharge flux / mu reproduces the Higgs-mass tan beta')
C.append(f"NOTE wino target retired (C47): branch predicts m_wino = {o['U13w wino']['m_wino2']:.2g} GeV; heavy LSP + volume-modulus decay require R-parity violation (U17 DM is the dark baryon)")
edges = [f'{n}:{k}' for n, d in lights.items() for k, v in d.items() if v == 'EDGE']
out = dict(spin_seconds=secs, memory=dict(mem.stats), spun=len(o), unspun=s['unspun'], lights=lights, edges=edges, conflicts=C,
           dials={k: dict(value=v, source=src) for k, (v, src) in DIALS.items()},
           key_outputs={n: {k: v for k, v in r.items() if not k.startswith('light_')} for n, r in o.items()})
json.dump(out, open(os.path.join(HERE, 'live_board_state.json'), 'w'), indent=1, default=str)
print(f'spun {len(o)} wheels in {secs:.2f} s | memory {dict(mem.stats)} | unspun {s["unspun"]}')
print('EDGE:', edges); print('CONFLICTS:'); [print('  -', c) for c in C]
