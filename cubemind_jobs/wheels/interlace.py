"""C129 interlace map (lock PREREG_C129_INTERLACE): every note on one redshift axis, three models, where they line up and where they pull apart."""
import json, os, math, sys
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sound as SO, chronometer as CH
FS8 = [('6dFGS', 0.067, 0.423, 0.055), ('SDSS-MGS', 0.15, 0.490, 0.145), ('GAMA', 0.18, 0.360, 0.090), ('GAMA', 0.38, 0.440, 0.060), ('BOSS', 0.38, 0.497, 0.045),
       ('BOSS', 0.51, 0.458, 0.038), ('BOSS', 0.61, 0.436, 0.034), ('WiggleZ', 0.44, 0.413, 0.080), ('WiggleZ', 0.60, 0.390, 0.063), ('WiggleZ', 0.73, 0.437, 0.072),
       ('VIPERS', 0.80, 0.470, 0.080), ('FastSound', 1.40, 0.482, 0.116)]
from functools import lru_cache
@lru_cache(maxsize=4096)   # C228 speed: same (h, om, w0, wa) -> same growth solution (the LCDM reference was re-solved on every call)
def growth(h, om, w0, wa):
    Om = om/h/h; Or = 4.18e-5/h/h; Ol = 1 - Om - Or
    def E2(a): return Om*a**-3 + Or*a**-4 + Ol*a**(-3*(1 + w0 + wa))*math.exp(-3*wa*(1 - a))
    def dlnE(a):   # C228: analytic d ln E / d ln a (was a central difference)
        de = Ol*a**(-3*(1 + w0 + wa))*math.exp(-3*wa*(1 - a)); return 0.5*(-3*Om*a**-3 - 4*Or*a**-4 + de*(-3*(1 + w0 + wa) + 3*wa*a))/E2(a)
    def rhs(lna, y):
        a = math.exp(lna); D, Dp = y; return [Dp, -(2 + dlnE(a))*Dp + 1.5*Om*a**-3/E2(a)*D]
    a0 = 1e-3; s = solve_ivp(rhs, [math.log(a0), 0], [a0, a0], dense_output=True, method='LSODA', rtol=1e-8, atol=1e-11)   # C233 speed: LSODA x2.7, max rel err 1e-7 vs RK45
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

# ---------------- C131 dark-energy ping-pong across every tone (Danny) ----------------
DK = ['w0', 'wa', 'om', 'h']
def total(x):
    w0, wa, om, h = x
    if not (0.55 < h < 0.8 and 0.12 < om < 0.17 and -3 < w0 < 0.5 and -4 < wa < 2 and w0 + wa < 0): return 1e9, None
    N = notes_all(h, om, w0, wa); return sum(p*p for _, _, p in N), N
def pingpong(rounds=6):
    from scipy.optimize import minimize
    R = SO.REG(); thread = [-0.789, -0.355, R['omega_m'][0], 0.646]
    # data end: best over all 62 notes (seeds = thread, LCDM, C128 breath point)
    B = json.load(open(os.path.join(HERE, 'cloud_runs', 'C128_sound_quiver_mirror.json')))['breath']
    ends = []
    for x0 in (thread, [-1.0, 0.0, R['omega_m'][0], 0.678], [B['w0'], B['wa'], B['omega_m'], B['h']]):
        r = minimize(lambda x: total(x)[0], x0, method='Nelder-Mead', options=dict(maxiter=600, xatol=1e-4, fatol=1e-3)); ends.append(r)
    data = min(ends, key=lambda r: r.fun); cmin = data.fun; x = list(data.x); path = [dict(stroke='data end', x=list(x), chi2=cmin)]
    orders = [[0, 1, 2, 3], [1, 0, 3, 2], [2, 3, 0, 1], [3, 2, 1, 0]]          # compass: rotate the order each round
    for r in range(rounds):
        walls = {}
        for i in orders[r % 4]:
            lo, hi = 0.0, 1.0
            for _ in range(22):
                mid = (lo + hi)/2; t = list(x); t[i] = x[i] + mid*(thread[i] - x[i])
                if total(t)[0] <= cmin + 1.0: lo = mid
                else: hi = mid
            t = list(x); t[i] = x[i] + lo*(thread[i] - x[i]); tb = list(x); tb[i] = x[i] + min(1.0, hi + 1e-3)*(thread[i] - x[i])
            _, Nin = total(t); _, Nout = total(tb)
            if Nin and Nout:
                d = {n: pb*pb - pa*pa for (n, _, pa), (_, _, pb) in zip(Nin, Nout)}; walls[DK[i]] = sorted(d, key=lambda k: -d[k])[:3]
            x = t
        c, N = total(x); path.append(dict(stroke=f'{r + 1} toward the thread (order {[DK[i] for i in orders[r % 4]]})', x=list(x), chi2=c, walls=walls))
        # out stroke: re-relax to the data with the dials that are back at the thread held, others free
        held = [i for i in range(4) if abs(x[i] - thread[i]) < 1e-6]; free = [i for i in range(4) if i not in held]
        if free:
            def f(y):
                t = list(x)
                for k, i in enumerate(free): t[i] = y[k]
                return total(t)[0]
            rr = minimize(f, [x[i] for i in free], method='Nelder-Mead', options=dict(maxiter=300, xatol=1e-4, fatol=1e-3))
            if rr.fun < c:
                for k, i in enumerate(free): x[i] = rr.x[k]
        path.append(dict(stroke=f'{r + 1} back out to the data', x=list(x), chi2=total(x)[0]))
        if r >= 3 and max(abs(a - b) for a, b in zip(path[-1]['x'], path[-3]['x'])) < 1e-4: break
    return path, thread, cmin
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'pingpong':
    path, thread, cmin = pingpong()
    print(f'thread end: w0 {thread[0]}, wa {thread[1]}, omega_m {thread[2]}, h {thread[3]}  chi2 {total(thread)[0]:.1f}   data end chi2 {cmin:.1f} (62 notes)')
    for p in path:
        print(f"  {p['stroke']:58s} chi2 {p['chi2']:6.2f}  " + '  '.join(f'{k} {v:+.4f}' for k, v in zip(DK, p['x'])))
        if p.get('walls'): print('      walls: ' + '; '.join(f'{k}: {w}' for k, w in p['walls'].items()))
    x = path[-1]['x']; c, N = total(x); br = band_report(N)
    a_cross = 1 - (-1 - x[0])/x[1] if x[1] else None
    print(f"SETTLED: w0 {x[0]:.3f}  wa {x[1]:.3f}  omega_m {x[2]:.4f}  h {x[3]:.4f}  chi2 {c:.1f}/62" + (f"   w crosses -1 at z = {1/a_cross - 1:.2f}" if a_cross and 0 < a_cross < 1 else ''))
    for b in br: print(f"   {b['band']:22s} {b['n']:2d} notes  mean {b['mean']:+.2f}  chi2 {b['chi2']:5.1f}  {b['verdict']}")
    json.dump(dict(path=path, settled=dict(zip(DK, x)), chi2=c, bands=br), open(os.path.join(HERE, 'cloud_runs', 'C131_de_pingpong.json'), 'w'), indent=1, default=float)
