import hashlib, json, math, os, time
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
LO, HI = 100000, 140000
def primes(lo, hi):
    s = bytearray([1])*(hi + 1); s[0:2] = b'\x00\x00'
    for i in range(2, int(hi**0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(lo, hi + 1) if s[i]]
W = 60060
RINGS = [17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
_CL = {}
def trial(p, qmax=2**32, kcap=200000):
    cl = _CL.get(p) or [k for k in range(W) if (2*k*p + 1) % 8 in (1, 7) and all((2*k*p + 1) % r for r in (3, 5, 7, 11, 13))]; b = 0
    while True:
        for c in cl:
            k = b + c
            if k == 0: continue
            if k > kcap: return None
            q = 2*k*p + 1
            if q > qmax: return None
            if any(q % r == 0 and q != r for r in RINGS): continue
            if pow(2, p, q) == 1: return q
        b += W
def ll(p):
    M = (mpz(1) << p) - 1; s = mpz(4)
    for _ in range(p - 2):
        s = s*s - 2; s = (s & M) + (s >> p)
        if s >= M: s = (s & M) + (s >> p)
        if s >= M: s -= M
    return s == 0 or s == M
def work(p):
    t = time.time(); f = trial(p)
    return (p, False, f, time.time() - t) if f else (p, ll(p), None, time.time() - t)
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
if __name__ == '__main__':
    ps = primes(LO, HI); found = []; done = 0; t0 = time.time(); fac = 0
    with Pool(max(1, cpu_count() - 1)) as pool:
        for p, isP, f, dt in pool.imap_unordered(work, ps, chunksize=1):
            done += 1; fac += f is not None
            if isP:
                M = (1 << p) - 1; s = rho_string(M); ok = s is not None and s[0]**2 + s[0]*s[1] + s[1]**2 == M
                found.append(dict(p=p, digits=int(p*math.log10(2)) + 1, string_ok=ok, hash=hashlib.sha256(f'rho|{s[0]}|{s[1]}'.encode()).hexdigest()[:12] if s else None,
                                  string_head=[str(s[0])[:40], str(s[1])[:40]] if s else None))
            json.dump(dict(done=done, of=len(ps), found=found, factored=fac, used_gmpy2=GM, seconds=time.time() - t0), open('progress.json', 'w'))
    fp = sorted(e['p'] for e in found)
    print(json.dumps(dict(found_ok=int(fp == [110503, 132049]), strings_ok=int(all(e['string_ok'] for e in found)), used_gmpy2=int(GM), found=fp, tested=done, factored=fac, seconds=time.time() - t0)))
