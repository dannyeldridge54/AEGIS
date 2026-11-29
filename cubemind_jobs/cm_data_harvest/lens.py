# standalone copy of aegis_engine/lens.py v2 (D2620a) for CubeMind
"""Fractal pattern lens — lay over ANY data table (Danny 13:53). For each table it looks for, with a null and a three-way compass on every feature:
 (1) connection points: crossings between any two columns (rate equalities: release / capture) and the gaps between them;
 (2) scaling: local log-log slope, power-law segments and breakpoints (where the slope jumps = a connection point);
 (3) self-similarity: log-periodic ripple around the best power law (FFT in ln x vs a shuffled-residual null) and the Hurst exponent of residuals;
 (4) integer structure: prime / Mersenne fraction vs a parity- and size-matched null; connection-number classes (lexicon);
 v2 (D2620a): AR(1) red-noise null, n>=32, >= 2 periods, exponential-law detector, known-fact list. Output: a hashed report, filed in the run store under category lens/<name>."""
import hashlib, json, math, random
import numpy as np
def is_prime(n):
    n = int(n)
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
MERSENNE_N = [3, 7, 31, 127, 8191, 131071, 524287, 2147483647, 2305843009213693951, 618970019642690137449562111, 162259276829213363391578010288127, 170141183460469231731687303715884105727]
class lexicon: CONNECTION_CLASSES = {0: ('zero bracket (0)',), 1: ('flip-flop / torus',), 2: ('mirror pair',), 3: ('triangle / compass triad',), 4: ('cube',), 5: ('cube + centre',), 6: ('hexagon / doubling circle',), 13: ('thirteen-point ladder',)}
class store:
    @staticmethod
    def put(*a, **k): return None
def _h(o): return hashlib.sha256(json.dumps(o, sort_keys=True, default=float).encode()).hexdigest()[:12]
def crossings(x, cols):
    out = []; names = list(cols)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = np.asarray(cols[names[i]], float), np.asarray(cols[names[j]], float); d = a - b
            for k in range(len(x) - 1):
                if d[k] == 0 or np.sign(d[k]) != np.sign(d[k + 1]):
                    xc = x[k] - d[k]*(x[k + 1] - x[k])/(d[k + 1] - d[k]) if d[k + 1] != d[k] else x[k]
                    out.append(dict(a=names[i], b=names[j], x=float(xc)))
    out.sort(key=lambda c: c['x'])
    gaps = [dict(frm=f"{p['a']}={p['b']}", to=f"{q['a']}={q['b']}", gap=q['x'] - p['x']) for p, q in zip(out[:-1], out[1:])]
    return out, gaps
def _slopes(lx, ly, w=5):
    s = []
    for k in range(len(lx) - w + 1):
        A = np.vstack([lx[k:k + w], np.ones(w)]).T; s.append(np.linalg.lstsq(A, ly[k:k + w], rcond=None)[0][0])
    return np.array(s)
def _theil_sen(lx, ly):
    sl = [(ly[j] - ly[i])/(lx[j] - lx[i]) for i in range(len(lx)) for j in range(i + 1, len(lx)) if lx[j] != lx[i]]; return float(np.median(sl))
def scaling(x, y):
    m = (np.asarray(x) > 0) & (np.asarray(y) > 0); lx, ly = np.log(np.asarray(x)[m]), np.log(np.asarray(y)[m])
    if len(lx) < 6: return None
    ols = float(np.polyfit(lx, ly, 1)[0]); ts = _theil_sen(lx, ly); fd = float(np.median(np.diff(ly)/np.diff(lx)))
    cen = float(np.median([ols, ts, fd])); spread = max(abs(v - cen) for v in (ols, ts, fd))/(abs(cen) + 1e-12)
    loc = _slopes(lx, ly) if len(lx) >= 8 else np.array([])
    brk = []
    if len(loc) > 3:
        dl = np.abs(np.diff(loc)); thr = np.median(dl) + 4*np.median(np.abs(dl - np.median(dl))) + 1e-12
        brk = [float(math.exp(lx[k + 3])) for k in np.where(dl > thr)[0]]
    return dict(exponent=cen, compass=dict(V1_ols=ols, V2_theil_sen=ts, V3_finite_diff=fd, spread=spread, verdict='TRIANGULATED' if spread <= 0.10 else 'SPLIT'), breakpoints=brk)
def log_periodic(x, y, n_null=200, seed=13):
    m = (np.asarray(x) > 0) & (np.asarray(y) > 0); lx, ly = np.log(np.asarray(x)[m]), np.log(np.asarray(y)[m])
    g = np.linspace(lx.min(), lx.max(), 256); res = np.interp(g, lx, ly - np.polyval(np.polyfit(lx, ly, 2), lx))
    if len(lx) < 32: return dict(verdict='too-short', n=int(len(lx)), min_n=32)  # v2: minimum raw length
    r0 = res - res.mean(); P = np.abs(np.fft.rfft(r0))**2
    k = int(np.argmax(P[2:])) + 2; stat = float(P[k]/P[2:].sum())             # v2: >= 2 periods inside the range
    phi = float(np.clip(np.corrcoef(r0[:-1], r0[1:])[0, 1], -0.99, 0.99)); sig = float(np.std(r0))*math.sqrt(1 - phi**2)
    rng = np.random.default_rng(seed); nulls = []
    for _ in range(n_null):                                                  # v2: AR(1) red-noise null with the residual's own lag-1 correlation
        e = rng.standard_normal(len(r0))*sig; s = np.empty(len(r0)); s[0] = e[0]/math.sqrt(1 - phi**2)*1.0
        for i in range(1, len(r0)): s[i] = phi*s[i - 1] + e[i]
        Pn = np.abs(np.fft.rfft(s - s.mean()))**2; nulls.append(float(Pn[2:].max()/Pn[2:].sum()))
    peak = stat
    p = sum(1 for v in nulls if v >= stat)/n_null
    return dict(period_in_ln_x=float((g[-1] - g[0])/k), lambda_ratio=float(math.exp((g[-1] - g[0])/k)), peak_power_share=peak, p_value=p, verdict='LOG-PERIODIC' if p < 0.01 else 'none')
def exponential(x, y):
    m = np.asarray(y) > 0; xx, ly = np.asarray(x, float)[m], np.log(np.asarray(y, float)[m])
    if len(xx) < 6: return None
    ols = float(np.polyfit(xx, ly, 1)[0]); ts = float(np.median([(ly[j] - ly[i])/(xx[j] - xx[i]) for i in range(len(xx)) for j in range(i + 1, len(xx)) if xx[j] != xx[i]]))
    fd = float(np.median(np.diff(ly)/np.diff(xx))); cen = float(np.median([ols, ts, fd])); spread = max(abs(v - cen) for v in (ols, ts, fd))/(abs(cen) + 1e-12)
    return dict(growth_ratio_per_step=math.exp(cen), compass=dict(V1_ols=ols, V2_theil_sen=ts, V3_finite_diff=fd, spread=spread, verdict='TRIANGULATED' if spread <= 0.10 else 'SPLIT'))
KNOWN = {'mersenne_exponents/p/prime': 'theorem: 2^p - 1 prime requires p prime (not a finding)', 'chi/even': 'CY chi is always even (not a finding)'}
def hurst(y):
    y = np.asarray(y, float); y = y - y.mean(); n = len(y)
    if n < 32: return None
    sizes = [s for s in (8, 16, 32, 64, 128, 256) if s <= n//2]; rs = []
    for s in sizes:
        vals = []
        for st in range(0, n - s + 1, s):
            seg = y[st:st + s]; z = np.cumsum(seg - seg.mean()); R = z.max() - z.min(); S = seg.std()
            if S > 0: vals.append(R/S)
        rs.append(np.mean(vals))
    return float(np.polyfit(np.log(sizes), np.log(rs), 1)[0])
def integers(vals, seed=13):
    v = [abs(int(a)) for a in vals if float(a).is_integer() and abs(int(a)) > 1]
    if len(v) < 10: return None
    pf = sum(map(is_prime, v))/len(v); rnd = random.Random(seed)
    def draw(n):
        while True:
            m = rnd.randint(max(2, n//2), max(3, n*3//2))
            if m % 2 == n % 2: return m
    nulls = [sum(is_prime(draw(n)) for n in v)/len(v) for _ in range(50)]
    lo, hi = float(np.percentile(nulls, 2.5)), float(np.percentile(nulls, 97.5))
    classes = {}
    for n in v:
        c = lexicon.CONNECTION_CLASSES.get(n, (None,))[0]
        if c: classes[c] = classes.get(c, 0) + 1
    return dict(n=len(v), prime_fraction=pf, null_95=[lo, hi], verdict='ABOVE-CHANCE' if pf > hi else ('BELOW-CHANCE' if pf < lo else 'CHANCE'),
                mersenne_prime_hits=sum(1 for n in v if n in MERSENNE_N), connection_classes=classes)
def scan(name, x, cols, integer_cols=(), lock=''):
    x = np.asarray(x, float); rep = dict(name=name, n=len(x))
    rep['crossings'], rep['gaps'] = crossings(x, cols)
    rep['scaling'] = {c: scaling(x, cols[c]) for c in cols}
    rep['log_periodic'] = {c: log_periodic(x, cols[c]) for c in cols}
    rep['exponential'] = {c: exponential(x, cols[c]) for c in cols}
    rep['known_facts'] = KNOWN
    rep['hurst'] = {c: hurst(np.asarray(cols[c], float) - np.polyval(np.polyfit(np.arange(len(x)), cols[c], 1), np.arange(len(x)))) for c in cols}
    rep['integers'] = {c: integers(v) for c, v in integer_cols}
    rep['hash'] = _h(rep); store.put('lens', 'v1', dict(name=name, n=len(x)), rep, category=f'lens/{name}', lock=lock)
    return rep
