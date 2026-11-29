import json, hashlib, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zk import zK, zeta, L3
def is_prime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
def ll(p):
    if p == 2: return True
    M = (1 << p) - 1; s = 4
    for _ in range(p - 2):
        s = s*s - 2; s = (s & M) + (s >> p); s = (s & M) + (s >> p)
        if s >= M: s -= M
    return s == 0
found = []; p = 1
while len(found) < 20:
    p += 1
    if is_prime(p) and ll(p): found.append(p)
REF1 = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423]
mods = all(((1 << q) - 1) % 3 == 1 and ((1 << q) - 1) % 4 == 3 for q in found if q > 2)
c1 = found == REF1 and mods
val = 6*(math.sqrt(3)/2)**1.5*(zeta(1.5)*L3(1.5)).real; c2 = abs(val/8.89274510040 - 1) < 1e-9
f = lambda t: abs(zK(complex(0.5, t)))
ts = [0.5 + 0.01*k for k in range(int(29.5/0.01) + 1)]; v = [f(t) for t in ts]
cand = [ts[i] for i in range(1, len(v) - 1) if v[i] < v[i - 1] and v[i] < v[i + 1] and v[i] < 0.5]
def golden(a, b):
    g = (math.sqrt(5) - 1)/2
    c, d = b - g*(b - a), a + g*(b - a)
    while b - a > 1e-9:
        if f(c) < f(d): b = d
        else: a = c
        c, d = b - g*(b - a), a + g*(b - a)
    return (a + b)/2
zeros = [z for z in (golden(t - 0.01, t + 0.01) for t in cand) if f(z) < 1e-8]
REF3 = sorted([14.13472514, 21.02203964, 25.01085758, 8.039737156, 11.24920621, 15.70461918, 18.2619975, 20.45577081, 24.05941486, 26.57786874, 28.21816451])
match = len(zeros) == 11 and all(abs(z - r) < 1e-6 for z, r in zip(sorted(zeros), REF3))
onl = all(f(z) < 1e-8 and abs(zK(complex(0.4, z))) > 1e-3 and abs(zK(complex(0.6, z))) > 1e-3 for z in zeros)
c3 = match and onl
res = dict(c1_ok=int(c1), c2_ok=int(c2), c3_ok=int(c3), mersenne_exponents=found, identity_value=val, zeros=sorted(zeros), category='hypothesis/H-D2592')
res['hash'] = hashlib.sha256(json.dumps(res, sort_keys=True).encode()).hexdigest()[:12]
print(json.dumps(res))
