"""C398: symmetric-point scan in the reach-and-press pattern.
REACH: O7 compatibility from exponents (no rings); characters labelled by the generators of G_max (columns of E^-1: a 5-vector, not |G| values);
       Omega-orbit CM test from the orbit alone. PRESS: induced W0 = 0 base orbits only for O7-compatible points. Every point checkpointed.
usage: host_scan2.py w1,..,w5 d flip_index"""
import os; os.environ['SYMPY_GROUND_TYPES'] = 'python'
import sys, json, math, itertools, time; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from r2sys import algebra as AL
from r2sys.checkpoint import stage
from fractions import Fraction as Fr
import sympy as sp


def scan_point(terms, w_in, d_in, flip):
    AL.W_ = w_in; AL.D = d_in
    n = len(w_in); E = [[0] * n for _ in range(n)]
    for i, a, j in terms:
        E[i][i] = a
        if j is not None: E[i][j] = 1
    o7_ok = True if flip < 0 else all(row[flip] % 2 == 0 for row in E)   # REACH 1: W even in the flipped variable (flip < 0: Omega test only)
    if not o7_ok: return dict(O7_compatible=False)
    Ei = sp.Matrix(E).inv(); Einv = [[Fr(int(sp.fraction(Ei[i, j])[0]), int(sp.fraction(Ei[i, j])[1])) for j in range(n)] for i in range(n)]
    def ch(K1): return tuple(sum(Fr(K1[i]) * Einv[i][j] for i in range(n)) % 1 for j in range(n))   # character = values on the n generators
    spec = AL.spec_of(terms); blocks = [AL.block(*b) for b in spec]; allv = [v for b in blocks for v in b.vars]
    vidx = [int(str(v)[1:]) - 1 for v in allv]
    chmap = {}
    for combo in itertools.product(*[b.basis for b in blocks]):
        e_blk = [x for e in combo for x in e]; e = [0] * n
        for pos, i in enumerate(vidx): e[i] = e_blk[pos]
        K1 = [a + 1 for a in e]; chmap.setdefault(ch(K1), []).append((Fr(sum(k * wi for k, wi in zip(K1, w_in)), d_in), tuple(e)))
    def orbit(c):
        o = 1
        while any((o * x) % 1 for x in c): o += 1
        us = [u for u in range(1, o) if math.gcd(u, o) == 1]
        ty = {}
        for u in us:
            t = chmap.get(tuple((u * x) % 1 for x in c)); ty[u] = None if not t else (t[0][0] if len(t) == 1 else 'mult')
        return o, us, ty
    o, us, ty = orbit(ch([1] * n))                                       # REACH 2: Omega orbit CM test
    Fb = sorted(u for u, t in ty.items() if t in (1, 3))
    induced = len(Fb) * 2 == len(us) and 'mult' not in ty.values() and all((a * b) % o in Fb for a in Fb for b in Fb)
    out = dict(O7_compatible=True, mu=sum(len(v) for v in chmap.values()), omega_order=o, omega_hodge={k: sum(1 for t in ty.values() if t == k) for k in (1, 2, 3, 4)},
               forbidden=Fb, W0_direct=induced)
    if flip < 0: return out
    seen, ind = set(), []                                                # PRESS: induced W0 = 0 base orbits among sigma-odd J-trivial characters
    for c, v in chmap.items():
        if c in seen or len(v) != 1 or v[0][0].denominator != 1 or v[0][1][flip] % 2: continue
        oo, uu, tt = orbit(c); seen |= {tuple((u * x) % 1 for x in c) for u in uu}
        if any(t in (1, 4) for t in tt.values()) or None in tt.values() or 'mult' in tt.values(): continue
        base = next(u for u in uu if tt[u] == 3); Fo = sorted((u * pow(base, -1, oo)) % oo for u in uu if tt[u] == 3)
        if len(Fo) * 2 == len(uu) and all((a * b) % oo in Fo for a in Fo for b in Fo):
            ind.append(dict(rep=list(v[0][1]), size=len(uu), n21=sum(1 for t in tt.values() if t == 2)))
    out['induced_base_orbits'] = ind
    return out


if __name__ == '__main__':
    w_in = tuple(int(x) for x in sys.argv[1].split(',')); d_in = int(sys.argv[2]); flip = int(sys.argv[3])
    AL.W_ = w_in; AL.D = d_in; pts = AL.enumerate_points(); res = []
    for i, p in enumerate(pts):
        t = time.time()
        r = stage(f'scan_{"_".join(map(str, w_in))}_{d_in}_x{flip}_P{i + 1}', dict(terms=p), lambda p=p: scan_point(p, w_in, d_in, flip), log=lambda s: None)
        r = dict(r, point=f'P{i + 1}', terms=p, seconds=round(time.time() - t, 2)); res.append(r); print(json.dumps(r, default=str), flush=True)
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'C398_scan_{"_".join(map(str, w_in))}_x{flip}.json'), 'w'), indent=1, default=str)
