exec(open('c65d.py').read().split('res = []')[0])
from collections import Counter
st = Counter(); vals = {}
for A in pl:
    Fs, cs = U_cands(A); st['A_with_clean_U4'] += bool(len(Fs))
    if not len(Fs): continue
    MF = Fs @ Ke[A]
    for b, c in itertools.permutations([s for s in spin if s != A and np.any(np.abs(Ke[A, s]) > 1e-9)], 2):
        st['pairs'] += 1; g2 = W.genus_term(A, c)
        if g2 == -2: continue
        st['pairs_breaking_curve'] += 1; nL = MF @ I[b]; nR = MF @ I[c]
        vals.setdefault((lab[A][0], lab[b][0], lab[c][0]), set()).update(zip(np.round(nL, 2).tolist()[:400], np.round(nR, 2).tolist()[:400]))
        st['nL3'] += int(np.sum(np.abs(np.abs(nL) - 3) < 1e-9)); st['nL3_nR'] += int(np.sum((np.abs(np.abs(nL) - 3) < 1e-9) & (np.abs(nL + nR) < 1e-9)))
print(dict(st)); print('clean-U4 divisors:', [lab[A][0] for A in pl if len(U_cands(A)[0])])
for k, v in list(vals.items())[:8]: print(k, sorted(v)[:12])
