import hashlib, json, math
R = 512; MERS = {2**k - 1 for k in range(2, 22)}
def sieve(n):
    s = bytearray([1])*(n + 1); s[0:2] = b'\x00\x00'
    for p in range(2, int(n**0.5) + 1):
        if s[p]: s[p*p::p] = bytearray(len(s[p*p::p]))
    return s
P = sieve(3*R*R + 3); MP = {m for m in MERS if m < len(P) and P[m]}
def eis_prime(m, n, N):
    if P[N] and (N % 3 == 1 or N == 3): return True
    q = int(round(math.sqrt(N)))
    return q*q == N and P[q] and q % 3 == 2 and math.gcd(abs(m), abs(n)) == q and (m//q, n//q) in {(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)}
def gau_prime(m, n, N):
    if P[N] and (N == 2 or N % 4 == 1): return True
    q = int(round(math.sqrt(N)))
    return q*q == N and P[q] and q % 4 == 3 and (abs(m), abs(n)) in {(q, 0), (0, q)}
summ = {}
for knot, normf, primef in (('rho', lambda m, n: m*m + m*n + n*n, eis_prime), ('i', lambda m, n: m*m + n*n, gau_prime)):
    plus = minus = 0; byR = {}; reaches = [2**k for k in range(1, 10)]
    with open(f'index_{knot}.jsonl', 'w') as f:
        for m in range(-R, R + 1):
            for n in range(-R, R + 1):
                if m == 0 and n == 0: continue
                N = normf(m, n); orient = '+' if (m > 0 or (m == 0 and n > 0)) else '-'
                pr = primef(m, n, N); reach = max(abs(m), abs(n))
                if orient == '+': plus += 1
                else: minus += 1
                for r in reaches:
                    if reach <= r:
                        b = byR.setdefault(r, [0, 0, 0]); b[0] += pr; b[1] += N in MERS; b[2] += N in MP
                f.write(json.dumps(dict(h=hashlib.sha256(f'{knot}|{m}|{n}'.encode()).hexdigest()[:12], m=m, n=n, o=orient, N=N, prim=math.gcd(abs(m), abs(n)) == 1, prime=pr,
                                        mersenne=N in MERS, mersenne_prime=N in MP)) + '\n')
    summ[knot] = dict(plus=plus, minus=minus, by_reach={str(r): dict(prime_strings=v[0], mersenne_norm_strings=v[1], mersenne_prime_norm_strings=v[2]) for r, v in sorted(byR.items())})
ref = [16, 44, 118, 360, 1134, 3702]
got = [summ['rho']['by_reach'][str(2**k)]['prime_strings'] for k in range(1, 7)]
res = dict(mirror_rho=int(summ['rho']['plus'] == summ['rho']['minus']), mirror_i=int(summ['i']['plus'] == summ['i']['minus']), replication=int(got == ref), got=got, summary=summ)
json.dump(res, open('summary.json', 'w'), indent=1)
print(json.dumps(dict(mirror_rho=res['mirror_rho'], mirror_i=res['mirror_i'], replication=res['replication'], got=got)))
