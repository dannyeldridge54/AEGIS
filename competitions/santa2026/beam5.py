"""beam5 (register redesign, step 1): beam4 + two-free-register instructions.
 - pair start: the chain may begin from a value a op b of two registers (+1 instruction); expansion continues past pair hits (v6 bug fixed)
 - pair remainder: the remainder r at a step may be a op b of two registers, built in a scratch register (+1 instruction)
Steps: (m, r, sign) with r an int (register value) or ('p', value) (pair value)."""
import math
def decompose(t, M, R, term, L, w=16, pairs=None, pair_res=False):
    if t in term: return 0, t, []
    pc = lambda x: 2 if P[x][0] == '2' else 1
    P = pairs if pairs is not None else {}
    best = (pc(t), ('pair', t), ()) if t in P else None
    Ms = sorted(M, reverse=True); Rs = set(R); lmax = math.log(max(Ms))
    h = lambda v: math.log(v)/lmax*1.4
    beam = [(0, t, ())]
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
                    elif pair_res and r in P and P[r][0] != '2': opts.append((c + 3, q, (m, ('p', r), '+')))
                    if (m - r) in Rs and (q + 1)*m <= L: opts.append((c + 2, q + 1, (m, m - r, '-')))
                    elif pair_res and (m - r) in P and P[m - r][0] != '2' and (q + 1)*m <= L: opts.append((c + 3, q + 1, (m, ('p', m - r), '-')))
                for c2, q2, s in opts:
                    if q2 < 1: continue
                    if q2 in term:
                        if best is None or c2 < best[0]: best = (c2, q2, st + (s,))
                        continue
                    if q2 in P and (best is None or c2 + pc(q2) < best[0]): best = (c2 + pc(q2), ('pair', q2), st + (s,))
                    if best is not None and c2 + 1 >= best[0]: continue
                    if q2 not in cand or cand[q2][0] > c2: cand[q2] = (c2, q2, st + (s,))
        beam = sorted(cand.values(), key=lambda x: x[0] + h(x[1]))[:w]
    if best is None: return None
    return best[0], best[1], list(best[2])[::-1]
