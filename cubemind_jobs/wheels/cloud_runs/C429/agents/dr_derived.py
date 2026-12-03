"""dr_derived: is the LVS volume-modulus sfermion channel DERIVED (kinematics) rather than a rail?

Volume modulus tau_b: m_Phi = m32/sqrt(Vol).  Unit width u = m_Phi^3/(48 pi M_P^2).
  Phi -> a a (its own axion, dark radiation)      : Gamma = u                    (1208.3562, 1208.3563)
  Phi -> H_u H_d (Giudice-Masiero z, nH pairs)    : Gamma = 2 z^2 nH u            (same refs)
  Phi -> squarks + sleptons (90 real scalars)     : Gamma = 90 (49/4) c^4 sqrt(1-4c^2) u,  c = m_0/m_Phi
                                                    (1511.05447 eq. 3.45, as coded in moduli_dr.c0_sf)
Sequestered D3-at-singularity soft masses: m_0 = m32 Vol^-p  =>  c = Vol^(1/2 - p).
Delta N_eff = (43/7)(10.75/g*)^(1/3) Gamma_a / Gamma_vis  (g* = 106.75).

Same conventions as moduli_dr.py (calc/chan/u60), so the board numbers are reproduced exactly.
Optional refinement (higgs_ps=True): Higgs pairs beyond the one light SM pair sit at the soft
scale and carry the same 2-body phase-space factor sqrt(1-4c^2) (and close for c >= 1/2).
"""
import math

MP = 2.435e18
NEFF, SNEFF, NEFF_SM = 2.99, 0.07, 3.044          # 2603.13226 (data_registry.json), SM value
G_STAR = 106.75


def pref(g=G_STAR):
    return (43 / 7) * (10.75 / g) ** (1 / 3)


def c_ratio(Vol, p):
    """m_soft / m_Phi = (m32 Vol^-p) / (m32 Vol^-1/2)."""
    return Vol ** (0.5 - p)


def c0_sf(c):
    return 90 * (49 / 4) * c ** 4 * math.sqrt(1 - 4 * c * c) if 0 < c < 0.5 else 0.0


C0_MAX = c0_sf(1 / math.sqrt(5))                  # 19.72 at c = 1/sqrt5 (the best the channel can ever do)


def p_open(Vol):
    """Smallest p for which squarks/sleptons are kinematically open (c < 1/2)."""
    return 0.5 + math.log(2) / math.log(Vol)


def light(dN):
    pull = (NEFF_SM + dN - NEFF) / SNEFF
    return (0 if abs(pull) <= 2 else (1 if abs(pull) <= 3 else 2)), pull


def _dN(c, nH, z, higgs_ps):
    ps = math.sqrt(1 - 4 * c * c) if c < 0.5 else 0.0
    higgs = 2 * z * z * (min(nH, 1.0) + (max(nH - 1.0, 0.0) * ps if higgs_ps else max(nH - 1.0, 0.0)))
    gv = higgs + c0_sf(c)
    return pref() / gv, higgs, gv


def dr_derived(m32, Vol, seq_power, nH, z=1.0, higgs_ps=False, unsupp_frac=1.0):
    """Delta N_eff with every channel that kinematics opens (no rail).

    sfermion_open  : c = Vol^(1/2-p) < 1/2.
    unsuppressed   : sfermion width >= unsupp_frac x Higgs width.
    verdict        : DERIVED     - extra radiation IN (|pull| <= 2) at the given p, channel set by kinematics;
                     CONDITIONAL - IN reachable for some p in (p_open, 1] but not at the given p
                                   (p must be chosen: the rail becomes a dial);
                     BLOCKED     - no p in [0.5, 1] gives IN with this nH, z.
    """
    m_phi = m32 / math.sqrt(Vol)
    m_soft = m32 * Vol ** (-seq_power)
    c = c_ratio(Vol, seq_power)
    dN, gh, gv = _dN(c, nH, z, higgs_ps)
    sf_open = c < 0.5
    unsupp = sf_open and c0_sf(c) >= unsupp_frac * gh
    lt, pull = light(dN)
    # best p over the physical band (0.5 local ... 1 ultra-local)
    best = min((( _dN(c_ratio(Vol, q), nH, z, higgs_ps)[0], q) for q in [0.5 + 0.0005 * i for i in range(1001)]))
    best_light, best_pull = light(best[0])
    dN_lim = NEFF + 2 * SNEFF - NEFF_SM                         # 0.086
    gv_need = pref() / dN_lim
    z_need_nosf = math.sqrt(gv_need / (2 * nH))
    z_need_bestsf = math.sqrt(max(gv_need - C0_MAX, 0.0) / (2 * nH))
    if lt == 0:
        verdict = 'DERIVED'
    elif best_light == 0:
        verdict = 'CONDITIONAL'
    else:
        verdict = 'BLOCKED'
    return dict(dNeff=dN, pull=pull, sfermion_open=sf_open, sfermion_unsuppressed=unsupp,
                light_extra_radiation=lt, verdict=verdict,
                m_phi=m_phi, m_soft=m_soft, c=c, c0_sf=c0_sf(c), Gamma_higgs_over_u=gh, Gamma_vis_over_u=gv,
                p_open=p_open(Vol), p_best=best[1], dNeff_best=best[0], pull_best=best_pull,
                dN_limit_2sigma=dN_lim, z_needed_no_sf=z_need_nosf, z_needed_best_sf=z_need_bestsf)


# ---------------------------------------------------------------- test
def test():
    m32, Vol = 8912399508916.65, 67393.59815307437          # lead point, DERIVED tier (field.wire)
    # 1) reproduces moduli_dr.calc board numbers
    assert abs(dr_derived(m32, Vol, 0.75, 1, 1)['dNeff'] - pref() / (2 + c0_sf(Vol ** -0.25))) < 1e-12
    assert abs(pref() / 2 - 1.4289617813614768) < 1e-12                  # DERIVED board dN_axion (rail off, nH=1)
    assert abs(dr_derived(m32, Vol, 0.57, 1, 1)['dNeff'] - 0.13357396880508135) < 1e-9   # NATURAL board value
    r = dr_derived(m32, Vol, 0.75, 3, 1)
    assert abs(r['dNeff'] - 0.47503541718220554) < 1e-9                   # moduli_dr.u60 with nH_quiver on, sf rail on
    # 2) kinematics
    assert r['sfermion_open'] and not r['sfermion_unsuppressed']
    assert abs(p_open(Vol) - 0.5623) < 1e-3 and not dr_derived(m32, Vol, 0.55, 3, 1)['sfermion_open']
    assert abs(C0_MAX - 19.72) < 0.01
    # 3) verdicts
    assert r['verdict'] == 'BLOCKED' and r['light_extra_radiation'] == 2
    assert dr_derived(m32, Vol, 0.57, 3, 2.0)['verdict'] == 'DERIVED'     # larger z + open channel -> IN
    assert dr_derived(m32, Vol, 0.75, 3, 2.0)['verdict'] == 'CONDITIONAL' # same z, but p must be moved
    return 'PASS'


if __name__ == '__main__':
    print('test', test())
    m32, Vol = 8912399508916.65, 67393.59815307437
    for p, nH, z, hps in [(0.75, 1, 1, False), (0.75, 3, 1, False), (0.57, 1, 1, False), (0.57, 3, 1, False),
                          (0.57, 3, 1, True), (1 / 2 + math.log(5) / 2 / math.log(Vol), 3, 1, False)]:
        r = dr_derived(m32, Vol, p, nH, z, higgs_ps=hps)
        print(f"p={p:.4f} nH={nH} z={z} hps={hps}: c={r['c']:.4f} m_soft={r['m_soft']:.3g} m_phi={r['m_phi']:.3g} "
              f"c0_sf={r['c0_sf']:.3g} dN={r['dNeff']:.4f} pull={r['pull']:.2f} light={r['light_extra_radiation']} "
              f"open={r['sfermion_open']} unsupp={r['sfermion_unsuppressed']} {r['verdict']} | best p={r['p_best']:.4f} "
              f"dN_best={r['dNeff_best']:.4f} pull_best={r['pull_best']:.2f} z_need(no sf)={r['z_needed_no_sf']:.2f} "
              f"z_need(best sf)={r['z_needed_best_sf']:.2f}")
