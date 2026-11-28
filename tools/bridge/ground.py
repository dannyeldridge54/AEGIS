"""Ground-up pass, layers 0-2 (PREREG_D2304)."""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bridge as B
h = 1e-4
def E(x, y): return float(B.E32(complex(x, y)))
def d1(f, x, y): return (f(x + h, y) - f(x - h, y)) / (2 * h), (f(x, y + h) - f(x, y - h)) / (2 * h)
def d2(f, x, y):
    fxx = (f(x + h, y) - 2 * f(x, y) + f(x - h, y)) / h ** 2; fyy = (f(x, y + h) - 2 * f(x, y) + f(x, y - h)) / h ** 2
    fxy = (f(x + h, y + h) - f(x + h, y - h) - f(x - h, y + h) + f(x - h, y - h)) / (4 * h ** 2); return fxx, fyy, fxy
def V0(x, y):
    ex, ey = d1(E, x, y); e = E(x, y); return (4 / 9) * y ** 2 * (ex ** 2 + ey ** 2) / e ** 2
PTS = dict(rho=(0.5, math.sqrt(3) / 2), i=(0.0, 1.0))
def run():
    out = {}
    g1 = {k: y * math.hypot(*d1(E, x, y)) / E(x, y) for k, (x, y) in PTS.items()}; out['G1'] = dict(vals=g1, verdict='PASS' if max(g1.values()) < 1e-6 else 'FAIL')
    g2 = {}
    for k, (x, y) in PTS.items():
        fxx, fyy, _ = d2(E, x, y); g2[k] = (y * y * fxx / E(x, y), y * y * fyy / E(x, y))
    ok = abs(g2['rho'][0] - .375) < 1e-4 and abs(g2['rho'][1] - .375) < 1e-4 and abs(g2['i'][0] + .2196) < 1e-3 and abs(g2['i'][1] - .9696) < 1e-3
    out['G2'] = dict(vals=g2, verdict='PASS' if ok else 'FAIL')
    g3 = []
    for x, y in ((0.3, 1.1), (0.1, 2.0), (0.45, 0.95)):
        fxx, fyy, _ = d2(E, x, y); g3.append(abs(y * y * (fxx + fyy) - 0.75 * E(x, y)) / (0.75 * E(x, y)))
    out['G3'] = dict(rel_err=g3, verdict='PASS' if max(g3) < 1e-5 else 'FAIL')
    y = 1000.0; z = lambda yy: 2 * B.Z3 * yy ** 1.5 + 4 * B.Z2 * yy ** -0.5
    dl = (math.log(z(y + 1e-3)) - math.log(z(y - 1e-3))) / 2e-3; v = (4 / 9) * y * y * dl * dl; c = (1 - v) * y * y; ct = 16 * B.Z2 / (3 * B.Z3)
    vz = {k: V0(x, yy) for k, (x, yy) in PTS.items()}
    out['G4'] = dict(c=c, c_target=ct, V0_at=vz, verdict='PASS' if abs(c - ct) / ct < 0.005 and max(vz.values()) < 1e-10 else 'FAIL')
    g5 = {}
    hh = 2e-3
    for k, (x, yy) in PTS.items():
        f = V0; fxx = (f(x + hh, yy) - 2 * f(x, yy) + f(x - hh, yy)) / hh ** 2; fyy = (f(x, yy + hh) - 2 * f(x, yy) + f(x, yy - hh)) / hh ** 2
        fxy = (f(x + hh, yy + hh) - f(x + hh, yy - hh) - f(x - hh, yy + hh) + f(x - hh, yy - hh)) / (4 * hh ** 2)
        ev = np.linalg.eigvalsh(yy * yy * np.array([[fxx, fxy], [fxy, fyy]])); g5[k] = [float(ev[0]), float(ev[1])]
    iso = abs(g5['rho'][0] - g5['rho'][1]) / g5['rho'][1]; rat = g5['i'][1] / g5['i'][0]
    out['G5'] = dict(raw=g5, rho_isotropy=iso, i_ratio=rat, rho_over_quarter=g5['rho'][1] / 0.25, i_over_D2271=[g5['i'][0] / 0.0857, g5['i'][1] / 1.671],
                     verdict='PASS' if iso < 1e-3 and abs(rat - 19.5) / 19.5 < 0.01 else 'FAIL')
    P = B.RG.one_pass(); g = {t['id']: t for t in P['terms']}; pulls = {k: B.BL.lnL_term(g[k])[1] for k in ('n_s', 'r', 'running')}
    out['G6'] = dict(ours={k: g[k]['ours'] for k in pulls}, pulls=pulls, verdict='PASS' if all(abs(p) <= 2 for p in pulls.values()) else 'FAIL')
    json.dump(out, open(os.path.join(B.AEGIS, 'field_tests', 'results', 'd2304_ground_up.json'), 'w'), indent=1, default=float)
    for k, v in out.items(): print(k, v['verdict'], {a: b for a, b in v.items() if a != 'verdict'})
if __name__ == '__main__': run()
