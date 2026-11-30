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
| C60a | sigma-odd B-field (half-shift on E^0 - E^1), all 32 choices | cheapest clean I = 3 drops to cost 2.0 (U(3)@E17^0, U(2)@E18^0, beta = (0,0,0,1,0)) | in progress |

## C60 rotation (running)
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
