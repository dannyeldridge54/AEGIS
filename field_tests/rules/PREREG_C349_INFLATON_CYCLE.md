# PREREG C349 — is there a del Pezzo blow-up cycle on the host for the inflaton? (locked 2026-12-01 ~17:30 CT, before computing)
Context: C344 adopted loop blow-up inflation with the inflaton cycle POSTULATED to be a dP3 (lambda_phi = sqrt2/(3 sqrt kappa), kappa = 6) and a_phi = 2 pi.
Method (CYTools, the host a723d5aa1c7b, P(7,2,12,6,3)[30], every triangulation phase found, up to 10): for each prime toric divisor D compute D^3 and c2.D.
A del Pezzo dP_n candidate needs chi(O_D) = (D^3 + c2.D)/12 = 1 and D^3 = 9 - n in 1..9 (n = 0..8); report n, D^3, and the diagonal test (D^2.D_j for j != D: a
blow-up whose volume separates as lambda tau^(3/2) needs D^2 D_j to vanish or be proportional to D_j's own intersections - reported, not tuned).
Outcome rules: (a) a dP_n candidate with n <= 8 present in every phase -> lambda_phi = (sqrt2/3)/sqrt(9 - n) replaces the dP3 postulate (rail default updated; U39 re-read;
CMB recomputed if r moves); D3-instanton a_phi = 2 pi stays postulated (needs h^{1,0} = h^{2,0} = 0, true for dP, but the orientifold-even condition is not checked here).
(b) none present -> the inflaton-cycle assumption is flagged unsupported on this host; the C344 adoption is labelled at risk (not reverted without Danny).
Teeth: on P(1,1,1,6,9)[18] (the standard LVS example) the code must find its dP8 divisor (D^3 = 1, c2.D = 11).
