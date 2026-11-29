# PREREG D2626 — the universal curve f(s) = Delta N/Delta N_sat, parameter-free (2026-11-29)
Derivation (before the run):
 - Final split: f = y/(1 + y), y = (1 - Br_a) E_phi/E_inf.
 - Sudden decay with the modulus's own weight in H: its share at decay R solves R^4 = s^4 (1 + R)
   (from H^2 = rho_r (1 + R)/3 = Gamma_phi^2, R = r a/a_rh, s = r sqrt(Gamma_inf/Gamma_phi)).
 - Smear factors from D2622: y = (1 - Br_a) F_mod F_inf R = 0.5 x 1.2533 x 0.9392 x R. No fitted number.
 - Limits: small s -> y = 0.5886 s (the D2622 slope); large s -> R ≈ s^(4/3), f -> 1.
Test points (new; none in D2625): m3/2 in {3e13, 5e13} x delta in {0.04, 0.075, 0.105, 0.14, 0.2, 0.27, 0.37, 0.5};
 r interpolated from D2614 (in range). Delta N(mod) = dN - 0.134 D^(-4/3); Delta N_sat = (43/7)(10.75/g*(T_end))^(1/3).
PASS: |f_pred/f_engine - 1| <= 4% at every point.
Contrasts (report):
 - V2 = the D2625 Pade (y linear in s);
 - V3 = the engine's own D2625 points fed into the same formula (a consistency check on old data, not scored).
