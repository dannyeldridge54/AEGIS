import sys, time, pickle; sys.path.insert(0,'/home/claude/r2engine/lab')
from lattice import *
from fractions import Fraction as Fr
import sympy as sp
name=sys.argv[1]
SPEC={'P11114': ([((4,2),(Fr(1,8),Fr(4,8)))]+[((8,),(Fr(1,8),))]*3, 8),
      'P1': ([((4,15),(Fr(7,30),Fr(2,30))),((2,5),(Fr(12,30),Fr(6,30))),((10,),(Fr(3,30),))], 30)}
spec,d=SPEC[name]; t=time.time()
bl=[Block(e,q) for e,q in spec]
for b in bl: b.set_phi(b.phi_varolin())
print(name,'phi v',[b.v for b in bl],'cands',[b.phi_candidates() for b in bl],'mu',[b.mu for b in bl],flush=True)
Jm=kron_all([b.act(b.J) for b in bl]); n=Jm.shape[0]
F=invariant_functionals([Jm],[1]); r=F.shape[0]
Linv=kron_all([np.array(flint.fmpz_mat([[int(x) for x in row] for row in b.S]).inv().tolist(),dtype=object) for b in bl])
Q=F.dot(Linv.T).dot(F.T)
Qs=sp.Matrix(Q.tolist())/d
anti=(Qs+Qs.T).is_zero_matrix; integ=all(x.is_integer for x in Qs)
det=Qs.det()
print(name,'rank',r,'antisym',anti,'integer',integ,'det',det,'sec',round(time.time()-t,1),flush=True)
pickle.dump(dict(F=F,Q=Q,d=d,spec=spec,v=[b.v for b in bl]),open(f'{sys.argv[2]}/{name}_lattice.pkl','wb'))
