exec(open('c82c.py').read().split('res = []')[0])
for r in (2, 4, 5, 7):
    a = lab.index((r, -1)); G = evlat(a); k = min(len(G), 11)
    C = np.array(list(itertools.product((-1, 0, 1), repeat=k)), dtype=float); G = G[:k]; st = dict(IS0=0, IA3=0, neg=0, D=0, IAvals=set())
    for beta in itertools.product((0, 1), repeat=5):
        B = Bfield(beta); F = C @ G + 0.5*I[a] - B; MF = F @ Ke[a]; F2 = np.einsum('ij,ij->i', MF, F)
        Fp = -(F @ S.T); Iaap = ((F - Fp) @ Ke[a]) @ I[a]; IaO = MF @ eO; IS = -0.5*Iaap - fw.O7C*IaO; IA = -0.5*Iaap + fw.O7C*IaO   # C82 (D2629)
        m0 = np.abs(IS) < 1e-9; st['IS0'] += int(m0.sum()); st['IAvals'] |= set(np.round(IA[m0], 2).tolist()[:5000])
        m1 = m0 & (np.abs(np.abs(IA) - 3) < 1e-9); st['IA3'] += int(m1.sum()); m2 = m1 & (F2 < -1e-9); st['neg'] += int(m2.sum())
        for f in F[m2][:20]: st['D'] += joint_J_curve([(a, f)])[0]
    st['IAvals'] = sorted(st['IAvals'])[:30]; print('D%d' % r, st, flush=True)
