"""C437 FOLDLOOP (PREREG_C437_FOLDLOOP): fold in -> lens -> fit -> derive ticket -> perturb -> fold back, for every failing light.
Engine capability: `python wheel.py foldloop [light ...]` (or `python foldloop.py teeth`).
Labels: nothing here is DERIVED. CANDIDATE-FIX = a requirement with a simple form that fits across vacua and survives perturbation."""
import os, sys, json, math, time, itertools, warnings, re
from functools import lru_cache
from fractions import Fraction
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
OUT = os.path.join(HERE, 'cloud_runs/C437_foldloop.json')
LEAD = (0.1065, 3.789)
NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
GEO_INT = (7, 12, 13, 36, 49, 72, 100)

# ---------------- board access
DOMAIN = None   # C447: None = the UFE live board; else a packbase.Pack

def use(pack):
    global DOMAIN, LEAD
    DOMAIN = pack; LEAD = pack.LEAD if pack else (0.1065, 3.789); ctx.cache_clear(); vacua.cache_clear()

def lights(c, d):
    if c.get('pack'): return c['pack'].lights(c, d)
    import wheel as WH
    return WH._lights(c['g'], d)

@lru_cache(maxsize=64)
def ctx(gs, W0):
    if DOMAIN is not None: return DOMAIN.ctx((gs, W0))
    import field as FD, ufe_engine as UE, wheel as WH
    over = dict(W0=W0, g_s=gs, W0_from='flux')
    g, d, der, src, where, Fc = FD.wire(UE.LEAD_CAND, over=over)
    L0, o = WH._lights(g, d); B = g['B']; V = dict(B.spin()['values'])
    L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=over)['L']
    units = {n.split()[0]: n for n in B.order}; prod = {}
    for n in B.order:
        for x in B._io(n)[1]: prod.setdefault(x, n.split()[0])
    return dict(g=g, d=d, B=B, V=V, L=L, units=units, prod=prod, where=where, gs=gs, W0=W0)

def call(c, key, over=None):
    u, lt = key.split(':', 1); n = c['units'].get(u); w = c['B'].wheels.get(n); over = over or {}
    if w is None or not hasattr(w, 'fn'): return None
    ins, _ = c['B']._io(n)
    try:
        x = w.fn(**{i: over.get(i, c['V'].get(i)) for i in ins}).get('light_' + lt)
        return NAME.get(float(x)) if x is not None else None
    except Exception: return 'ERR'

def inputs(c, key):
    u = key.split(':')[0]; n = c['units'].get(u)
    return list(c['B']._io(n)[0]) if n else []

def isnum(v): return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v))

# ---------------- STEP 1 fold: IN windows
SEL_RX = re.compile(r'(model|mechanism|_set|switch|circulant|channel|pairs|^n[A-Z_]|^N_|_on$)')
def is_discrete(v0, name=None):
    if not float(v0).is_integer(): return False
    if 0 <= v0 <= 3: return True
    disc = getattr(DOMAIN.mod, 'DISCRETE', set()) if DOMAIN is not None else set()
    return 0 <= v0 <= 10 and name is not None and (name in disc or bool(SEL_RX.search(name)))

def grid(v0, step=0.25, name=None):
    if is_discrete(v0, name): return [float(i) for i in range(0, int(max(3, v0 + 2)) + 1) if i != v0], False   # C447 D3
    if abs(v0) < 1e-6: return [s*x for s in (1, -1) for x in (1e-3, 1e-2, 0.03, 0.1, 0.3, 1.0, 3.0)], False   # C444 ZEROGRID
    es = set(np.round(np.arange(-3, 3 + 1e-9, step), 6)) | set(np.round(np.arange(-0.5, 0.5 + 1e-9, 0.02), 6))   # C447 D1: fine band x0.32..x3.2
    return [v0*10**e for e in sorted(es) if abs(e) > 1e-12], True

def window(c, key, inp, v0, over0=None):
    over0 = over0 or {}; g, mult = grid(v0, name=inp); pts = sorted(g + [v0])
    ls = [call(c, key, dict(over0, **{inp: v})) for v in pts]
    ins = [i for i, l in enumerate(ls) if l == 'IN']
    if not ins: return None
    if not mult: v = min((pts[i] for i in ins), key=lambda x: abs(x - v0)); return dict(input=inp, v0=v0, discrete=True, needed=v, lo=v, hi=v)
    i0 = min(ins, key=lambda i: abs(math.log(abs(pts[i]/v0))))
    lo_i = i0
    while lo_i - 1 in ins: lo_i -= 1
    hi_i = i0
    while hi_i + 1 in ins: hi_i += 1
    def edge(a, b):   # a IN, b not IN (or None): bisect in ln v to 1%
        if b is None: return pts[a]
        x, y = math.log(abs(pts[a])), math.log(abs(pts[b]))
        while abs(x - y) > 0.01:
            m = 0.5*(x + y)
            if call(c, key, dict(over0, **{inp: math.exp(m)*(1 if v0 > 0 else -1)})) == 'IN': x = m
            else: y = m
        return math.exp(x)*(1 if v0 > 0 else -1)
    lo = edge(lo_i, lo_i - 1 if lo_i > 0 else None); hi = edge(hi_i, hi_i + 1 if hi_i + 1 < len(pts) else None)
    lo, hi = sorted((lo, hi), key=abs)
    return dict(input=inp, v0=v0, discrete=False, needed=pts[i0], lo=lo, hi=hi, flo=lo/v0, fhi=hi/v0)

# ---------------- STEP 2 lens
def _cplx(n): return math.ceil(math.log2(n)) if n > 1 else 0
@lru_cache(maxsize=1)
def _base_rats():
    S = set()
    for p in list(range(1, 13)) + list(GEO_INT):
        for q in list(range(1, 13)) + list(GEO_INT):
            fr = Fraction(p, q)
            if fr.numerator == p and fr.denominator == q: S.add((p, q))
    return sorted(S)

def library(gs, Vol):
    """list of (value, form, complexity, f(gs, Vol))"""
    L = []
    for p, q in _base_rats():
        for a in range(-2, 3):
            for b in range(-2, 3):
                for cc in range(-3, 4):
                    cx = 2*abs(a) + 2*abs(b) + 2*abs(cc) + _cplx(p) + _cplx(q) + (3 if (p in GEO_INT or q in GEO_INT) else 0)
                    f = (lambda p, q, a, b, cc: (lambda g, V: p/q*math.pi**a*g**b*V**(cc/3)))(p, q, a, b, cc)
                    form = f"{p}/{q}" + (f"*pi^{a}" if a else '') + (f"*g_s^{b}" if b else '') + (f"*Vol^({cc}/3)" if cc else '')
                    L.append((f(gs, Vol), form, cx, f))
    for k in (1, 2, 3):
        for n in range(1, 13):
            for s in (1, -1):
                f = (lambda k, n, s: (lambda g, V: math.exp(-s*2*math.pi*k/(n*g))))(k, n, s)
                L.append((f(gs, Vol), f"exp({'-' if s > 0 else '+'}2pi*{k}/({n} g_s))", 4 + _cplx(k) + _cplx(n), f))
    return L

@lru_cache(maxsize=4)
def _lib_arrays(gs, Vol):
    L = library(gs, Vol); v = np.array([x[0] for x in L]); cx = np.array([x[2] for x in L]); return L, v, cx

def p_LE(width_ln, cmax, gs, Vol, n=2000, seed=437):
    if width_ln <= 0: return 0.0
    L, v, cx = _lib_arrays(gs, Vol); lv = np.sort(np.log(v[(cx <= cmax) & (v > 0)]))
    rng = np.random.default_rng(seed); c = rng.uniform(math.log(1e-3), math.log(1e3), n); lo = c - width_ln/2; hi = c + width_ln/2
    i = np.searchsorted(lv, lo); hit = (i < len(lv)) & (lv[np.minimum(i, len(lv) - 1)] <= hi)
    return float(hit.mean())

def lens(win, gs, Vol, maxc=5):
    if win.get('discrete'): return []
    a, b = sorted((win['flo'], win['fhi']))
    if a <= 0: return []
    L, v, cx = _lib_arrays(gs, Vol)
    idx = np.where((v >= a) & (v <= b))[0]
    mc = 0.5*(math.log(a) + math.log(b)); cands = sorted((L[i] for i in idx), key=lambda x: (x[2], abs(math.log(x[0]) - mc)))[:maxc]
    w = math.log(b/a)
    return [dict(form=f, value=val, complexity=cxx, fn=fn, p_LE=p_LE(w, cxx, gs, Vol), hit=p_LE(w, cxx, gs, Vol) < 0.05) for val, f, cxx, fn in cands]

# ---------------- STEP 3 fit across vacua, STEP 5 perturb + board net
@lru_cache(maxsize=1)
def vacua():
    if DOMAIN is not None: return [LEAD] + [v for v in DOMAIN.VACUA if v != LEAD]
    cv = json.load(open(os.path.join(HERE, 'cloud_runs/C429/CURVE.json')))['values']['curve']
    return [LEAD] + [(round(p['g_s'], 6), round(p['W0'], 6)) for p in cv[::4]]

def fit(key, inp, cand, over0=None):
    ok = n = 0
    for gs, W0 in vacua():
        c = ctx(gs, W0); v = c['V'].get(inp)
        if not isnum(v): continue
        n += 1; ok += call(c, key, dict(over0 or {}, **{inp: v*cand['fn'](gs, c['V'].get('Vol', 1.0))})) == 'IN'
    return dict(frac=ok/max(n, 1), n=n, ok=(ok/max(n, 1)) >= 0.9)

def perturb(key, inp, cand, over0=None):
    res = []
    for gs, W0 in ((LEAD[0]*1.05, LEAD[1]), (LEAD[0]*0.95, LEAD[1]), (LEAD[0], LEAD[1]*1.05), (LEAD[0], LEAD[1]*0.95)):
        c = ctx(round(gs, 6), round(W0, 6)); v = c['V'].get(inp)
        if isnum(v): res.append(call(c, key, dict(over0 or {}, **{inp: v*cand['fn'](gs, c['V'].get('Vol', 1.0))})) == 'IN')
    c = ctx(*LEAD); vc = c['V'][inp]*cand['fn'](LEAD[0], c['V'].get('Vol', 1.0))
    for j in inputs(c, key):
        if j == inp or not isnum(c['V'].get(j)) or c['V'][j] == 0: continue
        for f in (1.1, 0.9): res.append(call(c, key, dict(over0 or {}, **{inp: vc, j: c['V'][j]*f})) == 'IN')
    return dict(frac=sum(res)/max(len(res), 1), n=len(res), robust=sum(res)/max(len(res), 1) >= 0.8)

def board_net(inp, value):
    import wheel as WH
    c = ctx(*LEAD); B = c['B']; base = {k for k, v in c['L'].items() if v in ('OUT', 'EDGE')}
    p = c['prod'].get(inp); saved = None
    if p:
        n = c['units'][p]; w = B.wheels[n]; saved = w.fn
        w.fn = (lambda f: (lambda **kw: dict(f(**kw), **{inp: value})))(saved); d = c['d']
    else: d = dict(c['d'], **{inp: value})
    try:
        try: L, _ = lights(c, d)
        except Exception as e: return dict(net=None, broke=[], fixed=[], crash=repr(e)[:120])
    finally:
        if saved: B.wheels[c['units'][p]].fn = saved
    now = {k for k, v in L.items() if k in c['L'] and v in ('OUT', 'EDGE')}
    return dict(net=len(now) - len(base), broke=sorted(now - base), fixed=sorted(base - now))

# ---------------- the loop (STEP 6 fold back)
def loop(key, depth=0, target=None, over0=None, log=None):
    c = ctx(*LEAD); log = log if log is not None else []
    ins = [i for i in inputs(c, key) if isnum(c['V'].get(i))]
    wins = [w for i in ins if (w := window(c, key, i, float(c['V'][i]), over0))]
    if not wins:   # fold back 1: pair scan of the two most-coupled inputs
        log.append(dict(step='FOLD', key=key, result='no single-input window -> pair scan'))
        sw = sorted(ins, key=lambda i: -sum(call(c, key, dict(over0 or {}, **{i: v})) != call(c, key, over0) for v in grid(float(c['V'][i]), 0.5)[0]))[:2]
        if len(sw) == 2:
            for va in grid(float(c['V'][sw[0]]), 0.5)[0]:
                if call(c, key, dict(over0 or {}, **{sw[0]: va})) is None: break
                w = window(c, key, sw[1], float(c['V'][sw[1]]), dict(over0 or {}, **{sw[0]: va}))
                if w: w['paired_with'] = {sw[0]: va}; wins.append(w); break
    if not wins:
        sw = [i for i in ins if float(c['V'][i]).is_integer() and c['V'][i] in (0, 1, 2, 3)]
        log.append(dict(step='STRUCTURAL', key=key, new_mechanism_ticket=f'no input of {key.split(":")[0]} turns it IN over x10^+-3 (pairs tried); discrete switches present: {sw}'))
        return dict(key=key, status='STRUCTURAL', log=log)
    wins.sort(key=lambda w: (w.get('discrete', False), abs(math.log(abs(w['needed']/w['v0']))) if w['v0'] and w['needed'] and w['needed']/w['v0'] > 0 else 99))
    for w in wins:
        if w.get('discrete'):
            log.append(dict(step='FOLD', key=key, input=w['input'], result=f"discrete switch {w['v0']} -> {w['needed']} turns it IN (mechanism choice, not a number)")); continue
        log.append(dict(step='FOLD', key=key, input=w['input'], v0=w['v0'], window=[w['lo'], w['hi']], factor=[w['flo'], w['fhi']], paired=w.get('paired_with')))
        cands = lens(w, LEAD[0], c['V'].get('Vol', 1.0))
        if not cands: log.append(dict(step='LENS', key=key, input=w['input'], result='no library member in the window'))
        for cd in cands:
            rec = dict(step='LENS', key=key, input=w['input'], form=cd['form'], value=cd['value'], complexity=cd['complexity'], p_LE=cd['p_LE'], hit=cd['hit'])
            ov = dict(over0 or {}, **(w.get('paired_with') or {}))
            F = fit(key, w['input'], cd, ov); rec['fit'] = F
            if not F['ok']: log.append(dict(rec, result='FIT-FAIL -> next')); continue
            P = perturb(key, w['input'], cd, ov); rec['perturb'] = P
            if not P['robust']: log.append(dict(rec, result='FRAGILE -> next')); continue
            Bn = board_net(w['input'], c['V'][w['input']]*cd['value']); rec['board'] = Bn
            if Bn['net'] is None or key not in Bn['fixed']:
                log.append(dict(rec, result='BOARD-UNCONFIRMED (the full board does not turn it IN) -> next')); continue
            if Bn['net'] > 0 or Bn['broke']:
                rec['status'] = 'CONFLICT'; log.append(dict(rec, result=f"BREAKS {Bn['broke']} -> joint constraint"))
                continue
            rec['derive_ticket'] = dict(form=cd['form'], multiplies=f"{w['input']} in unit {key.split(':')[0]}", question=f"is there a physical source of a factor {cd['form']} on {w['input']} (convention, loop, threshold, instanton, normalisation)?")
            lab = 'CANDIDATE-FIX' + ('' if cd['hit'] else f" (lens weak, p_LE={cd['p_LE']:.2f})")
            log.append(dict(rec, result=lab))
            return dict(key=key, status='CANDIDATE-FIX', lens_weak=not cd['hit'], p_LE=cd['p_LE'], fix=dict(input=w['input'], form=cd['form'], value=cd['value'], fit=F, perturb=P, board=Bn), log=log)
        p = c['prod'].get(w['input'])
        if p and p != key.split(':')[0] and depth < 3:   # fold back 3: recurse upstream with the window as target
            log.append(dict(step='UPSTREAM', key=key, input=w['input'], producer=p, target=[w['lo'], w['hi']]))
            return dict(key=key, status=f'UPSTREAM-{p}', target=dict(input=w['input'], window=[w['lo'], w['hi']]), log=log)
    conflicts = [x for x in log if x.get('status') == 'CONFLICT']
    if conflicts: return dict(key=key, status='CONFLICT', conflicts_with=sorted(set(b for x in conflicts for b in x['board']['broke'])), log=log)
    if all(w.get('discrete') for w in wins): return dict(key=key, status='MECHANISM-SWITCH', log=log)
    if any('BOARD-UNCONFIRMED' in str(x.get('result')) for x in log): return dict(key=key, status='BOARD-UNCONFIRMED', log=log)
    return dict(key=key, status='NO-FORM', log=log)

# ---------------- teeth
def teeth():
    c = ctx(*LEAD); T = {}
    # D1: synthetic T1 - light IN iff |ln(x/x_t)| < 0.05, x_t = 2 pi x0
    x0 = 1.7; xt = 2*math.pi*x0
    c5 = lens(dict(discrete=False, flo=2*math.pi*math.exp(-0.05), fhi=2*math.pi*math.exp(0.05)), LEAD[0], c['V'].get('Vol', 1.0))
    T['T1_5pct'] = [(cd['form'], cd['complexity'], round(cd['p_LE'], 3), cd['hit']) for cd in c5]
    lo = xt*math.exp(-0.02); hi = xt*math.exp(0.02)
    cands = lens(dict(discrete=False, flo=lo/x0, fhi=hi/x0), LEAD[0], c['V'].get('Vol', 1.0))
    T['T1'] = bool(cands) and cands[0]['form'] == '2/1*pi^1'
    T['T1_detail'] = [(cd['form'], cd['complexity'], round(cd['p_LE'], 3), cd['hit']) for cd in cands]
    planted = None
    for key, v in sorted(c['L'].items()):
        if v != 'IN': continue
        for i in inputs(c, key):
            x = c['V'].get(i)
            if isnum(x) and x > 0 and call(c, key) == 'IN' and call(c, key, {i: x/(2*math.pi)}) not in ('IN', None, 'ERR'):
                planted = (key, i, x); break
        if planted: break
    if planted:
        key, i, x = planted; w = window(c, key, i, x/(2*math.pi), {})
        cb = lens(dict(w, flo=w['lo']/(x/(2*math.pi)), fhi=w['hi']/(x/(2*math.pi))), LEAD[0], c['V'].get('Vol', 1.0)) if w and not w.get('discrete') else []
        T['T1b_reported'] = dict(light=key, input=i, outcome='LENS-HIT' if any(cd['hit'] for cd in cb) else 'LENS-WEAK', cands=[(cd['form'], round(cd['p_LE'], 3)) for cd in cb])
    L, v, cx = _lib_arrays(LEAD[0], c['V'].get('Vol', 1.0)); lv = np.sort(np.log(v[(cx <= 3) & (v > 0)]))
    gaps = np.diff(lv); j = int(np.argmax(gaps[(lv[:-1] > math.log(0.1)) & (lv[1:] < math.log(10))])) if len(gaps) else 0
    sel = np.where((lv[:-1] > math.log(0.1)) & (lv[1:] < math.log(10)))[0]; k = sel[j]
    mid = math.exp(0.5*(lv[k] + lv[k + 1])); half = 0.25*(lv[k + 1] - lv[k])
    cand = lens(dict(discrete=False, flo=mid*math.exp(-half), fhi=mid*math.exp(half)), LEAD[0], c['V'].get('Vol', 1.0))
    T['T2'] = not any(cd['hit'] and cd['complexity'] <= 3 for cd in cand); T['T2_detail'] = dict(factor=mid, cands=[(cd['form'], cd['complexity']) for cd in cand])
    T['T3'] = p_LE(0.0, 5, LEAD[0], c['V'].get('Vol', 1.0)) == 0.0
    return T

def strip(x):
    if isinstance(x, dict): return {k: strip(v) for k, v in x.items() if k != 'fn'}
    if isinstance(x, list): return [strip(v) for v in x]
    return x

def run(keys=None):
    t0 = time.time(); c = ctx(*LEAD); T = teeth(); R = dict(teeth=T)
    if not (T['T1'] and T['T2'] and T['T3']): R['stopped'] = 'teeth failed'; json.dump(strip(R), open(OUT, 'w'), indent=1, default=str); return R
    keys = keys or sorted(k for k, v in c['L'].items() if v in ('OUT', 'EDGE'))
    R['lights'] = {}; queue = list(keys); seen = set()
    while queue:
        k = queue.pop(0)
        if k in seen: continue
        seen.add(k); r = loop(k); R['lights'][k] = r
        if r['status'].startswith('UPSTREAM-'):   # fold back: the producer's failing lights (or the producer's inputs) go into the queue
            u = r['status'].split('-', 1)[1]; R['lights'][k]['upstream_lights'] = [x for x in c['L'] if x.startswith(u + ':')]
            for x in R['lights'][k]['upstream_lights']:
                if c['L'][x] != 'IN' and x not in seen: queue.append(x)
    R['seconds'] = round(time.time() - t0, 1); json.dump(strip(R), open(OUT, 'w'), indent=1, default=str); return R

def report(R=None, md='FOLD_LOOP.md'):
    R = R or json.load(open(OUT)); from collections import Counter
    L = ["# Fold loop (C437): fold in -> lens -> fit -> derive ticket -> perturb -> fold back\n", f"Teeth {R['teeth']}; {R.get('seconds')} s. Nothing here is DERIVED.\n",
         "| light | status | last step |", "|---|---|---|"]
    for k, r in R.get('lights', {}).items():
        last = r['log'][-1] if r['log'] else {}
        if r['status'] == 'CANDIDATE-FIX': s = ('[lens weak p_LE %.2f] ' % r['p_LE'] if r.get('lens_weak') else '') + f"{r['fix']['input']} x {r['fix']['form']} (= {r['fix']['value']:.4g}); fit {r['fix']['fit']['frac']:.2f}, robust {r['fix']['perturb']['frac']:.2f}, board net {r['fix']['board']['net']:+d}"
        elif r['status'] == 'CONFLICT': s = 'turning it IN breaks ' + ', '.join(r['conflicts_with'])
        else: s = json.dumps({x: last.get(x) for x in ('step', 'input', 'form', 'p_LE', 'result', 'window', 'producer', 'new_mechanism_ticket') if last.get(x) is not None}, default=str)[:300]
        L.append(f"| {k} | {r['status']} | {s} |")
    L.append('\n## Requirement windows (factor on the input that turns the light IN; a scan-edge value 0.001 or 1000 means the window is one-sided)')
    for k, r in R.get('lights', {}).items():
        for x in r['log']:
            if x.get('step') == 'FOLD' and x.get('factor'): L.append(f"- {k}: {x['input']} (lead {x['v0']:.3g}) x [{x['factor'][0]:.3g}, {x['factor'][1]:.3g}]")
    L.append('\nStatus counts: ' + str(dict(Counter(r['status'] for r in R.get('lights', {}).values()))))
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['teeth']: print(json.dumps(strip(teeth()), indent=1, default=str))
    elif a == ['report']: print(report())
    else: R = run(a or None); print(R['teeth'] if 'stopped' in R else ''); print(report(R))
