"""C214 (lock PREREG_C214): non-thermal leptogenesis from the volume modulus decay phi -> N N."""
import json, math, os
import field as FD, moduli_dr as MD
HERE = os.path.dirname(os.path.abspath(__file__)); MATM, V = 0.05e-9, 174.0
def ymax(m, Td, z):
    best = 0.0
    for i in range(400):
        M1 = Td*(m/2/Td)**((i + 1)/400)
        if M1 <= Td: continue
        eps = 3*M1*MATM/(16*math.pi*V*V); br = (M1/m)**2/(2*z*z); best = max(best, (28/79)*1.5*br*eps*Td/m)
    return best
for c in ('quiver_onehost', 'quiver_mirror'):
    g, d, *_ = FD.wire(c, quiet=True); st = json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{c}.json')))['state']; zf = st.get('knob_zGM', 7.0)
    for tag, z in (('rest z=1', 1.0), (f'fit z={zf:.3g}', zf)):
        k = MD.calc(d['m32'], d['Vol'], d['T_rh'], z=z); m, Td = k['m_taub'], k['T_d']; y = ymax(m, Td, z)
        lt = 'IN' if y >= 8.7e-11 else ('EDGE' if 10*y >= 8.7e-11 else 'OUT')
        print(c, tag, f'm_phi {m:.3g} T_d {Td:.3g} Y_max {y:.3g} (need 8.7e-11, short x{8.7e-11/max(y,1e-300):.3g})', lt)
