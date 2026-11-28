# PREREG D2331 — Term 11: does the matter the host geometry puts at the colour-weak crossing give the threshold alpha_s needs? (locked 28 Nov 2026 before running)
Own notes first: D1816 ("needs b3 - b12 of about -3"), D2284 (target Btilde = -3.54, 1 sigma range [-4.34, -2.73]), D2316 (doublet pairs only: 1 or 3).
Host fact (fetched, arXiv:1409.8295 sec. IV.B/V.A.3): at a type IV - type III crossing the non-chiral matter is (3,2) + 3 + 2, each with multiplicity one.
Group theory, written BEFORE running (weights as in D2316: per vector-like pair, b' = sum of Dynkin indices; hypercharge in SU(5) normalisation):
 (3,2) pair, Y = 1/6:  (b'_1, b'_2, b'_3) = (1/5, 3, 2)   -> c = b'_3 - 12/7 b'_2 + 5/7 b'_1 = 2 - 36/7 + 1/7 = -3
 3 pair, Y = 1/3:      (2/5, 0, 1)                        -> c = +9/7
 2 pair, Y = 1/2:      (3/5, 1, 0)                        -> c = -9/7
 Whole set (3,2) + 3 + 2:  c = -3 exactly.
Computation: Btilde = E * c with E = E_rho = 1.03352 (the crossing is an E6 point, coupling rho); alpha_s and its pull from thresholds.evaluate(Btilde, 0)
at the engine's point. Also reported: the (3,2) pair alone (c = -3, same number), and the set with E_i = 1.05469.
Rule: PASS if |pull(alpha_s)| <= 1 for the whole set at E_rho. Look-elsewhere, fixed now: the natural sets one could have tried are the 7 non-empty subsets
of {(3,2), 3, 2}; report how many of the 7 pass.
Conditions carried (not tested): the heterotic-form threshold weight applied to F-theory matter (D1881 caveat); hypercharge normalisation 5/3 not guaranteed
in the host; no control at order-one coupling for the number E; the torus-area term (variant S of D2316) ignored here.
One run: tools/bridge/crossing.py. Fixes via DEVIATIONS.
