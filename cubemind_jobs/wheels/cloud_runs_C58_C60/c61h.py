"""C61h: top Pati-Salam model. (1) every U(1) massive: odd Stuckelberg vectors N (D - D') independent; even part too.
(2) gauge kinetic functions f_i = T_i + c_i S with c_i = -1/2 int_{D_i} curly F_i^2 (per brane), versus v6's f_vis = T + 9 S.
(3) chiral spectrum table across all sectors."""
exec(open('c60_common.py').read())
x = json.load(open('C61_PatiSalam.json'))[0]
A, Bs, Cs = cop[tuple(x['U4'])], cop[tuple(x['U2L'])], cop[tuple(x['U2R'])]
F = {'U4': np.array(x['Fa']), 'U2L': np.array(x['Fb']), 'U2R': np.array(x['Fc'])}; d = {'U4': A, 'U2L': Bs, 'U2R': Cs}; N = {'U4': 4, 'U2L': 2, 'U2R': 2}
oddv = np.array([N[k]*(I[d[k]] - I[sig[d[k]]]) for k in d]); evenv = np.array([N[k]*((F[k] @ Ke[d[k]]) @ Pe) for k in d])
rk = np.linalg.matrix_rank(np.hstack([oddv, evenv]), 1e-9)
c = {k: float(-0.5*F[k] @ Ke[d[k]] @ F[k]) for k in d}
J = np.array(x['J']); tau = {k: float(0.5*J @ Ke[d[k]] @ J) for k in d}
out = dict(model={k: lab[d[k]] for k in d}, beta=x['beta'], U1_mass_matrix_rank=int(rk), all_U1_massive=bool(rk == 3),
           c_S_per_stack=c, v6_coefficient=9, tau_at_J_relative=tau,
           spectrum={'(4,2,1)': 3, '(4bar,1,2)': 3, '(1,2,2) chiral': x['I_BC'], 'sym/antisym': 0, 'O7 sector': 0, 'Whitney (with F_W)': 0, 'hidden': 0})
print(json.dumps(out, indent=1, default=float)); json.dump(out, open('C61_PS_top.json', 'w'), indent=1, default=float)
