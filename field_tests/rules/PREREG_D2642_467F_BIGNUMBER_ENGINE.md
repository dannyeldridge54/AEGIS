# PREREG D2642 — the stitched fold 467f through the big-number Mersenne engine (folded LL + 4620 wheel + string tags), with a library null (Danny 20:32)
Engine: tools/mersenne_folded_d2581.py: trial_wheel (4620-class wheel), ll_fold (ring-fold Lucas-Lehmer) and assoc (string tags: a factor q splits at rho if q = 1 mod 3, at i if q = 1 mod 4).
 Full factorisation of composite M_p by sympy as the check vector.
For 467f: every prime p among its invariants {weights, d, h11, h21, |chi|} = {5, 11, 13, 17, 29}, plus the stitched-ring numbers {3, 7 (copy chi), 29 (rank)}.
 For each: M_p prime? first wheel factor; full factor list; string tags of every factor.
Compass per M_p (three vectors): V1 wheel trial factor + ll_fold; V2 sympy isprime/factorint; V3 the known Mersenne exponent list. TRIANGULATED if all three agree.
Library null (fields every shape has): for each of the 773 shapes, the share of its prime invariants p whose M_p is prime, and the share of all factors of its composite M_p that split at rho.
 467f's percentile, two-sided; notable if p x 2 (two statistics) < 0.05.
