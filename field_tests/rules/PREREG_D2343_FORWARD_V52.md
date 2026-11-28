# PREREG D2343 — Forward predictions for UFE v5.2 ("A then B" working picture), locked 28 Nov 2026
No computation in this lock: every number is taken from results already committed (D2324, D2331, D2339). Scored ONLY against data released after this commit.
**D2268 stays locked exactly as written** (model point C = 1.25e-6: P5 n_s = 0.9745, P6 r = 4.8e-4, P7 running -1.0e-3). It is not replaced; it will be
scored on its own terms and is expected to do worse on n_s. This lock is a SECOND, later entry for the changed model point.
Model point: tilt C = 8.0e-7 to 9.0e-7 (v5.1 adopted 8.0e-7, D2324; grid optimum on the full-likelihood n_s 9.0e-7, D2339); threshold weight -3 from the
crossing content (3,2)+3+2 (D2331); all else as D2268.
| # | Quantity | Our value | Scored by | Fails if |
|---|---|---|---|---|
| Q1 | n_s | 0.9698 - 0.9708 | Simons Observatory, CMB-S4-class | measured n_s outside [0.9698, 0.9708] widened by 3 sigma_new |
| Q2 | r | 4.3e-4 - 4.4e-4 | BICEP/Keck, SO, LiteBIRD | detection r > 2e-3 at >= 3 sigma (as P6); a LiteBIRD-class measurement excluding 4.3-4.4e-4 at 3 sigma |
| Q3 | running | -9.1e-4 (range -9.1e-4 to -9.6e-4) | SO/CMB-S4 + LSS | outside the range widened by 3 sigma_new |
| Q4 | alpha_s(M_Z) | 0.11751 (E_rho) - 0.11758 (E_i) — CONDITIONAL on the crossing content | next PDG/lattice world average | world average outside 0.1175 +- 3 sigma_new, IF the content is confirmed; if the content of an actual spectrum differs, Q4 is void, not passed |
| Q5 | vector-like exotics | exactly the crossing set (3,2) + 3 + 2 beyond the Standard Model at the threshold scale | spectrum computation; colliders | a spectrum of the host with a different threshold weight |
P1-P4, P8-P11 of D2268 are unchanged and carried by reference (not re-locked here).
Known weak spots carried, not hidden: term 7 (origin of the potential) ASSUMED, three routes closed (D2342); volume during the roll OPEN; dark energy
weakest (D2314a); Q4's threshold formula is by analogy; these predictions were chosen after seeing present data (post-data model, scored on future data only).
