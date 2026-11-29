# PREREG D2625 — pattern wheel W4 applied in advance: predict the saturation edge and the knee of Delta N_eff(s) (2026-11-29)
Predictions (written before any run):
 EDGE (PW4 saturation): when the modulus dominates, all late radiation comes from its decay, split Br_a : (1 - Br_a).
  Delta N_sat = (43/7) (Br_a/(1 - Br_a)) (10.75/g*(T_end))^(1/3) = 2.858 at Z = 1, g* = 106.75.
 KNEE (PW4 knee, parameter-free Pade joining the derived slope C_A = 1.682 to the edge):
  Delta N = C_A s/(1 + C_A s/Delta N_sat); half-saturation at s_half = Delta N_sat/C_A = 1.699.
Grid: m3/2 in {1e13, 1e14} GeV x the 11 response-curve deltas 0.0247-0.6 (r from D2614, no extrapolation); s = r sqrt(Gamma_inf/Gamma_phi).
Same engine; Delta N(mod) = dN - 0.134 D^(-4/3).
Goalposts:
 G1 edge: every point with s >= 100 has |Delta N/Delta N_sat(T_end) - 1| <= 3%.
 G2 sanity: Delta N(mod) is monotone in s within each mass, and <= 1.01 Delta N_sat everywhere.
 G3 knee: s_half (log-interpolated from the engine, each mass) within +-20% of 1.699.
 G4 shape (report; tolerance 5%): the Pade form's error at every point.
