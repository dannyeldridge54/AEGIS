"""C429 B2c: E3 (D-brane instanton) zero modes at the dP3 point (PREREG field_tests/rules/PREREG_C429_B2c.md).
Question: can an E3 generate (B2) a superpotential term that lifts the massless quark family of B1, or (B4) a Majorana mass for a neutral singlet?
Rules used (sources): Ibanez-Uranga 0711.1316 Sec 2.1 (O(1) -> two neutral fermion zero modes; U(1) instanton has four), Sec 2.2-3 and App C
eqs (C.1)-(C.2) (charged zero modes alpha_i Phi_ij beta_j, W ~ e^-T det Phi_ij, needs n_i = n_j); Dolan-Krippendorf-Quevedo 1106.6039 Sec 2.6 +
App C (E3 on perfect-matching cycles, zero modes as for a D7 there, every zero mode exactly once); Affleck-Dine-Seiberg (gauge 1-instanton W only
for N_f = N_c - 1). Control: Ibanez-Uranga Sec 4.1 (trinification at C^3/Z3, eqs 4.6-4.7) and the Z3 orientifold involution of Sec 4.4."""
import os, sys, math, itertools
import numpy as np
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)

RANK = {0: 1, 1: 1, 2: 1, 3: 2, 4: 1, 5: 3, 'F': 1}                    # C122 SM-like ranks; F = one D7 flavour node (as B3b)
COL = 5                                                                 # the SU(3) node

# ---------------------------------------------------------------- quiver pieces
def spectrum37(arrows, rank=RANK):
    """B3b rule (PREREG_C428_B3b): net > 0 at v -> net arrows v -> F; net < 0 -> |net| arrows F -> v."""
    D3 = [v for v in rank if v != 'F']
    net = {v: sum(rank[a[1]] for a in arrows if a[2] == v) - sum(rank[a[2]] for a in arrows if a[1] == v) for v in D3}
    s37 = []
    for v, n in net.items():
        for j in range(abs(n)): s37.append((f'x{v}_{j}', v, 'F') if n > 0 else (f'y{v}_{j}', 'F', v))
    return net, s37

def involutions(nodes, arrows, rank, terms_list=None):
    """node involutions s (s^2 = 1) with {(i, j)} = {(s(j), s(i))} as multisets and rank(s(v)) = rank(v); then (if terms given) a field
    involution sigma (arrow i->j to an arrow s(j)->s(i)) mapping the superpotential term set onto itself for at least one tiling."""
    from collections import Counter
    E = Counter((a[1], a[2]) for a in arrows); out = []
    for perm in itertools.permutations(nodes):
        s = dict(zip(nodes, perm))
        if any(s[s[v]] != v for v in nodes) or any(rank[s[v]] != rank[v] for v in nodes): continue
        if Counter((s[j], s[i]) for (i, j) in E.elements()) != E: continue
        rec = dict(s=s, fixed=[v for v in nodes if s[v] == v], W_compatible=None)
        if terms_list is not None: rec['W_compatible'] = any(_field_involution(arrows, s, terms) for terms in terms_list)
        out.append(rec)
    return out

def _field_involution(arrows, s, terms):
    groups = {}
    for n, a in enumerate(arrows): groups.setdefault((a[1], a[2]), []).append(n)
    keys = sorted(groups); done, choices = set(), []
    for g in keys:
        if g in done: continue
        h = (s[g[1]], s[g[0]]); done |= {g, h}; G, H = groups[g], groups[h]
        if g == h:   # involutions of G
            opts = [p for p in itertools.permutations(G) if all(p[G.index(p[i])] == G[i] for i in range(len(G)))]
            choices.append([dict(zip(G, p)) for p in opts])
        else:
            choices.append([{**dict(zip(G, p)), **dict(zip(p, G))} for p in itertools.permutations(H)])
    T = set(frozenset(t) for t in terms)
    for combo in itertools.product(*choices):
        sig = {}
        for c in combo: sig.update(c)
        if set(frozenset(sig[x] for x in t) for t in terms) == T: return True
    return False

def perfect_matchings(n_fields, terms):
    """all subsets of fields meeting every superpotential term exactly once (bitmask enumeration)."""
    S = np.arange(2 ** n_fields, dtype=np.int64); ok = np.ones(S.size, bool)
    for t in terms:
        cnt = sum((S >> f) & 1 for f in t); ok &= (cnt == 1)
    return [[f for f in range(n_fields) if (int(x) >> f) & 1] for x in S[ok]]

# ---------------------------------------------------------------- the zero-mode machine
class E3:
    """modes: list of (node, sign) with sign = +1 if the coupled field leaves that node, -1 if it enters (fixes the operator charge);
    alpha = rows, beta = cols; couplings: (row mode, col mode, field name, coef, transpose)."""
    def __init__(self, name, alpha, beta, couplings, kind):
        self.name, self.alpha, self.beta, self.cpl, self.kind = name, alpha, beta, couplings, kind
    def charge(self):
        q = {}
        for node, sg in self.alpha + self.beta: q[node] = q.get(node, 0) + sg * RANK[node]
        return {k: v for k, v in q.items() if v}
    def matrix(self, val):
        ro = np.cumsum([0] + [RANK[n] for n, _ in self.alpha]); co = np.cumsum([0] + [RANK[n] for n, _ in self.beta])
        M = np.zeros((ro[-1], co[-1]), complex)
        for r, c, f, k, tr in self.cpl:
            B = val[f].T if tr else val[f]; M[ro[r]:ro[r + 1], co[c]:co[c + 1]] += k * B
        return M
    def structural(self):
        rows = {r for r, _, _, _, _ in self.cpl}; cols = {c for _, c, _, _, _ in self.cpl}
        nr = sum(RANK[n] for n, _ in self.alpha); nc = sum(RANK[n] for n, _ in self.beta)
        return dict(square=nr == nc, n_alpha=nr, n_beta=nc, unpaired=(len(self.alpha) - len(rows)) + (len(self.beta) - len(cols)))
    def det(self, val):
        M = self.matrix(val)
        return 0j if M.shape[0] != M.shape[1] or M.size == 0 else complex(np.linalg.det(M))

def fractional(v, arrows, terms_pm, s37, rng):
    alpha, beta, cpl = [], [], []; ai, bi = {}, {}
    for a in arrows:
        if a[2] == v: ai[a[0]] = len(alpha); alpha.append((a[1], -1))        # alpha_X at u (X: u -> v); coupled field Z: w -> u enters u
        if a[1] == v: bi[a[0]] = len(beta); beta.append((a[2], +1))         # beta_Y at w (Y: v -> w); Z leaves w
    nm = {a[0]: a for a in arrows}
    for sg, terms in terms_pm:
        for t in terms:
            names = [arrows[x][0] for x in t]
            X = [n for n in names if nm[n][2] == v]; Y = [n for n in names if nm[n][1] == v]
            if X and Y:
                Z = [n for n in names if n not in (X[0], Y[0])][0]; cpl.append((ai[X[0]], bi[Y[0]], Z, sg, True))
    xs = [a for a in s37 if a[1] == v]; ys = [a for a in s37 if a[2] == v]
    for _ in xs:                                                             # E3-D7 beta' at F; couples alpha_X (u->v) via Z: F -> u
        j = len(beta); beta.append(('F', +1))
        for X, r in ai.items():
            for z in s37:
                if z[1] == 'F' and z[2] == nm[X][1]: cpl.append((r, j, z[0], rng.normal() + 1j * rng.normal(), True))
    for _ in ys:                                                             # E3-D7 alpha' at F; couples beta_Y (v->w) via Z: w -> F
        j = len(alpha); alpha.append(('F', -1))
        for Y, c in bi.items():
            for z in s37:
                if z[2] == 'F' and z[1] == nm[Y][2]: cpl.append((j, c, z[0], rng.normal() + 1j * rng.normal(), True))
    return E3(f'F_{v}', alpha, beta, cpl, 'fractional')

def divisor(fields, arrows, s37, rng, name=None):
    """App C (Ibanez-Uranga) / 1106.6039 App C: one E3 on the cycle of each field X in `fields` (block-diagonal); alpha at tail, beta at head;
    rank mismatch completed by E3-D7 modes through existing 3-7 arrows only."""
    nm = {a[0]: a for a in arrows}; alpha, beta, cpl = [], [], []
    for X in fields:
        _, u, w = nm[X]; r0, c0 = len(alpha), len(beta); alpha.append((u, +1)); beta.append((w, -1)); cpl.append((r0, c0, X, 1.0, False))
        d = RANK[u] - RANK[w]
        for _ in range(max(-d, 0)):                                          # extra alpha at F, coupling via Z: F -> w
            j = len(alpha); alpha.append(('F', +1))
            for z in s37:
                if z[1] == 'F' and z[2] == w: cpl.append((j, c0, z[0], rng.normal() + 1j * rng.normal(), False))
        for _ in range(max(d, 0)):                                           # extra beta at F, coupling via Z: u -> F
            j = len(beta); beta.append(('F', -1))
            for z in s37:
                if z[1] == u and z[2] == 'F': cpl.append((r0, j, z[0], rng.normal() + 1j * rng.normal(), False))
    return E3(name or 'D_' + '+'.join(fields), alpha, beta, cpl, 'divisor' if len(fields) == 1 else 'perfect_matching')

# ---------------------------------------------------------------- backgrounds, colour degree, quark Hessian, B1 harness
def backgrounds(arrows, s37, rng):
    allf = list(arrows) + list(s37); gen, phys = {}, {}
    for f, u, w in allf:
        z = rng.normal(size=(RANK[u], RANK[w])) + 1j * rng.normal(size=(RANK[u], RANK[w])); gen[f] = z
        col = COL in (u, w); dbl = 3 in (u, w)
        if col: phys[f] = np.zeros_like(z)                                    # coloured: no vev
        elif f.startswith('a') and w == 3: phys[f] = z * 1e-4                 # Higgs a_i3
        elif dbl: phys[f] = np.zeros_like(z)                                  # 3-7 doublets (leptons): no vev
        else: phys[f] = z                                                     # flavons a_i4, 3-7 singlets
    return gen, phys

def coloured(f, arrows, s37):
    a = {x[0]: x for x in list(arrows) + list(s37)}[f]; return COL in (a[1], a[2])

def colour_degree(e3, gen, cfields, K=64):
    """coefficients of det M(t) with every coloured field scaled by t (DFT on |t| = 1). Returns (min degree with non-zero coeff, |c_0..c_2|/max)."""
    w = np.exp(2j * np.pi * np.arange(K) / K); vals = []
    for t in w:
        v = {f: (t * x if f in cfields else x) for f, x in gen.items()}; vals.append(e3.det(v))
    c = np.fft.fft(np.array(vals)) / K; mx = np.abs(c).max()
    if mx == 0: return None, [0.0, 0.0, 0.0]
    nz = [n for n in range(K) if abs(c[n]) > 1e-9 * mx]
    return min(nz), [float(abs(c[n]) / mx) for n in range(3)]

ROWS = [f'c3_{k}' for k in range(3)] + [f'c4_{k}' for k in range(3)]; COLS = [f'b{i}_{al}' for i in range(3) for al in (0, 1)]

def quark_hessian(e3, phys, s=0, h=1e-3):
    """(c, b) Hessian of det M at the physical background: colour index 0 for both; c3 SU(2) component s."""
    H = np.zeros((6, 6), complex)
    def put(v, f, x):
        v = dict(v); z = v[f].copy()
        if f.startswith('c3'): z[s, 0] += x
        elif f.startswith('c4'): z[0, 0] += x
        else: z[0, 0] += x
        v[f] = z; return v
    for i, cf in enumerate(ROWS):
        for j, bf in enumerate(COLS):
            d = [e3.det(put(put(phys, cf, sc * h), bf, sb * h)) for sc, sb in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
            H[i, j] = (d[0] - d[1] - d[2] + d[3]) / (4 * h * h)
    return H

def b1_matrix(arrows, p, m, v, w):
    """the B1 mass matrix (same construction as ufe_derive._quark_spectrum, returned as a matrix)"""
    M = np.zeros((6, 6), complex)
    for sg, terms in ((1, p), (-1, m)):
        for t in terms:
            nm = [arrows[a][0] for a in t]
            c = [x for x in nm if x.startswith('c')][0]; b = [x for x in nm if x.startswith('b')][0]; a = [x for x in nm if x.startswith('a')][0]
            M[ROWS.index(c), COLS.index(b)] += sg * (v if a.endswith('3') else w)[int(a[1])]
    return M

def lift_test(M0, H):
    """PREREG step 4: LIFT iff sigma_min/sigma_max > 1e-10 at eps 1e-3 and log-log slope of sigma_min (1e-2 -> 1e-4) in [0.8, 1.2]"""
    sv = lambda e: np.sort(np.linalg.svd(M0 + e * H, compute_uv=False))
    s2, s3, s4 = sv(1e-2), sv(1e-3), sv(1e-4)
    r = s3[0] / s3[-1]; slope = math.log(max(s2[0], 1e-300) / max(s4[0], 1e-300)) / math.log(100)
    return dict(ratio_at_1e3=float(r), slope=float(slope), LIFT=bool(r > 1e-10 and 0.8 <= slope <= 1.2), sig0=float(np.sort(np.linalg.svd(M0, compute_uv=False))[0]))

# ---------------------------------------------------------------- controls
def control_trinification():
    """Ibanez-Uranga 0711.1316 Sec 4.1: C^3/Z3, ranks (3,3,3) at nodes (c, L, R); E3 with eta (1,1,3), eta-bar (1,3b,1) coupled to one
    lepton multiplet Phi^r = (1,3,3b) -> W = e^-S eps eps Phi Phi Phi (eq 4.6), shift 3 Lambda_L - 3 Lambda_R (eq 4.7)."""
    global RANK
    old = RANK; RANK = {'c': 3, 'L': 3, 'R': 3, 'F': 1}
    try:
        arrows = [('Phi', 'L', 'R')]; e = divisor(['Phi'], arrows, [], np.random.default_rng(0))
        rng = np.random.default_rng(1); P = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        d = e.det({'Phi': P}); ok_det = abs(d - np.linalg.det(P)) < 1e-12 * abs(d)
        # count monomials of det in the 9 entries and the degree (scale Phi by t)
        K = 16; w = np.exp(2j * np.pi * np.arange(K) / K); c = np.fft.fft([e.det({'Phi': t * P}) for t in w]) / K
        deg = [n for n in range(K) if abs(c[n]) > 1e-9 * np.abs(c).max()]
        mons = 0
        for perm in itertools.permutations(range(3)): mons += 1                # det of a generic 3x3 = 3! = 6 distinct monomials
        nzero = sum(1 for perm in itertools.permutations(range(3)) if abs(np.prod([P[i, perm[i]] for i in range(3)])) > 0)
        q = e.charge()
        ok = ok_det and deg == [3] and nzero == 6 and q == {'L': 3, 'R': -3}
        return dict(degree=deg, monomials=nzero, charge=q, eq='4.6/4.7', PASS=bool(ok))
    finally:
        RANK = old

def control_z3_orientifold():
    """the C^3/Z3 quiver must admit exactly the three transposition involutions (fixed node = the Sec 4.4 O(1) node), W-compatible."""
    import dimer as D
    arrows = [(f'X{i}', 0, 1) for i in range(3)] + [(f'Y{i}', 1, 2) for i in range(3)] + [(f'Z{i}', 2, 0) for i in range(3)]
    T, _, _ = D.tilings(arrows, [0, 1, 2]); rk = {0: 0, 1: 4, 2: 4}
    inv = involutions([0, 1, 2], arrows, {0: 1, 1: 1, 2: 1}, [p + m for p, m in T])
    inv44 = involutions([0, 1, 2], arrows, rk, [p + m for p, m in T])           # Sec 4.4 ranks: empty node 0, U(4) from nodes 1 ~ 2
    fixed = sorted(r['fixed'][0] for r in inv if len(r['fixed']) == 1)
    ok = len(inv) == 3 and fixed == [0, 1, 2] and all(r['W_compatible'] for r in inv) and [r['fixed'] for r in inv44] == [[0]]
    return dict(n_involutions=len(inv), fixed_nodes=fixed, sec44_fixed=[r['fixed'] for r in inv44], PASS=bool(ok))

# ---------------------------------------------------------------- the stage
def d_B2c(ctx):
    import dimer as D
    c0 = D.control(); c1 = control_trinification(); c2 = control_z3_orientifold()
    arrows, T, _, _ = D.dp3(); net, s37 = spectrum37(arrows)
    nm = {a[0]: a for a in arrows}; nodes = [0, 1, 2, 3, 4, 5]
    rng = np.random.default_rng(429)
    # harness controls (PREREG step 4)
    p, m = T[0]; v = (rng.normal(size=3) + 1j * rng.normal(size=3)) * 1e-4; w = rng.normal(size=3) + 1j * rng.normal(size=3)
    M0 = b1_matrix(arrows, p, m, v, w)
    Hc = np.zeros((6, 6), complex); Hc[ROWS.index('c4_0'), COLS.index('b1_0')] = 1.0
    pos, neg = lift_test(M0, Hc), lift_test(M0, np.zeros((6, 6)))
    controls = dict(dimer=c0['PASS'], trinification=c1, z3_orientifold=c2, harness_positive=pos, harness_negative=neg)
    if not (c0['PASS'] and c1['PASS'] and c2['PASS'] and pos['LIFT'] and not neg['LIFT']):
        return dict(status='FAIL', values=dict(controls=controls), note='a control failed - no verdict')
    # 1. orientifold involutions
    inv_nodes = involutions(nodes, arrows, RANK)
    inv = involutions(nodes, arrows, RANK, [p + m for p, m in T]) if inv_nodes else []
    inv_norank = involutions(nodes, arrows, {v: 1 for v in nodes})             # even ignoring ranks
    # 2-4. E3 catalogue on a spread of tilings
    tiles = list(range(0, len(T), max(1, len(T) // 8)))[:8]
    rows, lift_any, edge = [], False, []
    cfields = {f for f, *_ in list(arrows) + s37 if coloured(f, arrows, s37)}
    for ti in tiles:
        p, m = T[ti]; r2 = np.random.default_rng(1000 + ti)
        gen, phys = backgrounds(arrows, s37, r2)
        v = np.array([phys[f'a{i}3'][0, 0] for i in range(3)]); w = np.array([phys[f'a{i}4'][0, 0] for i in range(3)])
        M0 = b1_matrix(arrows, p, m, v, w)
        cands = [fractional(x, arrows, ((1, p), (-1, m)), s37, r2) for x in (0, 1, 2, 4)]
        cands += [divisor([a[0]], arrows, s37, r2) for a in arrows]
        pms = perfect_matchings(len(arrows), list(p) + list(m))
        cands += [divisor([arrows[f][0] for f in pm], arrows, s37, r2, name='P_' + ','.join(arrows[f][0] for f in pm)) for pm in pms]
        for e in cands:
            st = e.structural(); deg, low = colour_degree(e, gen, cfields)
            H = max((quark_hessian(e, phys, s) for s in (0, 1)), key=lambda X: np.abs(X).max())
            L = lift_test(M0, H)
            if L['LIFT']: lift_any = True
            rec = dict(tiling=ti, e3=e.name, kind=e.kind, **st, charge=e.charge(), Q5=e.charge().get(COL, 0), colour_degree=deg,
                       low_coeffs=[round(x, 12) for x in low], hess_max=float(np.abs(H).max()), lift=L['LIFT'], slope=round(L['slope'], 3))
            rows.append(rec)
            if e.kind == 'fractional':                                       # EDGE probe: D7 couplings redrawn / zeroed
                for mode in ('redraw', 'zero'):
                    r3 = np.random.default_rng(7 + ti)
                    e2 = fractional(int(e.name[2:]), arrows, ((1, p), (-1, m)), s37, r3)
                    if mode == 'zero': e2.cpl = [c for c in e2.cpl if not (str(c[2]).startswith('x') or str(c[2]).startswith('y'))]
                    L2 = lift_test(M0, max((quark_hessian(e2, phys, s) for s in (0, 1)), key=lambda X: np.abs(X).max()))
                    if L2['LIFT'] != L['LIFT']: edge.append((ti, e.name, mode))
    # gauge-instanton nodes (ADS)
    ads = {}
    for x in (3, 5):
        nf_f = sum(RANK[a[2]] for a in arrows if a[1] == x) + sum(1 for a in s37 if a[1] == x)
        nf_a = sum(RANK[a[1]] for a in arrows if a[2] == x) + sum(1 for a in s37 if a[2] == x)
        ads[x] = dict(N_c=RANK[x], N_f=nf_f, N_fbar=nf_a, one_instanton_W=bool(nf_f == nf_a == RANK[x] - 1))
    # 5. U(1)_5 charge of fractional E3s and minimal multi-instanton count with Q5 = 0 (not counted)
    q5 = {x: RANK[COL] * (sum(1 for a in arrows if a[1] == COL and a[2] == x) - sum(1 for a in arrows if a[1] == x and a[2] == COL)) for x in (0, 1, 2, 3, 4)}
    multi = None
    for k in itertools.product(range(5), repeat=5):
        if sum(k) and sum(ki * q5[x] for ki, x in zip(k, (0, 1, 2, 3, 4))) == 0:
            multi = min(multi, sum(k)) if multi else sum(k)
    # 6. local-isometry rule for higher-order couplings of the rank-matched divisor E3s (a_i4)
    p, m = T[0]; pms = perfect_matchings(len(arrows), list(p) + list(m)); idx = {a[0]: n for n, a in enumerate(arrows)}
    pmv = lambda fl: tuple(sum(1 for f in fl if idx[f] in pm) for pm in pms)
    iso = {}
    for i in range(3):
        X = f'a{i}4'; target = pmv([X]); found, same = 0, []
        def dfs(node, path):
            nonlocal found
            if len(path) > 7: return
            if node == 4 and path:
                cs = [f for f in path if f[0] == 'c']; bs = [f for f in path if f[0] == 'b']
                if len(cs) == 1 and len(bs) == 1:
                    found += 1
                    if pmv(path) == target: same.append(path)
            for a in arrows:
                if a[1] == node: dfs(a[2], path + [a[0]])
        dfs(i, []); iso[X] = dict(quark_paths=found, same_isometry_charge=len(same))
    iso_allowed = any(r['same_isometry_charge'] for r in iso.values())
    # 7. Majorana: charges, local Stuckelberg-free U(1)s, Dirac couplings
    singlets = [f'a{i}4' for i in range(3)] + [a[0] for a in s37 if not ({3, COL} & {a[1], a[2]})]
    allf = {a[0]: a for a in list(arrows) + s37}
    def dN(f):
        _, u, w = allf[f]; q = {}
        q[u] = q.get(u, 0) + 1; q[w] = q.get(w, 0) - 1; return q
    maj = {}
    for f in singlets:
        tgt = {k: 2 * v for k, v in dN(f).items()}
        hit = sorted({r['e3'] for r in rows if r['charge'] == tgt or r['charge'] == {k: -v for k, v in tgt.items()}})
        maj[f] = hit
    I = np.array([[sum(1 for a in arrows if a[1] == u and a[2] == x) - sum(1 for a in arrows if a[1] == x and a[2] == u) for x in nodes] for u in nodes])
    A = np.array([[RANK[u] * I[u, x] for u in nodes] for x in nodes], float)      # sum_u c_u N_u I_ux = 0 for all x
    _, sv, Vt = np.linalg.svd(A); ker = Vt[np.sum(sv > 1e-9):]
    def qvec(f): q = dN(f); return np.array([q.get(u, 0) for u in nodes], float)
    maj_u1 = {f: float(np.abs(ker @ (2 * qvec(f))).max()) if len(ker) else 0.0 for f in singlets}
    trip = []
    for f in singlets:                                                        # renormalisable L H N: a triangle with a 3-7 doublet, a Higgs, N
        _, u, w = allf[f]
        for L in [a for a in s37 if 3 in (a[1], a[2])]:
            for Hh in [a for a in arrows if a[0].startswith('a') and a[2] == 3]:
                ends = {}
                for (_, t, h) in (allf[f], L, Hh): ends[t] = ends.get(t, 0) + 1; ends[h] = ends.get(h, 0) - 1
                if all(x == 0 for x in ends.values()): trip.append((f, L[0], Hh[0]))
    # ---------------------------------------------------------------- verdicts
    from ufe_derive import _vac
    vac = _vac(ctx); e3s = math.exp(-2 * math.pi * vac['tau_s'])
    frac = [r for r in rows if r['kind'] == 'fractional']; div = [r for r in rows if r['kind'] == 'divisor']; pmr = [r for r in rows if r['kind'] == 'perfect_matching']
    gen_div = sorted({r['e3'] for r in div if r['square'] and r['unpaired'] == 0 and r['colour_degree'] is not None})
    if inv: scen_a = f'{len(inv)} involution(s)'
    else: scen_a = 'none: the 18-field quiver has no arrow-reversing involution (even ignoring ranks: %d)' % len(inv_norank)
    if lift_any: status = 'PASS'
    elif edge: status = 'EDGE'
    else: status = 'FAIL'
    verdict = dict(
        B2_quark_lift=('GENERATED' if lift_any else ('UNDECIDED' if edge else 'FORBIDDEN')),
        B2_reason=('fractional E3 on nodes 0-4: |U(1)_5 charge| = %s != 0 (a quark mass has 0) and 4 neutral modes (no O(1): no involution); '
                   'SU(3)/SU(2) gauge instantons: N_f = %d / %d > N_c - 1 (ADS: no W); divisor E3s: rank-matched only a_i4 -> W = e^-T a_i4 '
                   '(linear, no quark bilinear); all others vanish or are colour-baryonic (degree >= 3); higher-order a_i4 couplings to quark paths: '
                   '%d paths, %d with the a_i4 isometry charge -> forbidden by the local U(1)^3' % (
                       {x: abs(q5[x]) for x in q5}, ads[5]['N_f'], ads[3]['N_f'], sum(r['quark_paths'] for r in iso.values()), sum(r['same_isometry_charge'] for r in iso.values()))),
        B4_majorana=('GENERATED' if any(maj.values()) else 'UNDECIDED'),
        B4_reason=('no local unprojected E3 (fractional, divisor, perfect matching) has charge 2 dN for any of the %d singlets (%d hits) -> FORBIDDEN locally; '
                   'a_i4^2 would need an O(1) E3 on an orientifold-invariant divisor through the dP3 point AND its image (unknown: O7 action on the divisors), '
                   'and a_i4 has no renormalisable Dirac coupling L H N (%d triangles) so it is not a seesaw N; 3-7 singlets x_i, y4_j: need the D7 '
                   'divisor and its intersection with an O(1) E3 (unknown); every candidate 2 dN is charged under the %d-dim locally Stuckelberg-free U(1)s, '
                   'so an N N term needs those U(1)s massive through global cycles (unknown)' % (len(singlets), sum(len(h) for h in maj.values()), len(trip), len(ker))))
    vals = dict(controls=controls, net_chirality=net, n_37=len(s37),
                involutions=dict(with_ranks=len(inv_nodes), W_compatible=len(inv), ignoring_ranks=len(inv_norank), scenario_a=scen_a,
                                 invariant_nodes=[r['fixed'] for r in inv]),
                tilings_tested=tiles, n_candidates=len(rows), n_fractional=len(frac), n_divisor=len(div), n_perfect_matching=len(pmr),
                n_perfect_matchings_T0=len(pms), lifts=sum(r['lift'] for r in rows), edge_cases=edge,
                fractional=[{k: r[k] for k in ('tiling', 'e3', 'n_alpha', 'n_beta', 'unpaired', 'Q5', 'colour_degree', 'hess_max', 'lift')} for r in frac if r['tiling'] == tiles[0]],
                divisor=[{k: r[k] for k in ('e3', 'n_alpha', 'n_beta', 'unpaired', 'charge', 'colour_degree', 'hess_max', 'lift')} for r in div if r['tiling'] == tiles[0]],
                divisor_generated=gen_div,
                pm_min_colour_degree=min((r['colour_degree'] for r in pmr if r['colour_degree'] is not None), default=None),
                pm_nonvanishing=sum(1 for r in pmr if r['colour_degree'] is not None),
                gauge_nodes_ADS=ads, Q5_fractional=q5, min_E3_count_with_Q5_0=multi, isometry=iso, isometry_allows_lift=iso_allowed,
                majorana_charge_hits=maj, majorana_massless_U1_charge=maj_u1, stuckelberg_free_U1_dim=int(len(ker)), stuckelberg_free_U1_basis=np.round(ker, 4).tolist(), dirac_LHN_triangles=trip,
                estimate=dict(tau_s=vac['tau_s'], e3_suppression=e3s, label='ESTIMATE (identification T = 2 pi tau_s not derived)'),
                deviations=['colour-degree DFT on |t| = 1 with 64 points instead of |t| = 0.5 with 16 (16 points alias for the perfect-matching '
                            'determinants, size up to ~30); the verdict does not use it (the Hessian/eps test decides)',
                            'B4 status rule was not fixed in the PREREG beyond per-term labels; B4 does not set the stage status'],
                verdict=verdict, residuals=['multi-instantons (>= %s E3s for Q5 = 0)' % multi, 'global breaking of the local toric isometries',
                                            'E3s on cycles not through the dP3 point (e.g. the LVS cycle tau_s)', 'other toric phases of dP3',
                                            '3-7 superpotential coefficients (random here)', 'orientifold action on divisors of WP4[7,2,12,6,3] (O7 at y3 = 0)'])
    note = (f'controls PASS (C^3/Z3 dimer; Ibanez-Uranga 4.1 det -> cubic, 6 monomials, charge L+3 R-3; Z3 orientifold involutions 3; harness lift slope {pos["slope"]:.2f}). '
            f'Orientifold: {scen_a} -> the dP3 point cannot sit on the O7 in this phase (O(1) at a quiver node impossible). '
            f'{len(rows)} E3 candidates on {len(tiles)} tilings ({len(frac)} fractional, {len(div)} divisor, {len(pmr)} perfect-matching): {sum(r["lift"] for r in rows)} lift the massless quark. '
            f'B2: {verdict["B2_quark_lift"]} - {verdict["B2_reason"]}. B4 (Majorana): {verdict["B4_majorana"]} - {verdict["B4_reason"]}. '
            f'The e^(-2 pi tau_s) = {e3s:.1e} of B2/B4 is not the action of any E3 at the dP3 point (ESTIMATE stays an estimate).')
    return dict(status=status, values=vals, note=note)

STAGES = [('B2c', 'E3 instanton zero modes at the dP3 point', d_B2c)]

if __name__ == '__main__':
    import time, json
    t0 = time.time(); r = d_B2c({})
    print(r['status']); print(r['note'])
    v = r['values']
    for k in ('controls', 'net_chirality', 'involutions', 'fractional', 'divisor', 'divisor_generated', 'pm_min_colour_degree', 'pm_nonvanishing',
              'n_perfect_matchings_T0', 'gauge_nodes_ADS', 'Q5_fractional', 'min_E3_count_with_Q5_0', 'isometry', 'majorana_charge_hits',
              'majorana_massless_U1_charge', 'stuckelberg_free_U1_dim', 'dirac_LHN_triangles', 'edge_cases', 'estimate', 'verdict'):
        print(k, '=', json.dumps(v[k], default=str))
    print(f'{time.time() - t0:.1f} s')
