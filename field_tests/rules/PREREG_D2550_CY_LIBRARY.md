# PREREG D2550 — a saved Calabi-Yau library for later engine tests (Danny 08:34: "build a few, get them calculated and save them for later")
Locked 29 Nov 2026 before computing. Same grower as D2549 (validation must pass again), exponent cap raised 9 -> 12.
Per distinct model (all chi, not only the window) compute and save: block structure, exponents, weights, d, chi (Vafa), central-charge check c/3 = sum(1 - 2 q_i) = 3, Milnor number
mu = prod(1/q_i - 1) (must be an integer).
Per survivor of layer 1 (chi = +4..+14) also save engine-ready numbers: the tilt C = chi/(4 (2 pi)^3 Vol) at Vol = 1.03e4 and 1.16e4 (D2537's range), and the volume that would
give the engine's C = 3.4e-7 and 1.25e-6.
Also save the negative-chi partners in -14..-4 (the sign-tension side, D2538) as a second list.
Output: geometry/cy_library_v1.json (committed). Verdict: BUILT if validation passes and every model has c/3 = 3 and integer mu; else report the failures.
