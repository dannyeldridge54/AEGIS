# PREREG C344 — loop blow-up inflation evaluated on the host's own numbers (locked 2026-12-01 ~17:15 CT)
Honest status: POST-HOC. Before this lock I estimated q ~ 0.69 sqrt(beta) by hand from the formulas below; this lock fixes the method and labels, not a blind prediction.
Finding that motivates it: the board's loop-blowup branch uses phi* = 0.06 N^(7/22) (C266), which is the benchmark of 2403.04831 / 2604.07288 eq. (28)-(29)
(lambda_phi = 1, c_loop = 1/16pi^2, beta = W0 = g_s e^Kcs = 2, Vol ~ 1.05e4). The host has Vol = 4.15e4, W0 = 7.25, g_s = 0.121, so the benchmark r = 1.83e-5 is not the host's.
Method (model-independent slow roll + the paper's eq. 7, 18, 19): r = 2 V0 / (3 pi^2 A_s), V0 = beta Vhat / Vol^3, Vhat = g_s e^Kcs W0^2 / (8 pi) (e^Kcs = 1, as in the board's m32),
beta = (3/2) a_phi^(-3/2) lambda_phi (ln Vol)^(3/2) (eq. 19). Defaults (labelled POSTULATED): inflaton cycle a dP3 like the quiver cycle -> lambda_phi = sqrt2/(3 sqrt6) = 0.192;
a_phi = 2 pi (D3 instanton). Toggles: rail loop_selfconsistent (0/1), loop_lambda, loop_a. n_s = 1 - 5/(4 (N* + 0.625)) unchanged.
Teeth: the same r formula on the paper's benchmark must give 1.7-1.8e-5 (its Table 1).
Outcome rule: U39 lvs_barrier IN iff q <= 1 with every other light IN (CMB recomputed, not pending). Report q for a_phi in {2pi, pi, 2pi/3} and lambda_phi in {0.192, 1}.
Not claimed: that the host's inflaton is a dP3 cycle or that a_phi = 2pi (geometry not yet computed); c_loop consistency (eq. 26) is checked and reported, not tuned.
