# RESULT C384 — the unification ladder vs the lead board (2 Dec 2026)
Lock: PREREG_C384_LADDER.md (dd7cd32c); deviation D1 (dP3, not C^3/Z_3) written before computing. Root systems drawn and checked (roots 6/12/40/72/240,
Coxeter numbers 3/4/8/12/30). Control PASS: C^3/Z_3 at n = (3,3,3) gives 3 x (3,3b) per edge = 3 x 27 of trinification SU(3)^3 < E6.

| Test | Result | Verdict |
|---|---|---|
| L1 SO(10) rung (lead board, dP3) | PS on nodes (SU4 = 5, SU2L = 3, SU2R = 4): exactly 3 left + 3 right families = 3 x 16 (10 assignments, D7 >= 24) | PASS |
| L1 E6 rung (lead board, dP3) | no (1,2,2) bidoublet arrows; extras are bifundamentals (4, m_b) and (m, 2b) with the 3 spare nodes, not the 27's (6,1,1)+(1,2,2)+1 | FAIL |
| L1 E6 rung (older C^3/Z_3 candidate) | per family 16 + (1,2,2): the 27 minus (6,1,1) and the singlet; the Z_3 cyclic quiver is the trinification skeleton of E6 | PARTIAL |
| L2 SO(10) couplings | board: M_PS = M_s = 1.99e15 GeV with one unified alpha^-1 = 36.56 (g4 = gL = gR there) | PASS (board input, consistency) |
| L3 rank | PS core rank 5 per side; with the 3 spare nodes at m = 2 the non-abelian rank is 8 per side -> 16 visible + mirror = rank of E8 x E8 (U(1)s extra) | fits E8 x E8; one E8 too small for both |
| L4 heterotic scale | g = 0.586 -> M_het = 3.1e17 GeV vs board M_s = 2.0e15: factor 155 | FAIL (not weakly coupled heterotic) |
Reading: the lead board sits on the SO(10) rung (families are 16s, couplings unify at M_PS). It does not reach E6 as built (its extras are not 27s),
and the E8 x E8 route would have to be F-theory / strongly coupled, not weakly coupled heterotic. The older C^3/Z_3 quiver carries the E6
(trinification) skeleton. Observation, not evidence: non-abelian rank 8 per side equals E8's rank.
Next if pursued: an F-theory host with an E6 (or SO(10)) singularity for the visible sector, scored on the same board.
