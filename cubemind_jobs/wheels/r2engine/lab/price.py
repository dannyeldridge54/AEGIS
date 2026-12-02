"""C400 pricing rule (found C398/C399, confirmed blind on ee57 P5): for a W0-direct symmetric point with Omega-character order n and CM
character chi (forbidden set), the minimal ISD flux has N_flux x g_s = phi(n) * n / (2 |g|), g = sum_u chi(u) zeta_n^u (|g| = sqrt|disc|).
Calibration: 76d8 (n 30, Q(sqrt-15)) 31.0; w1-2-4-6-11 (n 24, Q(sqrt-2)) 33.9; ee57 (n 12, Q(i)) 12.0 - all exact matches of the press."""
import math, cmath
def gauss_abs(n, forbidden):
    Fb = set(forbidden); s = sum((1 if u in Fb else -1) * cmath.exp(2j * math.pi * u / n) for u in range(1, n) if math.gcd(u, n) == 1)
    return abs(s)
def N_gs(n, forbidden):
    phi = sum(1 for u in range(1, n) if math.gcd(u, n) == 1)
    return phi * n / (2 * gauss_abs(n, forbidden))
if __name__ == '__main__':
    print('76d8', round(N_gs(30, [u for u in (1,7,11,13,17,19,23,29) if u in (1,17,19,23)]), 2))
