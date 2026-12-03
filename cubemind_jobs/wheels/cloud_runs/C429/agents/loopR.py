"""loopR: the fibre loop ratio R = (C^KK)^2/(alpha C^W) for the K3-fibre modulus (4,-1) of the h11=13 LVS point.

Conventions (0808.0691 eqs 3.15-3.20, checked): V = alpha sqrt(tau1) tau2, alpha = 1/2 (derived for this CY);
  dV = (A/tau1^2 - B/(V sqrt tau1) + C tau1/V^2) W0^2/V^2,  A = (g_s C1^KK)^2, B = 4 alpha C12^W, C = 2(alpha g_s C2^KK)^2
  B > 0:  tau1 = (4 A V / B)^(2/3) = (g_s^2 V R)^(2/3),  R = (C1^KK)^2/(alpha C12^W)      [field.py convention]
  B < 0:  tau1 = (-B V/(2C))^(2/3)  (no KK-winding minimum; tau1 ~ V^(2/3) g_s^(-4/3), the anisotropy flips)
Toroidal normalisation (Berg-Haack-Kors hep-th/0508043 eq 3.27-3.30, c = 1/(128 pi^6), (S-Sbar)(T-Tbar) = -4 s tau):
  K1 = -(c E/8) [ sum_I 1/(s tau_I) + sum_I 1/(tau_J tau_K) ],  E = 1920 E2(0,U) for all branes at the origin, A = 0
  => |C^KK| = |C^W| = c0 = 240 E2(0,U)/(128 pi^6), SAME sign (both dK < 0 -> C^W < 0 in CCQ convention -> B < 0).
  E2(0,U) = sum'_{(n,m)} U2^2/|n+mU|^4 >= E2(rho) = 5.78 ; E2(i) = 6.027 ; ~ 2 zeta(4) U2^2 at large U2.
Other normalisations: worldsheet per-stack c ~ (2 pi)^-4 (Loop blow-up inflation 2403.04831 / 2604.07288);
  EFT one-loop c ~ 1/(16 pi^2) (same refs; Gao-Hebecker-Schreyer-Venken 2204.06009: O(1)*N_light/(16 pi^2)).
Our CY: complex structure is not toroidal; C(U) unknown (CCQ 0708.1873, GHSV 2204.06009) -> estimate only.
"""
import math, sys
import numpy as np

GS, VOL, W0, ALPHA, TAU_S = 0.1065, 6.74e4, 3.79, 0.5, 1.8
WH = '/home/claude/wheels_repo/cubemind_jobs/wheels'


def E2(U=1j, x=0.0, y=0.0, N=400):
    """Non-holomorphic Eisenstein series s=2 with Wilson-line phase cos 2pi(n x + m y); (0,0) excluded."""
    n, m = np.meshgrid(np.arange(-N, N + 1), np.arange(-N, N + 1))
    d = np.abs(n + m * U) ** 4; d[N, N] = np.inf
    return float(np.sum(U.imag ** 2 * np.cos(2 * np.pi * (n * x + m * y)) / d))


def c0_bhk(U=1j):
    return 240 * E2(U) / (128 * math.pi ** 6)


def tau_f(R, gs=GS, V=VOL):
    return (gs ** 2 * V * R) ** (2 / 3)


def hyper(tf, VOL=VOL):
    """Replicates field.strings dP3 hypercharge block (C429 LOOPTAU) at our point: sin2w, alpha_EM^-1(M_Z)."""
    sys.path.insert(0, WH); import json
    Rg = json.load(open(WH + '/data_registry.json')); MP = 2.435e18
    Ms = GS ** 0.25 * MP / math.sqrt(4 * math.pi * VOL); Msoft = math.sqrt(GS / (8 * math.pi)) * W0 * MP / VOL / VOL
    t1 = math.log(min(Msoft, Ms) / 91.19) / (2 * math.pi); t2 = max(0.0, math.log(Ms / Msoft)) / (2 * math.pi)
    a2 = Rg['alpha2_inv_MZ'][0] - (-19 / 6) * t1 - t2; a3 = 1 / Rg['alpha_s'][0] + 7 * t1 + 3 * t2; aG = (a2 + a3) / 2
    aY = 1.123 * aG + (3 / 5) * (33 / 5) * t2 + (3 / 5) * (41 / 10) * t1 + 0.5 * tf
    a2MZ = Rg['alpha2_inv_MZ'][0]
    return dict(sin2w=(1 / aY) / (1 / aY + 1 / a2MZ), alphaEM_inv=a2MZ + aY, aY_inv=aY)


def needed(target=0.23122):
    from scipy.optimize import brentq
    t = brentq(lambda x: hyper(x)['sin2w'] - target, 0.0, 1e4); return dict(tau_f=t, R=t ** 1.5 / (GS ** 2 * VOL), alphaEM_inv=hyper(t)['alphaEM_inv'])


def loopR():
    c_ws, c_eft, c_bhk_i, c_bhk_rho = (2 * math.pi) ** -4, 1 / (16 * math.pi ** 2), c0_bhk(1j), c0_bhk(np.exp(1j * math.pi / 3))
    # central: |C^KK| = |C^W| = c (BHK: same Eisenstein function at A = 0) -> R = c/alpha ; c = EFT estimate (geometric centre of ws..BHK)
    R = c_eft / ALPHA
    # band: c from worldsheet-per-stack to BHK full brane content, times (C^KK/C^W)^2 in [1/3, 3] (different tori U_I / stacks)
    R_band = (c_ws / ALPHA / 3, c_bhk_i / ALPHA * 3)
    tf, band = tau_f(R), (tau_f(R_band[0]), tau_f(R_band[1]))
    # sign: BHK toroidal, branes at origin -> C^W same sign as C^KK term, dK^W < 0 -> B < 0 ; Wilson lines / D7 positions can flip E
    E_wl = 256 * 8 * E2(1j, .5, .5) - 16 * 8 * E2(1j)      # all 8 branes at Wilson line (1/2,1/2): 2A ~ 0
    tf_Bneg = (4 * ALPHA * c_eft * VOL / (2 * 2 * (ALPHA * GS * c_eft) ** 2)) ** (2 / 3)   # B<0 branch, |C^W| = C2^KK = c
    return dict(R=R, R_band=R_band, tau_f=tf, tau_f_band=band, c_ws=c_ws, c_eft=c_eft, c_bhk_U_i=c_bhk_i, c_bhk_U_rho=c_bhk_rho,
                E2_i=E2(1j), E2_rho=E2(np.exp(1j * math.pi / 3)), E_toroidal_A0=1920 * E2(1j), E_toroidal_WL_half=E_wl,
                tau_f_Bneg_branch=tf_Bneg, hyper=hyper(tf), hyper_band=(hyper(band[0]), hyper(band[1])), hyper_needed=needed(),
                sign_CW='NOT justified: toroidal BHK at trivial open moduli gives C^W same sign as KK (B<0); sign flips only via brane positions/Wilson lines (E<0 shown) - model dependent',
                verdict='CONDITIONAL')


def test():
    r = loopR()
    assert abs(r['E2_i'] - 4 * 1.6449340668 * 0.9159655942) < 2e-3                 # 4 zeta(2) beta(2)
    assert abs(r['E2_rho'] - 0.75 * 6 * 1.6449340668 * 0.7813024129) < 2e-3        # 6 zeta(2) L(2,chi_-3) * U2^2
    assert abs(tau_f(1.0) - 764.5 ** (2 / 3)) / 764.5 ** (2 / 3) < 2e-3          # g_s^2 V = 764.5
    # B>0 minimum check: numerical minimum of A/t^2 - B/(V sqrt t) equals closed form
    from scipy.optimize import minimize_scalar
    A, B = (GS * 0.1) ** 2, 4 * ALPHA * 0.02; t0 = (4 * A * VOL / B) ** (2 / 3)
    tn = minimize_scalar(lambda t: A / t ** 2 - B / (VOL * math.sqrt(t)), bounds=(0.01, 1e4), method='bounded', options=dict(xatol=1e-9)).x
    assert abs(tn / t0 - 1) < 1e-4 and abs(t0 - tau_f(0.1 ** 2 / (ALPHA * 0.02))) < 1e-9
    assert r['E_toroidal_WL_half'] < 0 < r['E_toroidal_A0']                          # sign of E (hence C^W) is open-moduli dependent
    assert r['R_band'][0] < r['R'] < r['R_band'][1] and r['verdict'] == 'CONDITIONAL'
    try:   # cross-check the replica against field.strings (its own chi-derived Vol)
        sys.path.insert(0, WH); import field
        d = field.strings(dict(g_s=GS, W0=W0, tauY_loop=1, loop_R=0.0127), dict(kind='dP3', chi_geom=100.), 'quiver')
        assert abs(hyper(d['tauY_loop_val'], d['Vol'])['sin2w'] - d['sin2w_pred']) < 1e-12
    except ImportError: pass
    assert r['hyper_needed']['R'] > 10 * r['R_band'][1]                          # observed sin2w needs R far above the loop band
    h0 = hyper(0.0); assert abs(h0['alphaEM_inv'] - (29.59 + h0['aY_inv'])) < 1e-12
    return r


if __name__ == '__main__':
    r = test()
    for k, v in r.items(): print(f'{k:22s} {v}')
    print('test OK')
