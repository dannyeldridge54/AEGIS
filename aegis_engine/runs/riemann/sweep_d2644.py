import json, math, os, sqlite3, sys, time
import numpy as np, mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE))); sys.path.insert(0, HERE)
import epstein as E
t0 = time.time()
def sieve(N):
    s = np.ones(N + 1, bool); s[:2] = False
    for p in range(2, int(N**0.5) + 1):
        if s[p]: s[p*p::p] = False
    return s
KNOWN = [2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,2203,2281,3217,4253,4423,9689,9941,11213,19937,21701,23209,44497,86243,110503,132049,216091,756839,859433,1257787,1398269,2976221,3021377,6972593,13466917,20996011,24036583,25964951,30402457,32582657,37156667,42643801,43112609,57885161,74207281,77232917,82589933,136279841]
# ---------- zeros of L(chi_-3), L(chi_-4) to t = 32 (sign changes of the completed odd-character Lambda on the line, refined)
def Lzeros(chi, q, T=32.0):
    f = lambda t: mp.re((mp.mpf(q)/mp.pi)**((mp.mpc(0.5, t) + 1)/2)*mp.gamma((mp.mpc(0.5, t) + 1)/2)*mp.dirichlet(mp.mpc(0.5, t), chi)*mp.exp(1j*0))
    # phase-fix: use |L| minima via sign of the real Hardy-type function: multiply by conjugate root number phase
    ts = np.arange(1.0, T, 0.01); z = []
    vals = [mp.dirichlet(mp.mpc(0.5, t), chi) for t in ts]; mags = [abs(v) for v in vals]
    for k in range(1, len(ts) - 1):
        if mags[k] < mags[k - 1] and mags[k] < mags[k + 1] and mags[k] < 0.2:
            r = mp.findroot(lambda s: mp.dirichlet(s, chi), mp.mpc(0.5, ts[k]))   # search in complex s (crash fix: t-only search left the line)
            if abs(mp.dirichlet(r, chi)) < 1e-10 and abs(mp.re(r) - 0.5) < 1e-9: z.append(float(mp.im(r)))
    return sorted(set(round(x, 9) for x in z))
Z3, Z4 = Lzeros([0, 1, -1], 3), Lzeros([0, 1, 0, -1], 4)
ZZ = [float(mp.zetazero(k).imag) for k in range(1, 6)]
print('L(chi_-3) zeros', [round(x, 4) for x in Z3]); print('L(chi_-4) zeros', [round(x, 4) for x in Z4], round(time.time() - t0, 1), 's', flush=True)
# ---------- Part 1: index n <= 1e6
N1 = 10**6; pr = sieve(N1); n = np.arange(N1 + 1)
cy = json.load(open(os.path.join(ROOT, 'geometry/cy_index_v2.json')))['by_hash']
cnt = {k: np.zeros(N1 + 1, np.int32) for k in ('order', 'den', 'chi', 'h11', 'h21', 'deg')}
for s in cy.values():
    for o in s.get('point_orders', []): cnt['order'][o] += 1
    for d in s.get('denominators', []): cnt['den'][d] += 1
    cnt['chi'][abs(s['chi'])] += 1; cnt['deg'][s['d']] += 1
    if s.get('hodge'): cnt['h11'][s['hodge'][0]] += 1; cnt['h21'][s['hodge'][1]] += 1
zz = json.load(open(os.path.join(ROOT, 'field_tests/results/riemann_zeta_zeros_2000.json'))); zc = np.zeros(N1 + 1, np.int32)
for t in zz: zc[int(t)] += 1
kr = np.zeros(N1 + 1, np.int32); ki = np.zeros(N1 + 1, np.int32)
for t in ZZ + Z3:
    if t < 32: kr[int(t)] += 1
for t in ZZ + Z4:
    if t < 32: ki[int(t)] += 1
mnum = set(2**k - 1 for k in range(1, 21)); mexp = set(KNOWN); mpr = {2**p - 1 for p in KNOWN if p < 21}
dr = np.where(n == 0, 0, 1 + (n - 1) % 9)
db = os.path.join(ROOT, 'geometry/pattern_index.sqlite')
if os.path.exists(db): os.remove(db)
c = sqlite3.connect(db); c.execute('''CREATE TABLE n (n INTEGER PRIMARY KEY, prime INT, rho_split INT, i_split INT, both_split INT, inert_both INT, mersenne_exp INT, mersenne_num INT, mersenne_prime INT,
  digital_root INT, mod9 INT, shape_order INT, shape_den INT, shape_chi INT, shape_h11 INT, shape_h21 INT, shape_deg INT, zeta_zeros INT, knot_rho_zeros INT, knot_i_zeros INT)''')
rows = []
for k in range(1, N1 + 1):
    p = int(pr[k]); rs = int(p and k % 3 == 1); is_ = int(p and k % 4 == 1)
    rows.append((k, p, rs, is_, rs*is_, int(p and k > 3 and not rs and not is_), int(k in mexp), int(k in mnum), int(k in mpr), int(dr[k]), k % 9,
                 int(cnt['order'][k]), int(cnt['den'][k]), int(cnt['chi'][k]), int(cnt['h11'][k]), int(cnt['h21'][k]), int(cnt['deg'][k]), int(zc[k]), int(kr[k]), int(ki[k])))
c.executemany('INSERT INTO n VALUES (' + ','.join('?'*20) + ')', rows)
for col in ('prime', 'rho_split', 'i_split', 'mersenne_exp', 'digital_root', 'shape_chi', 'shape_order', 'zeta_zeros'): c.execute(f'CREATE INDEX ix_{col} ON n({col})')
c.commit(); print('index built', N1, 'rows', round(time.time() - t0, 1), 's', flush=True)
# ---------- Part 2: races to 1e8
N2 = 10**8; P = np.nonzero(sieve(N2))[0]; print('primes to 1e8:', len(P), round(time.time() - t0, 1), 's', flush=True)
xs = np.exp(np.linspace(math.log(1e3), math.log(1e8), 2**15))
def race(m, a, b):
    A = np.sort(P[P % m == a]); B = np.sort(P[P % m == b]); R = np.searchsorted(B, xs, 'right') - np.searchsorted(A, xs, 'right')   # inert(b) - split(a)
    return R
Ri, Rr = race(4, 1, 3), race(3, 1, 2)
Ei, Er = Ri*np.log(xs)/np.sqrt(xs), Rr*np.log(xs)/np.sqrt(xs)
A4 = np.sort(P[P % 4 == 1]); B4 = np.sort(P[P % 4 == 3]); xx = np.arange(1, 200001); first = int(xx[np.argmax((np.searchsorted(A4, xx, 'right') - np.searchsorted(B4, xx, 'right')) > 0)])
u = np.log(xs); L = u[-1] - u[0]; res = 2*math.pi/L
def spectrum(Ev, zeros):
    y = (Ev - Ev.mean())*np.hanning(len(Ev)); F = np.abs(np.fft.rfft(y)); fr = 2*math.pi*np.fft.rfftfreq(len(y), d=u[1] - u[0])
    m = (fr > 4) & (fr < 32); fr, F = fr[m], F[m]
    pk = [fr[i] for i in range(1, len(F) - 1) if F[i] > F[i - 1] and F[i] > F[i + 1]]; pk = sorted(pk, key=lambda f: -F[np.argmin(abs(fr - f))])[:8]
    hit = sum(1 for z in zeros[:4] if any(abs(z - p) <= res for p in pk))
    def r2(ords):
        X = np.column_stack([np.ones_like(u)] + [g(o*u) for o in ords for g in (np.cos, np.sin)]); co, *_ = np.linalg.lstsq(X, Ev, rcond=None); r = Ev - X @ co
        return 1 - r.var()/Ev.var(), co
    R2, co = r2(zeros[:6]); rng = np.random.default_rng(7); nul = [r2(sorted(rng.uniform(5, 30, 6)))[0] for _ in range(200)]
    amp = [float(math.hypot(co[1 + 2*k], co[2 + 2*k])) for k in range(6)]; pred = [2/abs(complex(0.5, z)) for z in zeros[:6]]
    zeta_lines = [float(F[np.argmin(abs(fr - z))]/np.median(F)) for z in (14.1347, 21.0220, 25.0109)]
    return dict(top_peaks=[round(p, 3) for p in pk], hits_first4=hit, R2=float(R2), null_pct=float((np.array(nul) < R2).mean()), amp_fit=amp, amp_explicit_formula=pred, zeta_line_over_median=zeta_lines)
Si, Sr = spectrum(Ei, Z4), spectrum(Er, Z3)
out = dict(L_zeros_chi3=Z3, L_zeros_chi4=Z4, resolution=res,
           race_i=dict(share_inert_leads=float((Ri > 0).mean()), first_sign_change_x=first, expected_first=26861, RS_density=0.9959, spectrum=Si),
           race_rho=dict(share_inert_leads=float((Rr > 0).mean()), RS_density=0.9990, spectrum=Sr),
           verdict='PASS' if Si['hits_first4'] >= 3 and Sr['hits_first4'] >= 3 and Si['null_pct'] >= 0.99 and Sr['null_pct'] >= 0.99 else 'FAIL',
           seconds=time.time() - t0, lock='PREREG_D2644_BOTTOM_UP_SWEEP')
json.dump(out, open(os.path.join(ROOT, 'field_tests/results/d2644_bottom_up_sweep.json'), 'w'), indent=1)
summ = {k: c.execute(f'SELECT SUM({k}) FROM n').fetchone()[0] for k in ('prime', 'rho_split', 'i_split', 'both_split', 'mersenne_exp', 'mersenne_prime')}
json.dump(dict(rows=N1, totals=summ, columns=[r[1] for r in c.execute('PRAGMA table_info(n)')]), open(os.path.join(ROOT, 'geometry/pattern_index_summary.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k not in ('L_zeros_chi3', 'L_zeros_chi4')}, indent=1)); print('totals', summ)
