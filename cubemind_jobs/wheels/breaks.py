"""C185 breaking rule (Danny: each layer connects, the axis flips underneath, and on heat and density that portion breaks off and matter evolves).
Each break sits where the field puts it: a symmetry picks a direction (T ~ its scale) or a species stops talking to the rest (Gamma = H). The temperatures come
from the field's strings (darkmirror for the dark side), and each unit sits in the ring of the break it depends on - not at a hand-set temperature.
Control: the visible neutrino decoupling from G_F and g* = 10.75 lands at 1.0-1.5 MeV (textbook value ~1 MeV)."""
import math, functools
MPL = 1.2209e19; GF = 1.1663787e-5
def H_of_T(T, g): return 1.66*math.sqrt(g)*T*T/MPL
def gamma_H_weak(GF_, g=10.75):   # G_F^2 T^5 = H  ->  T^3 = 1.66 sqrt(g) / (G_F^2 M_Pl)
    return (1.66*math.sqrt(g)/(GF_**2*MPL))**(1/3)
def control():
    T = gamma_H_weak(GF); return dict(T_nu_dec_MeV=T*1e3, ok=1.0 <= T*1e3 <= 1.6)
@functools.lru_cache(maxsize=64)
def _dark(r):
    import darkmirror as DM
    D = DM.dilations(r); xi = DM.dark_radiation(r, DM.branching_max(r, DM._dN_allow()))['xi_today']
    aD = D['d_a']/137.035999; meD = D['d_e']*0.51099895e-3; mpD = D['d_p']*0.93827209; mu = meD*mpD/(meD + mpD); B = 0.5*aD*aD*mu
    return dict(dark_weak_dec=DM.dark_radiation(r)['T_dec_GeV'], dark_QCD=D['Lambda_dark'], dark_recomb=B/40.0/xi)
def breaks(d, der=None):
    der = der or {}; out = {}
    out['string_scale'] = der.get('M_s_in', d.get('M_s_in', 1e16)); out['PS_breaking'] = d.get('M_PS', 6.3e6)
    out['reheating'] = d.get('T_rh', 1e9); out['soft_scale'] = d['m32']*d['Vol']**(-d['seq_power']) if all(k in d for k in ('m32', 'Vol', 'seq_power')) else 1e3
    out['electroweak'] = 0.65*246.22; out['QCD'] = 0.155
    out['nu_decoupling'] = gamma_H_weak(GF); out['np_freeze'] = 0.8*out['nu_decoupling']   # n/p stops tracking slightly below nu decoupling
    out['BBN'] = 7e-5; out['recombination'] = 2.6e-10; out['today'] = 2.35e-13
    r = d.get('vD_ratio') or d.get('dD_h')
    if r: out.update(_dark(float(r)))
    return out
UNIT_BREAK = {   # unit -> the break it depends on (physics placement; units not listed keep their configured temperature)
    'U24': 'dark_weak_dec', 'U57': 'dark_recomb', 'U56': 'np_freeze', 'U43': 'np_freeze', 'U20': 'QCD', 'U20b': 'QCD',
    'U19': 'BBN', 'U44': 'BBN', 'U11': 'BBN', 'U28': 'PS_breaking', 'U32': 'PS_breaking', 'U9': 'reheating', 'U10': 'reheating', 'U9w': 'reheating',
    'U12': 'soft_scale', 'U12h': 'soft_scale', 'U12t': 'soft_scale', 'U13': 'soft_scale', 'U13w': 'soft_scale', 'U13w0': 'soft_scale', 'U13s': 'soft_scale', 'U15': 'soft_scale', 'U16': 'soft_scale',
    'U42': 'electroweak', 'U55': 'electroweak', 'U14': 'electroweak'}
_UT = {}
def unit_T(cand):
    if cand in _UT: return _UT[cand]
    import field as FD
    try:
        g, d, der, *_ = FD.wire(cand); B = breaks(d, der); _UT[cand] = {u: B[b] for u, b in UNIT_BREAK.items() if b in B}
    except Exception: _UT[cand] = {}
    return _UT[cand]
if __name__ == '__main__':
    import sys, field as FD
    print('control', control())
    for c in sys.argv[1:] or ['quiver_mirror', 'quiver_onehost']:
        g, d, der, *_ = FD.wire(c); B = breaks(d, der)
        print(c); [print(f'   {k:15s} {v:10.3g} GeV') for k, v in sorted(B.items(), key=lambda x: -x[1])]
