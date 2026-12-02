"""C365 (PREREG_C365_VACUUM_LEDGER): the quantum side of the dark-energy problem - every scale's natural vacuum energy against the measured one, layer by layer
from the centre out, the visible and the dark side, and a chance-controlled search for a tie. Reported values only (no scored light)."""
import math, json, os, itertools
import numpy as np
MP = 2.435e18; RHO_OBS4 = 2.25e-12   # GeV: (Omega_L rho_crit)^(1/4), Planck h, Omega_L
SCALES = [('M_s', 'string scale'), ('M_KK', 'Kaluza-Klein'), ('H_INF', 'inflation'), ('Lambda_hid', 'hidden condensate'), ('m32', 'gravitino'), ('T_rh', 'reheating'),
          ('m_taub', 'blow-up modulus'), ('m_vol', 'volume modulus'), ('soft_scale_GeV', 'soft masses'), ('m_h', 'electroweak (Higgs)')]

def ledger(v):
    rows = []
    for k, what in SCALES:
        M = v.get(k)
        if isinstance(M, (int, float)) and M > 0: rows.append(dict(layer=what, name=k, M_GeV=float(M)))
    rows += [dict(layer='QCD binding', name='Lambda_QCD', M_GeV=0.2), dict(layer='dark confinement (negative space)', name='Lambda_D', M_GeV=0.2*float(v.get('LamD_ratio', 1.0))),
             dict(layer='neutrinos', name='sum_mnu', M_GeV=float(v.get('sum_mnu_eV', 0.06))*1e-9)]
    for r in rows: r['log10_rho_over_obs'] = round(4*math.log10(r['M_GeV']/RHO_OBS4) - math.log10(16*math.pi**2), 2)
    Vol, W0, gs = float(v['Vol']), float(v.get('W0', 10.0)), float(v.get('gs_m', 0.12))
    lvs = gs*W0**2/(8*math.pi*Vol**3)*MP**4; rows.append(dict(layer='LVS depth (AdS, cancelled by the uplift)', name='V_LVS', M_GeV=lvs**0.25, log10_rho_over_obs=round(math.log10(lvs/RHO_OBS4**4), 2)))
    return sorted(rows, key=lambda r: -r['M_GeV'])

def ties(rows, tol=0.10, draws=200, seed=365):
    names = [r['name'] for r in rows]; lm = np.log(np.array([r['M_GeV'] for r in rows])); lt, lp = math.log(RHO_OBS4), math.log(MP)
    def hits(L):
        out = []
        for (i, a), (j, b) in itertools.product(enumerate(L), repeat=2):
            if j < i: continue
            for p, q in itertools.product((1, 2, 3, 4), repeat=2):
                if i == j and q > 1: continue
                val = p*a + (q*b if i != j else 0) - ((p + (q if i != j else 0)) - 1)*lp
                if abs(val - lt) <= math.log(1 + tol): out.append((names[i], p, names[j] if i != j else None, q if i != j else 0, math.exp(val)))
        return out
    real = hits(lm); rng = np.random.default_rng(seed)
    ctrl = [len(hits(lm + rng.uniform(-math.log(10), math.log(10), len(lm)))) for _ in range(draws)]
    return dict(real=len(real), hits=[dict(expr=f'{a}^{p}' + (f' {b}^{q}' if b else '') + f' / M_P^{p + q - 1}', value_eV=round(x*1e9, 5)) for a, p, b, q, x in real],
                chance_mean=float(np.mean(ctrl)), chance_95=float(np.percentile(ctrl, 95)), beats_chance=bool(len(real) > np.percentile(ctrl, 95)))

def u79(Vol, W0, gs_m, M_s, M_KK, H_INF, Lambda_hid, m32, T_rh, m_taub, m_vol, soft_scale_GeV, m_h, LamD_ratio, sum_mnu_eV):
    """board unit (reported values only): the largest natural vacuum energy and the cancellation it needs"""
    L = ledger(dict(Vol=Vol, W0=W0, gs_m=gs_m, M_s=M_s, M_KK=M_KK, H_INF=H_INF, Lambda_hid=Lambda_hid, m32=m32, T_rh=T_rh, m_taub=m_taub, m_vol=m_vol,
                    soft_scale_GeV=soft_scale_GeV, m_h=m_h, LamD_ratio=LamD_ratio, sum_mnu_eV=sum_mnu_eV)); top = max(r['log10_rho_over_obs'] for r in L)
    return dict(vac_digits_to_cancel=top, vac_layers=len(L), vac_lvs_digits=[r for r in L if r['name'] == 'V_LVS'][0]['log10_rho_over_obs'])

def teeth():
    ok1 = abs(4*math.log10(2.25e-12/RHO_OBS4)) < 1e-12   # the observed scale against itself = 0 digits
    t = ties([dict(name='A', M_GeV=2.25e-12), dict(name='B', M_GeV=1.0)], draws=5); ok2 = any(h['expr'].startswith('A^1') for h in t['hits'])   # a planted exact tie is found
    return ok1 and ok2, dict(zero_digits=ok1, planted_tie=ok2)

if __name__ == '__main__':
    os.environ.setdefault('WHEEL_NORECORD', '1'); import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from sieve import core as CO
    C = CO.Core(); st = json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']; v = C.evaluate('quiver_onehost_lbu', st)['values']
    tt = teeth(); L = ledger(v); T = ties(L)
    for r in L: print('%-42s M = %9.3g GeV   vacuum energy 10^%-7s x observed' % (r['layer'], r['M_GeV'], r['log10_rho_over_obs']))
    print('tie search: %d hits vs chance mean %.1f (95%%: %.0f) -> beats chance: %s' % (T['real'], T['chance_mean'], T['chance_95'], T['beats_chance'])); print(T['hits'][:8])
    json.dump(dict(teeth=tt, ledger=L, ties=T), open('cloud_runs/C365_vacuum.json', 'w'), indent=1, default=float); print('teeth', tt)


# ---- C366 (Danny 19:16): tie the field at the centre outward to the proton, the neutron and the dark proton
def u80(Vol, m32, coupled_beta, coupled_dphi, dphi_MP, zeta_max_EP, zeta_max_clock, dnp_MeV, dnpD_MeV, dD_p):
    """reported (not scored): how strongly the rolling field may bind each kind of nucleon.
    dark proton: the coupling the dark side carries (C360-C363). visible proton/neutron: the largest coupling the equivalence-principle test (MICROSCOPE) and the
    atomic clocks allow for the same field excursion. Mirror ratio = dark/visible. n-p and dark n-p mass splittings: their drift over the field's roll."""
    dphi = coupled_dphi if coupled_dphi > 0 else dphi_MP; bD = abs(coupled_beta); bV = min(zeta_max_EP, zeta_max_clock)
    return dict(bind_dark=bD, bind_visible_max=bV, bind_mirror_ratio=(bD/bV if bV > 0 else float('inf')), bind_dark_mass_shift=math.expm1(bD*dphi) if bD else 0.0,
                bind_visible_mass_shift_max=bV*dphi, bind_np_shift_MeV_max=dnp_MeV*bV*dphi, bind_dark_np_shift_MeV=dnpD_MeV*(math.expm1(bD*dphi) if bD else 0.0),
                bind_centre_m32_over_Mp=m32/2.435e18, bind_centre_volume=Vol)

# ---- C369 (Danny 19:24): the dark families on the board - every visible fermion mass dilated by its dark factor (leptons by dD_e, quarks by the dark Higgs dD_h,
# neutrinos by dD_nu) - and the hexagon (Koide) rule read on each dark family. Reported, not scored.
_VIS = dict(e=0.000510999, mu=0.1056584, tau=1.77686, u=1.27e-3, c=0.619, t=171.7, d=2.90e-3, s=0.055, b=2.89)   # GeV (quarks at M_Z)
def _Q(m): return sum(m)/sum(math.sqrt(x) for x in m)**2
def u81(dD_e, dD_h, dD_nu, nu_m2_knob, nu_m3_knob, sum_mnu_eV):
    m1 = max(sum_mnu_eV - nu_m2_knob - nu_m3_knob, 1e-12)
    L = [_VIS[k]*dD_e for k in ('e', 'mu', 'tau')]; U = [_VIS[k]*dD_h for k in ('u', 'c', 't')]; D = [_VIS[k]*dD_h for k in ('d', 's', 'b')]; N = [x*dD_nu*1e-9 for x in (m1, nu_m2_knob, nu_m3_knob)]
    return dict(dark_eD_GeV=L[0], dark_muD_GeV=L[1], dark_tauD_GeV=L[2], dark_tD_GeV=U[2], dark_bD_GeV=D[2], dark_Q_leptons=_Q(L), dark_Q_up=_Q(U), dark_Q_down=_Q(D), dark_Q_nu=_Q(N))
