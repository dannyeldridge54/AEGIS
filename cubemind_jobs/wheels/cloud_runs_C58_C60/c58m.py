import json, numpy as np
exec(open('c58g.py').read().split('coeffs =')[0])
o = np.zeros(n); o[1] = 1
for a in range(2, n):
    e = np.zeros(n); e[a] = 1
    base = -0.5*float(np.einsum('ijk,i,j,k', K, e, o, 0.5*e)) - float(np.einsum('ijk,i,j,k', K, e, e, 0.5*e))
    step = [(-0.5*float(np.einsum('ijk,i,j,k', K, e, o, f)) - float(np.einsum('ijk,i,j,k', K, e, e, f))) for f in np.eye(n)[1:]]
    print(a, 'I_S(F=D/2) =', base, ' I_S steps (integer flux):', sorted(set(round(s, 3) for s in step)))
