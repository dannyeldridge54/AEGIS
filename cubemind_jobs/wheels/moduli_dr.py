"""C186 the last reheating (lock PREREG_C186): the LVS volume modulus decays last; its decay fixes the visible/dark split and adds axion dark radiation.
Rates from arXiv:1208.3562 / 1403.6810 (Eq. 2.8)."""
import math, json, os
MP = 2.435e18; HERE = os.path.dirname(os.path.abspath(__file__))
def pref(g): return (43/7)*(10.75/g)**(1/3)
def c0_sf(c):   # C318: volume modulus -> squarks + sleptons (1511.05447 eq. 3.45): 90 real scalars, c = m_soft/m_Phi, open below c = 1/2
    return 90*(49/4)*c**4*math.sqrt(1 - 4*c*c) if 0 < c < 0.5 else 0.0
def chan(m32, Vol, p=1.0, quiver_higgs=0.0, nH_quiver=0.0, sfermion_channel=0.0):
    """C318 rails -> (nH, c_sf): Higgs pairs from the visible quiver (dark wall = its copy), soft-mass ratio c = m_soft/m_Phi = Vol^(1/2 - p)"""
    nH = quiver_higgs if (nH_quiver and quiver_higgs > 0) else 1.0
    return nH, (Vol**(0.5 - p) if sfermion_channel else 0.0)
def calc(m32, Vol, T_rh, z=1.0, nH=1.0, zD_ratio=1.0, nHD=None, g=106.75, c_sf=0.0):
    m = m32/math.sqrt(Vol); u = m**3/(48*math.pi*MP**2); nHD = nH if nHD is None else nHD
    Ga, Gv, Gd = u, (2*z*z*nH + c0_sf(c_sf))*u, 2*(zD_ratio*z)**2*nHD*u   # dark sfermions not added (their soft masses are not on the board)
    Td = (90/(math.pi**2*g))**0.25*math.sqrt((Ga + Gv + Gd)*MP)
    return dict(m_taub=m, T_d=Td, dN_axion=pref(g)*Ga/Gv, branching=Gd/Gv)
def control():
    p = pref(247/4); return dict(prefactor=p, ok=abs(p/3.43 - 1) < 0.01 and abs(calc(1e10, 1e4, 1e9, z=1.3)['dN_axion']*2*1.69/pref(106.75) - 1) < 1e-9)
def u60(m32, Vol, T_rh, knob_zGM=0.0, knob_zD=0.0, seq_power=1.0, quiver_higgs=0.0, nH_quiver=0.0, sfermion_channel=0.0, dark_higgs_pairs=-1.0):
    R = __import__('regcache').load(); N, sN = R['N_eff'][0], R['N_eff'][1]
    z = knob_zGM or 1.0; zr = knob_zD or 1.0; nH, csf = chan(m32, Vol, seq_power, quiver_higgs, nH_quiver, sfermion_channel); c = calc(m32, Vol, T_rh, z=z, nH=nH, zD_ratio=zr, c_sf=csf, nHD=(None if dark_higgs_pairs < 0 else dark_higgs_pairs))   # C429 DHIGGS
    pull = (3.044 + c['dN_axion'] - N)/sN; L = lambda p: 0.0 if abs(p) <= 2 else (1.0 if abs(p) <= 3 else 2.0)
    br = c['branching']; split = 0.0 if br <= 0.0067 else (1.0 if br <= 0.02 else 2.0)
    out = dict(m_taub=c['m_taub'], T_d_moduli=c['T_d'], dN_axion=c['dN_axion'], dark_split=br, light_moduli_axionDR=L(pull), light_moduli_split=split)
    out['light_moduli_last'] = 0.0 if c['T_d'] < T_rh else 2.0   # C199 (referee R9): OUT when the modulus decays before the inflaton reheating
    z_need = math.sqrt(max(pref(106.75)/max(N + 2*sN - 3.044, 1e-6) - c0_sf(csf), 0.0)/(2*nH)); out.update(z_needed=z_need, zD_ratio_needed=math.sqrt(0.0067), nH_used=nH, c_sf=csf, c0_sf=c0_sf(csf))
    return out
if __name__ == '__main__':
    import field as FD
    print('control', control())
    for cnd in ('quiver_mirror', 'quiver_onehost'):
        g, d, der, *_ = FD.wire(cnd); print(cnd, {k: (round(v, 4) if abs(v) > 1e-3 else v) for k, v in u60(d['m32'], d['Vol'], d['T_rh']).items()})

# ---- C187: the colour scale of the axion glow (one smooth decay, not bands) ----
BANDS = [('below red', 0.0, 1.65), ('red', 1.65, 2.0), ('orange-yellow', 2.0, 2.2), ('green', 2.2, 2.5), ('blue-indigo', 2.5, 2.9), ('violet', 2.9, 3.1), ('near-UV', 3.1, 6.0), ('beyond UV', 6.0, 1e4)]
def E_star(m, Td, g=106.75): return (m/2)*(2.348e-13/Td)*(3.91/g)**(1/3)*1e9   # eV
def colour_shares(Es):
    from scipy.integrate import quad
    f = lambda E: E**1.5*math.exp(-(E/Es)**1.5); tot = quad(f, 0, 50*Es, limit=200)[0]
    return {n: quad(f, lo, min(hi, 50*Es), limit=200)[0]/tot if lo < 50*Es else 0.0 for n, lo, hi in BANDS}
def colour_control():
    import numpy as np
    s = colour_shares(2.0); E = np.linspace(0.05, 8, 20000); y = E**1.5*np.exp(-(E/2.0)**1.5)
    return dict(ok=abs(sum(s.values()) - 1) < 1e-6 and abs(E[np.argmax(y)]/2.0 - 1) < 0.01)
def u61(m32, Vol, T_rh, knob_zGM=0.0, knob_zD=0.0):
    c = calc(m32, Vol, T_rh, z=knob_zGM or 1.0, zD_ratio=knob_zD or 1.0); Es = E_star(c['m_taub'], c['T_d']); s = colour_shares(Es)
    return dict(E_star_eV=Es, **{'share_' + n.replace(' ', '_').replace('-', '_'): v for n, v in s.items()})
