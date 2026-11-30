# PREREG C159 — can a D7-brane U(1) supply the missing hypercharge weight at the dP3 point? (locked before computing)
Date 2026-11-30. Candidate quiver_onehost (applies to any dP3-branch candidate). Wall: U53:sin2w OUT (k_Y = 1.123 from the D3 nodes gives sin^2 theta_W 0.342).
- k_Y_needed: solve the wheel's own sin^2 theta_W string (same running, registry anchors) for sin^2 theta_W(M_Z) = registry sin2w_MZ.
- Hypercharge = (dP3 D3 combination, weight 1.123) + c Q_D7 for one D7 brane (N = 1) on a 4-cycle tau. Normalisation as AIQU (k = sum 2 N c^2 alpha_i^-1 / alpha_G^-1);
  D7 coupling alpha_D7^-1 = tau (from 8 pi^2/g^2 = 2 pi tau, the a = 2 pi convention the LVS closure uses).
  Requirement: 2 c^2 tau = (k_Y_needed - 1.123) alpha_G^-1.
- c must give the D7-charged (3-7) states allowed hypercharges: c in {1/6, 1/3, 1/2, 2/3, 1, 3/2}.
- Available cycles on the wheel: tau_s (LVS small cycle, string) and tau_b = Vol^(2/3).
- New lens U53:hypercharge_D7: IN if some allowed c and an available cycle meet the requirement within 20 %; EDGE within 50 %; OUT otherwise.
- Stated caveats: the small cycle carries the non-perturbative term (a chiral D7 there can clash with it); the hypercharge combination must stay massless (Stueckelberg, G31) - not checked here.
