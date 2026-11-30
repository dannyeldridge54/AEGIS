exec(open('c60_common.py').read())
sets = json.load(open('C60_Ypass_sets.json')); print('sets', len(sets))
G = np.vstack([Jgen, np.array(EVEN_BLOW)]); out = {}
for st in sets[:40]:
    A = np.vstack([G @ (np.array(F) @ Ke[a]) for a, F in st])
    # (1) any J at all (no sign constraints)? rank test
    rk = np.linalg.matrix_rank(A, 1e-9); ker = G.shape[0] - rk
    # (2) J|_stack directions: rank of {J|_a} space and the flux on each stack
    ra = {a: np.linalg.matrix_rank(G @ Ke[a], 1e-9) for a, F in st}
    # (3) per-stack: is F_a orthogonal-able?  dimension of F's restricted to same divisor
    same = {}
    for a, F in st: same.setdefault(a, []).append(np.array(F) @ Ke[a])
    rks = {a: np.linalg.matrix_rank(np.array(v), 1e-9) for a, v in same.items()}
    lp = linprog(np.zeros(G.shape[0]), A_eq=A, b_eq=np.zeros(len(A)), bounds=[(1e-3, None)]*len(Jgen) + [(None, None)]*len(EVEN_BLOW), method='highs')
    key = (lp.status, tuple(sorted(rks.values())))
    out[str(key)] = out.get(str(key), 0) + 1
print(out); print('example J-restriction ranks', ra, 'flux ranks per divisor', rks)
