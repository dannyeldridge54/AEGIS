# PREREG D2475 — on the tilted T3 (b = 1/2), are there brane cycles whose SUSY point is the densest packing? (locked before running)
Geometry (reading, disclosed): tilted T3 lattice e1 = R1, e2 = b R1 + i R2, so tau_3 = b + i R2/R1 = 1/2 + i 2 varrho/sqrt3 (0708.2285: R2/R1 = 2 varrho/sqrt3).
The packing vacua (D2474): tau0 = 1/2 + i/(2 sqrt3) <-> varrho = 1/4; rho = 1/2 + i sqrt3/2 <-> varrho = 3/4.
SUSY (0708.2285 eq. 2.9, ABa/b): (P - Q)/(2 varrho) = U + V + b (P + Q), and (P + Q) - (2 varrho/3)(V - U + b (Q - P)) > 0, with b = 1/2.
Bulk from wrapping numbers by eq. 2.3, n_i, m_i integers in [-3, 3], not all zero on any torus [READING: tilted-torus wrapping conventions (half-integer m) NOT
applied; this is a count of the equation's solutions, not of consistent branes].
Count: PINNED cycles (the equality depends on varrho, i.e. P != Q) whose SUSY varrho is exactly 1/4 (and separately 3/4, and the untilted Fricke 1/2 as a control),
with the inequality satisfied. Distinct (P,Q,U,V) reported.
Verdict: EXISTS if >= 1 distinct pinned cycle at varrho = 1/4; NONE otherwise. Control: at b = 0, varrho = 1/2 must include (3,0,3,0) (stack b of D2463).
Disclosed expectation: EXISTS (the equation is linear in 1/varrho with integer coefficients; 1/4 needs 2(P - Q) = U + V + (P + Q)/2).
One run. Script tools/seed/z6p_tilted_d2475.py.
