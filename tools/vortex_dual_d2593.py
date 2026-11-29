"""D2593 (PREREG_D2593_VORTEX_DUAL_ENGINE)."""
import json, random
random.seed(2593)
def orbit(g, m):
    o, x = [1], g % m
    while x != 1: o.append(x); x = x*g % m
    return o
T1 = {k: len(orbit(2, 3**k)) == 2*3**(k - 1) for k in range(1, 9)}
T2 = {k: orbit(pow(2, -1, 3**k), 3**k) == [1] + orbit(2, 3**k)[1:][::-1] for k in range(1, 9)}
def blocks(x, k):
    b = []
    while x: b.append(x % 10**k); x //= 10**k
    return b or [0]
def P(x, k): return sum(blocks(x, k)) % (10**k - 1)
def N(x, k): return sum(v if i % 2 == 0 else -v for i, v in enumerate(blocks(x, k))) % (10**k + 1)
def G(rp, rn, k):
    mp, mn = 10**k - 1, 10**k + 1; M = mp*mn
    return (rp*mn*pow(mn, -1, mp) + rn*mp*pow(mp, -1, mn)) % M
T3 = {}
for k in (1, 2, 4, 8, 16):
    ok = 0
    for _ in range(1000):
        a, b = random.randrange(10**k), random.randrange(10**k)
        rp = P(a, k)*P(b, k) % (10**k - 1); rn = N(a, k)*N(b, k) % (10**k + 1)
        ok += G(rp, rn, k) == a*b
    T3[k] = ok
T4 = {}
for k in (1, 2, 4, 8):
    ok = 0
    for _ in range(1000):
        x = random.randrange(10**(4*k)); ok += G(P(x, k), N(x, k), k) == P(x, 2*k)
    T4[k] = ok
circles = {k: orbit(2, 3**k)[:12] for k in (1, 2, 3)}
res = dict(T1=T1, T2=T2, T3=T3, T4=T4, circles=circles, pass_all=all(T1.values()) and all(T2.values()) and all(v == 1000 for v in T3.values()) and all(v == 1000 for v in T4.values()))
res['verdict'] = 'MAPS-EXACTLY' if res['pass_all'] else 'PARTIAL'
json.dump(res, open('field_tests/results/d2593_vortex_dual.json', 'w'), indent=1)
print(json.dumps(res))
