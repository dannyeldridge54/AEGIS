"""C60k: D-terms with singlet VEVs. U(3), U(2) D-terms exactly zero with J in the curve cone; each U(1) stack's FI term
xi_u = int D_u F_u J must be cancelled by VEVs of chiral Y = 0 singlets between U(1)s: xi = sum_k n_k Q(phi_k), n_k >= 0.
Field orientation from the sign of the chiral index; both sign conventions tried and reported separately."""
exec(open('c60_common.py').read())
def chi(i, j, Fi, Fj): return float(Fi @ Ke[i] @ I[j] - Fj @ Ke[j] @ I[i]) if i != j else float(Ke[i, i] @ (Fi - Fj))
sets = json.load(open('C60_Ypass_sets_q.json')); res = {+1: 0, -1: 0}; ex = {}
for st in sets:
    st = [(d, N, q, np.array(F)) for d, N, q, F in st]
    nonab = [(d, F) for d, N, q, F in st if N > 1]; u1 = [k for k, s in enumerate(st) if s[1] == 1]
    A = np.vstack([GJ @ (F @ Ke[d]) for d, F in nonab])
    Xi = np.array([GJ @ (st[k][3] @ Ke[st[k][0]]) for k in u1])        # xi_u as linear function of J coefficients
    for conv in (+1, -1):
        fields = []
        for i, j in itertools.combinations(range(len(u1)), 2):
            si, sj = st[u1[i]], st[u1[j]]
            if abs(si[2] - sj[2]) > 1e-9: continue                     # only Y = 0 singlets
            n = chi(si[0], sj[0], si[3], sj[3])
            if abs(n) < 1e-9: continue
            Q = np.zeros(len(u1)); s = conv*np.sign(n); Q[i], Q[j] = s, -s; fields.append(Q)
        nf = len(fields); nv = GJ.shape[0]
        # variables: J coeffs (nv, free) and n_k >= 0 (nf); Xi J - sum n_k Q_k = 0 ; A J = 0 ; curves >= eps
        Aeq = np.vstack([np.hstack([A, np.zeros((len(A), nf))]), np.hstack([Xi, -np.array(fields).T if nf else np.zeros((len(u1), 0))])])
        Aub = np.hstack([-CURVE_ROWS, np.zeros((len(CURVE_ROWS), nf))])
        lp = linprog(np.zeros(nv + nf), A_ub=Aub, b_ub=-1e-2*np.ones(len(CURVE_ROWS)), A_eq=Aeq, b_eq=np.zeros(len(Aeq)),
                     bounds=[(None, None)]*nv + [(0, None)]*nf, method='highs')
        if lp.status == 0:
            res[conv] += 1; ex.setdefault(conv, dict(stacks=[(lab[d], N, q) for d, N, q, F in st], n_singlet_fields=nf))
print('sets', len(sets), 'solvable with Y=0 singlet VEVs (convention +1, -1):', res); print(ex)
json.dump(dict(res=res, ex={str(k): v for k, v in ex.items()}), open('C60_singletVEV.json', 'w'), indent=1, default=str)
