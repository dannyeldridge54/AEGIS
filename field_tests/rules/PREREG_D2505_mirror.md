# PREREG D2505 — Danny's mirror test: does the dark sector sit at the s <-> 1 - s image of the visible sector? (locked before running)
Source: the doc "Mirror test — dark sector at the s <-> 1-s image" (logged 29 Nov ~06:45 CT, voice). Steps 1-4 there, made concrete here.
Step 1-2 (derived before running, disclosed): with the completed series E*(s) = pi^-s Gamma(s) E(tau, s) = E*(1 - s), the mirror of ANY E-built quantity is
E(tau, 1 - s) = kappa(s) E(tau, s), kappa(s) = pi^(1-2s) Gamma(s)/Gamma(1 - s) — a tau-INDEPENDENT number. So the mirror does not move the knots: a mirror sector sits at the SAME points
(rho, i) with every E-built energy rescaled by kappa. The "holds at both knots" part of the rule is therefore automatic; the test is whether kappa itself gives the dark/visible numbers.
Our weight s = 3/2: kappa = -1/(4 pi^2) (D2500). Checked in code at rho and i (E(1-s)/E(s) must equal kappa to 1e-8 at both).
Step 3 (compare): the record's dark/visible mass ratio m_X / m_p = 12.811 GeV / 0.93827 GeV = 13.654 (checklist K2, D2315a). A mirror energy scaled by |kappa|^-1 = 4 pi^2 gives mass
ratios |kappa|^-p for the three exponents fixed HERE, before running: p = 1 (mass prop. to the E-built quantity), p = 1/2 (mass^2 prop. to it), p = 1/4 (mass prop. to energy^(1/4)).
Rule: MATCH if any of the three is within 5% of 13.654 (the stated precision of the dark mass inputs is not better than that); else NULL. Look-elsewhere: 3 comparisons, recorded.
No free factor allowed (none is fitted). Disclosed expectation: NULL (4 pi^2 = 39.5, 2 pi = 6.28, sqrt(2 pi) = 2.51).
One run. Script tools/field_engine/mirror_d2505.py.
