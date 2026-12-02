# RESULT C351 — explicit flux vacua with all 43 toric moduli at large complex structure: MISS
- Lock PREREG_C351 (sha 5ad2132e…), deviations D1-D2 (solver speed and step cap; progress file). Solver fluxmm.py (teeth T32); search c351_search.py; data C351_flux_vacua.json.
- Board windows measured first: W0 9.84-11.43 (record 10.0), g_s 0.1198-0.1210 (record 0.121).
- 1631 sparse flux pairs with tadpole 1..88 tried (20 min, both cores): 18 converged, every one unphysical (e^-K <= 0 or Im tau <= 0); 0 accepted inside the Kahler cone.
- Reading: at the cone tip the mirror's triple intersections are ~2e7, so LCS periods are huge and small-tadpole fluxes cannot balance them inside the cone - the LCS
  tadpole problem for many moduli (Bena, Blaback, Grana, Luest 2010.10519). Not a bug: the solver reproduces fluxvac and finds quintic vacua.
- What this leaves: W0 stays a fitted centre value (W0flux stays a switch). Ways past the wall, not tried here: vacua away from LCS (full periods with instanton corrections,
  GKZ), flux choices built to cancel the large intersections (perturbatively-flat-type ansatz adapted to W0 ~ 10), or the 6 non-toric moduli.
