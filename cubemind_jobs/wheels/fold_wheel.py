"""fold_wheel.py — the C58–C63 fold battery as one reusable wheel (Potter's Wheel protocol).

Input: a reflexive 4d polytope (CY hypersurface), the O7 ray, and the non-favourable clusters (ray -> number of disjoint copies
that ray splits into in X, with the orientifold pairing of the copies). Output: guardrail lights, then the visible-sector lights.

Guardrails (E7/E11: must pass before any physics is read):
  ring_rank      rank of the refined ring = h11(X)
  odd_rank       rank of the sigma-odd part = h11_-(X) (from the orientifold battery, e.g. C53)
  integral       every triple intersection of integral classes is an integer
  riemann_roch   chi(O_D) = D^3/6 + c2.D/12 is an integer for every generator and every pair
  relations      the polytope's linear relations vanish against the refined ring
Physics lights (C58–C63):
  room           D3 room chi(Y4)/24 = (6 c2.D_O7 + 180 D_O7^3)/24 (smooth formula; flag if B = X/sigma has O3 points)
  families       cheapest clean I = 3 U(3) x U(2) on the copies (with sigma-odd B-field), budget vs room
  Y_room         h11(D) - rank(H2(X)|_D) per divisor (hypercharge flux room)
  gut_parity     U(5) on invariant divisors: values of I_A where I_S = 0 (three 10s need an odd value)
  pati_salam     U(4) x U(2) x U(2) on the copies: count, best budget
  ps_breaking    curves able to carry the vector-like (4,1,2): 2g - 2 != -2 (genus >= 1 or reducible)
  spin           invariant divisors that are spin (Sp(1) stacks need one)
  d7_tadpole     residual 8 D_O7 - sum N (D + D') effective
Method notes (protocol): D-terms are tested in the necessary curve cone (J > 0 on every curve where two prime divisors meet),
never in the toric subcone alone (C60i); chiral indices follow 1209.3740 eq. 4 and 1110.3333 eqs. 2.5–2.6 (sign of xi)."""
import itertools, json, numpy as np
from scipy.optimize import linprog

L = {'IN': 0.0, 'EDGE': 1.0, 'OUT': 2.0}

class FoldWheel:
    def __init__(self, coords, o7_ray, clusters, pair=((0, 1), (2, 3)), h11_minus=None, h21_minus=None, phase=0):
        from cytools import Polytope, config
        config.enable_experimental_features()
        P = Polytope(coords).dual(); self.phase = phase
        if phase == 0: T = P.triangulate()
        else:   # C101 phase dial: another fine regular star triangulation = another Kahler-cone phase (flops)
            seen, Ts = set(), []
            for T_ in [P.triangulate()] + list(P.random_triangulations_fast(N=40, seed=7)):
                k = frozenset(frozenset(s_) for s_ in T_.sr_ideal())
                if k not in seen: seen.add(k); Ts.append(T_)
            self.n_phases = len(Ts)
            if phase >= len(Ts): raise ValueError(f'phase {phase} not available ({len(Ts)} found)')
            T = Ts[phase]
        self.cy = T.get_cy()
        self.K = np.array(self.cy.intersection_numbers(in_basis=False, format='dense')); self.c2 = np.array(self.cy.second_chern_class(in_basis=False))
        self.n = self.K.shape[0]; self.o7 = o7_ray; self.CL = dict(clusters); self.h11m = h11_minus
        # C72: pairing per cluster ray (dict ray -> tuple of copy pairs; () = sigma-fixed copies); a tuple keeps the old global behaviour
        self.pair_of = {r: (pair[r] if isinstance(pair, dict) else pair) for r in self.CL}; self.pair = pair if not isinstance(pair, dict) else None
        self.bulk = 0.39*(h21_minus + 1) if h21_minus is not None else 0.0   # tadpole-conjecture style estimate (C56); 0 if h21_- unknown
        self._build_ring()

    # ---------- refined ring (C59a) ----------
    def _build_ring(self):
        K, c2, n = self.K, self.c2, self.n
        lab = [(i, -1) for i in range(n) if i not in self.CL] + [(r, k) for r, nc in self.CL.items() for k in range(nc)]
        m = len(lab); Ke = np.zeros((m, m, m)); c2e = np.zeros(m)
        for x, y, z in itertools.product(range(m), repeat=3):
            ks = {lab[t][1] for t in (x, y, z)} - {-1}
            if len(ks) > 1: continue
            w = 1.0
            if ks: w = 1.0/self.CL[[lab[t][0] for t in (x, y, z) if lab[t][1] >= 0][0]]
            Ke[x, y, z] = K[lab[x][0], lab[y][0], lab[z][0]]*w
        for x, (r, k) in enumerate(lab): c2e[x] = c2[r]/(self.CL[r] if k >= 0 else 1)
        P = np.zeros((n, m))
        for x, (r, k) in enumerate(lab): P[r, x] = 1
        sig = list(range(m))
        for x, (r, k) in enumerate(lab):
            if k >= 0:
                for a, b in self.pair_of[r]:
                    if k == a: sig[x] = lab.index((r, b))
                    if k == b: sig[x] = lab.index((r, a))
        S = np.zeros((m, m)); S[sig, range(m)] = 1
        self.lab, self.m, self.Ke, self.c2e, self.P, self.sig, self.S = lab, m, Ke, c2e, P, np.array(sig), S
        self.I = np.eye(m); self.Pe = (self.I + S)/2
        self.basis = list(self.cy.divisor_basis())
        self.cop = {(r, k): lab.index((r, k)) for r, nc in self.CL.items() for k in range(nc)}
        self.prime = [x for x in range(m) if lab[x][0] != 0]
        ev_blow = [self.I[self.cop[(r, a)]] + self.I[self.cop[(r, b)]] for r in self.CL for a, b in self.pair_of[r]] + [self.I[self.cop[(r, q)]] for r in self.CL if not self.pair_of[r] for q in range(self.CL[r])]
        self.odd_half = [0.5*(self.I[self.cop[(r, a)]] - self.I[self.cop[(r, b)]]) for r in self.CL for a, b in self.pair_of[r]]
        self.GJ = np.vstack([P[self.basis], np.array(ev_blow)]) if ev_blow else P[self.basis]
        self.curves = [(i, j) for i, j in itertools.combinations(self.prime, 2) if np.any(np.abs(Ke[i, j]) > 1e-9)]
        self.CURVE_ROWS = np.array([self.GJ @ Ke[i, j] for i, j in self.curves])
        self.O = lab.index((self.o7, -1))
        # C76: toric cone generators (prefilter only) built lazily -- dualize() hangs at large h11 and stage 3 never needs them

    @property
    def Jgen(self):
        if not hasattr(self, '_Jgen'):
            rays = np.array(self.cy.toric_kahler_cone().rays()); self._Jgen = (self.P[self.basis].T @ rays.T).T
        return self._Jgen

    # ---------- guardrails ----------
    def guardrails(self):
        Ke, c2e, m, I = self.Ke, self.c2e, self.m, self.I
        rng = np.random.default_rng(0)
        rank = int(np.linalg.matrix_rank(np.einsum('xyz,z->xy', Ke, rng.random(m)), 1e-8))
        G2 = np.einsum('xyz,z->xy', Ke, self.P.T @ rng.random(self.n)); odd = int(np.linalg.matrix_rank(G2 @ (I - self.S), 1e-8))
        integral = bool(np.all(np.abs(Ke - np.round(Ke)) < 1e-9))
        rr = True
        for i in range(m):
            for j in range(i, m):
                d = I[i] + I[j]; x = np.einsum('ijk,i,j,k', Ke, d, d, d)/6 + c2e @ d/12; rr &= abs(x - round(x)) < 1e-9
        pts = np.array(self.cy.triangulation().points()); R = pts[1:].T @ self.P[1:]
        rel = bool(np.allclose(np.einsum('ix,xyz->iyz', R, Ke), 0))
        h11 = self.cy.h11()
        g = dict(ring_rank=rank, h11=h11, odd_rank=odd, h11_minus=self.h11m, integral=integral, riemann_roch=bool(rr), relations=rel)
        g['light_guardrails'] = L['IN'] if (rank == h11 and (self.h11m is None or odd == self.h11m) and integral and rr and rel) else L['OUT']
        self._R = R; return g

    # ---------- tools ----------
    def lat(self, a, gens=None):
        gens = [self.I[x] for x in range(self.m)] if gens is None else gens; sel, R = [], []
        for g_ in gens:
            rr = self.Ke[a] @ g_
            if np.linalg.matrix_rank(np.array(R + [rr]), tol=1e-8) > len(R): R.append(rr); sel.append(g_)
        return np.array(sel)
    def Bfield(self, bits): return sum((b*v for b, v in zip(bits, self.odd_half)), np.zeros(self.m))
    def jointJ(self, pairs, eps=1e-2):
        A = np.vstack([self.GJ @ (F @ self.Ke[a]) for a, F in pairs]) if pairs else None
        lp = linprog(np.zeros(self.GJ.shape[0]), A_ub=-self.CURVE_ROWS, b_ub=-eps*np.ones(len(self.curves)), A_eq=A,
                     b_eq=np.zeros(len(A)) if A is not None else None, bounds=[(None, None)]*self.GJ.shape[0], method='highs')
        return lp.status == 0
    def curly(self, a, B, rng=(-2, -1, 0, 1, 2)):
        G = self.lat(a); C = np.array(list(itertools.product(rng, repeat=len(G))), dtype=float)
        F = C @ G + 0.5*self.I[a] - B; MF = F @ self.Ke[a]; F2 = np.einsum('ij,ij->i', MF, F)
        v = MF @ self.Jgen.T; dok = ((v.min(1) < -1e-9) & (v.max(1) > 1e-9)) | np.all(np.abs(v) < 1e-9, axis=1)   # single-stack D-term prefilter (C60); joint test is jointJ
        ok = (F2 <= 1e-9) & dok
        return sorted([(float(-0.5*f2), f) for f, f2 in zip(F[ok], F2[ok])], key=lambda t: t[0])
    def index_SA(self, A, F, c=None):
        assert self.sig[A] == A, 'sa_index: sigma-invariant divisor only'
        Fp = -(F @ self.S.T); return sa_index(self.Ke, self.I[A], self.I[self.O], F, Fp, c)

    # ---------- C87: exact lattice solve for the flux (replaces brute-force |c| <= 2 search) ----------
    def solve_flux(self, A, C, Bs, Bv, room, c=None, kbox=1, kdim=10, maxsol=20):
        """U(4)@A x Sp(1)_L@b x Sp(1)_R@C: integer c with F = D_A/2 - Bv + c.G (G = refined lattice of A) and
        I_S(F) = 0, n_R = F.A.C = s, n_L = F.A.b = -s (s = +-3), for each b in Bs. Linear part solved exactly (Smith normal form),
        unbounded in c; the quadratic gate F^2 < 0, 4(-F^2/2) + bulk <= room is searched on an LLL-reduced kernel (|k| <= kbox, first kdim vectors).
        Returns (signals, solutions)."""
        import sympy as sp
        from sympy.matrices.normalforms import smith_normal_decomp
        from sympy.polys.matrices import DomainMatrix
        from sympy import ZZ
        Ke, I = self.Ke, self.I; G = self.lat(A); F0 = 0.5*I[A] - Bv; sig = dict(solvable=0, quad_window=0)
        def lin(F):
            F = np.atleast_2d(F); MF = F @ Ke[A]; IS = self.index_SA(A, F, c)[0]
            return np.column_stack([IS, MF @ I[C]] + [MF @ I[b] for b in Bs])
        L0 = lin(F0)[0]; Lg = lin(G) - 0*L0   # homogeneous: lin is linear in F
        sols = []
        for bi, b in enumerate(Bs):
            for s in (3.0, -3.0):
                rows = [0, 1, 2 + bi]; tgt = np.array([0.0, s, -s]) - L0[rows]; M = Lg[:, rows].T   # M c = tgt
                den = 2; Mi = np.round(M*den).astype(int); ti = np.round(tgt*den).astype(int)
                if not (np.allclose(Mi, M*den) and np.allclose(ti, tgt*den)): den = 4; Mi = np.round(M*den).astype(int); ti = np.round(tgt*den).astype(int)
                Ms = sp.Matrix(Mi.tolist()); D, U, V = smith_normal_decomp(Ms, domain=ZZ)
                ut = U*sp.Matrix(ti.tolist()); r = sum(1 for i in range(min(D.shape)) if D[i, i] != 0)
                if any(ut[i] != 0 for i in range(r, D.shape[0])) or any(ut[i] % D[i, i] != 0 for i in range(r)): continue
                y0 = sp.zeros(V.shape[0], 1)
                for i in range(r): y0[i] = ut[i]//D[i, i]
                c0 = np.array((V*y0).tolist(), dtype=float).ravel(); sig['solvable'] += 1
                Kb = V[:, r:]
                if Kb.shape[1]:
                    Kr = np.array(DomainMatrix.from_Matrix(Kb.T).convert_to(ZZ).lll().to_Matrix().tolist(), dtype=float)
                    Kr = Kr[np.argsort(np.abs(Kr).sum(1))][:kdim]
                    ks = np.array(list(itertools.product(range(-kbox, kbox + 1), repeat=len(Kr))), dtype=float)
                    Cc = c0 + ks @ Kr
                else: Cc = c0[None, :]
                F = F0 + Cc @ G; F2 = np.einsum('ij,ij->i', F @ Ke[A], F); cost = 4*(-0.5*F2) + self.bulk
                ok = (F2 < -1e-9) & (cost <= room + 1e-9)
                sig['quad_window'] += int(ok.sum())
                for j in np.where(ok)[0][:maxsol]: sols.append(dict(b=int(b), s=s, F=F[j], budget=float(cost[j])))
        return sig, sols

    def chi(self, i, j, Fi, Fj): return float(Fi @ self.Ke[i] @ self.I[j] - Fj @ self.Ke[j] @ self.I[i])
    def genus_term(self, a, b): return float(np.einsum('ijk,i,j,k', self.Ke, self.I[a], self.I[b], self.I[a] + self.I[b]))

    # ---------- physics lights ----------
    def room(self):
        e = self.I[self.O]; D3 = float(np.einsum('ijk,i,j,k', self.Ke, e, e, e)); c2D = float(self.c2e @ e)
        return dict(D_O7_cubed=D3, c2_D_O7=c2D, chi_O7=D3 + c2D, room=(6*c2D + 180*D3)/24)
    def y_room(self):
        out = {}
        for a, (r, k) in enumerate(self.lab):
            if r in (0, self.o7) or k > 0: continue
            Ke, c2e = self.Ke, self.c2e; chi = Ke[a, a, a] + c2e[a]; chiO = Ke[a, a, a]/6 + c2e[a]/12
            out[f'{r}' + ('' if k < 0 else f'.{k}')] = float(chi - 2*chiO - np.linalg.matrix_rank(Ke[a], 1e-8))
        return out
    def spin(self):
        return [self.lab[c][0] for c in self.prime if self.lab[c][1] == -1 and self.lab[c][0] != self.o7 and np.allclose(np.mod(self.Ke[c, c], 2), 0)]
    def families(self, room, top=60):
        stk = [self.cop[(r, 0)] for r in self.CL]; best = None
        for bits in itertools.product((0, 1), repeat=len(self.odd_half)//len(self.pair)):
            B = self.Bfield(sum(([b, 0] for b in bits), [])[:len(self.odd_half)])
            C = {a: self.curly(a, B)[:top] for a in stk}
            for a, b in itertools.permutations(stk, 2):
                if not np.any(np.abs(self.Ke[a, b]) > 1e-9): continue
                for (ca, Fa), (cb, Fb) in itertools.product(C[a], C[b]):
                    tot = 3*ca + 2*cb
                    if (best and tot >= best[0]) or abs(abs(self.chi(a, b, Fa, Fb)) - 3) > 1e-9: continue
                    if self.jointJ([(a, Fa), (b, Fb)]): best = (tot, self.lab[a], self.lab[b], bits)
        return dict(best=best, budget=(best[0] + self.bulk) if best else None, light=L['IN'] if best and best[0] + self.bulk <= room else L['OUT'])
    def pati_salam(self, room, top=50):
        stk = [self.cop[(r, 0)] for r in self.CL]; res = []
        for bits in itertools.product((0, 1), repeat=len(self.odd_half)//len(self.pair)):
            B = self.Bfield(sum(([b, 0] for b in bits), [])[:len(self.odd_half)]); C = {a: self.curly(a, B)[:top] for a in stk}
            for A in stk:
                for Bs, Cs in itertools.permutations([s for s in stk if s != A and np.any(np.abs(self.Ke[A, s]) > 1e-9)], 2):
                    best = None
                    for (ca, Fa), (cb, Fb) in itertools.product(C[A], C[Bs]):
                        Iab = self.chi(A, Bs, Fa, Fb)
                        if abs(abs(Iab) - 3) > 1e-9 or 4*ca + 2*cb + self.bulk > room: continue
                        for cc, Fc in C[Cs]:
                            tot = 4*ca + 2*cb + 2*cc + self.bulk
                            if tot > room + 1e-9 or (best and tot >= best[0]) or abs(self.chi(A, Cs, Fa, Fc) + Iab) > 1e-9: continue
                            if self.jointJ([(A, Fa), (Bs, Fb), (Cs, Fc)]): best = (tot, self.lab[A], self.lab[Bs], self.lab[Cs], bits, self.genus_term(A, Cs))
                    if best: res.append(best)
        res.sort(key=lambda t: t[0])
        breaking = [r for r in res if r[5] != -2]
        return dict(n=len(res), best=res[0] if res else None, n_with_breaking_curve=len(breaking),
                    light=L['IN'] if res else L['OUT'], light_breaking=L['IN'] if breaking else L['OUT'])
    def curve_map(self):
        pl = [x for x, (r, k) in enumerate(self.lab) if r not in (0, self.o7) and k <= 0]; out = {}
        for a, b in itertools.combinations(pl, 2):
            if np.any(np.abs(self.Ke[a, b]) > 1e-9): out[f'{self.lab[a]}-{self.lab[b]}'] = self.genus_term(a, b)
        return out
    def d7_tadpole(self, stacks):
        """stacks: list of (extended index, N); True if 8 D_O7 - sum N (D + sigma D) is in the prime-divisor cone mod linear relations."""
        W = 8*self.I[self.O]
        for x, N in stacks: W = W - N*(self.I[x] + self.I[self.sig[x]])
        if not hasattr(self, '_R'): self.guardrails()
        prim = self.prime; R = self._R
        A = np.hstack([self.I[:, prim], -R.T])
        lp = linprog(np.zeros(len(prim) + R.shape[0]), A_eq=A, b_eq=W, bounds=[(0, None)]*len(prim) + [(None, None)]*R.shape[0], method='highs')
        return lp.status == 0

    def run(self, full=True):
        out = dict(guardrails=self.guardrails())
        if out['guardrails']['light_guardrails'] != L['IN']: out['STOP'] = 'guardrails failed: no physics read'; return out
        rm = self.room(); out['room'] = rm; R = rm['room']
        out['Y_room'] = self.y_room(); out['spin'] = self.spin(); out['curves'] = self.curve_map()
        out['families'] = self.families(R)
        if full: out['pati_salam'] = self.pati_salam(R)
        return out


# ---------- C81: one shared index (D2629) and the standing positive control (E21) ----------
O7C = 1.0   # coefficient of int D_a D_O7 F in I_S/I_A: 0811.2936 Table 1, eq. (36): 1/2 (I_a'a -+ 2 I_O7,a). (1209.3740 eq. 4 as read: 1/2 -> fails the control.)
def sa_index(Ke, eA, eO7, F, Fp, c=None):
    """(I_S, I_A) for a stack on a sigma-invariant divisor eA with flux F (rows allowed) and image flux Fp; I_a'a = int D_a^2 (F - Fp)."""
    c = O7C if c is None else c; KA = np.einsum('ijk,k->ij', Ke, eA)
    Iaap = ((F - Fp) @ KA) @ eA; IaO = (F @ KA) @ eO7
    return -0.5*Iaap - c*IaO, -0.5*Iaap + c*IaO
def positive_control(c=None):
    """0811.2936 Sec. 5: U(5) on a dP9 of M2 (dP9^2 phase), O7 = D3 + D7, F = c1(L_a) + B with L_a = O(-D6 - D_a), B = D_a/2.
    Expected: two chiral 10s (I_A = -2) and no 15s (I_S = 0), for both dP9 placements D5, D8."""
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    K = np.load(os.path.join(here, 'controls', 'K_0811_2936_dP9sq.npy')); idx = eval(open(os.path.join(here, 'controls', 'idx_0811_2936.txt')).read())
    I = np.eye(K.shape[0]); D = lambda i: I[idx[i - 1]]; O7 = D(3) + D(7); out = {}
    for a in (5, 8):
        Da = D(a); F = -D(6) - Da + 0.5*Da
        IS, IA = sa_index(K, Da, O7, F, -F, c); out[f'D{a}'] = (float(IS), float(IA))
    out['PASS'] = all(abs(v[0]) < 1e-9 and abs(v[1] + 2) < 1e-9 for k, v in out.items() if k != 'PASS')
    return out

FOLD_467f = dict(o7_ray=1, clusters={14: 4, 15: 4, 16: 4, 17: 4, 18: 4}, pair=((0, 1), (2, 3)), h11_minus=10, h21_minus=11)   # C53/C58/C59
