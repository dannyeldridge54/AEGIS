"""THE SIEVE - pattern library and classical-cipher bench (Danny 10:10).
  sequences: name a run of integers (built-in families + Berlekamp-Massey recurrence + polynomial differences; OEIS file if present)
  constants: name a real number (mpmath identify + PSLQ against pi, e, phi, silver, zeta(3), ...; continued fraction)
  ciphers:   analyse and break classical ciphers (base encodings, Caesar/ROT, Atbash, Vigenere, rail fence, simple substitution)
Modern encryption (AES, RSA, ...) is out of scope by design: secure ciphers are not breakable by analysis, and the bench never attacks keys or passwords.
python -m sieve.patterns --selftest"""
import os, sys, math, random, re, json, string, base64, binascii, itertools
from fractions import Fraction
from functools import lru_cache
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OEIS = os.path.join(HERE, 'cloud_runs', 'oeis', 'stripped')   # optional: the OEIS 'stripped' file (one line per sequence), if Danny supplies it

# ---------------------------------------------------------------- sequences
def _primes(n):
    out, k = [], 2
    while len(out) < n:
        if all(k % p for p in out if p*p <= k): out.append(k)
        k += 1
    return out
def _rec(a, b, f, n):
    s = [a, b]
    while len(s) < n: s.append(f(s))
    return s[:n]
def _markov(n):
    T, seen, front = set(), {(1, 1, 1)}, [(1, 1, 1)]
    for _ in range(10):
        new = []
        for t in front:
            for i in range(3):
                a = list(t); o = [a[j] for j in range(3) if j != i]; a[i] = 3*o[0]*o[1] - a[i]; s = tuple(sorted(a))
                if s not in seen and max(s) < 10**12: seen.add(s); new.append(s)
        front = new
    return sorted({x for t in seen for x in t})[:n]
def _partitions(n):
    p = [1] + [0]*(n + 5)
    for k in range(1, n + 5):
        for m in range(k, n + 5): p[m] += p[m - k]
    return p[:n]
def _bell(n):
    row, out = [1], [1]
    while len(out) < n:
        nr = [row[-1]]
        for x in row: nr.append(nr[-1] + x)
        row = nr; out.append(row[0])
    return out
def _catalan(n): return [math.comb(2*k, k)//(k + 1) for k in range(n)]
def _motzkin(n):
    m = [1, 1]
    for k in range(2, n): m.append(((2*k + 1)*m[-1] + (3*k - 3)*m[-2])//(k + 2))
    return m[:n]
def _phi(n): return [sum(1 for j in range(1, k + 1) if math.gcd(j, k) == 1) for k in range(1, n + 1)]
def _sigma(n): return [sum(d for d in range(1, k + 1) if k % d == 0) for k in range(1, n + 1)]
def _collatz(n):
    def L(k):
        c = 0
        while k != 1: k = k//2 if k % 2 == 0 else 3*k + 1; c += 1
        return c
    return [L(k) for k in range(1, n + 1)]
def _lookandsay(n):
    s, out = '1', []
    for _ in range(min(n, 40)): out.append(len(s)); s = ''.join(f'{len(list(g))}{d}' for d, g in itertools.groupby(s))
    return out
FAMILIES = {
    'primes': lambda n: _primes(n), 'fibonacci': lambda n: _rec(0, 1, lambda s: s[-1] + s[-2], n), 'lucas': lambda n: _rec(2, 1, lambda s: s[-1] + s[-2], n),
    'pell': lambda n: _rec(0, 1, lambda s: 2*s[-1] + s[-2], n), 'pell_lucas': lambda n: _rec(2, 2, lambda s: 2*s[-1] + s[-2], n),
    'tribonacci': lambda n: _trib(n), 'padovan': lambda n: _pad(n), 'perrin': lambda n: _perrin(n),
    'markov': _markov, 'catalan': _catalan, 'motzkin': _motzkin, 'bell': _bell, 'partitions': _partitions,
    'triangular': lambda n: [k*(k + 1)//2 for k in range(n)], 'squares': lambda n: [k*k for k in range(n)], 'cubes': lambda n: [k**3 for k in range(n)],
    'powers_of_2': lambda n: [2**k for k in range(n)], 'powers_of_3': lambda n: [3**k for k in range(n)], 'factorials': lambda n: [math.factorial(k) for k in range(n)],
    'mersenne_exponents': lambda n: [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423][:n],
    'perfect_numbers': lambda n: [6, 28, 496, 8128, 33550336, 8589869056, 137438691328][:n], 'euler_phi': _phi, 'sigma': _sigma,
    'collatz_steps': _collatz, 'look_and_say_lengths': _lookandsay,
    'vortex_doubling_mod9': lambda n: [pow(2, k, 9) or 9 for k in range(n)], 'digital_roots_of_n': lambda n: [(k - 1) % 9 + 1 for k in range(1, n + 1)],
}
def _trib(n):
    s = [0, 0, 1]
    while len(s) < n: s.append(s[-1] + s[-2] + s[-3])
    return s[:n]
def _pad(n):
    s = [1, 1, 1]
    while len(s) < n: s.append(s[-2] + s[-3])
    return s[:n]
def _perrin(n):
    s = [3, 0, 2]
    while len(s) < n: s.append(s[-2] + s[-3])
    return s[:n]

@lru_cache(None)
def _table(n=60): return {k: f(n) for k, f in FAMILIES.items()}

def berlekamp_massey(xs):
    """shortest linear recurrence over the rationals: x_k = c1 x_{k-1} + ... + cL x_{k-L}"""
    s = [Fraction(x) for x in xs]; C, B = [Fraction(1)], [Fraction(1)]; L, m, b = 0, 1, Fraction(1)
    for n in range(len(s)):
        d = s[n] + sum(C[i]*s[n - i] for i in range(1, L + 1))
        if d == 0: m += 1; continue
        T = C[:]; coef = d/b; C = C + [Fraction(0)]*(len(B) + m - len(C))
        for i, x in enumerate(B): C[i + m] -= coef*x
        if 2*L <= n: L, B, b, m = n + 1 - L, T, d, 1
        else: m += 1
    return [-c for c in C[1:L + 1]]

def poly_fit(xs):
    """degree of the first constant finite-difference row (polynomial in the index)"""
    d, k = list(xs), 0
    while len(d) > 2 and len(set(d)) > 1: d = [b - a for a, b in zip(d, d[1:])]; k += 1
    return k if len(d) > 2 and len(set(d)) == 1 else None

def sequence(xs, n_next=5):
    xs = [int(x) for x in xs]; out = dict(terms=xs, families=[], recurrence=None, polynomial_degree=None, next=None, oeis=[])
    for name, s in _table(max(60, len(xs) + 10)).items():
        for off in range(0, len(s) - len(xs) + 1):
            if s[off:off + len(xs)] == xs: out['families'].append(dict(family=name, offset=off, exact=True)); break
        else:   # affine image a*s + b of a family (catches shifted or scaled copies)
            for off in range(0, len(s) - len(xs) + 1):
                w = s[off:off + len(xs)]
                if len(set(w)) < 2: continue
                i, j = next((i, j) for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] != w[j])
                a = Fraction(xs[j] - xs[i], w[j] - w[i]); b = xs[i] - a*w[i]
                if a != 0 and all(a*w[k] + b == xs[k] for k in range(len(xs))) and len(xs) >= 5:
                    out['families'].append(dict(family=name, offset=off, exact=False, map=f'{a}*s + {b}')); break
    if len(xs) >= 4:
        c = berlekamp_massey(xs)
        if c and 2*len(c) < len(xs):   # trustworthy only when the data is at least twice the order
            out['recurrence'] = [str(x) for x in c]; nxt = list(map(Fraction, xs))
            for _ in range(n_next): nxt.append(sum(ci*nxt[-1 - i] for i, ci in enumerate(c)))
            out['next'] = [str(x) for x in nxt[len(xs):]]
            r = _roots(c); out['growth'] = r
    out['polynomial_degree'] = poly_fit(xs)
    if os.path.exists(OEIS):
        key = ',' + ','.join(map(str, xs)) + ','
        with open(OEIS, encoding='utf-8', errors='ignore') as f:
            for line in f:
                if key in line: out['oeis'].append(line.split()[0])
                if len(out['oeis']) >= 10: break
    else: out['oeis_note'] = 'OEIS file not installed (cloud_runs/oeis/stripped); built-in families only'
    return out
def _roots(c):
    try:
        import numpy as np
        r = np.roots([1] + [-float(x) for x in c]); m = max(abs(r)); return dict(dominant=float(m), golden_sq=bool(abs(m - 2.6180339887) < 1e-6), golden=bool(abs(m - 1.6180339887) < 1e-6), silver=bool(abs(m - 2.4142135624) < 1e-6))
    except Exception: return None

# ---------------------------------------------------------------- constants
def constant(x, digits=15):
    import mpmath as mp
    mp.mp.dps = max(30, digits + 5); X = mp.mpf(str(x)) if isinstance(x, str) else mp.mpf(x)
    phi, sil = (1 + mp.sqrt(5))/2, 1 + mp.sqrt(2)
    named = dict(pi=mp.pi, e=mp.e, phi=phi, silver=sil, sqrt2=mp.sqrt(2), sqrt3=mp.sqrt(3), ln2=mp.log(2), zeta3=mp.zeta(3), euler_gamma=mp.euler, catalan=mp.catalan)
    tol = mp.mpf(10)**(-digits + 3)
    out = dict(value=str(X), identify=None, pslq=None, powers=[], continued_fraction=None)
    try: out['identify'] = mp.identify(X, named, tol=tol)
    except Exception as e: out['identify_error'] = str(e)[:100]
    for k, v in (('phi', phi), ('silver', sil), ('pi', mp.pi), ('e', mp.e)):
        p = mp.log(abs(X))/mp.log(v) if X else 0
        if X and abs(p - mp.nint(p)) < 1e-9 and abs(p) < 60: out['powers'].append(f'{k}^{int(mp.nint(p))}')
    cf, y = [], X
    for _ in range(14):
        a = int(mp.floor(y)); cf.append(a); y = y - a
        if abs(y) < tol: break
        y = 1/y
    out['continued_fraction'] = cf
    return out

# ---------------------------------------------------------------- classical ciphers
EN = 'etaoinshrdlcumwfgypbvkjxqz'
ENF = dict(zip(string.ascii_lowercase, [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.15, 0.77, 4.0, 2.4, 6.7, 7.5, 1.9, 0.095, 6.0, 6.3, 9.1, 2.8, 0.98, 2.4, 0.15, 2.0, 0.074]))
@lru_cache(None)
def _quad():
    """English quadgram log-probabilities from word frequencies (wordfreq), sampled into running text without spaces"""
    import wordfreq
    words = wordfreq.top_n_list('en', 30000); w = [wordfreq.word_frequency(x, 'en') for x in words]
    rng = random.Random(7); txt = ''.join(re.sub('[^a-z]', '', x) for x in rng.choices(words, w, k=300000))
    from collections import Counter
    C = Counter(txt[i:i + 4] for i in range(len(txt) - 3)); N = sum(C.values())
    return {k: math.log10(v/N) for k, v in C.items()}, math.log10(0.01/N)
def fitness(t):
    Q, floor = _quad(); t = re.sub('[^a-z]', '', t.lower()); return sum(Q.get(t[i:i + 4], floor) for i in range(len(t) - 3))/max(len(t) - 3, 1)
def ic(t):
    t = re.sub('[^a-z]', '', t.lower()); n = len(t); return sum(t.count(c)*(t.count(c) - 1) for c in set(t))/max(n*(n - 1), 1)
def chi2(t):
    t = re.sub('[^a-z]', '', t.lower()); n = max(len(t), 1); return sum((t.count(c) - n*ENF[c]/100)**2/(n*ENF[c]/100) for c in string.ascii_lowercase)
def _shift(t, k): return ''.join(chr((ord(c) - 97 + k) % 26 + 97) if c.islower() else chr((ord(c) - 65 + k) % 26 + 65) if c.isupper() else c for c in t)
def caesar(t): return max(((k, _shift(t, -k)) for k in range(26)), key=lambda r: fitness(r[1]))
def atbash(t): return ''.join(chr(219 - ord(c)) if c.islower() else chr(155 - ord(c)) if c.isupper() else c for c in t)
def vigenere(t, maxlen=20):
    s = re.sub('[^a-z]', '', t.lower()); best = None
    for L in range(1, min(maxlen, max(1, len(s)//4)) + 1):
        cols = [s[i::L] for i in range(L)]; mic = sum(ic(c) for c in cols)/L
        if mic < 0.055 and L > 1: continue   # English columns sit near 0.066; random near 0.038
        key = ''.join(chr(97 + min(range(26), key=lambda k: chi2(_shift(c, -k)))) for c in cols)
        pt = _vdec(t, key); f = fitness(pt)
        if best is None or f > best[2] + 0.05: best = (L, key, f, pt)
    return dict(key_length=best[0], key=best[1], plaintext=best[3], fitness=best[2]) if best else None
def _vdec(t, key):
    out, j = [], 0
    for c in t:
        if c.isalpha(): k = ord(key[j % len(key)]) - 97; out.append(_shift(c, -k)); j += 1
        else: out.append(c)
    return ''.join(out)
def railfence(t, maxr=10):
    def dec(c, r):
        pat = list(range(r)) + list(range(r - 2, 0, -1)); idx = [pat[i % len(pat)] for i in range(len(c))]
        order = sorted(range(len(c)), key=lambda i: (idx[i], i)); out = [''] * len(c)
        for ch, i in zip(c, order): out[i] = ch
        return ''.join(out)
    return max(((r, dec(t, r)) for r in range(2, maxr + 1)), key=lambda x: fitness(x[1]))
def substitution(t, restarts=12, kicks=150, seed=0):
    """steepest-ascent over all letter swaps (repeat until no swap helps), from the frequency key and random restarts; best total quadgram score wins"""
    s = re.sub('[^a-z]', '', t.lower()); rng = random.Random(seed); Q, floor = _quad(); L = string.ascii_lowercase
    def score(k):
        x = s.translate(str.maketrans(L, k)); return sum(Q.get(x[i:i + 4], floor) for i in range(len(x) - 3))
    order = sorted(L, key=lambda c: -s.count(c)); fk = ''.join(dict(zip(order, EN))[c] for c in L)
    best = (score(fk), fk)
    def climb(k):
        k = list(k); f = score(''.join(k)); better = True
        while better:
            better = False
            for i in range(26):
                for j in range(i + 1, 26):
                    k[i], k[j] = k[j], k[i]; g = score(''.join(k))
                    if g > f: f = g; better = True
                    else: k[i], k[j] = k[j], k[i]
        return f, ''.join(k)
    for r in range(restarts):
        f, k = climb(fk if r == 0 else ''.join(rng.sample(L, 26)))
        if f > best[0]: best = (f, k)
    for _ in range(kicks):   # iterated local search: kick the best key with a few random swaps and climb again
        k = list(best[1])
        for _ in range(rng.randint(2, 4)): i, j = rng.sample(range(26), 2); k[i], k[j] = k[j], k[i]
        f, k = climb(''.join(k))
        if f > best[0]: best = (f, k)
    k = dict(zip(L, best[1]))
    return dict(key=best[1], plaintext=''.join((k[c.lower()].upper() if c.isupper() else k[c]) if c.lower() in k and c.isalpha() else c for c in t), fitness=best[0]/max(len(s) - 3, 1))
def decodings(t):
    out = {}; s = t.strip()
    for name, f in (('base64', lambda x: base64.b64decode(x, validate=True)), ('base32', base64.b32decode), ('hex', bytes.fromhex),
                    ('binary', lambda x: int(re.sub(r'\s', '', x), 2).to_bytes((len(re.sub(r'\s', '', x)) + 7)//8, 'big'))):
        try:
            b = f(s); d = b.decode('utf-8')
            if d.isprintable() and len(d) >= 2: out[name] = d
        except Exception: pass
    return out
def cipher(t):
    """analyse first, then try the cheap breaks in order; the best English-likeness wins (plainest explanation first)"""
    A = dict(length=len(t), letters=len(re.sub('[^A-Za-z]', '', t)), ic=round(ic(t), 4), chi2_english=round(chi2(t), 1), fitness=round(fitness(t), 3), decodings=decodings(t))
    A['reading'] = ('looks like English already' if A['fitness'] > -3.2 else 'monoalphabetic (IC near English 0.066): Caesar, Atbash, substitution or transposition' if A['ic'] > 0.058
                    else 'polyalphabetic or random (IC low): try Vigenere; near 0.038 = random or modern')
    tries = []
    k, p = caesar(t); tries.append(('caesar', f'shift {k}', p))
    tries.append(('atbash', '', atbash(t)))
    r, p = railfence(t); tries.append(('rail fence', f'{r} rails', p))
    v = vigenere(t)
    if v: tries.append(('vigenere', f"key {v['key']}", v['plaintext']))
    if A['ic'] > 0.055 and A['letters'] >= 60 and max(fitness(p) for _, _, p in tries) < -3.9: s = substitution(t); tries.append(('substitution', f"key {s['key']}", s['plaintext']))
    simple = ['caesar', 'atbash', 'rail fence', 'vigenere', 'substitution']
    tries = sorted(((n, k, p, fitness(p)) for n, k, p in tries), key=lambda x: -x[3]); top = tries[0][3]
    A['tries'] = [dict(method=n, key=k, fitness=round(f, 3), plaintext=p[:400]) for n, k, p, f in tries]
    A['best'] = min((x for x in A['tries'] if x['fitness'] >= top - 0.05), key=lambda x: simple.index(x['method']))   # simplest method that reads as well as the best
    return A

# ---------------------------------------------------------------- self-test
def selftest():
    R = {}
    R['seq_markov'] = any(f['family'] == 'markov' for f in sequence([1, 2, 5, 13, 29, 34])['families']); s = sequence([1, 2, 5, 13, 34, 89, 233]); R['seq_odd_fib'] = s['recurrence'] == ['3', '-1'] and s['growth']['golden_sq']
    s = sequence([2, 3, 5, 7, 11, 13]); R['seq_primes'] = any(f['family'] == 'primes' for f in s['families'])
    s = sequence([1, 4, 9, 16, 25, 36]); R['seq_poly'] = s['polynomial_degree'] == 2
    s = sequence([1, 2, 5, 12, 29, 70, 169]); R['seq_pell_silver'] = s['recurrence'] == ['2', '1'] and s['growth']['silver']
    c = constant('1.6180339887498948482'); R['const_phi'] = 'phi' in str(c['identify']) or 'phi^1' in c['powers']
    c = constant('1.2020569031595942854'); R['const_zeta3'] = 'zeta3' in str(c['identify'])
    pt = ('it was the best of times it was the worst of times it was the age of wisdom it was the age of foolishness it was the epoch of belief '
          'it was the epoch of incredulity it was the season of light it was the season of darkness')
    R['caesar'] = cipher(_shift(pt, 7))['best']['plaintext'] == pt
    R['vigenere'] = cipher(_vdec(pt, ''.join(chr((26 - (ord(c) - 97)) % 26 + 97) for c in 'lemon')))['best']['key'].endswith('lemon')
    key = dict(zip(string.ascii_lowercase, random.Random(3).sample(string.ascii_lowercase, 26)))
    sub = ''.join(key.get(c, c) for c in pt); got = substitution(sub)['plaintext']
    R['substitution'] = sum(a == b for a, b in zip(got, pt))/len(pt) > 0.9
    R['base64'] = decodings(base64.b64encode(b'hello sieve').decode()).get('base64') == 'hello sieve'
    R = {k: bool(v) for k, v in R.items()}; R["PASS"] = all(R.values()); return R

if __name__ == '__main__':
    if '--selftest' in sys.argv: print(json.dumps(selftest(), indent=1))
