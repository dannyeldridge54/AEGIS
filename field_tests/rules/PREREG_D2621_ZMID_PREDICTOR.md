# PREREG D2621 — Z-mid connection as a locked predictor (2026-11-29)
Source: D2619 (rule found after that run, not scored there):
  Delta N_eff(modulus) = dN - 0.134 D^(-4/3) ≈ C r (T_rh/T_R),  T_rh/T_R = sqrt(Gamma_inf/Gamma_phi)  (radiation era, T ∝ H^(1/2)).
Locked constant: C = 1.65 (D2619 values 1.63, 1.68, 1.68, 1.64). Valid domain: Gamma_phi < Gamma_inf (modulus decays after reheating).
New points (none used in D2619):
 - m3/2 in {5e12, 3e13, 3e14, 6e14} GeV at delta = 0.01;
 - m3/2 in {1e13, 1e14} at delta = 0.02 (new r).
Same engine: aegis_engine.fields.decays.observables, r from the D2614 response curve (same interpolation as D2619), mu = 0.348 m3/2 / sqrt(1.920e4) / H_inf, H0 = mu/200.
PASS: |pred/actual - 1| <= 0.10 at every point in the domain.
 Points outside the domain are reported and not scored.
FAIL otherwise; no refit of C.
Compass: V1 = predictor; V2 = engine; V3 = predictor with the matter-era gap instead (D2619's failed form), as the contrast. Report the median and spread.
