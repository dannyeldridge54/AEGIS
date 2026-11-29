"""D2580 (PREREG_D2580_MERSENNE_ENGINE): sieve -> trial factor -> Lucas-Lehmer -> rho string, two workers, 90-minute wall clock."""
import hashlib, json, math, os, sys, time
import sys as _sys
_sys.set_int_max_str_digits(0) if hasattr(_sys, 'set_int_max_str_digits') else None   # big strings: no 4300-digit limit (D2581 crash)
from multiprocessing import Pool
import gmpy2
from gmpy2 import mpz
KNOWN = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213, 19937, 21701, 23209, 44497, 86243, 110503, 132049, 216091,
         756839, 859433, 1257787, 1398269, 2976221, 3021377, 6972593]
def primes_upto(n):
    s = bytearray([1])*(n + 1); s[0:2] = b'\x00\x00'
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]
def trial(p, qmax=2**32):
    M = None; k = 1
    while True:
        q = 2*k*p + 1
        if q > qmax or (p < 64 and q*q > (1 << p)): return None
        if q % 8 in (1, 7) and pow(2, p, q) == 1: return q
        k += 1
        if k > 200000: return None   # cap the trial work per exponent (reported)
def ll(p):
    if p == 2: return True
    M = (mpz(1) << p) - 1; s = mpz(4)
    for _ in range(p - 2): s = (s*s - 2) % M
    return s == 0
def work(p):
    t = time.time(); f = trial(p)
    if f: return (p, False, f'factor {f}', time.time() - t)
    return (p, ll(p), 'LL', time.time() - t)
def rho_string(M):
    """m^2 + mn + n^2 = M  <=>  (2m + n)^2 + 3 n^2 = 4M. Cornacchia on x^2 + 3y^2 = 4M."""
    if M == 3: return (1, 1)
    r = gmpy2.mpz(0)
    # sqrt(-3) mod M via Tonelli-Shanks (M prime, M = 1 mod 3)
    a = (-3) % M
    def tonelli(n, P):
        Q, S = P - 1, 0
        while Q % 2 == 0: Q //= 2; S += 1
        z = mpz(2)
        while gmpy2.legendre(z, P) != -1: z += 1
        Mx, c, t, R = S, pow(z, Q, P), pow(n, Q, P), pow(n, (Q + 1)//2, P)
        while t != 1:
            i, tt = 0, t
            while tt != 1: tt = tt*tt % P; i += 1
            b = pow(c, 1 << (Mx - i - 1), P); Mx, c, t, R = i, b*b % P, t*b*b % P, R*b % P
        return R
    x0 = tonelli(mpz(a), mpz(M))
    if x0 % 2 != 1: x0 = M - x0          # need x = n0 odd for 4M form: work with x^2 = -3 mod 4M
    N4 = 4*M; r0, r1 = N4, x0; lim = gmpy2.isqrt(N4)
    while r1 > lim: r0, r1 = r1, r0 % r1
    x = r1; rem = N4 - x*x
    if rem % 3: return None
    y2 = rem//3; y = gmpy2.isqrt(y2)
    if y*y != y2: return None
    n = int(y); m = (int(x) - n)//2
    if m*m + m*n + n*n != M: m = (-int(x) - n)//2
    return (m, n) if m*m + m*n + n*n == M else None
if __name__ == '__main__':
    t0 = time.time(); WALL = 90*60; out = dict(found=[], tested_upto=0, composite=0, by_factor=0)
    ps = primes_upto(300000)
    with Pool(2) as pool:
        it = pool.imap(work, ps, chunksize=1)
        for p, isP, how, dt in it:
            if time.time() - t0 > WALL: break
            out['tested_upto'] = p
            if isP:
                M = (1 << p) - 1; s = rho_string(M) if p > 2 else (1, 1)
                ok = s is not None and s[0]**2 + s[0]*s[1] + s[1]**2 == M
                sq = (M % 4 == 3)
                e = dict(p=p, digits=len(str(M)) if p < 50000 else int(p*math.log10(2)) + 1, rho_string=[str(s[0]), str(s[1])] if s else None, string_ok=ok, never_at_i=sq,
                         hash=hashlib.sha256(f'rho|{s[0]}|{s[1]}'.encode()).hexdigest()[:12] if s else None, ll_seconds=dt)
                out['found'].append(e); print(f'M_{p} prime ({e["digits"]} digits), rho string ok={ok}, {dt:.2f}s, elapsed {time.time()-t0:.0f}s', flush=True)
            else:
                out['composite'] += 1; out['by_factor'] += how.startswith('factor')
            if p % 2000 < 3: json.dump(out, open('geometry/mersenne_index_v1.json', 'w'), indent=1)
        pool.terminate()
    fp = [e['p'] for e in out['found']]; ref = [k for k in KNOWN if k <= out['tested_upto']]
    out['matches_known'] = fp == ref; out['all_strings_ok'] = all(e['string_ok'] for e in out['found'] if e['p'] > 2)
    out['verdict'] = 'PASS' if out['matches_known'] and out['all_strings_ok'] else 'FAIL'; out['seconds'] = time.time() - t0
    json.dump(out, open('geometry/mersenne_index_v1.json', 'w'), indent=1); print(out['verdict'], 'found', len(fp), 'tested up to p =', out['tested_upto'], 'known in range', len(ref))
