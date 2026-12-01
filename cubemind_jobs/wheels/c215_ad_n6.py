"""C215 (lock PREREG_C215): AD along an n = 6 flat direction after the volume-modulus dilution."""
import json, math, os
import field as FD, moduli_dr as MD
HERE = os.path.dirname(os.path.abspath(__file__)); MP = 2.435e18
P = lambda d: 0.0 if d > 1 else 1 - 2/math.pi*math.asin(d)
def yld(n, m, T): ph = (m*MP**(n - 3))**(1/(n - 2)); return (8/23)*T*ph*ph/(4*m*MP*MP), ph
print('check n=4 reduces to adgen hand form (8/23) T M/(4 MP^2) with M = MP:', abs(yld(4, 1e3, 1e6)[0]/((8/23)*1e6*MP/(4*MP*MP)) - 1) < 1e-12)
for c in ('quiver_onehost', 'quiver_mirror'):
    g, d, *_ = FD.wire(c, quiet=True); st = json.load(open(os.path.join(HERE, 'cloud_runs', f'C191_fitall_{c}.json')))['state']; zf = st.get('knob_zGM', 7.0)
    m = d['m32']*d['Vol']**(-d['seq_power'])
    for tag, z in (('z=1', 1.0), (f'fit z={zf:.3g}', zf)):
        Td = MD.calc(d['m32'], d['Vol'], d['T_rh'], z=z)['T_d']; T = min(d['T_rh'], Td); y, ph = yld(6, m, T); dn = 8.7e-11/y
        lt = 'IN' if P(dn) >= 0.1 and P(5*dn) >= 0.1 else ('EDGE' if P(dn) >= 0.1 else 'OUT')
        print(c, tag, f'm_soft {m:.3g} T_R {T:.3g} phi_osc {ph:.3g} (<MP {ph < MP}) Y(d=1) {y:.3g} delta_needed {dn:.3g} P {P(dn):.3f} P(x1/5) {P(5*dn):.3f}', lt)
