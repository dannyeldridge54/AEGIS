"""D2487: SU(2) D-term along the roll added to the two-field run (PREREG_D2487)."""
import json, math, time
src = open('tools/bridge/two_field_ns_r.py').read().split("\nres = {}")[0]
assert src.count("R(u) * K * (s - SSTAR)**2") == 2
src = src.replace("def V(u, s): f = float(FSu(u)); return f + pc * f * s**-3 + hh * FT(s) + R(u) * K * (s - SSTAR)**2",
                  "def V(u, s): f = float(FSu(u)); return f + pc * f * s**-3 + hh * FT(s) + R(u) * K * (s - SSTAR)**2 + VD(u)")
src = src.replace("Vu = fp * (1 + pc * s**-3) + dR(u) * K * (s - SSTAR)**2", "Vu = fp * (1 + pc * s**-3) + dR(u) * K * (s - SSTAR)**2 + dVD(u)")
assert '+ VD(u)' in src and '+ dVD(u)' in src
B = 0.5; VINF = 4.63e15**4; INV_G2 = 25/(4*math.pi)
def theta(c, y):
    rho = math.sqrt(3)*y/2; P, Q, U, V = c
    return math.atan2((P - Q)/(2*rho) - (U + V + B*(P + Q)), (P + Q) - (2*rho/3)*(V - U + B*(Q - P)))
out = {}
for c in ((4, -2, 6, -3), (7, 1, 0, 0)):
    A = INV_G2*(1e16)**4/(8*math.pi**2*VINF)
    ns = {'__name__': 'm', 'VD': (lambda u, c=c, A=A: A*theta(c, math.exp(u))**2)}
    ns['dVD'] = (lambda u, f=ns['VD']: (f(u + 1e-5) - f(u - 1e-5))/2e-5)
    exec(src, ns)
    t0 = time.time(); o = ns['run'](True, True, ak=math.pi); o['seconds'] = time.time() - t0; o['A'] = A; out[str(c)] = o; print(c, o, flush=True)
    json.dump(out, open('field_tests/results/d2487_dterm.json', 'w'), indent=1, default=float)
ref = json.load(open('field_tests/results/d2454_akpi.json'))['nsr_pi']
for k, o in out.items():
    sh = {N: dict(dns=o[N]['n_s'] - ref[N]['n_s'], dr=o[N]['r']/ref[N]['r'] - 1) for N in ('N50', 'N55')}
    o['shift_vs_D2454_pi'] = sh; o['verdict'] = 'SAFE' if all(abs(v['dns']) < 0.0015 and abs(v['dr']) < 0.10 for v in sh.values()) else 'UNSAFE'
json.dump(out, open('field_tests/results/d2487_dterm.json', 'w'), indent=1, default=float)
for k, o in out.items(): print(k, o['verdict'], o['shift_vs_D2454_pi'])
