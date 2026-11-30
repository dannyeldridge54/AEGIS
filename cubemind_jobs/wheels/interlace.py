"""C129 interlace map (lock PREREG_C129_INTERLACE): every note on one redshift axis, three models, where they line up and where they pull apart."""
import json, os, math, sys
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sound as SO, chronometer as CH
FS8 = [('6dFGS', 0.067, 0.423, 0.055), ('SDSS-MGS', 0.15, 0.490, 0.145), ('GAMA', 0.18, 0.360, 0.090), ('GAMA', 0.38, 0.440, 0.060), ('BOSS', 0.38, 0.497, 0.045),
       ('BOSS', 0.51, 0.458, 0.038), ('BOSS', 0.61, 0.436, 0.034), ('WiggleZ', 0.44, 0.413, 0.080), ('WiggleZ', 0.60, 0.390, 0.063), ('WiggleZ', 0.73, 0.437, 0.072),
       ('VIPERS', 0.80, 0.470, 0.080), ('FastSound', 1.40, 0.482, 0.116)]
def growth(h, om, w0, wa):
    Om = om/h/h; Or = 4.18e-5/h/h; Ol = 1 - Om - Or
    def E2(a): return Om*a**-3 + Or*a**-4 + Ol*a**(-3*(1 + w0 + wa))*math.exp(-3*wa*(1 - a))
    def dlnE(a, e=1e-5): return (math.log(E2(a*(1 + e))) - math.log(E2(a*(1 - e))))/(4*e)    # d ln E / d ln a
    def rhs(lna, y):
        a = math.exp(lna); D, Dp = y; return [Dp, -(2 + dlnE(a))*Dp + 1.5*Om*a**-3/E2(a)*D]
    a0 = 1e-3; s = solve_ivp(rhs, [math.log(a0), 0], [a0, a0], dense_output=True, rtol=1e-8, atol=1e-11)
    return lambda z: s.sol(math.log(1/(1 + z)))
def fs8_notes(h, om, w0, wa):
    G = growth(h, om, w0, wa); GL = growth(0.6736, 0.1430, -1.0, 0.0)
    s80 = 0.8111*G(0)[0]/GL(0)[0]          # same normalisation at z = 1000 (both start D = a)
    out = []
    for n, z, v, s in FS8:
        D, Dp = G(z); val = s80*Dp/G(0)[0]; out.append((f'growth {n} z{z}', z, (val - v)/s))
    return out
def notes_all(h, om, w0, wa):
    R = SO.REG(); ob = R['omega_b'][0]; N = []
    for n, z, _, _, _, _, _, _ in SO.DESI: pass
    zs = {d[0]: d[1] for d in SO.DESI}
    for name, p, _, _ in SO.notes(h, om, ob, w0, wa):
        key = name.split(' ')[0]; N.append(('DESI ' + name if key in zs else name, zs.get(key, 1089.9), p))
    for z, H, s in CH.CC: N.append((f'chronometer z{z}', z, (100*h*CH.E(z, h, w0, wa, om) - H)/s))
    N += fs8_notes(h, om, w0, wa)
    N.append(('BBN Y_p', 1e9, (0.2474 - R['Y_p'][0])/math.hypot(R['Y_p'][1], 0.0003)))      # SBBN at Planck omega_b (inherited value 0.2474)
    N.append(('N_eff (CMB+BBN)', 1e9, (3.044 - R['N_eff'][0])/R['N_eff'][1]))
    N.append(('G drift (lunar ranging, today)', 0.0, (0 - 7.1e-14)/7.6e-14))
    return N
BANDS = [('today', 0, 0.05), ('near (z 0.05-0.5)', 0.05, 0.5), ('middle (z 0.5-1)', 0.5, 1.0), ('far (z 1-2.5)', 1.0, 2.5), ('recombination', 1000, 1200), ('first minutes', 1e8, 1e10)]
def band_report(N):
    out = []
    for nm, lo, hi in BANDS:
        ps = [p for _, z, p in N if lo <= z < hi]
        if not ps: continue
        pos = [p for p in ps if p > 2]; neg = [p for p in ps if p < -2]
        cons = 'consonant' if not pos and not neg else ('dissonant (pulls apart)' if pos and neg else 'off-key one way')
        out.append(dict(band=nm, n=len(ps), mean=float(np.mean(ps)), spread=float(np.std(ps)), chi2=float(sum(p*p for p in ps)), verdict=cons))
    return out
if __name__ == '__main__':
    R = SO.REG(); om = R['omega_m'][0]
    B = json.load(open(os.path.join(HERE, 'cloud_runs', 'C128_sound_quiver_mirror.json')))['breath']
    models = {'thread (inherited -0.789, -0.355)': (0.646, om, -0.789, -0.355), 'LCDM': (0.678, om, -1.0, 0.0), 'breath point (C128)': (B['h'], B['omega_m'], B['w0'], B['wa'])}
    res = {}
    for tag, (h, o, w0, wa) in models.items():
        N = notes_all(h, o, w0, wa); br = band_report(N); res[tag] = dict(bands=br, total_chi2=sum(p*p for _, _, p in N), n=len(N))
        print(f'{tag}: total chi2 {res[tag]["total_chi2"]:.1f} over {len(N)} notes')
        for b in br: print(f"   {b['band']:22s} {b['n']:2d} notes  mean pull {b['mean']:+.2f}  spread {b['spread']:.2f}  chi2 {b['chi2']:6.1f}  {b['verdict']}")
        res[tag]['growth'] = [(n, round(p, 2)) for n, z, p in N if n.startswith('growth')]
    print('growth notes at the breath point:', res['breath point (C128)']['growth'])
    print('growth notes on LCDM:', res['LCDM']['growth'])
    json.dump(res, open(os.path.join(HERE, 'cloud_runs', 'C129_interlace.json'), 'w'), indent=1)
def u51(w0_thread, wa_thread):
    R = SO.REG(); ps = [p for _, _, p in fs8_notes(0.646, R['omega_m'][0], w0_thread, wa_thread)]; c = sum(p*p for p in ps)
    g = (0 - 7.1e-14)/7.6e-14
    return dict(chi2_growth=c, pull_G_drift=g, light_growth=0.0 if c/len(ps) <= 1.5 else (1.0 if c/len(ps) <= 2 else 2.0), light_G_drift=0.0 if abs(g) <= 2 else 2.0)
