# PREREG C184 — coupled effects: dark radiation <-> sound ruler <-> drift <-> H0 (locked 2026-11-30)

Danny: "these fields affect each other based on observed properties."
The dark wall's leftover heat (Delta N_eff, set by the branching knob) shrinks the sound ruler r_d. A shorter ruler raises H0. Does that one coupling also absorb the C183 ruler drift?

Method:
- r_d(Delta N_eff) / r_d(0) comes from CAMB (boltz.py, rdrag) at the registry omega_b and omega_c, on a grid of Delta N_eff in [0, 1], interpolated.
- Fit the DESI DR2 BAO + theta* chi^2 (sound.py) with Delta N_eff free and h free, under LCDM.
- Then refit the drift beta with Delta N_eff at its best value.

Scored (U59:coupled):
- IN if the coupled best fit has Delta N_eff <= 0.3 (the field's dark-radiation allowance, C152) and the drift falls below 2 sigma
- EDGE if the drift falls below 3 sigma
- OUT otherwise

Reported: H0 at the best Delta N_eff.

Caveat stated in advance: compressed data (theta* only) cannot see the CMB damping tail, which bounds N_eff directly (Planck: 2.99 +- 0.17). The result is an upper estimate of what dark radiation can do.

Positive control: CAMB r_d at Delta N_eff = 0 equals boltz.control()'s Planck r_drag within 0.1%, and r_d falls monotonically with N_eff.
