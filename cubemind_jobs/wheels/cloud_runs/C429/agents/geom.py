import sys; sys.path.insert(0,'.'); import fold_board as FB, numpy as np, itertools
c,W=FB.load('cloud_runs/ring_cache/a723d5aa1c7b_x2.pkl')
K=np.array(W.Ke,float); G=np.array(W.GJ,float); CR=np.array(W.CURVE_ROWS,float)
Kt=np.einsum('ai,bj,ck,ijk->abc',G,G,G,K)
f=4
qf=np.einsum('i,ijk->jk',np.eye(18)[f],K); qJ=G@qf@G.T
print('fibre form in J basis (nonzero):'); 
nz=np.argwhere(np.abs(qJ)>0); print([(int(a),int(b),qJ[a,b]) for a,b in nz])
print('eig',np.round(np.linalg.eigvalsh(qJ),3))
# fibre form on divisors
nz=np.argwhere(np.abs(qf)>0); print('div form', [(W.lab[a],W.lab[b],qf[a,b]) for a,b in nz])
print('c2e by lab',list(zip(W.lab,W.c2e)))
for i in range(18):
  print(W.lab[i],'D^3=',K[i,i,i],'D^2.Df=',K[i,i,f],'D.Df^2',K[i,f,f])
