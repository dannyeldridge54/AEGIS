import hashlib, json, math, os, sys, time
import sys as _sys
_sys.set_int_max_str_digits(0) if hasattr(_sys, 'set_int_max_str_digits') else None   # big strings: no 4300-digit limit (D2581 crash)
from multiprocessing import Pool, cpu_count
try:
    import gmpy2; from gmpy2 import mpz; GM = True
except Exception:
    try:   # isolated mode hides the user site-packages; look there for gmpy2 (read-only import of an installed package)
        import site; _sys.path.append(site.getusersitepackages()); import gmpy2; from gmpy2 import mpz; GM = True
    except Exception:
        mpz = int; GM = False
START = int(sys.argv[1]) if len(sys.argv) > 1 else 140001
BATCH = int(sys.argv[2]) if len(sys.argv) > 2 else 8
RINGS0 = [17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
def isprime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13): 
        if n % q == 0: return n == q
    i = 17
    while i*i <= n:
        if n % i == 0: return False
        i += 2
    return True
def classes(p, wheel_primes):
    W = 4
    for r in wheel_primes: W *= r
    return W, [k for k in range(W) if (2*k*p + 1) % 8 in (1, 7) and all((2*k*p + 1) % r for r in wheel_primes)]
def trial(args):
    p, wheel_primes, rings = args; t = time.time()
    W, cl = classes(p, wheel_primes); b = 0
    while True:
        for c in cl:
            k = b + c
            if k == 0: continue
            if k > 200000: return (p, None, time.time() - t)
            q = 2*k*p + 1
            if q > 2**32: return (p, None, time.time() - t)
            if any(q % r == 0 and q != r for r in rings): continue
            if pow(2, p, q) == 1: return (p, q, time.time() - t)
        b += W
def ll(p):
    M = (mpz(1) << p) - 1; s = mpz(4)
    for _ in range(p - 2):
        s = s*s - 2; s = (s & M) + (s >> p)
        if s >= M: s = (s & M) + (s >> p)
        if s >= M: s -= M
    return (p, s == 0 or s == M)
def isqrt(n): return int(gmpy2.isqrt(n)) if GM else math.isqrt(n)
def rho_string(M):
    def tonelli(n, P):
        Q, S = P - 1, 0
        while Q % 2 == 0: Q //= 2; S += 1
        z = 2
        while pow(z, (P - 1)//2, P) != P - 1: z += 1
        Mx, c, t, R = S, pow(z, Q, P), pow(n, Q, P), pow(n, (Q + 1)//2, P)
        while t != 1:
            i, tt = 0, t
            while tt != 1: tt = tt*tt % P; i += 1
            b = pow(c, 1 << (Mx - i - 1), P); Mx, c, t, R = i, b*b % P, t*b*b % P, R*b % P
        return R
    if M % 4 == 3:   # every Mersenne prime is 3 mod 4: sqrt(-3) = (-3)^((M+1)/4) mod M, one power (fast with gmpy2)
        x0 = int(pow(mpz((-3) % M), (mpz(M) + 1)//4, mpz(M)))
        if (x0*x0 - (-3)) % M: x0 = int(tonelli((-3) % M, M))
    else: x0 = int(tonelli((-3) % M, M))
    if x0 % 2 != 1: x0 = M - x0
    N4 = 4*M; r0, r1 = N4, x0; lim = isqrt(N4)
    while r1 > lim: r0, r1 = r1, r0 % r1
    x = r1; rem = N4 - x*x
    if rem % 3: return None
    y2 = rem//3; y = isqrt(y2)
    if y*y != y2: return None
    n = y; m = (x - n)//2
    if m*m + m*n + n*n != M: m = (-x - n)//2
    return (m, n) if m*m + m*n + n*n == M else None
def load():
    if os.path.exists('state.json'): return json.load(open('state.json'))
    return dict(furthest=dict(A=START - 1, B=START - 1), wheel_primes=[3, 5, 7, 11, 13], rings=RINGS0, turn=0, found=[], folds=[], used_gmpy2=GM)
def next_batch(after, strand, n):
    out, p = [], after + 1
    while len(out) < n:
        if isprime(p) and p % 4 == (1 if strand == 'A' else 3): out.append(p)
        p += 1
    return out
def save(st): json.dump(st, open('state.tmp', 'w')); os.replace('state.tmp', 'state.json')
if __name__ == '__main__':
    st = load(); save(st); workers = max(1, cpu_count()//2)
    with Pool(workers) as pool, open('helix_index.jsonl', 'a') as idx:
        while True:
            for strand in ('A', 'B'):
                st['turn'] += 1; batch = next_batch(st['furthest'][strand], strand, BATCH)
                trying = None
                if st['turn'] % 25 == 0 and st['rings'] and math.prod([4] + st['wheel_primes'] + [st['rings'][0]]) <= 2e7:
                    trying = st['rings'][0]; wp, rg = st['wheel_primes'] + [trying], st['rings'][1:]
                else: wp, rg = st['wheel_primes'], st['rings']
                tr = pool.map(trial, [(p, wp, rg) for p in batch]); ttime = sum(x[2] for x in tr)/len(tr)
                if trying is not None:
                    base = pool.map(trial, [(p, st['wheel_primes'], st['rings']) for p in batch]); btime = sum(x[2] for x in base)/len(base)
                    kept = ttime < btime and [x[1] for x in tr] == [x[1] for x in base]
                    st['folds'].append(dict(turn=st['turn'], prime=trying, trial_s=ttime, before_s=btime, kept=kept))
                    if kept: st['wheel_primes'], st['rings'] = wp, rg
                surv = [p for p, q, _ in tr if q is None]
                res = dict(pool.map(ll, surv)) if surv else {}
                for p, q, dt in tr:
                    rec = dict(h=hashlib.sha256(f'mersenne|{p}'.encode()).hexdigest()[:12], p=p, strand=strand, turn=st['turn'])
                    if q: rec.update(status='factor', q=q, q_rho_split=q % 3 == 1, q_i_split=q % 4 == 1)
                    elif res.get(p):
                        M = (1 << p) - 1; s = rho_string(M); ok = s is not None
                        rec.update(status='PRIME', rho_hash=hashlib.sha256(f'rho|{s[0]}|{s[1]}'.encode()).hexdigest()[:12] if s else None, string_ok=ok)
                        st['found'].append(dict(p=p, strand=strand, string_ok=ok, when=time.time()))
                    else: rec.update(status='composite_LL')
                    idx.write(json.dumps(rec) + '\n')
                idx.flush(); st['furthest'][strand] = batch[-1]; st['updated'] = time.time(); save(st)
