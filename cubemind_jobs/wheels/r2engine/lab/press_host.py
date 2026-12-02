"""C398 R5 press: for (host weights, d, O7 flip): pick the smallest Fermat/2-chain invertible point compatible with the flip, build its exact
cycle lattice (checkpointed), take the Omega-orbit isotypic sublattice, realise tau's imaginary unit by the Gauss-sum operator
T = sum_u chi_D(u) X^u (eigenvalue chi_D(u0) * g on Omega's partner u0, g = Gauss sum, so F = a H + b T H is ISD on the forbidden set),
and return the tadpole form q_T(H) = <T H, H> (N = b q_T(H), g_s = 1 / (b |g|)). usage: press_host.py w1,..,w5 d flip"""
import os, sys, json, math, itertools, time, hashlib
os.environ.setdefault('SYMPY_GROUND_TYPES', 'python')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
from fractions import Fraction as Fr
import numpy as np, sympy as sp, flint
from lattice import Block, kron_all, invariant_functionals, int_kernel
from r2sys import algebra as AL
from r2sys.checkpoint import stage
from weight_screen import screen


def block_specs(terms, w, d):
    """terms -> list of (exps, q, var indices) for Fermat and n-chain blocks (z1^a1 z2 + ... + zn^an); None if a loop occurs"""
    pointer = {i: j for i, a, j in terms}; expo = {i: a for i, a, j in terms}; target = {j for _, _, j in terms if j is not None}
    blocks, used = [], set()
    for i, a, j in terms:
        if i in target or i in used: continue                      # chains start at a variable nobody points to
        chain = [i]
        while pointer.get(chain[-1]) is not None:
            nxt = pointer[chain[-1]]
            if nxt in chain: return None                             # loop
            chain.append(nxt)
        blocks.append((tuple(expo[v] for v in chain), tuple(Fr(w[v], d) for v in chain), tuple(chain))); used |= set(chain)
    return blocks if len(used) == len(w) else None


def pick_point(w, d, flip):
    AL.W_, AL.D = tuple(w), d; best = None
    for p in AL.enumerate_points():
        if not all(a % 2 == 0 for i, a, j in p if i == flip) or any(j == flip for _, _, j in p): continue
        bs = block_specs(p, w, d)
        if not bs: continue
        mu = 1
        for e, q, v in bs: mu *= Block(e, q).mu
        if best is None or mu < best[0]: best = (mu, p, bs)
    return best


def lattice(bs, tag):
    def compute():
        bl = [Block(e, q) for e, q, v in bs]
        for b in bl: b.set_phi(b.phi_varolin())
        Jm = kron_all([b.act(b.J) for b in bl]); F = invariant_functionals([Jm], [1])
        LT = kron_all([np.array(flint.fmpz_mat([[int(x) for x in row] for row in b.S]).inv().tolist(), dtype=object) for b in bl]).T
        return dict(F=F, Q=F.dot(LT).dot(F.T))
    import lattice as _lat; compute.deps = (_lat,)
    return stage(f'lattice_{tag}', dict(bs=[(e, [str(x) for x in q], v) for e, q, v in bs]), compute)


def press(w, d, flip, terms=None):
    t0 = time.time(); scr = screen(tuple(w), d)
    if terms is not None:
        bs_ = block_specs(terms, w, d); pk = None
        if bs_:
            mu_ = 1
            for e, q, v in bs_: mu_ *= Block(e, q).mu
            pk = (mu_, terms, bs_)
    else: pk = pick_point(w, d, flip)
    if not pk: return dict(error='no Fermat/2-chain point compatible with the flip')
    mu, p, bs = pk; tag = f"{'_'.join(map(str, w))}_{d}_x{flip}" + ('' if terms is None else '_' + hashlib.sha1(json.dumps(p).encode()).hexdigest()[:8])
    L = lattice(bs, tag); F, Q = L['F'], L['Q']; r = F.shape[0]; dJ = d
    bl = [Block(e, q) for e, q, v in bs]
    for b in bl: b.set_phi(b.phi_varolin())
    order = [v for e, q, vs in bs for v in vs]                                  # tensor variable order
    # group elements as block exponent tuples (powers of each block generator)
    def qvec(ks): return [tuple((k * x) % 1 for x in b.g) for k, b in zip(ks, bl)]
    def sumq(ks): return sum(sum(v) for v in qvec(ks)) % 1
    qs = [sum(Fr(1)*x for x in b.q) for b in bl]
    # Omega's character value on an element = exp(2 pi i sum q(g)); its order = max order over block generators of sum q
    ordO = math.lcm(*[(sum(b.g)).denominator for b in bl])
    gstar = next(ks for ks in itertools.product(*[range(b.order) for b in bl]) if sumq(ks) == Fr(1, ordO))
    fpos = order.index(flip); bi = next(i for i, (e, q, vs) in enumerate(bs) if flip in vs); within = bs[bi][2].index(flip)
    sig_q = [tuple(Fr(0) for _ in b.g) for b in bl]; sig_q[bi] = tuple(Fr(1, 2) if k == within else Fr(0) for k in range(len(bl[bi].g)))
    def A_of(qv): return kron_all([b.act(q) for b, q in zip(bl, qv)])
    # columns basis for exact solves
    Fl = flint.fmpz_mat([[int(x) for x in row] for row in F])
    piv, cur = [], np.zeros((r, 0))
    Ff = np.array(F, dtype=float)
    for j in range(F.shape[1]):
        t = np.hstack([cur, Ff[:, j:j + 1]])
        if np.linalg.matrix_rank(t) > cur.shape[1]: cur = t; piv.append(j)
        if len(piv) == r: break
    Fs_inv = flint.fmpq_mat(flint.fmpz_mat([[int(F[i, j]) for j in piv] for i in range(r)])).inv()
    mus = [b.mu for b in bl]
    def apply_right(M, mats):                          # M (r x prod mu) times kron(mats): blockwise along each tensor axis, never forming the kron
        T = M.reshape([M.shape[0]] + mus)
        for ax, A in enumerate(mats):
            T = np.moveaxis(np.tensordot(T, A, axes=([1 + ax], [0])), -1, 1 + ax)
        return T.reshape(M.shape[0], -1)
    def R_of(qv):
        FA = apply_right(F, [b.act(q) for b, q in zip(bl, qv)]); return flint.fmpq_mat(flint.fmpz_mat([[int(FA[i, j]) for j in piv] for i in range(r)])) * Fs_inv
    X = R_of(qvec(gstar)); S = R_of(sig_q)
    to_sp = lambda M: sp.Matrix([[sp.Rational(int(M[i, j].p), int(M[i, j].q)) for j in range(M.ncols())] for i in range(M.nrows())])
    Xs, Ss = to_sp(X), to_sp(S)
    xs = sp.symbols('xs'); phi = sp.cyclotomic_poly(ordO, xs)
    def polyM(pol, M):
        P = sp.zeros(M.rows); Mk = sp.eye(M.rows)
        for c in reversed(sp.Poly(pol, xs).all_coeffs()): P += c * Mk; Mk = Mk * M
        return P
    def lker(Mm):
        den = sp.ilcm(*[x.q for x in Mm if x != 0]) if any(x != 0 for x in Mm) else 1
        return sp.Matrix(int_kernel(np.array((Mm.T * den).tolist(), dtype=object)).tolist())
    # G_SL-invariant sublattice first (Omega's orbit lives there), then the primitive part under X inside it
    gsl = [ks for ks in itertools.product(*[range(b.order) for b in bl]) if sumq(ks) == 0]
    gens, span = [], {tuple(0 for _ in bl)}
    for ks in gsl:
        if ks in span: continue
        gens.append(ks); frontier = list(span)
        while frontier:
            nx = []
            for a in frontier:
                for c in gens:
                    t_ = tuple((x + y) % b.order for x, y, b in zip(a, c, bl))
                    if t_ not in span: span.add(t_); nx.append(t_)
            frontier = nx
        if len(span) == len(gsl): break
    Rg = [to_sp(R_of(qvec(ks))) for ks in gens]
    Lsym = lker(sp.Matrix.hstack(*[(Rm - sp.eye(r)) for Rm in Rg])) if Rg else sp.eye(r)
    Xsym = Lsym * Xs * Lsym.T * (Lsym * Lsym.T).inv()
    KO = lker(polyM(phi, Xsym)) * Lsym                                                    # Omega isotypic part (sigma-odd automatically)
    sig_odd = (KO * Ss + KO).is_zero_matrix
    # Gauss-sum operator T = sum_u chi(u) X^u with chi the quadratic character of the CM field (forbidden set = +1)
    import host_scan2 as HS
    hs = HS.scan_point(p, tuple(w), d, flip); Fb = set(hs.get('forbidden', [])); assert hs.get('omega_order') == ordO, ('orbit order mismatch', hs.get('omega_order'), ordO)
    T = sp.zeros(r); Xp = sp.eye(r); powers = {}
    for k in range(ordO): powers[k] = Xp; Xp = Xp * Xs
    chi = {u: (1 if u in Fb else -1) for u in range(1, ordO) if math.gcd(u, ordO) == 1}
    for k, c in chi.items(): T += c * powers[k]
    g2c = complex(sp.N(sum(c * sp.exp(2 * sp.pi * sp.I * k / ordO) for k, c in chi.items()) ** 2, 40))
    g2 = sp.Integer(round(g2c.real)) if abs(g2c.imag) < 1e-9 and abs(g2c.real - round(g2c.real)) < 1e-9 else sp.nsimplify(g2c)   # a quadratic Gauss sum squared is an integer
    T_ok = ((KO * T * T) - g2 * KO).is_zero_matrix                                      # T^2 = g^2 on the Omega part (T realises sqrt(-D))
    Qm = sp.Matrix(Q.tolist()) / dJ
    TO = KO * T                                                                          # T acting on Omega-part rows: (row) T
    B = TO * Qm * KO.T; qf = (B + B.T) / 2 * sp.Rational(1, 1)
    # Gauss sum magnitude on Omega's character
    g = sum(c * sp.exp(2 * sp.pi * sp.I * k / ordO) for k, c in chi.items()); g_abs = float(sp.Abs(sp.N(g, 30)))
    # small vectors
    n = KO.rows
    qf_np = np.array([[float(qf[i, j]) for j in range(n)] for i in range(n)])    # exact rationals, small denominators: float is exact enough
    if n > 12: return dict(error=f'Omega part rank {n} too large for the grid', rank=r)
    R_ = 1 if n > 8 else 2
    grid = np.array(list(itertools.product(range(-R_, R_ + 1), repeat=n)), dtype=float); grid = grid[np.any(grid != 0, axis=1)]
    vals = np.einsum('ij,jk,ik->i', grid, qf_np, grid); vals = np.round(vals, 9)
    pos = sorted(set(v for v in vals if v > 1e-9)); neg = sorted(set(v for v in vals if v < -1e-9))
    if not pos and not neg: return dict(error='tadpole form vanishes on the Omega part', omega_rank=n, sym_rank=Lsym.rows, rank=r, T_ok=bool(T_ok))
    sign = 1 if pos and (not neg or len(pos) >= len(neg)) else -1
    qmin = float(min(pos)) if sign == 1 else float(-max(neg))
    eig = sorted(np.linalg.eigvalsh(qf_np).round(6).tolist())
    # half-step tau = a + b (1 + sqrt(-D))/2: needs (H + T H)/2 integral; tadpole N = b q(H)/2, Im tau = b |g| / 2
    Tco = (KO * T) * KO.T * (KO * KO.T).inv()
    half = []
    if all(x.q == 1 for x in Tco):
        Tn = np.array([[int(Tco[i, j]) for j in range(n)] for i in range(n)])
        sub = [v for v in grid if np.all(np.mod((v.astype(int) @ (np.eye(n, dtype=int) + Tn)), 2) == 0)]
        if sub:
            sv = np.array(sub); hv = np.round(np.einsum('ij,jk,ik->i', sv, qf_np, sv) * sign, 9); hv = hv[hv > 1e-9]
            if len(hv): half = [float(hv.min())]
    steps = []
    for b in range(1, 9):
        steps.append(dict(step='full', b=b, g_s=1 / (b * g_abs), N=b * qmin))
        if half: steps.append(dict(step='half', b=b, g_s=2 / (b * g_abs), N=b * half[0] / 2))
    steps.sort(key=lambda x: -x['g_s'])
    return dict(tau_steps=steps, half_step_allowed=bool(half), q_min_half=half[0] if half else None, weights=list(w), d=d, flip=flip, point=p, mu=mu, rank=r, omega_rank=n, ord_omega=ordO, field=scr['field'], gauss=g_abs,
                q_min=qmin, definite=(not neg) or (not pos), eigenvalues=eig, T_squared=str(g2), T_ok=bool(T_ok), sigma_odd=bool(sig_odd), N_times_gs=qmin / g_abs, seconds=round(time.time() - t0, 1))


if __name__ == '__main__':
    w = [int(x) for x in sys.argv[1].split(',')]; d = int(sys.argv[2]); flip = int(sys.argv[3])
    terms = json.loads(sys.argv[4]) if len(sys.argv) > 4 else None
    print(json.dumps(press(w, d, flip, terms), default=str), flush=True)
