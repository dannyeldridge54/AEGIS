import json, numpy as np
exec(open('c58g.py').read().split('C = {a')[0])
c2 = np.array(cy.second_chern_class(in_basis=False))
J = json.load(open('C58_joint_dterm.json'))[0]
for s, F in (('a', np.array(J['Fa'])), ('b', np.array(J['Fb']))):
    d = J[s]; e = np.zeros(n); e[d] = 1; o = np.zeros(n); o[1] = 1
    print(s, 'divisor', d, 'chi', float(K[d, d, d] + c2[d]), 'flux', {i: v for i, v in enumerate(F) if v},
          'int_X Da^2 F =', float(np.einsum('ijk,i,j,k', K, e, e, F)), ' int_X D_O7 Da F =', float(np.einsum('ijk,i,j,k', K, o, e, F)))
