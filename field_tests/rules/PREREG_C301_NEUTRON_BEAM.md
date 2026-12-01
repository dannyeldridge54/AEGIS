# PREREG C301: the neutron dark branch. The model's own answer, with the beam data refreshed (G57; locked 2026-12-01, before running)

## The inconsistency this fixes
- knob_n_dark (0.2–1.4 %) gives the neutron a dark decay branch, so that the NIST beam lifetime (887.7 ± 2.2 s) fits.
- But C176 found the leak CLOSED: the dark proton is far heavier than the neutron, so n → dark is forbidden.
- The knob therefore contradicts the model's own physics, and the model's prediction is n_dark = 0.

## Data refresh
- J-PARC's electron-counting beam measurement (arXiv:2412.19519) gives 877.2 ± 1.7 (stat) +4.0/−3.6 (sys) s, taken as ±4.1 s. It agrees with the bottle value (UCNτ 877.83 ± 0.28).
- The NIST proton-counting value stays in the registry and stays scored; nothing is dropped.

## Rule
1. Set knob_n_dark = None, so the beam method sees only n → p.
2. Add the registry entry tau_n_beam_jparc = 877.2 ± 4.1 s and a second beam light (U43 "lifetime (beam, J-PARC)"), with the same pull rule as the NIST light.
3. Score the lead.

## Predictions (written before running)
- The bottle light stays IN.
- The J-PARC beam light is IN (|pull| < 1).
- The NIST light goes OUT (pull about −4.3).

## Adoption
Adopted on the lead **whatever the score does**. A knob that contradicts the model's own result (C176) cannot stay as a fit device.
- The NIST light is recorded as a data tension that the model does not explain. The model says the proton-counting beam value is off, as the two other methods also say.
- The score change is reported, not hidden.
