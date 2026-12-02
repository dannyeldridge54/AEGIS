"""C404 structural check for the combined vacuum (generalising C394): base orbit B (induced, field K_B, quadratic character chi_B on (Z/n)^*);
tau in K_B kills Omega-orbit forbidden components with chi_B(u) = +1; leftovers L = Fb with chi_B(u) = -1 (the (1,2) parts along directions c_u).
Each leftover needs a shift along a symmetric modulus c' with a nonzero Yukawa C(c_u, c', b) for a base direction b (mass from the base flux).
All characters are H-trivial powers of Omega's character (G/G_SL cyclic of order n). Exact Yukawas from the Milnor ring (residue)."""
import os, sys, json, math, itertools; os.environ['SYMPY_GROUND_TYPES'] = 'python'
sys.path[:0] = ['/home/claude/r2engine', '/home/claude/r2engine/lab']
from r2sys import algebra as AL
from r2sys import interior as R
import host_scan2 as HS
from fractions import Fraction as Fr
import sympy as sp

def check(w, d, terms, flip):
    AL.W_, AL.D = tuple(w), d
    hs = HS.scan_point(terms, tuple(w), d, flip); n = hs['omega_order']; Fb = set(hs['forbidden'])
    spec = AL.spec_of(terms); blocks = [AL.block(*b) for b in spec]; allv = [v for b in blocks for v in b.vars]
    vidx = [int(str(v)[1:]) - 1 for v in allv]
    E = [[0] * 5 for _ in range(5)]
    for i, a, j in terms:
        E[i][i] = a
        if j is not None: E[i][j] = 1
    Ei = sp.Matrix(E).inv(); Einv = [[Fr(int(sp.fraction(Ei[i, j])[0]), int(sp.fraction(Ei[i, j])[1])) for j in range(5)] for i in range(5)]
    def ch(K1): return tuple(sum(Fr(K1[i]) * Einv[i][j] for i in range(5)) % 1 for j in range(5))
    om = ch([1] * 5)
    def power_of_omega(c):                      # j with c = Omega^j, or None (not H-trivial)
        for j in range(n):
            if tuple((j * x) % 1 for x in om) == c: return j
        return None
    basis = R.full_basis(blocks, d)              # degree-d monomials = (2,1) directions (block-ordered exponents)
    def orig(e_blk):
        e = [0] * 5
        for pos, i in enumerate(vidx): e[i] = e_blk[pos]
        return e
    dirs = {}
    for c in basis:
        e = orig([x for blk in c for x in blk])
        if e[flip] % 2: continue                  # sigma-odd forms: y_flip-even monomials (h21_- directions)
        j = power_of_omega(ch([a + 1 for a in e]))
        if j is not None: dirs[j] = c             # symmetric (H-trivial) (2,1) directions, labelled by Omega power
    units = [u for u in range(1, n) if math.gcd(u, n) == 1]
    best = None
    for bo in hs['induced_base_orbits']:
        jb = power_of_omega(ch([a + 1 for a in bo['rep']]))
        if jb is None: continue                                                   # not symmetric (not a power of Omega)
        gb = n // math.gcd(jb, n); step = n // gb
        base_js = [j for j in dirs if j % step == 0 and math.gcd(j // step, gb) == 1]
        FbB = sorted(u for u in range(1, gb) if math.gcd(u, gb) == 1 and (u * step) % n not in dirs)   # base (1,2) members (relative to jb's unit)
        ub = (jb // step) % gb; FbB = sorted((x * pow(ub, -1, gb)) % gb for x in FbB) if math.gcd(ub, gb) == 1 else FbB
        chi = {u: (1 if (u % gb) in FbB else -1) for u in units}
        if chi[1] != 1: chi = {u: -v for u, v in chi.items()}
        leftover = sorted(u for u in Fb if chi[u] == -1)
        res = []
        for u in leftover:
            jc = (-u) % n
            if jc not in dirs: res.append(dict(u=u, why='no direction')); continue
            ok = None
            for jb_ in base_js:
                for jc2, c2 in dirs.items():
                    if R.yukawa(blocks, dirs[jc], c2, dirs[jb_]) != 0: ok = dict(u=u, shift_along=jc2, base=jb_); break
                if ok: break
            res.append(ok or dict(u=u, why='no nonzero Yukawa with the base'))
        un = [r for r in res if r.get('shift_along') is None]
        cand = dict(base_rep=bo['rep'], base_order=gb, base_forbidden=FbB, n_leftover=len(leftover), n_unabsorbed=len(un), absorbed=not un,
                    shifts=sorted({r['shift_along'] for r in res if r.get('shift_along') is not None}), unabsorbed=un[:5])
        if best is None or cand['n_unabsorbed'] < best['n_unabsorbed']: best = cand
    return dict(n=n, n_forbidden=len(Fb), n_symmetric_dirs=len(dirs), best=best)

if __name__ == '__main__':
    tests = [('lead a723 (control: C394 - 1 leftover, absorbed)', (7, 2, 12, 6, 3), 30, [[0, 4, 1], [1, 15, None], [2, 2, 3], [3, 5, None], [4, 10, None]], 2),
             ('w3-3-5-16-24d51 P1', (3, 3, 5, 16, 24), 51, [[0, 17, None], [1, 17, None], [2, 7, 3], [3, 3, 0], [4, 2, 1]], 4),
             ('w1-8-9-13-22d53 P1', (1, 8, 9, 13, 22), 53, [[0, 53, None], [1, 5, 3], [2, 5, 1], [3, 4, 0], [4, 2, 2]], 4)]
    for name, w, d, terms, k in tests:
        try: print(name, json.dumps(check(w, d, terms, k), default=str), flush=True)
        except Exception as ex:
            import traceback; traceback.print_exc()
