# PREREG D2314 — One global best fit of the whole scoreboard (locked 28 Nov 2026 before running)
Danny 11:42: fit the whole thing as well as possible at once with everything gathered. Method: one likelihood, all dials that the direction test (D2313)
showed matter, everything else held at its adopted value.
Terms: the 13 of bloom_data.json (engine values via rings.one_pass) PLUS three two-sided terms whose numbers are already in our notes:
 - m_tau: ours 1776.969 MeV (Koide, D1797 lock) vs 1776.93 +- 0.09 (PDG, D2166/D2308)
 - w0: ours -0.79 vs -0.84 +- 0.06;  wa: ours -0.36 vs -0.59 +- 0.225 (DESI DR2 + CMB + Pantheon+, arXiv:2603.25735, D2303; correlation ignored -> ESTIMATE terms)
Free dials: tilt C on the grid 0.8, 0.9, 1.0, 1.1, 1.2, 1.25, 1.3, 1.4 (x1e-6); threshold Btilde scanned -8..+2 step 0.02. Held: T_R = 8.94e8, s_m32 = 1.
Dial count for the record: 8 (bloom fitted_knobs) + C + Btilde + 2 for the dark-energy thread (slope, start) = 12.
Output: best point, ln L, every pull, number of two-sided terms within 1 and 2 sigma, list of one-sided limits satisfied, and chi2 per two-sided term.
No pass/fail rule: this is the fit card. Also report the same with Btilde fixed to 0 (the underived-threshold-free model) so both are on record.
One run; fixes only via DEVIATIONS. Result file field_tests/results/d2314_global_fit.json.
