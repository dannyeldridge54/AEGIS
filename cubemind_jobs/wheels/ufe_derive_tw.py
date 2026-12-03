"""C429 A2c: flux masses of the sigma-even TWISTED complex-structure moduli of the lead LG orbifold (PREREG_C429_A2c).

W = y1^4 y2 + y2^15 + y3^2 y4 + y4^5 + y5^10, weights (7,2,12,6,3)/30, orbifold Z30 = <J>, O7 y3 -> -y3.
Twisted marginal (c,c) states (stage A2b): sector 10 and 20 (fixed y3,y4,y5): y5^3, y4 y5; sector 15 (fixed y2,y3,y4): y2^2 y4, y2^5.

Route (method fixed in the prereg):
  * product of twisted fields g x g^-1 -> untwisted:  (m_a|g>)(m_b|g^-1>) = N_g m_a m_b gamma_g,  gamma_g = Hessian of the full W(t) over the
    variables moved by g (Krawitz 0906.0796 Def. 13 eq. 2.7: gamma * hess(W|Fix g) ~ hess(W); Intriligator-Vafa NPB 339 (1990) 95).
    N_g (twist-field normalisations) is UNKNOWN but non-zero; it cannot change zero / non-zero.
  * sector grading: only sector k x sector 30-k reaches the untwisted sector where the flux lives -> blocks (10 x 20) and (15 x 15).
  * G_SL character of the product: the flux and the vacuum are G_SL-symmetric, so D_a D_b W = 0 exactly unless char(m_a m_b gamma) = 0.
    G_SL acts diagonally and W(t) is invariant, so the character of gamma(W(t)) does not depend on t (FACT).
  * allowed pairs: M_ab = G.Q.z(P_ab) + K_ab W with z from the period series (same route as offsector_mass / higher_order_test).
Control: the same pairing code fed x^{K_a} x^{K_b} reproduces an untwisted D_a D_b W of the engine (relative 1e-10).
"""
import os, sys, json, math, itertools, time
from fractions import Fraction as Fr
import numpy as np

for _p in ('/home/claude/r2engine', '/home/claude/r2engine/lab'):
    if _p not in sys.path: sys.path.insert(0, _p)
WH = os.path.dirname(os.path.abspath(__file__))
REACH = ['/mnt/user-data/uploads/Desktop/UFE_PC/cubemind_jobs/wheels/vacuum_reach.json', os.path.join(WH, 'vacuum_reach.json')]
WEIGHTS = (7, 2, 12, 6, 3)
# twisted sigma-even marginal states: (sector, moved variables, monomial exponent over y1..y5)
TWISTED = [(10, (0, 1), (0, 0, 0, 0, 3)), (10, (0, 1), (0, 0, 0, 1, 1)),
           (20, (0, 1), (0, 0, 0, 0, 3)), (20, (0, 1), (0, 0, 0, 1, 1)),
           (15, (0, 4), (0, 2, 0, 1, 0)), (15, (0, 4), (0, 5, 0, 0, 0))]
NAMES = ['10:y5^3', '10:y4y5', '20:y5^3', '20:y4y5', '15:y2^2y4', '15:y2^5']


def _load_vacuum(ctx):
    b = (((ctx or {}).get('0.2') or {}).get('values') or {}).get('best') or {}
    if all(k in b for k in ('F', 'H', 't', 'tau')): return b, "ctx['0.2'].best"
    for f in REACH:
        if os.path.exists(f):
            return json.load(open(f))['a723d5aa1c7b:x2']['vac_solved'], f
    raise FileNotFoundError('no solved vacuum (ctx 0.2 best or vacuum_reach.json)')


def _sympy_setup():
    import sympy as sp
    y = sp.symbols('y1:6'); W0 = y[0] ** 4 * y[1] + y[1] ** 15 + y[2] ** 2 * y[3] + y[3] ** 5 + y[4] ** 10
    return sp, y, W0


def _hess(sp, W, vs):
    return sp.expand(sp.Matrix(len(vs), len(vs), lambda i, j: sp.diff(W, vs[i], vs[j])).det())


def gamma_checks():
    """gamma_g * hess(W|Fix g) proportional to hess(W) modulo the Jacobian ideal (non-zero constant); degree of each product = 2"""
    sp, y, W0 = _sympy_setup()
    J = [sp.diff(W0, v) for v in y]; G = sp.groebner(J, *y, order='grevlex')
    nf = lambda e: G.reduce(sp.expand(e))[1]
    hW = nf(_hess(sp, W0, y)); out = {}
    for sec, moved in ((10, (0, 1)), (15, (0, 4))):
        fixed = [i for i in range(5) if i not in moved]
        Wfix = W0.subs({y[i]: 0 for i in moved})
        gam = _hess(sp, W0, [y[i] for i in moved]); hfix = _hess(sp, Wfix, [y[i] for i in fixed])
        lhs = nf(gam * hfix); ratio = sp.simplify(lhs / hW) if hW != 0 else None
        out[sec] = dict(gamma=str(sp.factor(gam)), hess_fix=str(sp.factor(hfix)), ratio=str(ratio),
                        ok=bool(hW != 0 and ratio is not None and ratio.is_number and ratio != 0))
    q = [Fr(w, 30) for w in WEIGHTS]
    degs = {}
    for (s1, mv, a), (s2, _, b) in _pairs():
        gdeg = sum(1 - 2 * q[i] for i in mv)
        degs[f'{NAMES[_ix(s1, a)]} x {NAMES[_ix(s2, b)]}'] = str(sum((x + z) * qq for x, z, qq in zip(a, b, q)) + gdeg)
    return out, degs


def _ix(sec, m):
    return next(i for i, (s, _, mm) in enumerate(TWISTED) if s == sec and mm == m)


def _pairs():
    T = TWISTED
    return [(T[i], T[j]) for i in range(4) for j in range(4) if T[i][0] == 10 and T[j][0] == 20] + \
           [(T[i], T[j]) for i in range(4, 6) for j in range(i, 6)]


def _char(K, S):
    import e2_vacuum as EV
    return EV.char_key(tuple(K), S)


def _gamma_char_exps(moved):
    """exponents of the monomials of gamma at t = 0 (all share one character)"""
    return [(6, 0, 0, 0, 0), (2, 14, 0, 0, 0)] if moved == (0, 1) else [(2, 1, 0, 0, 8)]


def selection(S):
    """G_SL character of every twisted x twisted product (FACT); individual characters in the det(h|Fix g) convention (labelled)"""
    zero = None; res = {}
    gsl = S['gsl']
    for (s1, mv, a), (s2, _, b) in _pairs():
        ks = [_char(tuple(x + z + g for x, z, g in zip(a, b, ge)), S) for ge in _gamma_char_exps(mv)]
        zero = zero or tuple(Fr(0) for _ in ks[0])
        same = all(k == ks[0] for k in ks)
        nz = sum(1 for c in ks[0] if c != 0)
        res[(NAMES[_ix(s1, a)], NAMES[_ix(s2, b)])] = dict(allowed=bool(ks[0] == zero), consistent=same, n_gsl_elements_acting_nontrivially=nz)
    # individual characters: m plus ground-state phase det(h restricted to the fixed variables)
    indiv = {}
    for (s, mv, m) in TWISTED:
        fixed = [i for i in range(5) if i not in mv]
        ch = []
        for el in gsl:
            ph = [x for blk in el for x in blk]
            ch.append((sum(Fr(k) * g for k, g in zip(m, ph)) + sum(ph[i] for i in fixed)) % 1)
        indiv[NAMES[_ix(s, m)]] = dict(invariant=all(c == 0 for c in ch), order=max(c.denominator for c in ch), _ch=tuple(ch))
    # robustness: opposite ground-state convention det(h|moved)^+1 for both factors -> pair character char(m_a m_b) + 2 sum_moved h_i
    alt = {}
    for (s1, mv, a), (s2, _, b) in _pairs():
        ch = []
        for el in gsl:
            ph = [x for blk in el for x in blk]
            ch.append((sum(Fr(x + z) * g for x, z, g in zip(a, b, ph)) + 2 * sum(ph[i] for i in mv)) % 1)
        alt[(NAMES[_ix(s1, a)], NAMES[_ix(s2, b)])] = all(c == 0 for c in ch)
    for k in res: res[k]['allowed_opposite_convention'] = alt[k]
    return res, indiv


def higher_order_outlook(indiv):
    """necessary conditions only (sector grading sum = 0 mod 30, total G_SL character 0 with the det(h|Fix g) ground-state convention, no discrete
    torsion): pure-twisted monomials of order 3 and 4 that symmetry does NOT forbid. Whether their coefficients are non-zero is OPEN."""
    out = {}
    for k in (3, 4):
        ok = []
        for combo in itertools.combinations_with_replacement(range(6), k):
            if sum(TWISTED[i][0] for i in combo) % 30: continue
            if all(sum(indiv[NAMES[i]]['_ch'][e] for i in combo) % 1 == 0 for e in range(len(indiv[NAMES[0]]['_ch']))):
                ok.append(' '.join(NAMES[i] for i in combo))
        out[f'order{k}'] = ok
    return out


def _invariant_yukawa_partners(P):
    """for each twisted pair: the degree-1 complement (socle / (m_a m_b gamma)) and whether it is among the G_SL-invariant deformations"""
    out = {}
    socle = (2, 14, 0, 4, 8)          # y1^2 y2^14 y4^4 y5^8 ~ hess(W) mod the Jacobian ideal (checked by gamma_checks)
    for (s1, mv, a), (s2, _, b) in _pairs():
        g = (2, 14, 0, 0, 0) if mv == (0, 1) else (2, 1, 0, 0, 8)
        comp = tuple(sc - x - z - gg for sc, x, z, gg in zip(socle, a, b, g))
        out[(NAMES[_ix(s1, a)], NAMES[_ix(s2, b)])] = dict(complement=comp if min(comp) >= 0 else None,
                                                             complement_is_invariant_modulus=bool(min(comp) >= 0 and comp in set(P.defs)))
    return out


def _om(P, t):
    return (np.array([np.prod(t ** np.array(n)) for n in P.multi]), [np.prod([(-1) ** a / math.factorial(a) for a in n]) for n in P.multi],
            [tuple(sum(nm * Km_[i] for nm, Km_ in zip(n, P.defs)) for i in range(5)) for n in P.multi])


def pairing(P, V, sol, poly_terms, om=None):
    """M = G.Q.z(P) + K_P W for a degree-2 element P = sum coef * x^K (list of (coef, K)); returns (M, cancellation scale, span residual)"""
    import e2_vacuum as EV
    t = np.array([complex(*x) for x in sol['t']]); tau = complex(*sol['tau'])
    F, H = np.array(sol['F'], float), np.array(sol['H'], float); G = F - tau * H
    z, Dz, eK, Km = V.frame(t); om = om or _om(P, t)
    zP = sum(c * EV._zsum(P, t, (K,), om) for c, K in poly_terms)
    W = G @ V.Q @ z; KP = -(1j * zP @ V.Q @ z.conj()) / (1j * z @ V.Q @ z.conj())
    M = G @ V.Q @ zP + KP * W
    scale = float(np.sum(np.abs(G * (V.Q @ zP))) + abs(KP * W))
    return complex(M), scale


def control(P, V, sol):
    """reproduce the engine's untwisted D_a D_b W (offsector_mass / higher_order_test formula) for one conjugate-character non-invariant pair"""
    import e2_vacuum as EV
    S = P.S; inv = set(P.defs); non = [K for K in EV.all_deformations(S) if K not in inv]
    keys = [EV.char_key(K, S) for K in non]; zero = tuple(0 for _ in S['gsl'])
    i, j = next((i, j) for i in range(len(non)) for j in range(i, len(non)) if tuple((a + b) % 1 for a, b in zip(keys[i], keys[j])) == zero)
    # engine route (verbatim formula of offsector_mass)
    t = np.array([complex(*x) for x in sol['t']]); tau = complex(*sol['tau'])
    G = np.array(sol['F'], float) - tau * np.array(sol['H'], float); z, _, _, _ = V.frame(t); om = _om(P, t)
    zab = EV._zsum(P, t, (non[i], non[j]), om)
    ref = G @ V.Q @ zab - (1j * zab @ V.Q @ z.conj()) / (1j * z @ V.Q @ z.conj()) * (G @ V.Q @ z)
    mine, _ = pairing(P, V, sol, [(1.0, tuple(a + b for a, b in zip(non[i], non[j])))], om)
    rel = abs(mine - ref) / max(abs(ref), 1e-300)
    return dict(pair=[list(non[i]), list(non[j])], engine=[ref.real, ref.imag], this_route=[mine.real, mine.imag], rel_diff=float(rel), ok=bool(rel < 1e-10 and abs(ref) > 0))


def _gamma_poly(sol, P, moved):
    """gamma(W(t)) with W(t) = W0 + sum t_c x^{K_c} (sign of the period series exp(-W(t))), as a list of (coef, exponent)"""
    sp, y, W0 = _sympy_setup()
    t = [complex(*x) for x in sol['t']]
    Wt = W0 + sum(sp.nsimplify(0) + complex(tc) * sp.Mul(*[y[i] ** k for i, k in enumerate(K)]) for tc, K in zip(t, P.defs))
    g = sp.Poly(_hess(sp, Wt, [y[i] for i in moved]), *y)
    return [(complex(c), tuple(int(e) for e in m)) for m, c in zip(g.monoms(), g.coeffs())]


def d_A2c(ctx=None):
    t0 = time.time()
    import e2_vacuum as EV
    sol, src = _load_vacuum(ctx)
    P = EV.periods_cached(18); V = EV.Vacuum(P); S = P.S
    gchk, degs = gamma_checks()
    sel, indiv = selection(S)
    yuk = _invariant_yukawa_partners(P)
    ctl = control(P, V, sol)
    # t-independence of the selection: every monomial of gamma(W(t)) at the solved t carries the t = 0 character
    tcons = {}
    for mv in ((0, 1), (0, 4)):
        terms = [K for c, K in _gamma_poly(sol, P, mv) if abs(c) > 1e-12]
        tcons[str(mv)] = dict(n_monomials=len(terms), one_character=len({_char(K, S) for K in terms}) == 1,
                              same_as_t0=_char(terms[0], S) == _char(_gamma_char_exps(mv)[0], S))
    hio = higher_order_outlook(indiv)
    vals = dict(vacuum_source=src, invariant_deformations=[list(K) for K in P.defs], gamma=gchk, product_degrees=degs,
                twisted_characters={k: {kk: vv for kk, vv in v.items() if kk != '_ch'} for k, v in indiv.items()}, gamma_t_selection=tcons,
                control=ctl, higher_order_allowed_by_symmetry=hio)
    if not all(v['one_character'] and v['same_as_t0'] for v in tcons.values()):
        return dict(status='FAIL', values=vals, note='gamma(W(t)) mixes characters - the t-independence argument fails; no verdict')
    if not ctl['ok'] or not all(g['ok'] for g in gchk.values()) or any(d != '2' for d in degs.values()):
        return dict(status='FAIL', values=vals, note='control / gamma / degree check failed - no verdict')
    # allowed pairs -> numeric pairing at orders 18 and 24 (prereg step 5, 7)
    allowed = [k for k, v in sel.items() if v['allowed']]
    blocks = {'10x20': np.zeros((2, 2), complex), '15x15': np.zeros((2, 2), complex)}
    nums = {}
    for order in ((18, 24) if allowed else ()):
        Po = EV.periods_cached(order); Vo = EV.Vacuum(Po); tt = np.array([complex(*x) for x in sol['t']]); om = _om(Po, tt)
        for (s1, mv, a), (s2, _, b) in _pairs():
            key = (NAMES[_ix(s1, a)], NAMES[_ix(s2, b)])
            if not sel[key]['allowed']: continue
            terms = [(c, tuple(x + z + e for x, z, e in zip(a, b, K))) for c, K in _gamma_poly(sol, Po, mv)]
            nums.setdefault(key, {})[order] = pairing(Po, Vo, sol, terms, om)
    for (s1, mv, a), (s2, _, b) in _pairs():
        key = (NAMES[_ix(s1, a)], NAMES[_ix(s2, b)]); i, j = _ix(s1, a), _ix(s2, b)
        val = nums.get(key, {}).get(24, (0j, 0.0))[0] if sel[key]['allowed'] else 0j
        if s1 == 10: blocks['10x20'][i, j - 2] = val
        else: blocks['15x15'][i - 4, j - 4] = blocks['15x15'][j - 4, i - 4] = val
    ranks = {}
    for nm, B in blocks.items():
        s = np.linalg.svd(B, compute_uv=False); ranks[nm] = int(np.sum(s > 1e-6 * max(s.max(), 1e-300))) if s.max() > 0 else 0
    vals.update(pairs={f'{k[0]} x {k[1]}': dict(sel[k], **yuk[k], **({'M_order18': str(nums[k][18][0]), 'M_order24': str(nums[k][24][0])} if k in nums else {}))
                       for k in sel},
                block_rank=ranks, n_massive_quadratic=sum(ranks.values()), n_twisted=6, seconds=round(time.time() - t0, 1),
                normalisation='N_10*N_20 and N_15^2 (twist-field OPE normalisations) UNKNOWN; physical masses also need the twisted Kahler metric')
    n_flat = 6 - sum(ranks.values())
    st = 'PASS' if n_flat == 0 else 'EDGE'
    n_alt = sum(v['allowed_opposite_convention'] for v in sel.values())
    note = (f'twisted x twisted -> untwisted products (Krawitz eq. 2.7 / Intriligator-Vafa): all degree 2, gamma checks passed; control reproduces the '
            f'engine D_aD_bW (rel {ctl["rel_diff"]:.1e}). G_SL selection: {len(allowed)} of {len(sel)} pair products invariant ({n_alt} with the opposite '
            f'ground-state convention); quadratic rank 10x20 = {ranks["10x20"]}, 15x15 = {ranks["15x15"]} -> {6 - n_flat} of 6 sigma-even twisted moduli '
            f'massive at quadratic order, {n_flat} massless.')
    if n_flat:
        note += (' FACT (symmetry): the residue partner of every product is a NON-invariant degree-1 monomial, so each Yukawa C_abc with an invariant '
                 'untwisted c vanishes and D_aD_bW = 0 for any value of the unknown OPE normalisation. Symmetry allows '
                 f'{len(hio["order3"])} cubic / {len(hio["order4"])} quartic pure-twisted terms (necessary condition only): stabilisation at higher order '
                 'or by flux that breaks G_SL is OPEN.')
    return dict(status=st, values=vals, note=note)


STAGES = [('A2c', 'twisted-sector moduli masses', d_A2c)]

if __name__ == '__main__':
    r = d_A2c({})
    print(r['status']); print(r['note']); print(json.dumps(r['values'], indent=1, default=str))
