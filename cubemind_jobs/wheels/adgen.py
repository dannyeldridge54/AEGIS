"""C155 (PREREG_C155_AFFLECK_DINE): Affleck-Dine leptogenesis along L Hu. ad(T_R, m_soft, M_N) -> required m_nu1, validity."""
import math
import json as _j, os as _o
MP = 2.435e18; VU = 174.0
TARGET = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'data_registry.json')))['eta_B'][0]/7.04   # C160: n_B/s from the registry 'eta_B'
def ad(T_R, m_soft, M_N=None, delta=1.0, mu=None, y_nu1=None):
    """C155 D1: V1 is y_nu1^2 > m_soft/mu (lightest-flavour heavy partner); M_N kept only for the old proxy"""
    m1 = 1e-9*1.0e-10*delta*(T_R/1e6)/TARGET          # eV, FHY normalisation solved for m_nu1
    M_eff = VU**2/(m1*1e-9)
    hand = (8/23)*delta*T_R*M_eff/(4*MP**2)           # cross-check: should be ~TARGET within ~5x
    phi = math.sqrt(m_soft*M_eff)
    y_min = math.sqrt(m_soft/mu) if mu else None
    V = dict(V1=(y_nu1 is not None and y_min is not None and y_nu1 > y_min), V2=phi < MP, V3=T_R < phi)
    if y_nu1 is not None and mu and M_N:   # C156: lightest neutrino from the string scale; CP factor needed
        m1_pred = (y_nu1*VU)**2*mu/M_N**2*1e9; dl = m1_pred/m1; V['V4'] = dl <= 1.0
    else: m1_pred, dl = None, None
    return dict(m_nu1_pred_eV=m1_pred, delta_needed=dl, y_nu1_min=y_min, m_nu1_max_eV=m1, M_eff=M_eff, phi_osc=phi, hand_over_target=hand/TARGET, valid=all(V.values()) and 'V4' in V, **V)
def control():
    # FHY benchmark: T_R = 1e6, m_nu1 = 1e-9 eV, delta 1 -> n_B/s 1e-10 => required m1 at target = 1.15e-9
    r = ad(1e6, 1e3, mu=1e5, y_nu1=1.0); return dict(PASS=abs(r['m_nu1_max_eV'] - 1.149e-9) < 1e-11 and 0.2 < r['hand_over_target'] < 5, r=r)
if __name__ == '__main__':
    print(control())
    import field as FD
    for c in ('quiver_onehost', 'quiver_mirror'):
        g, d, *_ = FD.wire(c); Ms = d['m32']*d['Vol']**(-d['seq_power']); print(c, {k: (f'{v:.3g}' if isinstance(v, float) else v) for k, v in ad(d['T_rh'], Ms, mu=d['m32']/d['Vol']**0.5).items()}, 'T_R %.3g M_soft %.3g M_N %.3g' % (d['T_rh'], Ms, d['M_PS']))
