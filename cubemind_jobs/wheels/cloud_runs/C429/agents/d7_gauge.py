"""d7_gauge: can bulk-scaling D7 gauge bosons open the Phi -> A A channel and lift the LVS dark-radiation block?

Lead host a723d5aa1c7b:x2 = WP4[7,2,12,6,3][30], h11 = 13, O7 at x2 = 0 (weight-12 coordinate).
Toric data (cloud_runs/toric_cache.json, key [[7,2,12,6,3],30,[2],10,309]): O7 = 3 components
    D0 (ray [0,1,0,0], chi 80)  - proper transform of {x2 = 0} ~ 12 H: non-exceptional, volume ~ Vol^(2/3)  -> bulk-scaling
    D1, D2 (chi 6 each)         - rigid dP3-type exceptional components: tau fixed, NOT bulk-scaling
  chi(O7) = 92, N_O3 = 4, no O5.
D3 room (gap_plan G52): local SO(8) everywhere N_O3/4 + chi(O7)/4 = 1 + 23 = 24 ; Whitney brane 136.
Visible dP3 quiver (C122, 18 fields, U3=5, U2=3/4): node anomalies [6,6,6,-12,-12,6] -> 24 flavour D7s through the dP3 point
  (the 'D7 wall', costs 24 of room); dP3 point does NOT sit on the O7 (ufe_derive_e3 note; same as 1206.5237 sec. global model).

Widths in u = m_Phi^3/(48 pi M_P^2)  (1403.6810):
  Phi -> a_b a_b        : 1                       (eq. 4.13)
  Phi -> A A (f = T_b)  : N_gen/2                 (eq. 4.1 / 4.14: N_f m^3/(96 pi M_P^2), N_f = number of generators)
  Phi -> H_u H_d        : 2 z^2 nH ; sfermions c0_sf(c)  (dr_derived / z_gm conventions)
  Delta N_eff = (43/7)(10.75/g*)^(1/3) Gamma_DR / Gamma_vis        (eq. 4.16 generalised)
1403.6810 counts Phi -> A A as VISIBLE only because SM fermions are charged under the flavour group and the A's reheat the SM.
A bulk stack that does not touch the dP3 point (SO(8) on the O7: 1206.5237 calls it the hidden SO(8)) is massless hidden
radiation: its width goes into the NUMERATOR.
"""
import math, sys
sys.path.insert(0, '/tmp/claude-0/agentM')
import dr_derived as D  # noqa: E402

MP = D.MP
M32, VOL = 8912399508916.65, 67393.59815307437      # lead point (field.wire)
ROOM_WHITNEY, ROOM_SO8, WALL, N_FLUX = 136.0, 24.0, 24.0, 100.0
DN_LIM = D.NEFF + 2 * D.SNEFF - D.NEFF_SM            # 0.086
NODE_ANOM = [6, 6, 6, -12, -12, 6]                   # dP3 18-field quiver, ranks [1,1,1,2,1,3]

# Each config: bulk-scaling generators that couple to Phi, where they go, D3 room it leaves.
#  'hid'  = massless hidden (no D3-D7 states, Lambda ~ M_s exp(-8 pi^2 Re f / b0) ~ 0)  -> dark radiation
#  'vis'  = flavour branes through the dP3 point: SM fermions charged -> A's reheat SM IF they are massive & decay
CONFIGS = {
    'whitney':        dict(N=0,   kind=None,  room=ROOM_WHITNEY, src='single recombined D7 in 8[O7]: O(1), no gauge bosons (1206.5237)'),
    'so8_all':        dict(N=28,  kind='hid', room=ROOM_SO8,     src='SO(8) on D0 (28 gens, bulk) + SO(8) on D1, D2 (rigid, f indep. of T_b)'),
    'so8_flux_su4u1': dict(N=15,  kind='hid', room=ROOM_SO8,     src='flux SO(8)->SU(4)xU(1) on D0 as in 1206.5237 (U(1) Stueckelberg-massive)'),
    'flav_24xU1':     dict(N=0,   kind='vis', room=ROOM_WHITNEY, src='24 flavour D7s unstacked: only U(1)s, anomalous ones Stueckelberg-massive (~g M_s)'),
    'flav_8xU3':      dict(N=64,  kind='vis', room=ROOM_WHITNEY, src='flavour wall as 8 x U(3): 8 x 8 SU(3) generators'),
    'flav_4xU6':      dict(N=140, kind='vis', room=ROOM_WHITNEY, src='flavour wall as 4 x U(6) (one per +6 node): 4 x 35 SU(6) generators = maximum'),
}


def g_flavour(Vol=VOL):
    """Gauge coupling of a bulk stack: Re f = tau_b ~ Vol^(2/3) (two conventions)."""
    tau = Vol ** (2 / 3)
    return dict(tau_b=tau, g_if_1_over_g2_eq_tau=tau ** -0.5, g_if_4pi_over_g2_eq_tau=math.sqrt(4 * math.pi / tau))


def thermal_massless(N, g_dec=106.75):
    """Massless vectors kept in equilibrium with the SM (they couple to leptons/quarks with g ~ 0.03-0.04):
    best case = decouple above the EW scale with their own dof in g*."""
    gx = 2 * N
    return (4 / 7) * gx * (10.75 / (g_dec + gx)) ** (4 / 3)


def T_decay(m32, Vol, gv, gdr, g=106.75):
    m = m32 / math.sqrt(Vol); u = m ** 3 / (48 * math.pi * MP ** 2)
    return (90 / (math.pi ** 2 * g)) ** 0.25 * math.sqrt((gv + gdr) * u * MP)


def dneff(N_vis, N_hid, p, z, nH, Vol=VOL):
    c = D.c_ratio(Vol, p)
    gv = 2 * z * z * nH + D.c0_sf(c) + N_vis / 2
    gdr = 1.0 + N_hid / 2
    return D.pref() * gdr / gv, gv, gdr


def n_needed(p, z, nH, Vol=VOL):
    gv_need = D.pref() / DN_LIM
    return 2 * max(gv_need - 2 * z * z * nH - D.c0_sf(D.c_ratio(Vol, p)), 0.0)


def d7_gauge(config='flav_4xU6', p=0.75, z=7.34e-5, nH=1, m32=M32, Vol=VOL, broken=True):
    """broken: flavour (vis) generators Higgsed to m_A in (0.1 GeV, m_Phi/2) so they decay to SM before BBN.
    Returns dict(N_gen_allowed, dNeff, light, verdict, ...).  light = pull tier (0 IN, 1 EDGE, 2 OUT) as dr_derived."""
    cf = CONFIGS[config]
    m_phi = m32 / math.sqrt(Vol)
    room_left = cf['room'] - WALL
    tadpole_ok = room_left >= N_FLUX
    N_vis = cf['N'] if (cf['kind'] == 'vis' and broken) else 0
    N_hid = cf['N'] if cf['kind'] == 'hid' else 0
    dN, gv, gdr = dneff(N_vis, N_hid, p, z, nH, Vol)
    if cf['kind'] == 'vis' and not broken:                       # massless flavour bosons coupled to SM: thermal relic
        dN = dN + thermal_massless(cf['N']) if cf['N'] else dN
    lt, pull = D.light(dN)
    need_here = n_needed(p, z, nH, Vol)
    need_best = 2 * max(D.pref() / DN_LIM - 2 * z * z * nH - D.C0_MAX, 0.0)
    gf = g_flavour(Vol)
    v_max = (m_phi / 2) / gf['g_if_4pi_over_g2_eq_tau']           # flavour vev that keeps m_A < m_Phi/2
    if not tadpole_ok:
        verdict = 'INCONSISTENT (D3 tadpole: room %.0f < N_flux %.0f)' % (room_left, N_FLUX)
    elif lt == 0 and cf['kind'] == 'vis':
        verdict = 'CONDITIONAL (needs complete flavour breaking at 0.1 GeV < m_A < m_Phi/2 without breaking SU(2)xU(1)_Y)'
    elif lt == 0:
        verdict = 'DERIVED'
    else:
        verdict = 'BLOCKED'
    return dict(config=config, source=cf['src'], N_gen_allowed=cf['N'] if tadpole_ok else 0, N_gen_config=cf['N'], kind=cf['kind'],
                dNeff=dN, pull=pull, light=lt, verdict=verdict, room_left=room_left, tadpole_ok=tadpole_ok,
                Gamma_vis_over_u=gv, Gamma_DR_over_u=gdr, N_needed_here=need_here, N_needed_best_p=need_best,
                m_phi=m_phi, T_d=T_decay(m32, Vol, gv, gdr), g_flavour=gf['g_if_4pi_over_g2_eq_tau'],
                vev_max_for_open_channel=v_max, thermal_if_massless=thermal_massless(cf['N']) if cf['kind'] == 'vis' else None)


def scan(p=0.75, z=7.34e-5, nH=1):
    return {k: d7_gauge(k, p, z, nH) for k in CONFIGS}


# ---------------------------------------------------------------- test
def test():
    # 1) 1403.6810 eq. 4.16 with g* = 75.75 reproduces their Table 2 rows (<0.20: N>32 at z=0, N>28 at z=1)
    f = lambda N, z: (43 / 7) * (10.75 / 75.75) ** (1 / 3) / (N / 2 + 2 * z * z)
    assert f(32, 0) > 0.20 > f(33, 0) and f(28, 1) > 0.20 > f(29, 1)
    # 2) no gauge bosons -> z_gm / dr_derived numbers
    r = d7_gauge('whitney', 0.5725, 7.34e-5, 1)
    assert abs(r['dNeff'] - 0.1449) < 2e-4 and r['verdict'] == 'BLOCKED' and r['tadpole_ok']
    # 3) thresholds quoted by agent Z: 27 (z~0) and 15 (z=1, nH=3) at the best p; 67 at p = 0.75
    assert round(d7_gauge('whitney', 0.75, 0.0, 1)['N_needed_best_p']) == 27
    assert round(d7_gauge('whitney', 0.75, 1.0, 3)['N_needed_best_p']) == 15
    assert math.ceil(n_needed(0.75, 0.0, 1)) == 67
    # 4) tadpole: SO(8) leaves 0 room for 100 flux units
    assert not d7_gauge('so8_all')['tadpole_ok'] and d7_gauge('flav_4xU6')['room_left'] == 112
    # 5) hidden SO(8) makes it worse; massless SM-coupled flavour bosons are a thermal relic far above the limit
    assert d7_gauge('so8_all', 0.5725)['dNeff'] > d7_gauge('whitney', 0.5725)['dNeff']
    assert thermal_massless(27) > 0.8 and d7_gauge('flav_8xU3', broken=False)['light'] == 2
    # 6) Broken flavour stacks: 64 gens just miss at p=0.75 (0.089), 140 pass
    assert 0.086 < d7_gauge('flav_8xU3')['dNeff'] < 0.09 and d7_gauge('flav_4xU6')['light'] == 0
    assert sum(abs(a) for a in NODE_ANOM) // 2 == 24
    return 'PASS'


if __name__ == '__main__':
    print('test', test())
    print('g_flavour', g_flavour())
    for p in (0.75, 0.5725):
        for (z, nH) in ((7.34e-5, 1), (1.0, 3)):
            print(f'--- p={p} z={z} nH={nH}: N_needed here {n_needed(p, z, nH):.1f}')
            for k, r in scan(p, z, nH).items():
                print(f"{k:15s} N={r['N_gen_config']:3d} kind={r['kind']} room_left={r['room_left']:.0f} dN={r['dNeff']:.4g} "
                      f"pull={r['pull']:.2f} T_d={r['T_d']:.2e} {r['verdict']}")
    r = d7_gauge('flav_4xU6')
    print('m_phi', r['m_phi'], 'vev_max', r['vev_max_for_open_channel'], 'thermal(massless 140)', r['thermal_if_massless'])
    print('unbroken 8xU3:', d7_gauge('flav_8xU3', broken=False)['dNeff'])
