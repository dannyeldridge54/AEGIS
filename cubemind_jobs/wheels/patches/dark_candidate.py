"""candidate.py - LVS volume-modulus dark radiation, leading order, all literature channels.

Delta N_eff = (43/7) (10.75/g*(T_d))^(1/3) * Gamma_a / Gamma_vis           [LIT: 1208.3562 eq.(22); 1208.3563 eq.(A8)]
unit width u = m_Phi^3 / (48 pi M_P^2), m_Phi = m32 / sqrt(Vol)
  Phi -> a_b a_b                      Gamma = u                              [LIT: 1208.3562 eq.(6); 1208.3563 eq.(46)]
  Phi -> H_u H_d  (GM term z, nH pairs) Gamma = 2 z^2 nH u                    [LIT: 1208.3562 eq.(12); 1208.3563 eq.(44), extra pairs eff. z^2->1+n, Sec.III B]
  Phi -> squarks+sleptons (c=m0/mPhi)  Gamma = 90(49/4)c^4 sqrt(1-4c^2) u    [LIT: 1511.05447 eq.(3.45), as in engine moduli_dr.c0_sf]
  Phi -> gauge bosons, D3/sequestered  ~(alpha/4pi)^2 -> dropped             [LIT: 1208.3562 eq.(7); 1208.3563 eq.(55)]
  Phi -> gauge bosons with f depending on T_b (n_g gens) Gamma = (n_g/2) u    [LIT: 1208.3562 eq.(19), bulk O7/D7 on the LARGE cycle]
        -> NOT available for the lead (SM on D3 at dP3). Kept as a CONDITIONAL switch only.
Key structural fact (DERIVED): every width is proportional to u, so Delta N_eff is independent of m32, Vol, T_rh
except through c (=Vol^(1/2-p)) and g*(T_d). This is why U60 does not move under x10^+-3 scans of its scale inputs.
"""
import math

MP = 2.435e18
NEFF, SNEFF, NEFF_SM = 2.99, 0.07, 3.044     # engine registry (data_registry.json N_eff)


def pref(g):
    return (43 / 7) * (10.75 / g) ** (1 / 3)


def c0_sf(c):
    return 90 * (49 / 4) * c ** 4 * math.sqrt(1 - 4 * c * c) if 0 < c < 0.5 else 0.0


def gstar(T):          # ESTIMATE: SM step function, superpartners assumed heavier than T_d (m_soft >> T_d at the lead)
    return 106.75 if T > 175 else (86.25 if T > 4 else (61.75 if T > 0.2 else 10.75))


def dN_axion(m32, Vol, z=1.0, nH=1.0, seq_power=None, n_g_vis=0.0, g=None):
    m = m32 / math.sqrt(Vol); u = m ** 3 / (48 * math.pi * MP ** 2)
    c = Vol ** (0.5 - seq_power) if seq_power is not None else 0.0
    gv = 2 * z * z * nH + c0_sf(c) + 0.5 * n_g_vis           # Gamma_vis / u
    Td = (90 / (math.pi ** 2 * 106.75)) ** 0.25 * math.sqrt((1 + gv) * u * MP)
    gs = g if g is not None else gstar(Td)
    dN = pref(gs) * 1.0 / gv
    return dict(dN=dN, m_phi=m, T_d=Td, g=gs, c=c, Gvis_over_u=gv, BR_a=1 / (1 + gv), pull=(NEFF_SM + dN - NEFF) / SNEFF)


def needed(g=106.75, k_sigma=2.0):
    """Gamma_vis/u needed for |pull| <= k_sigma, and what each single parameter must be (others at baseline)."""
    dlim = NEFF + k_sigma * SNEFF - NEFF_SM
    gv = pref(g) / dlim
    C0MAX = c0_sf(1 / math.sqrt(5))
    return dict(dN_limit=dlim, Gvis_over_u=gv, reduction_vs_z1nH1=(pref(g) / 2) / dlim,
                z_nH1=math.sqrt(gv / 2), nH_z1=gv / 2, z_nH1_bestSF=math.sqrt((gv - C0MAX) / 2),
                nH_z1_bestSF=(gv - C0MAX) / 2, n_g_vis_z1nH1=2 * (gv - 2), C0_MAX=C0MAX)


def selfcheck():
    ok = []
    # 1208.3563 eq.(52): z=1.2, g*=80 -> "Delta N_eff ~ 1.1"
    v = dN_axion(1e10, 1e4, z=1.2, g=80)['dN']; ok.append(('HT12 eq52 z=1.2 g=80 ~1.1', round(v, 3), abs(v - 1.1) < 0.05))
    # 1208.3562 eq.(23): Z=1 -> 1.56 <= dN <= 1.74 ; reproduced for g*(T_d) in the GeV-era band
    lo, hi = dN_axion(1e10, 1e4, g=81.7)['dN'], dN_axion(1e10, 1e4, g=58.9)['dN']
    ok.append(('CCQ12 eq23 Z=1 band', (round(lo, 3), round(hi, 3)), abs(lo - 1.56) < 0.01 and abs(hi - 1.74) < 0.01))
    # 1511.05447 abstract: shift-symmetric Higgs (z=1) + open SUSY-scalar channel -> ~0.14 minimum
    v = pref(106.75) / (2 + c0_sf(1 / math.sqrt(5))); ok.append(('CM15 min ~0.14 (z=1, best c)', round(v, 3), abs(v - 0.14) < 0.015))
    # engine board value (z=1, nH=1, no SF): 1.42896
    v = dN_axion(8.912e12, 6.739e4)['dN']; ok.append(('engine board 1.4290', round(v, 4), abs(v - 1.4289617813614768) < 1e-9))
    return ok


if __name__ == '__main__':
    for row in selfcheck(): print('CHECK', row)
    m32, Vol = 8912399508916.65, 67393.59815307437      # lead (engine field.wire)
    print('need', {k: round(v, 3) for k, v in needed().items()})
    for lab, kw in [('baseline z=1 nH=1', {}), ('nH=3 (quiver)', dict(nH=3)), ('z=1 p=0.75 SF', dict(seq_power=0.75)),
                    ('z=1 best c=1/sqrt5', dict(seq_power=0.5 + math.log(5) / 2 / math.log(Vol))),
                    ('z=2.6 best c', dict(z=2.6, seq_power=0.5 + math.log(5) / 2 / math.log(Vol))),
                    ('z=4.07 nH=1', dict(z=4.07)), ('D7 SM gauge n_g=12 (COND, not lead)', dict(n_g_vis=12))]:
        r = dN_axion(m32, Vol, **kw)
        print(f"{lab:38s} dN={r['dN']:.4f} pull={r['pull']:+.1f} Gvis/u={r['Gvis_over_u']:.2f} BR_a={r['BR_a']:.4f} "
              f"m_phi={r['m_phi']:.3g} T_d={r['T_d']:.3g} g*={r['g']} c={r['c']:.3f}")
