import sys; sys.path.insert(0,'.'); import fold_board as FB, numpy as np, sympy as sp
c,W=FB.load('cloud_runs/ring_cache/a723d5aa1c7b_x2.pkl')
K=np.array(W.Ke,float); G=np.array(W.GJ,float); CR=np.array(W.CURVE_ROWS,float)
Kt=np.einsum('ai,bj,ck,ijk->abc',G,G,G,K)
t=sp.symbols('t0:13')
V=sp.expand(sum(sp.Rational(int(round(Kt[a,b,cc])))*t[a]*t[b]*t[cc] for a in range(13) for b in range(13) for cc in range(13))/6)
print('V=',V)
print('Mori cone (unique rows):'); U=np.unique(CR,axis=0); print(U.astype(int))
