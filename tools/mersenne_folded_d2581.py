"""D2581 (PREREG_D2581_FOLDED_ENGINE): ring-fold Lucas-Lehmer + 4620 wheel trial factoring + string association."""
import hashlib, json, math, sys, time
import sys as _sys
_sys.set_int_max_str_digits(0) if hasattr(_sys, 'set_int_max_str_digits') else None   # big strings: no 4300-digit limit (D2581 crash)
from multiprocessing import Pool
import gmpy2
from gmpy2 import mpz
sys.path.insert(0, 'tools')
base = {}; exec(open('tools/mersenne_engine_d2580.py').read().split("if __name__")[0], base)
KNOWN, primes_upto, rho_string, ll_old, trial_old = base['KNOWN'], base['primes_upto'], base['rho_string'], base['ll'], base['trial']
def ll_fold(p):
    if p == 2: return True
    M = (mpz(1) << p) - 1; s = mpz(4)
    for _ in range(p - 2):
        s = s*s - 2
        s = (s & M) + (s >> p)
        if s >= M: s = (s & M) + (s >> p)
        if s >= M: s -= M
    return s == 0 or s == M
W = 4620
def classes(p):
    return [k for k in range(W) if (2*k*p + 1) % 8 in (1, 7) and all((2*k*p + 1) % r for r in (3, 5, 7, 11))]
def trial_wheel(p, qmax=2**32, kcap=200000):
    cl = classes(p); base_k = 0
    while True:
        for c in cl:
            k = base_k + c
            if k == 0: continue
            if k > kcap: return None
            q = 2*k*p + 1
            if q > qmax or (p < 64 and q*q > (1 << p)): return None
            if pow(2, p, q) == 1: return q
        base_k += W
def assoc(q): return dict(q=q, rho_split=(q % 3 == 1), i_split=(q % 4 == 1))
def work(p):
    t = time.time(); f = trial_wheel(p)
    if f: return (p, False, f, time.time() - t)
    return (p, ll_fold(p), None, time.time() - t)
if __name__ == '__main__':
    # validation
    for p in primes_upto(5000):
        a = (trial_old(p) is None) and ll_old(p); b = (trial_wheel(p) is None) and ll_fold(p)
        if a != b: print('STOP: mismatch at', p); raise SystemExit
    sp = {}
    for p in (9689, 19937, 44497):
        t = time.time(); ll_old(p); t1 = time.time() - t; t = time.time(); r = ll_fold(p); t2 = time.time() - t; sp[p] = dict(old_s=t1, fold_s=t2, speedup=t1/t2, prime=r)
        print('p', p, f'old {t1:.2f}s fold {t2:.2f}s speedup x{t1/t2:.2f}', flush=True)
    t0 = time.time(); WALL = 90*60; out = dict(validation='identical for all prime p <= 5000', speedups=sp, found=[], factors=[], tested_upto=0)
    with Pool(2) as pool:
        for p, isP, f, dt in pool.imap(work, primes_upto(400000), chunksize=1):
            if time.time() - t0 > WALL: break
            out['tested_upto'] = p
            if f: out['factors'].append(dict(p=p, **assoc(f)))
            if isP:
                M = (1 << p) - 1; s = rho_string(M) if p > 2 else (1, 1); ok = s is not None and s[0]**2 + s[0]*s[1] + s[1]**2 == M
                out['found'].append(dict(p=p, digits=int(p*math.log10(2)) + 1, rho_string=[str(s[0]), str(s[1])] if s else None, string_ok=ok, never_at_i=(M % 4 == 3),
                                         hash=hashlib.sha256(f'rho|{s[0]}|{s[1]}'.encode()).hexdigest()[:12] if s else None, seconds=dt))
                print(f'M_{p} prime ({out["found"][-1]["digits"]} digits) string ok={ok} {dt:.1f}s elapsed {time.time()-t0:.0f}s', flush=True)
                json.dump(out, open('geometry/mersenne_index_v2.json', 'w'), indent=1)
        pool.terminate()
    fp = [e['p'] for e in out['found']]; ref = [k for k in KNOWN if k <= out['tested_upto']]
    F = out['factors']; out['factor_association'] = dict(n=len(F), rho_split=sum(x['rho_split'] for x in F), i_split=sum(x['i_split'] for x in F))
    out['matches_known'] = fp == ref; out['all_strings_ok'] = all(e['string_ok'] for e in out['found'])
    out['verdict'] = 'PASS' if out['matches_known'] and out['all_strings_ok'] else 'FAIL'
    json.dump(out, open('geometry/mersenne_index_v2.json', 'w'), indent=1); print(out['verdict'], 'found', len(fp), 'tested up to', out['tested_upto'], out['factor_association'])
