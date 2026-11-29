"""D2568 (PREREG_D2568_PULSE_UNCAPPED; D2567 engine, no cap): visible (rho), dark (i) and negative-space (s<->1-s) engines pulsing until stable."""
import json, math, time
import numpy as np
from scipy.special import k1, zeta
Z3 = zeta(3)
YV, YD = [1.0, 2.0, 5.0, 20.0], [1.5, 2.0, 5.0, 20.0]
def lattice(x, ys, R, prev=None):
    """sum over 0 < max(|m|,|n|) <= R of y^1.5/|z|^3 and its y-derivative; incremental from the previous box."""
    E = np.zeros(len(ys)); dE = np.zeros(len(ys)); y = np.array(ys)
    r0 = prev[0] if prev else 0
    for n in range(-R, R + 1):
        ms = np.arange(-R, R + 1)
        if abs(n) <= r0: ms = ms[np.abs(ms) > r0]
        if n == 0: ms = ms[ms != 0]
        if ms.size == 0: continue
        a = (ms[:, None] + n*x); q = a*a + (n*n)*(y[None, :]**2)
        E += (y**1.5*q**-1.5).sum(0); dE += (1.5*y**0.5*q**-1.5 - 3*n*n*y**2.5*q**-2.5).sum(0)
    if prev: E += prev[1]; dE += prev[2]
    return R, E, dE
def F_of(y, E, dE): return (4/9)*np.array(y)**2*(dE/E)**2
def sigma2(N):
    s = np.zeros(N + 1)
    for d in range(1, N + 1): s[d::d] += d*d
    return s
def negE(x, ys, N, s2):
    y = np.array(ys); n = np.arange(1, N + 1)
    c = np.cos(2*math.pi*n*x)
    E = -Z3*y**1.5/(2*math.pi**2) - y**-0.5/6
    dE = -1.5*Z3*y**0.5/(2*math.pi**2) + y**-1.5/12
    for i, yy in enumerate(y):
        arg = 2*math.pi*n*yy; K = k1(arg); w = s2[1:N + 1]/n*c
        E[i] += -(4/math.pi)*yy**0.5*(w*K).sum()
        dK = -(k1(arg)/arg + 0) - 0  # placeholder replaced below
        # d/dy [y^0.5 K1(2 pi n y)] = 0.5 y^-0.5 K1 + y^0.5 * 2 pi n * K1'(arg), K1' = -K0 - K1/arg
        from scipy.special import k0
        Kp = -k0(arg) - K/arg
        dE[i] += -(4/math.pi)*(w*(0.5*yy**-0.5*K + yy**0.5*2*math.pi*n*Kp)).sum()
    return E, dE
def eis_prime_count(R):
    lim = 3*R*R + 3; sv = np.ones(lim + 1, bool); sv[:2] = False
    for p in range(2, int(lim**0.5) + 1):
        if sv[p]: sv[p*p::p] = False
    m, n = np.meshgrid(np.arange(-R, R + 1), np.arange(-R, R + 1)); m, n = m.ravel(), n.ravel()
    N = m*m + m*n + n*n; ok = N > 0
    c1 = sv[N] & ((N % 3 == 1) | (N == 3))
    q = np.round(np.sqrt(N)).astype(int); sq = (q*q == N) & sv[q] & (q % 3 == 2)
    units = {(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)}  # m + n rho units: 1, rho, rho-1 (= rho^2), and negatives
    inert = np.zeros_like(ok)
    for i in np.where(sq & ok)[0]:
        g = math.gcd(abs(int(m[i])), abs(int(n[i])))
        if g == q[i] and (int(m[i])//g, int(n[i])//g) in units: inert[i] = True
    return int((ok & c1).sum() + inert.sum())
MERS = {2**k - 1 for k in range(2, 40)}
out = dict(pulses=[]); prevV = prevD = None; Fprev = None; stable_at = {}
s2 = sigma2(1 << 20); t0 = time.time()
p = 0
while True:
    p += 1
    R = 2**p
    prevV = lattice(0.5, YV, R, prevV); prevD = lattice(0.0, YD, R, prevD)
    FV, FD = F_of(YV, prevV[1], prevV[2]), F_of(YD, prevD[1], prevD[2])
    EN_V, dEN_V = negE(0.5, YV, R, s2); EN_D, dEN_D = negE(0.0, YD, R, s2)
    FN = np.concatenate([F_of(YV, EN_V, dEN_V), F_of(YD, EN_D, dEN_D)])
    cross = np.concatenate([np.abs(EN_V/(-prevV[1]/(4*math.pi**2)) - 1), np.abs(EN_D/(-prevD[1]/(4*math.pi**2)) - 1)])
    rec = dict(pulse=p, reach=R, strings_V=(2*R + 1)**2 - 1, strings_D=(2*R + 1)**2 - 1, wound_N=int(s2[1:R + 1].sum()), F_V=FV.tolist(), F_D=FD.tolist(), F_N=FN.tolist(),
               cross_max=float(cross.max()), seconds=time.time() - t0)
    if p <= 10: rec['eisenstein_primes_V'] = eis_prime_count(R)
    if Fprev is not None:
        ch = dict(V=float(np.max(np.abs(FV/Fprev[0] - 1))), D=float(np.max(np.abs(FD/Fprev[1] - 1))), N=float(np.max(np.abs(FN/Fprev[2] - 1))))
        rec['change'] = ch
        for k, v in ch.items():
            if v < 1e-4 and k not in stable_at: stable_at[k] = p
    Fprev = (FV, FD, FN)
    rec['mersenne_counts'] = [k for k in ('strings_V', 'wound_N', 'eisenstein_primes_V') if rec.get(k) in MERS]
    out['pulses'].append(rec); print(json.dumps({k: v for k, v in rec.items() if k not in ('F_V', 'F_D', 'F_N')}), flush=True)
    json.dump(out, open('field_tests/results/d2568_pulse_uncapped.json', 'w'), indent=1)
    if len(stable_at) == 3 and rec['cross_max'] < 1e-3: break
out['stable_at'] = stable_at; out['verdict'] = f"STABLE at pulse {max(stable_at.values())}" if len(stable_at) == 3 and out['pulses'][-1]['cross_max'] < 1e-3 else 'NOT-STABLE'
json.dump(out, open('field_tests/results/d2568_pulse_uncapped.json', 'w'), indent=1); print(out['verdict'], stable_at)
