# RESULT C392 — closing pass (lock PREREG_C392_CLOSING_PASS, deviation D1). 2 Dec 2026.

| Test | Result | Verdict |
|---|---|---|
| T1 polynomial h21_- (third count) | exact mod-p parity split of R_30: teeth quintic 101; P1 36 even / 7 odd; generic y3-even polynomial 36 / 7 (two seeds) | PASS: 36; c67's 35 was a numeric off-by-one |
| T2 Lefschetz | sieve.toric: O7 = D_y3 (chi 80) + two chi-6 components, N_O3 = 4, no O5, chi_fix = 96 in all 3 phases; L(35) = 68, L(36) = 72, L(42) = 96 | PASS for h21_- = 42 only |
| T3 vacuum at P1 | no-scale Hessian teeth rel. dev 3e-14 (kernel mass^2 = W0^2); Omega trivial on G_SL (|G_max| 6000, |G_SL| 300) so a W0 != 0 flux is allowed; the 10 quadratically massless moduli (4 poly + 6 twisted) get m = m_3/2 = 4.07e13 GeV > H_inf; T_decay ~ 9e10 GeV | CONDITIONAL: P1 is fully fixed at tree level once an explicit flux with W0 != 0 is solved inside the room |
| T4 board input | ring rebuilt with h21_- 42 (build_rings H21M_RECORD): fold_h21m 42, bulk_min 14.04 -> 16.77, room_left 88 | U26 tadpole IN, no flip |
| T5 D7 cost | D_y3: chi(O) = 8, h^{2,0} = 7; tadpole-menace bound 7/16 x 7 = 3.1 D3 units vs room_left 88 | fits (ESTIMATE) |
| T6 return half | coupled DE: C360-C364 MISS, not rerun; Lambda by scanning (geometric factor 1): log10 N_vac = 121.7 (h21_- 42, L 136), 105.5 (L 88); with the old 35: 107.3 / 93.7; need 120 | ESTIMATE: borderline - reaches 1e120 only if most of the room is bulk flux; kination absent (thread_static) so the palindrome stands |

Three independent counts now agree on h21_- = 42 (LG twisted states C387, Jacobian parity 36 + 6, toric Lefschetz chi_fix 96).
Sources: 2007.10381 eq. 2.28 (no-scale spectrum); 2112.00013 eqs. 4.1-4.3 (D7 tadpole menace, 7/16); 2406.03435, 2407.16756 (higher-order LG stabilisation, W0 = 0 case); 2406.08970 (twisted modulus enters W linearly + quadratically); Ashok-Douglas hep-th/0307049 (vacuum count).
