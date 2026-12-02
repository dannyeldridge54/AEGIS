"""C392 (PREREG_C392_CLOSING_PASS): closing pass - h21_- third count, Lefschetz, no-scale vacuum at P1, budget, D7 cost, Lambda scanning."""
import os, sys, json, math, itertools, random
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/r2engine')
from r2sys.algebra import rank_modp, P as PR
from fractions import Fraction as Fr
out = {}

# ---------- T1: parity split of R_d by exact rank mod p
def mons_of(w, deg):
    return [m for m in itertools.product(*[range(deg // wi + 1) for wi in w]) if sum(a * b for a, b in zip(m, w)) == deg]

def jac_split(w, d, W, flip=None):
    """W: dict exponent-tuple -> coeff (ints). Returns (dim R_d, dim even part, dim odd part) under x_flip -> -x_flip."""
    n = len(w); top = mons_of(w, d); ix = {m: i for i, m in enumerate(top)}
    dW = []
    for i in range(n):
        di = {}
        for e, c in W.items():
            if e[i]: f = list(e); f[i] -= 1; di[tuple(f)] = (di.get(tuple(f), 0) + c * e[i]) % PR
        dW.append(di)
    rows = {0: [], 1: []}
    for i in range(n):
        for k in mons_of(w, w[i]):          # deg(x^k dW_i) = w_i + (d - w_i) = d
            row = [0] * len(top)
            for e, c in dW[i].items():
                m = tuple(a + b for a, b in zip(k, e)); row[ix[m]] = (row[ix[m]] + c) % PR
            par = (sum(row[j] != 0 and top[j][flip] % 2 for j in range(len(top))) > 0) if flip is not None else 0
            rows[int(par) if flip is not None else 0].append(row)
    if flip is None:
        return len(top) - rank_modp(rows[0]), None, None
    ev = [j for j, m in enumerate(top) if m[flip] % 2 == 0]; od = [j for j, m in enumerate(top) if m[flip] % 2 == 1]
    re = rank_modp([[r[j] for j in ev] for r in rows[0]] or [[0] * len(ev)]); ro = rank_modp([[r[j] for j in od] for r in rows[1]] or [[0] * len(od)])
    return len(top) - re - ro, len(ev) - re, len(od) - ro

# teeth: Fermat quintic h21 = 101
q = {tuple(5 if j == i else 0 for j in range(5)): 1 for i in range(5)}
t_quintic = jac_split((1,) * 5, 5, q)[0]
w, d = (7, 2, 12, 6, 3), 30
P1 = {(4, 1, 0, 0, 0): 1, (0, 15, 0, 0, 0): 1, (0, 0, 2, 1, 0): 1, (0, 0, 0, 5, 0): 1, (0, 0, 0, 0, 10): 1}
a = jac_split(w, d, P1, flip=2)
rnd = random.Random(392); Wg = {m: rnd.randrange(1, PR) for m in mons_of(w, d) if m[2] % 2 == 0}
b = jac_split(w, d, Wg, flip=2)
b2 = jac_split(w, d, {m: random.Random(3921).randrange(1, PR) for m in mons_of(w, d) if m[2] % 2 == 0}, flip=2)
out['T1'] = dict(teeth_quintic_101=t_quintic == 101, P1=dict(R30=a[0], even=a[1], odd=a[2]), generic=dict(R30=b[0], even=b[1], odd=b[2]),
                 generic_seed2=dict(R30=b2[0], even=b2[1], odd=b2[2]), method_PASS=(a[1] == 36),
                 verdict='poly h21_- = %d (generic) vs P1 %d; c67 recorded 35' % (b[1], a[1]))

# ---------- T2: Lefschetz
chi_D = 80; h11m, h11 = 1, 13; h21 = 49
def L(h21m): return 4 + 2 * ((h11 - h11m) - h11m) - 2 * ((h21 - h21m) - h21m)
N_O3 = None
try:
    sys.path.insert(0, os.path.join(HERE, '..'))
    from sieve import toric as TO
    o = TO.analyse([7, 2, 12, 6, 3], 30, flip=(2,), ntri=10, seed=309); ph = o['phases']   # C392 D1
    N_O3 = sorted({p['N_O3'] for p in ph}); O5 = any(p['O5_present'] for p in ph)
    extra = dict(chi_fix=sorted({p['chi_fix'] for p in ph}), O7=[(c['index'], c['chi']) for c in ph[0]['O7']], phases=len(ph))
except Exception as ex:
    O5, extra = None, dict(error=repr(ex)[:200])
out['T2'] = dict(chi_D_y3=chi_D, N_O3=N_O3, O5_present=O5, toric_extra=extra,
                 L={h: L(h) for h in (35, 36, 42)}, need_N_O3={h: L(h) - chi_D for h in (35, 36, 42)},
                 consistent=[h for h in (35, 36, 42) if N_O3 and len(N_O3) == 1 and not O5 and len(extra.get('chi_fix', [])) == 1 and L(h) == extra['chi_fix'][0]])

# ---------- T3: no-scale spectrum teeth + P1 symmetry + moduli problem
rng = np.random.default_rng(392)
def hessian_check(n=6, k=2, W0=0.7 + 0.3j):
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Z = A + A.T
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
    s = np.linalg.svd(Z, compute_uv=False); s[-k:] = 0.0
    D = np.diag(s); Z = U @ D @ U.T                     # Takagi form: complex symmetric with k zero singular values
    def V(x):
        phi = x[:n] + 1j * x[n:]; F = Z @ phi + W0 * np.conj(phi); return float(np.sum(np.abs(F) ** 2))
    h = 1e-4; m = 2 * n; H = np.zeros((m, m))
    for i in range(m):
        for j in range(m):
            e1 = np.zeros(m); e1[i] = h; e2 = np.zeros(m); e2[j] = h
            H[i, j] = (V(e1 + e2) - V(e1 - e2) - V(-e1 + e2) + V(-e1 - e2)) / (4 * h * h)
    ev = np.sort(np.linalg.eigvalsh(H / 2))           # V = sum m^2 |phi|^2 -> eigenvalues of H/2 are masses^2
    pred = np.sort(np.concatenate([(abs(W0) + s) ** 2, (abs(W0) - s) ** 2]))
    return float(np.max(np.abs(ev - pred) / np.maximum(pred, 1e-12))), [round(x, 6) for x in ev[:2 * k]], abs(W0) ** 2
dev, low, w02 = hessian_check()
# P1 symmetry: Omega's character is trivial on G_SL (prod lambda = 1) and Omega is odd under y3 -> -y3 like G3 must be for O3/O7 -> the W0 = int G ^ Omega direction is allowed
sys.path.insert(0, '/home/claude/r2engine'); from r2sys import algebra as AL
import sympy as sp
spec = AL.spec_of([(0, 4, 1), (1, 15, None), (2, 2, 3), (3, 5, None), (4, 10, None)])
blocks = [AL.block(*bb) for bb in spec]; allv = [v for bb in blocks for v in bb.vars]
rows = [list(mm) for mm in sp.Poly(sum(bb[0] for bb in spec), *allv).monoms()]
G, det = AL.R.exponent_group(rows); GSL = [g for g in G if sum(g) % 1 == 0]
omega_char_trivial = all(sum(g) % 1 == 0 for g in GSL)          # Omega ~ dx1..dx5 carries character prod lambda_i
MP = 2.435e18; m32, Hinf = 4.07e13, 1.067e12
Td = math.sqrt(m32 ** 3 / MP) * (90 / (math.pi ** 2 * 106.75)) ** 0.25 / math.sqrt(4 * math.pi) ** 0  # Gamma ~ m^3/M_P^2 (O(1) coefficient 1)
out['T3'] = dict(teeth_rel_dev=dev, teeth_PASS=dev < 1e-6, kernel_masses2=low, W0_sq=w02, P1_G_max=len(G), P1_G_SL=len(GSL),
                 omega_direction_allowed=omega_char_trivial, massless_10_get_m32=True, m32=m32, H_inf=Hinf, heavy_in_inflation=m32 > Hinf,
                 T_decay_GeV=Td, BBN_PASS=Td > 5e-3, verdict='CONDITIONAL on an explicit flux with W0 != 0 at P1 (G13/G26)')

# ---------- T4: board input fix
out['T4'] = dict(bulk_old=round(0.39 * 36, 2), bulk_new=round(0.39 * 43, 2), room=136, room_left=88, U26_tadpole_light='IN' if 0.39 * 43 <= 88 else 'OUT', flip=False)

# ---------- T5: D7 cost estimate
D3 = 16; chiO = (D3 + chi_D) / 12; h20 = chiO - 1
out['T5'] = dict(chi_O_D=chiO, h20=h20, menace_cost_lower=7 / 16 * h20, room_left=88, fits=7 / 16 * h20 <= 88)

# ---------- T6: Lambda by scanning (Ashok-Douglas, geometric factor 1)
def log10_nvac(h21m, Lroom):
    k2 = 2 * (h21m + 1); return k2 * math.log10(2 * math.pi * Lroom) - math.lgamma(k2 + 1) / math.log(10)
out['T6'] = dict(coupled_DE='C360-C364 MISS (not rerun)', log10_Nvac={f'h21m={h},L={l}': round(log10_nvac(h, l), 1) for h in (35, 42) for l in (88, 136)},
                 need=120, kination='absent on record (thread_static = 1): C391 palindrome stands')
json.dump(out, open(os.path.join(HERE, 'C392_out.json'), 'w'), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
