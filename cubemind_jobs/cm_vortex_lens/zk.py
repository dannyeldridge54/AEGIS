import cmath, math
B2K = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6, -3617/510, 43867/798, -174611/330, 854513/138, -236364091/2730]
def hurwitz(s, a, N=60):
    """Euler-Maclaurin Hurwitz zeta, complex s != 1, a > 0."""
    tot = sum((k + a)**(-s) for k in range(N)); x = N + a
    tot += x**(1 - s)/(s - 1) + 0.5*x**(-s)
    fact = 1.0; poch = s; term_pow = x**(-s - 1)
    for j, b in enumerate(B2K, start=1):
        fact *= (2*j - 1)*(2*j) if j > 1 else 2
        tot += b/fact*poch*term_pow
        poch *= (s + 2*j - 1)*(s + 2*j); term_pow /= x*x
    return tot
def zeta(s): return hurwitz(s, 1.0)
def L3(s): return 3**(-s)*(hurwitz(s, 1/3) - hurwitz(s, 2/3))
def zK(s): return zeta(s)*L3(s)
