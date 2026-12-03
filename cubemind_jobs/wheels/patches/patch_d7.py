"""patch_d7: the 'D3/D7 branes at singularities' construction variant (Cicoli-Krippendorf-Mayrhofer-Quevedo-Valandro 1304.0022).
SU(3) (and the rank-1 nodes) stay on fractional D3s at the dP3 point; SU(2)_L and one hypercharge U(1) are moved to D7-branes through the
singularity; leptons / Higgs are D3-D7 states. Literature equations used:
  D3 nodes:      f_a = b_a S + q_a T_q, sum_a b_a = 1  ->  sum_a 1/alpha_a = 1/g_s            (hep-th/9905111 eq 3.8; 1206.5237 eqs 59,65; 1304.0022 sec 3)
  D7 stacks:     f_D7 = T_D + k S  ->  1/alpha_D7 = tau_D + k/g_s                              (1304.0022: f_flav = T_b + k_i S at tau_q -> 0)
  U(1) in Y:     1/alpha_Y = sum_x 2 N_x c_x^2 / alpha_x  (U(N) trace normalisation; N = 1 D7 U(1) -> 2 c^2 tau)   (engine C159/C161 convention)
  D7 gauge channel for the volume modulus: Gamma(Phi -> A A) = (n_g/2) m^3/(48 pi M_P^2) for D7s on the bulk class (1208.3562 eqs 18-19),
                 alpha_bulk ~ 1/tau_b (hyperweak); counts as VISIBLE only if thermalised with the SM and Higgsed above ~MeV (1208.3562 sec 3).
  dN = (43/7)(10.75/g*)^(1/3) Gamma_a / Gamma_vis                                              (1208.3562 eqs 6,22,23)
Results at the lead (g_s 0.1065, W0 3.79, Vol 6.73e4):
  (a) 1/alpha_2(M_s) ~ 36 needs tau_D ~ 36 (k = 0). In the published global embedding the D7s through the singularity wrap D_b - D_q
      (1304.0022), so tau_D ~ tau_b = Vol^(2/3) ~ 1655 -> hyperweak, 46x too weak. tau_s (1.85 engine formula; ~5.5 quoted) is 7-20x too small and
      carries the non-perturbative superpotential (chirality clash, 0711.3389). The C429 loop fibre (g_s^2 Vol)^(2/3) = 83.5 is 2.3x too large.
      -> the D7 cycle size is a KNOB (an extra intermediate modulus among h11 = 13, stabilisation not in hand). CONDITIONAL/KNOB.
  (b) with tau_D fitted to alpha_2 (KNOB, 35.7) and a D7 U(1) on the same class with a discrete c, plus the D3 nodes at 1/(6 g_s) = 1.76:
      need 2c^2 tau = 51.3 (c^2 = 0.72); best allowed c = 2/3 -> hyperD7_dev 0.38 (EDGE, board 0.39) and sin^2 theta_W(M_Z) 0.273 (18% high, OUT).
      No discrete c hits it (c = 0.85 would); a second free cycle tau_Y = 25.7 would fit anything (pure KNOB) and is not offered.
  (c) 1304.0022's D7 sector (flavour U(3) x U(3) on D_b - D_q, bulk SO(4) -> SU(2) x U(1) by flux: n_g = 18 + 4 = 22) adds n_g/2 = 11 to the
      visible width IF thermalised+Higgsed: dN 1.43 -> 0.22 (pull 3.9 sigma vs N_eff 2.99 +- 0.07): still OUT. IN needs n_g >= 62 (z = 1, nH = 1).
      If those bosons are NOT thermalised they are themselves dark radiation and the problem gets worse.
  (d) D3-D7 Yukawas: no standard published result lifts the first-family zero of the dP quiver (1002.1790); U42 is not patched.
  U87: SU(3) on D3 keeps 1/alpha_3 <= 1/g_s = 9.39 vs 42.9 -> unchanged OUT. The D7 variant does NOT cure the colour coupling (DERIVED no-go
       stands). Only a different construction (colour on D7, or diagonal SU(3)_D3 x SU(3)_D7 broken by D3-D7 vevs; COLOUR_DIAG knob, off) would.
"""
import math
import numpy as np

LABEL = 'CONDITIONAL'
SOURCE = ('arXiv:1304.0022 sec 3-4 (f_frac = S + q T_q, alpha_unif^-1 = 1/(3 g_s) at dP0; f_flav = T_b + k S for D7s on D_b - D_q); '
          'hep-th/9905111 eq 3.8; arXiv:1206.5237 eqs (59),(65); arXiv:1208.3562 eqs (6),(18),(19),(22),(23); arXiv:1002.1790 (first family massless)')
TAU_D = None        # KNOB: D7 (SU(2)) cycle size; None -> fitted to the alpha_2 data at M_s (a fit, NOT derived)
K_FLUX = 0.0        # KNOB: worldvolume-flux shift k in f = T + k S (0 = none)
C_LIST = (1/6, 1/3, 1/2, 2/3, 1.0, 1.5)   # engine C159 discrete hypercharge coefficients for a D7 U(1)
N_G = 22            # LITERATURE-count (1304.0022 D7 sector: U(3)xU(3) flavour 18 + SO(4)->SU(2)xU(1) 4); CONDITIONAL on thermalised + Higgsed
COLOUR_DIAG = False # KNOB (off): colour = diag(SU(3)_D3 x SU(3)_D7) -> 1/alpha_3 = node + tau_D. Different construction, not 1304.0022.
G_S = 0.1065        # lead g_s (U53 receives no g_s input; D3-node U(1) coupling 1/(6 g_s) at the symmetric point)
KNOBS = [f'TAU_D (D7 SU(2) cycle; default = fit to alpha_2^-1(M_s) ~ 36; no lead cycle matches)', f'K_FLUX = {K_FLUX}',
         f'N_G = {N_G} D7 gauge bosons in the modulus decay (count from 1304.0022; thermalised + Higgsed > MeV assumed)']

A2_MZ, A3_MZ, SW = 29.585, 1/0.118, 0.23122
AY_MZ_OBS = A2_MZ*(1 - SW)/SW


def pref(g=106.75): return (43/7)*(10.75/g)**(1/3)


def running_from_board(sin2w_pred, a23_split):
    """invert the field's own C148 running (field.py l.141-147) from U53's inputs: unknowns aG, t1, t2.
    a2(Ms) = aG(1+s/2) = A2 + 19/6 t1 - t2 ; a3(Ms) = aG(1-s/2) = A3 + 7 t1 + 3 t2 ; 1.123 aG + 11 t2 + 41/6 t1 = A2(1-sw)/sw"""
    aYb = A2_MZ*(1 - sin2w_pred)/sin2w_pred
    M = np.array([[1 + a23_split/2, -19/6, 1.0], [1 - a23_split/2, -7.0, -3.0], [1.123, 41/6, 11.0]])
    aG, t1, t2 = np.linalg.solve(M, [A2_MZ, A3_MZ, aYb])
    return float(aG), float(t1), float(t2)


def d7_electroweak(sin2w_pred, a23_split, g_s=G_S, tau_D=None):
    aG, t1, t2 = running_from_board(sin2w_pred, a23_split)
    a2_Ms = A2_MZ + 19/6*t1 - t2; aY_Ms_obs = AY_MZ_OBS - 11*t2 - 41/6*t1
    tau = (a2_Ms - K_FLUX/g_s) if tau_D is None else tau_D
    a2_pred = tau + K_FLUX/g_s
    d3 = 1.123/(6*g_s)                                    # D3-node hypercharge part at the symmetric node coupling (sum rule)
    need = aY_Ms_obs - d3
    best = min((abs(2*c*c*tau/need - 1), c) for c in C_LIST)
    aY_pred = d3 + 2*best[1]**2*tau
    aY_MZ, a2_MZ = aY_pred + 11*t2 + 41/6*t1, a2_pred - 19/6*t1 + t2
    s = (1/aY_MZ)/((1/aY_MZ) + 1/a2_MZ)
    return dict(aG=aG, t1=t1, t2=t2, a2_Ms=a2_Ms, aY_Ms_obs=aY_Ms_obs, tau_D=tau, d3_part=d3, c_best=best[1], hyperD7_dev=best[0], sin2w_pred=s,
                tauY_free_needed=need/2)


def _u53(fn):
    def g(sin2w_pred, a23_split, hyperD7_dev=9.9, **kw):
        r = d7_electroweak(sin2w_pred, a23_split, tau_D=TAU_D)
        return fn(sin2w_pred=r['sin2w_pred'], a23_split=a23_split, hyperD7_dev=r['hyperD7_dev'], **kw)   # unit's own C148/C159 rules
    return g


def _u87(fn):
    def g(gs_m=0.1065, alpha_G_inv=41.2, **kw):
        out = dict(fn(gs_m=gs_m, alpha_G_inv=alpha_G_inv, **kw))
        if COLOUR_DIAG:
            tau = TAU_D if TAU_D is not None else 36.0
            node = 1/gs_m + tau; f = out['alpha_needed_inv']/node
            out.update(alpha_node_inv_literal=node, gauge_gap_factor=f, light_gauge_abs=0.0 if f <= 1.1 else (1.0 if f <= 1.5 else 2.0))
        return out   # default: SU(3) on D3 -> sum-rule bound 1/g_s, unit unchanged (no-go stands)
    return g


def _u60(fn):
    def g(**kw):
        out = dict(fn(**kw)); R = __import__('regcache').load(); N, sN = R['N_eff'][0], R['N_eff'][1]
        P = pref(); gv = P/out['dN_axion']; gd = out['dark_split']*gv; add = N_G/2        # widths in units of Gamma(Phi -> a a)
        d = P/(gv + add); br = gd/(gv + add); Td = out['T_d_moduli']*math.sqrt((1 + gv + add + gd)/(1 + gv + gd))
        pull = (3.044 + d - N)/sN
        z_need = math.sqrt(max(P/max(N + 2*sN - 3.044, 1e-6) - out['c0_sf'] - add, 0.0)/(2*out['nH_used']))
        out.update(dN_axion=d, dark_split=br, T_d_moduli=Td, z_needed=z_need,
                   light_moduli_axionDR=0.0 if abs(pull) <= 2 else (1.0 if abs(pull) <= 3 else 2.0),      # moduli_dr.u60 rules
                   light_moduli_split=0.0 if br <= 0.0067 else (1.0 if br <= 0.02 else 2.0),
                   light_moduli_last=0.0 if Td < kw.get('T_rh', float('inf')) else 2.0)
        return out
    return g


PATCH = {'U87': _u87, 'U53': _u53, 'U60': _u60}   # U48/U76 read dN_axion from U60 on the board (no double count); U42 not patched (see (d))


def SELFCHECK():
    ccq_lo = pref(81.7)/2; ccq_hi = pref(58.9)/2                     # 1208.3562 eq.(23): 1.56 / 1.74 (z = 1, one Higgs pair)
    bulk = pref(106.75)/(2 + 12/2)                                   # 1208.3562 eq.(19) channel, n_g = 12: 0.357 (our U60 reading, ~0.36)
    dp0 = 1/(3*0.1065) - (1/0.1065)/3                                # 1304.0022: alpha_unif^-1 = 1/(3 g_s) (Z_frac = 1/3) == sum rule split over 3 dP0 nodes
    inv = running_from_board(0.2586261382432435, 0.028483901974961538)[0]   # field.py C148 running reproduced: board alpha_G_inv 35.197
    return bool(abs(ccq_lo - 1.56) < 0.01 and abs(ccq_hi - 1.74) < 0.01 and abs(bulk - 0.357) < 0.002 and abs(dp0) < 1e-12
                and abs(inv - 35.196997327486905) < 1e-3)


if __name__ == '__main__':
    print('selfcheck', SELFCHECK())
    r = d7_electroweak(0.2586261382432435, 0.028483901974961538); print({k: round(v, 4) for k, v in r.items()})
    for ng in (12, 22, 33, 62): print('n_g', ng, 'dN', round(pref()/(2 + ng/2), 4), 'pull', round((3.044 + pref()/(2 + ng/2) - 2.99)/0.07, 2))
    print('tau_b', 67314**(2/3), 'loop fibre', (0.1065**2*67314)**(2/3))
