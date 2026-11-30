import numpy as np
K = np.load('K93.npy'); idx = eval(open('idx.txt').read()); n = K.shape[0]; I = np.eye(n); D = lambda i: I[idx[i-1]]
t = lambda a, b, c: float(np.einsum('ijk,i,j,k', K, a, b, c))
O7 = D(3) + D(7)
for a in (5, 8):
    Da = D(a); F = -D(6) - 0.5*Da          # L_a = O(-B - D_a), B-flux 1/2 D_a  (0811.2936 eq. 146)
    IS = -0.5*t(Da, O7, F) - t(Da, Da, F); IA = 0.5*t(Da, O7, F) - t(Da, Da, F)
    print(f'U(5)@D{a}: I_S {IS:+.2f}  I_A (10s) {IA:+.2f}   checks: Da.O7.Da {t(Da,O7,Da):.0f}, Da^2.D6 {t(Da,Da,D(6)):.0f}')
print('--- convention scan (paper count: chi(L^2)-chi(L^-2) = 2 L.c1(S) on D_a) ---')
for a in (5, 8):
    Da = D(a); cL = -D(6) - Da; Bf = 0.5*Da
    paper = 2*t(cL, -Da, Da)   # 2 int_S c1(L) c1(S), c1(S) = -Da|_Da
    print(f'D{a}: paper-style net 10s = {paper:+.0f};  Da.O7.D6 {t(Da,O7,D(6)):.0f}')
    for name, F in [('c1(L)', cL), ('c1(L)+B', cL + Bf), ('c1(L)-B', cL - Bf), ('c1(L)+K/2', cL + 0.5*Da), ('c1(L)-B+K/2', cL - Bf + 0.5*Da)]:
        IS = -0.5*t(Da, O7, F) - t(Da, Da, F); IA = 0.5*t(Da, O7, F) - t(Da, Da, F)
        print(f'   F = {name:12s}: I_S {IS:+.2f} I_A {IA:+.2f}')
