"""cores.py -- dark-baryon self-interaction (SIDM) for the PARTIAL dark copy (u57p / u57pp, repo read-only).
Agent C, C430.  Units GeV unless noted.  Labels: DERIVED / CONDITIONAL / BLOCKED.

What it replaces: u57p.u57_partial puts the s-wave UNITARITY CEILING 4 pi/k^2 into sidm_dwarf (a bound, not a prediction).
At kappa=3500 that ceiling is 3e-5 cm^2/g (so 'cores OUT' was right for the wrong reason); at kappa=11 the ceiling is
55 cm^2/g and the old rule would call cores OUT on the HIGH side, which is wrong. Here sigma comes from a scattering length.

Physics (per channel, s-wave, effective-range form, cf. Chu-Garcia-Cely-Murayama 1810.04709 / 1908.06067):
    sigma(k) = 4 pi w / ((1/a - r_e k^2/2)^2 + k^2),  k = (m/2) v_rel,  r_e ~ 1/Lambda_D
  scattering-length models
    'natural'   a = c_nat/Lambda_D (default c=1; calibrated: lattice NN at m_pi=714 MeV, 2505.05547, a m_pi ~ -5 -> a Lambda ~ 1;
                 heavy-quark regime m_q >> Lambda_D only makes the baryons smaller)                       -> DERIVED (order of magnitude)
    'np_scaled' visible a_s=-23.74 fm, a_t=5.42 fm scaled by 1/kappa (keeps the accidental NN fine tuning) -> CONDITIONAL
                 (only plausible in the chiral regime m_q << Lambda_D; lattice at heavy quarks loses the tuning)
    'resonant'  a fixed by a near-threshold dark deuteron (binding E_B): a = 1/sqrt(m E_B)                  -> CONDITIONAL (free tuning)
  long-range pieces from the massless dark photon for the NEUTRAL dark proton (charge set 2): magnetic dipole-dipole (1/r^3)
  Born estimate and retarded Casimir-Polder (1/r^7) length R7 = (m C7)^(1/5)                              -> DERIVED negligible
"""
import math, os, sys
WHEELS = '/home/claude/wheels_repo/cubemind_jobs/wheels'
if WHEELS not in sys.path: sys.path.insert(0, WHEELS)
import u57p as U

GeV2cm2, GeV_g, c_kms, fm = 0.3894e-27, 1.78266e-24, 299792.458, 1/0.1973269804   # fm in GeV^-1
LAM_QCD = 0.14250501781192476            # darkmirror.lam_qcd(1.0); Lambda_D = kappa * LAM_QCD
A_S, A_T = -23.74*fm, 5.42*fm            # visible np singlet / triplet scattering lengths (GeV^-1)
L3 = dict(IN=0.0, EDGE=1.0, OUT=2.0)
SM_DWARF = (0.5, 10.0, 0.2, 30.0)        # core window IN [0.5,10], EDGE [0.2,30] cm^2/g at ~30 km/s (board convention, 2207.10638)
SM_CLUSTER = (0.13, 1.0)                 # IN < 0.13 (Andrade+ 2012.06611, 95%, v~1458 km/s), EDGE < 1 (BCG sloshing, 2207.10638)

def sig_eff_range(k, a, re, w=1.0):
    return 4*math.pi*w/((1/a - 0.5*re*k*k)**2 + k*k)

def sigma_m(sig_GeV2, m): return sig_GeV2*GeV2cm2/(m*GeV_g)

def sigma_strong(k, m, lam, kappa, model='natural', c_nat=1.0, E_B=None):
    re = 1/lam
    if model == 'natural': return sig_eff_range(k, c_nat/lam, re)
    if model == 'np_scaled':   # pi(a_s^2 + 3 a_t^2) at threshold = 20.4 b for visible np
        return sig_eff_range(k, A_S/kappa, re, 0.25) + sig_eff_range(k, A_T/kappa, re, 0.75)
    if model == 'resonant':
        return sig_eff_range(k, 1/math.sqrt(m*E_B), re)
    raise ValueError(model)

def dark_proton_mu(mq, q=(1/3, -2/3)):
    """NR quark-model moment of p_D = uud: mu = (4/3)mu_u - (1/3)mu_d, mu_q = q/(2 m_q) (units of e_D, GeV^-1).
    Heavy-quark regime: constituent ~ current mass (m_q >> Lambda_D). In chiral regime use m_B/3 (upper bound on mu)."""
    return (4/3)*q[0]/(2*mq[0]) - (1/3)*q[1]/(2*mq[1])

def longrange(m, lam, mq, alpha_D):
    mu = dark_proton_mu(mq); D = 4*math.pi*alpha_D*mu*mu          # dipole-dipole strength V ~ D/r^3
    sig_dip = 4*math.pi*(0.5*m*D)**2                               # Born, scale-free 1/r^3 (energy independent), O(1) factor
    aE = 0.3*alpha_D/lam**3                                        # electric polarizability ~ neutron-like (alpha_n ~ 0.3 alpha R^3)
    C7 = 23/(4*math.pi)*aE**2; R7 = (m*C7)**0.2                    # Casimir-Polder length; inside 1/Lambda => no extra cross section
    return dict(mu_eD_GeVinv=mu, sigma_dipole_GeV2=sig_dip, R7_over_range=R7*lam, sigma_CP_GeV2=4*math.pi*R7**2 if R7*lam > 1 else 0.0)

def a_needed(m, v_kms, target=1.0, lam=None):
    """|a| (GeV^-1) giving sigma/m = target at v (re neglected); None if above the unitarity ceiling."""
    k = 0.5*m*v_kms/c_kms; s = target*m*GeV_g/GeV2cm2
    x = 4*math.pi/s - k*k
    return None if x <= 0 else 1/math.sqrt(x)

def lights(sd, sc):
    lo, hi, elo, ehi = SM_DWARF; ci, ce = SM_CLUSTER
    ld = L3['IN'] if lo <= sd <= hi else (L3['EDGE'] if elo <= sd <= ehi else L3['OUT'])
    lc = L3['IN'] if sc < ci else (L3['EDGE'] if sc < ce else L3['OUT'])
    return ld, lc

def cores(kappa=11.0, r=3000.0, model='natural', c_nat=1.0, E_B=None, alpha_D=0.01, v_dwarf=30.0, v_cluster=1000.0,
          require_cores=False):
    """Returns sigma/m (cm^2/g) at dwarf & cluster velocities and lights. requirement_status: 'LENS' (optional, default) or
    'REQUIRED'. When LENS, light_cores is informational only and must not enter the fit as a pass/fail light."""
    S = U.spectrum(r, kappa); m = S['m_B']; lam = kappa*LAM_QCD; mq = (S['mq']['u'], S['mq']['d'])
    regime = 'heavy-quark (m_uD/Lambda_D=%.1f)' % (mq[0]/lam) if mq[0] > lam else 'chiral (m_uD/Lambda_D=%.2g)' % (mq[0]/lam)
    LR = longrange(m, lam, mq if mq[0] > lam else (m/3, m/3), alpha_D)
    def sm(v):
        k = 0.5*m*v/c_kms
        s = sigma_strong(k, m, lam, kappa, model, c_nat, E_B) + LR['sigma_dipole_GeV2'] + LR['sigma_CP_GeV2']
        return sigma_m(s, m), sigma_m(4*math.pi/k**2, m)
    sd, ud = sm(v_dwarf); sc, uc = sm(v_cluster)
    ld, lc = lights(sd, sc)
    an = a_needed(m, v_dwarf, 1.0)
    EB = 1/(m*an*an) if an else None
    status = 'REQUIRED' if require_cores else 'LENS'
    if ld == L3['IN'] and lc != L3['OUT']: verdict = 'cores IN (%s)' % model
    elif sd < SM_DWARF[2] and an is None: verdict = 'cores OUT low: sigma/m %.1e; even the s-wave unitarity ceiling (%.1e) is below 0.5: unreachable for any a' % (sd, ud)
    elif sd < SM_DWARF[2]: verdict = 'cores OUT low: sigma/m %.1e << 0.5; needs |a|Lambda_D=%.0f (natural ~1), dark-deuteron E_B=%.2g keV (E_B/m=%.1e)' % (
        sd, an*lam, EB*1e6, EB/m)
    else: verdict = 'cores %s / cluster %s' % ({0: 'IN', 1: 'EDGE', 2: 'OUT'}[int(ld)], {0: 'IN', 1: 'EDGE', 2: 'OUT'}[int(lc)])
    if status == 'LENS': verdict += ' [LENS: not a fit requirement]'
    label = {'natural': 'DERIVED (order of magnitude)', 'np_scaled': 'CONDITIONAL (NN fine tuning assumed to survive)',
             'resonant': 'CONDITIONAL (dark deuteron binding is a free input)'}[model]
    return dict(kappa=kappa, m_B_GeV=m, Lambda_D_GeV=lam, regime=regime, model=model, label=label,
                sigma_m_dwarf=sd, sigma_m_cluster=sc, unitarity_dwarf=ud, unitarity_cluster=uc,
                sigma_dipole_frac=LR['sigma_dipole_GeV2']/max(sigma_strong(0.5*m*v_dwarf/c_kms, m, lam, kappa, 'natural'), 1e-300),
                R7_over_range=LR['R7_over_range'], a_needed_GeVinv=an, aLam_needed=(an or float('nan'))*lam, E_B_needed_GeV=EB,
                light_cores=ld, light_cluster=lc, verdict=verdict, requirement_status=status)

def resonant_EB_for(kappa, r=3000.0, target=1.0, v=30.0):
    m = U.spectrum(r, kappa)['m_B']; a = a_needed(m, v, target); return None if a is None else 1/(m*a*a)

if __name__ == '__main__':
    for kap in (11.0, 3460.0):
        for mod in ('natural', 'np_scaled'):
            o = cores(kap, model=mod)
            print('kappa=%g %-9s m=%.4g Lam=%.3g %s  sm30=%.2e sm1000=%.2e (unit %.2g/%.2g) cores=%g cl=%g | %s' % (
                kap, mod, o['m_B_GeV'], o['Lambda_D_GeV'], o['regime'], o['sigma_m_dwarf'], o['sigma_m_cluster'],
                o['unitarity_dwarf'], o['unitarity_cluster'], o['light_cores'], o['light_cluster'], o['verdict']))
        print('   longrange: dipole/strong=%.1e  R7*Lambda=%.2f' % (o['sigma_dipole_frac'], o['R7_over_range']))
    for kap in (11.0, 3460.0):
        EB = resonant_EB_for(kap)
        if EB is None: print('resonant kappa=%g: unreachable (unitarity ceiling < 1 cm^2/g at 30 km/s)' % kap); continue
        for f in (1.0, 0.3, 3.0):
            o = cores(kap, model='resonant', E_B=EB*f)
            print('resonant kappa=%g E_B=%.3g keV (x%g, E_B/Lam=%.1e): sm30=%.2f sm1000=%.3f cores=%g cl=%g' % (
                kap, EB*f*1e6, f, EB*f/o['Lambda_D_GeV'], o['sigma_m_dwarf'], o['sigma_m_cluster'], o['light_cores'], o['light_cluster']))
