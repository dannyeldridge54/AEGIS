# C58–C60: visible sector put on fold 467f6f7cb2fc (Potter's Wheel, cloud)
29 Nov 2026. Exploratory runs, not pre-registered: none of this counts as a locked pass. Scripts and results are in `cubemind_jobs/wheels/cloud_runs_C58_C60/`.
Geometry: P(11,11,13,5,4)[44] orientifold, O7 = D0, from C53.

## Board after C59: 31 IN / 8 EDGE / 1 OUT
- OUT: U27:hypercharge.
- EDGE, waiting on data: theta12 (JUNO), U4 D/H, U19 DH19, and U18 x3 (DESI DR3).
- EDGE, workable: U26 FW (Whitney flux unchecked) and U22 hidden_EFT.

## Results
| Run | What | Result | Light |
|---|---|---|---|
| C58a | CYTools on the Newton polytope | reflexive; h11 29, h21 17, chi 24 (= Reid counter); non-favourable, 15 non-toric classes | IN |
| C58b | O7 divisor D0 | D0^3 = 1, c2.D0 = 22, chi 23 (= C53) | IN |
| C58f | D3 room with D7s recombined into a Whitney brane | chi(Y4)/24 = (6 c2.D0 + 180 D0^3)/24 = 13 (approximate: B = X/sigma has O3 points); the SO(8) value was 8 | — |
| C58d–h | I = 3 U(3)xU(2), FW on both stacks, one Kahler point for both D-terms | toric lattice: U(3)@D3 x U(2)@D4, cost 3.5 | IN (bifundamentals) |
| C58k–l | exotics, using 1209.3740 eq. 4 (I_S,A = -/+ 1/2 int D_a D_O7 F - int D_a^2 F) | toric-only: cheapest clean budget 24.2 > 13 | superseded by C59 |
| C59a | refined ring: each Z11-cluster ray splits into 4 locally identical copies E^k (kappa x 1/4) | rank 29 = h11; sigma (k 0<->1, 2<->3) gives odd rank 10 = h11-; all intersections integral; Riemann–Roch integral | IN |
| C59b | clean families on the copies | U(3)@E16^0 (dP1) x U(2)@E15^0 (chi 7); images on disjoint copies that miss the O7, so no sym/antisym matter; cost 5.75, budget 10.4 / 13 | IN |
| C59c | hypercharge room = h11(D) - rank(H2(X)\|_D) | 0 on every copy and on D3; D2 10, D4 3, D5 15, D7 13 (clean U(3) there costs too much) | — |
| C59d | Stuckelberg cancellation across E16/E15 with extra U(1)s | 16 massless-Y splittings, all with chiral Y = +-4/3 or +-3/2 exotics; 0 exotic-free | OUT |
| C60a/d | sigma-odd B-field (half-shift on E^0 - E^1), all 32 choices | clean I = 3 cost 2.0 (U3@E17 x U2@E18); 3.0 with U3 on E15 (x U2@E16); budget 7.7 / 13 | IN |
| C60b–f | hypercharge with extra U(1)s | q_b != 0: Y = 4/3 exotics always; q_b = 0: 166 exotic-free spectra | — |
| C60i | D-terms in a necessary Kahler-cone test (J > 0 on all 105 curves where two prime divisors meet, blow-up moduli included) | 0 / 166 solvable (1110.3333 shrinking); two fluxes on a dP1 copy cannot both be J-orthogonal | OUT |
| C60k | singlet-VEV escape (sourced sign, 1110.3333 eqs 2.5–2.6) | 0 / 166 (opposite sign 88: convention check only) | OUT |
| C60j | hidden SU(N) on a k=2 copy, B' makes curly F = 0 | non-chiral, no D-term, rigid, misses visible and O7, on all 5 rays | IN |
| C60 | omega'_S from 1409.1931 eqs 2.18–2.19 | = 1 (alpha' piece; A_s S-independent since f = T); assumes the W_dS shift is small | DERIVED-COND |
| C60 | compass A (centre-out) and B (outside-in) | null both ways, loss 5.9615; board 33 IN / 8 EDGE / 1 OUT | at rest |

## C60 rotation (done; the plan as run)
- A (done): B-field lowers the visible cost, leaving tadpole room for extra U(1) stacks.
- B: hypercharge with more U(1) stacks across copies of different rays. Gate: no chiral state with a non-SM hypercharge, and tadpole within the budget.
- C: hidden sector on the k = 2 copies. B = 1/2(E^2 - E^3) makes curly F = 0, so the sector is non-chiral and has no D-term (the 1110.3333 issue is avoided).
- D: split the FW light. The visible stacks are FW-quantised (IN); the Whitney brane flux is still unchecked.
- E: derive-next items omega'_S and eps_centre.

## Caveats (for the referee)
- The copy ring assumes the four Z11 points are locally identical. Every integrality and rank check passes, but no external tool confirms it.
- The Whitney room 13 uses the smooth F-theory formula. B has O3 points.
- The bulk flux minimum 0.39(h21- + 1) = 4.68 is an estimate. The hypercharge budget depends on it.
- The Kahler point uses the toric subcone only, which is conservative.

## Status after C60: 33 IN / 8 EDGE / 1 OUT
- OUT: U27:hypercharge. All three escapes tried on the local copy model are closed (C59d, C60i, C60k).
- Open, workable:
  - Hypercharge off the local model: U(3) on D5/D7 (Y room 15/13), which needs a lower bulk-flux minimum than 0.39(h21- + 1); or vector-like pairs; or fold f3bb.
  - Whitney flux quantisation.
  - eps_centre.
  - U22 hidden_EFT from vol(E^2).
- Data waits: theta12 (JUNO), D/H x2, DESI DR3 x3.

## C61 rotation (29 Nov 2026, 20:50 CST) — board 34 IN / 8 EDGE / 1 OUT, compass null both ways
| Run | What | Result | Light |
|---|---|---|---|
| C61a | D7 tadpole: residual 8D0 - sum N(D+D') effective (prime-divisor cone, toric relations) | effective for all visible choices + hidden SU(N), N <= 5; even curve on the O7 | IN |
| C61 | U22 hidden EFT with the hidden sector placed on the LVS small cycle | Lambda/M_s = W0^(1/3) Vol^(-1/6) = 0.29; glueball ~ 1.9 M_s; IN needs Vol > 8e5 | EDGE (structural) |
| C61 | a_s = 2pi/N vs 2pi | no light changes for N = 1..5; M1/2 5.5e9 -> 6.2e10 GeV | robust |
| C61b | clean U(N) on the big divisors (full even lattice, curve-cone D-terms) | D4 1.0/brane, D7 2.25, D5 4.5, D2 none | — |
| C61c/d | U(5) GUT with Y-flux on D4/D7 | I_A even (+-2, 0, 4) wherever I_S = 0: three 10s impossible | OUT |
Next hypercharge routes: Pati–Salam / flipped SU(5) on D4/D7 (2 + 1 split); U(3)@D4 with Y-flux; fold f3bb.

## C61 part 2 (29 Nov 2026, 21:05 CST) — Pati–Salam closes hypercharge. Board 36 IN / 9 EDGE / 0 OUT; compass null, loss 1.96
| Run | What | Result | Light |
|---|---|---|---|
| C61e | Pati–Salam U(4)xU(2)LxU(2)R on the k=0 copies | 66 models; best U(4)@E17 dP1, U(2)L@E16, U(2)R@E18, beta 00010; 3 families, anomaly-free, D-terms in the curve cone, budget 9.68/13 | IN |
| C61e | hypercharge | Y = T3R + (B-L)/2 inside the non-abelian groups: massless | IN |
| C61g | Whitney sector | half-integral sigma-odd F_W cancels all Whitney chirality (was 2 + 6 fractional doublets), int F_W^2 = 0 | IN (FW) |
| C61h | U(1)s | mass rank 3: all massive | IN |
| C61 | PS Higgs and breaking fields | vector-like: needs line-bundle cohomology on the copies | EDGE |
| C61h | v6 gauge kinetic function | fold c_S = (0, 1.5, 1.0) vs v6's 9 (torus); no light changes; phi_dil 0.279 -> <= 0.046 | EDGE |

**v6 amendment candidate:** on fold 467f the visible sector is Pati–Salam on rigid dP1 copies at a Z11 point, f_i = T_i + c_i S with c_i <= 1.5, not U(3)xU(2) with f = T + 9S. The referee should check whether v6's alpha_G^-1 = 27.94 is kept (Re T_vis ~ 27–28) and how the c_i splitting enters unification.

## C62–C63 (29 Nov 2026, 21:25 CST) — board 35 IN / 9 EDGE / 1 OUT; compass null
- Data refresh: running from ACT DR6 (0.0062 +- 0.0052) moves U4:running IN -> EDGE (pred -0.001, pull 1.4). PDG 2026 m_h 125.13, m_t 172.60: Higgs and stability lights stay IN.
- N_Y,u = N_Y,d = 0 derived (Pati–Salam has no hypercharge flux).
- **Pati–Salam -> SM breaking OUT on 467f.**
  - The breaking pair (4,1,2) + (4bar,1,2bar) must be vector-like. Every curve touching a copy is one P1, so it has none.
  - The only curves that can carry it (D2–D7 g = 3; D4–D5, D5–D10..13 reducible) cost more than the room 13 or force exotics.
  - No invariant divisor is spin, so no Sp(1) stacks.
- **Fold verdict:** 467f cannot host a visible sector that reaches the SM within the D3 room. Closed: abelian, U(5) and Pati–Salam.
- Levers left: the Whitney room beyond the smooth formula (O3 points), and fold f3bb.

## C64–C65 (29 Nov 2026, 21:50 CST) — fold wheel integrated; fold f3bb run
- C64: `cubemind_jobs/wheels/fold_wheel.py`. Guardrails gate every physics light; validated 9/9 on 467f against C58–C63. Protocol E14–E18 added.
- C65 f3bb510d7d6a = P(25,10,9,11,55)[110]:
  - Guardrails all IN; room 85; 9 spin divisors.
  - Families IN (8.35 / 85); Pati–Salam 216 on the copies, plus 14 on big divisors (U4@D7, Sp(1)@D22, Sp(1)@D13, 62.85 / 85).
  - **PS -> SM breaking OUT:** D7∩D13 is one irreducible elliptic curve (toric face rule = adjunction), so a degree -3 bundle carries no vector-like pair. The only reducible placement fails parity (n_L odd forces n_R even).
- **Cross-fold finding:** on both folds the SM is blocked by the same thing, no vector-like (4,1,2) on the curve that carries the families. Next candidates: a fold whose U(4)–SU(2)_R curve is reducible with odd/odd parity, or genus >= 2.

## C72–C76 (30 Nov 2026, overnight) — library closed at stage 3/4 for Pati–Salam U(4) x Sp(1)_L x Sp(1)_R
- C72: per-cluster pairing in fold_wheel (seam 9/9). First stage-3 pass: 084cfcc067e4, U(4)@D1 x Sp(1)L@D6 x Sp(1)R@D7, genus-2 breaking curve, 3 families, budget 57.07 / 59.
- Stage 4 on it: **FAIL**. D7 tadpole (8 D_O7 - 8 D1 not effective, already for U(4) alone) and no Higgs (D6, D7 do not meet). C73: no Sp(1)_L choice fixes it.
- C74/C76: the tadpole and B-C meet gates moved ahead of the flux search; cone dualize hang fixed (lazy). All 9 remaining folds: PASS3 none.
  Only a331 (6 breaking curves) and d730 (1) reach the flux search; both fail I_S = 0 with n_R = 3 within |c| <= 2.
- **Verdict:** across the C52 stage-2 list, no fold carries PS -> SM breaking with D7 tadpole and a Higgs bidoublet. The wall is the D7 tadpole plus the D3 room.
- Open levers: (1) flux range |c| > 2 on a331/d730 (unlikely: raises the budget); (2) folds that failed stage 2 under the older single-pairing rule, re-screened with per-cluster pairing; (3) U(2)_R or SU(2)_R from a U(1)-extended stack instead of Sp(1)_R; (4) non-perturbative (F-theory, E-type) visible sectors, outside the perturbative IIB battery.
- Protocol E19: gates that depend only on stack placement (D7 tadpole, Higgs curve meet) run before any flux enumeration.
