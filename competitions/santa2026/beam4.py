"""General beam: multipliers M (any register values), remainders R (register values), terminals (values already in registers)."""
import math
def decompose(t, M, R, term, L, w=16, pairs=None):
    """reduce t to a terminal value; steps: t = q*m (+/- r). Returns (cost, base, steps forward) or None."""
    if t in term: return 0, t, []
    if pairs is not None and t in pairs: return 1, ('pair', t), []
    Ms = sorted(M, reverse=True); Rs = set(R); lmax = math.log(max(Ms))
    h = lambda v: math.log(v)/lmax*1.4
    beam = [(0, t, ())]; best = None
    for _ in range(80):
        if not beam: break
        cand = {}
        for c, v, st in beam:
            for m in Ms:
                if m < 2 or m > v: continue
                q, r = divmod(v, m)
                opts = []
                if r == 0: opts.append((c + 1, q, (m, 0, '+')))
                else:
                    if r in Rs: opts.append((c + 2, q, (m, r, '+')))
                    if (m - r) in Rs and (q + 1)*m <= L: opts.append((c + 2, q + 1, (m, m - r, '-')))
                for c2, q2, s in opts:
                    if q2 < 1: continue
                    if q2 in term:
                        if best is None or c2 < best[0]: best = (c2, q2, st + (s,))
                        continue
                    if pairs is not None and q2 in pairs:          # finish on a product/sum of two registers (+1 instruction)
                        if best is None or c2 + 1 < best[0]: best = (c2 + 1, ('pair', q2), st + (s,))
                        continue
                    if best is not None and c2 + 1 >= best[0]: continue
                    if q2 not in cand or cand[q2][0] > c2: cand[q2] = (c2, q2, st + (s,))
        beam = sorted(cand.values(), key=lambda x: x[0] + h(x[1]))[:w]
    if best is None: return None
    return best[0], best[1], list(best[2])[::-1]
HC = [48, 60, 72, 84, 90, 96, 120, 144, 168, 180, 210, 240, 252, 280, 336, 360, 420, 480, 504, 540, 560, 630, 720, 840, 1008, 1260, 1680, 2520, 5040, 10080, 27720, 55440]
