"""Reproduce C193 (MeV dark photon kinematics) and C196 (golden volume window) - committed per the referee (R5)."""
import math, json, os
import darkmirror as DM, field as FD
HERE = os.path.dirname(os.path.abspath(__file__))
def c193():
    g, d, der, *_ = FD.wire('quiver_mirror', quiet=True); r = d['m32']*d['Vol']**-1.5/246.0; D = DM.dilations(r)
    aD = D['d_a']/137.035999; me = D['d_e']*0.51099895e-3; mp = D['d_p']*0.93827209; mu = me*mp/(me + mp); mH = me + mp
    return dict(r=r, m_pD=mp, R=mp/me, A_screen_MeV=(mH/2)*(30/299792.458)*1e3, B_bound_MeV=1.19*aD*mu*1e3, C_recomb_keV=aD**2*mu/2*1e6,
                yukawa_30kms_at_2MeV=DM.yukawa_sigma_m(D['d_a'], D['d_p'], 30, 2e6))
def c196():
    PHI = (1 + 5**0.5)/2; Lg = json.load(open(os.path.join(HERE, 'cloud_runs', 'C166_lungs_quiver_onehost.json'))); cont = {k: v for L in Lg['layers'].values() for k, v in L['containers'].items()}
    lo, hi = cont['W0']['window']; gs = cont['g_s']['window'][0]
    _, a, *_ = FD.wire('quiver_onehost', quiet=True, over={'W0': lo, 'g_s': gs}); _, b, *_ = FD.wire('quiver_onehost', quiet=True, over={'W0': hi, 'g_s': gs})
    return dict(W0=[lo, hi], g_s=gs, Vol=[a['Vol'], b['Vol']], phi22=PHI**22, phi24=PHI**24)
if __name__ == '__main__': print('C193', c193()); print('C196', c196())
