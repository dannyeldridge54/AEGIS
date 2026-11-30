import json, numpy as np
from cytools import Polytope, config
config.enable_experimental_features()
D = json.load(open('C58_toric.json')); cy = Polytope(D['coords']).dual().triangulate().get_cy()
K = np.array(cy.intersection_numbers(in_basis=False, format='dense')); c2 = np.array(cy.second_chern_class(in_basis=False))
d0 = np.zeros(K.shape[0]); d0[1] = 1
D03 = float(np.einsum('ijk,i,j,k', K, d0, d0, d0)); c2D0 = float(c2 @ d0)
room_F = (6*c2D0 + 180*D03)/24           # chi(Y4)/24 via double cover B = X/sigma, c1(B) -> D0
G = json.load(open('C58_families_FW.json'))['fw_ok']
# flux carried by the smaller stack: U(3)xU(2) -> put the flux on the U(2) divisor; cost = N * (-1/2) int F^2  (SUSY flux eats tadpole)
best = min(G, key=lambda g: -g['F2'])
out = dict(D0_cubed=D03, c2_D0=c2D0, chi_D0=D03+c2D0, room_O7plusO3=8, room_Ftheory_Whitney=room_F,
           min_flux_cost_per_brane=-0.5*best['F2'], cost_U2=2*(-0.5*best['F2']), cost_U3=3*(-0.5*best['F2']), best=best)
out['fits_O7_room'] = out['cost_U2'] <= 8; out['fits_Whitney_room'] = out['cost_U2'] <= room_F
print(json.dumps(out, indent=1)); json.dump(out, open('C58_tadpole.json', 'w'), indent=1)
