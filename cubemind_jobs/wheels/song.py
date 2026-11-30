"""The cosmic song (C132, lock PREREG_C132_SONG): every late-universe note played at once, with the standard tests.
  notes   SN (Pantheon+ full cov), CMB distance priors, DESI DR2, chronometers, growth, lensing S8, H0
  tests   best fits (LCDM / w0waCDM / thread), Laplace errors, AIC/BIC, leave-one-family-out, injection-recovery, H0 tension
python song.py [fit|tests|all]   -> cloud_runs/C132_song.json"""
import json, os, sys, math
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sound as SO, chronometer as CH, interlace as IL
C = 299792.458; PAN = '/home/claude/data_ext/pantheon'
USE_CAMB = os.environ.get('SONG_CAMB', '1') == '1'   # C143: Boltzmann code by default
# ---------------- data ----------------
def load_sn_des():   # C157: DES-SN5YR Dovekie (github des-science/DES-SN5YR), inverse STAT+SYS covariance, offset marginalised the same way
    import csv; D = '/home/claude/data_ext/desy5/DES-SN5YR/4_DISTANCES_COVMAT'
    L_ = [l.split() for l in open(f'{D}/DES-Dovekie_HD.csv') if l.startswith(('VARNAMES', 'SN:'))]; hd = L_[0][1:]; rows = [dict(zip(hd, r[1:])) for r in L_[1:]]
    z = np.array([float(r['zHD']) for r in rows]); zh = np.array([float(r['zHEL']) for r in rows]); m = np.array([float(r['MU']) for r in rows])
    d = np.load(f'{D}/STAT+SYS.npz'); n = int(d[d.files[0]][0]); Ci = np.zeros((n, n)); Ci[np.triu_indices(n)] = d[d.files[1]]; il = np.tril_indices(n, -1); Ci[il] = Ci.T[il]
    keep = z > 0; Ci = Ci[np.ix_(keep, keep)]; Ck = np.linalg.inv(Ci)
    return dict(z=z[keep], zh=zh[keep], m=m[keep], C=Ck, Ci=Ci, e1=Ci.sum(), L=np.linalg.cholesky(Ck))
def load_sn():
    if os.environ.get('SONG_SN') == 'desy5': return load_sn_des()

    cols = open(f'{PAN}/PantheonPlus.dat').readline().split(); rows = [l.split() for l in open(f'{PAN}/PantheonPlus.dat').readlines()[1:]]
    iz, im, ic = cols.index('zHD'), cols.index('m_b_corr'), cols.index('IS_CALIBRATOR'); izh = cols.index('zHEL')
    raw = open(f'{PAN}/PantheonPlus_STATSYS.cov').read().split(); n = int(raw[0]); Cv = np.array(raw[1:], float).reshape(n, n)
    keep = [i for i, r in enumerate(rows) if float(r[iz]) > 0.01 and r[ic] == '0']
    z = np.array([float(rows[i][iz]) for i in keep]); zh = np.array([float(rows[i][izh]) for i in keep]); m = np.array([float(rows[i][im]) for i in keep])
    Ck = Cv[np.ix_(keep, keep)]; Ci = np.linalg.inv(Ck)
    return dict(z=z, zh=zh, m=m, C=Ck, Ci=Ci, e1=Ci.sum(), L=np.linalg.cholesky(Ck))
CMBP = dict(mean=np.array([1.7493, 301.462, 0.02239]), sig=np.array([0.00465, 0.0895, 0.00015]), corr=np.array([[1, 0.47, -0.66], [0.47, 1, -0.34], [-0.66, -0.34, 1]]))
CMBP['C'] = CMBP['corr']*np.outer(CMBP['sig'], CMBP['sig']); CMBP['Ci'] = np.linalg.inv(CMBP['C'])
LENS = [('DES Y6', 0.789, 0.012), ('KiDS-Legacy', 0.815, 0.0185)]   # C157: DES Y3 -> Y6 (2601.14559), as the registry
H0N = [('SH0ES', 73.04, 1.04), ('CCHP JWST', 69.96, 1.53)]
# ---------------- cosmology on a grid ----------------
OG = 2.469e-5
def cosmo(w0, wa, om, ob, h, amp=None):
    Or = OG*(1 + 0.2271*3.046)/h/h; Om = om/h/h; Ol = 1 - Om - Or
    if amp is not None:                       # C136: the reverse thread as a field (thread.py), starting height amp
        import thread as TH; E, _ = TH.E_of(amp, Om, Or)
    else:
        def E(z):
            a = 1/(1 + z); return np.sqrt(Om*(1 + z)**3 + Or*(1 + z)**4 + Ol*a**(-3*(1 + w0 + wa))*np.exp(-3*wa*(1 - a)))
    zg = np.concatenate([np.linspace(0, 3, 3001), np.geomspace(3.001, 1200, 3000)])
    inv = 1/E(zg); chi = np.concatenate([[0], np.cumsum(0.5*(inv[1:] + inv[:-1])*np.diff(zg))])*C/(100*h)
    DM = lambda z: np.interp(z, zg, chi); DH = lambda z: C/(100*h)/E(z)
    return E, DM, DH
def zstar_hs(om, ob):
    g1 = 0.0783*ob**-0.238/(1 + 39.5*ob**0.763); g2 = 0.560/(1 + 21.1*ob**1.81)
    return 1048*(1 + 0.00124*ob**-0.738)*(1 + g1*om**g2)
def zstar(om, ob):   # C135 (deviation 1, revised): Hu-Sugiyama z*, as the Chen-Huang-Wang priors use
    return zstar_hs(om, ob)
RS_CAL = None
def rs(z, om, ob, h, E):
    a = np.geomspace(1e-8, 1/(1 + z), 4000); zz = 1/a - 1; Rb = 3*ob/(4*OG)*a
    cs = C/np.sqrt(3*(1 + Rb)); f = cs/(100*h*E(zz))/(a*a)
    return float(np.sum(0.5*(f[1:] + f[:-1])*np.diff(a)))*rs_cal()
def rs_cal():   # C135 calibration (deviation 1): early-neutrino treatment; Planck LCDM must give r_s* = 144.43 Mpc (Planck 2018)
    global RS_CAL
    if RS_CAL is None:
        RS_CAL = 1.0; E, DMf, _ = cosmo(-1.0, 0.0, 0.1430, 0.02237, 0.6736); zs = zstar_hs(0.1430, 0.02237)
        RS_CAL = (math.pi*DMf(zs)/301.471)/rs(zs, 0.1430, 0.02237, 0.6736, E)     # Planck LCDM must reproduce the prior's own l_A
    return RS_CAL
def _early(ob, oc, H, w0, wa):   # C164 speed: early-universe numbers from the CAMB grid where dark energy cannot act before recombination (w0 + wa <= -0.5,
    # checked: <= 1e-5, 30x below Planck's error on l_A); everywhere else CAMB directly
    if w0 + wa <= -0.5:
        import boltz_grid as BG; g = BG.derived(ob, oc)
        if g: return g
    import boltz as BZ; return BZ.derived(round(ob, 6), round(oc, 6), round(H, 4), round(w0, 4), round(wa, 4))
def chi_families(p, SN, only=None, mock=None):
    amp = p[5] if len(p) > 5 else None; w0, wa, om, ob, h = p[:5]
    if not (0.5 < h < 0.85 and 0.10 < om < 0.20 and 0.018 < ob < 0.027 and -3 < w0 < 0.5 and -5 < wa < 3 and w0 + wa < 0): return None
    if amp is not None:
        if not (0 < amp < 1): return None
        try:
            import thread as TH; _, info = TH.E_of(amp, om/h/h, OG*(1 + 0.2271*3.046)/h/h)
            if not info['viable']: return None
            w0, wa = info['w0'], info['wa_eff']          # growth/lensing use the thread's CPL-equivalent (labelled approximation)
        except Exception: return None
    E, DM, DH = cosmo(w0, wa, om, ob, h, amp); out = {}; M = mock or {}
    fam = only or ('SN', 'CMB', 'DESI', 'CC', 'GROWTH', 'LENSING', 'H0')
    if 'SN' in fam:
        mu = 5*np.log10((1 + SN['zh'])*DM(SN['z'])) + 25; d = M.get('SN', SN['m']) - mu
        a = d @ SN['Ci'] @ d; b = d @ SN['Ci'].sum(1); out['SN'] = float(a - b*b/SN['e1'])
    if 'CMB' in fam:
        if USE_CAMB:        # C143: z* and r_s* from CAMB (Boltzmann), not Hu-Sugiyama + calibration
            bz = _early(ob, om - ob - 0.00064, 100*h, w0, wa)
            zs, rsv = bz['zstar'], bz['rstar']
        else: zs = zstar(om, ob); rsv = None
        dm = DM(zs); v = np.array([math.sqrt(om)*100/C*dm, math.pi*dm/(rsv if rsv else rs(zs, om, ob, h, E)), ob])
        d = M.get('CMB', CMBP['mean']) - v; out['CMB'] = float(d @ CMBP['Ci'] @ d)
    if 'DESI' in fam:
        if USE_CAMB:
            rd = _early(ob, om - ob - 0.00064, 100*h, w0, wa)['rdrag']
        else: rd = 55.154*math.exp(-72.3*(0.00064 + 0.0006)**2)/((om - 0.00064)**0.25351*ob**0.12807)
        c = 0.0; md = M.get('DESI')
        for j, (name, z, kind, A, sa, B, sb, r) in enumerate(SO.DESI):
            if kind == 'V':
                t = (z*DM(z)**2*DH(z))**(1/3)/rd; A_ = md[j][0] if md else A; c += ((t - A_)/sa)**2
            else:
                A_, B_ = (md[j] if md else (A, B)); v = np.array([DM(z)/rd - A_, DH(z)/rd - B_]); Cv = np.array([[sa*sa, r*sa*sb], [r*sa*sb, sb*sb]])
                c += float(v @ np.linalg.solve(Cv, v))
        out['DESI'] = c
    if 'CC' in fam:
        Hs = M.get('CC', [x[1] for x in CH.CC]); out['CC'] = float(sum(((100*h*E(z) - H)/s)**2 for (z, _, s), H in zip(CH.CC, Hs)))
    if 'GROWTH' in fam or 'LENSING' in fam:
        G = IL.growth(h, om, w0, wa); GL = IL.growth(0.6736, 0.1430, -1.0, 0.0); s80 = 0.8111*G(0)[0]/GL(0)[0]
        if 'GROWTH' in fam:
            fs = M.get('GROWTH', [x[2] for x in IL.FS8]); out['GROWTH'] = float(sum(((s80*G(z)[1]/G(0)[0] - v)/s)**2 for (_, z, _, s), v in zip(IL.FS8, fs)))
        if 'LENSING' in fam:
            S8 = s80*math.sqrt(om/h/h/0.3); ls = M.get('LENSING', [x[1] for x in LENS]); out['LENSING'] = float(sum(((S8 - v)/s)**2 for (_, _, s), v in zip(LENS, ls)))
    if 'H0' in fam:
        hs = M.get('H0', [x[1] for x in H0N]); out['H0'] = float(sum(((100*h - v)/s)**2 for (_, _, s), v in zip(H0N, hs)))
    return out
MODELS = {'LCDM': (lambda q: (-1.0, 0.0, q[0], q[1], q[2]), [0.143, 0.0224, 0.68]),
          'w0waCDM': (lambda q: (q[3], q[4], q[0], q[1], q[2]), [0.143, 0.0224, 0.66, -0.6, -1.2]),
          'thread': (lambda q: (-0.789, -0.355, q[0], q[1], q[2]), [0.143, 0.0224, 0.66]),
          'thread_field': (lambda q: (-1.0, 0.0, q[0], q[1], q[2], q[3]), [0.142, 0.0225, 0.68, 0.1])}
def total(model, q, SN, only=None, mock=None):
    f = chi_families(MODELS[model][0](q), SN, only, mock); return (sum(f.values()) if f else 1e12), f
def _warm(model, only, mock):   # C167: start from the last best answer for this model and SN set (full fits only)
    if only or mock or x0_off(): return None
    fn = os.path.join(HERE, 'cloud_runs', 'C132_song.json' if os.environ.get('SONG_SN') != 'desy5' else 'C157_song_desy5.json')
    try: b = json.load(open(fn))['fits'][model]['best']; return [b[n] for n in NAMES[model]]
    except Exception: return None
def x0_off(): return os.environ.get('SONG_COLD') == '1'
def fit(model, SN, only=None, mock=None, x0=None):
    best = None; w = _warm(model, only, mock) if x0 is None else None
    starts = ([x0] if x0 is not None else []) + ([w] if w is not None else [MODELS[model][1]])   # warm start replaces the cold start when a last answer exists
    for start in starts:
        r = minimize(lambda q: total(model, q, SN, only, mock)[0], start, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-6, fatol=1e-4))
        r = minimize(lambda q: total(model, q, SN, only, mock)[0], r.x, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-7, fatol=1e-5))
        if best is None or r.fun < best.fun: best = r
    return best
def laplace(model, q, SN, only=None):
    n = len(q); H = np.zeros((n, n)); f0 = total(model, q, SN, only)[0]; st = np.maximum(np.abs(q)*1e-3, 1e-5)
    for i in range(n):
        for j in range(i, n):
            def f(di, dj):
                t = np.array(q, float); t[i] += di; t[j] += dj; return total(model, t, SN, only)[0]
            if i == j: H[i, i] = (f(st[i], 0) - 2*f0 + f(-st[i], 0))/st[i]**2
            else: H[i, j] = H[j, i] = (f(st[i], st[j]) - f(st[i], -st[j]) - f(-st[i], st[j]) + f(-st[i], -st[j]))/(4*st[i]*st[j])
    cov = np.linalg.inv(H/2); return np.sqrt(np.clip(np.diag(cov), 0, None))
NAMES = dict(LCDM=['omega_m', 'omega_b', 'h'], w0waCDM=['omega_m', 'omega_b', 'h', 'w0', 'wa'], thread=['omega_m', 'omega_b', 'h'], thread_field=['omega_m', 'omega_b', 'h', 'amp'])
def run_fits(SN):
    res = {}; N = len(SN['z']) + 3 + 13 + 33 + 12 + 2 + 2
    for m in MODELS:
        r = fit(m, SN); err = laplace(m, r.x, SN); _, fam = total(m, r.x, SN); k = len(r.x)
        res[m] = dict(chi2=r.fun, k=k, N=N, AIC=r.fun + 2*k, BIC=r.fun + k*math.log(N), best=dict(zip(NAMES[m], r.x)), err=dict(zip(NAMES[m], err)), families=fam)
        print(f"{m:8s} chi2 {r.fun:8.1f}  k {k}  AIC {r.fun + 2*k:8.1f}  BIC {r.fun + k*math.log(N):8.1f}   " + '  '.join(f'{n} {v:.4f}+-{e:.4f}' for n, v, e in zip(NAMES[m], r.x, err)))
        print('           families: ' + '  '.join(f'{k_} {v:.1f}' for k_, v in fam.items()))
    w = res['w0waCDM']['best']
    if w['wa']: print(f"  w0waCDM: w crosses -1 at z = {1/(1 - (-1 - w['w0'])/w['wa']) - 1:.2f}" if 0 < 1 - (-1 - w['w0'])/w['wa'] < 1 else '  no crossing')
    return res
def loo(SN, base):
    fams = ('SN', 'CMB', 'DESI', 'CC', 'GROWTH', 'LENSING', 'H0'); out = {}
    for f in fams:
        keep = tuple(x for x in fams if x != f); r = fit('w0waCDM', SN, only=keep, x0=base); out[f] = dict(w0=r.x[3], wa=r.x[4], h=r.x[2], om=r.x[0])
        print(f'  drop {f:8s}: w0 {r.x[3]:+.3f}  wa {r.x[4]:+.3f}  h {r.x[2]:.4f}  omega_m {r.x[0]:.4f}')
    return out
def inject(SN, truth_q, trials=5, seed=11):
    rng = np.random.default_rng(seed); p = MODELS['w0waCDM'][0](truth_q); w0, wa, om, ob, h = p; E, DM, DH = cosmo(w0, wa, om, ob, h); out = []
    rd = 55.154*math.exp(-72.3*(0.00064 + 0.0006)**2)/((om - 0.00064)**0.25351*ob**0.12807)
    G = IL.growth(h, om, w0, wa); GL = IL.growth(0.6736, 0.1430, -1.0, 0.0); s80 = 0.8111*G(0)[0]/GL(0)[0]; S8 = s80*math.sqrt(om/h/h/0.3)
    zs = zstar(om, ob); dm = DM(zs); cmb = np.array([math.sqrt(om)*100/C*dm, math.pi*dm/rs(zs, om, ob, h, E), ob])
    err = laplace('w0waCDM', truth_q, SN)
    for t in range(trials):
        M = {}
        mu = 5*np.log10((1 + SN['zh'])*DM(SN['z'])) + 25 - 19.25; M['SN'] = mu + SN['L'] @ rng.normal(size=len(mu))
        M['CMB'] = cmb + np.linalg.cholesky(CMBP['C']) @ rng.normal(size=3)
        md = []
        for name, z, kind, A, sa, B, sb, r in SO.DESI:
            if kind == 'V': md.append(((z*DM(z)**2*DH(z))**(1/3)/rd + sa*rng.normal(),))
            else:
                Cv = np.array([[sa*sa, r*sa*sb], [r*sa*sb, sb*sb]]); e = np.linalg.cholesky(Cv) @ rng.normal(size=2); md.append((DM(z)/rd + e[0], DH(z)/rd + e[1]))
        M['DESI'] = md; M['CC'] = [100*h*E(z) + s*rng.normal() for z, _, s in CH.CC]
        M['GROWTH'] = [s80*G(z)[1]/G(0)[0] + s*rng.normal() for _, z, _, s in IL.FS8]; M['LENSING'] = [S8 + s*rng.normal() for _, _, s in LENS]
        M['H0'] = [100*h + s*rng.normal() for _, _, s in H0N]
        r = fit('w0waCDM', SN, mock=M, x0=truth_q); pulls = (r.x - np.array(truth_q))/err
        out.append(dict(fit=list(r.x), pulls=list(pulls))); print(f'  mock {t + 1}: ' + '  '.join(f'{n} {pp:+.2f} sigma' for n, pp in zip(NAMES['w0waCDM'], pulls)))
    allp = np.array([o['pulls'] for o in out]); print('  recovery: mean pull ' + '  '.join(f'{n} {m:+.2f}' for n, m in zip(NAMES['w0waCDM'], allp.mean(0))) + '   rms ' + f'{np.sqrt((allp**2).mean()):.2f} (honest machine: ~1)')
    return out
if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'thread':
    SN = load_sn(); r = fit('thread_field', SN); err = laplace('thread_field', r.x, SN); _, fam = total('thread_field', r.x, SN)
    import thread as TH; _, info = TH.E_of(r.x[3], r.x[0]/r.x[2]**2, OG*(1 + 0.2271*3.046)/r.x[2]**2)
    rl = fit('LCDM', SN); N = len(SN['z']) + 65
    print(f"thread_field chi2 {r.fun:.1f} (k 4, AIC {r.fun + 8:.1f}, BIC {r.fun + 4*math.log(N):.1f})  vs LCDM {rl.fun:.1f} (AIC {rl.fun + 6:.1f}, BIC {rl.fun + 3*math.log(N):.1f})")
    print('  best: ' + '  '.join(f'{n} {v:.4f}+-{e:.4f}' for n, v, e in zip(NAMES['thread_field'], r.x, err)) + f"   -> w0 {info['w0']:+.3f}, wa_eff {info['wa_eff']:+.3f}")
    print('  families: ' + '  '.join(f'{k} {v:.1f}' for k, v in fam.items()))
    json.dump(dict(chi2=r.fun, best=dict(zip(NAMES['thread_field'], r.x)), err=dict(zip(NAMES['thread_field'], err)), w0=info['w0'], wa_eff=info['wa_eff'], LCDM_chi2=rl.fun, families=fam),
              open(os.path.join(HERE, 'cloud_runs', 'C136_thread_field.json'), 'w'), indent=1, default=float)
    sys.exit()
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'; SN = load_sn(); print('ruler and last scattering from', 'CAMB' if USE_CAMB else 'fits + calibration'); print(f'SN: {len(SN["z"])} Hubble-flow supernovae, full STAT+SYS covariance')
    R = {}
    R['fits'] = run_fits(SN); q = [R['fits']['w0waCDM']['best'][n] for n in NAMES['w0waCDM']]
    # H0 tension: refit without the H0 notes, compare to SH0ES
    r = fit('w0waCDM', SN, only=('SN', 'CMB', 'DESI', 'CC', 'GROWTH', 'LENSING'), x0=q); e = laplace('w0waCDM', r.x, SN, only=('SN', 'CMB', 'DESI', 'CC', 'GROWTH', 'LENSING'))
    R['H0_free'] = dict(h=r.x[2], err=e[2], tension_SH0ES=(73.04 - 100*r.x[2])/math.hypot(1.04, 100*e[2]), w0=r.x[3], wa=r.x[4])
    print(f"without H0 notes: H0 = {100*r.x[2]:.2f} +- {100*e[2]:.2f};  SH0ES tension {R['H0_free']['tension_SH0ES']:.1f} sigma;  w0 {r.x[3]:+.3f}  wa {r.x[4]:+.3f}")
    if cmd in ('tests', 'all'):
        print('LEAVE-ONE-FAMILY-OUT (w0waCDM):'); R['loo'] = loo(SN, q)
        print('INJECTION-RECOVERY (5 mock skies from the w0waCDM best fit):'); R['inject'] = inject(SN, q)
    json.dump(R, open(os.path.join(HERE, 'cloud_runs', 'C132_song.json' if os.environ.get('SONG_SN') != 'desy5' else 'C157_song_desy5.json'), 'w'), indent=1, default=float)
