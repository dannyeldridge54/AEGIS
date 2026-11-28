# PREREG D2315 — Batch A: the untested rows that need no new data, one lock, one run (locked 28 Nov 2026 before running)
Goalpost 2 of the master checklist. Own notes and scripts read first. Each item: method and rule fixed here. Estimates are labelled ESTIMATE in the note.
- A1 (row I4) running of the running beta_s for the present potential: tools/janus_calc/core.spectra3 already returns beta_s; evaluate through the same
  path as rings.pattern at C = 1.1e-6 (best fit, D2314) and 1.25e-6. Rule: LIMIT-OK if |beta_s| < 0.02 (Planck-level sensitivity; value from memory, flagged).
- A2 (row I7) e-fold shift from a sideways axion offset: NO new run. Use the stored locked results field_tests/results/YFORK/run2.json (PREREG_YFORK2):
  N_to_end for offsets 0, 1e-6, 1e-4, 1e-3, 1e-2, 3e-2. The potential is symmetric about x = 1/2, so delta N scales as offset^2. Take
  B = max|N(dx) - N(0)| over the stored runs as a (noise-limited) bound at dx = 3e-2, scale to the physical offset 1e-4 (D2309), compare with sqrt(A_s) = 4.6e-5.
  Rule: PASS if the implied fraction of the POWER is < 1%.
- A3 (row I13) kination: status by reading v4 (WEAVE_UNIFIED_EQUATION): if v4's chain has no kination epoch the row is "not applicable to v4".
- A4 (row I18/I12) reheating scale from the inflaton's own mass at rho: m = sqrt(V_inf)/(2 M_P) with V_inf^(1/4) = 4.9e15 GeV (canonical m^2 = V_inf/4, D2271);
  gravitational-strength decay Gamma = m^3/M_P^2; T_R = (90/(pi^2 g))^(1/4) sqrt(Gamma M_P), g = 106.75. Rule: CONSISTENT if T_R is within a factor 10 of
  the adopted 8.94e8 GeV and below the gravitino box 3e9 GeV; otherwise report the mismatch.
- A5 (row J6) scalars through BBN: lightest modulus m = 2.6e5 GeV, Gamma = m^3/(4 pi M_P^2), decay temperature as in A4 with g = 10.75. Rule: PASS if > 5 MeV.
  Dark-energy field at BBN: rho_DE(today) = 2.5e-47 GeV^4 against rho_rad(T = 1 MeV) = (pi^2/30) 10.75 T^4; PASS if the ratio < 1e-3.
- A6 (row K2) which particle count sets the dark-matter mass: portal X^2 L H / M, rate Gamma ~ T^3/(4 pi^3 M^2), H = 1.66 sqrt(g) T^2/M_P (g = 106.75);
  decoupling temperature T_dec for M = 1e10, 1.84e11 (v4's M_N), 1e12 GeV, compared with the scalar masses 2.5e5-7e5 GeV. Rule: if T_dec > 7e5 GeV the
  superpartners are in the bath and the 12.8 GeV (non-supersymmetric count) is NOT self-consistent -> row becomes MISS pending a supersymmetric recount.
- A7 (rows E6, E7, E10, E16, E17, F12, F13) decoupling of the heavy scalars: size (m_W/m_scalar)^2 at m_scalar = 2.5e5 GeV. Rule: SM-equivalent if < 1e-4.
One run: tools/bridge/batch_a.py -> field_tests/results/d2315_batch_a.json. Fixes only via DEVIATIONS.
