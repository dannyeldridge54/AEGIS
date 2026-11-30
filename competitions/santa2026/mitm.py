"""Exact tree search (register redesign step 2): meet in the middle over single-register trees.
Level k = values reachable from the register set V in k instructions written into one register:
  L1 = a op b (a, b in V);  L(k+1) = x op c (x in Lk, c in V or a sub-pool).  ops: +, -, *, exact /.
A target t costs min over: t in Lk (k), or t = x (+,-,*,/) y with x in Li, y in Lj built in two registers (i + j + 1)."""
import numpy as np
def _ops(X, C, L):
    """all x op c and c op x for arrays X (values) and C (pool values); returns (vals, xi, ci, opcode)."""
    out_v, out_x, out_c, out_o = [], [], [], []
    xi = np.arange(len(X), dtype=np.int64)
    for k, c in enumerate(C):
        c = np.int64(c)
        for code, v, ok in ((0, X + c, None), (1, X - c, None), (2, c - X, None),
                            (3, X * c, X <= L // max(int(c), 1)),
                            (4, X // c if c > 1 else X, (X % c == 0) if c > 1 else np.zeros(len(X), bool)),
                            (5, np.where(X > 0, c // np.maximum(X, 1), 0), (X > 1) & (c % np.maximum(X, 1) == 0))):
            m = (v > 0) & (v <= L)
            if ok is not None: m &= ok
            out_v.append(v[m]); out_x.append(xi[m]); out_c.append(np.full(m.sum(), k, np.int16)); out_o.append(np.full(m.sum(), code, np.int8))
    return np.concatenate(out_v), np.concatenate(out_x), np.concatenate(out_c), np.concatenate(out_o)
def _dedupe(v, x, c, o, seen):
    v, idx = np.unique(v, return_index=True); x, c, o = x[idx], c[idx], o[idx]
    keep = ~np.isin(v, seen, assume_unique=False)
    return v[keep], x[keep], c[keep], o[keep]
def build_levels(V, L, sub3=16, max3=40_000_000):
    V = np.array(sorted(set(int(a) for a in V if 0 < a <= L)), dtype=np.int64)
    levels = [dict(v=V, x=None, c=None, o=None)]
    seen = V.copy()
    # L1: pairs from V (use the general op table with X = V, C = V)
    v, x, c, o = _ops(V, V, L); v, x, c, o = _dedupe(v, x, c, o, seen); levels.append(dict(v=v, x=x, c=c, o=o, pool=V, parent=0))
    seen = np.union1d(seen, v)
    v, x, c, o = _ops(levels[1]['v'], V, L); v, x, c, o = _dedupe(v, x, c, o, seen); levels.append(dict(v=v, x=x, c=c, o=o, pool=V, parent=1))
    seen = np.union1d(seen, v)
    P3 = V[np.linspace(0, len(V) - 1, min(sub3, len(V))).astype(int)]
    X2 = levels[2]['v']
    if len(X2) * len(P3) * 6 > max3: X2 = X2[:max3 // (len(P3) * 6)]
    v, x, c, o = _ops(X2, P3, L); v, x, c, o = _dedupe(v, x, c, o, seen); levels.append(dict(v=v, x=x, c=c, o=o, pool=P3, parent=2))
    return levels
def lookup(levels, k, t):
    a = levels[k]['v']; i = np.searchsorted(a, t); return int(i) if i < len(a) and a[i] == t else None
def best_tree(levels, t, maxcost=7):
    """returns (cost, recipe) with recipe ('in', k) or ('op', opchar, (i, xval), (j, yval)); None if nothing <= maxcost."""
    t = np.int64(t)
    for cost in range(0, maxcost + 1):
        for k in range(len(levels)):
            if k == cost and lookup(levels, k, t) is not None: return cost, ('in', k, int(t))
        for i in range(len(levels)):
            j = cost - 1 - i
            if j < 0 or j >= len(levels) or j > i: continue
            A = levels[i]['v']; B = levels[j]['v']
            for opc, cand in (('+', t - B), ('-', t + B)):            # t = x + y, t = x - y (x in A, y in B)
                m = cand > 0; cb = cand[m]; idx = np.searchsorted(A, cb); idx[idx >= len(A)] = 0
                hit = np.nonzero(A[idx] == cb)[0]
                if len(hit): y = B[m][hit[0]]; return cost, ('op', opc, (i, int(cb[hit[0]])), (j, int(y)))
            m = (B > 1) & (t % np.maximum(B, 1) == 0)                    # t = x * y
            if m.any():
                cb = t // B[m]; idx = np.searchsorted(A, cb); idx[idx >= len(A)] = 0; hit = np.nonzero(A[idx] == cb)[0]
                if len(hit): return cost, ('op', '*', (i, int(cb[hit[0]])), (j, int(B[m][hit[0]])))
            if i != j:                                                   # also y in A, x in B for the non-commutative minus
                cand = t + A; m = cand > 0; cb = cand[m]; idx = np.searchsorted(B, cb); idx[idx >= len(B)] = 0
                hit = np.nonzero(B[idx] == cb)[0]
                if len(hit): return cost, ('op', '-', (j, int(cb[hit[0]])), (i, int(A[m][hit[0]])))
    return None
OPS = {0: ('+', 0), 1: ('-', 0), 2: ('-', 1), 3: ('*', 0), 4: ('/', 0), 5: ('/', 1)}   # (op, reversed: c op x)
def build_prog(levels, k, value, reg, dst):
    """instructions that write `value` (in level k) into register dst using only register-held pool values."""
    if k == 0: return None
    chain = []
    while k >= 1:
        lv = levels[k]; i = int(np.searchsorted(lv['v'], value)); assert lv['v'][i] == value
        px = int(levels[lv['parent']]['v'][lv['x'][i]]) if lv['parent'] > 0 else int(levels[0]['v'][lv['x'][i]])
        c = int(lv['pool'][lv['c'][i]]); op, rev = OPS[int(lv['o'][i])]
        chain.append((op, rev, px, c, k)); value = px; k -= 1
    prog = []
    for op, rev, px, c, kk in reversed(chain):
        x = reg[px] if kk == 1 else dst
        prog.append([op, reg[c], x, dst] if rev else [op, x, reg[c], dst])
    return prog
