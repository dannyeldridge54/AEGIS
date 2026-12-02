# Cloud derivation log, 29 Nov 2026, 15:30–16:05 CT (cloud chat; numbering C1.. is kept separate from the PC session's D-numbers)
Every round was locked (PREREG + sha256 in this folder) before computing. The branch at start was unify-bg 089cd96 (D2628).

## C1 — full-equation lens pass: PASS on all four phases
- **Phase A: 5/5 PASS.** E(ρ,3/2) = 8.89274510040 (3e-13); plateau 7.29831; aκ = π; g_s(ρ) = 2/√3; n_X/B = 11/28.
- **Phase B.** No observable is OUT at χ = 12, at either volume, for ΔN_eff 0.134 or 0.166. EDGE: ΔN_eff +1.1σ, θ12 +1.0σ, Y_p +1.3σ, D/H −1.1σ (and n_s, at the uplifted volume only).
- **Phase C.** 22 of 32 settings have zero OUT, and the only blocker anywhere is n_s. **χ 12–16 passes at both volumes.**
- **Phase D.** No unit clashes. Hubs: 𝒱 (5 pieces), Im τ (3 pieces).

## C2 — narrow U21 to the χ window
- 14 of the 773 shapes have χ ∈ {12, 14, 16}. **Two have a P² point (the hidden-stack home): e300b44ea36f (h11, h21) = (21, 15) and 59cd5a95d4a1 (25, 19).** The second has no singular curves.
- χ = 2(h11 − h21) holds for all 14.
- **U21a is stale on the board.** The χ 18 + P² candidate 0e52f78c5ce6 already has (36, 27) from D2617's counter (validated 6/6). Proposed mark: CLOSED-BY-D2617 (PC session to confirm). The χ 18 candidate passes n_s only at the uplifted volume (C1).

## C3 — the alignment law: PASS (both tests)
- **Derived:** with φ = √(2/3) ln 𝒱, an effective bond e^{β δφ²} centred on the late minimum, plus the plateau's 𝒱⁻² pull, gives **misalign = 3/(2β), at any m3/2.**
- Test 1: the six D2617 cases agree to 0.3%. Test 2: 8 new engine points agree to 0.16%.
- In that parametrisation, U6 needs β ≥ 3/(2 δ_max): 134 / 55 / 13.5 / 4.95 across the U9 window (bottom to top).

## C4 — the bond from K: PASS (3 tests)
F-term plateau V_inf ∝ e^K/K_XX̄ ∝ τ⁻³/K_XX̄.
- **No-go:** a metric that is a sum of positive powers of τ can never hold the volume, because (ln V)'' = −Var ≤ 0. 200 random metrics confirm it.
- **Closed form:** for K_XX̄ = A τ^{−n1} − B τ^{−n2} (n2 < n1 < 3), **β_eff = (3 − n1)(3 − n2)/3**. A/B sets only where the minimum sits. The symbolic identity is exact; numerics agree to 8e-8.
- **Kallosh–Linde / Antusch–Dutta–Halter** (K ⊃ −β(T+T̄)|X|², arXiv:1112.4488) is (n1, n2) = (0, −1): **β_eff = 4**, minimum at β_KL(T+T̄) = 3/4 (order one), m_T² = 6 β_eff H² = 24 H². The paper states an O(10) H² mass, which agrees.

## C5 — Kallosh–Linde inside the repo's volume engine: FAIL as locked (20 of 21), the miss in the safe direction
- The C4 potential was added to volume.V at m3/2 = 9.93e14, 1e14 and 2.72e12, with the centre offset ε in {0, ±1%, ±10%, ±30%}.
- **All 21 cases are held.** 20 of 21 match the prediction misalign = (3/2)|ln(1 + ε)| within 5%. ε = 0 gives misalign 0.
- The miss is at 9.93e14, ε = +30%: 0.340 against a predicted 0.394. The late potential pulls back when the plateau does not dominate, so the law is a conservative upper bound at the heavy end.
- **So alignment is a centring condition, not a strength condition.** β_KL must sit on 3/(8 τ_min) = 5.23e-4 (τ_min = 717) within 0.75% (m3/2 2.7e12), 1.8% (1e13), 7.7% (1e14) or 22% (9.9e14).

## Proposed board marks (for the PC session to confirm and commit)
| Row | Now on board | Proposed | Why |
|---|---|---|---|
| U5 | CONDITIONAL (β ≥ 5–10 owed) | **DERIVED-CONDITIONAL**: held for any Kallosh–Linde-type X metric, β_eff = 4, m_T = 4.9 H | C4, C5, 1112.4488. Condition: a type IIB / F-theory origin of the −β(T+T̄)\|X\|² term. In print it comes only from heterotic loops; IIB is left as future work. |
| U6 | REQUIREMENT (≤ 2–40%) | **REQUIREMENT, sharpened**: centring β_KL(T+T̄) = 3/4 within 0.75%–22% across the U9 window | C5 |
| U21a | OPEN | **CLOSED-BY-D2617** | C2 Q5 |
| U21 | OPEN | OPEN, **narrowed to 2 shapes**: 59cd5a95d4a1 (25, 19) first (no singular curves), then e300b44ea36f (21, 15) | C1 + C2 |

## Where the loop stopped (the NULL rule)
Every row that can be moved by computation from this seat has been moved. What remains needs new input:
- U2: the species-scale derivation of the plateau's form. Hourly literature checks have come back NULL before.
- U8 and U13: the F-theory description at ρ.
- U12: the magnetised-D7 Higgs metric.
- U15: a non-chiral hidden divisor on one of the two C2 shapes.
- U18: the dark-energy carrier.
- U21: building the MSSM stacks on 59cd5a95d4a1.
- U5's condition: a IIB origin for the Kallosh–Linde coupling.
Each is a construction or a literature result, not an engine run. That is where this loop ends.

## C6 — goalpost integration pass 1: 8 of 8 PASS (U1, U2, U6, U7, U8, U14, U19, U21a now wheels; 18 wheels spin)
- U2: the founding form reproduces the plateau coefficient to 7.29830 (Richardson). Why V has this form stays OPEN.
- U8: two separate couplings are confirmed: fibre 1.155 against hold 0.229 (0.220 at the uplifted volume), a ratio of about 5.
- U19: BBN is now wired to the ΔN_eff chain.
## C7 — pass 2: 7 of 7 PASS (U12, U13, U15, U16, U18, U20, U21). All 25 rows now have a wheel.
- **U13 [estimate]:** the stability bound on M_S at m_t = 172.52 is about 7e13 GeV (1σ band 5e12–1e15). Needs a two-loop run.
- **U16:** ε = √α_GUT = 0.189; CKM coefficients 1.19, 1.15, 0.56.
- **U20:** m_p ≈ 912 MeV (−2.8%, inside the 3.5% lattice error).
- **U21:** 59cd has no mirror partner in the library; e300's mirror partner is 88a3129f98f3. The library has 147 mirror pairs among 377 distinct Hodge pairs.
## C8 — literature inputs into U12 and U15: PASS
- **U15:** the P² point gives a rigid dP0 divisor on both candidates, which satisfies 1 of 4 conditions. Still owed: O(1) instanton, odd flux, no vector-like zero modes (all set by the orientifold).
- **U12:** a bulk-D7 Higgs gives cos 2β = 0 exactly at every m3/2 (tan β = 1, λ_tree = 0). The required non-degeneracy therefore needs an intersection-curve Higgs, whose metric is still open.

## C9 — corrections from the referee (REFEREE_C1_C7.md checkpoint); the builder accepts each one
- **C1 bug fixed:** the memory dropped the light labels on cache hits. They are now stored as numeric codes. Rerun: **Y_p, ΔN_eff and θ12 are EDGE in every setting** (previously reported as "none always EDGE"). OUT counts unchanged; 22 of 32 settings still pass.
- **U5:** the condition list was incomplete. It also needs (D2604) the τ-fibre plateau rewritten as the F-term of an X field. Extra caveats: K_XX̄ = 1 − 2βτ crosses zero at τ = (4/3)τ_min (ghost wall); the KL term is 75% of |X|² at the minimum, so it is not perturbative; and a natural single-power IIB metric is exactly the no-go case.
- **U6:** C5 moves the fine-tuning rather than removing it. It is carried as a **TUNING** of about 1 in 130 at m3/2 = 2.7e12 and about 1 in 4.5 at 9.9e14, not as closed.
- **U13: BROKEN as stated in C7.** The ≥2e16 anchor needs large trilinears plus a low m_t, which contradicts X_t = 0; the straight chord also overestimates a convex bound. Withdrawn pending the referee's literature number. What stands: 1e11 GeV at m_t = 173.34 with X_t = 0, which is below the U9 window → TENSION unless thresholds or a lower m_t lift it.
- **U20:** the shift is about −2.2% (Λ⁽³⁾ matching plus σ-terms), not −2.8%. Still a PASS, but it only restates the α_s pull; it is not independent.
- **U16:** "not falsified" only. Any α_GUT⁻¹ from 20 to 73 passes, and Heckman–Vafa is a local F-theory result being applied to tori (an unstated assumption).

## C10 — literature round for the open goalposts (U13 left to the referee). All [literature]; none is scored as evidence.
- **U5 (the IIB origin of the inflaton–volume coupling):** arXiv:2506.08083 (Hai, Kamal, Shamma, Shuvo, "Perturbative Kähler Moduli Inflation") couples the inflaton to the volume through τ_s + β ln τ_b in K, inside IIB perturbative LVS. **This is a IIB coupling of a new kind: logarithmic, not a power.** C4's no-go covers only power-law metrics, so a ln τ_b metric is the next thing to test for β_eff (lock first). Not cited in the repo yet.
- **U12 (Higgs split):** arXiv:1404.0817. A Higgs on an unmagnetised matter curve gets m_H² = 0 and B_H = 0, with no correction linear in flux. The split m_Hu² ≠ m_Hd² can only come from quadratic or hypercharge-flux effects (their §5.1). So U12's non-degeneracy points to **hypercharge flux on the Higgs curve.** Not cited yet.
- **U18 (dark-energy goalpost made numeric):** arXiv:2504.16337 (de Souza, Rodrigues, Alcaniz): DESI DR2 + CMB + Pantheon+ CPL best fit w0 = −0.863, wa = −0.496; thawing w = −1 + α(1+z)^−β is preferred (α ≈ 0.11–0.16, β ≈ 6–10). **The repo's reverse thread (D1638 best) has w0 = −0.789, wa = −0.355:** the same quadrant, about +0.07 in w0 and +0.14 in wa from that best fit (≈1σ by eye; [estimate], needs the real DESI posterior, as SPACE_HUNT already plans). The carrier is still open.
- **U8 (two couplings):** arXiv:2407.20788 (Chen, Lou, Wang). At τ = e^{iπ/3} the F-theory side is strongly coupled, but the heterotic dual is weakly coupled for a suitable base volume. **A weakly coupled dual description exists,** which supports reading U8 as a description gap. Not cited yet.
- **U21 / U15 (the construction template):** arXiv:0811.4599 (Collinucci, Kreuzer, Mayrhofer, Walliser): explicit h11 = 4 Swiss-cheese chiral models. The E3 sits on one small del Pezzo divisor, the MSSM-like D7 stacks on two others, plus a hidden Whitney brane for tadpoles. Constraints: Freed–Witten half-integral flux, no chiral E3–D7 intersection, the Kähler cone, D-terms. CP² divisors are confirmed del Pezzo, but not every rigid small cycle is. **Template for 59cd / e300 (h11 = 25, 21): pick 3 small rigid divisors (one dP for the E3, two for the stacks) and check those four constraints.** Not cited yet.

## C11 — a logarithmic coupling holds the volume: PASS (T1 exact symbolic, T2 four numeric cases to 4e-7)
- For K_XX̄ = (c + b ln τ)^q with b < 0: the minimum sits at c + b ln τ = −qb/3, and **β_eff = 3/q** (independent of b and c). There is no hold for q < 0.
- It holds (β_eff ≥ 1.5) for 0 < q ≤ 2, and q = 3/4 gives the KL value 4.
- **This is a second route for U5.** The log form is the IIB perturbative-LVS type (2506.08083's τ_s + β ln τ_b); KL has only a heterotic origin in print.
- Still owed: confirm that 2506.08083's coupling enters an X F-term metric in exactly this form [literature, unverified], plus the D2604 requirement that the plateau be written as an X F-term.

## C12 — the referee's final report (REFEREE_C1_C7.md), accepted
- **U13: BROKEN, and the corrected reading is worse for the model.**
  - With tan β = 1 the bound is essentially where the SM Higgs quartic hits zero: about 10^11.0–11.3 GeV at m_t = 172.52. This is the Buttazzo fit (1307.3536), recalled from memory by the referee; to be checked against the paper. arXiv:2609.28740 places the zero at 1e9–1e12 GeV.
  - **If M_S ≈ m3/2, the whole U9 gravitino window (2.7e12–9.9e14) is excluded.** This agrees with the repo's own 1706.00013 note (a degenerate spectrum works only near 1e10).
  - U13 → **TENSION.** The way out is soft masses ≲ 1e11 GeV below m3/2 (sequestering), checked with a two-loop matching run. M_S = m3/2 was an unstated assumption in C7.
- **U5: conflict with the repo.** The KL hold gives m_T = 4.9 H = 2.4e13 GeV (H_inf = 4.96e12). That passes D2604's m ≥ 3H but is below v6 §6's 5e13 GeV hold requirement (D2603). The two notes need reconciling.
- **U20:** the corrected shift is about −1.8% to −2.3% (Λ⁽³⁾ with two-loop thresholds; the quark-mass part does not scale). PASS stands, but it is not independent.
- **Confirmed:** C4's algebra, E(ρ), the n_s values, and the C6 rerun (48/48 identical). The C1 bug is fixed in C9.
- **Reproducibility:** c6_pass1.py and fix_run.py rewrite files on every run; rerun from a copy.

## C13 — the fold candidates built on the wheel from their polynomials: V PASS 8/8
- My own Reid counter reproduces h11 for six textbook shapes and both candidates (25, 21). The first version missed line endpoints on X; this was fixed and recorded.
- **59cd5a95d4a1**, W = x0⁵x1 + x1¹² + x2³x3 + x3²x4 + x4¹⁰. Divisors: 12 over the ℤ27 point, 10 over the ℤ11 rational curve, **2 P² (dP0)** over two ℤ3 points.
- **e300b44ea36f**, W = x0⁵x1 + x1³ + x2³x3 + x3⁶x4 + x4¹⁰. Divisors: 8 + 2 + 2 + 1 (curve) + 3 + **4 P²**.
- **Symmetries.** The invertible polynomials have no σ with σ*Ω = −Ω. 59cd's one flip (x2, x3) preserves Ω (O5 type); e300 has none.
- **BHK mirrors.** Dual charges sum to 1 in both cases; |G^T| = 60 (59cd) and 45 (e300).
## C14 — single-flip O7 orientifolds in the candidates' families: quasi-smooth test V PASS 9/9; result NONE
- All 10 single flips force a singular member, for both P² candidates.
## C15 — wide scan (single + triple flips, all 15 shapes with χ 12–18)
- **The P² shapes (59cd, e300) have no O7 at all.**
- **Seven shapes do have quasi-smooth O7 involutions:** d7141c5b52c9, d41d93e6ced7, 05e9f3341f91, d2b32128761b, db7872918577, c9d8b18b345d, fbfa7d4cccaa.
- Four shapes skipped (odd number of odd weights: d0f026f98428, 8569b789782b, 2201558dbfee, 0e52f78c5ce6).
## C16 — rigid divisors on the O7 shapes (Reid counter, h11 checks 7/7)
- Every O7 shape carries 18–30 rigid point-divisors. Off a given O7, 5–16 are free, except 05e9 with O7 at x3 = 0, which has 0.
- **New leading U21 candidate: d2b32128761b** (χ 12, (22, 16), the fewest moduli). Both of its O7 choices (x0 = 0, x4 = 0) leave 5 rigid divisors free for the E3 (U15) and the stacks.
- **Trade-off made explicit.** The P² point was the board's "hidden-stack home", but no P² shape admits the orientifold. U15 needs a rigid divisor, not specifically a P², and the O7 shapes provide rigid toric ones.
- **Owed for the PC session:** which of the 5 are del Pezzo, the O7 tadpole, the Freed–Witten flux, and chiral intersections (the 0811.4599 checklist).

## C17 — roadmap rung 1 (U13): A PASS; U13 moves from TENSION to CONDITIONAL on sequestering
- Buttazzo fit (1307.3536) at m_h 125.20, m_t 172.52, α_s 0.1180: log10 Λ_V = 10.18 (Λ_λ ≈ 10^10.48), matching arXiv:2609.28740 (zero at 10^(10.5 ± 0.7); 2σ 1.1e9–8.4e11 GeV).
- Soft mass M_S = m3/2 · s, with 𝒱 = 1.92e4:

| s | U9 window (2.7e12–9.9e14) |
|---|---|
| 1 | all OUT |
| 𝒱^−1/2 | IN at 2.7e12; EDGE up to 1e14; OUT at 9.9e14 (allowed up to m3/2 4.4e12 central, 1.2e14 at 2σ) |
| 𝒱^−1 | IN up to 1e14; EDGE (1σ) at 9.9e14 (allowed up to 6.1e14 central) |

- 0906.3297 (Blumenhagen, Conlon, Krippendorf, Moster, Quevedo): LVS brane soft terms are suppressed by at least 𝒱^−1/2 relative to m3/2, possibly 𝒱^−1.
- **Requirement:** strong sequestering (M_P/𝒱²). With only 𝒱^−1/2, the window shrinks to m3/2 ≲ 1e14.
- **Feeds:** gauginos scale the same way, so the 0.687 TeV wino must be re-derived under sequestering.

## C18 — roadmap rung 2 (U5 hold-mass "conflict"): RESOLVED, no contradiction [derived from C5 + the repo notes]
- D2603's m ≳ 10 H (5e13 GeV) is the condition for the LATE two-term potential's shallow barrier (b = 2.4e-4) to survive the inflation push. It applies to a stabiliser added on top of the late potential.
- Route 1 (KL, D2604) builds the minimum into V_inf itself: m_T² = 24 H² (C4).
- C5 ran the full late potential plus V_inf(KL) and found the minimum held in **21 of 21 cases across the whole window**, down to m3/2 = 2.7e12, far below D2603's 1.55e16.
- On the large-volume side the X metric's zero (τ = (4/3)τ_min) sends V_inf → +∞. That wall blocks decompactification; it is also where the EFT ends, which is a caveat. Quantum kicks H/2π ≈ 3e-7 M_P are negligible against the 0.35 M_P distance to the wall.
- Board: the U5 "5e13" line belongs to Routes 2/3, not Route 1.

## C19 — roadmap rung 3 (U5 plateau as an X F-term): REDUCED to one named object [derived, algebraic]
- E(τ,3/2) is non-holomorphic, so |∂_X W|² with holomorphic W cannot produce (4/9)y²|∇ln E|². The fibre dependence has to sit in K.
- Take K_XX̄ = h(τ_b) · g(S, S̄) with g = [(4/9) y² |∇ ln E|²]^−1 and a constant F_X. Then V_inf = e^K |F_X|²/(h g) reproduces v6's plateau exactly, and the volume factor h is untouched, so **C4, C5 and C11 carry over unchanged** (the product separates).
- What remains open is one object: **an X Kähler metric ∝ 1/|∇ ln E(S)|²**. The natural place to look is the species-scale literature (2407.12081, 2411.08467: Λ_sp is built from the same E); this is also U2's open question, so rungs 3 and 10 merge.

## C20 — roadmap rung 5 (U21/U15): divisor types on d2b32128761b (one fine Delaunay resolution; other phases may differ)
- **Validation.** (1/3)(1,1,1) → P² ✓. (1/5)(1,1,3) → P² + F3 ✓ (the known resolution). (1/7)(1,2,4) → three rigid Hirzebruch-type surfaces.
- **O7 at x0 = 0.** The Z11 point (1/11)(1,4,6) gives 5 rigid divisors, matching Reid's count of 5. **One is dP1** (b = 0, 1, 0, −1); four are not del Pezzo (Hirzebruch-type, with b down to −4).
- **O7 at x4 = 0.** The 5 Z6 points (1/6)(5,4,3) give one divisor each (count matches). Each has k = 5 with a −2 curve, so it is **rigid but not del Pezzo.**
- **Flag.** At the Z16 point (stratum x1, which neither O7 choice needs), my resolution finds 7 interior divisors against Reid's 6. This is unresolved and does not touch the divisors used here.
- **Pick for the construction: O7 at x0 = 0, with the E3 on the dP1 at the Z11 point.** This is the 0811.4599 template.
- **Still owed:** the O7 tadpole, Freed–Witten flux, chiral E3–D7 intersections, and the MSSM stacks on two further small divisors.

## C21 — (a) the wino against the current window: the 0.687 TeV wino is STALE for the high-scale branch; (b) the reverse thread against DESI DR2 [estimate]
(a)
- AMSB check: (g2²/16π²) × 2.6e5 = 696 GeV, which reproduces v5 row 17 (m3/2 = 2.6e5 GeV, the low-scale chain).
- Across the current U9 window (2.7e12–9.9e14): s = 1 gives 7e9–3e12 GeV; 𝒱^−1/2 gives 5e7–2e10; 𝒱^−1 gives 4e5–1.4e8.
- Reaching 0.687 TeV needs an extra m_wino/m3/2 suppression of 9.4e-8 (window bottom) to 2.6e-10 (top), which sits between 𝒱^−1.6 and 𝒱^−2.2 and would be a tuned exponent.
- **So the "0.687 TeV wino share", one of v6's three distinctive predictions, is not produced by the current high-scale branch.** The repo engine's wino term is a fixed input from the old chain, so C1's IN light for the wino does not test the current window. The v6 ΔN_eff-vs-wino tension inherits the same staleness.
- **For the PC session:** decide between restoring a low-scale branch and re-deriving the LSP / dark-matter story at high scale.

(b)
- Gaussian with an assumed correlation ρ (−0.8 / −0.9; the real value was not in the fetched text). Thread (−0.789, −0.355) against DESI DR2 + CMB:
  - +Pantheon+ (−0.838 ± 0.055, −0.62 +0.22/−0.19): thread off by 2.9σ / 4.3σ; ΛCDM by 2.6σ / 2.5σ.
  - +Union3 (−0.667 ± 0.088, −1.09 +0.31/−0.27): thread off by 2.0σ / 2.5σ; ΛCDM by 3.4σ.
- The thread's w0 and wa are both high, against the negative correlation, so the result depends strongly on ρ. Replace with the real chains (as SPACE_HUNT plans).

## C22 — U12 Higgs split [literature, 1404.0817 §5.1–5.2]
- Soft masses shift linearly with hypercharge flux N_Y by tens of percent (example: sleptons and H_d 25–35% below). The H_u mass does not depend on the sign of N_Y.
- **H_u and H_d sit on different matter curves, so they can feel different hypercharge flux. That makes m_Hu² ≠ m_Hd² (tan β ≠ 1) natural.** The μ-term then needs the two curves to overlap, or a non-perturbative source (the paper suggests an SU(7) point with a singlet).
- U12 → OPEN, with a mechanism. Owed: which curves on d2b3 host H_u and H_d, and their N_Y.

## C23 — rungs 3/10 (U2 + plateau as an F-term): WALL, with the mapping made exact [literature + derived]
- The UFE form V ∝ y²|∇ ln E(τ,3/2)|² is the Casas–Ibáñez proposal (2407.12081: V = μ² M_P² G^{ττ̄} ∂ ln Λ_sp ∂̄ ln Λ_sp) with the IIB species scale Λ⁶ = 1/E_{3/2} (2310.07708). **The repo already has this** (DERIVATION_LOG l.3067; D2373); nothing new on the identification.
- C19's supergravity embedding maps onto D2373's one open exponent: K_XX̄ ∝ u^−p with u = |∇ ln E|² gives V ∝ u^p, and the UFE / Casas–Ibáñez case is p = 1.
- **Wall:** nothing in hand fixes p = 1. The proposal is swampland-motivated, not derived in supergravity. Rungs 3 and 10 stay OPEN, as one exponent.

## C24 — full sweep of the live board (960 settings, 7 s; memory 23,574 hits / 451 misses)
- **Core pass (no OUT apart from DE and the wino): 459 of 960.** Every χ 8–22 and every sequestering p 0.5–2 appear, at both volumes, with m3/2 5e12–5e14.
- Blockers: n_s at the wrong χ for the volume (300); stability (72, at weak sequestering); Y_p / D/H (192); the window edge (96, from grid rounding at 2.72e12).
- **Sequestering needed across the U9 window [derived]:** stability needs p ≥ 0.46 (m3/2 2.7e12) up to 1.05 (9.9e14). The 0.687 TeV wino needs p = 1.64–2.24.
- **Wino island:** at p_wino, M_S = m_wino/0.0027 ≈ 250 TeV. Mini-split (1210.0555) says m_h = 125 there needs tan β ≈ 2–3 (cos 2β 0.6–0.8), a large H_u/H_d split, well beyond the tens-of-percent hypercharge shifts of 1404.0817. Published LVS sequestering reaches p ≈ 1 at most (M_P/𝒱² ≈ m3/2/𝒱 here, 0906.3297), not 1.6–2.2.
- **Verdict: the 0.687 TeV wino is not reachable with known mechanisms on the high-scale branch** (it stays STALE). The rest of the board has a large passing region.

## C26 — the Riemann zeros as resonances of the UFE's own surface: S1 PASS, S2 PASS (bridge built; RH not proved)
- **S1:** averaging our engine's E(x+iy, s) over x and solving at two heights gives the scattering ratio φ(s) = √π Γ(s−½) ζ(2s−1)/(Γ(s) ζ(2s)) to 1e-31 at s = 0.75, 1.5, 2 and 0.8+3i.
  - Caveat: the engine builds E from the Chowla–Selberg form, which contains that constant term by construction. S1 confirms the wheel's structure; it is not an independent theorem check.
- **S2:** φ has simple poles at s = ρ_k/2 for the first three zeros (|φ| grows ×100.02 per ×100 approach). The Riemann zeros are the scattering resonances of SL(2,Z)\H, the surface the UFE field lives on (Faddeev–Pavlov; the Lax–Phillips approach to RH).
- **Combined with the knot identity** (E(ρ,s) = (√3/2)^s · 6ζ(s) L(s, χ−3), on the repo's prize board): the zeros of ζ and of L(s, χ−3) set both the UFE knot and the surface's resonances.
- **Next (not yet run):** the operator side.
  - (1) The Laplacian's discrete spectrum on the modular surface (Maass cusp forms; first eigenvalue r ≈ 9.5337, Hejhal's method) put on the wheel.
  - (2) The Lax–Phillips semigroup: RH ⇔ a statement about its spectrum; set out exactly which statement, and what the wheel could test.
  - (3) The de Bruijn–Newman heat-flow form (Λ ≥ 0 proven by Rodgers–Tao 2018; RH ⇔ Λ = 0).

## C27 — the first 500 Riemann zeros on the wheel, folded into shapes and catalogued (86 s; locked first)
- **L1 spacing geometry:** KS distance to GUE 0.050, to Poisson 0.331. The zeros carry random-matrix rigidity (Montgomery–Odlyzko), seen directly.
- **L3 the primes rebuilt from the zeros:** the 12 strongest peaks of −Σ cos(t_k u) sit at ln 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41 (score 12/12). Control max 0.83 (40 Poisson + GUE controls); p = 0.024. **PASS:** this is the explicit-formula link from zeros to primes, recovered on the wheel.
- **Polygon catalog (windows of n = 3–8 zeros wrapped once around a circle; solid = R_n ≥ 0.95):**

| n | Solid | Poisson | GUE | Light |
|---|---|---|---|---|
| 3 | 12 / 497 | 11–30 | 9–38 | OUT |
| 4–8 | 0 | 0–9 | 0–12 | OUT |

  - The most regular shapes are logged: triangle at zero #342 (t = 601.6, R = 0.994); square and pentagon at zero #207 (R 0.949, 0.925); hexagon at zero #370 (R 0.881).
  - **This fold finds no coherent polygons beyond chance.** The zeros' geometry is in their spacing statistics and their link to the primes, not in this polygon wrap.
- **Next lenses to try (not run):** folding by the primes (the angles t_k ln p mod 2π for small p); the 2D Hodge-style plane (t_k, spacing); higher zeros (10⁶+, from Odlyzko's tables) where GUE is sharper.

## C28 — the reverse strand: primes → zeros, quantified (locked first)
- F_X(t) = −Σ_{n≤X} Λ(n) n^−½ cos(t ln n); a zero counts as located if a peak lies within 0.15 of the local spacing. Covers all 79 zeros below t = 200.

| X | Prime powers | Located | Position error (fraction of a spacing) | Control max | p |
|---|---|---|---|---|---|
| 1e2 | 35 | 92% | 0.033 | 54% | 0.048 |
| 1e3 | 193 | 100% | 0.021 | 76% | 0.048 |
| 1e4 | 1,280 | 100% | 0.015 | 97% | 0.048 |
| 1e5 | 9,700 | 100% | 0.022 | 100% | 0.33 |

- At 1e5 the lens saturates: the peaks are so dense that the controls hit everything. The clean range is X ≤ 1e4.
- **Both strands are now quantified:** 500 zeros → primes up to 41 (C27, 12/12); primes ≤ 100 → 92% of the zeros below 200 (C28). These "how much of one strand rebuilds the other" counts are the numbers to catalogue across heights to get the scaling laws.
- **Next:** repeat at higher heights (zeros near 10⁴–10⁶), and fold by the primes (the phases t_k ln p mod 2π) to catalogue shapes on the prime wheels.

## C29 — prime wheels and high-zero scaling (locked first)
- **A. Low zeros (1–500):** every prime and prime power leans toward π (2: −4.9σ, 3: −6.9σ, 5: −7.2σ, 7: −6.6σ, 11: −5.8σ, 13: −6.2σ; 4, 8, 9: −2.0 to −3.4σ). The non-prime-powers 6, 10, 12 show none (±0.1σ). The wheels separate primes from composites by shape alone.
  - **FAIL as locked on 5 rows:** the locked prediction used the mean of 1/ln(t/2πe) over the zeros, so every lean came out 0.74× predicted, the same constant ratio on all rows.
  - The correct Landau normalisation, 1/ln(T/2πe) at the top height (post-hoc, NOT locked), matches within 1–3% on all 12 rows (n = 2: −0.1269 measured vs −0.1270).
- **B. High zeros (10000–10199, t ≈ 9.9e3):** leans 2: −0.058, 3: −0.089, 4: −0.054, 6: +0.006. Consistent with the local Landau form (−0.067, −0.086, −0.047, 0) within the 200-zero noise.
  - **Primes → zeros up high:** X = 100 locates 20% (92% at the bottom); X = 1000 locates 52%. **More primes are needed as the height grows** (a scaling number for the catalogue).
- **Interpretation (Danny's "pass-through" picture = von Mangoldt):** prime powers lie on one prime axis and carry Λ = ln p; composites lie between axes and carry 0. The Euler product is one factor per prime axis, each twisting at rate ln p. Re s = ½ is the mirror line of s ↔ 1 − s. At the UFE knot ρ the lattice is Z[ω]: p ≡ 1 (mod 3) splits into two axes, p ≡ 2 stays one, 3 ramifies, and ζ_K = ζ · L(χ−3) counts them.
- **Next:** spin the Euler product of prime axes along Re s = ½ (and the Z[ω] version) and score its dips against the zeros, with controls.

## C30 — Wheel Core v7 (memory and scale) and the prime-axis product (locked first)
- **M1 symbols:** 700 zeros as compressed symbols take 4.4 kB, against 13.4 kB as JSON (3.05×). The zero bank round trip is exact. The whole store (zeros + sieve to 1e6) holds 4.0 MB in 0.29 MB (13.7×).
- **M2 streaming:** Σ over 78,734 prime powers on 500 points peaks at 153 MB streamed vs 601 MB naive (identical to 1e-9). Smaller chunks give a lower peak.
- **M3 lazy families:** 100,000 prime-axis wheels requested, at most 4,096 held at once.
- **E prime axes:** log|Π_{p≤X} (1 − p^{−½−it})^{−1}| on the critical line; minima vs the 79 zeros below 200:

| X | Prime axes | Located | Dips | Random-odd-integer control max |
|---|---|---|---|---|
| 100 | 25 | 90% | 104 | 77% |
| 1,000 | 168 | 100% | 151 | 77% |
| 10,000 | 1,229 | 100% | 219 | 84% |

  - **PASS: the prime axes beat every control.** The truncated product also creates extra dips; it does not converge on the line (Gonek–Hughes–Keating).
- **Files:** wheel_core.py (SymbolStore, ZeroBank, WheelFamily, stream_sum, von_mangoldt) and symbols.sqlite.
- **Next:** the Z[ω] (hexagonal, UFE knot) version, with split primes as two axes, against the zeros of ζ and of L(s, χ−3); then the operator test.
C33 found finder bugs: close pairs missed on coarse grids (5229.198/5229.242), one unconverged root (5321.536). Finder v2: dip hunt + full convergence + half-open segments.

## C31 — Wheel Core v8 speedups (PREREG 071c6f6b)
- S1 fast wave sums (finufft): PASS. 78,734 prime terms x 1e5 points: 6,481x faster, rel err 1.3e-10; 9,700 terms 1,024x; 500 zeros 34x.
- S2 Riemann-Siegel zero finder: FAIL as locked (marginal): 1..500 all found, err 9.8e-5 at t<100 (pass), 1.15e-6 at t>=100 (bar 1e-6).
  At 1e4 matched to 4.3e-10; ~10,000x faster per zero than mpmath. The "201 vs 200" was the harness margin catching true zero #10200.
  Run-1 bugs (grid step, 0/0, NameError) logged as FAIL and fixed.
- S3 gap storage: FAIL as locked: 1.70x smaller (bar 2x), round trip 5e-10 exact. At 1e-9 resolution gaps are near their entropy limit.
## C32 — Mersenne wheel (PREREG 0274b48a)
- M1 PASS: LL over all 2,262 prime p <= 20000 found exactly the 24 known exponents, 83 s on 2 cores.
- M2 PASS: Wagstaff slope 0.531 vs 1/e^gamma = 0.5615 (-5.4%).
- M3 FAIL as locked: trial factoring (k<=2000) removed 45% of composites (bar 50%).
## C33 — do more wheels speed it up? (PREREG d9d534cd)
- E1 FAIL as locked: on one core, splitting into 1..32 segment wheels gave 1.02x; on 2 cores 1.8x; from cache ~800x.
  Zero sets disagreed at seams -> exposed finder bugs: missed close pairs (5229.198/5229.242, gap 0.044) and an unconverged root.
  Finder v2 (post-hoc fix): same-sign |Z| dip hunt (x32 zoom) + polish to convergence. Now K=1,2,8,32 all give 22,491 zeros on
  [14,20000], agreeing to 7e-11; old finder had missed 4. idx 10000-10199 match 4.3e-10; count vs smooth N(T): -0.41 (|S|<1, consistent).
  v2 cost 3.2 s (K=1) vs 2.6 s (K=8): 1.23x from segment wheels.
- E2 PASS: Mersenne prefilter wheels (p<=8000): kmax 2000 is 1.70x faster than no prefilter, identical IN sets.

## C34 — prime shape wheels (PREREG a8c84c9d)
- G1 PASS: own segmented sieve, pi(1e9)=50,847,534 exact in 5 s. Shapes vs Hardy-Littlewood: twins 3,424,506 (-0.023%), triplet A 379,508 (-0.078%),
  triplet B 379,748 (-0.014%), quadruplets 28,388 (-0.031%). HL constants computed: 1.320324, 2.858249, 2.858249, 4.151181.
- G2 FAIL as locked (bar badly set): spokes even to 0.004%/0.015%/0.077% for W=6/30/210; W=2310 0.50%, W=30030 2.16% max dev, which is ~2 counting-noise sd
  (expected for a max over 480/5760 spokes) -> consistent with even filling; the 1% bar ignored counting noise.
- G3 PASS: quadruplet hunt by spokes mod 210 + 9,592 sieve wheels + MR(25): 1e15: 299 vs 291.7 (+0.4 sd, 0.09 s); 1e30: 188 vs 182.3 (+0.4 sd, 0.5 s);
  1e50: 20 vs 23.6 (-0.7 sd, 0.7 s, 23,330 of 1e9 numbers tested). Full lists in C34_results.json.

## C35 — exponent wheel k*2^n +- 1 (PREREG b925073b), module exponent_wheel.py
- V1 PASS: n=200, odd k<=2e5: 13 twins == brute force; 0 proof mismatches; sieve cut 100,000 k to 1,448 in 3 ms.
- V2 PASS: 3*2^n+1, n<=1500: 19 exponents == brute force (note: n=1, N=7, is added by hand because the sieve strikes N=q itself).
- V3 PASS: covering detector re-derived 78557 {3,5,7,13,19,37,73} period 36; 271129 and 509203 {3,5,7,13,17,241} period 24; 0 false flags.
- V4 PASS: Gerbicz checkpoints caught 20/20 injected faults, rolled back to the correct verdict; 0 false alarms in 20 clean runs.
- H: n=3000, odd k<=6e6. Sieve stages to B=3e7 (break-even NOT reached: 596 removals/s vs 91 tests/s -> deeper sieve still pays).
  8,441 candidates tested in 50 s on 2 cores. Guardrail PASS: 120 proven + side primes vs 124.5 expected (-0.4 sd).
  PROVEN TWIN PRIMES (910 digits, Proth + LLR, each notch-rechecked with independent witnesses):
  1298973*2^3000 +- 1, 1383837*2^3000 +- 1, 4215393*2^3000 +- 1 (1.8 expected).
## C36 — the lens over existing numbers (PREREG 14904296)
- L1 IN (Mersenne exponents = 1 mod 4: 0.63 vs model 0.34-0.69). L2 IN (spacing KS 0.090 inside 0.051-0.244). L3 IN at band edge
  (9 near powers of 2: 3,5,7,13,17,19,31,61,127 - all tiny; band 3-9). L5 IN (3*2^n+1 spacing and parity).
  => no hidden pattern in the known special numbers beyond the random (Wagstaff) model.
- L4 measured: Chebyshev bias to 1e9: 3 mod 4 leads at 99.98% of sample points (lead 551 at 1e9); 2 mod 3 leads at 100% (lead 2,106).
  This one is a REAL pattern, and it is driven by zeros of L-functions -> natural bridge to the zero wheel.

## C37 — compiled deep sieve + L(s,chi_-4) zeros predict Chebyshev's bias (PREREG 7031ce3c)
- D1 FAIL as locked: numba sieve identical survivors (8,441) but 3.8x faster (bar 10x); its timing includes generating its own primes.
- D2 PASS: deep sieve to B=1e9 in 26.5 s: 5,789 survivors (5,826 predicted); all 3 known 910-digit twins survive.
  Break-even at B ~ 1.68e8 (removal rate falls below 2 cores' test rate) -> optimal depth for n=3000 is ~1.7e8, not 1e9.
- Z1 PASS: 289 zeros of L(s,chi_-4) on (0,400] (smooth count 288.9); first 6.020948904697597.
- Z2 FAIL as locked (sign error in MY prereg formula): prediction had the oscillating sum with a minus; result r = -0.981
  (controls max |r| 0.58). Derivation: pi(x,chi) ln x ~ theta(x,chi) = psi(x,chi) - sqrt(x) - ..., psi(x,chi) = -sum x^rho/rho
  => pi(x;4,3)-pi(x;4,1) ~ (sqrt x/ln x)[1 + sum x^(i gamma)/rho]. Post-hoc corrected: r = +0.977, rms 0.21, of which 0.18 is a
  constant offset (second-order pi-vs-li / prime-power terms); rms about the offset 0.09. lfunction_wheel.py fixed.
  => 289 L-function zeros reproduce the prime race curve to 1e9: a primes <-> zeros bridge both ways.

## C38 — Birch & Swinnerton-Dyer on the wheel (PREREG 7a90c68f), module bsd_wheel.py
- E0 PASS: modularity: theta-ratio w = +-1 to <=1.6e-14 for all 6 curves, w = (-1)^rank. a_p match recalled q-expansions (11a1, 37a1).
- E1 PASS: Sato-Tate: 37a1 a_p/2sqrt(p), p<2e5, vs semicircle KS p = 0.75; 32a (CM): a_p = 0 exactly iff p = 3 mod 4.
- E2 PASS: original BSD product slope (X 1e3..2e5): 0.022, 1.127, 2.007, 3.037, 4.259 for ranks 0..4.
- E3 PASS: analytic rank = algebraic rank for ranks 0..4. L(11a1,1)=0.2538418609, L'(37a1,1)=0.3059997738 (match literature to 10 digits),
  L''(389a1,1)/2!=0.7593165003, L'''(5077a1,1)/3!=1.7318499001, L''''(234446a1,1)/4!=8.9438473959; vanishing lower derivatives |.|<=7e-15.
  Caveat: ranks are the published algebraic ranks; we did not find the rational points ourselves (next: point search + full strong-BSD formula).
- Literature: murmurations (He-Lee-Oliver-Pozdnyakov 2204.10140; case study 2603.09680), strong BSD for infinite twist families
  (Banwait-Huang 2601.16044, after Burungale-Skinner-Tian-Wan), Navier-Stokes unstable singularities (2509.14185).

## C39 — Yang-Mills mass gap on the wheel, SU(2) lattice (PREREG d63fc5ac), module ym_wheel.py — all 7 lights IN
- YM1 gauge invariance exact; YM2 beta=0.5 P=0.1232 vs I2/I1=0.1237; YM3 P(2.3,2.4,2.5)=0.6024, 0.6302, 0.6526 vs 0.6024, 0.6300, 0.6522.
- YM4 Creutz chi(2,2), chi(3,3): beta 2.3: 0.318+-0.001, 0.217+-0.002; 2.4: 0.251+-0.001, 0.145+-0.002 (area law, sigma>0).
- YM5 8^3x4 Polyakov |L|: 0.0317 (beta 2.1) -> 0.3604 (beta 2.6), x11.4.
- YM6 0++ glueball, 8^3x16, beta 2.3, APE x4: C(t)=19.76, 4.50, 1.39, 0.53, 0.28; a m_eff = 1.481+-0.027, 1.176+-0.110, 0.956+-0.227
  -> gap > 0 at >10 sd. m/sqrt(chi33) = 2.52; chi(3,3) overestimates sigma (Coulomb); with literature sigma a^2 ~0.136, ~3.2 (continuum ~3.7).
  m_eff still falling: plateau not reached (needs larger lattice / variational basis).
- YM7 sigma ratio 2.3/2.4 = 1.50 vs two-loop 1.65 (within 30%).
- Bridge to UFE: hidden sector U15 is a confining YM on a D7 (f_hid = T_hid + S); lattice ratios (m_G/sqrt sigma, T_c/sqrt sigma) + UFE scale -> hidden glueballs.

## C40 — step back over the UFE board (PREREG 47294044)
- Sweep anatomy (960): wino + both DESI lights OUT everywhere; U4 dNeff/Yp/DH/theta12 EDGE everywhere; stability 61% set by p; BBN/U9 by m3/2.
- F1 PASS: on the line p = ln(0.0027 m32/687)/ln Vol, wino = 0.681 TeV IN with no OUT but DESI for m3/2 = 7.9e12 .. 5.8e14 (10/12 points).
  BUT p = 1.75-2.19 there, while published sequestered LVS (1409.1931; 0906.3297) gives M_1/2 ~ m3/2/V (p = 1) in both split and MSSM-like cases.
  => the wino conflict reduces to the p wall: keep 0.687 TeV (needs an unpublished V^-2 mechanism) or retire it on the high-scale branch (DECISION: Danny).
- F2: dN_base alone moves U4 dNeff/Yp/DH and U19 (see-saw: <=0.06 -> dNeff, Yp IN, DH EDGE; 0.2 -> DH IN, dNeff EDGE; no value makes all IN);
  delta moves only U19 DH; rho_w/w0/wa move only U18 (rho_w = 0 -> Pantheon+ IN, Union3 OUT); T_rh, sigma_rt, eps_centre move none of these.
  theta12 EDGE moved by no scanned dial -> structural; next: inspect the flavour engine input that sets it.
- F3 whole: 14 lights IN at every F1/F2 setting: U13 stability, U16 pattern, U20 proton, U4 alpha_drift, alpha_s, delta_CP, gluino, m_bb, proton, r, running, sum_mnu, wino(U4), U9 window.

## C41 — the wino's string connections (PREREG ba202c6d) — a map, no pass bar
- Pieces at m3/2=1e14, Vol=1.92e4: Weyl-anomaly A = 1.39e7 GeV (board's wino); tree dS piece A' = c*4.1e9; dilaton (f_vis = T_vis + 9S) D = c_S*1.05e10;
  Higgsino threshold T = (g^2/16pi^2) mu sin2b f(mA/mu) ~ 1.4e7 scale (same size as A, either sign).
- 0.687 TeV only via A-T cancellation, only for m3/2 <= ~3e13 (none at >= 9.4e13): P(band) = 7.5e-6, 2.5e-6, 1.0e-6 at m3/2 = 2.7e12, 8.9e12, 2.9e13;
  cancellation depth 1.9e-3 .. 1.8e-4; prefers tanbeta ~ 24-28, mA ~ 3.6-5 mu. With the dilaton piece at natural size (c_S ~ U[0,1]): zero hits.
- Flux link: sqrt(g_s) W0 = m3/2 Vol/(0.2 M_P) = 0.11 .. 39 across the U9 window (3.7 at default).
- Wires of the wino: m3/2, Vol, W0/g_s, tanbeta <- hypercharge flux (U12), mu, mA, F^S (9S), uplift type.
  => the wino conflict and the U12 Higgs split are one problem: tanbeta from the hypercharge flux on the d2b3 Higgs curves. Next: compute it.

## C42 — wino connections layered into the live board (PREREG cfcd8217)
- New wheels: U12t tan beta (RG: hypercharge-flux boundary masses at M_X = M_P/sqrt Vol, leading-log top running, det=0 light Higgs), U13w wino (layered:
  anomaly + tree dS + dilaton 9S + Higgsino threshold with mA, mu from U12t); old anomaly-only wino kept as U13w0. New dials mu_ratio, mu_sign, cS, c_tree, yt_hi.
- K1 PASS: all pre-existing wheels' outputs unchanged. Defaults: tan beta (RG) = 1.16 (was 1); wino = |1.39e7 - 2.41e7| = 1.02e7 GeV (A and T partly cancel).
- K2: 15,744-point layered scan: tan beta 0.47..58 reachable; grid never inside the 30 GeV band (it is a line). Root-solving the line (C42b):
  384 exact 0.687 TeV solutions, 288 with no other OUT (DESI apart); all mu_sign = -1, tan beta 0.71..2.22, mA/mu ~ 2-3;
  best at m3/2 ~ 7.95e12 with flux (0,1)/(0,0)/(0,2), mu/M_S ~ 0.42-0.48; tuning d ln M2/d ln mu = 834 (best) .. 1.7e5.
  => 0.687 TeV wino reachable on the layered board at the low end of the U9 window, at a 1-in-~800 mu tuning (not yet a prediction).
- Next connection: the mu-generating Higgs Kahler coupling Z H_u H_d (Giudice-Masiero) on the d2b3 Higgs curves would fix mu/M_S (needs ~0.43, mu<0).

## C43 — string-consistent soft terms (1409.1931) on the UFE board (PREREG 5808893f)
- Literature: M_1/2 = F^S/2s = 3 omega'_S/(16 a_s^1.5) m3/2/(Vol eps_s^1.5) (Eq 3.13); local m0^2 = 5(c_s-1/3)/omega' m3/2 M_1/2 (3.15, omega' cancels -> m0 ~ m3/2/sqrt Vol);
  ultra-local dS1 m0^2 = 6 eps_s/omega' m3/2 M_1/2 (3.19); ultra-local dS2 (c_dS=1/3) m0 ~ M_1/2 (3.17); F^S/s eq 3.4.
- Stability selects the scenario: S1 local stable <= 8% (fails), S2 only at lowest m3/2, S3 ultra-local dS2 stable 100% at low m3/2 (43% at 1.2e14)
  -> the board's p = 1 IS S3.
- H1 CONFIRMED (stronger than locked): TeV wino frequency <= 5e-6 (1 hit in 2.4e6, S3 at 2.3e13); needs |omega'_S| < 1.8e-9 .. 6.4e-7 (bar was 1e-4).
  Natural omega': wino ~ 4.5e8 .. 2.9e11 GeV, i.e. with the scalars (high-scale SUSY, stable Higgs).
- Board: new wheel U13s (dilaton gaugino), dials omega_p=1, a_s=2pi, phi_dil=1; U13w now includes M_dil: wino = 1.54e10 GeV at defaults,
  TeV needs |omega'| < 4.5e-8. Only U13w output changed.
- RECOMMENDATION (Danny's decision): retire the 0.687 TeV wino target on the high-scale branch; the branch's prediction is a ~1e10 GeV wino with the scalars,
  unless a symmetry fixes omega_S = 3/2 to ~1e-8.

## C44 — theta12, the structural EDGE (note; no new computation)
- Set by ring1 TM1: sin^2 theta12 = 1 - 2/(3(1 - s13^2)) = 0.3182 (s13^2 = 0.02224, NuFIT 6.0); no board dial moves it.
- Data: JUNO first result 0.3092 +- 0.0087 (59.1 d, 2511.14593) -> 1.0 sd; JUNO + NuFIT-6.1 0.3096 +0.0057/-0.0073 (2601.09791) -> ~1.5 sd (rough).
- The UFE's sharpest near-term falsifier: JUNO's sub-percent goal decides TM1 within a few years (>5 sd exclusion if the central value stays ~0.309).
  Do not tune; light stays EDGE until the next JUNO release.

## C45 — U22 hidden glueballs: UFE scale x lattice ratios (PREREG 62f3421a)
- Lambda_hid = M_P (kappa W0/Vol^2)^(1/3): median 6.9e15 GeV (95%: 3.3e15-1.4e16); m_0++ = 3.2-3.55 sqrt(sigma), sqrt(sigma) = 1.9 Lambda
  -> m_glueball median 4.6e16 GeV (2.2e16-9.6e16); T_c 8.4e15.
- Cosmology lights all IN (100% of prior): T_rh << T_c, m_vol << 2 m_G, H_INF/m_G ~ 1e-4, lifetime ~2e-26 s. => no hidden DM / dark radiation.
- Unlocked consistency flag: m_G ~ 2.6 M_s (M_s = 1.76e16) at Vol 1.92e4 -> the hidden YM confines at the compactification scale (U15 condensate EFT marginal).
  m_G/M_s = 6.46 W0^(1/3) Vol^(-1/6) -> clean (m_G < M_s) for Vol > (6.46 W0^(1/3))^6 ~ 5e6 (W0 = 8.24). (Bulk M_KK comparison is Vol-independent and
  not the relevant scale for a theory on the small divisor; corrected in the wheel.)
- Board: new wheel U22 (lights hidden_cosmo IN, hidden_EFT EDGE); no other wheel changed.
C46 v1: compass treated one-sided lights (U13 stability, U22 EFT) as two-sided -> fixed in v2.

## C46 — whole-board compass + DESI triangulation (PREREG 22120eee) — with two corrections
- A (compass, v2 after the one-sided fix): direction/headroom/top dials for 16 continuous lights. Clean read: n_s (-1.64) wants chi up or Vol down
  (+-2.17 per e-fold): chi ~16 (C1: chi 12-16 passes) or Vol ~1.4e4 turns it IN with no new OUT. BBN/dNeff: only dN_base (see-saw). U22 EFT: m3/2 or Vol down.
  wino: only string params (a_s up, omega' down). theta12: nothing (TM1). The naive per-dial MEDIAN notch is NOT valid (ignores IN lights; drags p down and
  breaks stability) -> discarded; a constrained (all-light) triangulation is the right tool.
- B: pivot-estimated rho (a_p = 0.75) = -0.93/-0.82/-0.94 gave dchi2 32/6.6/23 -> WRONG: superseded by the repo's sourced D1627 calibration to DESI Table VI
  (rho = -0.55/-0.54/-0.59). Geometric median of the three centres (-0.752, -0.86); compass thread -> median (+0.04, -0.50) in (w0, wa).
- Board U18 now: three SN sets with D1627 rho: dchi2 4.91/5.64/5.46 (D1638: 4.98/5.64/5.48) -> all EDGE (was OUT). Full-likelihood verdict stays D1636
  (beats LCDM on all three, DESY5 strong; not competitive with w0wa; tuned ~1-2 %).
- ENGINE BUG FIXED (wheel_memory.instrument): EngineWheel version hashed only name+IO, so editing a wheel's code served stale cached answers (that kept the old
  U18 numbers). Version now includes the wheel's source. Earlier runs checked: only U18 changed code without changing IO, so C40-C45 are unaffected.
- Board: 17 IN, 11 EDGE, 2 OUT; conflicts down to the wino and the U12 flux.

## C47 — connect established points to the open ones (PREREG d83f3477)
- K1 PASS: chi = 16 turns n_s IN with no light worse (better: U4 n_s only). chi = 16 O7 shapes (C15/C16): d7141c5b52c9 (31,23) O7 x0=0 (8 rigid divisors off O7)
  or x2=0 (16); c9d8b18b345d (32,24) O7 x4=0 (12). U15 rigid divisor kept; dP availability NOT yet checked on these (C20 did d2b3 only) -> next.
- K2 PASS: Higgs mass -> tan beta: mh.py lambda_SM(M_S=5.21e9) = 1.30e-4 -> cos^2 2b = 1.07e-3 -> tan beta = 1.033. The old U12 "degenerate tan beta = 1"
  conflict is what the Higgs mass demands. 13 flux/mu solutions (NY_u, NY_d in 0..3), e.g. equal flux (0,0) with mu = 2.68 M_S. Board: new wheel U12h
  (tan beta from the Higgs mass, mu_needed), light IN.
- K3: 0.687 TeV wino target RETIRED on the high-scale branch (Danny: "take the best course"). Wino lights = collider bound (>= 700 GeV). Branch prediction
  m_wino ~ 1.5e10 GeV. NEW LINK (estimate): heavy LSP + volume-modulus (2.5e11 GeV) decay overproduces stable LSPs by ~1e15 -> R-parity must be violated
  (UFE DM is the U17 dark baryon, so no stable superpartner is needed; RPV at M_S ~ 1e10 is proton-safe). Recorded as a board NOTE.
- Board: 31 wheels; chi=12: 20 IN, 11 EDGE, 0 OUT; chi=16: 21 IN, 10 EDGE, 0 OUT. Remaining EDGEs are all understood:
  BBN/dNeff see-saw (data tension), theta12 (TM1 vs JUNO), DESI (2 sd, tuned), U22 EFT (volume), n_s at chi=12.

## C48 — walls with every wiring, recompass, evened board, derivation pass (PREREG 71a56e9a)
- D (dP on chi=16 O7 shapes, fold_agent_toric routines, 1 triangulation each): scripted bar compared C16 counts to ALL junior points (incl. boundary) -> bar bug;
  compact-divisor counts match C16 exactly (8, 16, 12). d7141 O7 x0=0: 8 rigid non-dP. d7141 O7 x2=0: each of the 8 Z5 points (1/5)(3,4,3) gives 1 rigid
  non-dP + 1 P2 -> P2 divisors off the O7 (LVS small-cycle template). c9d8 O7 x4=0: 12 rigid non-dP. => PASS (corrected): d7141 with O7 x2=0 hosts the E3/condensate.
  Caveat: sigma pairs the Z5 points -> instantons on sigma-image pairs; check at the tadpole/FW step.
- W1 p RESOLVED (S3). W2 hold: all 10 ordered pairs of standard open-string modular weights {0,-1/3,-1/2,-2/3,-1} with n2<n1 hold (beta_eff 3.33-4.89) ->
  the IIB-origin wall reduces to "X sees two moduli with different weights" (generic). W3 centring tolerance 3.7 % (evened) .. 22.4 % (m3/2 = 9.9e14).
  W4 omega_S demoted. W5 U22 EFT IN only for m3/2 <= 5.9e12 (both chi) -> costs BBN; stays EDGE.
- Evened point (most IN, no OUT): chi = 16 (d7141, O7 x2=0), m3/2 = 2.12e13 GeV -> 22 IN, 9 EDGE, 0 OUT. Set as board defaults.
- Derivation pass: UFE_EVENED_DERIVATION.md (n_s 0.9702, r 4.3e-4, W0 1.75, M_S 1.1e9, wino 3.3e9, tan beta 1.20, mu/M_S 0.94, alpha_s 0.1175,
  sin^2 th12 0.3182, sum m_nu 0.0588 eV, Lambda_hid 4.1e15, DE thread dchi2 4.9/5.6/5.5).
- Flag: U4's internal particle items (wino 0.687 / gluino 4.93 TeV / proton) are the old low-scale four-engine values; marked superseded on the board.

## C49 — gaps before testing
- Legacy U4 particle lights (wino 0.687 / gluino 4.93 TeV / proton, old low-scale four-engine) removed from the lights (kept as legacy_* outputs).
- New wheel U23 (high-scale branch): gluino = universal dilaton gaugino 3.3e9 GeV (IN); proton p->e+pi0 tau ~ 3.6e35 yr (x10 band, ESTIMATE: 3e34 (M_V/1e16)^4 (0.04/alpha_G)^2,
  M_V = M_s) vs Super-K 2.4e34 (IN; Hyper-K edge); RPV must be single-type (lambda' lambda'' < 1.2e-13 at M_S = 1.1e9); LSP (~1.1e9) decays before BBN for lambda > 5.5e-16.
- ENGINE BUG 2 FIXED: memory key now also hashes one level of functions the wheel calls (U4's wrapper hid the u4() edit).
- Data references checked current (SPA n_s, JUNO, T2K+NOvA, DESI DR2 Sum m_nu, KamLAND-Zen, PDG/lattice alpha_s).
- Board: 31 wheels, 21 IN, 9 EDGE, 0 OUT. UFE_TEST_SHEET.md: 15 predictions with data now and the deciding experiment.
  Pressure points: dN_eff vs ACT DR6 (+2.4 sd), Sum m_nu 0.0588 vs DESI FC profile < 0.053 (true of any normal-ordering model), alpha_s vs 2026 lattice (-2.2 sd).
- Reconcile: U17 m_X ~ 12.8 GeV (n_X/n_B = 11/28) vs D1646's 5 GeV example.

## C50 — orientifold of d7141c5b52c9 (PREREG 8541edea) — Lefschetz PASS, tadpole 12
- sigma: x2 -> -x2 == x3 -> -x3 (lambda = -1, both weight 5) -> O7 = D2 + D3, separated after resolving the Z2 curve {x2=x3=0}.
- E1: O7 component = P(9,2,5,4)[20] (K_D = O(0)): chi_sing = 11 by Jacobian (dims 1,6,1) and orbifold formula; singular points Z9 vertex + 5 A1.
  Resolved chi = 11 + 8 (Z18 vertex curves on the ray) + 5x1 (Z4 points) = 24 each -> K3, as predicted.
- E2: sigma-fixed charts Z18 (1/18)(5,5,8) and 5x Z4 (1/4)(2,1,1): fixed rays x2, x3 only, O3 = 0, no fixed curves (1 phase each). Z5 points swapped -> h11 = 23+/8-.
- E3: Jacobian at degree 40 split by x2 parity: even 15 (h21_-), odd 8 (h21_+), total 23 = h21 (all polynomial).
- E4 Lefschetz: chi(Fix) = 48 = 4 + 2(23-8) - 2(8-15) = 48 -> PASS.  E5 D3 tadpole N_D3 + N_flux = 12.  E6 FW: K3 spin -> no half-flux; tadpole conjecture 0.39x16 ~ 6.2 <= 12.
- Condensate: D7 U(N) on a sigma-swapped P2 pair (no O7 intersection -> pure SU(N)); an E3 on a swapped pair is a U(1) instanton (no W) -> the D7 condensate is the mechanism.
  Visible: D3s at a collapsed P2 pair (C^3/Z3) fits S3 sequestering and phi_dil = 1.
- Data pressure found while checking: N_eff = 2.990 +- 0.070 (2603.13226, via D1654) -> UFE dN_eff 0.134-0.159 is +2.7..+3.0 sd high (biggest pressure point).
  Dark sector adds ~0 (massive dark photon, D1657/D1664). m_X = 12.8 GeV (weave v4, 11/28) vs D1646's 5 GeV = separate P-M branch.

## C51 — remaining gaps (PREREG ca1f50ca)
- G1 dN_eff (TOP RESULT, NEGATIVE): dN_base 0.134 = DNEFF_NEG_SPACE, the four-engine negative-space fixed point: massless psi decoupling at g_dec = 228.75 (MSSM in plasma, D2564).
  On the high-scale branch T_rh = 5e8 < M_S (1.1e9 at the evened point) -> no MSSM in the plasma -> g_dec = 106.75 -> dN_dark = 0.370, total 0.395 = 6.4 sd vs
  N_eff 2.990 +- 0.070 (2603.13226). MSSM plasma needs m3/2 < T_rh Vol ~ 9.2e12; there dN_mod grows -> total >= 0.22 (>= 3.9 sd). U24 is OUT across the whole window
  (chi 12 and 16). 2 sd needs g_dec >= 412. Without psi radiation (D1657/D1664 massive dark photon decaying visibly via eps) dN = dN_mod = 0.025 -> 1.1 sd (EDGE).
  => DECISION for Danny: the massless negative-space psi is excluded by today's N_eff data unless psi is massive / the dark sector is colder (g_dec >= 412).
  Board: new wheel U24 (lights decoupling, Neff) -> 2 OUT. The U4 dNeff light (Planck-only) had hidden this.
- G3 flux vacua: b3_- = 2(h21_- + 1) = 32; Ashok-Douglas N ~ (2 pi L)^32/32! ~ 4e24 (L = 12), ~5e20 (L = 9 after 3 D3s); |W0| ~ 1.75 within ~1 % -> plentiful. PASS (estimate).
- G4 D7 tadpole with the hidden U(N) on a sigma-swapped P2 pair: needs O7-stack recombination into a Whitney brane (raises the D3 budget above SO(8)'s 12, CDE);
  class/Kahler-cone check needs intersection numbers -> PLAUSIBLE, not computed.
- G5 visible sector (open, literature): D3 at C^3/Z3 is the unique N=1 orbifold with 3 families (AIQU hep-th/0005067) and fits S3 sequestering, but predicts
  sin^2 th_W = 3/14 at the string scale -> clashes with the board's GUT-like alpha_s unification at M_s ~ 1e16 (U14). D7s on a collapsing P2 pair match f_vis = T_vis + 9S and
  are sequestered (0906.3297) but P2 has one class -> hypercharge flux there makes U(1)_Y massive (no SU(5)+flux; needs U(3)xU(2)xU(1) stacks).
  R-parity: gauged anomalous U(1) forbids B, L violation to dim 6 (Ibanez-Quevedo hep-ph/9908305); D-instantons e^{-2 pi tau} ~ 1e-14 give the LSP decay (needs > 5.5e-16)
  with lambda' lambda'' ~ 1e-27 << 1e-13 -> LSP decays before BBN, proton safe. PASS (estimate).

## C52 — decisions on dials + library scan for the fold we need (PREREG afb609d1)
- New dials: psi_massive, visible_mode, dPn_available; new wheel U25 (visible placement). D3 at C^3/Z3: sin^2 th_W(M_s) = 0.404 from running vs AIQU 3/14 = 0.214 -> OUT.
  Board: as built 3 OUT (U24 x2, U25); psi_massive=1 -> 1 OUT (U25); + visible_mode=1 with a dP_n fold -> 0 OUT.
- Library scan (69 shapes with chi = 2(h11-h21) in [12,30]; 6 s cap per chart, flagged incomplete where hit): 14 WANT (O7 flip + dP_n n>=1 + second rigid dP).
  With the dP points required OFF the O7: 4 shape/O7 choices pass: f3bb510d7d6a chi 20 (29,19) w(25,10,9,11,55)[110] O7 x4=0, 2 x Z11 (1/11)(3,10,9) with dP1/P2;
  467f6f7cb2fc chi 24 (29,17) w(11,11,13,5,4)[44] O7 x0=0 or x1=0, 4 x Z11 with dP1/P2, no singular curves; cc3099cdf770 chi 24 (41,29) O7 x0=0, Z14 vertex with dP2 + 2 x Z7 P2.
- Board at chi = 16/20/24 with the switches: 0 OUT each; chi = 20 gives n_s = 0.9723 vs 0.9728 +- 0.0029 (-0.2 sd, centre).
- Fully consistent wiring (psi massive -> dN_base = 0): chi = 20 -> 25 IN, 7 EDGE, 1 OUT = U4 D/H (the BBN see-saw: D/H wants dN ~0.1-0.2, N_eff data wants ~0;
  U19 with dN_mod 0.025 has D/H EDGE). The remaining tension is BBN nuclear physics vs CMB, not geometry.
- RECOMMENDATION: psi massive (D1657/D1664 dark photon), visible D7s on a dP_n, fold f3bb510d7d6a (chi 20, O7 x4=0) as the lead; 467f6f7cb2fc as the clean (no-curve) backup.
  Next: the C50 orientifold battery (O7 chi, O3, h11/h21 split, Lefschetz, tadpole, FW) on f3bb510d7d6a and 467f6f7cb2fc; check whether sigma fixes or swaps the Z11 points.

## C54/C55 — rotating layered compass, BBN layer, valley detector, protocol
- C54 (PREREG d01522fd): A centre-out and B outside-in (separate memory after an sqlite lock) both rest at loss 5.9615: B moved delta 0.02 -> 0.015 (chi 16, Vol 1.92e4);
  A moved Vol -> 1.42e4, m3/2 -> 2.84e13 and chose chi 12: same chi/Vol (~8.4e-4) -> the TILT VALLEY (n_s fixes C = chi/(4(2pi)^3 Vol)); for chi = 20 -> Vol ~ 2.4e4.
- BBN layer: D/H pull at dN 0.025: PRIMAT obs-only -2.35, +PRIMAT theory -1.48, +Yeh -0.63; PArthENoPE obs-only +2.24, +PRIMAT theory +1.37 -> the codes bracket Cooke 2018;
  the U4/U19 D/H lights now use the PRIMAT theory sigma (repo convention PREREG_W5_BBN_THEORY). With the switches (psi massive, D7 on dP_n): 25 IN, 8 EDGE, 0 OUT.
- C55 valleys at rest (8 free dials): exactly flat: omega_p, mu_ratio, phi_dil, T_rh, eps_centre (data-blind -> derive next); near-flat (m3/2, delta) lambda 0.045;
  stiff: two Vol-led directions (9.1, 47). chi with Vol fixed: 12 worse, 16/20/24 equal.
- wheel_protocol.py (effects E1-E10 as functions) + WHEEL_PROTOCOL.md (the cycle, 13 effects, upgrade queue, derive-next list).

## C56 — long session: connections, commitments, assumption lights, data freshness, rotation, valleys
- Connections: T_rh -> 8.94e8 (D1637 derived band 7.7e8-3.9e9; board's 5e8 was below it); mu/M_S -> Higgs-mass value (U12h); phi_dil = 1 (shrinking-dP visible
  sector; the 9S normalisation vs g_s is owed).
- Committed (reversible, per "take the best course"): psi_massive = 1 (dN_base 0), visible_mode = 1, dPn_available = 1, fold 467f6f7cb2fc (chi 24; C53 battery PASS).
- New wheel U26 assumption lights: tadpole room (needs >= 0.39(h21_-+1) = 4.7 <= 8: IN), FW (O7 non-spin -> half-flux / Whitney: EDGE), decoupling assumption (IN), sequestering (IN).
- Data freshness (data_registry.json + wheel_protocol.stale): D/H refreshed to 2.510 +- 0.028 (Pettini & Cooke 2025, 8 systems) with omega_b 0.02250 (Planck+ACT DR6);
  proton (Super-K 2020), KamLAND-Zen, DESI DR2 re-checked: no newer results (DESI DR3 not out).
- Rotation both directions (C56 A/B): same rest loss 1.9615 = data floor; A: Vol 2.055e4 (near the derived uplift 1.92e4), m3/2 3.82e13 -> 29 IN, 8 EDGE, 0 OUT (committed).
- Valleys at rest: one stiff direction (m3/2); flat: omega_p, mu, phi_dil, T_rh, eps_centre, a Vol-led n_s valley and a (Vol, delta) valley. chi with chi/Vol fixed: all equal.
- UFE_EVENED_DERIVATION.md regenerated at the committed board.

## C57 — "make it fit": checked against the UFE logs (bridge/UFE_EQUATION_v6, master checklist)
- v6 facts: visible = magnetised (fluxed) 7-branes, f = |n n|(T - f f tau) (hep-th/0406092 3.34); f_vis = T_vis + 9S, Re S = Im rho = 0.866 (g_s 1.155);
  three families g = 3, I = 3 (hep-th/0412150, D2524) at toroidal level; v6 owed item 7 = a fold with the MSSM stacks plus a separated, NON-chiral del Pezzo hidden stack
  -> 467f's P2 pairs (off the O7, no intersections) supply the hidden half. v6 section 6 had already withdrawn the 0.687 TeV wino (gauginos >= 5e10).
- phi_dil DERIVED from v6's normalisation alpha_G^-1 = Re T_vis + 9 Re S (theory/tests/u20_chain.py): 9/g_s = 7.79 of 27.94 -> Re T_vis = 20.15, phi_dil = 0.279.
- tau_vis = 20 is not a shrinking cycle: 1110.3333 (Cicoli-Mayrhofer-Valandro): vanishing D-terms shrink a rigid visible divisor; avoided with r < n D-terms on n intersecting
  divisors, flat directions fixed perturbatively; hidden on a non-chiral dP -> the v6 + 467f configuration is a published type. Soft terms then sit in 0906.3297's range
  m3/2 V^-1/2 .. m3/2 V^-1 (p in [1/2, 1]).
- STALE INPUT FIXED: U12h ran mh.py from m_t = 173.1 (old Buttazzo boundary) while U13 uses PDG 2025 172.52 -> U12h now uses the 1307.3536 boundary fits at PDG 2025
  (y_t, lambda at m_t). Result: the board fits for p >= 0.70 (0 OUT; tan beta 1.09) and p >= 0.76 (29 IN, 8 EDGE, 0 OUT; tan beta 1.14-1.27); p = 0.5-0.6 fail
  (M_S past the Higgs crossing at high m3/2; at the window bottom the volume modulus gives dN_eff 0.39-0.54). => condition: the dS lift must give p >~ 0.7.
- Owed for families on the fold: v6's I = 3 lives on intersecting divisors; 467f's dP1 pairs are isolated (disjoint) -> the visible magnetised stacks go on intersecting
  toric divisors (1110.3333 route), whose intersection numbers (and the hypercharge-flux class) are the next computation.

## C58 — families on the fold 467f6f7cb2fc (exploratory; no prereg, so nothing here counts as a locked pass)
- CYTools on the Newton polytope of P(11,11,13,5,4)[44]: reflexive, h11 = 29, h21 = 17, chi = 24, matching the Reid counter. Non-favourable: 15 non-toric classes.
- O7 divisor D0 (ray 1): D0^3 = 1, c2.D0 = 22, chi = 23 (matches C53).
- D3 room with the D7s recombined into a Whitney brane: chi(Y4)/24 = (6 c2.D0 + 180 D0^3)/24 = **13** (double cover B = X/sigma, c1(B) -> D0; approximate, because B has O3 points). The SO(8) value was 8.
- **I = 3 bifundamentals (c58d–h):**
  - 978 flux setups over 28 stack pairs.
  - Cheapest with FW quantisation on both stacks and ONE strict-interior Kahler point solving both D-terms: U(3) on D3, U(2) on D4, cost 3.5. Budget with bulk flux (0.39(h21- + 1) = 4.68) is 8.2 <= 13: **IN**.
- **Exotics check, sourced from 1209.3740 eq. 4** (I_S,A = -/+ 1/2 int D_a D_O7 F - int D_a^2 F):
  - The cheapest configs carry chiral symmetric matter (a 6 of SU(3), a triplet of SU(2)).
  - Only D3 and D5 can be made symmetric-free. Over the toric lattice F = D_a/2 + sum n_j B_j with |n_j| <= 1, the cheapest clean U(3) costs 6.5 per brane: total >= 19.5, budget 24.2 > 13. **OUT** on the toric flux lattice.
- **Integrality flag:** stacks 2, 8 and 9 give quarter-valued I_S. The flux lattice used is incomplete on those divisors: it needs the orientifold-odd refinement plus the 15 non-toric classes.
- **Board:** U27 added. 30 IN / 8 EDGE / 1 OUT. The OUT is U27:families_clean.
- **Next routes:**
  - (i) Non-toric classes (h11 29 vs 14 toric) for cheaper, clean fluxes and for the hypercharge class.
  - (ii) Visible U(2) as Sp(1) on an invariant divisor.
  - (iii) Fold f3bb510d7d6a.
- Files: C58_toric.json, C58_families2.json, C58_families_FW.json, C58_tadpole.json, C58_families_cheapest.json, C58_joint_dterm.json, C58_families_sourced.json, C58_families_lattice.json, C58_board.json; scripts c58*.py.

## C59 — the 15 non-toric classes added; families and hypercharge (exploratory; no prereg)
- **Refined ring (c59a).** Each Z11-cluster ray (14–18) splits into 4 disjoint, locally identical copies E^k. kappa = 1/4 x toric when one copy index appears, 0 when two different copies appear. Checks:
  - Sum of copies reproduces the toric numbers.
  - Rank 29 = h11; sigma (k 0<->1, 2<->3) gives an odd rank of 10 = h11- (C53).
  - All triple intersections are integers, and Riemann–Roch gives an integer chi(O_D) for every generator and every pair.
  - Copies: E14 = P2, E16–18 = dP1 (chi 4), E15 has chi 7 (h11 5). All rigid (chi(O) = 1); none meets the O7.
- **Families (c59b).** U(3) on the dP1 copy E16^0, U(2) on the chi-7 copy E15^0. Results:
  - Ichiral = 3. The images sit on the partner copies, which are disjoint and miss the O7, so there is no symmetric or antisymmetric matter at all.
  - FW-quantised, with one interior Kahler point solving both D-terms.
  - Cost 5.75; budget 10.4 / room 13. **IN**, replacing C58's 19.5 OUT.
  - This is a local model at the Z11 point on rigid del Pezzos, consistent with visible_mode (sequestered visible sector).
- **Hypercharge (c59c, c59d).**
  - Room = h11(D) - rank(H2(X)|_D) is 0 on every copy and on D3. A Y-flux on its own is therefore massive there.
  - Cancelling the Stuckelberg masses across the two copies (U(3)+U(1) on E16, U(2)+U(1) on E15) works in one overlap direction: 16 integer splittings found. Every one has chiral a–c / b–d matter with Y = +-4/3 or +-3/2, which is exotic. With the exotic-free condition imposed: 0. **U27:hypercharge OUT.**
  - Divisors that do have room (D2: 10, D4: 3, D5: 15, D7: 13) are cost-blocked for a clean U(3): D5 needs 13.5 + 4.7 > 13.
- **Board:** 31 IN / 8 EDGE / 1 OUT. The OUT is U27:hypercharge.
- **Next:** more U(1) stacks across copies of different rays (E17 shares a curve with E16 and with E15), so other stacks can absorb the odd/even Stuckelberg terms; Y-flux on D5 with a lighter bulk flux; fold f3bb510d7d6a.
- Files: C59_ring.json/.npz, C59_families_refined.json, C59_hypercharge_room.json, C59_hypercharge.json, C59_board.json; scripts c59a–d.py.

## C60 — rotation: B-field, hypercharge escapes, hidden sector, omega'_S, compass (exploratory; no prereg)
- **c60a/d: sigma-odd B-field (half-shift on E^0 - E^1), all 32 choices.**
  - Clean I = 3 cost drops: best 2.0 (U3@E17, U2@E18); with U(3) on the rank-5 copy E15, 3.0 (U2@E16).
  - Board fam_cost_clean = 3.0, budget 7.7 / 13: IN.
- **c60b/c/e/f: hypercharge with extra U(1)s on a third copy.**
  - With q_b != 0, the forced U(1) beside U(2) gives Y = +-4/3 exotics in every case.
  - With q_b = 0 (Y = 1/6 Q_a - 1/2 Q_c + x(Q_e - Q_f)): 166 setups have an exotic-free spectrum.
- **c60i: D-terms, tested in a necessary Kahler-cone test** (J positive on all 105 curves where two prime divisors meet; 10 even blow-up moduli included). 0 of the 166 are solvable: the D-terms force J outside the cone (the 1110.3333 shrinking mechanism).
  - On a dP1 copy (rank 2), two different fluxes cannot both be J-orthogonal. That kills U(3)+U(1) on dP1, so they must sit on E15.
- **c60k: singlet-VEV escape** (U3/U2 D-terms exactly zero; U(1) FI terms cancelled by Y = 0 singlet VEVs).
  - With the sourced convention (1110.3333 eqs 2.5–2.6: V_D = g^2/2 (sum c|phi|^2 - xi)^2, xi = int D J F / 4piV; I_ABbar counts (N_A, Nbar_B)): **0**.
  - Opposite sign: 88, recorded only as a convention check.
  - **U27:hypercharge OUT stands, with this escape closed.**
- **c60j: hidden sector IN.** Every copy at the k = 2 pair: B' = 1/2 (E^2 - E^3) makes curly F = 0 reachable.
  - Non-chiral, no D-term, misses the visible copies and the O7, rigid dP (chi(O) = 1): pure SU(N) condenses.
  - Visible and hidden B-fields sit on independent odd classes, so they are compatible.
- **omega'_S = 1, DERIVED-CONDITIONAL.** 1409.1931 eqs 2.18–2.19: the alpha' piece gives omega_S = 1, and the s d_s ln A_s piece vanishes because the hidden curly F = 0 gives f = T. Assumes the W_dS dilaton shift is small (the paper leaves it uncomputed). This matches the board value (omega_p = 1).
- **U27 lights:** FW_visible IN. U26:FW EDGE now covers only the Whitney brane flux.
- **Board:** 33 IN / 8 EDGE / 1 OUT. Compass A (centre-out) and B (outside-in): null, loss 5.9615 both ways, board at rest.
- **Still open:**
  - (1) Hypercharge: needs a non-local option (U(3) on a big divisor with Y room, D5/D7, after cutting the bulk flux minimum), vector-like pairs, or another fold.
  - (2) Whitney flux quantisation.
  - (3) eps_centre.
  - (4) U22 hidden_EFT from vol(E^2) at the Kahler point.
  - (5) Data waits: theta12 (JUNO), D/H x2, DESI DR3 x3.

## C61 — rotation: D7 tadpole, hidden EFT, a_s robustness, hypercharge off the local model (exploratory; no prereg)
- **c61a D7 tadpole: IN.** The residual class W = 8 D0 - sum N (D + D') is effective for every visible choice, with a hidden SU(N) for N <= 5 (fails at N = 6 on rays 14 and 15).
  - Linear relations taken from the polytope points; they vanish exactly against the refined ring.
  - W meets the O7 in an even curve (the copies miss the O7), as a Whitney-type brane needs.
- **U22 hidden_EFT: structural EDGE.** The hidden condensate on the k = 2 copy pair is the LVS small-cycle effect. Lambda/M_s = W0^(1/3) Vol^(-1/6) = 0.29 and m_glueball ~ 1.9 M_s.
  - IN would need Vol > V_clean ~ 8e5, but n_s fixes Vol ~ 2e4. Not removable on this branch.
- **a_s = 2 pi / N (hidden condensate) vs 2 pi (E3):** N = 1..5 changes no light. M1/2 (S3) goes 5.5e9 -> 6.2e10 GeV; omega_needed stays << 1.
- **c61b, big divisors (Y room) with the full even lattice and the curve-cone D-term.**
  - Cheapest clean U(N) flux per brane: D4 1.0 (C59b's 9.0 used the toric-only lattice), D7 2.25, D5 4.5, D2 none.
  - The B-field does not help on these invariant divisors.
- **c61c/d, Georgi–Glashow U(5) on D4/D7 with a hypercharge flux trivial in X.** No U(5) flux gives three 10s:
  - Where I_S = 0, I_A is even: +-2 on D4, 0 or 4 on D7 (|n| <= 1 lattice, all 32 B-fields).
  - **The GUT route is closed by this parity obstruction.**
- **Board:** 34 IN / 8 EDGE / 1 OUT (light_D7_tadpole added). Compass A/B null, loss 5.9615.
- **Hypercharge routes still untried:**
  - (i) Pati–Salam or flipped SU(5) on D4/D7: the two-10 parity fits a 2 + 1 split.
  - (ii) U(3) on D4 (cost 3.0) x U(2) elsewhere, with Y-flux in D4's 3 room classes.
  - (iii) Fold f3bb510d7d6a.

## C61 (part 2) — Pati–Salam on the fold: hypercharge IN, 0 OUT (exploratory; no prereg)
- **c61e: Pati–Salam U(4) x U(2)_L x U(2)_R on the k = 0 copies, all 32 B-fields: 66 models.**
  - Gates: 3 (4, 2bar) + 3 (4bar, 2); SU(4) anomaly-free; no sym/antisym; one J in the curve cone for all D-terms; tadpole OK.
  - Best: U(4)@E17 (dP1), U(2)_L@E16, U(2)_R@E18, beta = (0,0,0,1,0); budget 9.68 / 13.
  - Y = T3R + (B-L)/2 lies inside SU(4) x SU(2)_R, so it is massless with no Stuckelberg condition. This sidesteps the C59–C61 abelian walls.
- **c61f/g: Whitney sector.**
  - With F_W = 0: I_AW = 0, net SU(4) = 0, but I_BW = 2 and I_CW = -6 fractionally charged doublets.
  - A half-integral sigma-odd Whitney flux (odd classes E^k - E^k+1) cancels all three Whitney-sector counts, with int_W F_W^2 = 0 (no extra D3 charge).
  - **U26:FW now IN** (the Whitney half-integral quantisation assumed per CDE; to be checked by the referee).
- **c61h:** U(1) mass matrix rank 3, so every U(1) is massive.
  - Spectrum: 3(4,2,1) + 3(4bar,1,2); chiral (1,2,2) = 0; O7, hidden and Whitney sectors 0.
- **v6 tension (new EDGE, U27:v6_fS):** the fold gives f_i = T_i + c_i S with c = (0, 1.5, 1.0) per stack, against v6's f_vis = T + 9S (torus-derived).
  - On the fold, phi_dil = 0 – 0.046 instead of 0.279. No light changes; M_dil falls 1.6e9 -> 5.5e3 GeV, and the S3 piece (5.5e9) dominates the gaugino mass.
  - Non-universal c_i split the couplings at M_s by Delta(1/alpha) <= 1.3: a threshold to carry into unification.
- **New EDGE U27:PS_vectorlike:** the Higgs (1,2,2) and the PS-breaking (4,1,2) + (4bar,1,2bar) are vector-like; the index cannot count them (needs line-bundle cohomology on the copies).
- **Board:** 36 IN / 9 EDGE / **0 OUT**. Compass A/B null, loss 1.9615 (was 5.9615).

## C62–C63 — zoom-out wheel, data refresh, Pati–Salam breaking (exploratory; no prereg)
- **C62 zoom-out wheel (valleys + switch sweep + assumption register + freshness).** Stiff: m32 only. Flat: omega_p, mu, phi_dil, T_rh, eps_centre, plus the Vol–delta pair.
  - Twelve discrete switches each hold a light IN.
  - Five assumptions remain.
  - Eleven data inputs are more than a year old.
- **C63 data refresh:**
  - running dn_s/dlnk: Planck 2018 replaced by ACT DR6 (2503.14454) 0.0062 +- 0.0052. Prediction -0.00098, pull -1.38: **U4:running IN -> EDGE**.
  - PDG 2026: m_h 125.13 +- 0.11, m_t 172.60 +- 0.27 (U12h boundary and U13 updated). Higgs and stability lights stay IN.
  - Super-K p -> e+ pi0: no newer limit found; 2604.10975 is the e+ pi0 pi0 channel.
- **N_Y,u = N_Y,d = 0 DERIVED in Pati–Salam:** there is no hypercharge flux, and H_u and H_d share one bidoublet.
- **Pati–Salam -> SM breaking: OUT on 467f (light_PS_vectorlike).**
  - It needs a vector-like (4,1,2) + (4bar,1,2bar) pair. Separate (4,1,1) + (1,1,2) VEVs break T15 and T3R independently, so no Y survives. A single (4bar,1,2) VEV is not D-flat.
  - Every copy–copy and copy–plain curve is one P1 (2g - 2 = -2), so it carries no vector-like pairs.
  - Only D2–D7 (2g - 2 = 4) and D4–D5, D5–D10..13 (reducible) qualify. Each placement there exceeds the room 13 even with zero bulk flux (D4 + D5 = 13.0 before U(2)_L), or forces exotics (D2, D10–13: no clean flux).
  - No invariant divisor is spin, and an odd B cannot cancel the even D/2 shift, so Sp(1) stacks are impossible on this fold.
- **c61k:** 2 PS models carry both the bidoublet Higgs and a clean Whitney sector (budget 12.18), but they cannot break to the SM.
- **Board:** 35 IN / 9 EDGE / 1 OUT (PS_vectorlike). Compass A/B null, loss 5.9615.
- **Verdict on fold 467f:**
  - The visible sector cannot reach the SM within the D3 room: abelian routes (Stuckelberg / Kahler cone), U(5) (I_A parity) and Pati–Salam (no breaking pair) are all closed.
  - Remaining levers: a sharper Whitney room (13 is the smooth-formula estimate, and the O3 points may raise it); fold f3bb510d7d6a.

## C64 — fold battery integrated as a wheel (fold_wheel.py)
- C58–C63 consolidated into FoldWheel: guardrails (ring rank, odd rank, integrality, Riemann–Roch, relations) gate every physics light; then room, Y room, spin, curve map, families, Pati–Salam (+ breaking curves), D7 tadpole.
- Validation on 467f: 9/9 seams match (ring 29, odd 10, room 13, chi_O7 23, families budget 6.68, PS 66 models, best 9.68, breaking curves 0, spin none).
  - The seam first failed (PS 20 vs 66) and exposed a missing single-stack D-term prefilter. Fixed, and recorded as E17.
- Protocol: E14–E18 added (real Kahler cone, sourced signs, structural gates, diagnose zeros, refresh before verdict), plus a fold-battery section.
- Ready for f3bb510d7d6a once its orientifold battery supplies o7_ray, clusters, pairing, h11_- and h21_-.

## C65 — fold f3bb510d7d6a through the fold wheel (exploratory; no prereg)
- **Inputs, gathered on the wheel:**
  - P(25,10,9,11,55)[110], CYTools: reflexive; (h11, h21, chi) = (29, 19, 20).
  - O7 x4 = 0 -> ray 1.
  - Clusters from the Batyrev 2-face rule (points interior to 2-faces of Delta*, copies = l*(dual edge) + 1). The rule reproduces 467f's {14..18: 4} exactly. f3bb: {21, 25, 26, 27, 28: 2 copies} = the 5 non-toric classes.
  - Pairing: the Z11 edge equation x3^10 + c x4^2 = 0 has roots x4 = +-k x3^5, swapped by sigma, so h11_- = 5.
  - Jacobian parity: 14 even / 5 odd, all 19 polynomial, so h21_- = 14 and the bulk flux minimum is 5.85.
- **Guardrails: all IN** (ring 29, odd 5, integral, Riemann–Roch, relations).
- **Room 85** (D_O7^3 = 10, c2.D_O7 = 40); 9 spin invariant divisors (Sp(1) possible); several genus-1 curves.
  - D13–D16 have negative Y room, so they are probably not rigid (h10 > 0, ruled over the Z5 curve).
- **Families on the copies:** budget 8.35 / 85, IN. **Pati–Salam on the copies:** 216 models; every copy curve is rational, so no breaking pair.
- **Pati–Salam on big divisors** (Sp(1) on spin divisors; U(2) on an invariant divisor gives an even n_R = 2 int D_A D_C F_A, so it cannot give 3):
  - 14 models U(4)@D7 x Sp(1)_L@D22/23 x Sp(1)_R@D13, budget 62.85 / 85.
  - But D7∩D13 is one irreducible elliptic curve (toric face rule, agreeing with adjunction). A degree -3 bundle there has only h1, so **no vector-like breaking pair**.
  - The only reducible placement (U4@D5, Sp_R@D10, two P1s) is closed by parity: where I_S = 0, n_L odd forces n_R even (checked over coefficient ranges +-1, +-3, +-5).
- **Verdict:** f3bb opens the budget (85) and Sp stacks, but Pati–Salam -> SM breaking is still blocked: the elliptic curve carries no pair, and the reducible placement has the wrong parity.
  - On both folds the obstruction to the SM is the same: no vector-like (4,1,2) where the families live.
- Files: c65a–h.py, C65_f3bb_toric.json, C65_f3bb_wheel.json, C65_f3bb_PS_big.json, C65_f3bb_PS_mitm*.json.

## C66 — fold-library screen for an SM-reachable Pati–Salam (exploratory; no prereg; toric ring only)
- Stage 1 (structural gates: spin divisors, breaking-capable curve, n_L/n_R parity) over 69 folds / 113 O7 choices: 77 pass (33 folds), 0 errors.
- Stage 2 (actual U(4) flux with I_S = 0, F^2 < 0, n_L = +-3 and n_R = -+3; D-term solved in the toric curve cone; budget <= room) leaves 24 fold/O7 choices on **17 folds**.
  - Leads by headroom: 6c564a0f9918 (room 108, budget 13), 6c15f5777cb8 (108 / 21), fbfa7d4cccaa (84 / 11.5), ba62db3455d4 and c74a794f2c84 (71 / 12), 89c977cfd5da (59 / 4, a 6-component curve), 4fceffa78421 (57 / 3, a 6-component curve).
- **Caveat, the next gate:** a breaking curve made of n disjoint P1 copies receives equal degrees from toric (pulled-back) flux, so it gives no vector-like pair. Unequal degrees per component need the non-toric copy classes, which needs each lead's refined ring through fold_wheel (clusters, pairing, h11_-, h21_-).
  - Bulk flux is not yet subtracted (h21_- per fold unknown).

## C67 — stage 3/4 on the C66 survivors (refined ring; exploratory; no prereg)
- **Inputs automated** (c67_inputs.py): clusters (2-face rule), copy pairing (parity of the O7 exponent along the dual edge), h11_-, and h21_+- (Jacobian parity). Reproduces 467f and f3bb exactly.
- **Stage 3, 17 folds:** 4 pass (6c564a0f9918, 6c15f5777cb8, ba62db3455d4, c74a794f2c84); 4 fail; 8 skipped (fixed copies or mixed copy counts not handled); 1 hung in compiled code, killed and re-run.
- **Stage 4 on 6c15f5777cb8 and c74a794f2c84: both fail.**
  - Whitney-sector chirality (-72, +12) cannot be cancelled within the budget, so there is an SU(4) anomaly.
  - The Sp(1)_L and Sp(1)_R divisors do not meet: no Higgs bidoublet.
  - The breaking-curve degrees are half-integers (+-3.5, -+0.5).
- **Stage 3b with a per-component integrality gate:** **0 / ~325k candidates on all four folds** (every candidate has a non-integer d_k).
  - FW forces d_k = 1/2 (A.gamma_k) mod 1, and the equal split of the toric part across components gives odd/2. Either the equal split is wrong for these curves, or the setups are inconsistent.
  - **Undetermined at toric level:** it needs curve-level geometry (each component's normal bundle, h0/h1 of the line bundle), which CYTools does not provide.
- **Status of the SM search:** no fold in the C52 library yet gives a verified Pati–Salam -> SM model. The one claimed route (reducible breaking curves) rests on a per-component assumption that the integrality check contradicts.
  - The next tool needed: explicit component curves (algebraic, e.g. Macaulay2/Singular on the hypersurface restricted to A∩C), or a different breaking mechanism.

## C68–C69 — curve wheel (sourced per-component rule) and the scalar + quantum axes for Pati–Salam (exploratory; no prereg)
- **Per-component rule, sourced: 0811.2936 eq. (33) and Sec. 3.2.** Zero modes are H^i(C, L_a^v (x) L_b (x) K_C^1/2), evaluated per component.
  - On a P1 component, adjunction gives (A + C).gamma_k = -2, so the bundle is genuine only if d_k is an integer. The C67 gate was right: the half-integer setups violate FW per component.
  - The fix is the sigma-odd B-field (eq. 8). Copy differences separate the components and can shift them by -+1/2, but Sp(1) needs B|_C = B|_B = 0.
  - C68 stage 3c (B-field loop) is running on the 4 leads.
- **C69 scalar axis: PS breaking VEV.**
  - Sp(1)_L, Sp(1)_R carry zero flux; with equal volumes, g_L = g_R at M_s. One loop (MSSM above M_SUSY = 1e13, non-SUSY PS between M_PS and M_SUSY, SUSY PS above) gives **M_PS = 6.55e12 GeV**.
  - At M_s: alpha_4^-1 = 41.76 against alpha_L^-1 = alpha_R^-1 = 41.20, near-unification. The 0.55 gap needs c_A ~ 0.64 if T_A = T_L.
- **C69 quantum axis:**
  - Running: PDG MS-bar inputs; b_PS(SUSY) = (-4, 1, 5); non-SUSY band (-31/3, -3, -7/3).
  - M_PS lies inside (2e6 leptoquark bound, M_s), and every coupling stays perturbative: **U28:PS_scale IN**.
- **Monopoles (scalar layer link):** SU(4) x SU(2)_R -> SM makes monopoles, and H_inf = 4.96e12, so M_PS / H_inf = 1.32: breaking right at the inflation scale. **U28:monopoles EDGE.** It depends on Hubble-induced masses; T_rh = 8.9e8 << M_PS, so no restoration at reheating.
- **alpha_G_inv: 27.944 -> 41.2 (DERIVED).** The old value was a v4 TeV-SUSY legacy (E6). No light moves; the flavour eps goes 0.189 -> 0.156 and stays IN.
- **Board:** 36 IN / 10 EDGE / 1 OUT.

## C70 — four wheels, one per axis, swept along Vol (chi = 12..24): the scaling pattern (exploratory; no prereg)
- **Scaling pattern** (d log X / d log Vol at chi = 24): M_s -0.500, M_KK -0.667 (textbook LVS: a check), H_inf -0.303 (via r(C)), r -0.607, M_PS +0.168.
- Every axis against Vol:
  - Scalar (n_s): needs C = chi/(4 (2pi)^3 Vol) ~ 1.2e-6, so Vol ~ 1e4 for chi 12–24.
  - Quantum (monopoles, M_PS/H_inf > 3): 0.9–1.1 at 1e4, 1.7 at 1e5, 2.7 at 1e6, so Vol* ~ 1.7e6.
  - Geometry (hidden EFT): Vol > 8.3e5.
  - Negative space: Y_p IN throughout; D/H at its known EDGE.
- **No window has all four IN.** Two independent axes (monopoles and hidden glueballs) agree on Vol ~ 1e6; n_s is the outlier.
- **Derived requirement:** n_s at C* with Vol* needs chi_eff = C* 4 (2pi)^3 Vol* ~ 2000, above the KS maximum |chi| = 960.
  - The alpha' coefficient xi ~ chi g_s^(-3/2) points to weaker coupling, g_s ~ 0.6 effective (a ~2x enhancement). Hypothesis-level: it conflicts with v6's knot value g_s = 1.155.
- Files: c70_four_axes.py, C70_four_axes.json.

## C71 — zoom-out pattern and the inflaton–breaking coupling (exploratory; no prereg)
- **Volume ladder** X = M_P Vol^(-k):
  - M_s 0.500, M_KK 0.667, Lambda_hid 0.626, m32 1.11, M_PS 1.29, H_inf 1.32, m_vol 1.72, M1/2 2.00, M_SUSY 2.11, T_rh 2.19.
  - The sixths spacing is NOT significant: mean distance to the nearest n/6 is 0.035 against 0.042 for random, and M_s and M_KK sit there by construction.
- **The real coincidence:** M_PS (quantum axis, from running) and H_inf (scalar axis, from the CMB) share one rung, within a factor 1.3.
- **n_s:** the inflation engine depends on C alone (rings.pattern(C, T_R)). n_s pins C = chi_eff/(4 (2pi)^3 Vol), so Vol ~ 1e6 needs a new inflation sector or chi_eff ~ 2000. Derived constraint, not a knob.
- **U29, inflaton–breaking coupling.** m^2 = -c_H H^2; lambda = -3/2 + sqrt(9/4 + c_H); monopoles diluted if the breaking completes >= 20 e-folds before the end.
  - Requirement **c_H >= 0.185** (c_H 0.2 -> N_roll 32; 1.0 -> 7).
  - Sign: D7 matter has modular weight n = 1 against the volume (K ~ |phi|^2 / Vol^(2/3)), so the leading Hubble mass cancels by no-scale, the same structure that sequesters. The sign is set by subleading terms (alpha', loops, the inflaton F-term): **derive-next**.
  - U29 EDGE.
- **Board:** 36 IN / 11 EDGE / 1 OUT (PS_vectorlike, pending the C68 curve wheel). Compass A/B below.

## C68 result — curve wheel with B-field on the 4 leads: CLOSED (structural)
- ba62db3455d4: 221,304 and c74a794f2c84: 377,128 B-field-shifted candidates, all with non-integer d_k. 6c564a0f9918 and 6c15f5777cb8 timed out (1152 / 1024 admissible B).
- **Structural reason (E16 gate, rigorous):** a B-field shifts the component degree by B.gamma_k, and gamma_k lies in C. Sp(1)_R on C needs B|_C = 0, so B.gamma_k = 0. The B that would fix the degrees is exactly the one Sp(1) forbids.
  - U(2)_R instead gives an even n_R (C65), so it cannot give 3.
  - Hence **PS breaking on a reducible A–C curve is closed for every fold whose d_k come out half-integral**, which is all four leads (0 integer cases in about 1.2M candidates, C67b/C68).
- Still open in the library: the 8 folds with fixed copies or mixed copy counts (C67 skip list), and genus >= 2 irreducible A–C curves (none among the leads).

## C72–C73 (30 Nov 2026, overnight) — per-cluster pairing stage 3 on 9 folds; first stage-3 pass; stage 4 fails on the D7 tadpole
- C72: fold_wheel takes per-ray pairing (swap / sigma-fixed copies); seam 9/9. Stage 3 on 9 folds (timeout 1500 s each):
  084c PASS3; 4fce, c633, d730 no pass; 41fe, 89c9 killed (memory); 9b83, a331, a611 timeout.
- 084cfcc067e4 (O7 = x2, room 59, bulk 5.07): U(4)@D1 x Sp(1)_L@D6 x Sp(1)_R@D7, A-C one irreducible genus-2 curve (vector-like (4,1,2) allowed by RR),
  n_L = -3, n_R = +3, I_S = 0, D-term in curve cone, budget 57.07 / 59. Whitney flux cancels I_AW (cost 0). Anomaly-free.
- Stage 4 (c72_stage4.py): FAIL. D7 tadpole: 8 D_O7 - 8 D1 is NOT effective (U(4) on D1 alone overshoots); B-C (D6-D7) do not meet (no Higgs bidoublet).
- C73 scan over every spin Sp(1)_L choice: tadpole fails for all (it fails for U(4)@D1 alone). Fold 084c closed for this A-C pair.
- Lesson -> protocol: the D7 tadpole and the B-C Higgs meet depend only on (A,B,C), so they gate BEFORE the flux search (C74).
- Bug fixed: C72 wrote every fold to the same JSON (only the last survived); now one file per fold.

## C74–C76 (30 Nov 2026, overnight) — tadpole-gated stage 3 closes the 9 remaining folds
- C74 (c74_stage3.py): D7 tadpole for U(4)@A alone, then (A,C), then (A,B,C) with B-C meeting (Higgs bidoublet), all before the flux search.
- C76: fold_wheel builds the toric Kahler-cone generators lazily (cytools dualize() hung at large h11 on 9b83/a331/a611; stage 3 never uses them). Seam c64_validate: all match True.
- Results (full Jacobian h21-, no optimistic inputs):
  | fold | O7 | A with tadpole OK | (A,B,C) tadpole + B-C meet | breaking curve | PASS3 |
  |---|---|---|---|---|---|
  | 084c | x2 | 0 | - | - | no |
  | 41fe | x1 | 1 | 0 | - | no |
  | 4fce | x0 | 17 | 0 | - | no |
  | 89c9 | x0 | 0 | - | - | no |
  | 9b83 | x0 | 0 | - | - | no |
  | a331 | x4 | 28 | 22 | 6 (B ok for Sp(1)_R: 48) | no: no I_S = 0, n_R = 3 flux in |c| <= 2 |
  | a611 | x0 | 0 | - | - | no |
  | c633 | x0 | 12 | 0 | - | no |
  | d730 | x1 | 23 | 19 | 1 (B ok: 8) | no: no I_S = 0, n_R = 3 flux in |c| <= 2 |
- Verdict: no fold in the C52 stage-2 list hosts PS U(4) x Sp(1)_L x Sp(1)_R with SM breaking, D7 tadpole and a Higgs bidoublet.
  The wall is the D7 tadpole (8 D_O7 cannot absorb a U(4) on a divisor big enough to carry the breaking curve) together with the D3 room.
- Search limit (not structural): flux coefficients |c| <= 2 on a331 and d730. Larger |c| raises -F^2 and the budget, so a pass there is unlikely but not excluded.
- c_H wheel not run: it was conditional on a stage-4 survivor.

## C81–C87 (30 Nov 2026) — corrected-index rerun (PREREG C81), needs wheel, triangle screen, filtration wheel
- C81 (locked, sha 40caecaf): fold_wheel.sa_index (O7C = 1) + positive_control gate (0811.2936) in every script. Library 77 pairs: 76 no pass, 69aa x4 OPEN (timeout). 467f: no pass (no spin Sp(1)_R partner).
  R1 467f PS on copies stands (copies miss O7 and images). R2 U(5): with O7C = 1, I_A = 2 int D.D_O7.F when I_S = 0 -> three 10s impossible (parity, exact).
- C83 needs wheel: stop gates room 23, U(4) tadpole 20, tadpole+Higgs-meet 16, I_S/n_R 10, breaking 6, n_L 2. Compass: room rho +0.76 (deep median 77 vs 6), h11- +0.36.
  On the two deepest pairs the only Sp(1)_L allowed by tadpole + B-C meet never meets the U(4): n_L = 0 identically.
- C84 flux-free triangle screen over cy_index_v2 (517 folds, h11 <= 45; split cluster rays excluded): 1101 pairs, 187 PASS on 148 folds, rooms up to ~1000.
- C86 (same locked gates, wider population): 4 PASS3; stage 4 ALL for 43f5 x3, 8b04 x3, 90221 x2 (76d8 fails Whitney). All have B∩C = P1(s): no Higgs zero modes (h0(K^1/2) = 0).
- C87: exact Smith-normal-form flux solver (fold_wheel.solve_flux; regression: reproduces C72's old-coefficient pass, none at O7C = 1) + Higgs gate H1 (B∩C genus >= 1).
  Filtration wheel on all 187: 186 closed EXACTLY (124 linear system unsolvable, 54 no Higgs curve, 6 tadpole/meet, 2 breaking), 1 (047f x2) reaches the quadratic window
  but every solution fails per-component integral degrees (kbox 1..3). No fold with families + breaking + Higgs in the index (h11 <= 45).
- C88 board fit (scalar axis): 90221 x2 allows g_L = g_R in its D-term Kahler region, hidden room 145/195 -> best partial; 43f5 room nearly full; 8b04, 76d8 cannot reach g_L = g_R.

## C89–C92 (30 Nov 2026) — new folds made, ten candidates with families + breaking + Higgs curve, put on the board
- C89: design wheel (polytope moves) mostly non-reflexive (121/124). Toric hit on 90221 x2 traced: Sp(1)_R divisor D9 is NOT spin in the refined ring
  (D9.D9.E = -1 on each Z2 copy at rays 13, 16); no recombination D9 + copies is spin (16/16). Toric screen now copy-aware (C90 spin rule).
- C90: made new folds: enumerated quasi-smooth, well-formed weighted CY hypersurfaces with d <= 60 not in cy_index_v2: 931 new (sample all reflexive).
  Triangle + Higgs-curve screen: 1653 pairs, 176 PASS. Exact stage 3 (+H1): 16 PASS3; stage 4 ALL: 10 (6 fail Whitney/anomaly).
- C92 scalar axis: no candidate allows vol(B) = vol(C); with two zero-flux Sp(1)s alpha_L^-1/alpha_R^-1 = vol(B)/vol(C) exactly, so M_PS is DERIVED per candidate
  from the C69 running: windows 1e3..1.8e11 GeV for 6 candidates; 4 have no matching scale (ratio outside the running reach 0.45-1.37).
- C92 board (C held fixed: Vol = 2.055e4 chi/24, chi -> 2(h21 - h11); fold_tadpole -> room - budget): best w1-3-6-13-22d45 x4 (h11 27, h21 111),
  U4@D5 x Sp(1)L@D4 x Sp(1)R@D3, budget 78/683, Higgs curve genus 7, M_PS <= 6.3e6, Vol 1.4e5, hidden SU(N<=8) on 5 clean dP-type cycles: 37 IN / 11 EDGE / 2 OUT
  (OUT: U28 monopoles - M_PS << H_inf; U23 proton - premise is GUT X bosons at M_s, which a PS visible sector does not have: premise to re-derive).
- Open for every candidate: Higgs count h0(K_C^{1/2}) (spin structure on B∩C; genus 1 -> 0 or 1, higher genus may give too many doublets); U(1) masses; the dark axis
  (b from the hidden cycle, kinetic mixing = 0 at tree level for clean hidden cycles); monopole dilution (late modulus decay) for low M_PS.
- NOTE: board chi = 24 for 467f used the sign h11 > h21 (chi > 0, xi < 0); flagged, not changed.

## C93 (30 Nov 2026) — the open items put on the wheel
- New board unit U31 (candidate fold): PS_coupling_match, higgs_count (h0(K^1/2) on B∩C, generic = theta parity; parity not derived -> EDGE), hidden_clean, dark_mixing.
- U28 monopoles upgraded (E22, Kibble relic, Preskill 1979); U23 proton upgraded (E23, PS + Stuckelberg-massive U(1)_B; all 10 candidates have it massive).
- Board, per candidate (C fixed, chi -> 2(h21-h11), M_PS = top of its derived window):
  w1-3-6-13-22d45 x4: 42 IN / 12 EDGE / 0 OUT (M_PS window [2e6 K_L->mu e bound, 6.3e6] GeV -> PS leptoquarks within ~3x of the K_L -> mu e reach; Vol 1.4e5).
  w1-1-4-6-12d24 x4: 39 / 15 / 0. Others 1-3 OUT (PS coupling match, Neff at large chi, tadpole room, PS scale).
- Fold 45 remaining EDGE: Higgs count (theta parity on the genus-7 B∩C), c_H, v6 f_S, and data waits (running, theta12, D/H, DESI x3, N_eff, hidden EFT).

## C94 (30 Nov 2026) — goalposts staged for fold 45; couplings from the fold; dark-axis lock
- Gauge couplings from fold 45 (E24): c_A = -F^2/2 = 13.0; with tau_B/tau_C fixed by alpha_L/alpha_R and tau_A/tau_B in the D-term region [0.11, 0.485],
  the measured couplings need Re S in [2.25, 3.48], i.e. g_s in [0.29, 0.44] for M_PS in [2e6, 6.3e6] GeV (a4^-1 49.1-49.7, aL^-1 40.8, aR^-1 71.7-74.2 at M_s). Perturbative. -> U27 v6_fS IN for fold 45.
- U29 reframed (E22): breaking during inflation only needed if the Kibble relic is not harmless.
- PREREG C94 (sha 592202f1…) locks H_STEP vs H_BUILD with fingerprints and scoring before any computation.
- Board, fold 45: 44 IN / 10 EDGE / 0 OUT. Remaining EDGE: Higgs count (theta parity, theory), hidden EFT (fold-specific Lambda, theory), N_eff, and data waits (running, theta12, D/H x2, DESI x3).

## C95 (30 Nov 2026) — the three theory EDGEs worked on the wheel (cached rings)
- Higgs count: tried the restriction-parity shortcut h0(theta) = chi(S, M) mod 2 with M = (B + C)/2 on S. SELF-CHECK FAILED: parity from S = B and S = C disagree on
  candidates where both are defined, and chi is half-integral on others. Shortcut REJECTED (not used). theta = (B/2)|_B + (C/2)|_C restricted to Sigma mixes two surfaces;
  needs genuine line-bundle cohomology. Light stays EDGE.
- Hidden scale on fold 45: over the D-term Kahler region the clean cycles (D12, 19, 20, 21, 23) have tau_H <= 0.50 vs tau_B = 40.8 -> alpha_h^-1 < 1 at M_s:
  no weakly coupled hidden SU(N) (glueball > M_s). These are small LVS-type cycles (natural for non-perturbative stabilisation), not a glueball sector.
  New light U31:hidden_weak OUT for fold 45. Dark matter on fold 45 must come from elsewhere (LSP / axions), not hidden glueballs on these cycles.
- Thread: fold 45 has exactly one D^2 = 0 divisor, D5 = the U(4) divisor. If the thread is the fibre modulus (fibre inflation), the inflaton cycle carries the
  visible SU(4): couplings move during inflation; safe only if the thread is static after inflation (record: tau_1 sits at its minimum, V = 0). Light EDGE.
  Volume branch for glueball DM: b = -sqrt(3/8) = -0.612 (not applicable on fold 45 given the above). b for H_BUILD stays the record value -0.074 per PREREG C94.
- Board, fold 45: 44 IN / 11 EDGE / 1 OUT (U31:hidden_weak).

## C96 (30 Nov 2026) — astrophysics and lab data tied to the wheel
- Registry (+5, 1 refreshed): theta12 JUNO 207 d (2609.37895) 0.3036 +- 0.0064; K_L -> mu e < 4.7e-12 (E871); alpha-dot/alpha (1.0 +- 1.1)e-18 /yr (Yb+ clocks, 2021);
  MICROSCOPE eta (-1.5 +- 2.7)e-15; MACRO monopole flux < 1.4e-16; NANOGrav 15yr A = 2.4e-15. DESI DR3: not public yet (search 30 Nov 2026).
- U4 theta12 now reads the registry (E18 refresh): ring1 TM1 sin^2 theta12 = 0.3182 vs JUNO 2026 -> pull +2.28 -> OUT, board-wide (was +1.03, EDGE).
  TM1 (|U_e1|^2 = 2/3) is the neutrino-ring ASSUMPTION, not fold-derived; it is now disfavoured at 2.3 sigma. Neutrino mixing must come from the fold (derive-next).
- New unit U32 (fold observables vs data): K_L -> mu e from M_PS (BR ~ 4.7e-12 (1.9e6/M_PS)^4), alpha drift and EP (static thread -> 0), monopole flux, GW peak of the PS transition.
- Fold 45 (M_PS 6.3e6): BR(K_L -> mu e) = 3.9e-14 (IN; 120x below the bound; at M_PS = 2e6 it reaches the bound), alpha drift IN, EP IN, monopole flux IN, GW IN (SUSY PS: not first order).
  Board: 49 IN / 10 EDGE / 2 OUT (theta12, hidden_weak). w1-1-4-6-12d24: 46 / 14 / 1 (theta12). Two candidates now OUT on K_L -> mu e (M_PS too low).

## C97 (30 Nov 2026) — dark ladder on the wheel (fold 45)
- Decoupled hidden slots (miss A, B, C): 5 (D12, 19, 20, 21, 23), all dP-type with tau_H <= 0.50: strongly coupled. No decoupled weak dark ladder.
- The wheel bounces to PORTAL slots: weakly coupled divisors that meet visible stacks. Cleanest: D15 meets only the two SU(2) divisors (B = D4, C = D3, whose meeting
  curve is the Higgs curve), tau_H <= 8.07, SU(N <= 10), no chiral (4, N) messengers (vector-like (2, N) only); D6 meets only SU(2)_L, tau <= 4.11.
- Dark ladder on D15 at tau_max: glueball 9.6e12 (SU(2)), 1.6e14 (SU(3)), 1.5e15 (SU(5)) GeV; volume rungs 1.05 / 0.81 / 0.62. SU(2) sits on the inflation rung (H_inf 5e12, rung 1.10):
  superheavy dark matter made gravitationally at the end of inflation (Chung-Kolb-Riotto 1998) is natural for m ~ H_inf. Abundance not yet computed.
  Heavy and confined: no N_eff, cold in lensing (no small-scale suppression). "Reverse thread": the dark ladder sits at the UV end, the visible ladder below.
- U33 dark ladder unit. Fold 45 board: 51 IN / 12 EDGE / 2 OUT (theta12 TM1, hidden_weak on decoupled cycles).
- Volume-rung ladder (M_P Vol^-k): string 0.5, inflation 1.1, PS 2.3, EW 3.1, proton 3.6, electron 4.2, neutrino 5.6, dark energy 5.8. NUMEROLOGY unless a mechanism
  fixes the power; only mechanism-backed rungs may be scored (rule to be locked before any use).

## C98 (30 Nov 2026) — flavour and dark abundance on the wheel (fold 45)
- Yukawa points: A.B.C = D5.D4.D3 = 2 -> (4,2,1)(4bar,1,2)(1,2,2) couplings at 2 triple points: Yukawa rank <= 2 at leading order -> one family massless at tree level
  (natural light first generation; its mass from corrections). U34 light_yukawa IN, light_generation IN.
- Neutrinos: PS fixes Y_nu = Y_u (m_D ~ m_t). The PS-VEV Majorana route M_R ~ M_PS^2/M_s = 6e-3 GeV FAILS (m_nu ~ 5e6 GeV). Needed M_R = 6.0e14 GeV for m_nu = 0.05 eV
  -> stringy E3 instanton with 2 pi tau = 2.38 (tau = 0.378). Fold 45 has two sigma-invariant cycles meeting U(4) and SU(2)_R with tau in range: D7 (chi 9) and D17 (chi 4).
  Mechanism available; instanton zero-mode structure (O(1) projection, charged modes) not yet checked -> EDGE. Neutrino mixing will come from that structure (derive-next).
- Dark abundance (gravitational production, Y = c T_RH H_e/(4 M_P^2), c ~ 1e-4..1e-2 for m ~ H_e): Omega h^2 ~ 40 .. 2e4 for the SU(2) dark glueball (9.6e12 GeV):
  OVERPRODUCED by 300x-2e5x unless the m > H_e exponential suppression is ~1e-3..1e-5 (not computed) or the dark sector is conformal at production (pure YM: little
  gravitational production). Heavier SU(3)/SU(5) glueballs are more suppressed. EDGE: needs the actual Bogoliubov integral.
- Board, fold 45: 53 IN / 14 EDGE / 2 OUT.

## C99 (30 Nov 2026) — balance: every fold-45 requirement at ONE Kahler point
- Scale fixed by tau_B = alpha_L^-1(M_s) = 40.83. Jointly satisfiable at one J (D7 or D17 instanton): g_s 0.42-0.44 (IN), instanton tau 0.377-0.379 (IN), dark D15 tau 2.52 (IN);
  PS ratio off by 21% (log residual 0.21-0.22) once the others are imposed.
- VOLUME DOES NOT BALANCE: at tau_B = 40.83 the U(4) D-term slice reaches at most Vol ~ 108 (max Vol/tau_B^1.5 = 0.42; without the D-term 7.6 -> ~2e3), while the board's
  n_s fit (C fixed, chi 168) needs Vol = 1.44e5. Other fold-45 fluxes (10 D-term planes): max 0.56 -> Vol <= 146.
- All ten candidates: max Vol at tau_B 33-148 except w1-1-5-6-12d25 (1.48e5) and w1-2-10-12-25d50 (4.6e3); their joint balance (PS ratio + g_s + Vol) fails badly (residuals 1-7 in log).
- Reading: the visible D7 stacks sit on cycles that the large-volume (Swiss-cheese) direction must grow with; LVS wants the visible sector on a SHRINKABLE local cycle
  (sequestered, branes at a singularity) - the 467f route (PS on Z11 dP1 copies) had that but no SM breaking; the new folds have SM breaking but no LVS balance.
  Next target spec: PS + breaking curve + Higgs curve on a LOCAL (shrinkable, blow-up/copy) cycle set, D-term compatible with a large volume.
- New unit U35 volume_balance. Fold 45: OUT (reach 108 vs 1.44e5).

## C100–C101 (30 Nov 2026) — on the wheel: local-volume gates, phases, nested flip cycle, neutrino instanton
- fold_board gained local_volume (visible cycles small while Vol grows, R_MIN dial) and volume_balance (same on the U(4) D-term slice) + LOCAL dial (sigma-fixed copies as stack sites).
  176 rows, 7 compass rounds (KBOX 1-2, R_MIN 550 and 100, bulk x0.5): binding local_volume ~142-147, flux_linear ~20-31, room 2-8; ZERO all-IN at any dial. Wall is general.
- Phase dial (flops) in fold_wheel (phase = k-th distinct FRST): the six leading folds each have ONE phase -> no flop escape for them.
- wheel.py cycle (nested wheels: outer layer first -> centre flip -> outward, on spin_changed): fold 45 leveled in one cycle; the Vol ~ 1e2 flip breaks the inflation
  engine (C leaves its domain). The particle side wants Vol ~ 1e2, the CMB side 1.4e5: the two ends pull the volume apart.
- Neutrino E3 check (self-check by charge): E3 charges under U(1)_A are multiples of N_A = 4 (Blumenhagen-Cvetic-Weigand); nu_R nu_R in (4bar,1,2)^2 carries -2:
  a single E3 cannot generate M_R (D7: I(E,A) = -2, D17: +3; both rigid, chi(O) = 1). C98's "mechanism available" is WITHDRAWN -> U34 neutrino_mass OUT for E3-direct.
  Alternatives (derive-next): inverse seesaw with portal singlets, or Dirac neutrinos with suppressed Yukawa (breaks Y_nu = Y_u at the PS scale).
- build_rings.py (wheel infra): phases + caching the 773-index rings (orbifold-rich, 467f family) for the fold board - running.

## C102 (30 Nov 2026) — refraction, poles, twist, spin, strings quantified on the wheel (U36)
- Birefringence: beta = c_gamma alpha dtheta/(2 pi). Record lock BIREF-NULL (beta = 0, dtheta = 0: no light rolling axion since recombination; fold 45's thread axion
  is eaten by the Stuckelberg U(1)_A). Data ACT + Planck 0.277 +- 0.057 deg (not absolutely calibrated) -> z = -4.9 at face value; EDGE until a calibrated beta.
- Cosmic strings: G mu = (M_str/M_P)^2; fold 45 makes no string-scale strings in modulus inflation; PS-scale strings G mu = 6.7e-24 << 1e-10 (NANOGrav): IN.
- Twist/torsion flux: G3 must fit the D3 room left (604.9) and cover the h21- stabilisation minimum (26.1): IN (margin 579). Explicit W0 = int G3 ^ Omega: EDGE.
- Poles: poles.py (sigma-fixed strata of x_k -> -x_k with lambda in C*): fold 45 x4 -> one O7 + one isolated O3 candidate at the Z22 vertex [0:0:0:0:1] (pre-resolution);
  room shift +N_O3/4 = +0.25 (negligible). 467f x0: one O7 + one O3 candidate on the (x0, x4) stratum (1 point). IN.
- Spin: eta_B = 6.12e-10 registered; no mechanism on the wheel (leptogenesis blocked with the E3 route; axiogenesis/Affleck-Dine derive-next): EDGE.
- Fold 45 board: 56 IN / 16 EDGE / 4 OUT.

## C103 (30 Nov 2026) — breathing scan (whole field at once), wheel.py breathe
- Cohesive breath (16 continuous dials scaled together): fold 45's board holds with ZERO flips from -50% to +20% and +50% flips only Y_p (EDGE); +100% flips N_eff, pattern,
  BBN; -100% breaks the engine (C ~ chi/Vol divides by zero). Coherence radius 50%: the field is cohesive.
- Per-dial resonance radii (stiffest first): chi 20% (n_s), Vol 20% (n_s), m32 20% (Y_p), delta 20% (Y_p); everything else >= 100% or engine-limited; slack: N_star, bulk_min.
- Reading: the tuned direction is chi/Vol (n_s fixes C = chi/(4(2pi)^3 Vol)); a cohesive breath keeps that ratio and the board does not notice. The volume wall (C99)
  is exactly a push along Vol alone - the one direction the field is stiff in.

## C104 (30 Nov 2026) — helix + multi-anchor triangulation (GPS fix) on the wheel
- helix.py: three strands (P particles, G geometry centre, C cosmology) measure the same rungs; centre flip switches the lead strand. gps.py: each rung measured by
  several anchors at once (sigma from the breathing radius), ONE Kahler point for all anchors (internal triangulation, D-term + cone constraints), leave-one-out
  names the culprit; candidates run in parallel (Pool 2). Modes: wheel.py gps / helix.
- 1277-row fold board (old index + new folds, base dial): binding room ~551, local_volume ~213, U4 tadpole ~184, SpR spin ~140, triangle ~69, flux ~63, Higgs ~57; 0 all-IN.
- GPS joint fix over the 20 stage-3 candidates: for fold 45, 90221 x2 and w1-1-4-6-12d24 the leave-one-out removes ALL tension (T 1408 -> 0.7, 461 -> 0.0, 1721 -> 0.0)
  when the n_s:Vol anchor is dropped: couplings (g_s in (0,1)), PS ratio and the D-term slice are mutually consistent at one Kahler point.
  CULPRIT = the n_s -> Vol anchor, i.e. the generic inflation map C = chi/(4(2pi)^3 Vol). Next: derive each candidate's own inflation (fibre inflation on its D^2 = 0
  divisor; fold 45 = D5) and replace that anchor.

## C105 (30 Nov 2026) — the culprit anchor replaced: fold 45's own fibre inflation (PREREG C105, sha 1c205aa4…)
- U37 (locked benchmark 0808.0691): n_s 0.970 (leading-order plateau check 0.963), r 0.0054, V0 = 24 pi^2 eps A_s -> M_inf 8.8e15 GeV; n_s no longer fixes the volume.
- Candidate fold45_fibre: Vol = 108 (the particle side's D-term slice reach at tau_B 40.8) -> W0 needed 0.032 (natural), M_s/M_inf 27 (EFT ok): U35 volume_balance OUT -> IN;
  U37 n_s IN, r IN, W0 IN, EFT IN, fibre on the visible U(4) cycle EDGE. Thread-branch unit U4 kept at its rest C (its lights belong to the thread branch).
- NEW BINDING RUNG: the SUSY scale. With m32 derived on this branch (sqrt(g_s/8pi) W0 M_P/Vol = 8.8e13) and strong sequestering (p = 1): M_S = 8.1e11 GeV, above the
  Higgs-stability bound 2.3e10 -> U13 stability OUT, U12h no tan beta for m_h (OUT). Along the whole fibre branch (Vol 1e2..1e6) M_S stays 4e10..8e11: the Higgs anchor
  fails for every volume. The wall has moved from "volume" to "SUSY scale vs Higgs mass" (high H_inf -> high m32).
- Next: soft masses derived on fold 45 (sequestering power from where the visible branes sit; the visible cycle is the fibre, NOT a shrinkable blow-up -> sequestering is
  weaker, p < 1, which makes it worse) -> the remaining routes are a lower inflation scale (smaller A_s-compatible V0 needs a different plateau) or split SUSY with tan beta ~ 1.

## C106 (30 Nov 2026) — seeded wheels: start at every corner, every axis end and the centre (wheel.py seeds)
- Axes (box): Vol 1e2..1e6 (log), C_loop 0.1..10 (log), sequestering power p 0.5..2, N_e 50..62. 25 seeds (16 corners, 8 axis ends, centre), local descent from each.
- Exposed a discontinuity in U37 n_s(N_e) (benchmark only at N_e = 58): fixed continuous (PREREG C105 deviation 1).
- Basins (fold45_fibre, m32 re-derived at every point): best 63 IN / 15 EDGE / 3 OUT at Vol ~ 1e2, N_e 59-62, any C_loop, p >= 1.6;
  OUTs left = hidden_weak, neutrino mass (E3 charge), theta12 (TM1 ring) - none of them the volume or the Higgs.
  Every basin with p <= 1.25 keeps the Higgs/stability OUT; every basin at Vol >= 1e5 brings back volume_balance and fibre W0 OUT.
- Requirement read off the basins: soft masses M_S = m32 / Vol^p with p >~ 1.6 at Vol ~ 100. A D7 visible sector on the fibre is NOT sequestered (generic p ~ 0.5),
  so the requirement points to a sequestering mechanism that fold 45 does not obviously have -> derive p on the fold (next); expected pessimistic.

## C107 (30 Nov 2026) — soft masses and the zero crossing on the wheel (U38)
- No-scale: D7 matter with modular weight 1 -> m0 = 0 at leading order ("damn near 0"); residual m0^2 = s m32^2/Vol with sign s scanned through zero.
  Gauginos M_1/2 ~ m32 on a bulk visible cycle (fold 45: the fibre), ~ m32/Vol if local/sequestered. Stops ~ sqrt(m0^2 + 4.5 M_1/2^2).
- Scan (fold45_fibre, m32 derived from the fibre amplitude at each volume, N_e 60):
  bulk visible (fold 45 as it is): m_stop 1.7e14 (Vol 1e2) .. 3.7e15 (1e4): soft OUT at every volume and sign;
  local visible (sequestered gauginos): m_stop 1.7e12 (s = 0) .. 8e12 (s = +1) at Vol 1e2, 3.7e11-1.7e13 at 1e4: still OUT (bound 2.3e10, Higgs stability);
  s < 0 with local visible: tachyonic squarks (OUT) - the flip has to happen only in the Higgs direction (radiative), not in the squarks.
  Zero crossing of m_Hu^2 (leading log): Q_x ~ 2e9-4e10 GeV for local visible with s > 0 - far above the weak scale (EDGE).
- Reading: the root is m32 ~ 1e14 GeV, tied to the high fibre-inflation scale (M_inf 8.8e15). Even sequestered (p = 1) and with the no-scale zero, the stops
  sit 70x above the Higgs-stability bound. The Higgs rung needs soft masses ~ m32/Vol^2 (p ~ 2) or an inflation sector whose scale does not set m32.

## C108 (30 Nov 2026) — all goalposts on the machine; SUSY-vs-inflation escape test (PREREG C108, sha 5afb2919…)
- goalposts.json (G01-G20) + wheel.py goalposts: every goalpost with its live lights, kind (theory / data / tool) and next action. fold45_fibre: 62 IN / 16 EDGE / 6 OUT;
  open theory OUT: G07 SUSY vs Higgs, G09 nu masses, G10 theta12, G11 DM; EDGE theory: G03 (tool), G08, G12, G13, G14; data waits: G15-G18; IN: G01, G02, G04, G05, G06, G19, G20.
- U39 (locked): H_inf from the fibre r = 0.0054 is 1.8e13 GeV; with m32 >= H_inf (Kallosh-Linde) and stops 2.1 m32/Vol^p:
  bulk D7 (p = 0, fold 45 as it is): Higgs needs r <= 2e-9 -> OUT;  local D7 (p = 1): r <= 2e-5 (Vol 1e2) .. 2e-3 (Vol 1e3);  D3 at a singularity (p = 2): any r.
- Sharp statement: a tensor signal r ~ 5e-3 (fibre benchmark, SO/LiteBIRD reach) forces the visible sector onto D3-branes at a singularity (p = 2) or a local D7 sector
  at Vol >~ 3e3. Fold 45's D7-on-the-fibre visible sector cannot hold the Higgs with its own inflation. Next machinery: D3 quivers at dP singularities (PS + breaking + Higgs).

## C109 (30 Nov 2026) — the loom, and the D3-at-singularity visible sector (PREREG C109, sha 3141b199…)
- loom.py: the whole wheel set as one machine (warp = shared threads, weft = layers, heddles, shuttle = cycle, beater = gps, tension = breathe, hoop = seeds,
  jacquard = goalposts + config, upholstery = full board). loom.py warp: Vol is read by 20 units, m32 by 12, H_INF 6, T_rh 6. Loose thread found: the board's H_INF is a
  constant while U39 computes H_inf from r (two threads for one quantity) - to tie next.
- quiver.py (AIQU hep-th/0005067 eqs 3.6-3.9): CONTROL PASS (the paper's SM 3,2,1 and LR 3,2,2 models satisfy the tadpole). Pati-Salam n = (4,2,2) on C^3/Z_3:
  4404 tadpole/anomaly-free D7 completions (minimal 12 D7s). 33 sector = 3 x [(4,2b,1) + (1,2,2b) + (4b,1,2)]: 3 families AND 3 Higgs bidoublets automatically;
  Yukawa eps_ijk <H_k> antisymmetric -> rank 2 (light first family).
- All D3 couplings equal at the orbifold point: exact PS unification g4 = gL = gR at M_s = 1.0e16 GeV, M_PS = 7.6e12 GeV, alpha^-1 = 41.3 -> Vol = 5.9e4
  (the board's alpha_G^-1 41.2 and the CMB-side volume range both recovered without input).
- Soft-scale thread tied (U38 now shares seq_power with U12/U13). Candidate quiverZ3_PS (p = 1, cited strong sequestering 0906.3297): m_stop 1.5e9 GeV, M_S 6.4e8,
  tan beta 1.3 from m_h, stability IN, EWSB IN: G07 (SUSY vs Higgs) IN. Board 54 IN / 28 EDGE / 4 OUT; OUT: neutrino mass (E3 rule carried over - to redo for the quiver),
  theta12 (TM1 ring), monopole/PS-scale items per below. Most EDGE are global-embedding unknowns (the CY hosting the Z_3 point: chi_eff ~ 69 needed for n_s, room, flux).
- Monopoles: M_PS/H_inf = 1.5, breaking after inflation -> Kibble relic overcloses; needs c_H >= 0.2 (breaking during inflation) - the old c_H item is back.

## C110 (30 Nov 2026) — sequence run: inflation thread tied, global hosts for the quiver, neutrino and monopole units
- Inflation-scale thread tied: U39 reads the board's H_INF (5.0e12 -> r 4e-4) unless a branch sets r (fibre). One thread now.
- U40 quiver extras: PS-VEV Majorana mass M_R = M_PS^2/M_s = 5.8e9 GeV -> m_nu = m_t^2/M_R ~ 5 keV: OUT. Inverse seesaw with 77-sector singlets available: EDGE.
  Monopoles: PS must break during inflation -> H_inf <= M_PS/3 = 2.5e12 GeV -> r <= 1.0e-4 (quiver PREDICTION; the record's thread r 5.4e-4 is 5x too high: EDGE).
- embed_screen.py over the ring cache (1277 rows): 493 fold/O7 pairs carry an invariant, non-fixed P^2 (a Z_3 point). chi_eff = 72 (n_s needs ~69 at Vol 5.9e4) with room >= 170:
  02f107a598fb x1, 1fc04cbda39d x1, 8a75f0913562 x1, a1edba97382a x1, adf9c88ce30c x1, e820784fe8c5 x1 - all with the P^2 shrinkable at large volume
  (Vol/tau_P2^1.5 up to 1e17-1e23) and extra rigid dP divisors for LVS stabilisation. Chosen host: adf9c88ce30c = P(5,20,3,4,8)[40], h11 9, h21 45, O7 x1, P^2 = D5,
  LVS cycle D6 (dP8), room 264, h21- ~ 28.
- Board quiverZ3_host: 55 IN / 30 EDGE / 4 OUT. OUT: neutrino (E3 light; inverse seesaw EDGE), theta12 (TM1 ring), +2 fold-45-specific lights not applicable to the quiver.

## C111 (30 Nov 2026) — neutrino masses in the quiver: inverse seesaw quantified
- nu_R (in (4b,1,2)) pairs with a 77-sector singlet S through <H(4,1,2)> ~ M_PS = 7.6e12; S has a Majorana mass mu at the bulk-D7 (unsequestered) soft scale
  mu = m32/sqrt(Vol) = 1.6e11 GeV; PS fixes m_D(nu_3) ~ m_t. m3 = m_t^2 mu / M_PS^2 = 0.081 eV (atmospheric scale 0.05 eV: within a factor 1.6, O(1) couplings not fixed).
  Normal-ordering sum 0.090 eV vs DESI DR2+CMB 0.064 (95%): EDGE (needs an O(1) coupling ~0.6). No new scale was put in: the neutrino mass scale comes out of
  M_PS (unification), m32 and Vol (the board).

## C113 (30 Nov 2026) — the field mirror: everything at once (field.py, wheel.py field)
- Architecture laid out like the field: SOURCES (geometry facts computed from the fold/quiver + host ring), MASTER (true choices only), STRINGS (one thread per derived
  quantity: Vol/unification -> M_s; W0, g_s, Vol -> m32; branch -> H_inf, r; M_PS -> monopole relic; geometry -> chi_eff, room, budget), LENSES (every board unit),
  COLLECTION (all lights at once + ledger: master choices vs registry anchors). Branch applicability: lenses that belong to another branch are marked n/a, not OUT.
- quiver_field (host adf9c88ce30c x1, thread r 4e-4, W0 10, g_s 0.38, p 1): unification string gives M_s 9.4e15, M_PS 7.75e12, alpha^-1 41.3, Vol 6.65e4; chi_eff 72 from the host.
  53 IN / 22 EDGE / 4 OUT with 5 master choices against 31 anchors. OUT: monopole flux (the one-thread relic exposed it: with r = 4e-4 PS breaks after inflation
  and the Kibble relic overcloses - the hand-set Omega in quiverZ3_host had hidden this), flavour hierarchy + neutrino ordering (eps_ijk leading order), axion DM (isocurvature).
- fold45_field (fibre, Vol 108): 62 IN / 18 EDGE / 6 OUT: Higgs/SUSY (bulk D7), neutrino (E3), theta12 (TM1).

## C114 — field mirror completed: every dial wired, fermion wheel, joint score, live loop (2026-11-30)
Audit (Danny: "I said everything"): the C113 field fed only 31/100 dials; 52 hand-set dials were read by applicable lenses.
Fix: `dial_roles` in wheel_config.json gives every dial a role (master / registry / geometry / string / inherited / assumption / target / constant / inert);
field.py builds the board from roles and flags anything without one as UNWIRED. Result: 0 holes.
Bugs the wiring exposed (all fixed):
- quiver_field read visible_mode = 1 (D7 on dP_n); geometry now sets mode 2 (D3 PS quiver at C3/Z3, needs the host's shrinkable P2: C110 shrink screen).
- H_INF was a board constant (KC.H_INF), not a dial: the r -> H_inf string never reached U28/U29/U33/U39/U40/U41. Now routed. (At r = 4e-4 the constant happened to equal the string.)
- Omega_mono_in ignored inflationary dilution; now uses the U28 rule (M_PS > 3 H and T_rh < M_PS -> 0).
- fold45 joint scan moved p and W0, which are physics-locked there (bulk D7 p = 0; W0 from fibre inflation): new `locked` list.
New geometry computed (not typed): O7 spin (refined ring incl. copies), N_O3 (poles.py), D7 tadpole from the quiver solutions (min 12, 4404 anomaly-free), dP availability, NY = 0 (PS), W0_explicit provenance.
Registry: +17 anchors (9 Yukawas at M_Z, 4 CKM: 2510.01312; s2th13, s2th23, dm21, dm3l: NuFIT 6.0 2410.05380). Now 48.
Fermion wheel fermion.py / lens U42 (lock PREREG_C114_FERMION, 1 deviation): control M0 PASS (anchors back to 1e-11, eps SVD (|v|,|v|,0)).
  M1 quiver LO: chi2 34014, k 8, n 15 — OUT (degenerate heavy pairs, massless lightest).  M2 + LS cubic h: chi2 557, k 10 — still OUT (m_c/m_t +15 sigma, m_s/m_b +10, PMNS).
  M3 + q-deformation: chi2 662 — OUT. Verdict: C3/Z3 33-sector Yukawas (with one shared deformation) cannot make the flavour hierarchy.
  Literature route: toric del Pezzo phases give a massless lightest family with the other two hierarchically separated (1002.1790) -> move the visible quiver to a dP_n (n >= 1) singularity.
Joint score joint.py (IN 0 / EDGE 4 / OUT 16; seeds = centre + axis ends + corners; breathing descent; leave-one-out):
  quiver_field locked S 188 (50/19/7) -> best S 160 (54/16/6) at r <= 1e-4 (monopoles inflated away); k 12, n 76, AIC 184, BIC 212. r is the only choice that buys lenses.
  OUT at best: U42 up/down/lepton masses, CKM, PMNS; U41 axion DM (isocurvature).
  fold45_field (p, W0 locked): 168 -> 164 (63/17/6), k 12; OUT: neutrino mass, soft scale, SUSY vs inflation, theta12, Higgs tan beta, stability.
Live loop live.py: respins every field candidate when registry/config/board/fermion results change; alerts on any flipped lens (snapshot cloud_runs/LIVE_state.json).
wheel.py modes: joint, live, fermion.
Robustness: M2 fitted to the up sector ALONE (m_u/m_t, m_c/m_t only, 12 starts) still misses by sqrt(3.79) = 1.9 dex -> structural, not an optimiser failure.

## C115 — particle containers and unfolding rails (lock PREREG_C115_CONTAINERS_RAILS) (2026-11-30)
Registry +20 (68): muon g-2 final (FNAL 2025) and WP25 SM, MEG II mu->e gamma 1.5e-13, eEDM 4.1e-30, nEDM 1.8e-26, neutron lifetime bottle/beam, Vud, g_A,
n-nbar, Li7/H observed and SBBN, omega_c, Omega_L, T_cmb, z*, m_n-m_p, r_p, alpha, M_W.
particles.py: one container per species on the strings (null / disc / inherited / open), lens U43; the unfolding ladder (inflation -> reheating -> PS breaking ->
moduli and gravitino decays -> EW -> BBN elements -> recombination -> dark matter -> dark energy), lens U44. Inherited values are listed, not lit.
quiver (soft scale 6.8e8 GeV): every low-energy null test IN (g-2 pull +0.6: field adds 3e-23, data favour SM; mu->e gamma, EDMs, n-nbar many orders below).
  Discriminating: neutron lifetime: SM with no dark decay gives 881 s -> bottle IN (+1.7), beam EDGE (-2.6). Field sides with the bottle.
  Rails: all orderings IN; Li7 OUT (7.8 sigma, lithium problem inherited: nothing decays after BBN on this field); Omega_Lambda open (EDGE).
fold45: rail OUT T_rh > M_PS at the locked T_rh (PS restored at reheating); joint scan moves T_rh to 1e6 to save it.
Joint (with U43/U44): quiver 212 -> 184 (67/18/7), k 12, n 92; fold45 208 -> 188 (76/19/7). joint.py now adopts locked values outside the scan box.
Honest weight: the null containers are weak evidence (heavy SUSY predicts "no anomaly anywhere"); the neutron lifetime and the rails are the ones that can cut.

## C116 — scanner loom with catcher cups (2026-11-30)
scanner.py (wheel.py scanner <cand>): cups found automatically (every unmeasured dial, every non-IN lens, registry data no lens reads, data copied into
code instead of read live, strings no lens reads, lenses fed only by assumptions, units in no lane). Sweep in left->right through 9 scan lanes (strings ->
inflation -> reheating -> PS -> particles -> flavour -> dark -> baryogenesis -> BBN/CMB/late); sonar pulse per cup (x3, /3 or switch flip) records the wave on
every wheel; sweep out breathes each cup over +-3 decades -> reservoir (band of best whole-field score) and the lenses that wall it in; reach-back lists the
geometry/strings/registry on the wheels it touches.
Found and fixed:
- BBN lenses scored against PDG 2024 constants frozen inside hex.py (Y_p 0.245 +- 0.003, D/H 2.547e-5) instead of the registry (LBT 2026 0.2458 +- 0.0013,
  Pettini-Cooke 2025 2.51e-5): now patched from the registry at board load. Y_p moves IN -> EDGE, D/H EDGE -> IN.
- chi from the host was a string no lens read. New lens U45 LVS closure (CQS hep-th/0505076, leading order): xi = |chi| zeta(3)/(2 (2pi)^3) = 0.174,
  tau_s^(3/2) = xi/(2 g_s^(3/2)). At g_s 0.38: Vol_LVS = 22 vs 6.65e4 from unification -> OUT. Closes at g_s = 0.116 (tau_s 1.7, small cycle in control).
  Scanner's g_s reservoir from the rest of the field: >= 0.12 (BBN Y_p wall). With g_s 0.12-0.13 the quiver goes 69 IN / 18 EDGE / 7 OUT. Prediction: g_s ~ 0.12.
Reservoirs (what the data says each unknown must be): r <= 7e-5 (monopoles); W0 5.6-100; g_s >= 0.12; p = 1 exactly (Higgs/stability walls both sides);
yt_hi 0.55-0.98; c_H > 0 needed (U29); rotation_mechanism needed (matter asymmetry); thread_static, psi_massive, Whitney flux must hold.
Cups nothing catches (FREE): MR_mechanism, beta_c_gamma, kin_mix_tree_zero, hidden_curlyF0, fw_visible, hidden_clean_n, hidden_tau_max, dark_abund_lo,
tanb_in, wino_target_hi -> no lens on the quiver branch tests them (dead for this branch or missing lenses).
Data no lens tests: delta_CP, eta_B, NANOGrav, m_tau/m_mu, alpha_s_lattice; copied in code: N_eff, m_bb, gluino/wino limits, DESI (U18). U18 floats (fed only by inherited thread).

## C117 — atoms and light lane (lock PREREG_C117_ATOMS) (2026-11-30)
Lens U46 + lane 10. Controls from CODATA constants: hydrogen ionization 13.598287 vs 13.598434 eV (pull -0.11 in 1e-4 band), 21 cm 1420.485 vs 1420.406 MHz
(pull +0.06 in 1e-3 band). Null tests of the static thread: Delta alpha/alpha quasar (ESPRESSO) pull -0.9 IN; Delta mu/mu methanol z 0.89 IN.
Element/light unfolding order listed (recombination -> H2 -> first stars (Hoyle carbon) -> supernova C/O/Si/Fe and water -> dust and ices -> white-dwarf
plasma crystallization), inherited astrophysics, no lights. Registry 77.
Weight: the UFE enters atoms only through alpha and m_p/m_e and whether they drift; the controls check the pipeline, the drift tests check the static thread.

## C118 — is the unfolding after capture a lattice? (lock PREREG_C118_LADDER) (2026-11-30)
Lens U47 (reported, not scored: same for every candidate). log10 steps between rungs:
 across the chain, energies (He-4 binding/nucleon -> H ionization -> H2 bond -> ice cohesion): steps 5.72, 0.48, 0.93 dex, rms 2.37 -> OUT (no single ratio).
 across the chain, lengths (ice lattice -> O-H -> H2 bond -> Bohr radius -> He-4 nucleus): 0.67, 0.11, 0.15, 4.50 dex, rms 1.83 -> OUT.
 inside one molecule (H2, Born-Oppenheimer electronic -> vibration -> rotation): 1.32, 1.56 dex, rms 0.12 -> IN; mean 1.44 vs predicted log10 (mu/m_e)^(1/2) = 1.48 -> IN.
Reading: inside one force's layer the unfolding IS a geometric lattice, with the step fixed by the mass ratio (m_e/mu)^(1/2) ~ 1/30.
Across layers it is not: one 5.7-decade jump where the strong force hands over to electromagnetism, then atoms, molecules and crystals all sit within ~1.5 decades.

## C119 — the breathing cell (Danny's model; lock PREREG_C119 + deviations 1-2 written before measuring) (2026-11-30)
breath.py (wheel.py breath): walls = proton / dark proton, centre = flip axis, roof/floor = electric and dark electric fields; every species has a dark partner
laced across the centre (photon eps, Higgs lambda_HD, neutrinos theta2, gluon gravity only; the rest ride those); gravity weighs both walls (kappa fixed by
Omega_m h2). Breath = seeds over the dilations (1582 cells) + per-dial breathing with fracture (split wherever a light changes, 6 levels).
Perfect mirror (everything = 1): OUT on dark amount (1 vs 5.33), gravity, extra radiation (Delta N_eff 6.1), self-interaction (5e7 cm2/g), dark condensation.
After breathing, with gravity matching: 9 IN / 1 OUT, reached by a broad family (118 cells). The fracture edges say what the dark wall must be:
  kappa d_p = 5.36 (gravity); xi = T_dark/T <= 0.34 (extra radiation); dark atoms smaller/tighter than ours: d_e >= 7 at d_p = d_a = 1, or d_p >= 0.026
  (self-interaction <= 1 cm2/g); d_a >= 0.004; laces eps <= 1e-9, lambda_HD <= 0.059, theta2 <= 1e-3.
The one OUT: lensing S8 vs DES Y3 (cell gives 0.832, sides with Planck). Suppressing S8 to DES needs dark recombination near equality, which inside the
scan box makes the atoms too big (self-interaction); it needs d_p >~ 3e4 m_p, outside the box. Reported, not scored on the candidates (hypothesis cell).

## C120 — quiver_mirror: the dark wall as the quiver's dark sector; missing cells staged (2026-11-30)
CORRECTION to C119: "d_e >= 7 at d_p = d_a = 1" misread a breath edge taken at d_a = 1e3. The self-interaction condition is d_e^2 d_a^2 d_p >~ 5e7
(e.g. d_e = d_a = 100: sigma/m 0.59 cm2/g; d_e = 10, d_a = 1: 5e5, OUT).
Lens U48 (dark wall) on the board; kappa_D is a string fixed by gravity (Omega_m). New candidate quiver_mirror (axion DM lenses n/a; r 5e-5, g_s 0.12,
d_e = d_a = 100, d_p = 1, xi 0.2): 81 IN / 18 EDGE / 7 OUT (quiver_field 67/22/9). OUT: 5 flavour, Li7, S8 vs DES.
Scanner on quiver_mirror: no OUT until flavour; reservoirs g_s = 0.12 (LVS both sides), W0 10-100, p = 1, r <= 2.8e-6 (U24 N_eff wall), xi_D <= 0.2,
d_e, d_a >= 100 at d_p = 1. Missing cells staged as goalposts G21-G30.

## C121 — flavour moves to a del Pezzo-1 point; dP_n host screen (2026-11-30)
r <-> N_eff: the volume-modulus Delta N_eff (U10) grows with H_inf; U24 lights IN only within 1 sigma (board gl ladder 1/2 sigma), the C114+ lenses use 2/3 sigma.
Ladder mismatch logged, locked rules left as they are; the r <= 3e-6 reservoir is the 1-sigma one (r <= 5e-5 holds at 2 sigma).
Fermion wheel (C114 deviation 2, locked before fitting): M4 dP1 Yukawas 1002.1790 eq. 47, realised as [[0,Z,-Y],[-rZ,0,rX],[Y,-X,0]] (self-check: the only r-placement
reproducing the published eigenvalues). M4 chi2 9076 (k 9; lightest family massless). M5 + one shared first-family entry: chi2 181 (k 11, n 15) - from 34014 (Z3 M1).
  M5 pulls: c/t +4.6, mu/tau -4.8 (PS Y_e = Y_d), d/b -3.0, s/b -1.5, CKM th12 +2.4 (rest IN), PMNS s2t12 -8.2, s2t23 -5.9, dm ratio +3.5 (flavour-blind inverse seesaw).
  Not predictive (k 11 of 15). Remaining flavour walls: Georgi-Jarlskog factor 3 (needs a (15,2,2)-type Clebsch) and neutrino mixing (needs flavoured mu/M).
embed_screen DPN=n: invariant, non-O7 divisors with D^3 = 9-n, c2.D = 2n-6: dP1 1132, dP2 552, dP3 550 fold/O7 pairs. SHRINK on dP1: 11 of 12 shrinkable (LVS-like).
  Best: 042dbd0e33ec:x3 (h 13,49; chi_eff 72; room 260), 1fc04cbda39d:x1 (room 246), 02f107a598fb:x1 (208). Numerical match only (topology and point-collapse unchecked).
quiver_dP1 (visible at the dP1 point of 042dbd0e33ec:x3 + dark wall + M5): 80 IN / 19 EDGE / 7 OUT. CAVEAT: the quiver spectrum/tadpole facts are still the
C^3/Z3 ones (quiver.py has no dP1 quiver yet) - G21 next: dP1 Pati-Salam quiver (ranks, anomalies, D7 tadpole) on this host.

## C122 — del Pezzo quivers derived from the geometry (2026-11-30)
dpquiver.py: fractional branes = dual of a strong exceptional collection of line bundles; arrows = antisymmetric part of X^-1 (Riemann-Roch on the surface).
Control: P^2 (O, O(1), O(2)) -> C^3/Z3 triangle with 3 arrows per edge PASS. (First attempt used X itself: gave 3,6,3 = Beilinson quiver; control caught it.)
Cross-check: derived field counts match the known toric phases: dP1 10; dP2 13, 11; dP3 12, 14, 14, 18. All anomaly-free at equal ranks.
Pati-Salam (ranks 4,2,2 + rest): no dP1/dP2 placement has 3L + 3R families (best 3+2); dP3 18-field phase has 3L + 3R but NO (1,2,2) Higgs arrows.
SM-like U(3) x U(2) x U(1)^k: dP1 gives 3 Q_L, 3 Higgs, only 3 right quarks (other 3 from D7s, 12 D7); dP3 18-field gives 3 Q_L, 9 right quarks, 3 Higgs from D3s alone (24 D7).
dP3 shrink screen: 12/12 shrinkable; best 8a75f0913562:x1 (h 12,48, chi 72, room 225).
Massless-U(1) room (rank of D_a.D_b.D_dP restricted lattice; control P^2 host: 0 trivial): all dP1 hosts 0 trivial (hypercharge would be massive);
  dP3 hosts 8a75f0913562:x1 and a723d5aa1c7b:x2 have 1 trivial 2-cycle -> room for a massless hypercharge. Toric divisors only (non-toric cycles unchecked).
Verdict: PS at a single dP point lacks either families or Higgs; the route that survives is SM-like at the dP3 18-field point of 8a75f0913562:x1.
Staged G31-G34: hypercharge on the trivial cycle, 18-field superpotential -> Yukawas, unification without PS, D7 tadpole 24.

## C123 — centre pulse through two slits (probe, no data scored) (2026-11-30)
breath.py slits: a pulse of amplitude a from the centre dilates the proton wall (left slit), the dark wall (right slit), or both; the screen reads 6 numbers.
Containment readout first (from the C116 sonar on quiver_mirror): g_s, W0 leak most (contained 0.33-0.35, 20 wheels, 6 lanes), r 0.42, p 0.64; the dark-wall
dials are sealed (1.00, dark lane only); nearly every assumption is sealed (one wheel) -> weakly tested.
Slits: one-sided readings (visible binding, dark binding, dark self-interaction) see only their own slit. Every two-sided reading (dark/visible mass ratio = gravity,
condensation gap, atom-size ratio) shows a DARK FRINGE: the symmetric pulse cancels exactly (both = 0 while each slit alone moves it by up to 0.9 dex).
Interference term = 0 at every amplitude: the walls' readings are power laws, so the two paths add in log; nothing couples the walls nonlinearly yet.
Reading: the two-sided screens measure only the DIFFERENCE between the walls (blind to a mirror-symmetric shift). Real interference needs a lace-mediated
reading (eps, lambda_HD, theta2 acting on both sides at once) - none on the screen yet (same gap the containment readout found).

## C124-C125 — lace screen, uncaught data, free cups, the dark wall in the geometry, the centre observer (2026-11-30)
C124 lace screen (slits): Higgs and neutrino laces are resonant when the walls are degenerate -> interference +6.5 to +9.6 dex (both slits open keeps the
  degeneracy; one slit breaks it). Higgs lace in U48 made resonant (deviation 3): exact mirror needs lam_HD <~ 1e-6; a 10% wall split frees it to 1e-3.
  Gluino and proton limits now read from the registry (gluino 2250 GeV, was a 2300 copy). Neutrino CP phase lens on U42: dP1 fit gives -2 deg vs -85 +- 50 -> IN (weak).
  Free cups marked inert on the quiver candidates (sonar showed they move no applicable lens).
  Dark wall in the geometry: a723d5aa1c7b:x2 carries four invariant dP3 points and a dP1 PAIR (16,0) <-> (16,1) swapped by the orientifold: a wall and its
  mirror across the flip axis on one host. 8a75f0913562:x1: dP3 + dP0 + dP1 + a swapped dP0 pair.
C125 centre observer (breath.py observer): two-state flip-flop per lace with a physical clock (Higgs: lifetime; relic neutrinos: decades back from today;
  photon: massless -> only the eps^2 millicharge leak). At exact degeneracy any lace mixes maximally; the lace sets only the flip time.
  Higgs at the exact mirror, lam 1e-6: 0.7% flip before decay (limit 10.7%) IN; lam 1e-3: 50% OUT.
  Neutrinos degenerate with theta2 1e-6: half flip -> solar neutrinos would vanish into the dark side. Resonant neutrino lace added (deviation 4, dial d_nu):
  exact mirror needs theta2 <~ 4e-20 (pseudo-Dirac delta m^2 <~ 1e-12 eV^2), or a dark-neutrino mass split (d_nu 1.5: theta2 up to 1e-3 allowed).
quiver_mirror (lam_HD 1e-6, theta2 1e-20, exact mirror): 82 IN / 18 EDGE / 7 OUT.

## C126 — dP3 18-field superpotential from the toric rule (partial) (2026-11-30)
dpsuper.py: 12 cubic triangle terms 5 -> i -> j -> 5, each field once +, once - (V - E + F = 0). The rule is necessary, not sufficient: >= 2000 solutions (capped).
Every solution leaves the lightest family massless (toric zero mode, as 1002.1790); m2/m3 for random vevs spreads 0.2-0.8 by solution and up/down split.
Missing condition: the cyclic order of fields around each node (dimer consistency) that makes the toric superpotential unique. Next: impose it, then Yukawas -> fermion wheel.

## C127 — chronometer meter (lock PREREG_C127_CHRONOMETER) (2026-11-30)
U49: 33 cosmic-chronometer H(z) points (A&A 2024 compilation). Field (thread w0 -0.789, wa -0.355; Planck omega_m): chi2 14.9 (h 0.660) vs LCDM 14.7 (h 0.688);
at Planck h 0.6736: 15.3. IN (chronometers cannot tell the thread from LCDM; errors are large, diagonal).
Breaking-point meter (chronometer.py <cand>): string scale 1.8e-39 s -> inflation end 1.3e-37 -> PS 2.7e-33 -> reheating 2e-25 -> SUSY 1.1e-24 -> EW 9e-12 ->
QCD 1.3e-5 -> nu decoupling 0.74 s ~ dark hydrogen condenses 0.86 s (quiver_mirror dark wall) -> BBN 269 s -> equality 5.1e4 yr -> recombination 3.7e5 yr ->
first stars -> dark energy era -> today 13.8 Gyr. Log-time steps 0.1 to 12.9 decades, rms 3.8 -> not one lattice (same verdict as C118: each layer has its own step).

## C128 — the sound of the early universe: CMB acoustic scale + DESI DR2 BAO (lock PREREG_C128_SOUND) (2026-11-30)
U50 / sound.py: one ruler r_d (Aubourg fit) = 146.96 Mpc read by the CMB (100 theta* 1.04110 +- 0.00031) and DESI DR2 (2503.14738 Table 4, 13 numbers with r_MH).
Harmonic ladder l_A = 301.8 -> acoustic notes l_n ~ 220, 522, 824, 1126, 1427, 1729.
The field's thread (w0 -0.789, wa -0.355, inherited D1638): chi2 37.4 / 13 dof (h 0.646) -> OUT; LCDM 24.0 (h 0.678). Worst notes: BGS +2.8, LRG3+ELG1 D_M +2.9, LRG2 D_M +2.4.
BREATH over (omega_m, w0, wa), h fitted: chi2 7.2 at omega_m 0.1426, w0 -0.53, wa -1.37, h 0.645; every note within 1.5 sigma.
Triangulation: DR2 + theta* put the dark-energy thread at (w0, wa) ~ (-0.53, -1.37), not at the inherited (-0.79, -0.36). G30 updated. (theta* only from the CMB,
no full CMB likelihood; h low vs SH0ES - Hubble tension stays.)

## C129 — growth notes and the interlace map (lock PREREG_C129_INTERLACE) (2026-11-30)
U51: 12 independent f sigma8 points (growth ODE in the model's H(z), sigma8 normalised to Planck LCDM at z 1000) + lunar-ranging dG/dt (static thread: pull -0.9). Both IN.
interlace.py: 62 notes on one redshift axis (33 chronometers, 13 DESI + theta*, 12 growth, BBN Y_p, N_eff, G drift), banded:
 thread: total chi2 58.4; near and middle bands off-key one way (DESI notes), recombination +2.0 (theta*).
 LCDM: 44.3; middle band (z 0.5-1) off-key one way.
 breath point (C128): 30.5; every band consonant.
Fair test (the 48 notes NOT used to find the breath point): thread 23.5, LCDM 23.6, breath 23.4 - indistinguishable; growth 5.3 / 5.8 / 4.9, chronometers 15.3 / 14.9 / 15.6.
Reading: the notes interlace at z 0.5-1, where DESI, BOSS/WiggleZ growth and the chronometers overlap; that band is where the thread and LCDM go off-key
and the breath point fixes it. The advantage comes from DESI + theta* alone; growth, chronometers, BBN, N_eff and G drift are consonant with all three
(they cannot yet tell the models apart).

## C130 — bouncing between the mirror and the data (Danny: a wave bouncing back and forth, triangulating at the endpoints) (2026-11-30)
breath.py bounce [reach_e reach_p]: dials in log10 from the exact mirror (d_p, d_e, d_a, xi, d_nu; kappa from gravity; laces eps 1e-12, lam 1e-6, theta2 1e-20).
Each round: out to the data end (coordinate descent to the best score found by 4000 seeds), then back toward the mirror dial by dial by bisection
(the endpoint is triangulated to 2^-30) while the score stays at the data end; the lens that stops each dial is recorded (the wall).
Exact mirror: score 64 (4 OUT). Reach +-3 dex: settles at d_e 3.1, xi 0.32 (everything else mirror) with self_interaction OUT (score 16); the other end of the
same score has DES lensing OUT instead -> the two endpoints trade one OUT. Reach to d_p 1e6: score 4 (DES lensing EDGE). Reach to d_p 1e10: score 0, all ten IN:
  d_p = 3.5e8 (dark proton ~3.3e8 GeV), d_e = 1 (mirror), d_a = 0.42, xi = 0.015, d_nu = 1 (mirror), kappa 1.5e-8 (gravity); S8 0.810 (between DES and Planck),
  sigma/m 0.85 cm2/g, Delta N_eff 3e-7, dark hydrogen condenses at 3.0 eV as seen from our side.
  Walls at the settled point: d_p held by self_interaction, xi by Planck lensing, d_a by DES lensing.
Observation (post hoc, not a test): the dark proton mass 3.3e8 GeV sits within a factor 2 of the field's soft (superpartner) scale 6.8e8 GeV on quiver_mirror.
Caveats: the S8 lens is the C119 toy formula; the self-interaction bound is the Bullet-cluster scale for a non-dissipative halo.
Correction (same day): on quiver_mirror (g_s 0.12) the soft scale is 3.8e8 GeV, not 6.8e8 (that was quiver_field): the dark proton 3.3e8 GeV sits within 15% of it. Still post hoc.

## C131 — dark-energy ping-pong across every tone (2026-11-30)
interlace.py pingpong: ends = the inherited thread (w0 -0.789, wa -0.355; chi2 58.4/62) and the data end (best over all 62 notes, 3 seeds; chi2 30.4).
Each round slides every dial back toward the thread by bisection (2^-22) while chi2 stays within +1 of the data end, compass order rotated each round
(4 orders), then relaxes back out. All rounds and all orders settle on the same point:
  w0 = -0.550, wa = -1.256, omega_m h^2 = 0.1420, h = 0.646; chi2 30.4/62; every band consonant; w crosses -1 at z = 0.56.
Walls (notes that stop the slide toward the thread): w0, wa: CMB theta*, DESI LRG2 D_H, LRG3+ELG1 D_M/D_H, LRG1 D_M; omega_m: theta*, BGS D_V, chronometer z 1.53;
h: BGS, LRG1. The thread cannot move toward its inherited values by more than ~0.01 in w0 or ~0.03 in wa before the middle band objects.
Target for G30: the derived thread must give (w0, wa) ~ (-0.55, -1.26). Caveat: theta* only from the CMB; DESI-compressed U18 left out (would double count DESI).

## C132 — the cosmic song: all late-universe notes + standard tests (lock PREREG_C132_SONG) (2026-11-30)
song.py (wheel.py song): Pantheon+ 1580 Hubble-flow SNe with full STAT+SYS covariance (M marginalised), Planck 2018 distance priors (R, l_A, omega_b, wCDM block),
DESI DR2 (13), chronometers (33), growth (12), lensing S8 (DES Y3, KiDS-Legacy), H0 (SH0ES, CCHP JWST).
 LCDM     chi2 1441.9 (k 3) AIC 1447.9 BIC 1464.2   omega_m 0.1421(5) omega_b 0.0226(1) h 0.6903(24)
 w0waCDM  chi2 1439.0 (k 5) AIC 1449.0 BIC 1476.0   w0 -0.958 +- 0.047, wa -0.27 +- 0.19, h 0.694(5); crossing w = -1 at z 0.19
 thread   chi2 1489.2 (k 3) AIC 1495.2              -> OUT (Delta chi2 +47 vs LCDM; H0 notes 45, CMB 13)
 Without the H0 notes: H0 = 68.26 +- 0.55 -> SH0ES tension 4.1 sigma.
 Leave-one-family-out (w0, wa): drop SN (-1.10, +0.08); drop CMB (-0.93, -0.09); drop DESI (-0.83, -0.94); drop CC/GROWTH/LENSING/H0 ~ (-0.91..-0.96, -0.27..-0.36).
   DESI is what pulls toward evolving dark energy; SNe pull back to LCDM; with everything in, no significant evolution here.
 Injection-recovery (5 mock skies from the w0waCDM fit): pulls rms 0.91, mean |pull| <= 0.63 -> the machine recovers what it is given (honest).
Consequence: the C128/C131 breath point (-0.55, -1.26) was a DESI + theta* artefact of using partial notes; the full song resolves near LCDM.
(DESI's own DESI+CMB+SN analysis finds 2.8-4.2 sigma for evolution with the full CMB likelihood and no H0/CC/growth notes; this song uses distance priors only.)
U40: neutrino-sum limit now follows the field's dark energy (LCDM 0.064 eV, w0wa 0.16 eV; registry sum_mnu_95_w0wa). PREREG C133: predictions P1-P10 locked; see notes file.

## C134 — the gap register (machine-generated) (2026-11-30)
gaps.py (wheel.py gaps <cand>) builds the register from the wheel itself: lenses not IN, chosen/assumed/inherited/target values in the ledger, data no lens reads,
data copied into code, strings no lens reads, lenses fed only by assumptions, open goalposts, and the caveat list (approximations taken in this log).
quiver_mirror: 136 gaps = 23 lenses not IN + 20 chosen values + 6 assumptions + 8 inherited + 2 targets + 6 data + 1 string + 4 floating lenses + 43 open
goalposts + 23 caveats. Overlaps are intended (a lens, its goalpost and its caveat are three views of one gap).
Fixed on the way: U18 retired (DESI-compressed posteriors double-counted DESI; superseded by U50/song), its registry entries marked retired;
scanner no longer reads backup boards (false 'copied into code' hits); live.py prints the open-gap count on every respin.

## C135 — gap search to exhaustion; positive controls; fixes they forced (2026-11-30)
gaps.py deep passes added: F lenses IN only on assumptions/inherited inputs; G computed outputs with no light; H registry hygiene (E18); I broken goalpost
references; J wheels that crash under a pulse; K modules without a positive control (E21); L superseded candidates; M wheel files missing from the repo;
P lenses no cup can move (reported as robust, not counted). Passes repeated until a pass added no new category.
controls.py (E21 for the modules that had none): ruler r_d 147.07 vs Planck 147.09 PASS; growth f vs Omega_m^0.55 0.5% PASS; chronometer closed form PASS;
breath reproduces hydrogen PASS; embed_screen finds the P^2 on adf9 PASS; U45 LVS closed form vs numeric minimisation of the LVS potential (tau 1.639 vs 1.696,
a tau 10.7) PASS; joint ladder PASS; field reproduces C113 unification PASS.
  CMB block FAILED first: Planck LCDM gave l_A 302.30 vs the prior 301.471 +- 0.09 (r_s* 0.28% short with the Hu-Sugiyama z*). Calibrated r_s (x1.00274) so
  Planck LCDM reproduces the prior's own l_A (C132 deviation 1, revised); control tightened to 1 sigma, PASS. The song is rerun with it.
  dpsuper control was badly designed (tested a 3x6 matrix) - withdrawn; a proper one (the C^3/Z3 limit must give eps_ijk) stays a gap.
Closed: U34 divide-by-zero under a pulse (guarded; fresh scan clean); 9 legacy units with unlit outputs marked retired; 8 old registry entries checked and
stamped (still the best measurements), eta_B re-derived from Planck+ACT omega_b; quiver_field and fold45_field marked superseded; controls.py into the repo;
unrelated math wheels (BSD, YM, L-functions) marked out of scope.
Count on quiver_mirror: 136 (register) + 14 (deep: 12 conditional INs, 2 missing controls) = 150 open gaps; 59 robust lights listed separately.
C135 song rerun (calibrated CMB block): LCDM chi2 1445.4 (AIC 1451.4); w0waCDM 1441.4 (AIC 1451.4, tie; BIC prefers LCDM by 10.8): w0 -0.944 +- 0.047,
wa -0.32 +- 0.19, crossing z 0.21; thread 1491.0 (OUT). Without H0 notes: H0 67.92 +- 0.55, SH0ES tension 4.4 sigma. Leave-one-out unchanged in pattern
(drop DESI -> -0.82, -1.02; drop SN -> -1.08, +0.01). Injection-recovery rms 0.92. Conclusions of C132 stand: evolution allowed at ~1.2 sigma in w0, not required.

## C136 — the reverse thread played as a field across the whole song (lock PREREG_C136_THREAD_FIELD) (2026-11-30)
thread.py: V = V_L (1 - 7.30 e^(-2 sqrt2 phi)) (D1626/D1638 shortcut, 10D), frozen at a = 1e-3 at height amp, V_L shot to flatness, Klein-Gordon in ln a.
Control amp -> 0 gives LCDM exactly (PASS). Viable up to amp ~ 0.2 (w0 -0.66, wa_eff -0.63); beyond it no flat solution (rolls off the edge).
Song (all 1645 notes, k 4): best amp -> 0 (chi2 1445.4 = LCDM; AIC +2, BIC +7.5 vs LCDM). Profile (each point refit):
 amp 0.05 1445.6 | 0.10 1446.3 (w0 -0.98) | 0.15 1451.5 (w0 -0.91, wa -0.15) | 0.18 1466.4 | 0.20 1498.7.
 SN and DESI prefer thawing (SN 1390.6 -> 1386.3, DESI 10.6 -> 9.2 at 0.15); the H0 notes (17 -> 26) and CMB (5.2 -> 8.0) push back: thawing lowers H0.
 Without the H0 notes the thread would gain ~3 at amp 0.15 (mild).
Reading: the inherited CPL point (-0.789, -0.355) was a DESI-only fit; played as a field against everything, the thread sits at its cosmological-constant end,
amp <= ~0.12 at 1 sigma. Its fate is tied to the Hubble tension.
Wiring: w0_thread, wa_thread are now strings from thread_amp (master) through thread.py; quiver_mirror thread_amp = 1e-4. Sound lens U50 IN.
quiver_mirror 85 IN / 16 EDGE / 7 OUT; gaps 132 + 11 = 143 open.

## C137 — the dP3 superpotential derived (brane tiling) (2026-11-30)
dimer.py: superpotential from three rules - toric (two exact covers of the fields by triangles, one +, one -), Euler (#terms = fields - nodes), and the face rule
(around every gauge node the term-links of its fields form ONE closed cycle). Control: C^3/Z3 -> 72 tilings, all eps_ijk, masses (|v|, |v|, 0): PASS.
dP3 18-field phase: 36 triangles, 288 exact covers, 576 tilings pass the face rule - ONE tiling up to relabelling (singular-value invariant) -> unique, as expected.
W = sum over i in {0,1,2}, j in {3,4}: a_ij c_j,k b_i,alpha with the alternating signs of the example (in C137_dimer.json).
SM assignments (48 with 3 quark doublets; U3 = node 5, U2 = node 3 or 4; up and down right quarks on different U(1) nodes): rank Y_u = rank Y_d = 2 at best.
Each sector couples to ONE Higgs (the arrow from its own node), so its two masses are EXACTLY degenerate: (0, M, M) per sector - the same wall as C^3/Z3.
Verdict: at every del Pezzo point checked (Z3, dP1, dP3) the cubic superpotential cannot make the hierarchy; it needs quartic terms with a blow-up VEV
(Phi/Lambda, the r of the M5 fit) and D7/non-perturbative states for the lightest family. Leptons: the only U2-U1 arrows are the three Higgs candidates, so
lepton doublets and e_R must come from D7 states. New goalposts G48 (quartic terms), G49 (leptons). dpsuper.py superseded (its control gap closed).

## C138 — gap sweep 3: stale memory found and fixed; correction to C136 (2026-11-30)
X stale memory (integrity bug): changing a registry value read inside a lens (bottle neutron lifetime 877.75 -> 900 s) did NOT change the lens - the wheel memory
replayed the stored output, keyed only on dial inputs. Fix (wheel.py _board): the memory file is keyed to a fingerprint of the registry, config, every wheel
module and the C1xx result files; a data or code change starts a fresh memory. Retest: lens goes IN -> OUT -> IN with the change and its undo. Every candidate
respun from clean memory: quiver_mirror 85 / 16 / 7 unchanged (earlier counts stand).
CORRECTION to C136: "Sound lens U50 IN" was wrong - with the thread at its cosmological-constant end U50 is EDGE (chi2 24.0 over 13 dof = 1.85, EDGE band).
U40 fix: the neutrino-sum limit switched to the loose w0wa value whenever w0 != -1 exactly; now only if |w0 + 1| > 0.02. On quiver_mirror the strings give
m3 = 0.0486 eV, sum 0.057 eV < 0.064 (LCDM limit): IN on its own (G09 tension closed by g_s = 0.12). New flag: m3 is 3% below sqrt(dm31^2) = 0.0503 eV.
Other sweep findings (registered as gaps): one-geometry mismatch of quiver_mirror; double counting (N_eff x3, Y_p x2, D/H x2); PREREG_D633 hash mismatch
(older branch, left untouched); 44 older locks without hashes (none in this branch); superseded candidates still on the inherited thread.

## C139 — last control closed; the whole field breathed by the compass until still (2026-11-30)
Scanner control (E21): with the N_eff wall isolated, the scanner's bisection puts the monopole wall at r = 1.086e-4 = analytic r_max (M_PS > 3 H_inf) to 1e-4. PASS.
(First attempt "failed" correctly: the stricter U24 N_eff wall cuts r first.) No module is left without a positive control.
compass_field.py: every master dial breathed out over its range (fractured at score edges) and back in to the nearest point of its best band; compass order
rotated each cycle; stop when a cycle moves nothing. quiver_mirror settled in 2 cycles: score 176 -> 168, 85/16/7 -> 87/14/7.
 Moved: r 5e-5 -> 4.9e-6 (wall U24 N_eff, 1-sigma ladder); p 1 -> 0.75 (band 0.63-0.75: soft scale / stability below, r prediction above).
 Pinned by data: W0 10-11.4 (N_eff | nu_inverse), g_s 0.120-0.146 (N_eff | LVS closure), p 0.63-0.75, r <= 4.9e-6, xi_D <= 0.34, lam_HD <= 2.8e-6,
   theta2_D <= 3.6e-20, thread_amp <= 0.13 (sound), dark e and alpha dilations >= 78 at d_p = 1, d_p >= 0.65 (self-interaction).
 Free inside the box (nothing catches them): T_rh 1e5-1e12, mu_ratio 0.3-3 -> derivations owed (reheating G43; mu from the quiver G44).
Settled state written to quiver_mirror's master (notes in master_notes).

## C140 — the wheel as a calculator, everything at once (2026-11-30)
calc.py (wheel.py calc <cand> <quantity|all|search:text> [dial=value]): any geometry fact, string, dial or unit output, at any setting; master choices are routed
through the strings so everything downstream moves. e.g. T_rh at r = 1e-5 = 3.19e7 GeV.
run_all.py (wheel.py run [cand] [--quick]): controls -> dP quivers + dimer + thread derivations -> every candidate's field -> song -> interlace -> scanner ->
compass -> gap register, one report (cloud_runs/RUN_<date>_<cand>.json). First quick run: all stages ok; quiver_mirror 88/14/7.
New calculators feeding the strings: T_rh derived from the inflaton decay (D1637/D1641: m = 0.866 H_inf, Gamma = kappa m^3/(8 pi M_P^2), kappa assumption = 1):
T_rh = 1.86e7 GeV at the settled r 4.9e-6 (H_inf 5.5e11) - T_rh leaves the free-choice list (kappa joins the assumption list). U40 gains an oscillation-scale light
(m3 vs sqrt(dm31^2), 10%/30%): IN (m3 0.0486 vs 0.0503). New gap: reheating uses the SERAPIS inflaton, whose own r ~ 5e-4 conflicts with r <= 4.9e-6 (G42).

## C141 — wiring smoke test (2026-11-30)
Every wheel mode run once: field, calc, breath observer, chronometer, dpquiver, dimer, thread, controls, gaps, live, particles, fermion control - all exit 0.
Broken and fixed: (1) wheel.py status crashed on field candidates (no hand-set 'dials'): field candidates now spin through the field mirror, superseded ones are
skipped; (2) a second board instance locked the memory database: one board per process, and the running wheel.py registers itself as module 'wheel' so
field.py reuses it. status now: E21 PASS, seam all match, registry 94, quiver_mirror 88/14/7. Legacy hand-dialled candidates (fold45, fold45_fibre,
quiverZ3_PS, quiverZ3_host) marked superseded (kept as history). Repo copy in sync except untracked scratch files.

## C142 — full derivation pass + the equation write-up (G47) (2026-11-30)
wheel.py run (all stages, no --quick): controls, dP quivers, dimer, thread, every candidate's field, song (78 s), interlace, scanner, compass (78 s), gap register
- all ok. quiver_mirror 88 IN / 14 EDGE / 7 OUT; gaps 139 + 10 deep = 149.
equation.py (wheel.py equation; now the last stage of wheel.py run) regenerates theory/UFE_DERIVATION_quiver_mirror.md from the live wheel: frame, geometry,
scales (M_s 9.44e15, M_PS 7.75e12, alpha^-1 41.3, Vol 6.65e4, m32 2.54e13, H_inf 5.47e11, T_rh 1.86e7, r 4.9e-6, soft scale 6.1e9 GeV), particles, dark wall,
cosmology (song), the ledger (21 master, 6 assumed, 6 carried, 20 geometry, 24 strings, 4 registry), compass bands, every non-IN lens, the gap count.
No number in it is typed by hand. G47 closed as a tool (the document regenerates on every run).

## C143 — Boltzmann code on the wheel; lithium with stellar diffusion; one datum one vote (2026-11-30)
boltz.py (CAMB 2.0.5). Control: Planck 2018 best fit -> 100 theta* 1.0412, r_drag 147.10, sigma8 0.811 PASS. The song's z*, r_s* and r_drag now come from CAMB
(C132 deviation 2). Rerun: LCDM 1444.5; w0waCDM 1440.8, w0 -0.951 +- 0.050, wa -0.30 +- 0.18 (AIC tie, BIC LCDM); thread_field amp 0.0025 (Lambda end);
H0 without H0 notes 67.99 +- 0.55, SH0ES 4.3 sigma. Same conclusions as the calibrated run: they do not hinge on the fitting formulas.
Lithium (PREREG C143): separate container with stellar diffusion (Korn 2006, A(Li) 2.54 +- 0.10): IN. Raw lens (C115) stays OUT. A referee sees both.
Dedupe (wheel_config 'dedupe'): N_eff, Y_p, D/H each count once (worst light) in the scanner and joint scores: 109 votes -> 105.

## C144 — referee gates, retro locks, one ladder, shakedown (2026-11-30)
gates.py (wheel.py gates): one card per lens with 7 checks - sourced, locked, controlled, derived (light level, from the sonar: an unproven input counts only if
pulsing it flips that light), independent, ladder, lit. CLOSED only if all pass; otherwise an open slit with the cups it still needs.
PREREG C144: retro locks for the 28 older units (labelled RETRO - written after scoring) and the uniform ladder decision (locked before applying).
Ladder applied: old 89/14/7 -> uniform 92/11/7 (U4 running, U4 Yp, U19 Yp19, U24 Neff EDGE -> IN). Threshold/yes-no lenses marked n/a for the ladder.
New control c_mh (Higgs RG engine: back to its boundary exactly; quartic turns negative at 5.5e9 GeV, one-loop, inside the published range) PASS; c_boltz in the set.
Gates: 4 -> 16 -> 61 closed of 110. Open slits: 18 not lit (physics), 28 rest on an unproven input that flips them, 18 data not sourced live, 4 duplicates (by design).
Shakedown: status, controls (11/11 PASS), boltz, gates, calc, field, equation, live, observer, dimer, thread, chronometer, particles, gaps - all exit 0;
status / field / calc / equation agree: quiver_mirror 92 IN / 11 EDGE / 7 OUT. Gates and the gate count are now stages of wheel.py run and the write-up.

## C145 — full derivation through the gates (2026-11-30)
wheel.py run quiver_mirror: 12 stages all ok (controls 11/11, dP quivers, dimer, thread, fields, song with CAMB 130 s, interlace, scanner, compass 80 s, gates,
gaps, write-up). quiver_mirror 92 IN / 11 EDGE / 7 OUT; gates 61 / 110 closed; gaps 135 + 9 = 144. Compass: stationary (no dial moved). Song unchanged from C143.
theory/UFE_DERIVATION_quiver_mirror.md regenerated (now with the gate count).

## C146 — the gap map with prepared cups; gravity lens; two walls; ONE HOST (2026-11-30)
gapmap.py: every gap a work item (open / working / closed / blocked) with its goalpost; PREPARED cups = the gaps each goalpost is expected to open when it closes
(32 waiting). Items close themselves when the wheel stops seeing them.
U52 gravity (PREREG C146): lightest modulus m_V = m32/sqrt(Vol) = 9.8e10 GeV -> fifth-force range 2e-27 m (Eot-Wash 52 um) IN; moduli decay before BBN IN;
GW speed (GR) IN. Two walls: room_left = room - 2 x budget (adf9: 240). quiver_mirror 95 IN / 11 EDGE / 7 OUT.
G56 quiver_onehost: SM-like quiver at the dP3 point of a723d5aa1c7b:x2 (C122/C137), dark wall at the swapped dP1 pair, volume from the LVS closure
(chi 72, g_s 0.12, W0 10: Vol 4.52e4, M_s 1.15e16, tau_s 1.64), 24 D7 x 2 walls -> room left 88 of 136. 79 IN / 12 EDGE / 9 OUT; compass stationary.
 PS lenses n/a (no Pati-Salam): monopoles, PS scale, leptoquarks, PS-VEV neutrinos, PS proton protection, cosmic strings from PS; U16 reads the unified
 coupling, not computed at dP3 (G33) -> open, not OUT. r is FREE here (1e-7..1e-3): its pin came from the PS monopole chain.
 New OUTs vs quiver_mirror: neutrino oscillation scale (inverse seesaw re-scaled by M_s) and wino (soft spectrum) - both are prepared cups of G56.
Compass guarded: a pulse that crashes a wheel is a wall (the SERAPIS N* engine throws a math-domain error at some pulses - logged as a gap).
Map: G50, G54, G55, G56 closed; G51 working.
C147 (wiring): live_board.py parsed ANY command-line argument containing '=' as a dial (it leaked in from calc/gapmap arguments). Now only its own command line
sets dials. Earlier calc runs used overrides that are not board dials (unaffected). gapmap: prepared cups of closed goalposts become live items (G56 opened 5).

## C148 — dP3 quartics, unification, hypercharge, the inflaton (2026-11-30)
G48: the 18-field dP3 quiver has only length-3 closed loops (108); no length-4 or 5 loop -> quartic D3 superpotential terms cannot exist there. The hierarchy has
to come from the Kahler side (field normalisations split by a small blow-up of the dP3 point - the r of the M5 fit) or from D7 states. Re-scoped.
G33 (one-loop, SM below the soft scale 1.2e10, MSSM above): at the host M_s 1.15e16, alpha2^-1 36.8, alpha3^-1 35.9 - they meet to 2.6% (exact crossing 5.1e16).
G31: hypercharge on the dP3 quiver (U3 node 5, U2 node 3, up/down right quarks on two U(1) nodes): 12 solutions (one up to relabelling), q = (2/3, -1/3, 0, 1/6, 0, 0);
 k_Y = 2 sum N q^2 (control: AIQU C^3/Z3 gives 11/3 and sin^2 3/14, PASS), minimised over free nodes and the common shift: 1.123.
 Equal couplings at the singular point then predict sin^2 theta_W(M_Z) = 0.342 vs 0.231 (alpha_1^-1(M_Z) 94.7 vs 59.0): OUT. Needed k_Y ~ 0.5.
 Lens U53 (PREREG C148, rule fixed after this computation - labelled): quiver_onehost sin2w OUT, a2_a3_meet IN. PS candidates n/a.
 Trade-off now explicit: PS at Z3 unifies but has no flavour route; SM at dP3 has one host and a flavour route but needs the hypercharge coupling shifted
 (blow-up modes or D7 U(1)s mixing into Y) - the same blow-up flavour needs.
G42: on quiver_onehost the SERAPIS plateau is the inflaton: r = 5.37e-4 derived (D1637), T_rh 6.3e8 GeV; masters 21 -> 20; no light worsens.
 PREREG C148 PRED: r separates the candidates (onehost 5.37e-4 vs mirror <= 4.9e-6) - LiteBIRD / CMB-S4 / SO decide.
quiver_onehost 81 IN / 12 EDGE / 9 OUT; quiver_mirror 95 / 11 / 7.

## C149 — what hypercharge needs; sourcing wired; gate reader fixed (2026-11-30)
Hypercharge at the dP3 point with the non-abelian nodes kept equal (alpha2 = alpha3): k_Y = 0.505 needs the U(1)-node couplings at 0.415 x alpha_G^-1,
i.e. 2.41 times stronger - a 59% shift of the dilaton piece. Flavour needs a SMALL blow-up (r ~ 0.004-0.02). One blow-up cannot do both: hypercharge must take
in D7 U(1)s (couplings set by their own 4-cycle volume) or the visible sector needs another point. Recorded on G33.
Wiring: U12h (Higgs/tan beta) reads m_t, m_h, alpha_s from the registry; U24 reads N_eff and its error from the registry (both were typed in; same values, no light moved).
Gate bug: board units are exec'd, so inspect could not read their source and registry use looked absent - gates now cut the function text out of
live_board.py. U34, U6, U9w classed internal. Gates: quiver_mirror 61 -> 75 of 113 closed; quiver_onehost (with its own scan) 27 -> 62 of 102.
Correction (C149): gates are 74 / 113 (quiver_mirror) and 61 / 102 (quiver_onehost), not 75 / 62.

## C150 — two more derived inputs; CORRECTION on where the dark wall lives (2026-11-30)
thread_static is now derived from the thread field (static iff |w0 + 1| < 0.02 and |wa| < 0.05: = 1 at the settled start); yt_hi from the Higgs RG engine at the
soft scale (0.540; the carried value was 0.55). Both leave the assumption/inherited lists. quiver_mirror gates 76 -> 83 / 113 (duplicates now pass as 'folded').
CORRECTION (C121/C124/C146 wording): the sigma-swapped dP1 pair (16,0) <-> (16,1) cannot host an independent dark wall - branes at a point and at its orientifold image
are ONE gauge sector. A genuine second sector needs a second INVARIANT singular point. a723d5aa1c7b:x2 has four invariant dP3 points ((1,-1), (5,-1), (9,-1), (14,-1)):
visible at (1,-1), dark at (9,-1) - an exact copy of the visible quiver, equal couplings at M_s. The compass's large dark dilations (d_e, d_alpha >= 78) must then come
from different breaking on the dark point - a new tension (G27 rewritten). quiver_onehost re-labelled; its lights do not change (the dark lens uses dials).

## C151 — three more inputs derived; the dark wall's three dilations collapse to one number (2026-11-30)
Derived inputs (lights unchanged, gates up):
- ps_first_order: the largest temperature during reheating, T_max = 0.8 g*^-1/4 (T_rh^2 H_inf M_P)^1/4 (checked a second way, T_rh (H_inf/H(T_rh))^1/4; the larger is used),
  is 9.8e10 GeV (mirror) / 1.0e12 GeV (onehost), below M_PS by 79x / 11,000x -> Pati-Salam symmetry is never restored after inflation -> no thermal PS transition, no PS GW signal.
- psi_massive: a quiver candidate's spectrum is fixed by the quiver + closed strings; the fold-era psi field is not in it. Its dark-radiation role is carried by the modulus axion (U10 dN_mod) and the dark wall (U48).
- U53 data now read from the registry: sin2w_MZ 0.23129 +- 0.00004 and alpha2_inv_MZ 29.59 (PDG 2024); alpha_3 from registry alpha_s. U53 'sourced' slits closed.
Dark wall (PREREG_C151_DARK_MIRROR, locked and pushed before computing, commit 79c2a5a): exact copy of the visible quiver, the only difference the dark electroweak VEV v_D = r v.
- darkmirror.py: d_e = r; d_a from QED running with charged thresholds x r; d_p from the dark QCD scale (thresholds x r), or 3 dark light quarks if heavier. Control (r = 1 -> all 1; Lambda_3 = 143 MeV one-loop) PASS.
- r = 1e4: d_e 1e4, d_a 1.074, d_p 70.4 (dark proton ~66 GeV, dark QCD scale 2.5 GeV), kappa_D 0.076. Self-interaction IN for r >= 1969 (EDGE from 858; exact copy r = 1 is OUT at sigma/m ~ 5e7 cm2/g).
- Outcome (a) of the lock: masters dD_p, dD_e, dD_a -> strings of one master vD_ratio (compass band 1.98e3 .. box edge). Lights unchanged: mirror 95/11/7, onehost 81/12/9.
  Side effect: walls are no longer degenerate, so the Higgs lace has no resonance and lamHD loses its upper wall.
- Caveat (stated in the lock's spirit): U48 still uses m_hD = m_h d_p for the Higgs lace; in the one-number model it should be m_h r. Not changed (scoring unchanged by the lock); a deviation for the next lock.
- quiver_mirror: host adf9 has one invariant singular point, so its dark wall has no geometric home (gap logged on G27).
Gates: quiver_mirror 83 -> 89 / 113; quiver_onehost 70 -> 76 / 102. Remaining derived-gate blockers: fermion_model (9 lenses, flavour wall G48/G49), xi_D, beta_calibrated,
rotation_mechanism, eps_centre, c_H and whitney_flux_ok (mirror only).

## C152 — dark Higgs follows r (deviation D1); how hard the inflaton must favour our side (2026-11-30)
- PREREG_C151 DEVIATIONS D1 (logged before rerun): U48's Higgs lace took the dark Higgs mass and VEV as m_h d_p, v d_p (fold-era proxy). Now a dark Higgs ratio dD_h = r. Lights unchanged, as stated in advance.
- Dark radiation of the one-number mirror if the inflaton feeds both copies equally (separate entropy conservation, the D1646 method; dark neutrinos freeze out at 1 MeV x r^(4/3)):
  control r = 1 reproduces D1646 case A (dN_eff 7.40); r = 1e3 .. 1e5 gives dN_eff 9.6 (dark photons heated by dark e, u, d, gluons after the dark neutrinos leave).
  With N_eff = 2.99 +- 0.07 (registry), Gamma_D / Gamma_V <= 0.9 %. So the inflaton must couple ~110x more strongly to our dP3 point than to the dark one.
  BHK/SERAPIS was built as a torus complex-structure modulus; on a723 its location relative to the two points is not derived. xi_D stays chosen; requirement logged on G27.

## C153 — the dark Higgs size comes from the soft scale; an exact mirror copy is the tuned case (2026-11-30)
PREREG_C153_DARK_HIGGS_UNTUNED (locked before wiring). Our Higgs is tuned to v^2 / M_soft^2 = 1.6e-15 (mirror, M_soft 6.1e9 GeV) / 4.2e-16 (onehost, M_soft 1.2e10 GeV).
The dark copy matches it only if the two points' soft terms agree to that precision. With a relative mismatch Delta, generic symmetry breaking gives r = sqrt(Delta) M_soft / v.
- r is now a string of the soft scale; Delta is an assumption dial (default 1: untuned dark Higgs) -> r = 2.5e7 (mirror), 4.9e7 (onehost); dark proton ~3e5 GeV (three heavy dark quarks), dark QCD scale ~50 GeV, d_a 1.08.
- Compass: the wall stays IN for Delta >= 6.3e-9 (mirror) / 1.6e-9 (onehost) — matches the hand estimate (1969 v / M_soft)^2 exactly. So any mismatch larger than about one part in a billion works; r = 1 needs a 1e-15 coincidence.
- Lights unchanged (95/11/7, 81/12/9). Gates unchanged (a master became an assumption). Stated open branch: if the mismatch has the other sign the dark electroweak symmetry stays unbroken and the wall fails (not modelled).
- Data check for beta_calibrated: no absolutely calibrated birefringence angle exists yet (POLOCALC, arXiv 2606.20171, is a calibrator project targeting 0.01 deg; COSMOCal 2607.12698 status report). The slit stays open on data.

## C154 — registry refresh: DES Year 6 (2026-11-30)
S8_DESY6 = 0.789 +- 0.012 (DES Y6 3x2pt, LCDM; arXiv 2601.14559, Jan 2026) added; U48:lensing_S8_DES now reads the newest DES (Y3 0.776 +- 0.017 kept on record).
The heavy dark atoms of C151-C153 recombine early, so they give no suppression: S8 = 0.832, 3.6 sigma above DES Y6 (was 3.3 vs Y3) and on Planck. Light OUT before and after.
The paper itself puts DES Y6 vs Planck+ACT+SPT at 2.6 sigma in S8 alone. The lensing wall is therefore the generic LCDM S8 difference, not something the dark wall adds or removes now.
Fix (same commit series): the C154 edit put a comment in front of the Planck S8 lens on the same line and silenced it (IN 95->94 caught at respin); moved the comment to line end. Counts back to 95/11/7 and 81/12/9.

## C155 — matter asymmetry: Affleck-Dine along L Hu works on the one-host, fails on the mirror (2026-11-30)
PREREG_C155_AFFLECK_DINE locked and pushed first (e268514). adgen.py: control (FHY benchmark T_R 1e6, m_nu1 1e-9 eV -> 1e-10) PASS; hand cross-check 4.4x the published normalisation (inside the declared ~5x).
- quiver_onehost (T_R 6.3e8, M_soft 1.2e10, heavy-neutrino scale 1.15e16): phi_osc 7.1e14 GeV; V1-V3 all hold -> mechanism on the wheel; rotation_mechanism derived = 1;
  U36:matter_asymmetry EDGE -> IN. Lights 81/12/9 -> 82/11/9. Gates 76 -> 77 / 102.
  Forward prediction (scored on future data only): the lightest neutrino is essentially massless, m_nu1 <= 7.3e-7 eV (delta_eff <= 1); so sum m_nu = 0.0588 eV (normal) or 0.099 eV (inverted) at the minimum.
- quiver_mirror (T_R 1.9e7): needs M_eff 1.4e21, phi_osc 2.9e15 GeV above its heavy-neutrino scale 7.7e12 (V1 fails) -> the effective operator does not hold; stays EDGE.
- Caveats (in the lock): thermal-log early oscillation and Q-balls not modelled; for one-host the heavy-neutrino scale is the wheel's unification string (its D7 lepton sector, G49, is not built).

## C155 correction (deviation D1) — the one-host IN is withdrawn (2026-11-30)
V1 used the wheel's unification scale as the heavy-neutrino mass; that was a proxy. The AD direction is the lightest neutrino's, so the right test is against its own heavy partner.
With the inverse seesaw the condition reduces exactly to y_nu1^2 > m_soft / mu (mu = m32/sqrt(Vol)): one-host y_nu1 > 0.26, mirror y_nu1 > 0.25 (checked numerically).
That Yukawa lives in the D7 lepton sector (G49), not yet built. So the mechanism is CONDITIONAL on both candidates: matter_asymmetry back to EDGE on one-host
(lights 82/11/9 -> 81/12/9, gates 77 -> 76); the mirror's earlier V1 failure is withdrawn too. The m_nu1 upper bound (7.3e-7 eV one-host) stands as the condition's companion.
The clean statement: Affleck-Dine gives the observed matter if the lightest neutrino is nearly massless AND its Dirac Yukawa is above ~0.26 - a target for G49.

## C156 — the lightest neutrino from the string scale closes the Affleck-Dine condition on both candidates (2026-11-30)
PREREG_C156_LIGHTEST_NEUTRINO locked and pushed first (19eaacb). Assumptions, one dial nu1_cubic_Ms (role assumption):
A1 the lightest neutrino's Dirac term is a cubic quiver coupling at the singular point, y = sqrt(2) g at M_s (N=4 normalisation; exact at orbifolds, approximate at dP3);
A2 its heavy partner sits at M_s (inverse seesaw with the wheel's mu = m32/sqrt(Vol)).
| | y_nu1 | needs > | m_nu1 predicted | m_nu1 allowed (AD) | CP factor needed | phi_osc vs M_s |
| one-host | 0.83 | 0.26 | 2.8e-8 eV | <= 7.3e-7 eV | 0.038 | 7.1e14 < 1.15e16 |
| mirror   | 0.78 | 0.25 | 2.0e-8 eV | <= 2.1e-8 eV | 0.95  | 2.9e15 < 9.4e15 |
The inverse seesaw with a string-scale partner gives exactly U40's tiny value (it was compared to m3 and failed; it is the natural LIGHTEST neutrino). All validity checks hold:
U36:matter_asymmetry IN on both. Lights: mirror 95/11/7 -> 96/10/7; one-host 81/12/9 -> 82/11/9. Gates unchanged in count (the lens is lit but its derived slit stays open on the assumption dial - honest bookkeeping).
Fragility: the mirror needs near-maximal CP (0.95, or 0.21 with the hand normalisation) and a decay strength kappa >= 1; the scanner finds kappa/3 turns it off. One-host has a 26x margin.
Forward prediction (both): m_nu1 ~ 2-3e-8 eV, sum m_nu = 0.0588 eV (normal ordering minimum). The heavier two neutrinos still need the D7 lepton sector (G49); U40's oscillation-scale lens unchanged.
Scanner fixes found on the way: (1) assumption masters that feed strings (nu1_cubic_Ms, dark_mismatch, kappa_decay) were never pulsed, so lenses fed by them could pass the derived gate -
they are now cups with their own role; (2) continuous dials sitting at 1.0 were pulsed as on/off switches (to 0), which crashed; they now pulse x3 and /3.

## C158-C160 — the wheel runs itself; proton dials; hypercharge D7 test; teething (2026-11-30)
- C158 engine: protonbreath.py (our proton = mp_scale dial on U20 and U48; dark proton = dD_p with its own amount), breathe_all.py (every open dial: pulse first, quiet dials skipped,
  the rest breathed inside-out and outside-in, per-lens flips and best islands), auto.py (watches every input; on change runs controls, compass, song on BOTH SN sets with the C157
  verdict, the breath, scanner, gates, gap map, write-up, teething, then commits and pushes). Gates now drive the gap map: every open gate is an item and closes when the gate closes.
  First manual breath: our proton is pinned (band 0.993 .. 1.067 of the QCD-derived mass, U20); the dark proton has two best islands - heavy (>= 2.4 m_p, where the derivation puts it)
  and ~1e-3 m_p, where DES lensing turns IN but self-interaction turns OUT (same score: a trade, reported).
- C157 data: DES-SN5YR Dovekie loaded in song.py (1820 SNe, inverse STAT+SYS); song lensing note DES Y3 -> Y6. The fit runs inside the loop.
- C159 (lock a72f3e9): the weight hypercharge still needs at dP3: k_Y 2.265 (have 1.123). One D7 U(1) with an allowed coefficient on an available cycle: best c = 1/6 on tau_b,
  70 % off -> U53:hypercharge_D7 OUT. Requirement now explicit: a third 4-cycle at tau = 20.8 / c^2 (c = 1/2 -> 83; c = 1 -> 21). One-host 82/11/9 -> 82/11/10 (new lens).
- C160 (lock b7dbe12) teething, every loose end found by the scanner wired: m_bb (0vbb 1.5-3.7 meV vs 28 meV IN), LHC wino (soft scale 1.2e10 vs 670 GeV IN), nHz GW (no source of ours: IN as
  astrophysical), GW speed read from the registry, AD target from registry eta_B; m_tau/m_mu and alpha_s_lattice retired (duplicate votes). New controls c_darkmirror, c_adgen,
  c_dark_radiation: 14/14 PASS. Reported strings listed in the write-up (section 10).
- Teething bugs fixed: (1) gates.py wrote its card file AFTER printing, so every 'gates.py | head -1' I ran could lose the file (the mirror's U54 cards were missing) - now written first;
  (2) the shared memory database locked when the loop and an edit ran together - WAL + timeout; (3) teeth.py checks: controls, wiring, locks, votes, gate logic, finite numbers,
  field embedding, repo mirror - runs every turn; a FAIL is logged and holds verdicts.
- Lights now: mirror 99/10/7 (113 -> 116 lenses), one-host 85/11/10 (102 -> 106). Gates: mirror 92/116, one-host 79/106.

## C161 — knobs on the field, turned by hand on the live engine (2026-11-30)
PREREG_C161_KNOBS (37e4ba5). Every underived piece is a knob (default off; knob lenses never counted or gated): knots.py measures each knob's target from data through the wheel's own strings.
Hands-on session (one-host; knobs_session.py turn/roll; C161_knob_session_quiver_onehost.json):
| knob | fit window (all lights at best) | moves |
| D7 hypercharge cycle tau_Y (c = 1/2) | 79 .. 89 | U53 sin2w OUT -> IN, hypercharge_D7 OUT -> IN |
| nu_3 heavy partner M_N3 | ~1e13 GeV (IN from 8.3e12 to 1.2e13) | U40 nu_osc_scale OUT -> IN, nu_inverse EDGE -> IN |
| dark share at reheating | <= 0.0056 | U48 extra_radiation (EDGE from 0.0065, OUT from 0.0105) |
| AD CP phase | >= 0.037 | U36 matter_asymmetry |
| flavour eps / q (up, down, lepton) | 0.0037 / 1.104; 0.0188 / 0.650; 0.0589 / 0.763 | U55 knob lenses only (U42's own derivation still OUT) |
All knobs at their windows: one-host 85/11/10 -> 88/11/7 (counted lights; not claimed - knob-lit). What stays OUT with every knob in: raw Li7, DES lensing, and U42's derived flavour (masses, nu split, PMNS).
Hints the knobs give (not claims): M_N3 ~ 1e13 GeV sits at the mirror's PS scale (7.7e12); the up-type radiative power q ~ 1.10 is close to Vol^-1, down-type 0.65 close to Vol^-2/3 (= 1/tau_b) - the two natural LVS suppressions.
Teething fixes found by turning knobs: board dials leaked between candidates/pulses (the mirror inherited one-host's hypercharge lens) - every spin now restarts from the board's own values; mirror na list gains U53:hypercharge_D7.
Loop split into a FAST track (knots, knob+dial breath, gates, gap map, teething, push) and a SLOW track (controls, compass, both-SN song fits).

## C162 — a knob on every gap, every knob fitted by turning it, the fits kept as containers (2026-11-30)
PREREG_C162_KNOBS_EVERY_GAP (cc72930). 33 knobs, each wired into the real calculation of its lens (U42 in knob mode with the fermion wheel's own anchors/weights; U43 beam lifetime;
U44 Li7 and Omega_Lambda; U48 S8; U36 birefringence, W0 flux, O3 count; U38 EWSB; U41 thermal leptogenesis; U22 hidden scale; U50/U51 dark energy; the dark Higgs sign).
Every knob rolled across its box with its group held at the data centres, edges bisected (knobs_session.fit_all; C162_knob_fits_<cand>.json). Fit windows (one-host; mirror in its file):
- hypercharge D7 cycle tau_Y 75.6-91.0 | nu_3 partner 8.1-9.0e12 GeV | nu_2 partner 1.9-2.2e13 GeV | dark share at reheating <= 0.65 % | AD CP phase >= 0.039 (mirror >= 0.956)
- flavour: eps up/down/lepton 0.0032-0.0043 / 0.016-0.022 / 0.051-0.068; radiative power q 1.09-1.12 / 0.636-0.664 / 0.749-0.777; b/tau 1.2-2.2
- CKM 12/23/13/delta and PMNS 12/13/23 windows = their data bands (no structure yet - the mixing has to come from the quiver)
- neutron dark branch 0.19-1.4 % (beam vs bottle) | Li7 destruction x2.4-5.6 | Omega_Lambda 0.670-0.699 | S8 extra suppression 2.3-3.1 % (DES and Planck BOTH IN there)
- birefringence 0.16-0.39 deg | EWSB crossing factor <= 7e-6 | hidden scale x0.002-0.48 | dark energy w0 -1.03..-1.10, wa -0.06..-0.38 (joint band, 32 cells IN: C162_w0wa_joint)
- dark Higgs sign: only +1 works (the unbroken branch fails self-interaction, condensation, S8) | EMPTY: thermal leptogenesis (M1 >= 1e9 GeV needs T_rh > 1e9; one-host 6.3e8) - the asymmetry must be Affleck-Dine
All knobs at their window centres: one-host 85/11/10 -> 103/2/1, mirror 99/10/7 -> 112/3/1 (knob-lit, not counted). What no knob fixes: thermal leptogenesis (empty, by design superseded).
Containers (containers.py, CONTAINERS_<cand>.json): each window is the target its derivation must land in; status open / tied / broken / empty / n/a; every container is a gap-map
item that closes itself when tied; new goalposts G57 neutron dark decay, G58 Li7 destruction, G59 birefringence, G60 O3 count, G61 hidden scale, G62 dark energy.
The engine: the slow track refits every knob (knots -> knobs_session -> containers) whenever the field's code or data change; the fast track breathes, gates, maps, teethes, pushes.
Teething: (1) C161 deviation D1 - knobs are OFF in the counted field, so they no longer reopen gates (92/116 and 79/106 restored); (2) teeth skips knob units; all checks PASS except the repo copy, fixed by this push.

## C163 — speed: one spin of the whole field 0.145 s -> 0.0054 s (27x), lights unchanged (2026-11-30)
Profile of a spin: half in the dark-mirror QCD running (a 20 000-step walk), ~40 % in the dark-energy thread ODE, the rest in the Higgs RG and reading the registry from disk.
- darkmirror: one-loop alpha_s^-1 is linear in ln mu between thresholds -> solved exactly segment by segment (agrees with the walk to 1e-4, the walk's own step error; control and
  D1646 7.40 reproduced), results cached. thread.E_of, the Higgs top coupling and the registry read are cached (registry keyed by file time, so a data change is picked up at once).
- Counts unchanged (one-host 85/11/10, mirror 99/10/7); 14/14 controls PASS. Every stage built on spins (breath, knob fits, compass, scanner) speeds up the same way.
C163 (cont.): an in-process result layer in front of the memory database (same key, same answer): a repeated spin 0.0009 s, a fresh one 0.005 s. The breath builds its dial list once
per pass (was once per dial, 0.55 s each) and its workers start fresh. A full breath of one-host (48 dials and knobs, both directions) now takes 56 s.
A setting outside a wheel's domain is now a wall in the breath, not a crash: W0 shows a SECOND island 4.35-5.83 besides 9.90-14.72 (walls U4 n_s, U39 r); g_s is pinned at 0.1187-0.1201.

## C164 — the slow track's bottleneck removed: the song's CAMB numbers from a checked grid (2026-11-30)
The song (cosmology fits) called CAMB (0.1 s) on every step for z*, r_s*, r_drag. Those depend on omega_b and omega_c only, as long as dark energy cannot act before
recombination. Checked on CAMB itself: varying H0 62-76 and (w0, wa) changes them by <= 2e-6 while w0 + wa <= -0.5 (at -0.5: 4e-6; -0.4: 3e-5; the grid is NOT used above -0.5).
boltz_grid.py: a 25 x 25 CAMB grid (omega_b 0.0195-0.0255, omega_c 0.095-0.145; built in 21 s), bicubic splines: error <= 3e-6 against direct CAMB at random points.
Outside the grid or for w0 + wa > -0.5 the song calls CAMB directly (exact). Total error <= 1e-5, 30x below Planck's error on l_A.
Result: LCDM fit 8 s, w0waCDM 25 s; chi2 1443.49 (same as direct CAMB) and 1439.62 (direct 1439.61); w0 -0.949, wa -0.306 as before.

## C165-C166 — the squeeze and the lungs: the field breathes from the centre out, every container on the same beat (2026-11-30)
- SQUEEZE (squeeze.py; Danny: trap the light between mirrors and push them in): start from last pass's walls, confirm each (5 spins if it held), open outward until caught if
  it moved, halve the gap to 1 %. Compass one-host ~6 min -> 29 s; knob fits ~10 min -> 7 s (1 s when nothing moved). Pairs (w0, wa) squeezed as a box (four mirrors).
  'Holds still': a container whose upstream unit versions and data are unchanged and whose walls held twice is skipped; the breath reuses a dial's last result when nothing upstream moved.
- U4 (n_s, r, running, BBN ring; 1.3 s per solve) tabulated in its one input C: 132 nodes, each interval checked at its midpoint against the solver, failing intervals split and
  re-checked (3 levels), still-failing ones always go to the solver (109/131 trusted). Random check: 0 light flips, worst pull error 0.0012 sigma. Bug found: the table's version tag used
  Python's hash(), salted per process, so every process rebuilt it (4-5 min) - now a stable hash.
- LUNGS (lungs.py; Danny's design): rings from the centre out, each with its dark twin - L1 first split (quark/lepton splits, mixing, nu partners | dark_mismatch), L2 what they make
  (proton, neutron dark branch, hypercharge cycle, EWSB | dark proton), L3 nuclei/atoms/early fire (Li7, dark share, CP, M1 | xi_D, laces), L4 the sky (w0, wa, Omega_L, S8, beta,
  hidden scale, W0, g_s, p, thread). On each beat EVERY wall in the ring steps at once (Jacobi); inhale = one fracture level per beat (each level's measurement kept, +- half gap);
  exhale from full lungs = walls seen from outside; in vs out compared (solid / not solid); leans logged. Inner rings held at their centres while the next breathes.
  Both candidates breathed side by side in ~1 min. Not solid both ways: one-host dark_proton (its second, light island); mirror dark_mismatch and wa.
  Lean found: with the inner rings at their centres the dark-energy window moves (one-host wa -0.54..-0.17; mirror w0 -1.07..-0.95, wa -0.25..-0.03) - the inner layers push on dark energy.
- Engine: slow track = controls | compass (both candidates side by side) | song (both SN sets) | knots -> lungs (side by side) -> containers (lungs windows first). 14/14 controls,
  teething 0 FAIL, lights unchanged (85/11/10, 99/10/7), gates 79/106 and 92/116.

## C167 — the breath runs from the Big Bang outward, a compass at every catch, a closing joint breath (2026-11-30)
- Rings now ordered by TIME, not by hand: every unit carries the temperature at which the physics it tests happens (wheel_config epoch_T_GeV); a container sits in the ring of the
  hottest lens its walls touch. R1 at the Big Bang (strings, inflation, unification) -> R2 the first fracture (PS breaking, seesaw, asymmetry, reheating) -> R3 the particles ->
  R4 nucleons and nuclei -> R5 atoms and the dark wall -> R6 the sky. Each ring finishes before the next; inner rings held at their centres.
- A compass at every catch: the moment a wall is first caught it is squeezed to full depth (1 %) against the whole field out to the sky. Rings settle in 2 beats (was 9-14).
- Exhale skipped where the wall did not move (its outside view is known). Cosmology fits warm-start from the last best answer (w0waCDM 18 s -> 12 s, chi2 identical 1439.617).
- CLOSING BREATH: every container of every ring squeezed at once. Cross-ring couplings found: dark energy wa on both candidates (one-host -0.68..-0.27, mirror -0.41..-0.08 when
  everything is in), W0 on one-host (narrows to 10.2-14.3).
- Wiring found by the joint breath and fixed: two pairs were the same physics twice - the dark-share knob sets xi_D (xi_D no longer breathes beside it), and the dark-proton dial
  overrides the dark proton derived from dark_mismatch (it biased dark_mismatch's wall to 3e-13 instead of 1.2e-9). The dark proton now breathes last as a free explorer
  (home from 2.4 m_p up). Windows compared on log scale for dials spanning decades.
- Both candidates breathed side by side in ~75-100 s. 14/14 controls, teething 0 FAIL, lights 85/11/10 and 99/10/7, gates 79/106 and 92/116.

## C168 — the engine, one pass of upgrades: a full self-checked pass of both candidates in 80 s (was ~1 h this morning) (2026-11-30)
- Spin 5.5 ms -> 0.8 ms: exploratory spins (breath, squeeze, scanner) are no longer written to the memory database (WHEEL_NORECORD; the database still records controls and fits);
  the dark wall reads the registry once per change of the file; the field copy is one level deep.
- Fast results on disk: the in-process result layer is saved per code+data fingerprint and reloaded by every process (a second process ran 100 spins in 0.1 s).
- Cache killer found: the fingerprint included every cloud_runs/C1*.json, i.e. results rewritten every pass - so every pass threw the cache away. Now only the files a unit reads as input.
- U4 table refined 6 levels: no untrusted interval left where the candidates sit (C 1e-6..3e-6); 0 light flips in 30 random checks, worst pull error 0.0012 sigma.
- Merged stages: the lungs are the only breath and write the compass bands (gates and knots read them); the old fast breath and the separate compass and knob-fit stages are gone.
  Quiet containers (touched nothing, whole box) stay quiet until their upstream changes. Two lungs workers stay alive between turns. The bookkeeping (containers, scanner, gates,
  gap map, write-up) runs as one process per candidate, both side by side (25 s for both).
- Slow track = controls + cosmology fits (both SN sets, warm-started) only.
- Not done, by engineering judgement (stated): wall prediction from continuous pulls, a learned whole-field emulator, joint prediction of every wall from a sensitivity map,
  compiling hot units, an array rewrite of all units. With a spin at 0.8 ms and remembered walls costing ~5 spins, the remaining time is process start-up and bookkeeping, not spins;
  these would add risk for small gains now.
- Full fast pass (breath of both candidates, containers, gates, gap map, write-up, teething, push): 80 s warm, 155 s cold. Teething all PASS, lights and gates unchanged.
- Note: GitHub reports the repository moved to dannyeldridge54/AEGIS; pushes to the old address still land.

## C169 — solidity: regression suite, duplicate-physics check, supervisor (2026-11-30)
- regress.py: every unit's outputs at each candidate's settings, blessed with the unit's code version and the registry/field hash. Teething T9: numbers that move with code and data
  unchanged = DRIFT (FAIL); numbers that move with a code or data change are reported and re-blessed. First check: both candidates OK.
- dupes.py: for every knob K and every dial D, does D still move anything while K is on? If not, D is the same physics as K. Positive control: must find xi_D <- knob_branch
  (the pair found by hand in C167) - PASS on both; no other duplicates. Runs on the slow track whenever the field's code changes.
- Supervisor: a scheduled reminder restarts both tracks before their 2-hour cap (next 19:57 CT) and re-schedules itself.
- First automatic pass on the C168 engine landed 18:06: teething all PASS.

## C157 result (locked rule, run by the engine's slow track) — the dark-energy hint holds on both supernova sets: SN-ROBUST (2026-11-30)
Pantheon+: w0 = -0.949 (1.1 sigma from -1), Delta chi2 (LCDM - w0waCDM) 3.9. DES-SN5YR Dovekie: w0 = -0.926 (1.6 sigma), Delta chi2 4.4. Lensing note DES Y6 in both.
Rule (PREREG_C157): |w0+1|/sigma changes by < 1 between the sets -> SN-ROBUST. The mild pull away from a cosmological constant does not rest on one supernova calibration;
it stays weak (~1-1.6 sigma; AIC near-tie with two extra parameters).

## C170 — pairs mapped as regions, islands mapped, the engine writes what it needs (2026-11-30)
- w0/wa never settled because their allowed region is a DIAGONAL band: a box squeezed axis by axis slides along it (tried: it moved every breath). Now the pair is mapped as a
  region (25 x 25 grid, everything else at its centre): identical on consecutive breaths (stable by construction). One-host: 49/625 cells, w0 -1.06..-0.30, wa -2.33..0.00, centroid
  (-0.64, -1.15) - the familiar DESI-like line; the plain cosmological constant (-1, 0) is not among the best cells with every other knob at its centre. Box widened (w0 -1.6..-0.3,
  wa -3..1); the band still meets the w0 = -0.3 edge (open along the line).
- Containers that are not solid both ways get their islands mapped (41-point grid; runs of the best score), not merged into one band; the compass file carries the islands.
- needs.py: every turn the engine writes NEEDS_<cand>.md from its own outputs - gates (what is still to derive), containers (each window a derivation must land in), the breath
  (two homes, couplings, boxes too small), gap map, teething.

## C171 — the two-ended compounding law (Danny's hot/cold poles): tested, every locked rule FAILS; the sign-of-charge rule comes closest (2026-11-30)
PREREG_C171 (+ addendum R3, locked after R1/R2 failed). Data = the measured q containers (m1/m3 = Vol^-q): one-host up 1.071-1.092, down 0.627-0.650, lepton 0.739-0.758.
- R1 one law for all (same energy): predicts 0.82 for all -> misses 7-24 window half-widths. FAIL.
- R2 energy by hypercharge (2:1:3): misses 26-36. FAIL.
- R3a poles by the SIGN of the charge (up at +, down and lepton at -): predicts down = lepton = 0.70; measured 0.64 and 0.75 -> misses ~5. FAIL, but by far the closest.
- R3b poles by sign, energy by |Q| (lepton = 3 x down): misses 9-32. FAIL.
- Which pole is colder (more suppression, larger q): the POSITIVE pole (up quarks) on both candidates - opposite to 'positive = hot'.
Mirror candidate: same verdicts. No dark-side prediction made (only a passing rule earns one). Open: an energy rule that separates down from lepton while keeping them on one pole
(e.g. colour: quarks carry 3 colours, leptons 1) - would be a new locked rule.

## C171 R4 + C172 — steps across the whole field: the built-in LVS ladder, one hint, the rest at chance level (2026-11-30)
R4 (equal family steps: lightest = 2 x middle in log, locked): up 2.11, down 1.75, lepton 2.89 -> FAIL (up within 6 %, the others far).
C172 step search (exploratory, PREREG_C172), every scale as M_P Vol^-k:
- Real, but BUILT IN (the LVS ladder the model is made of): M_s at k = 1/2 (M_P/sqrt(Vol)), gravitino ~1, soft scale and dark EW scale 7/4 (= 1 + the chosen p = 0.75).
- One HINT not built in: the nu_3 heavy partner container sits at k = 7/6 on BOTH candidates (one-host 1.171, mirror 1.168; different volumes). If real, M_N3 = M_P Vol^-7/6 -
  a derivation target for the D7 lepton sector (G49). Chance of a 2 % near-fraction (q <= 6) per number is 79 %, so it is only a hint until derived.
- Flavour log-ratios: 7 of 15 pairs near simple fractions (e.g. up/down lightest 5/3, up middle/lepton middle 2) - chance per pair 55 %: consistent with luck.
- Ordinary particles sit at k 3.4-4.7: no step structure beyond the electroweak scale itself (k 3.44).

## C173 — primes, vortex math, golden and silver ratios (exploratory, PREREG_C173) (2026-11-30)
- Primes among the field's 15 integer counts: 4 (13 = h11, 3, 3, 2) vs ~6.7 expected -> no pattern (p = 0.96).
- Golden ratio / silver ratio: 0 of 24 pure numbers within 2 % of a power (chance 3 % each) -> none.
- Vortex (digital roots of the integer counts): 9 of 15 on the {3, 6, 9} axis vs 5 expected (p = 0.03). Digital root in {3,6,9} = divisible by 3; the field is built on threefold
  symmetry (C^3/Z_3 point, three families, del Pezzo nodes), so this is the geometry's Z_3 showing through - explained, not new.
- Structure noted (Danny's torus/vortex picture): the inflaton is the shape modulus tau of a torus; inflation ends at rho (the order-3 point of SL(2,Z)) and the dark-energy thread
  settles at the image of i (order 2) - the only two stopping points of the torus's shape space: a threefold entry and a twofold (up/down) exit. Recorded as existing structure, not a claim.

## C175 — circulation through the strings (Danny: the field is a fluid; the strings carry the flow back through the centre) (2026-11-30)
Containers whose walls are held by the same lens are tied by a string. After the one-way breath the flow starts at the outside (sky and dark wall), travels along the strings,
and only the containers it reaches breathe again; repeated until nothing moves (secure). Both candidates: the flow returns, breathes the containers it reaches, nothing moves ->
SETTLED in one circuit. The string network is a set of small clusters (e.g. W0 - g_s - p; each flavour sector's eps - q), so the field is mostly secure ring by ring; the one
coupling the strings do not carry is W0's narrowing in the joint breath (it acts through lenses W0's walls do not touch).

## C176 — the everyday numbers and their dark twins on the field, and how they interact (2026-11-30)
PREREG_C176 + DEVIATIONS D1-D3 (scale bug in the rule, dark rule incomplete, double vote) - all found by the first spin and logged before the recount.
- Our neutron-proton difference: 1.47 MeV vs 1.29 measured (lattice split, quark masses run to 2 GeV) -> IN on both candidates.
- Dark copy: dark n-p = 1.2e8 MeV (one-host), 6.2e7 MeV (mirror): the dark proton is stable; dark neutrons freeze out about as common as dark protons but decay in ~1e-6 s
  (unless dark nucleosynthesis captures them - not computable today; reported, not counted).
- The leak (our neutron decaying into the dark side) is CLOSED: the dark proton is ~1e8 MeV, far above the neutron. So the beam-vs-bottle lifetime puzzle (knob container
  0.2-1.4 %) cannot be a decay into the dark wall - it needs something else.
- alpha_EM^-1(M_Z) from the field's own running: 86.4 (one-host) vs 127.95 - the same hypercharge wall as sin^2 theta_W (one vote, deduped). It turns IN with the hypercharge
  cycle knob (tau_Y ~ 80) like sin^2 theta_W.
Interaction map (every knob and dial pulsed; C176_interaction_map.json): dark n-p and the dark proton mass <- W0, g_s, p, dark_mismatch (through the soft scale -> the dark Higgs);
alpha(M_Z) <- W0, g_s, p, hypercharge cycle; our n-p <- only the quark masses (data until the flavour derivation lands; the flavour knobs move it in pairs).
Lights: one-host 85/11/10 -> 86/11/11 (n-p IN, alpha OUT with sin2w), mirror 99/10/7 -> 100/10/7.

## Note (2026-11-30) — reionization (the second plasma) and the dark-energy hint: what the wheel can and cannot see
The wheel's CMB lens uses compressed distance priors (R, l_A, omega_b), which are built to be blind to the optical depth tau; tau (0.0544) is a fixed CAMB input. So freeing tau on
the wheel changes nothing until the full CMB spectra are wired in (G35; the Planck likelihood files are not reachable from this shell). Published check (arXiv 2504.16932, Jhaveri
et al.): with tau = 0.09 instead of 0.06 the DESI-CMB tension in LCDM drops from 2.1 to 0.9 sigma; the dynamical-dark-energy preference from ~2.8 to ~1.4 sigma (best fit
(w0, wa) moves from (-0.5, -1.5) to (-0.8, -0.6)); and the effective neutrino mass moves from -0.08 eV (2.4 sigma below the minimum) to 0.01 +- 0.06 eV - consistent with the
minimum sum the wheel predicts (0.0588 eV, lightest neutrino ~3e-8 eV). tau = 0.09 is itself 3.8 sigma from Planck's low-l polarization (CMB without low-l pol gives 0.090 +- 0.012).
Reading for the wheel: part of the dark-energy hint can be reionization; the wheel's own w0wa preference (1.1-1.6 sigma, C157) is already the weak version. To test it here: G35.

## C177 — one asymmetry for both walls (G24 cup): a NEAR MISS - the dark proton would have to be 5.4 x ours, the dark atoms' collisions want >= 13.9 x (2026-11-30)
PREREG_C177. With the same Affleck-Dine field on both sides, the dark lepton asymmetry per inflaton energy equals ours (M_eff = M_s^2/(y^2 mu) is the same on both sides), so
Omega_DM/Omega_b = m_pD/m_p exactly. Data: 5.356.
- T1 at the derived dark Higgs (r = sqrt(Delta) M_soft/v): d_p = 3.4e5 (one-host), 1.8e5 (mirror) -> 60 000x too much dark matter. FAIL as derived; the dark asymmetry would have to be
  1.6e-5 (one-host) / 3.1e-5 (mirror) of ours.
- T2 the copy that gives 5.36: r = 382 (dark mismatch Delta ~ 1e-11 one-host); the self-interaction wall needs r >= 1969, where the ratio is 13.9 - a factor 2.6 too much. FAIL, narrowly.
- T3 dark sphalerons: ON at r = 382 on both (the dark lepton asymmetry does become dark baryons); at the derived r they are ON on one-host, OFF on the mirror.
Reading: 'one asymmetry, one copy' predicts the famous m_DM ~ 5 m_p, and it misses the dark-atom collision bound by about 2.6x in mass (about 5x in r). The hard-sphere bound
sigma/m <= 1 cm^2/g used by U48 is the strict end of the cluster/dwarf range; whether the window opens at a looser bound (a few cm^2/g) is a lens question, not a fit - logged, not changed.

## C178 — coincidence sweep across every scale on the field (exploratory, same rules as C172) (2026-11-30)
276 pairs of scales (strings, containers, particle masses) tested for landing within 25 % of each other on BOTH candidates (chance ~1 % per pair per candidate):
- 3 hits, all explained: M_soft = v_D (built in: r = M_soft/v), H_inf ~ m_inflaton (built in: m = 0.866 H), m_mu ~ m_s (a known coincidence of the data, not the model).
- Cross-candidate: one-host's nu_3 partner container lands on the mirror's Pati-Salam scale (ratio 1.11) and its nu_2 partner near the mirror's gravitino mass (0.82).
  Expected ~0.5 such matches by chance out of 46; found 2 (p ~ 0.08) - a mild hint, consistent with the earlier one (M_N3 ~ M_P Vol^-7/6). Not a claim.

## C179 — the unexplained telescope numbers against the field (exploratory map, no new fit; 2026-11-30)
Each open anomaly, what the wheel gives, and what it would need. Numbers from the wheel units already locked (C132 song, C152 darkmirror, C176/C177); no knob was turned to match.

| Anomaly (telescope) | Size seen | Wheel gives | Verdict |
|---|---|---|---|
| H0 (SH0ES vs CMB) | 73 vs 67-68 | 68.05 +- 0.54 with no H0 notes -> 4.3 sigma | NOT explained (sides with CMB) |
| S8 clumping (DES Y6, KiDS) | ~2-3% low | 3.6 sigma vs DES Y6 unless knob_S8 suppresses 2.3-3.1% | knob only, no derivation |
| CMB birefringence (Planck) | ~0.34 deg | no rolling axion on the field | NOT explained |
| Lithium-7 (BBN) | x3 too much | needs x2.4-5.6 destruction; no channel | NOT explained (knob) |
| Dwarf-galaxy cores (cusp/core) | sigma/m ~1-10 cm2/g at low v | dark atoms: r=382 -> 61, r=1969 -> 0.87, derived r=4.9e7 -> 5e-14 cm2/g | EDGE: works only near the dark-Higgs ratio r~1000-2000, not at the derived r |
| EDGES 21 cm dip | 2x deeper | kinetic mixing eps <= 1e-9 -> no extra cooling | predicts NO excess (consistent with SARAS-3 null) |
| JWST early bright galaxies | too many, too early | nothing extra | NOT explained |
| DESI evolving dark energy | 1.1-1.6 sigma on the wheel | SN-robust weak hint; reionization tau=0.09 halves it | weak, not a field signal |
| Neutron lifetime (beam vs bottle) | ~9 s | dark leak closed (m_pD > m_n) | NOT from the dark wall |

**Pattern.** Only one anomaly lines up with the field: the dark-atom collision strength. The same r ~ 2000 that the one-asymmetry near miss (C177) asked for gives ~1 cm2/g, which is the size dwarf-galaxy cores want. At the derived r (4.9e7) it is gone. So the one place the telescopes and the field touch is the dark-Higgs ratio r: if r sits near 10^3 instead of 10^7.7, the field would explain cores AND come within a factor ~2.6 of one shared asymmetry. That is a hypothesis to lock (velocity-dependent sigma/m curve vs cluster bound < ~0.1-1 cm2/g), not a result. Everything else on the list is either unexplained by the field or handled only by a knob.

## C180 — dark atoms vs small-galaxy cores and cluster limits (PREREG C180, lock 28902ca; 2026-11-30)
On the wheel as **U57** (inputs dD_e, dD_a, dD_p; lights cores, cluster). The control is darkmirror.sidm_control and it passes: the energy map, two unit routes and the fit limit all check. The cross section comes from the Cline–Liu–Moore–Xue transport fit (arXiv:1311.6468), and its velocity dependence is real; it is not geometric.

**Verdict: IN window exists.**
- r = 2.9e3 to 7.3e3. Dark hydrogen weighs 20–50 GeV.
- At 30 km/s σ/m runs 0.5 → 10 cm²/g. At 1000 km/s it is < 0.1, so the cluster limit is safe.
- σ falls about 95× from dwarf to cluster speeds, which is the velocity trend SIDM fits prefer.

**But the derived r (4.89e7, from Δ = 1) is NOT in the window.**
- At the derived r, σ/m is 2e-12 cm²/g, so the dark atoms are collisionless and the light is U57:cores OUT on both candidates.
- To land in the window, the mismatch dial needs Δ = (r/4.89e7)² ≈ 3.5e-9 to 2.2e-8. That is a tuning of about 10⁻⁸, not a derivation.

**Reported, not scored:**
- (1) The dark R = m_pD/m_eD locks at 12.9 for every r > ~1300. That is below 15.42, so no dark molecules can form and the halo is not over-cooled. The fit is near the R = 15.5 scattering-length zero, so it is good to about ×2 here.
- (2) Dark radiation needs branching ≤ 3% at any r. That is the same as before, so no new wall.
- (3) One shared asymmetry needs m_pD = 5.4 m_p, which means r ≈ 380. There σ/m(30) ≈ 10⁴ and the cluster limit is OUT. So the core window needs the dark asymmetry 4–10× smaller than ours. The C177 near miss widens from ×2.6 to ×4–10.
- (4) α_D ≈ 0.0078 is below 0.03, so leftover dark ions could add low-velocity scattering. That is not modelled; it is a caveat.

Engine: U57 is on the dark lane (epoch 6, T ~ 1e-13 GeV), with a gates LOCK and CONTROL. NEEDS will list U57:cores, and the knob is dark_mismatch.

## C180 D1 — leftover dark ions change the picture (exploratory, post-lock; 2026-11-30)
- The field's dark matter is heavy and sparse, so dark recombination freezes out early.
  - At the derived r it stays 99% ionized: a dark plasma, not dark atoms.
  - Solver: Kaplan et al. 0909.0753. Its control on our hydrogen gives 4e-5, below the real 2e-4 as expected for C = 1.
- Coulomb scattering goes as v^-4, so it is naturally large in dwarfs and tiny in clusters.
- With ions included, the core window moves to r = 4.2e5 – 1.06e6:
  - dark hydrogen mass 3.0–7.5 TeV
  - σ/m ≈ 2.3 cm²/g at 30 km/s
  - 2e-6 cm²/g at 1000 km/s
- Required mismatch Δ = 7e-5 to 5e-4, i.e. r within ×46–116 of the derived value.
  - The atoms-only window needed Δ ~ 1e-8, so the tuning drops by about four orders of magnitude.
  - The derived r (Δ = 1) is still OUT: σ/m(30) ≈ 5e-6.
- A fully ionized plasma at the derived r gives at most ~1e-3 cm²/g in any channel, so ions alone can't rescue Δ = 1.
- Caveats, not modelled:
  - Collective plasma instabilities in merging clusters, which can be far stronger than two-body Coulomb and may close this window.
  - Dark acoustic oscillations.
- Engine:
  - U57 now takes dD_h and reports dark_ionized, sidm_*_ions and the light cores_ions.
  - New controls c_sidm and c_dark_ions are in controls.py (now 16).
  - The fast track lost a duplicate knots pass. knots and needs now run per candidate in parallel with their own caches, each turn prints a timing line, and the worker pool is closed before a reload (no more leaked semaphores).

## C181/C182 — does everything else fit the core pattern? And a new wall: the dark plasma (PREREG C182, lock c0da8a6; 2026-11-30)
**Fit check (C181, on the engine via lungs.score).**
- With dark_mismatch moved into the ion core window, the window on the field's own mapping is Δ ≈ 3e-4 to 2e-3.
- The only light that flips is U57:cores_ions (OUT → IN). Nothing else on the board breaks: BBN, dark radiation, leak, n−p, AD and the cosmology lights are all unchanged. So the core window is compatible with everything else the field already fits.
- No dark sound waves to help S8: the dark plasma stops being dragged by dark light before z ~ 1e9, so it leaves no imprint on observable scales.

**The new wall (C182).** The field's dark matter is a 99–100% ionized dark plasma with α_D ≈ 0.0078.
- Two 2024 particle-in-cell studies (arXiv:2411.11958, 2411.15981) bound such plasmas through Weibel and filamentation instabilities in cluster mergers. The weaker form is α_D < 6.2e-29 (m/GeV)².
- The field sits 15.0 orders over that at the derived r (m_H,D = 3.5e5 GeV) and 18.7 orders over inside the core window (4.8 TeV).
- **U57:plasma is OUT on both candidates.** The control (the rule reproduces 2411.11958 at 1 TeV) passes.
- Caveats from the papers themselves: 2D simulations, step-function slabs, no dark magnetic field. The papers call the bound conservative.
- **Exit to check next:** a dark-photon mass ≳ 1e-15 eV (range < 1e5 km) is above the halo dark-plasma frequency (4e-18 to 4e-15 eV), which would screen the collective modes. Coulomb scattering survives while m_γD ≪ μv ~ 0.2 GeV.
  - D-brane U(1)s often get Stückelberg masses. Whether the mirror's dark U(1)_EM is massless on the quiver is a derivable question, and it is the one that decides this wall.
- Engine: U57 gains plasma_orders and light_plasma; c_plasma_wall is added to the controls (17 total).
- C181 speed (from a profile of one lungs pass, 150 s):
  - The chronometer fit made 16M scalar calls (~50 s). It is now one numpy pass, cached by (w0, wa), and checked equal to the original loop to 1e-10.
  - The DESI sound fit_h is now cached.
  - The Pati-Salam quiver search (2M tadpole checks, ~10–18 s every fresh process) is stored on disk, keyed by its own code, and checked identical (4404 solutions).

## C183 — does the sound ruler change pitch over time? (PREREG C183, lock 2c29690; 2026-11-30)
On the wheel as **U58** (sound.py fit_drift). The control passes: an injected β = 0.01 is recovered as 0.0100000.
- The ruler is allowed to drift: r_d(z) = r_d (1 + β ln(1+z)), with h free.
- The field's thread rests at (w0, wa) = (−1, 0) with the knobs off.

**Scored result:** β = −0.00051 ± 0.00014 (3.6σ) → **U58:drift OUT on both candidates.**
- Read plainly: the DESI rulers plus the CMB θ* prefer a ruler about 0.35% shorter at the CMB than today.
- That is the known DESI-vs-CMB ΛCDM tension, seen as a pitch drift.
- One parameter takes Δχ² from 24.0 to 10.7. That is better than the two-parameter evolving dark energy (w0, wa) = (−0.85, −0.55), which gives χ² 11.0.

**Reported, not scored:** on the w0/wa background the drift drops to β = −0.00016 ± 0.00014 (1.1σ). So "the ruler changes pitch" and "dark energy evolves" explain the same misfit. These data cannot tell them apart.

**Return wave (the CMB's even, rarefaction peaks):** NOT TESTABLE here. The wheel reads θ* only (G35). It needs full spectra.

## C184 — the fields act on each other: dark radiation → ruler → drift → H0 (PREREG C184, lock 0564819; 2026-11-30)
On the wheel as **U59**. The control passes: CAMB r_drag at N_eff = 3.044 is 147.10 Mpc, equal to the Planck control, and it falls with N_eff (×0.968 at ΔN = 1).
- Couple the dark wall's leftover heat (ΔN_eff) to the sound ruler, then fit the DESI DR2 + θ* data with ΔN_eff and h free (ΛCDM).
- The result is **ΔN_eff = 0.154 and H0 = 69.5, with χ² 10.57** (it was 24.04 with no coupling, and 10.70 with the C183 drift).
- With that ΔN_eff in place, the **drift vanishes: β = −0.000004 ± 0.00014 (0.0σ)**. U59:coupled is **IN** (ΔN_eff ≤ 0.3 allowance, drift < 2σ).

**The chain, in words:**
- A little of the reheating heat goes to the mirror side.
- That makes extra dark radiation.
- The extra radiation makes the sound ruler a bit shorter.
- A shorter ruler explains the DESI-vs-CMB mismatch (the "pitch drift" of C183) and pushes H0 up from 68.05 to 69.5.

**What the field needs:** branching = 0.0156 at the derived r. That is 1.6% of the reheating energy into the dark sector, inside the C152 limit of 3%. It is currently a knob (knob_branch) and is the next thing to derive.

**Caveats:**
- The fit uses compressed data (θ* only), so it can't see the CMB damping tail.
- Planck alone gives N_eff = 2.99 ± 0.17. 3.20 sits about 1.2σ high, which is not excluded.
- The same misfit is also absorbed by evolving dark energy (C183). These data cannot tell the two apart; the damping tail can.
- C184 addendum (a gap the engine found):
  - The registry's newest N_eff (2.99 ± 0.07, LBT Y_p + CMB, arXiv:2603.13226) is stricter than the C152 allowance the lock used. ΔN_eff 0.154 sits 3.0σ high there, so U48:extra_radiation goes OUT (knob_branch container caps at 0.0067).
  - At the 2σ edge (ΔN = 0.09): the drift falls to 1.5σ, χ² goes 24.0 → 12.9, and H0 = 68.8.
  - So dark radiation explains about 60% of the pitch drift within today's N_eff bound. The rest needs another piece, for example evolving dark energy (C183) or reionization τ (C179).
  - The locked U59 light stays as scored (IN under its own rule). The conflict with U48 is recorded here.

## C185 — the breaking rule: each layer breaks off where the field's heat and density say (Danny: "it flips axis underneath, that portion breaks off and matter evolves"; 2026-11-30)
breaks.py puts every break at the temperature the field gives it. A symmetry picks its direction near its own scale, and a species breaks off when its rate falls below the expansion (Γ = H). The control passes: our neutrino decoupling from G_F lands at 1.49 MeV.

The mirror's ladder (GeV), using the field's dark Higgs ratio dD_h = 2.49e7:

| Break | T (GeV) |
|---|---|
| strings | 9.4e15 |
| PS breaking | 7.8e12 |
| soft scale | 6.1e9 |
| reheating | 1.9e7 |
| **dark side decouples** | **7.3e6** |
| electroweak | 160 |
| **dark QCD** | **43** |
| our QCD | 0.155 |
| **dark recombination** | **0.018** |
| ν decoupling | 1.5e-3 |
| n/p freeze | 1.2e-3 |
| BBN | 7e-5 |
| recombination | 2.6e-10 |

Read in order:
- The dark side breaks away almost straight after reheating.
- Its quarks confine at 43 GeV, before ours do at 0.155.
- Its atoms try to form at 18 MeV, before our nuclei.
- Most of it stays ionized (C180 D1).

The lungs now place units that hang on a physical break (dark radiation, dark atoms, n−p, proton, BBN, PS, reheating, soft, flavour) at that break's field temperature, not at a hand-set one. The R4 lower edge moves to 10 keV so BBN stays with the nuclei.

Containers that change ring:
- mirror: dark_mismatch and p go R6 → R4, because the dark wall now breaks off with the nucleons.
- one-host: thread_amp R2 → R1, p R3 → R2, because its PS breaking sits at the string scale.

The metronome test (do outer swings move inner windows?) is running.

## C186 — the last reheating sets the dark split (PREREG C186, lock 859db0d; 2026-11-30)
On the wheel as **U60** (moduli_dr.py). The control passes: the prefactor is 3.430, matching arXiv:1403.6810's 3.43.
- In LVS the volume modulus τ_b is light: m = m32/√Vol ≈ 1.0e11 GeV on the mirror and 1.8e11 on the one-host.
- It decays last, at T_d = 1.9e6 GeV on the mirror (4.6e6 on the one-host). That is below the inflaton reheating, so **moduli_last is IN on both**. On the mirror it is also below where the dark side breaks off (7.3e6, C185), so **this decay is what fixes the visible/dark split (G27).**

**Scored at the field's natural values** (z = 1, one Higgs pair, the copy symmetry giving the dark Higgs the same coupling):
- axion dark radiation ΔN_a = 1.43 → **OUT**. N_eff = 2.99 ± 0.07 allows ≤ 0.09.
- dark split = 1.0 (half the energy to the dark side) → **OUT**. The container allows ≤ 0.0067.

**Needed:** a Giudice–Masiero coupling z ≥ 4.1, and the dark Higgs coupling to τ_b weaker by z_D/z ≤ 0.08. These are now knobs knob_zGM (G63) and knob_zD (G27). With z = 3.5 and z_D/z = 0.05: axion DR is EDGE and the split is IN.

**Pattern link (reported, not scored):**
- ΔN_a = 1.43/z². For z = 3.0–4.0 this gives ΔN_a = 0.09–0.16, exactly the extra radiation the sound ruler wanted in C184 (0.09–0.154).
- So the volume modulus axion, not the dark side, can supply the radiation that removes the pitch drift and lifts H0.
- That leaves one condition for the dark sector: it must couple weakly to τ_b. The visible and dark quivers sit on different singularities, so z_D ≠ z is allowed. Copy symmetry alone does not force it.

## C187/C188 — the field through each sense (PREREG C187 + C188; 2026-11-30)
Built in senses.py (report, no lights). Controls pass: the GW benchmark gives f = 1.9e-3 Hz, and the colour band shares sum to 1 with the peak at E*.

**SIGHT (C187).** The volume-modulus axion glow is one smooth decay curve across the colours, not bands.
- Mirror, peak 1.97 eV: below red 27%, red 11%, orange-yellow 6%, green 9%, blue-indigo 11%, violet 5%, near-UV 30%, beyond UV 2%.
- One-host, peak 1.48 eV: redder.
- The peak is uncertain by a factor of 3 either way (from infrared-only up to mostly UV).
- To be compared with extragalactic background light. Only a tiny fraction converts to photons, in magnetic fields.

**HEARING.**
- Pitch: the sound fit puts h at 0.678 (U50 is EDGE).
- Whammy-bar bend: the C183/C184 drift.
- Distortion: the dark side's quarks are heavy, so dark confinement is close to a first-order pure-SU(3) flip.
  - Mirror: at 43 GeV it would ring at 0.08 Hz (between the LISA and DECIGO/BBO bands).
  - One-host: at 55 GeV, 0.11 Hz.
  - Ω h² ≈ 8e-21 in both. That is too quiet for any planned detector (DECIGO/BBO ~1e-16), because the dark side carries at most 0.67% of the energy.
  - So the field predicts **no audible ringing** from its flips. The nanohertz PTA hum is not from the field.

**TASTE (the recipe's stability).** Each container is an ingredient, and its tolerance is its window width.
- Most critical (baking soda): dark_sign (pinned), then the flavour charges q_down (0.5%), q_up (0.7–1.4%), q_lepton (3%), Ω_Λ (4%), M_N3 (9%), τ_Y (5%, one-host).
- Most forgiving (salt to taste): knob_branch (3.8 decades), M_N2, ε_up/ε_down (4 decades), EWSB (12 decades).
- Knife edges: knob_M1 is EMPTY (no value works, G24) and dark_sign is pinned at 1.
- Reading: the recipe is most delicate in the flavour charges, the "seasoning" of the quark and lepton masses. Those need the most precise derivation (G48).

## C189 — gap sweep: the listed fixes plus the ones I hadn't listed (2026-11-30)
Fixes:
- (1) Metronome is now a slow-track stage (C185).
- (2) The volume-modulus axion radiation is counted in N_eff (C186 D1). At z = 1, U48:extra_radiation is OUT on both candidates.
- (3) The Higgs count is checked: n_H = 1 on both candidates (h0(K^1/2) = 1), so z ≥ 4.1 stands.
- (4) The gate-card race is fixed.
- (5) Zombie child processes are reaped every turn and before a reload.

Gaps that were not on any list:
- **Assumption dials still standing:** rho_w, cS, c_tree, c_H, beta_calibrated (5), plus targets N_star, KL_bound, vol_balance_max. Nothing is UNWIRED.
- **Observables missing from the registry, now added:**
  - New Horizons COB excess 2.99 ± 2.03 nW m⁻² sr⁻¹ (arXiv:2407.06273). This is where the axion glow would show.
  - Reionization τ = 0.0544 ± 0.0073.
  - FIRAS |μ| < 9e-5 and |y| < 1.5e-5.
  - Intergalactic magnetic field B > 7.1e-16 G (arXiv:2306.05132).
  - Not yet wired into units.
- **Stale data:** 70 registry entries are dated before 2025-06, so an E18 refresh is due. First refresh: Δm²21 moved to JUNO first data, 7.50 ± 0.12 e-5 (was NuFIT 6.0 ± 0.19). θ12 was already JUNO 2026.
- **Quick reads:**
  - Axion glow vs COB: with all of ΔN_a ≈ 0.09 in axions, the total is about 20 nW m⁻² sr⁻¹. Only a tiny fraction converts to light, so the COB excess does not bound it yet.
  - FIRAS: the field injects no energy after z ~ 2e6 (the modulus decays at 2e6 GeV and the dark mixing is ≤ 1e-9), so the predicted μ and y are standard (far below the limits).
  - Magnetism: the field has no magnetogenesis mechanism yet. The IGMF lower bound is an open gap.

## C189b/C190 — full gap table on the board, containment of the rest, and the pattern test (PREREG C190, lock 13f3aba; 2026-11-30)
**Gap table (gaps.py, written every fast turn → GAPS_<cand>.md).**
- Mirror: 21 walls, 30 open containers, 1 empty, 5 assumption dials, 3 targets, 21 goalposts open, 74 stale data.
- One-host: 26 walls, 32 open, 1 empty.
- Every wall is now labelled with what closes it: derivation, tool, mechanism or dial.

**Containment added:**
- knob_mgD (dark photon mass, G65) in U57. Above the halo dark-plasma frequency it screens the collective modes, so U57:plasma goes IN; the Coulomb log becomes the Yukawa log.
- U61, the sky backgrounds:
  - FIRAS: IN on both. The modulus decays long before z ~ 2e6.
  - IGMF: OUT until knob_B ≥ 7.1e-16 G. knob_B is G64, magnetogenesis.
  - The axion glow energy is reported.
- **Still uncontained:** U29 (mirror: PS breaking during inflation, set by the assumption dial c_H) and U36:O3_poles (one-host: needs O3 geometry). These are theory/tool gaps; no data knob can hold them.

**Patterns (C190).** The controls pass: planted ladder and k/3^n values score 1.0 and beat the random draws.
- **S1 LVS ladder:** M_N3 sits at p = 1.169 (mirror) and 1.171 (one-host), which is 7/6 within 0.003 (the C172 hint returns). M_N2 sits at p = 1.117 / 1.089, not on the ladder. With only two mass containers the test cannot beat chance (random p95 = 1.0) → **no pattern claimed**.
- **S2 Z3 rationals:** 9 of 25 dimensionless centres (mirror) and 6 of 25 (one-host) sit within 2% of some k/3^n. Random draws give 0.40 and 0.44 → **no pattern beyond chance**.
- **S3 laws:**
  - **Flatness (gravity):** the Ω_Λ window 0.670–0.699 plus Ω_m 0.315 contains 1. IN.
  - **Energy conservation:** the modulus splits into axion, visible and dark shares 0.2/0.4/0.4 at z = 1 (sums to 1). The fit wants ~0.03/0.94/0.003.
  - **Thermodynamic ordering:** monotone, nothing out of order. IN.
- **Reading:** the windows obey the laws (flatness, energy, ordering). Beyond the built-in ladder they show no extra numerical pattern. M_N3 ≈ M_P Vol^(-7/6) is the one recurring hint.
- Loop tick 1 (20:00):
  - No failures.
  - Every wall is now classified: U22 → G61, U40 → G49, U43 → G57, U44 → G45/G58, U48 S8 → G22, U50 → z/w0.
  - U61 reads FIRAS μ/y and the COB room from the registry (not constants).
  - Still uncovered: U29 (theory), O3 poles (tool), U57:plasma (knob_mgD enters the containers next turn), and the unread data (DESI w0wa ×3, τ_reio, 2 retired entries).
- Loop tick 2 (20:07):
  - **U62 DESI dark energy** (DESI DR2+CMB+SN, three SN sets, 2-dof).
  - With the field at rest (w0, wa) = (−1, 0), the distance from each published fit is DESY5 4.3σ, Pantheon+ 3.0σ and Union3 3.9σ → OUT.
  - At (−0.8, −0.7) it is IN. All three fits sit inside the knob_w0/wa container.
  - Read with C183/C184/C186: in the compressed fit, extra radiation from the volume-modulus axion absorbs the same mismatch. These published ellipses assume no extra radiation, so U62 and U59 measure the same tension from two sides.
  - alpha_s_lattice and m_tau_over_m_mu are marked retired in the gap table.
- Loop tick 3 (20:15):
  - Neutron lifetime (bottle) refreshed to UCNτ full data, 877.83 ± 0.28 s (Phys. Rev. C 111, 045501, 2025); was 877.75 ± 0.34. The beam-bottle gap stays ~10 s (U43).
  - Ω_m and Ω_c are deliberately kept CMB-only (Planck 2018). The P-ACT values (2503.14452) fold in DESI BAO, which U50 already fits, so using them would double-count.
  - τ_reio is classified as context: reionization is astrophysical and the field does not predict it. It is noted for U59/U62.
  - Every registry datum is now read by a unit (unread = 0). Stale entries: 59 left for E18 refresh ticks.
  - The engine is slow but alive: the first fast turn after the restart is still breathing, competing with the metronome for CPU.
- Loop tick 4 (20:22): **engine bug, slow first turn.**
  - On a 2-core machine the fast turn was competing with the metronome, and U58/U59 refit the whole ruler (0.6 s and 2 s) at every breathed point.
  - Fix: U58/U59 are cached by (w0, wa), so only dark-energy moves refit.
  - The metronome now runs at nice 19 and the running one was reniced, so fast turns come first.
  - Li7 marked checked.
- Loop tick 6 (20:43):
  - **Speed:** the lungs' w0/wa region map was refitting both rulers (U58 0.6 s, U59 2 s) at 625 points. The first post-restart turn took 2368 s (lungs 2192 s).
    - U58/U59 now read a stored (w0, wa) table (14 × 17, interpolated) on the knob box; points off the box are fitted directly.
    - Control: the interpolation must sit within 0.1σ of a direct fit off-grid. The first 14 × 9 grid gave 0.14σ, so it is refined to 0.25 steps in wa. The threshold was not changed.
  - **Bug:** at unphysical corners of the box (H² ≤ 0) E(z) crashed with a math domain error. Both post.py runs and the teeth failed that turn, and the verdicts were held. These corners now get a huge χ² instead.
  - **METRONOME (C185), mirror:** swing amplitudes 5.05 (in) → 1.51 (out) → 1.51 (in) → 1.51 (out). The first back-swing moves the inner rings, as Danny predicted; it then settles into a **steady tick that does not die out**. Four containers keep trading every swing: knob_MN3, knob_btau, W0 and dark_mismatch. These are two-home containers coupled across rings, and the clearest derivation targets. The one-host run crashed on the old code and reruns on the next slow pass.
- Loop tick 7 (20:50–21:05):
  - Ruler table bug: the cache key lacked the grid, so the 14×17 code loaded the old 14×9 file (KeyError). The key now includes the grid, and the stale file was dropped.
  - The fast track was paused while the table rebuilt (441 s): 14 × 17, off-grid error 0.09σ, which passes the 0.1σ control.
  - c_ruler_table was added to the controls. The fast track was restarted on the table (task b0de1d481).
- Loop tick 7b (21:05): **regression found by the engine and fixed.**
  - My C189 gap table was named gaps.py and overwrote the C134 gap register (gaps.build/deep), which gapmap.py imports. The 20:59 post.py runs on both candidates failed.
  - Restored the register from git (ac43523^); the table is now **gaptable.py**.
  - T2 flagged τ_reio as loose (it is hard-coded in boltz PL): context data is now excluded from the scanner's uncaught and hard-coded lists. The duplicate retired_registry key is merged into the existing registry_retired.
  - Teeth all PASS again.
  - The first fast turn on the ruler table: **lungs 57 s (was 2192 s), total 110 s**.
  - Gap table now (mirror): 26 walls; 1 uncontained (U29, theory); 34 open containers (mgD/B/zGM/zD included); 58 stale data.
- Loop tick 8 (21:05): **bug: new knobs never breathed.**
  - centre_of returned None for a knob with no history, so lungs silently dropped knob_mgD, knob_B, knob_zGM and knob_zD (their containers sat "open" with no window).
  - Fix: a new knob starts at config knob_start (its locked fit point: z = 4.1, z_D/z = 0.05), else at the middle of its box.
  - First windows (mirror):
    - knob_mgD ≥ 5.9e-17 eV (walled by U57:plasma)
    - knob_B 7.1e-16 to 1e-9 G (U61:IGMF)
    - **knob_zGM 4.1–10** (walled by U48 extra radiation and U60 axion DR)
    - **knob_zD ≤ 0.082** (U60 split)
  - The one-host metronome has not rerun yet (the slow stage reruns when its files change).
- Bug-fix pass (Danny 21:08 "run bug fixes"), found by running every bookkeeping step directly and reading its warnings:
  - (1) **darkmirror Saha start divided 0/0 and x/0 at large x.** It is now computed in logs, with both limits.
  - (2) **ξ was rounded to 3 decimals before the recombination solve**, so a small reheating split (knob_branch ≲ 1e-3) became ξ = 0 → division by zero. It is now 3 significant figures, with ξ ≥ 1e-6 guarded. The ionization table was rebuilt (control error 3e-4).
  - (3) **sound.py quad warnings at the unphysical (H² ≤ 0) corners** are silenced inside DM; χ² is huge there by the guard.
  - (4) **Semaphore leak on reload:** the pool is now closed, terminated, joined, dropped and garbage-collected before execv.
  - Earlier tonight (logged above): vocab races (×2), the gaps.py shadowing, U58/U59 refitting at 625 points, the ruler-table key, the H² ≤ 0 crash, zombie children, new knobs never breathing.
  - Controls all pass.

## C191 — fit them all (Danny 21:23: "go through the lenses and fit them all"; 2026-11-30)
fitall.py:
- Every open container is set at the centre of its window of record, all at once. Then the knobs holding each remaining wall breathe, with everything else held, until nothing moves.

| | rest | all centres | after breathing |
|---|---|---|---|
| mirror, not IN | 29 | 18 | **16** |
| one-host, not IN | 33 | 10 | **8** |

Closed jointly include: sound (U50), drift (U58), coupled ruler (U59), DESI dark energy (U62), growth, W0 explicit, dark plasma (U57:plasma via knob_mgD), and the axion DR and split (U60 at z ~ 7, z_D/z ~ 0.01).

**Two engine bugs found by fit-all, fixed:**
- (1) A knob whose start sat on an all-OUT plateau reported its whole box as its window and then went "quiet" forever. knob_zGM was stuck at 1.7, where U48/U60 are OUT. Now:
  - a knob that holds a wall still not IN cannot go quiet;
  - a whole-box history restarts at the locked fit point (knob_start z = 7).
- (2) fit-all first took stale lungs centres. The container windows are now the fits of record.

**The real walls left** (no knob closes them jointly):
- **both:**
  - radiative EWSB (U38, G44)
  - the tensor-ratio prediction (U39, EDGE)
  - leptogenesis (U41; knob_M1 EMPTY, G24)
  - down-type flavour (U42 down, U55 knob_down — the down knobs clash jointly)
  - neutrino CP (EDGE)
  - galaxy cores (U57; the dark_mismatch core window conflicts with the rest)
- **mirror only:**
  - the whole derived flavour set (U42 up/down/lepton masses, CKM, PMNS, ν split)
  - ν scale (U40)
  - matter asymmetry (U36, EDGE)
  - PS breaking during inflation (U29, theory)
  - the up-type knob (U55)
- **Reading:** the one-host fits the observed world much better once its knobs are set: 8 walls, almost all flavour and early-universe mechanisms. **Flavour (G48) and leptogenesis (G24) are where the field must be derived next**; nothing else stands between the knob-fitted field and the data.

## C192 — derive r from the LVS ladder (PREREG C192, lock ec10080; 2026-11-30)
- Hypothesis: the dark wall is untuned (Δ = 1) and sequestered at its own power p_D on the ladder, so r = m32 Vol^(−p_D)/v.
- Controls: p_D = 3/4 reproduces the field's r on both candidates.
- Each ladder value was spun at the C191 fit-all state.

| p_D | mirror r | m_pD | mirror U57 cores / cores_ions | one-host r | one-host cores / ions |
|---|---|---|---|---|---|
| 1/2 | 4.0e8 | 2.6e6 GeV | OUT / OUT | 7.1e8 | OUT / OUT |
| 3/4 (now) | 2.5e7 | 1.6e5 GeV | OUT / OUT | 4.9e7 | OUT / OUT |
| **1** | **1.55e6** | **10 TeV** | OUT / **EDGE** | 3.4e6 | OUT / OUT |
| 5/4 | 9.7e4 | 640 GeV | OUT / OUT | 2.3e5 | OUT / OUT |
| **3/2** | **6.0e3** | **40 GeV** | **IN** / OUT | 1.6e4 | OUT / OUT |
| 2 | 23 | 2.2 GeV | breaks clusters | 74 | breaks clusters |

**Verdict:**
- **Mirror EDGE.** p_D = 1 puts the ion-inclusive cores at EDGE (10 TeV dark proton). p_D = 3/2 puts the atoms-only cores IN, but there the leftover ions over-scatter (cores_ions OUT).
- **One-host OUT.** No ladder power works there.
- No other light changes with r on either candidate. **r settles only the dark-side walls (cores); it does not touch flavour, EWSB, leptogenesis or r_tensor.**
- One shared asymmetry (m_pD = 5.4 m_p) is not reached by any ladder value. Only p_D = 2 comes close (2.2 GeV), and that breaks the cluster bound.
- **Lead (reported, not scored):** at p_D = 3/2, a dark photon between ~2 MeV (above μv at dwarf speeds, screening the ion Coulomb) and ~20 MeV (below 1/a_0,D, keeping atoms) could make both core lights IN. This needs its own lock (its ΔN_eff and BBN costs come with it).
- Loop tick (21:27): M_W refreshed to the PDG 2026 world average, 80.3625 ± 0.0077 GeV (excludes CDF 2022, includes CMS 2024); was PDG 2024, 80.3692 ± 0.0133.

## C192b — trickle-down of the derived r (Danny 21:28: "sit in there and test it and see how it trickles down"; mirror, against p_D = 3/4)
Every number that moves when r comes from the ladder, from the Big Bang outward (exploratory read-out of the locked C192 settings):

| layer | p_D = 3/4 (now) | p_D = 1 | p_D = 3/2 |
|---|---|---|---|
| dark side's own weak decoupling | 7.3e6 GeV | 1.8e5 GeV | **109 GeV** (just below our electroweak) |
| dark quarks confine | 43 GeV | 16 GeV | **2.1 GeV** |
| dark n − p | 5.6e4 GeV | 3.5e3 GeV | 13 GeV |
| dark neutron fraction at freeze | 0.99 | 0.97 | 0.84 |
| dark neutron lifetime | 2e-6 s | 4e-5 s | **0.01 s** (all decay to dark protons) |
| dark proton | 164 TeV | 10 TeV | **40 GeV** |
| dark atoms try to form (our T) | 18 MeV | 1.1 MeV | **4.3 keV** (after our nuclei) |
| still ionized | 99% | 99% | **39%** |
| dark plasma frequency | 6e-17 eV | 9e-16 eV | 2.4e-13 eV |
| σ/m dwarfs: atoms / with ions | 1e-11 / 6e-5 | 6e-8 / **0.22** | **1.0** / 5e5 |
| σ/m clusters: atoms / with ions | 1e-13 / 5e-11 | 6e-10 / 2e-7 | 0.011 / 0.44 |
| light that flips | — | cores_ions → EDGE | cores → IN |

**Nothing on our side moves.** The flow stays on the dark side of the mirror: a derived r changes only the dark ladder and its products. The light count is otherwise identical.
- At p_D = 3/2 the dark sector becomes a near-copy of ours, shifted down: dark protons of 40 GeV, mostly atoms by today, and collisions of 1 cm²/g in dwarfs — **exactly what cores need**.
- What spoils it is the leftover 39% ionized fraction, whose long-range Coulomb force over-scatters (5e5 cm²/g).
- Only one thing has to change: something that screens the dark Coulomb force at dwarf speeds while keeping dark atoms bound, i.e. a ~2–20 MeV dark photon (the C192 lead). That is the next lock.

## C193 — the MeV dark-photon rescue, checked (PREREG C193; 2026-11-30)
Mirror at p_D = 3/2: r = 6009, m_eD = 3.07 GeV, m_pD = 39.7 GeV, α_D = 0.0078. The control passes: our hydrogen gives 13.6 eV and 1/a_0 = 3.73 keV.

| condition | needs |
|---|---|
| (A) screen the ions' Coulomb force at 30 km/s | m_γD ≥ 2.1 MeV |
| (B) dark atoms still bound (Yukawa) | m_γD < 26 MeV |
| (C) dark atoms can form by emitting a dark photon | m_γD < 87 keV |
| (D) lifetime at ε = 1e-9, m = 2 MeV | 0.14 s (decays before our BBN) |

**Verdict: OUT.**
- A and B overlap (2–26 MeV), but **A and C exclude each other**. A dark photon heavy enough to screen the ions is too heavy to be emitted when a dark atom forms, so the atoms that make the cores could not form by radiative recombination. The ionized fraction would then be larger, not smaller.
- The C192 lead fails on kinematics.
- To keep the p_D = 3/2 dark world, the leftover ions must be removed some other way:
  - more efficient dark recombination, for example a larger dark-photon bath (the C=1 bound already assumed the best case);
  - or a dark sector with fewer free charges, for example dark neutrons and dark nuclei binding them.
- Otherwise cores stay a dark-side wall.
- Loop tick (21:32): NuFIT 6.0 (dm3l, s2th13, s2th23) and DESI DR2 Σmν are still the latest found; marked checked.

## C194 — rolling dark energy through quantum-precision observables (PREREG C194, lock 41e6752; 2026-11-30)
On the wheel as **U63** (scalar_lens.py). The control passes.
- At the DESI-preferred dark energy (w0, wa) = (−0.75, −0.86) [DESY5] or (−0.84, −0.62) [Pantheon+], the field has rolled Δφ = 0.50 / 0.44 M_P since recombination, and is rolling now at φ̇ = 4–5e-11 M_P per year.
- **Dilaton/modulus-like coupling: OUT.**
  - Atomic clocks (α̇/α) need ζ < 6–8e-8.
  - MICROSCOPE needs ζ < 2.3e-6.
  - A string modulus couples at ζ ~ 1. So rolling dark energy cannot be a modulus that touches α or matter.
- **Axion-like coupling: IN.**
  - It produces no fifth force and no varying α. Its CMB twist is β = (cα/2π)Δφ/2.
  - The measured 0.277° needs c = 17–19, a natural string anomaly coefficient.
  - **This ties two walls: the DESI dark energy (U62) and the CMB birefringence (U36) are one axion rolling ~0.45 M_P with c ~ 18.**
- **Caveat:** both DESI fits cross w = −1 (phantom). A single canonical axion cannot, so this needs a second field or a dark-matter coupling. This is noted on the light (phantom = 1).

## C195 — the strings traced as a spiral: gold, silver, vortex (PREREG C195; 2026-11-30)
The control passes: a planted φ^7/φ^11 chain scores 1.0 and beats random chains.

Chain traced: M_P → M_s → m32 → M_soft → T_rh → v → Λ_QCD → m_e → T_rec → T0.
- **The field is a logarithmic spiral.** Every LVS step multiplies by the same pitch √Vol: 258 on the mirror, 213 on the one-host.
- **That pitch is not golden or silver.** On the mirror √Vol = φ^11.54 = δ_S^6.30; on the one-host φ^11.14 = δ_S^6.08.
- Steps on an integer power: gold 1/9 (mirror) and 0/9 (one-host); silver 1/9 and 2/9. Random chains reach 4/9 at p95, so there is **no pattern beyond chance**.
- Vortex: 0–1 hits on the doubling cycle, 0–1 on the 3-6-9 axis.
- Reading: the spiral is real, but its pitch is set by the compactification volume (from W0, g_s and the host's χ), not by φ or δ_S.
- A golden pitch would need Vol = φ^(2n): φ^22 = 3.96e4 or φ^24 = 1.04e5. The one-host sits at 4.5e4, 14% above φ^22.
- Whether the field's own W0/g_s window allows Vol = φ^22 exactly is the next, honest question: allowed, but not required.

## C196 — golden or silver volume inside the field's window? (PREREG C196; 2026-11-30) + data refresh complete
- Control: Vol(W0) reproduces the wired Vol.
- **One-host:** over its lungs W0 window [9.92, 14.8] at g_s = 0.1201 (pinned), Vol runs 4.47e4 → 6.66e4.
  - The golden volumes φ^22 = 3.96e4 and φ^24 = 1.04e5 lie outside; no silver volume (δ_S^12 = 3.92e4, δ_S^14 = 2.28e5) lies inside either.
  - Reaching φ^22 would need W0 = 8.8, below the window, which is walled by the board's own lenses.
- **Mirror:** Vol = 66527 is fixed by gauge unification and is not within 2% of any golden or silver power.
- **Verdict: NOT ALLOWED.** The field's spiral pitch cannot be golden or silver inside its fitted windows.
- **E18 data refresh complete:** stale = 0.
  - Constants (molecular, atomic, CODATA 2022) are marked as constants.
  - Limits still the best are marked checked.
  - Updated: M_W (PDG 2026), Δm²21 (JUNO), τ_n (UCNτ 2025).

## C197 — gold and silver in the measured angles of nature (PREREG C197; 2026-11-30)
- The control passes: planted angles score 9/9 and beat random families.
- Measured, in degrees: PMNS 33.44 ± 0.40, 48.5 ± 2.9, 8.52 ± 0.11; CKM 13.009 ± 0.047, 2.403 ± 0.024, 0.212 ± 0.005; θ_W 28.746 ± 0.003; δ_CP(PMNS) 95 ± 50 (mod 180); δ(CKM) 65.3 ± 1.3.
- **GOLD (pentagon family, 13 angles): 3/9 hits. Random families score 2.8 on average, with p95 4 → no pattern.**
  - Hits: PMNS θ23 vs 54° (−1.9σ), PMNS θ13 vs arctan φ⁻⁴ = 8.30° (+1.9σ), δ_CP vs 98.3° (0.07σ). The last one is meaningless because of its ±50° error.
- **SILVER (octagon family, 10 angles): 3/9 hits. Random families score 2.5 on average, with p95 4 → no pattern.**
  - Hits: PMNS θ23 vs 45° (1.2σ), δ_CP (meaningless), and **δ(CKM) = 65.26 ± 1.32° vs arccos(1/δ_S) = 65.53° (−0.2σ)**.
- **Named golden-mixing predictions against JUNO θ12:**
  - GR1 (tan θ12 = 1/φ): +4.3σ
  - GR2 (cos θ12 = φ/2): −6.4σ
  - silver tan θ12 = 1/δ_S: +27σ
  - **The classic golden-ratio neutrino mixing is now excluded.**
- **Reading:** across the angles nature has measured, gold and silver hit no more often than chance.
  - One sharp coincidence is worth watching: the quark CP phase sits at arccos(1/δ_S) = 65.53°, within 0.2σ. Among ~23 × 9 comparisons, one such hit is expected by chance.
  - **It is falsifiable:** LHCb and Belle II will shrink δ(CKM) to ~0.3–0.5°. If the phase stays at 65.5° as the error shrinks 3–4×, it becomes significant.
  - **Logged as a watch prediction: γ_CKM = 65.53°.**

## C198 — gap drive: the "down-type flavour clash" was the plateau bug, not physics (2026-11-30)
- C191 reported U55:knob_down OUT jointly, as if the down knobs clashed. In fact knob_eps_down had a whole-box window: its old centre sat where q_down kept the light OUT, so eps_down moved nothing.
- Fix: the flavour ratios start at their measured values, knob_start eps_{up,down,lepton} = y_2/y_3 from the registry. A centre is reset whenever its old window misses the locked point.
- Re-breathed: eps_down 0.0162–0.0217 and q_down 0.636–0.664 (one-host) / 0.614–0.640 (mirror), walled by U55:knob_down on both sides. **The down sector is containable; it is not a wall.**
- b/τ (knob_btau) touches no light here, so it stays whole-box.
- C198 fit-all after the flavour fix:
  - mirror 31 → **14** not IN; U42 up/down masses and U55 up/down now close jointly.
  - one-host 35 → **7**.
  - C194 D1: the dilaton/axion lights were double-counting alternatives; the board now scores the better identity.
  - Remaining walls on the one-host: radiative EWSB (G44), r_tensor (EDGE), leptogenesis (G24), ν CP (EDGE), cores (U57).

## C199 — referee report on C179–C196, and fixes (independent agent, 2026-11-30)
What checked out:
- All 13 lock hashes match, and every lock precedes its result.
- All controls PASS.
- C180/D1, C183, C184, C186, C194, C195 and C196 reproduce. The Cline, Kaplan, Coulomb, LVS-DR, Caprini and Γ = H formulas are correct.

**CONFIRMED problems, all fixed (corrections, not silent edits):**
- **R1 — the dark proton was uuu, not uud** (darkmirror._dilations). Fixed: (2m_u + m_d)·r.
  - Every dark-proton mass in C180–C193 was ~1.38× too low (p_D = 3/2: 40 → 55 GeV).
  - The dark R goes 12.9 → 17.8. C180 caveat (1) **reverses**: R ≥ 15.42, so dark molecules can form (dissipative) and the Cline fit sits past the R = 15.5 zero.
  - The C180 window barely moves (re-run queued).
- **R2 — C194 overstated.**
  - 70–76% of Δφ comes from the phantom era. The non-phantom roll is 0.15/0.11 M_P, which needs c ≈ 56/78 (still in range, but the claim rests on a two-field model). The axion light is now EDGE while the roll is phantom.
  - **Bug:** at rest (w = −1) both U63 lights were OUT. A cosmological constant has nothing to test, so they are now IN.
- **R3 — C193 condition A used the Born rule in the classical regime** (α_D/v ≈ 78). U57 now uses the Tulin–Yu–Zurek classical/Born forms (yukawa_sigma_m; its control ratio to Coulomb is 1.5).
  - At 2 MeV the ions still give ~30 cm²/g (×X²). **C193 stays OUT, now for the right reason:** the screening is too weak. The Born piece is approximate in the resonant regime (flagged).
- **R4 — U59 used a hard-coded ΔN_eff ≤ 0.3.** It now uses the registry allowance (0.086). C184 D1 is filed. U59's "closed jointly" in C191 is withdrawn pending the re-fit.
- **R5 — C193/C196 code was not committed.** repro_c193_c196.py is now committed. The bulk E18 "checked" tags made without a fresh search are re-labelled "(from knowledge, not re-searched)" (69 entries).
- **R6 — fit-all kept a worse round.** A non-improving round is now undone.
- **R7 — auto._par swallowed failures.** They are now reported in the turn log.
- **R8 — lungs' quiet check failed silently.** On error nothing goes quiet.
- **R9 — moduli_last could never be OUT.** Now OUT if the modulus decays before the inflaton reheating.

**PLAUSIBLE concerns, recorded:**
- C186: the 7.3e6 GeV figure is dark-neutrino freeze-out inside the dark sector, not visible–dark decoupling. The split stays fixed by the τ_b decay only because the portals (ε ≤ 1e-9, λ_HD) never thermalize the two sectors. That needs its own check.
- C196: the result rests on the pinned g_s (0.12007), walled by U39, itself a not-IN wall. Raising g_s by 1.1% at W0 = 9.92 reaches Vol = φ²². So the verdict is "**not allowed at the pinned g_s**", not a general no.
- C184: ΔN_eff is fitted with ω_m and ω_b fixed and θ* only, so H0 = 69.5 is optimistic.
- C195: only the M_P → M_s step equals √Vol by construction; the other steps are φ^12.3, φ^17.3, φ^12.0.
- senses.gw rests on assumed β/H and α.
- The Saha start is not the exact ODE fixed point. The ionization control band is wide. c_sidm (a) is partly circular.
- gaptable's "unread" test is loose (any quoted key counts).
- C179 quoted 5e-14 cm²/g at the derived r; the code gives 1.8e-12 at the field's actual r (2.49e7).
- C193/C195/C196 were locked only 14–20 s before their results.
- **C199 addendum: refit all** (after the referee fixes; Danny 21:58 "refit all"). Ruler table rebuilt, control 0.09σ.
  - C180 atoms window with the uud dark proton: **2.78e3–7.32e3** (was 2.9e3–7.3e3); dark R = **17.8**.
  - fit-all, not IN:

| | rest | all centres | after breathing |
|---|---|---|---|
| mirror | 32 | 20 | **16** |
| one-host | 36 | 10 | **8** |

  - **One-host walls (8):** U38 radiative EWSB (EDGE), U39 r_tensor (EDGE), U41 leptogenesis (OUT, M1 empty), U42 ν CP (EDGE), U57 cores and cores_ions (OUT), U63 axion dark energy (EDGE: phantom roll, C199 R2).
  - **Mirror adds:** U29 (theory), U36 matter asymmetry, U40 ν scale, U42 CKM/PMNS/ν split (flavour derivation), and **U60 moduli_last OUT** (new after R9).
  - On the mirror, the modulus decays before the inflaton reheating once z > 10.6 (one-host z > 19.9). So the C186 split argument holds only for **4.1 ≤ z ≤ 10.6** on the mirror. The fitted point fell outside that range; the knob_zGM box needs an upper wall from U60 (next tick).
  - Changes from the last count: +2 on the mirror and +1 on the one-host. They come from the honest fixes (U63 phantom EDGE, U60 can fail, U59 tighter allowance), not new physics failures.
- Loop tick (22:19): U60 moduli_last is IN at the fitted knobs with the base master dials (T_d 7.9e6 < T_rh 1.86e7 at z = 6.4), so its OUT in the refit comes from the fitted master dials (W0/g_s/p move m32, Vol, T_rh). fit-all now saves the full state so this can be traced next tick.
- **C199 addendum: C192 re-run** with the uud dark proton and the TYZ Yukawa scattering (at the refit state).
  - **Mirror:** p_D = 1 is now OUT. Its EDGE in C192 came from the old Coulomb log and the uuu proton. **p_D = 3/2 keeps cores IN** (atoms) with a **55 GeV** dark proton (was 40 GeV); cores_ions stay OUT.
  - **One-host:** **p_D = 5/4 gives cores_ions EDGE** (r = 2.3e5, m_pD = 2.1 TeV). It was OUT before.
  - The C192 verdict stays EDGE overall, but the EDGE moved from the mirror at p_D = 1 to the one-host at p_D = 5/4. r still moves only the dark-side lights.
- **C199 addendum: C193/C196 reproduced from committed code** (repro_c193_c196.py; uud proton; TYZ scattering).
  - C193: r = 6009, m_pD = 54.7 GeV, R = 17.8. The screening scale is now 2.9 MeV; bound atoms need < 27 MeV; radiative recombination needs < 89 keV.
  - With a 2 MeV dark photon the ions still give **32 cm²/g** at 30 km/s, ×X², so too much. **C193 stays OUT** (screening too weak, and A vs C kinematics).
  - C196: Vol 4.47e4–6.66e4 over W0 9.92–14.8 at g_s = 0.1201 (pinned). Unchanged.
- **C199 addendum: duplicate-scanner control fixed.**
  - The dupes control (xi_D ← knob_branch) failed on both candidates after C186 D1. With z = 1 the axion radiation keeps U48 OUT, so varying xi_D moved no light.
  - dupes.py now holds knob_zGM at its fit in every test. The control PASSES on both.
  - The flagged pair (r, knob_cpAD) is gone, so it was an artefact of the same saturation, not a real override.
- **C199 addendum: U60 traced.** In the full-state mirror refit (fit-all now saves the master dials):
  - z = 6.4, W0 10.03 → 10.52, sequestering p 0.75 → 1.11, T_rh unchanged.
  - T_d = 1.13e7 < T_rh = 1.86e7, so **U60:moduli_last is IN**.
  - The earlier OUT came from a different fitted state (fit-all had not saved its master dials). With the "keep the better round" fix (R6) the fit stays inside the window. **Mirror refit: 15 not IN** (was 16); U60 is closed.
  - The z window 4.1–10.6 stays the real constraint.

## C200 — whole-box audit finds an engine bug: inner rings breathed with the outer knobs switched off (2026-11-30, overnight loop)
- **Audit.** Containers whose window was the whole knob box while holding a not-IN wall:
  - mirror: cpAD, eps_up, ckm12, pmns12, W0flux, EWSB (15 whole-box in all);
  - one-host: W0flux, EWSB.
- **Cause.** lungs breathes ring by ring outward and holds only the rings already breathed. A paired knob in a LATER ring (eps_up in R3, its partner q_up in R4) therefore read as "off" (0). With q off, U55 sits at EDGE whatever eps does, so eps_up saw a flat box. Scoring directly shows a sharp wall (eps_up = 0.0037 → IN, 0.01 → OUT).
- **Fix.** While a ring breathes, every outer container sits at its last centre (outer + held). Test: eps_up now finds 0.00318–0.00427, walled by U55:knob_up on both sides.
- The whole-box windows were artefacts of this, not physics. The next fast turns re-breathe them.
- fit-all was not affected: it holds every container at once. The C191/C198/C199 counts stand.
- **C200 addendum.** After the outer-ring fix, eps_up got its real window on both candidates (0.00318–0.00427). The one-host's ckm/pmns/cpAD windows are real, and its whole-box list shrank to nuCP, W0flux, NO3, EWSB.
- The mirror's ckm/pmns/cpAD/MN stay whole-box. These are knobs breathed in the SAME ring, whose shared lens (U42 CKM/PMNS) only lights when all of them are near data, so each sees a flat box while the others sit at box-middles (a joint plateau).
- Fix: knob_start for every flavour angle comes from the registry (ckm θ12/θ23/θ13/δ, pmns sin²θ12/θ13/θ23), plus cpAD 0.9. A whole-box history restarts at the data.
- M_N2/M_N3 are left for now: they are candidate-specific.
- **C185 metronome re-run after the C200 fix.**
  - **Mirror now SETTLES:** swing amplitude 5.46 → 1.49 → 0.026, with nothing moving on swing 3.
  - **One-host** is small and dying out: 0.68 → 0.75 → 0.19 → 0.12.
  - **Correction to C185/tick 6:** the mirror's "steady tick that does not die out" (MN3, btau, W0, dark_mismatch trading) was largely caused by the inner-ring/outer-off bug. With outer rings held at their centres, the back-swing still moves the inner rings (swing 1: 8 containers), and then the stack settles into one consistent set.

## C201 — the dark-ion budget for cores (PREREG C201; 2026-11-30, overnight loop)
- Mirror, p_D = 3/2 (uud): r = 6009, m_pD = 54.7 GeV. Control passes (our hydrogen X = 4.0e-5).
- **Leftover ions X = 0.47.** The ion Coulomb σ/m at 30 km/s is 1.2e6 cm²/g, so cores need X ≤ 9.0e-4. **The ions must fall 519×.**
- X_freeze is proportional to H/(n⟨σv⟩). The rate would have to rise 519×:
  - α_D would have to be ~23× larger. It is fixed by the copy at 1.08 α.
  - m_H,D is fixed by r.
  - C = 1 is already the most efficient recombination.
- **Verdict: WALL.** No field input moves that far. The p_D = 3/2 dark atoms give exactly the right core collisions (1 cm²/g), but the minimal mirror cannot neutralize itself enough.
- What would: a non-minimal dark sector, for example an extra light dark charged species that soaks up the charge, or a dark force with a larger coupling. That is outside the copy, so **U57 cores is recorded as a structural wall of the exact mirror**.

## C202 — U38 "radiative EWSB" was a TeV-SUSY test applied to high-scale soft masses (C107 D1; 2026-11-30, overnight loop)
- The light asked m_Hu² to cross zero below 10 TeV. Both candidates have soft masses of 6e9–1.2e10 GeV (fixed since C109). There, electroweak breaking is a fine-tuning of the Higgs mass matrix at M_soft (det ≈ 0 through Bμ), not a TeV crossing, and Bμ is not derived.
- So the light is no test at these scales. It now scores only for m_stop ≤ 1e5 GeV.
- **Reported instead:**
  - Q_cross/M_soft = 0.18 on the mirror and 0.12 on the one-host: m_Hu² runs negative about one decade below the soft scale, so the radiative push is there.
  - The hierarchy tuning v/M_soft ~ 1e-8 is the known price of high-scale SUSY (U13).
- **G44 stays open as "derive Bμ".** U38 leaves the wall list as a mis-posed test, not as a closure.
- Honesty note: the change rests on the soft scale, which was known before this light was read. The crossing numbers were looked at while making the decision, and the criterion was not tuned to them.

## C203 — leptogenesis vs Affleck–Dine: one observable, one vote (C112/C162 D1; 2026-11-30, overnight loop)
- U41 tests **thermal** leptogenesis. It needs 1e9 ≤ M1 < T_rh, but T_rh = 1.9e7 (mirror) / 6.3e8 (one-host) GeV. knob_M1's EMPTY window is a real, recorded fact: thermal leptogenesis cannot run on this field.
- The field's own asymmetry mechanism is **Affleck–Dine along L·H_u** (C155/C156, U36:matter_asymmetry). It is **IN on the one-host** and EDGE on the mirror.
- The board now lets alternative mechanisms for one observable share one vote, keeping the best (wheel_config 'alternatives', scanner.dedupe). The other stays reported. This also applies to the two U63 dark-energy lights.
- **Result:** the baryon asymmetry is explained on the one-host (by AD) and EDGE on the mirror. G24 narrows to "the AD CP phase on the mirror".
- One-host rescore at the saved fit state, not IN: ν CP, U55 up, U56 α(M_Z), U57 cores ×2, U63 axion. The U55/U56 entries suggest the saved state is older than tonight's code; a fresh fit-all is due.
- **C203 addendum: fresh fit-all** with tonight's code (C199–C203: uud proton, TYZ, registry allowance, outer rings, flavour starts, high-scale EWSB, alternatives).

| | rest | all centres | after breathing |
|---|---|---|---|
| mirror, not IN | 29 | **12** | 12 |
| one-host, not IN | 33 | **5** | 5 |

  - **One-host walls (5):** U39 r_tensor (EDGE), U42 ν CP (EDGE), U57 cores and cores_ions (OUT; C201 structural), U63 axion dark energy (EDGE; phantom roll).
  - **No knob-fixable wall is left on the one-host.** What remains is the inflation tensor ratio, the ν CP phase, cores (needs a non-minimal dark sector), and the phantom crossing (needs a second field or a coupling).
  - **Mirror adds:** U29 (theory), U36 asymmetry (AD phase), U40 ν scale, and the derived flavour set (U42 CKM/PMNS/ν split, G48).

## C204 — referee 2 (C197–C203) fixes

Second independent referee read C197–C203. CONFIRMED items fixed:
- **R1 hard-coded allowance.** darkmirror/breaks used ΔN_eff ≤ 0.3. They now read the registry (N_eff + 2σ − 3.044 = 0.086), the same allowance sound.py uses.
- **R2/R3 C201 numbers.** The ion-budget script is now committed (`c201_ion_budget.py`). Corrected numbers on the mirror (r = 6009):
  - At the registry allowance: X = 0.47, F = X/X_max = 519 (C201 as logged).
  - At the fitted split (knob_branch 6.3e-5 → ξ = 0.107): X = 0.15, F = **169**. U57 now uses the fitted ξ (xi_D input).
  - α_D scan with the solver: ×2 → F 86, ×5 → F 6, ×10 → F 0.77. The threshold is **≈ ×9**, not ×23 as C201 said.
  - The cores wall stands: it is structural at the theory's α_D.
- **R4 C202 stale numbers.** The m_stop that crosses the U38 test depends on the state (1.2e9–1.6e9 GeV across fits); the mirror Q/M is 5.7e-5. U38 is still a TeV test.
- **R5** (the half-done R7 from referee 1): the _par errors now reach the AUTO log and the commit message ('FAILED' lines).
- **R6 cpAD.** 0.9 was a prior, not data. It is removed from knob_start. The C200 addendum's "cpAD fitted" and C203's "AD explains the asymmetry" should read: **AD is feasible with a free O(1) CP phase**; the phase is not predicted.
- **R7 U63 double count.** U63 has two lights and was counted as two independent walls in C198–C200. Each not-IN count in those entries is one too high (the 'alternatives' rule from C203 already fixes this going forward).

PLAUSIBLE items, noted rather than changed:
- The Davidson–Ibarra bound is marginal on the one-host (M1 6.3e8 vs 4e8–2e9). Resonant or non-thermal leptogenesis evades it; AD is the carrier anyway.
- C194 D1 is a prediction (axion c 17–19; non-phantom needs 56–78), not a fit.
- The U42 knob IN at the data starts is a fit, not a prediction.
- C196 numbers drift with the state (W0 10.76–14.14 across fits). Treat them as ranges.
- There is no check yet that the alternatives names exist. To do: a teeth check.
- **C204 follow-up.**
  - The control c_dark_ions FAILED after the allowance change (table error 0.37): the stored X_e table key held the source code but not the allowance, so a table built at 0.3 was reused. The key now includes the allowance value and _xtab's own source. The rebuilt table passes (error 3e-4).
  - Tooth T4 now also checks that every 'alternatives' name is a real lens (it passes on the mirror).

## C205 — portal check (lock PREREG_C205 + D1): the portals stay cold after the last reheating

New unit **U64** (`portal.py`, lane 3 reheating/moduli). If either portal (photon lace ε, Higgs lace λ_HD) reaches equilibrium after the volume modulus decays (T_d), it erases the visible/dark split (ξ → 1, ΔN_eff → 7.4). Each test is the max over T < T_d of Γ/H.

- **Controls.** Kinetic ε_max at the exact mirror is 5.9e-9; literature Γ<H estimate is 5e-9 (0810.1317). The window was too tight as locked (D1). The singlet Higgs-portal threshold is λ 2.7e-7, inside 1e-8–1e-6. The control count is now 24/24.

| | mirror (r 6009, T_d 7.9e6 GeV) | one-host (r 1.58e4, T_d 1.9e7 GeV) |
|---|---|---|
| kinetic Γ/H at ε 1e-12 | 5e-12 (ε_max 4.6e-7) | 2e-12 (ε_max 7.4e-7) |
| Higgs contact Γ/H at fitted λ 3.2e-6 | 0.021 (λ_max 2.2e-5) | 0.008 (λ_max 3.6e-5) |
| Higgs mixing (θ 2e-9 / 8e-10) | 2e-14 | 5e-16 |
| lights | IN / IN | IN / IN |

**Verdict.** Both portals are IN on both candidates.
- The tightest test is the Higgs contact at T ≈ m_hD: the fitted λ_HD is 7× (mirror) and 11× (one-host) below the coupling that would thermalize. That is about one decade of margin, so it is a real constraint on the fit: λ_HD ≲ 2e-5. It is not a free dial.
- The heavy dark electron (3 GeV) pushes the photon-lace limit up to ~5e-7, so ε is unconstrained here at 1e-12.
- Gap closed: the C186 split survives the portals.

Rates are order of magnitude (declared ×10 in Γ). Source: Berezhiani & Lepidi, arXiv:0810.1317.
- **C205 fix.** Tooth T6 caught non-finite λ_max outputs when a coupling breathes to 0. The limits are now computed at unit coupling, so they are finite and do not depend on the current value; a 1e30 sentinel means no open channel. The verdicts are unchanged.

## C206 — U39 tensor ratio vs the LVS barrier (lock PREREG_C206): one-host OUT, mirror EDGE

New light: U39 `light_lvs_barrier`. In LVS the volume modulus is held by a barrier V ~ m32^3 M_P, so inflation must keep H_inf ≲ m32^{3/2}/M_P^{1/2}. That bound is stronger than the KKLT H ≲ m32 that U39 already tested (Conlon, Kallosh, Linde & Quevedo, arXiv:0806.0809). Bug found on the way: inside u39 a local `m32 = H` shadowed the new m32 input, which made the first barrier read 2.6e8 instead of 8.2e10. Fixed by renaming the local.

| | H_inf | H_barrier | q = H/H_b | light | r now | r_max (barrier) |
|---|---|---|---|---|---|---|
| mirror (rest, W0 10) | 5.47e11 | 8.19e10 | 6.7 | EDGE | 4.9e-6 (fitted thread) | 1.1e-7 (IN), 1.1e-5 (EDGE ceiling) |
| one-host (rest, W0 10) | 5.74e12 | 1.46e11 | 39 | **OUT** | 5.37e-4 (SERAPIS, derived) | 3.5e-7 |

At the fitted W0 7.8, the mirror's q rises to ~9.7, just inside EDGE.

**Reading.**
- **One-host.** Its own derived inflaton (SERAPIS plateau, r 5.4e-4) puts 39× more Hubble rate on the volume than the LVS barrier can hold. The volume would run away during inflation. This is a new structural wall (G49): keeping SERAPIS needs a different stabilisation during inflation (KL-type racetrack, not on the board), or a lower-scale inflaton.
- **Mirror.** Its r is a fitted thread, not derived. The barrier wants r ≲ 1e-7, which points to a low-scale modulus inflaton. Kähler-moduli (blow-up) inflation gives r ~ 1e-10 (literature, from knowledge). That needs one more blow-up cycle on the host; to check: does adf9c88ce30c:x1 have a spare del Pezzo?
- **LiteBIRD (σ(r) ~ 1e-3).** It sees neither candidate if the barrier holds. A detection of r ≳ 3e-3 would rule out both as built. That is the observational test.
- **Correction.** C148's prediction "r separates the candidates (5.4e-4 vs ≤ 4.9e-6)" is superseded. The one-host's 5.4e-4 fails its own volume stability.

Controls: 25/25 PASS.

## C207 — the mirror host has room for a blow-up inflaton (lock PREREG_C207)

Housekeeping first: the 00:13 turn's T5 failure (gate cards out of step for the new U39 light) was cleared by regenerating gates_<cand>.json for both candidates.

The host adf9c88ce30c:x1 has 14 toric divisors. Topological del Pezzos, besides D5 (P², the quiver) and D6 (dP8, LVS): a P² image pair (10, 0/1) and a dP1 image pair (11, 0/1). Neither pair's images intersect each other.

Joint shrinkability, max Vol/τ^{3/2} with all listed cycles small at once (fold_board.maxratio, threshold 1e3 as in C110):

| cycles small together | ratio | |
|---|---|---|
| D5 + D6 (control) | 6.3e13 | shrinkable (PASS) |
| + P² pair | 5.7e13 | shrinkable |
| + dP1 pair | 8.5e9 | shrinkable |
| + both pairs | 1.7e8 | shrinkable |

**Reading.** The geometry has room for Kähler-moduli (blow-up) inflation on the mirror. The P² image pair can shrink with the quiver and LVS cycles at essentially no cost in volume. So C206's mirror EDGE has a geometric way out: a blow-up inflaton with r ~ 1e-10, far below the barrier ceiling of 1e-7.

**Not derived.**
- Whether the instanton on an orientifold image pair gives the blow-up inflation potential (the caveat locked in the prereg).
- The inflaton's n_s and the COBE normalisation at Vol 6.65e4. That is the next derivation (G50).

Until those are derived, the mirror's r stays a fitted thread.

## C208 — blow-up inflation on the mirror (lock PREREG_C208 + D1): the spectrum is right, the amplitude is 2000× too big

`blowup.py` implements the Conlon–Quevedo potential (hep-th/0509012) with the host's χ_eff 72, g_s 0.12, the P² pair from C207 (λ 0.157), a = 2π.
- **Control (D1).** n_s = 1 − 2/N reproduced to 1.5% (the locked 1% was too tight for a leading-order formula).
- **Engine note.** The fast track's quiet spell since 00:13 is idle by design: it turns on code or data changes. It is not hung.

At the mirror's own volume (Vol 6.65e4, set by unification) and W0 7.8–10:

| quantity | result | needed | light |
|---|---|---|---|
| A_s (A 0.01–100, N* 45–60) | 2.4e-6 – 8.2e-6 | 2.1e-9 | **OUT** (×1100–3900) |
| n_s (N* 55) | 0.964 | 0.9649 ± 0.0042 | IN |
| r | 4–9e-11 | < 1.1e-7 (C206) | IN |

- **Why it fails.** The inflaton's dependence on A is only logarithmic, so the prefactor can't fix it. A_s scales as W0²: COBE would need W0 ≈ 0.2 (the fit holds 7.8–10), or Vol ≈ 3.9e6 at A = 1, W0 10 (unification fixes 6.65e4).
- **Verdict (G50).** Blow-up inflation gives the mirror the right tilt and a tiny r, but too much power by three orders of magnitude at the volume unification fixes.
- **The mirror's inflation is now a three-way squeeze:**
  - a high-scale inflaton breaks the LVS barrier (C206);
  - the geometrically available low-scale one overshoots COBE;
  - unless W0 ≲ 0.2, which conflicts with the N_eff and neutrino walls that pin W0.
- **Wall.** G50, mirror inflation, is a structural wall. Its exits: a different inflaton sector, e.g. fibre inflation, which needs a K3 fibration on the host (not checked); or the inflaton energy shared by several cycles (a lower effective W0).

## C209 — no fibre for fibre inflation on the mirror host (geometric read, no prediction)

Test: Oguiso's criterion. A K3 or T4 fibration needs a nef divisor D with D·D = 0 as a class, with c2·D = 24 for K3 or 0 for T4. I searched the ring cache of adf9c88ce30c:x1 over integer Kähler classes D = j·G, |j_i| ≤ 3 (7^9 ≈ 4e7 classes), keeping those that are nef (CURVE_ROWS·j ≥ 0) and nonzero.
- **Result: no nef class with D² = 0.** The only toric combination with D² = 0, D0 + 2 D1 (c2·D = 0), is not in the orientifold-even Kähler lattice: it is not reachable as j·G.
- **Reading.** No fibre was found in the search window. This is not a proof: larger coefficients were not searched. On present evidence fibre inflation is not available, so G50's first exit is closed.
- **What remains for G50:** an inflaton outside the Kähler moduli (an open-string or D3 inflaton, not on the board), or a different volume, which would mean a different unification scale.
- **Housekeeping.** The 00:37 turn had all teeth passing. The monitor was re-armed.

## C210 — the one-host's geometry can host the hypercharge cycle, but the test does not discriminate (lock PREREG_C210)

Script: `c210_hypercharge_cycle.py`. Host a723d5aa1c7b:x2: 4400 Kähler-cone points, each rescaled to Vol 4.52e4.
- **Control PASS.** Max Vol/τ_dP3^{3/2} = 2.5e12; C121 found 1.3e13.
- **Needed size.** τ_need = [79, 89] · 0.25/c². Fourteen of the eighteen toric divisors can sit at that size for c = 1/2, and most for every allowed c. For example, (10, −1) and (11, −1) are effective with τ ranging from ~1 to 2e4. The swapped dP1 pair (16, 0/1) can sit at 84/c²·0.25 for c ≥ 1/3.
- **Verdict: AVAILABLE, but not discriminating.** The geometry does not forbid a D7 U(1) on a cycle of the needed size, and nearly any divisor qualifies. So the hypercharge wall (G33) is not a geometric obstruction. It is a stabilisation question: what fixes τ_Y ≈ 84 (c = 1/2)?
- **What would close G33.** A D-term or loop potential that fixes the chosen divisor at τ_Y = 84 given Vol and τ_s. The D-term from the D7's own flux sets τ_Y relative to the cycles the flux couples to. That is a derivation, not a fit: it needs the D7 flux choice and its FI term.
- **Board.** U56/U53 stay OUT without the knob. G33 is narrowed: "is there a cycle?" is answered yes; "what holds it at 84?" is open.

## C211 — the AD CP phase (lock PREREG_C211): generic on the one-host, a 1-in-5 draw on the mirror (G24)

`adgen.ad` on each rest field. Both pass validity V1–V4.

| | T_rh | δ_needed | P (random phase suffices) | P if the yield is 5× lower | light |
|---|---|---|---|---|---|
| one-host | 6.3e8 GeV | 0.039 | 97.5% | 88% | **IN** |
| mirror | 1.9e7 GeV | 0.956 | 19% | 0% (needs δ > 1) | **EDGE** |

- **Why the mirror is tight.** The AD yield scales with T_rh, and the mirror reheats 33× colder (its T_rh is set by the inflaton decay, D1637). So it needs |sin δ| ≥ 0.96, a phase within ±17° of 90°. A random phase gets there one time in five.
- **The ×5 yield uncertainty decides it.** If the yield normalisation sits at its low end, the mirror cannot make the asymmetry at all.
- **What would sharpen it.** A real AD yield computation for the mirror's flat direction: thermal effects, Q-balls, the exact oscillation onset. The ×5 band would shrink to a factor of order 1.
- **What closes G24.** A higher T_rh, which ties back to the inflation wall G50. The two mirror walls are linked: a different inflaton would move both.
- **Summary.** On the one-host the phase is generic, so G24 is closed there. On the mirror G24 stays EDGE and is now linked to G50.

## C212 — the flavour powers are not simple LVS fractions (lock PREREG_C212; G48 pattern check)

Script: `c212_flavour_powers.py`. Here q = −ln(y1/y3)/ln Vol, from the registry Yukawas at each candidate's own volume.

| sector | one-host q (Vol 4.52e4) | mirror q (Vol 6.65e4) | nearest p/d (d ≤ 4) | light (one-host / mirror) |
|---|---|---|---|---|
| up (u/t) | 1.104 | 1.065 | 1 | OUT / OUT |
| down (d/b) | 0.650 | 0.627 | 2/3 | EDGE / EDGE |
| lepton (e/τ) | 0.763 | 0.737 | 3/4 | IN / IN (just) |

**Chance baseline.** A random q in [0.5, 1.5] lands IN-close to one of the seven simple fractions 17% of the time. One IN of three happens by chance 42–43% of the time. **No pattern.**

C161's hints ("q_up ≈ Vol⁻¹, q_down ≈ 1/τ_b") are retired as numerology. The lepton 3/4 is what chance gives. G48 stays a derivation wall: the lightest generation needs a real mechanism (instanton or radiative, with computed coefficients), not a power law guessed from the fit.

## C213 — referee 3 on C204–C212: fixes and corrections

An independent referee (agent, sonnet) checked C204–C212. Lock order and hashes verified for every prereg.

**Correction that changes verdicts (C211 D1).**
- The AD yield used T_rh, but the volume modulus decays last and its entropy sets the yield. The input is now T_R = min(T_rh, T_d). field.py computes T_d with moduli_dr at the field's z and passes it to adgen.
- New δ_needed: one-host 5.3 (rest) / 1.3 (fitted z); mirror 9.2 / 2.3. All are > 1: **Affleck–Dine cannot make the baryon asymmetry on either candidate.** The board's U36 light shows EDGE because its C102 rule never goes OUT; by C211's rule it is OUT.
- Thermal leptogenesis was already dead (C203). So **the baryon asymmetry has no working mechanism on either candidate (G24 reopened, now on both)**.
- Exits: a higher T_d (larger z, but z is capped by the axion dark radiation in C186), or an asymmetry made after T_d, e.g. from the modulus decay itself.
- This retracts C203's "explained on the one-host" and C211's "one-host IN".

**Number and wording fixes.**
- **C204.** At the registry allowance (0.086) the ion budget is X = 0.39, F = **433**, not 0.47 / 519. Those were read from the stale 0.3-allowance table before the key fix. The other C204 figures reproduce (F 169 at the fitted ξ; α_D threshold ≈ ×9.4).
- **C208.** Downgraded from "structural wall" to **EDGE–OUT, convention cross-check pending**. Conlon–Quevedo write the potential in string-frame volume with prefactor g_s⁴/8π, and quote COBE at 1e5 ≲ Vol ≲ 1e7 l_s⁶, with l_s = 2π√α'. The engine uses Einstein-frame Vol with g_s/8π, the same convention as its m32. The ×1100–3900 is within the engine's convention; a convention-consistent mapping is needed before calling G50 structural. Also, H_inf at the blow-up point is 7.8e10–1.0e11 GeV against H_b 8.2e10, so q ≈ 1: marginal on the C206 barrier, not clearly IN.
- **C209.** The heading should read "no fibre found within |j| ≤ 3". Not a proof.
- **C210.** The sampler includes points outside the true Kähler cone: several toric divisors show negative τ. The prereg's exclusions (the dP3 points, (9,−1)) were not applied in the script. Counting only divisors whose sampled range is all-positive (6, 8, 10–12, 14, 16), the verdict AVAILABLE stands. It is still non-discriminating.
- **C205.** The 7×/11× margin is in λ; in Γ/H the margin to the IN threshold is 5×. The D1 window change was committed together with the results, so it was disclosed but not separately time-stamped. Below 10 GeV g* is floored at 61.75 (true ~3.4 at MeV), which would make ε_max ~2× lower; still inside the window, and irrelevant at ε = 1e-12.
- **C212.** The q values use Yukawas at M_Z; a volume-scale power law should use high-scale Yukawas. RG running shifts the deviations by up to ~0.6 in ln units, so the lepton IN (0.143/0.146 vs 0.15) is fragile. "No pattern" stands.

**Referee verdicts after the fixes.**
- Stand: C205, C206, C207, C212.
- Fixed here: C204 (numbers), C209 (wording), C210 (caveat).
- Changed: C211 (both OUT).
- Downgraded: C208 (convention pending).
- **C213 fix 2.** The duplicate check flagged knob_cpAD and knob_zD as one knob on the one-host: both moved U36 through the AD T_d. The dark channel's share of the modulus width is a 0.67% effect, so the AD T_d now uses z alone, the same as the dN_axion thread.

## C213 addendum — fresh fit-all with tonight's code (U39 barrier, U64 portals, AD at T_d)

| | rest | all centres | after breathing |
|---|---|---|---|
| mirror, not IN | 31 | **12** | 12 |
| one-host, not IN | 35 | **7** | 7 |

**One-host walls (7).**
- U39 lvs_barrier OUT (G49)
- U39 r_prediction EDGE
- U36 matter_asymmetry (by C211 D1 rule: OUT; G24)
- U42 ν_CP EDGE
- U57 cores and cores_ions OUT (C201 structural)
- U63 axion dark energy EDGE (phantom roll)

**Mirror walls (12).**
- U29 breaking_during_inflation EDGE
- U36 matter_asymmetry (G24)
- U39 lvs_barrier EDGE and r_prediction EDGE (G50)
- U40 ν_inverse EDGE and ν_osc_scale OUT
- U42 ν_CP EDGE and ν_split OUT
- U57 cores and cores_ions OUT
- U60 moduli_last OUT (new at the fitted state: T_d ≥ T_rh; the volume modulus would not decay last. Linked to the cold mirror reheating, G50)
- U63 axion EDGE

**Changes from C203.**
- One-host: +U39 barrier, and U36 is now counted.
- Mirror: +U39 barrier and +U60. Its U42 CKM/PMNS dropped out of the not-IN list at this state.
- Both U64 portals are IN on both candidates.
- The gap table gains classifications for U39 lvs_barrier and U64.

**Shared walls.** The baryon asymmetry (G24, both candidates) and the dark cores (G65 / C201).
**Inflation walls.** One-host: the barrier (G49). Mirror: the inflaton (G50), which also drives its U60, U36 and U39 lights.

## C214 — the volume modulus's own decay cannot make the asymmetry either (lock PREREG_C214)

Script: `c214_modulus_lepto.py`. Non-thermal leptogenesis from τ_b → N N, with Y_B maximised over M1 in (T_d, m_φ/2].

| | z | m_φ | T_d | Y_max | short by | light |
|---|---|---|---|---|---|---|
| one-host | 1 (rest) | 1.8e11 | 4.6e6 | 1.5e-11 | ×5.7 | EDGE |
| one-host | 6.4 (fit) | 1.8e11 | 2.7e7 | 2.1e-12 | ×41 | OUT |
| mirror | 1 (rest) | 9.8e10 | 2.0e6 | 6.4e-12 | ×14 | OUT |
| mirror | 5.5 (fit) | 9.8e10 | 9.6e6 | 1.0e-12 | ×84 | OUT |

**Why it fails.**
- Y_B ∝ Br · T_d/m_φ ∝ (1/z²)(z) = 1/z. Raising the Higgs coupling heats the last reheating, but it starves the neutrino channel.
- The only near-miss is the one-host at z = 1, which C186 already excludes: the axion dark radiation needs z ≥ 4.1.
- So on the allowed z, the modulus route is OUT by ×40–80.

**G24 now.** Four routes are tested and none works on the allowed field:
- thermal leptogenesis (C203);
- AD diluted by the modulus (C213);
- modulus → N N (C214);
- AD before the modulus, which is the same dilution.

**What is left.**
- AD along a flat direction with a much larger initial amplitude (n_B/s ∝ φ0²). That could beat the dilution; it needs φ0 near M_P and a lower m_soft.
- An asymmetry made in the modulus decay through a direct CP-violating channel (e.g. moduli to squarks/gauginos with R-parity violation). Not on the board.

G24 is now the deepest shared wall.

## C215 — Affleck–Dine along u^c d^c d^c (n = 6) survives the modulus dilution (lock PREREG_C215)

Script: `c215_ad_n6.py`. The general-n formula reduces exactly to adgen's n = 4 hand form (check PASS).

| | z | m_soft | T_R (= T_d) | φ_osc | Y (δ = 1) | δ needed | P | P (yield ÷5) | light |
|---|---|---|---|---|---|---|---|---|---|
| one-host | 1 | 1.2e10 | 4.6e6 | 2.0e16 | 2.4e-9 | 0.037 | 0.98 | 0.88 | IN |
| one-host | 6.4 (fit) | 1.2e10 | 2.7e7 | 2.0e16 | 1.4e-8 | 0.0064 | 1.00 | 0.98 | IN |
| mirror | 1 | 6.1e9 | 2.0e6 | 1.7e16 | 1.4e-9 | 0.063 | 0.96 | 0.80 | IN |
| mirror | 5.5 (fit) | 6.1e9 | 9.6e6 | 1.7e16 | 6.9e-9 | 0.013 | 0.99 | 0.96 | IN |

**Reading.** The n = 6 lift lets the condensate start at φ ~ 2e16 GeV, against √(m M) ~ 1e14 for L·H_u. The yield goes as φ², which beats the T_d dilution by ×30–1000. A generic CP phase then suffices on both candidates.

**G24 is not closed: it is conditional.** Two caveats were locked in the prereg and not computed:
- **D-flatness in each spectrum.** On the mirror (Pati–Salam), u^c d^c d^c carries B − L, which is gauged inside SU(4) and unbroken above M_PS = 7.7e12 ≪ φ_osc. A lone u^c d^c d^c is then D-term-lifted. A B − L-neutral combination is needed (e.g. u^c d^c d^c · L L e^c, or a Q Q Q L family), and that changes n and the yield.
- **Q-balls.** With gravity mediation, Q-balls form; their decay temperature must exceed nothing critical here, but it is not checked.

**Not wired on the board yet.** U36 still reads the n = 4 route, which is OUT. The n = 6 route goes on as an assumption dial once the flat direction is chosen per candidate.

**Status.**
- One-host (SM-like quiver, no gauged B − L at that scale): the u^c d^c d^c route is plausible. Check the extra quiver U(1)s.
- Mirror: needs a B − L-neutral direction.
- G24 moves from "no mechanism" to "mechanism found, conditional on the flat direction".

## C216 — the mirror's Pati–Salam AD direction (lock PREREG_C216), and an overproduction flag on C215/C216

**Direction.** u^c d^c d^c ν^c_H, the lowest PS invariant F^c³ H̄^c. It is B−L-neutral overall, so D-flat. The matter part carries B−L ≠ 0, so the asymmetry survives sphalerons.
- With matter parity (already assumed on the mirror), the n = 4 lift is forbidden, so **n = 8**.
- Without matter parity: n = 4.

| n | z | T_R | φ_osc | Y (δ = 1) | δ needed | light (C211 rule) |
|---|---|---|---|---|---|---|
| 8 | 1 | 2.0e6 | 9.0e16 | 3.8e-8 | 2.3e-3 | IN |
| 8 | 5.5 (fit) | 9.6e6 | 9.0e16 | 1.9e-7 | 4.7e-4 | IN |
| 4 | 1 / 5.5 | — | 1.2e14 | 7e-14 / 3e-13 | 1250 / 253 | OUT |

So with matter parity the mirror has a D-flat AD direction that survives the dilution. Without matter parity it is OUT. The mirror's G24 now rests on matter parity, an assumption it already makes elsewhere.

**New flag: overproduction.** C211's rule asks only whether a random phase gives *enough*. With δ_needed ≪ 1, a generic O(1) phase gives *too much*:

| route | overproduction at δ = 1 |
|---|---|
| C215 one-host | ×27–156 |
| C215 mirror | ×16–79 |
| C216 n = 8 | ×430–2100 |

The chance that a random phase lands within a factor 2 of the needed value is about (2/π) δ_needed: 0.6–4% (C215) and 0.03–0.15% (C216). So the AD routes trade "too little" for "too much".

**Ways out of the overproduction.**
- A small CP phase from structure: the A-term and the Hubble A-term sharing a source.
- Extra late entropy: a second modulus, or a lower T_d.
- Q-ball trapping.
- A flat direction with a lower n.

**Verdict.** G24 is no longer "no mechanism". It is now a tuning question, and the needed amount is quantified.
- One-host: u^c d^c d^c, n = 6, about 1–4% tuning.
- Mirror: n = 8 needs about 0.1%; an n = 6 B−L-neutral PS direction would ease it but has not been found.
- The C215 table's "IN" is amended to "enough, but overproduces unless δ is small".

## C217 — the AD route on the board, with a two-sided tuning light (lock PREREG_C217)

- **New assumption dial AD_flat_n** (one-host 6 = u^c d^c d^c; mirror 8 = PS u^c d^c d^c ν^c_H with matter parity). field.py computes δ_needed from the C215 formula at T_R = min(T_rh, T_d).
- **New light U36:asymmetry_tuning.** P_win is the chance a random phase lands within ×2 of δ_needed. IN ≥ 10%, EDGE ≥ 1%, else OUT. It joins the 'alternatives' vote for baryon_asymmetry.

| | P_win at rest (z = 1) | light | P_win at the fitted z (estimate) |
|---|---|---|---|
| one-host | 3.5% | **EDGE** | ~0.6% (OUT) |
| mirror | 0.22% | **OUT** | ~0.03% (OUT) |

**Reading.**
- The asymmetry is now an honest two-sided test. The fit's preferred Giudice–Masiero z (5–6, set by the axion dark radiation) heats T_d and makes the overproduction worse. So the asymmetry pulls z down while N_eff pulls it up: a real tension, now visible on the board.
- One-host: EDGE at z = 1, OUT at the fitted z.
- Mirror: OUT.
- G24 stays the deepest shared wall, now quantified.
- Teeth all pass except T8 (repo copy), fixed by this commit. Gate cards regenerated.

## C218 — the blow-up COBE overshoot is convention-free (lock PREREG_C218): C208 stands, G50 is OUT

The blow-up inflation energy can be written through the physical gravitino mass: V0 = β m32² M_P²/Vol, with Vol = (M_P/M_s)². Both m32 and M_s are physical scales the engine uses elsewhere, so V0 does not depend on the frame or g_s convention, apart from the physical β = 3ξ/(4 g_s^{3/2}).
- At the mirror (m32 2.54e13 GeV, Vol 6.65e4): V0^{1/4} = 6.5e14 GeV.
- ε* = 2.8–4.1e-12 for N* = 60–50.
- So (V/ε)^{1/4} = 4.6–5.0e17 GeV. Conlon–Quevedo's convention-free COBE condition (their eq. 41) is 6.6e16 GeV.

| N* | overshoot via CQ eq. 41 | overshoot via blowup.py A_s | m32 that COBE needs |
|---|---|---|---|
| 50 | ×2340 | ×2540 | 5.0e11 GeV |
| 55 | ×2840 | ×3080 | 4.6e11 GeV |
| 60 | ×3370 | ×3660 | 4.2e11 GeV |

The two routes agree within 10%. The referee's convention concern (C213) is answered: the engine's normalisation is pinned by its own physical m32, and CQ's string-frame g_s⁴/8π is the same physics written in other variables.

**C208 stands.** Blow-up inflation on the mirror overshoots COBE by ×2300–3700 at the physical m32. It would need m32 ≈ 4–5e11 GeV, 50× lower. That conflicts with the KL bound (m32 ≥ H_inf, C206) only weakly, but strongly with the W0 the N_eff and neutrino walls pin.

**G50 is restored to OUT** (C213 had downgraded it to EDGE–OUT). The mirror's inflation sector stays the wall that also drives its U60, U36 and U39 lights.

## C219 — counting why the hypercharge cycle is not fixed by its own D-term (G33; a count, no prediction)

The one-host host a723d5aa1c7b:x2 has 12 orientifold-even Kähler moduli (rank of its j-basis). Conditions available:
- LVS fixes Vol and τ_s: 2.
- The four invariant dP3 points sit at their collapse or fixed size: ≤ 4.
- The hypercharge D7's own FI term: 1. With no charged matter vevs, D-flatness needs k_{Y F j} t^j = 0. That is one linear condition on the 2-cycle volumes, and it fixes a ratio, not τ_Y = 84 by itself.

Total ≤ 7 of 12. **At least 5 Kähler directions are unfixed**, and τ_Y can slide along them.

**Reading.** G33 is not a missing number in one formula. It is the generic large-h11 LVS problem: the leftover Kähler moduli need further stabilisation (string loop corrections à la Berg–Haack–Pajer / Cicoli et al., or more D7 stacks with their own FI terms). Until those are on the board, τ_Y ≈ 84 is a dial, as C161 has it.

**Exit.** Add the g_s-loop potential for the non-dP divisors; it fixes them at τ ~ O(10–100), in the right range for 84. That is a larger derivation (the loop coefficients depend on the D7 configuration), logged as the G33 next step.

No board change.

## C220 — the mirror's dark plasma as a sub-component, and dark acoustic oscillations (G65; estimate, no light change)

**DAO check (new; the board had no DAO lens).** Cyr-Racine et al. (arXiv:1310.3278) bound DM that stays tightly coupled to dark radiation to ≲ 5% of all DM. On the mirror (m_eD 3.1 GeV, α_D 7.8e-3, ξ 0.107, X 0.15), the dark-photon drag on the dark baryon fluid is Γ_drag/H = 4e-8 (z = 1e5), 3e-11 (z_eq), 2e-12 (z = 1100).
- The heavy dark electron makes dark Thomson scattering weak, and the cold dark photons carry little momentum.
- **The dark plasma is never tightly coupled to its radiation. No DAO, and the 5% bound does not apply.** A possible extra wall is cleared before it was raised.

**Sub-component route for the cores wall.** The cluster and core collision rates scale with the plasma's share f of DM. With the ion budget F = 169–433 (C201/C213), the halo bounds allow only f ≲ 1/F ≈ 0.2–0.6%. At that share the plasma cannot give the σ/m ~ 1 for the bulk of DM that the cores light asks for. So shrinking f trades OUT for "unexplained": cores would need a different SIDM carrier (e.g. the dark atoms themselves, if X were ≲ 1e-3, which C201 shows needs α_D ×9).

**Verdict.**
- The cores wall (G65) stays structural.
- DAO is a non-issue for the mirror at its fitted dark constants.

Sources: arXiv:1310.3278 (abstract read; the drag estimate is mine, order of magnitude).

## C221 — blow-up inflation on the one-host overshoots COBE too (lock PREREG_C221)

One-host: Vol 4.52e4, m32 3.73e13 GeV (W0 10), χ_eff 72.

| N* | A_s / observed | CQ eq. 41 check | n_s | r | m32 that COBE needs |
|---|---|---|---|---|---|
| 50 | ×5450 | ×5020 | 0.961 | 1e-10 | 5.1e11 |
| 55 | ×6550 | ×6040 | 0.964 | 8e-11 | 4.6e11 |
| 60 | ×7780 | ×7170 | 0.967 | 7e-11 | 4.2e11 |

**Reading.**
- Blow-up inflation would get the one-host under its C206 barrier (r ~ 1e-10). But it overshoots COBE by ×5000–8000, twice as badly as the mirror, because of the larger m32 and smaller Vol.
- Availability of a spare cycle on a723 was not checked: moot, since COBE fails.

**A shared, convention-free number.** On both candidates, blow-up inflation needs m32 ≈ 4–5e11 GeV, almost independent of Vol. Both fields sit at m32 ≈ 2.5–3.7e13 because W0 ≈ 10 (pinned by N_eff and the neutrino walls). So the inflation walls G49 and G50 are one wall: the gravitino mass is ~60× too high for a modulus inflaton.

**Exits.**
- An inflaton outside the Kähler moduli (D3/open-string).
- A lower W0 with the N_eff and neutrino walls re-fitted. That would be a global re-fit, so it is a candidate for the next session.

## C222 — scan: what lowering W0 toward the modulus-inflaton value costs (G49/G50; scan, no claim)

Rest field, W0 overridden through field.wire(over=...), lights compared with W0 = 10.

**Mirror** (m32 scales with W0):

| W0 | m32 | not IN (rest) | what breaks |
|---|---|---|---|
| 5 | 1.3e13 | 58 → 60 | U39 barrier, U40 ν_inverse, U40 ν_osc_scale |
| 2 | 5.1e12 | → 62 | + U19 Yp (BBN), U24 N_eff |
| 1 | 2.5e12 | → 63 | + U45 LVS closure, U9w window |
| 0.5 | 1.3e12 | → 64 | + U19 D/H |
| 0.2 | 5.1e11 | → 63 | the same eight break; U22, U36 tuning and U57 cores_ions improve |

**One-host.**
- W0 = 2, 1 and 0.5 crash in the SERAPIS N* engine (math-domain error; the known gap from C141). A wheel that throws is a wall.
- W0 = 0.2 runs: 65 → 71 not IN. It breaks U4 n_s/r/running, U12h tanβ, U13 stability, U38 soft scale and U39 susy_inflation.
- Its m32 stays at 3.7e13: on the dP3 branch, m32 is not set by the master W0, so the override does not reach it. This is a wiring note for the next session.

**Reading.**
- Pulling W0 down to the value the modulus inflaton needs costs the mirror BBN (Yp, D/H), N_eff, the neutrino scale and the LVS closure: about 8 lights.
- So the global re-fit exit for G49/G50 is closed in practice. The remaining exit is an inflaton outside the Kähler moduli (D3/open-string), which is not on the board.

**Bug list for the next session.**
- The SERAPIS N* math-domain crash at low W0 (one-host).
- The one-host's W0 does not thread into m32.

## C223 — not a bug, a lead: the one-host's m32 is set by g_s, and at g_s ≈ 0.084 blow-up inflation fits COBE (scan, no claim)

**The "bug" from C222 is physics.**
- On the dP3 branch the volume comes from the LVS closure, Vol ∝ W0 e^{a τ_s}.
- So m32 = √(g_s/8π) W0 M_P/Vol ∝ e^{−a τ_s}: W0 cancels.
- The one-host's gravitino mass is set by g_s and χ through τ_s = (ξ/2)^{2/3}/g_s, not by W0. No wiring fix needed.

**Scan of g_s on the one-host** (rest field; blow-up A_s from blowup.py at N* = 55, χ 72):

| g_s | Vol | m32 | blow-up A_s / observed | n_s | not IN (rest) |
|---|---|---|---|---|---|
| 0.12 | 4.5e4 | 3.7e13 | ×6550 | 0.964 | 65 |
| 0.10 | 3.9e5 | 3.9e12 | ×103 | 0.964 | 70 |
| 0.09 | 1.6e6 | 9.0e11 | ×6.6 | 0.964 | 72 |
| 0.086 | 3.2e6 | 4.5e11 | ×1.8 | 0.964 | 71 |
| 0.08 | 9.6e6 | 1.4e11 | ×0.21 | 0.964 | 70 |

**Lead.** Near g_s ≈ 0.084 (Vol ~ 4e6, m32 ~ 3e11), blow-up inflation on the one-host hits COBE with n_s = 0.964 and r ~ 1e-10, and passes the C206 barrier. G49 has a concrete exit inside the model.

**Its cost on the current board** (rest, inflaton still SERAPIS):
- Breaks: U19 BBN (Yp, D/H), U24 N_eff, U53 a2_a3_meet, U9w window, U36 asymmetry_tuning. The U4/U39 inflation lights get worse too, but they still score the SERAPIS thread and would be re-scored with the blow-up inflaton.
- Improves: U22.
- BBN and N_eff probably move through the modulus (T_d, axion DR), which a z re-fit may absorb.

**Next session.**
1. Wire the blow-up inflaton as an inflation branch (U4, U39 read it).
2. Fit-all the one-host at g_s ≈ 0.084, with z and the knobs free.
3. See whether BBN, N_eff and the a2/a3 meeting come back.

This is the most promising open thread from tonight.

## C224 — blow-up inflation as a reference lens on the board (U65, lock PREREG_C224; not counted)

U65 evaluates the Conlon–Quevedo blow-up inflaton at the field's own m32, Vol, g_s and χ (blowup.py; control c_blowup PASS; controls 26/26). It is a knob/reference unit, so it is not counted. The candidates' inflaton is unchanged.

| | g_s | A_s / observed | n_s | r | lights (COBE / n_s) |
|---|---|---|---|---|---|
| one-host, rest | 0.12 | 6570 | 0.964 | 8e-11 | OUT / IN |
| **one-host, g_s 0.084** | 0.084 | **0.92** | 0.964 | 7e-13 | **IN / IN** |
| mirror, rest | 0.12 | 3070 | 0.964 | 5e-11 | OUT / IN |

The C223 lead is confirmed on the board: at g_s ≈ 0.084 the one-host's own volume and gravitino mass give a blow-up inflaton that fits COBE and n_s, with r ~ 1e-12 (barrier-safe). The gate cards are regenerated and all teeth pass on both candidates.

**Next session.** Make 'blowup' a real inflation branch, so that U4, U39 and the T_rh/D1637 decay read it. Then fit-all the one-host at g_s 0.084 to see whether BBN, N_eff and the a2/a3 meeting come back.

## C225 — the one-host at g_s 0.084 with the blow-up tensor ratio: rest comparison (lock PREREG_C225; scan, not a verdict)

Field: g_s 0.084 gives Vol 4.5e6 and m32 3.1e11. Inflation thread r = 7e-13 (from U65) gives H_inf 2.1e8 GeV, and then **T_rh = 137 GeV** by the D1637 decay rule.

Not-IN at rest: 66 → 70 (one-host rest at g_s 0.12 is 66; the fitted count is 7).
- **Better:** U39 lvs_barrier, U22 hidden_EFT, U41 axion_DM, U65 COBE.
- **Worse:**
  - U19 Yp and D/H, U24 N_eff: through the modulus, whose decay moves to T_d ~ TeV with axion dark radiation at z = 1.
  - U36 tuning, U53 a2_a3_meet, U9w window.
  - U39 r_prediction and U4 n_s. Ignore these two: U4 still scores the SERAPIS engine.

**Reading.**
- The blow-up branch removes the barrier wall. It moves the pressure onto reheating, where T_rh drops to 137 GeV, and onto the modulus (BBN, N_eff).
- Whether a z / knob re-fit restores BBN and N_eff is the real test. It needs the fit-all machinery for a new candidate (lungs and containers files). Too heavy and too risky to set up unattended tonight, so it is left for the next session.
- G49 status: exit found (COBE IN); viability open (reheating and BBN).

## C226 — balancing started (Danny 04:02: "Get them balanced")
New candidate **quiver_onehost_bu**: the one-host with the blow-up inflaton (g_s 0.084, r 7e-13). At rest: Vol 4.5e6, m32 3.1e11, T_rh 137 GeV, 70 not IN. Running in the background (nice 19): breathe → containers → lungs → fit-all for all three candidates. Results go into a C226 addendum.

## C227 — engine upgrades (Danny 04:08: "Now upgrade system" / "Loop upgrading"; lock PREREG_C227 + D1)

1. **Blow-up inflation branch** (field.py, `inflation: 'blowup'`). r, n_s and A_s/A_obs are computed at the field's own Vol, W0, g_s and χ. H_INF follows, and so does T_rh (D1637). Control: at the C224 point it reproduces U65 exactly (r 7e-13, n_s 0.96411, A_s ×0.917).
2. **U4 is branch-aware.** With infl_ns > 0, U4's n_s, r and running lights read the branch, and it gains a COBE light. With infl_ns = 0, U4 is bit-identical to before on both candidates (control PASS).
   - D1: n_s is scored against the registry's 0.9728 ± 0.0029 (SPA+BK+DESI DR2), not Planck 0.9649. Blow-up's 0.964 is then −3.0σ: **EDGE**. This is new pressure on the blow-up route from the latest CMB+BAO data.
3. **SERAPIS crash becomes a wall.** The SERAPIS N* math-domain error is caught: every U4 light goes OUT, with u4_wall = 1. Example: the one-host at W0 1 now scores 80 not IN instead of crashing the spin.
4. **U36 matter_asymmetry can go OUT.** It is OUT when the AD route is invalid and the tuning chance is < 1%. The mirror is now OUT at rest; the one-host stays EDGE.

**Candidate.** quiver_onehost_bu switches to the real blow-up branch. Its r now moves with g_s and W0 during the fit.

Gate cards regenerated for all three candidates. Controls 26/26. Teeth all PASS on all three.
- **C227 housekeeping.** The gap table's KIND notes are refreshed for G24 (AD dilution, the n=6/8 routes, tuning), G49/G50 (one wall, blow-up exit), G33 (leftover moduli) and G65 (structural, DAO clear), so the morning gap table reads right.

## C228 — speed upgrades (Danny 04:12: "Continue upgrading coding wiring etc make it faster")

I profiled one lungs run on the mirror: 141 s and 3041 spins. Top costs were sound.py's comoving distance (a quad per call: 5.8M E(z) calls, ~30 s), the growth ODE in interlace.py, and the Higgs RG in mh.py.

1. **sound.py.** DM(z) now comes from one vectorised cumulative table per model: 6001 points in ln(1+z), trapezoid, interpolated. It replaces the per-call quad.
   - Check against the old code at 4 (h, ω, w0, wa) points: χ² differences ≤ 1.2e-2 on χ² of 22–3605, pulls ≤ 1e-4 σ.
   - fit_drift gives identical β, σ, h and χ².
   - 1.6× faster on the sound units.
   - The stored ruler table rebuilt once (its key holds the model source); its control is unchanged (off-grid error 0.0897 σ).
2. **Higgs RG.** mh.run is memoised on (μ, λ0, boundary) inside live_board. Exact for repeated points.
3. **blowup.** observables() is memoised on its exact arguments. The branch and U65 use a 40k grid: A_s within 1.3%, n_s within 2e-4 of the 200k grid. The control keeps 200k.

Controls 26/26. Teeth all PASS on all three candidates. Next speed target: the growth ODE in interlace.py (580k RHS calls per lungs run).
- **C228 (2).** interlace.growth is now cached (lru, exact args), and d ln E/d ln a is analytic (it was a central difference). fs8 pulls change ≤ 1.4e-8 σ; 2.1× faster. c_growth PASS (0.50%).
- **C228 (3) bug fix.** The 04:28 POST for the mirror and _bu FAILED with "sqlite3 database is locked" in wheel_memory._ensure_v6. Its schema DDL (executescript) took a write lock on every connection while three wheel processes ran at once. It is now skipped when the tables exist, and retried with backoff when a writer is busy.
- **C228 (4) note on the blow-up reheating** (Cicoli & Mazumdar, arXiv:1005.5076, intro/abstract read).
  - Blow-up inflation with the inflaton cycle not wrapped by the visible D7 mostly reheats hidden fields. In the geometric regime it is ruled out by the reheating tension with TeV-scale SUSY.
  - It survives (1) with the visible D7 wrapping the inflaton cycle (loops then threaten flatness) or (2) at the quiver locus.
  - The same paper confirms COBE needs Vol ≈ 1e6–1e7, the window C223's g_s ≈ 0.084 (Vol 4.5e6) lands in.
  - For the one-host (a dP3 quiver), route (2) is the relevant one. Its T_rh is not derived yet (the formulas sit in the part of the paper not read). The D1637 T_rh = 137 GeV on the _bu candidate is a placeholder. Logged for the next session.

## C226 addendum — balance fit of all three candidates (lock PREREG_C226; engine C227/C228)

Fit-all (C191 rules: containers at centres, then the walls' knobs breathed). Counts exclude the U65 reference lens. Bug fixed: lungs.score counted U65; it now excludes it, while the U55 knob lenses stay, since they set the flavour knob windows.

| | rest | all centres | final not IN |
|---|---|---|---|
| quiver_onehost | 37 | 9 → **7** | 7 |
| quiver_mirror | 33 | 14 → **12** | 12 |
| quiver_onehost_bu (blow-up, g_s 0.084) | 41 | 15 → **14** | 14 |

**quiver_onehost_bu.**
- **Gains over the one-host:** U39 lvs_barrier OUT → EDGE, U57 cores IN, U42 ν_CP IN.
- **Loses:**
  - U19 Yp and D/H OUT, U24 N_eff OUT, U60 moduli_last OUT.
  - U9w window OUT: m32 3e11 is below the 2.7e12 window floor.
  - U53 a2_a3_meet EDGE, U36 O3_poles / W0_explicit EDGE, U4 n_s EDGE (−3σ against SPA+BK+DESI).
- Metronome: **still ticking** (W0 and dark_mismatch swing, amplitude 0.17–0.40).

**Verdict (C226 rule).** The blow-up variant **balances worse** than the one-host: 14 vs 7, with BBN, N_eff and reheating walls OUT. The barrier gain costs the low-energy cosmology:
- the volume modulus at Vol 4.5e6 decays late (BBN, N_eff);
- the soft-mass window drops below U9w;
- T_rh from the D1637 placeholder rule.

**The balanced state tonight.** One-host 7 not IN, mirror 12. The shared walls:
- G24 asymmetry (OUT on both);
- G65 cores (structural);
- G49/G50 inflation (the one-host barrier OUT, the mirror's EDGE);
- the U63 axion dark energy (EDGE).

## C229 — THE COMPOSER, and the next speed step (Danny 04:31: "continue upgrading it. Make it faster. And name it the composer.")

**The composer** (`composer.py`; also `python wheel.py compose [cand ...] [--fast] [--skip=...]`) is the wheel's fitting system as one instrument. Its movements run in order, each timed:
1. breathe (every dial)
2. containers (each dial's window)
3. lungs (rings from the Big Bang outward, with beats and the outer rings live)
4. fit-all (containers at their centres, then the walls' knobs)
5. metronome (in/out swings until settled)
6. controls
7. teeth

A score sheet goes to cloud_runs/COMPOSER_<cand>.json: the not-IN list without the reference lens, the metronome line, and seconds per movement. --fast skips the metronome and controls for loops.

**Speed.**
- The lungs run on the mirror went 141 s (C228 start) → 92 s after C228.
- The next top cost was the dark-recombination ODE (Radau). It now uses LSODA: ×18 per solve, max relative error 7e-6 on 5 test points.
- The X_e table rebuilds in 3.5 s (was ~39 s). Controls: ionization 4.0315e-5 (was 4.0314e-5), table error 2.8e-4.
- T9 flagged the change as U57 drift, because unit versions do not hash helper modules. It was re-blessed as an intended solver change.

Controls 26/26. Teeth PASS after the re-bless.

## C230 — more composer upgrades (Danny 04:35: "Can you do any more upgrades? If so, do them.")

1. **Drift check sees helper modules.** regress.py snapshots now hash the helper modules the units call (darkmirror, sound, interlace, blowup, portal, moduli_dr, adgen, breath, particles, scalar_lens, chronometer, song, boltz, thread). An intended solver change is reported as "changed" and re-blessed, not as "drift". All three candidates were re-blessed.
2. **Lungs timing.** After C228/C229, one lungs run on the mirror takes **54 s** (141 s at the start of tonight; ×2.6).
3. **Shared registry cache (regcache.py).** data_registry.json was parsed on every lens call: 11 sites in live_board, plus darkmirror, moduli_dr, scalar_lens, blowup, particles and sound. All now read one mtime-checked copy. regress: every number identical on all three candidates.
4. **sound.py grid built once.** The distance grid (6001 points) is built at import instead of per model. Simpson was tested: no faster at equal accuracy, so the trapezoid is kept. Pulls are identical to C228. The ruler table was rebuilt; its control passes.

Controls 26/26. Teeth all PASS on all three candidates.

## C231 — U9w gravitino window read from the field (lock PREREG_C231 + D1; wiring fix)

U9w had the old fold point's window (2.72e12–9.93e14 GeV, Vol 1.92e4, g_s 1.15) typed in, and applied it to every candidate. It now reads each candidate's own W0, Vol and g_s:
- IN if 0.1 ≤ W0 ≤ 100 and m32 ≤ M_KK;
- M_KK = M_s/Vol^{1/6}, with M_s = g_s^{1/4} M_P/√(4π Vol) (D1).

Control c_u9win: the old point gives 2.718e12 and 9.931e14. **PASS**.

| | m32 | M_KK | W0 | light |
|---|---|---|---|---|
| mirror | 2.5e13 | 2.5e14 | 7.2 | IN |
| one-host | 3.7e13 | 3.2e14 | 7.2 | IN |
| one-host blow-up | 3.1e11 | 1.4e13 | 6.1 | **IN** (was OUT) |

The blow-up variant's "U9w window OUT" in the C226 balance was the stale typed window, not physics. Its count drops to 13 at the C226 state. Controls 27/27; teeth PASS on all three.

## C232 — the metronome tells plateau wander from a real tick (lock PREREG_C232)

After each swing, metronome.py scores the candidate at the new centres. If windows moved but no light changed, the swing is "plateau wander" and counts as settled.

**Test on quiver_onehost_bu.** It still ticks through 4 swings, but none is plateau wander. The swing is a real two-dial pull, W0 ↔ dark_mismatch, through U57 cores:
- On this candidate W0 sets the volume (Vol ∝ W0 on the dP3 branch), hence the dark sector's scale.
- dark_mismatch tunes the dark atoms. Cores flips IN/OUT near W0 ≈ 7.
- So the variant has a genuine shallow tension between W0 and the dark sector, not a wiring echo.

**Slow-track note (04:56).** The one-host's metronome now ticks too (amplitudes 0.16 → 0.36 → 0.09 → 0.15), after tonight's rule changes (U9w, U36, U4 branch). It is watched; a re-fit at the next composer run should settle it or show the pulling pair.

## C233 — faster again (Danny 04:49: "can you make anything else faster?"): one lungs run 54 s → 18 s

The re-profile (39 s at the start of this step) showed three costs:
- Higgs RG solves inside field.wire (≈3 ms per spin, one solve per new scale);
- the growth ODE (U51);
- the h-fit in U50.

1. **One dense RG solution per boundary.**
   - field._yt_hi_at and the board's mh wrapper now solve the same ODE once from M_t to 1e19 (same rtol 1e-10, dense output). They read any scale from it, instead of solving once per scale.
   - Max relative difference vs a direct solve: 6e-11. About 300× per call.
2. **Growth ODE with LSODA.** ×2.7, max relative error 1e-7; c_growth PASS. regress reports U51 chi2_growth as an expected change. Every other unit is identical on all three candidates.

**Tonight's lungs time on the mirror: 141 s → 92 → 54 → 39 → 18 s (×7.8 overall).** Controls 27/27. Teeth PASS on all three.

## C234 — reheating for the blow-up inflaton (lock PREREG_C234), U65 hidden on the blow-up candidate, and a bug I introduced and fixed

- **Blow-up branch reheating.** The inflaton mass is now the small-modulus mass m_inf = 2 m32 ln(M_P/m32) (≈ 1e13 GeV on quiver_onehost_bu), not 0.866 H_inf. The decay uses the same κ dial.
  - T_rh on _bu: 137 GeV (placeholder) → **1.8e9 GeV**.
  - Per 1005.5076, κ is the visible branching when the visible sector does not wrap the inflaton cycle. It stays an assumption dial.
  - The other candidates are unchanged: one-host 6.3e8, mirror 1.9e7.
- **U65 hidden on _bu** (na list): it duplicates U4's branch lights there.
- **Bug (mine, fixed within minutes).** The first C234 edit put its "# C234" tag in front of the T_rh assignment, which commented it out. For ~10 minutes all three candidates fell back to the default T_rh 8.94e8. The fast track ran one turn on that code; the next turn re-derives everything. The one-host composer run started in that window was killed and restarted on the fixed code.

## C235 — typed-in data literals now read from the registry (lock PREREG_C235; audit by a helper agent)

Changed so they read data_registry.json:
- U13w wino bound (700 → wino_lower 670);
- U40 (m_t; √Δm²21; Σm_ν bound 0.12 → sum_mnu_95 / _w0wa);
- U56 (m_n − m_p, m_p);
- U20 (α_s reference, m_p);
- U36 (α).

**No light flipped on any of the three candidates.** Controls 27/27, teeth PASS on all three, gate cards regenerated.

**Second bug of mine tonight, same kind.** The U36 edit's "# C235" tag swallowed the `z = ...` statement after it. U36 raised NameError on the first test spin and was fixed before the commit. I scanned every C227–C235 edit for a comment tag in front of a statement: none left.

**Audit items for the next session** (from the helper's ranked list):
1. **U6 hold alignment (STALE).** It uses a δ_max table computed at the old point (Vol 1.92e4), with no volume input. It needs a per-volume recomputation; until then its light is valid only at that point.
2. **U11 Br_min table** (unclear, no light).
3. **The Higgs-stability 2.3e10 bound** in U39/U38: derive it from the registry m_t, m_h, α_s via U13's formula.
4. **U28 (2e6) vs U32 (1.9e6)** leptoquark reach: one derived value.
5. **U18 DESI ellipses:** read the U62 registry keys.
6. **U37 W0 window (1e-3–100) vs U9w (0.1–100):** decide one.

## C236 — sound.py fits rewritten for speed (helper agent; verified here)

chi2 and chi2_drift no longer build a 6001-point table per call. The same trapezoid-plus-interpolation is applied as a fixed linear map to the 8 needed redshifts, so the numbers equal model()'s to rounding.

Helper's CPU timings:

| function | old | new | factor |
|---|---|---|---|
| chi2_drift | 467 µs | 52 µs | 9.0× |
| chi2 | — | — | 8.5× |
| fit_h | — | — | 7.0× |
| fit_drift | — | — | 5.2× |
| u58 | — | — | 4.9× |
| fit_coupled | — | — | 1.9× |

Helper's max differences vs the original, over 8 points: pulls 0; χ² ~1e-12 relative; h and β ≤ 4e-13.

The ruler table is now keyed on an output fingerprint: chi2_drift at 3 probes, fit_drift at 2, fit_coupled at 1, plus the registry, DESI, TH and the grids. A pure speed change no longer forces the 9-minute rebuild. The one rebuild it caused took ~42 s CPU. Its worst corner difference is 2e-7 in h (Nelder-Mead path), and the light flags are identical.

**Checked here:**
- c_ruler, c_drift and c_ruler_table PASS (off-grid error 0.0897 σ, unchanged).
- regress: no sound-unit number moved on any of the three candidates.

## C237 — Higgs-stability bound from the registry, one leptoquark reach (lock PREREG_C237)

- U38 soft_scale and U39 susy_inflation, plus U39's Hmax, now use 10^λ from U13's own expression at the registry m_t, m_h and α_s: 2.27e10 instead of the typed 2.29e10 / 2.3e10.
- U28 and U32 share one leptoquark reach, 1.9e6 GeV (U28 had 2e6).
- **No light flipped.** U39 r_max_for_Higgs moved by ~1% (expected).

**Third slip of the same kind.** An inline comment inside U28's dict() swallowed ", light_monopoles=lm)". The syntax check caught it before any spin or commit.

Controls 27/27. Teeth PASS on all three. Gate cards regenerated.
- **C238 Composer guard.** If the fit-all result holds a CRASH entry, the score sheet is marked invalid. The 05:10 Composer run on the one-host had picked up the few-minute syntax error from C237's third slip, scoring 'all centres 1e6, 1 not IN'. That run was discarded and re-run on stable code. Movement times on that run: breathe 315 s, lungs 20 s, fit-all 1 s, metronome 26 s. Breathe is now the slowest movement.
- **C239.** U18 reads the DESI DR2 centres and σ_w0 from the registry (the same keys as U62). The asymmetric w_a errors of 2503.14738 stay local, because the registry holds their mean. All numbers identical (regress OK, no flips).
- **C239 note on U6 (audit item 1).** U6's δ_max table is from the old point (Vol 1.92e4). All three candidates sit at eps_centre = 0 (perfect centring, an assumption), so |eps_centre| ≤ allowed holds whatever the table says and the light is IN by construction. The stale table changes no verdict today. It would matter only if eps_centre is set: logged for a per-volume recomputation, with no change now.

## C240 — breathe speed (Danny 05:10: "Continue with the composer upgrades. I want it gone as fast as we can get it.")

One dial's breath on the mirror (W0, ~200 spins) took 4.3 s. Hot spots: the dark-recombination start search (6000 scalar Saha calls per solve), U64's portal scans (Python loops over 400-point grids), and the U65 reference lens's 40k slow-roll grid.

1. **darkmirror.** The Saha start point is found on the same 0.05 grid, vectorised. X_e is identical (0 difference on 6 points).
2. **portal.** The kinetic, contact and mixing scans are vectorised on the same grids. Max relative difference 2e-16; ×3.7 per call (2.6 → 0.7 ms).
3. **U65 reference lens.** 20k grid (A_s ~4%, n_s ~6e-4 vs 200k), well inside its ln 3 / 2σ windows. The blow-up branch itself keeps 40k.

One dial's breath: 4.3 → 3.5 s.

regress: the only changes are U65's three numbers (the grid) and U64 lam_max_contact (2e-16). Controls 27/27. Teeth PASS on all three.

What remains in a breath is mostly per-spin engine overhead (wheel_memory.run, about 12k unit calls per dial). The next lever is structural: fewer spins per breath, or sharing spins across dials.

## C241 — U12h scan vectorised; Composer re-run on the one-host and the blow-up variant

- **U12h** scanned u12t's tan β at 201 points per spin, about 50k calls per four dial breaths. The scan now uses the same formula in numpy. regress shows every number identical on all three candidates.
- Breath profile across 4 dials: U57's dark-recombination solve is now ~35% of spin time. A log-x variable was tested: ×1.3 at 4e-6 error. Not adopted yet.

**Composer run (stable code, C234–C240).**

| | not IN | metronome | seconds (breathe / containers / lungs / fit-all / metronome / teeth) |
|---|---|---|---|
| quiver_onehost | **7** | settled (0 moved) | 171 / 2 / 16 / 3 / 5 / 3 = **200 s** |
| quiver_onehost_bu | **11** (was 14 at C226) | settled (0 moved) | 131 / 4 / 27 / 6 / 6 / 3 = **176 s** |

What took the blow-up variant from 14 to 11:
- C231: U9w now reads the field's own window.
- C234: real reheating, so U60 moduli_last is IN.
- The fit closed U36 W0_explicit.

Still not IN on _bu:
- BBN (Yp, D/H), N_eff (OUT);
- matter_asymmetry (OUT);
- cores_ions (OUT);
- U39 barrier and r (EDGE), U4 n_s (EDGE, −3σ), a2_a3_meet (EDGE), O3_poles (EDGE), axion dark energy (EDGE).

So the one-host still balances best: 7, against 11 for the blow-up variant and 12 for the mirror. Both one-host candidates now settle in the metronome.
- **C242.** The dark recombination ODE is integrated in ln x: ×1.3, max relative error 4e-6. Ionization control 4.0315e-5; table error 2.8e-4. regress shows the expected U57 changes only. Controls and teeth PASS.

## C243 — dark ion fraction from a stored (r, ξ) table (Danny 05:18: "What else can you do to make it go by faster?")

On the mirror line the dark constants are all functions of r, so U57's X_e depends only on (r, ξ).
- **The table.** X_e is stored on a 181 × 33 grid: log10 r 0–9, log10 ξ −4–0; 5973 solves, built once in 23 s, keyed on the solver source. It is read bilinearly in logs. Off the mirror line, or outside the grid, the direct solve is used as before.
- **Accuracy.** Against direct solves at 12 random off-grid points: max relative error **0.23%**. This is now part of the c_dark_ions control (PASS if < 3%).
- **Results.** No light flipped on any candidate. regress shows the expected U57 changes only. Controls 27/27, teeth PASS on all three.
- **Speed.** Four dial breaths on the mirror: 4.2 → **1.8 s** (×2.3). Breathe, the Composer's slowest movement, drops by about the same factor.

## C244 — referee 4 (C213–C242) and the composer at full speed

**Composer, mirror, slow track paused (C244 tool):** breathe 29 / containers 2 / lungs 15 / fit-all 3 / metronome 4 / teeth 3 = **55 s**, 11 not IN. The full piece now runs in under a minute. The composer pauses `auto.py --slow` (SIGSTOP) while it plays and always resumes it.

**CONFIRMED and fixed (C215 D1).** The n = 6/8 AD lift used M = M_P. That gave φ_osc 1.7–9.0e16 GeV, above the engine's own M_s (~1e16) and M_KK (~3e14), where the 4D lift does not hold. The n = 4 route already cut off at M_s.
- With M = M_s, δ_needed = 4.9–259 on every candidate and state, so AD fails after the modulus dilution.
- **C215's "mechanism found", C216's "survives" and C217's P_win (3.5% / 0.22%) are withdrawn. G24 is back to "no working mechanism" on all three candidates.**
- U36 asymmetry_tuning is OUT everywhere; the fitted counts are unchanged, since U36 was already not IN.
- Also fixed: the AD block's `except Exception: pass` now reports the failure on stderr and sets the tuning chance to 0, instead of dropping the light silently.

**PLAUSIBLE, noted.**
- The blow-up U4 n_s EDGE sits on a knife edge: 2.8–3.0σ depending on the slow-roll grid (20k / 40k / 200k) and W0.
  - N* is fixed at 55, not derived from T_rh. At N* = 60, n_s = 0.967 (IN); at 50, OUT.
  - So the blow-up variant's n_s light is grid- and N*-dependent.
- C218's two COBE routes share V and ε, so their agreement is not an independent convention test. The referee's own remap of Vol at fixed m32 keeps the overshoot (×2866), so the verdict stands.
- The engine carries two M_s conventions: M_P/√Vol in field.py's quiver branch, and g_s^{1/4} M_P/√(4π Vol) in C231. No verdict changes. Logged for a later unification.
- T_R = T_d in AD assumes the condensate's era ends at T_d; the true dilution depends on the modulus amplitude.
- κ = 1 drives the blow-up U60 IN (part of 14 → 11).
- P ≈ 0.955 δ, not (2/π) δ, in the C216 shorthand; the code was right.

**Stands.**
- C214: formulas right; OUT is robust because the M1 = m/2 phase space is overestimated.
- C218 numbers reproduce; C221 reproduces; C227 ×0.906; C234 T_rh.
- The engine changes: result-preserving within their stated tolerances. Not bit-identical, as the log says.
- Comment-swallow scan over field.py, live_board.py and 17 modules: none left. pyflakes is clean.

## C245 — N* derived for the blow-up branch (lock PREREG_C245): the blow-up tilt goes OUT

N* now comes from the repo's matching equation (tools/serapis_calc/nstar.py) at the field's own reheating: the C234 T_rh, with r iterated once from N* = 55. It is reported on U4 as N_star_branch.

On quiver_onehost_bu: T_rh 1.8e9 GeV gives **N* = 46.8** (was fixed at 55). Then:
- n_s = 0.958 against 0.9728 ± 0.0029 = −5.1σ, so **U4 n_s EDGE → OUT**;
- COBE ×0.68 (IN); r IN.

This settles referee 4's knife-edge point in the negative. With its own reheating, the blow-up inflaton inflates for ~47 e-folds, too few for the observed tilt. The other two candidates are unchanged (their inflaton has no branch n_s).

The blow-up variant therefore has another OUT. The one-host (7) stays the best balance. Controls 27/27, teeth PASS on all three, gate cards regenerated.

## C246 — fewer breath probe points: tested and REJECTED (lock PREREG_C246)

I breathed all 158 dials of the three candidates at 17 and at 9 grid points (322 s for both).
- **Points saved: only 10–15%** (1286 → 1153 one-host, 1228 → 1050 mirror, 1248 → 1097 blow-up). The bisection that resolves each light change dominates the count, not the starting grid.
- **Dials that differ: 22/52, 22/54, 23/52 (~42%)**, mostly in island edges and transition lists: dark_proton, proton, the knobs τ_Y, M_N3, n_dark, Li7, Ω_Λ, S8, β.
- The lock's acceptance bar (≤ 5% of dials) **fails**, and the speed gain is small. **Kept n = 17.** The setting stays configurable (wheel_config 'breath_points').

## C248 — post stage: registry-key search done once (tuning session, Danny 05:35)
The post stage (scanner + gates) ran one regex per registry key over the whole code base (630 calls, 2.6 s) and one per key per unit in gates.regkeys_of (28k calls, 1.1 s). Both now collect the quoted tokens once and test membership. On the full code the token scan finds the same 102 registry keys as the regex, and on live_board the same 51. Gate cards for all three candidates are byte-identical before and after. One post run on the mirror: 31 s → 10 s (part of that is warm caches).

## C259 (2026-12-01 06:40 CT): refit of all three candidates after C250–C258
Composer on current code, with the C258 never-backward fit-all. One-host and blow-up were re-run from the restored pre-refit states.

### Not-IN lights by candidate
| Candidate | Not IN | Score |
|---|---|---|
| quiver_onehost | 9 (as before C250) | 84 |
| quiver_onehost_bu | 12 (as before) | 132 |
| quiver_mirror | 28 (was 11) | 376 |

The mirror stays collapsed after a full fit. Its volume comes from PS unification at M_s ~ 1e16 GeV, which under the locked convention (C250) gives Vol ~ 1.7e3. That means no large volume and m32 ~ 1e15 GeV. As a result:
- the inflation thread fails (U4 wall);
- the fermion and knob lights go OUT.

**Verdict:** a unification-scale string scale cannot sit in LVS (large volume). This is a wall, not a fitting problem.

### Walls by layer

**One-host**
- L1 (flavour): nu_CP EDGE.
- L2 (electroweak): a2_a3_meet and alpha_MZ EDGE. These are new under C250: M_s is lower by g_s^{1/4}/sqrt(4 pi).
- L3 (early fire): matter_asymmetry OUT (G24).
- L4 (sky and strings): lvs_barrier OUT, r_prediction EDGE, scalar_axion EDGE (G33).
- Dark: cores and cores_ions OUT (G65).

**Blow-up**
- U4 n_s OUT: N* 46.9, self-consistent.
- BBN: DH19, Yp19 and Neff OUT.
- Matter asymmetry OUT; cores_ions OUT; a2_a3_meet OUT.
- EDGE: O3_poles, lvs_barrier, r_prediction, alpha_MZ, scalar_axion.

### Timings (s)
| Candidate | breathe | lungs | fit-all | metronome |
|---|---|---|---|---|
| One-host (fit-all onward only) | — | — | 20 | 183 |
| Blow-up (fit-all onward only) | — | — | 9 | 96 |
| Mirror | 110 | 124 | 10 | 31 |

The metronome is now the largest movement. Its cost is the inflation background solved fresh for each new C (exact physics, kept as is).

## C264 + C265 refit (2026-12-01 07:20 CT)
Composer refit with winding-scale running (C264) on all three candidates. C265 (U10 axion branching) was scored at the fitted dials.

| Candidate | Not IN (before → after) | Score | Notes |
|---|---|---|---|
| mirror | 28 → 16 | 184 | The inflation-thread wall (U4) clears at the new volume 7.7e4 |
| one-host | 9 → 7 | 76 | |
| blow-up | 12 → 8 | 68 | After C265 |

**Mirror's remaining walls:** the fermion masses and flavour knobs (U42, U55), U56 np, matter asymmetry, the LVS barrier, cores and scalar_axion. Its fermion fit still needs re-centring at the new volume.

**Pattern.** Each closure supplied a missing intermediate scale or channel, and each lands on the same volume rung, 1e4 to 1e5:
- the winding scale (C264);
- the Higgs decay channel (C265);
- next: loop blow-up inflation (2403.04831), which matches at V ~ 1e4.

## C269 (2026-12-01 07:30 CT): refit of quiver_onehost_lbu with C264–C268
Changes in this refit: one-host's host, loop blow-up inflaton, winding-scale running, the AD cutoff from 1207.2771, the U10 branching and the one-light core test.

**Result: 3 not IN, all EDGE, none OUT (score 12; rest 388).**
- U36 O3_poles: EDGE.
- U39 lvs_barrier: EDGE (H about 7× over m32^{3/2}/M_P^{1/2}).
- U63 scalar_axion: EDGE.

The galaxy cores (G65) are IN, fitted with the dark-sector dials against the full neutral + ion mixture.

**Honest accounting (inventory taken this session).** 44 dials are fitted. Of the 120 lights:
- 61 are fed by a fitted knob, and those are fits;
- 59 have no knob upstream and depend only on the four string dials and the host geometry; 56 of those are IN.

Two fits carry closures:
- Flavour has 17 knobs for 15 anchors. The best fermion model, M5, uses 15 parameters for the 15 anchors and gets χ² 181, so flavour is not derived (G48).
- The Giudice–Masiero Z is fitted at about 6.4. The natural value Z ~ 1 would make ΔN_eff about 1.5 and OUT, so the C265 closure holds only at the fitted Z.

## C270 (2026-12-01 07:40 CT): joint chord scan on quiver_onehost_lbu (chord_joint.py)
**Method.** At every point of the string chord (W0, g_s, p), every dial re-fits jointly:
- the flavour powers are set exactly at that point's volume;
- one fit-all round runs over every knob the remaining walls point to;
- then every light is scored.

**Passes.**

| Pass | Points | Zero-OUT points | Grid |
|---|---|---|---|
| 1 | 90 | 3 | coarse |
| 2 | 125 | 25 | |
| 3 | 63 | 40 | g_s at 0.001 resolution |

**Island (best score 12; 3 EDGE, 0 OUT): 23 of 278 points.**

| Dial | Range |
|---|---|
| W0 | 8 – 12 |
| g_s | 0.119 – 0.121 |
| p | 0.70 – 0.77 |
| Vol | 3.6e4 – 5.4e4 |

g_s is pinned to ±1%, because the LVS closure makes Vol exponential in 1/g_s. The island is a band in volume.

**Walls across the island.**
- O3_poles and scalar_axion are EDGE at every point of the chord; neither depends on it.
- lvs_barrier is EDGE across the island.

**Other candidates' refits with C264–C268 (not IN).**

| Candidate | Not IN |
|---|---|
| one-host | 6 |
| blow-up | 8 |
| mirror | 15 |

## C271 (2026-12-01 07:47 CT): zoom-out and joint squeeze
**Zoom-out.** The joint chord scan (every dial refits at each point; 108 points per candidate) ran on the other three candidates. None has a zero-OUT point anywhere on its chord.

| Candidate | Best not IN | Best OUT | Vol at best |
|---|---|---|---|
| one-host | 6 | 2 | 4.5e4 – 7.3e4 |
| blow-up | 9 | 3 | 1.9e5 |
| mirror | 13 | 8 | 9.3e4 |

Every candidate's best point lies on the same volume band, 5e4 to 2e5. Only quiver_onehost_lbu has a clean island.

**Parameters set.** quiver_onehost_lbu master is now W0 10, g_s 0.121, p 0.735 (the island point with the lowest barrier ratio, q 6.4). The fitter was seeded with that point's refitted state.

**Joint squeeze.** Composer run with the machine to itself (tracks off), WHEEL_NORECORD for every stage, and fit-all never-backward.
- Result: **3 EDGE, 0 OUT, score 12**. The island holds.
- Walls: O3_poles, lvs_barrier, scalar_axion.
- Time: 109 s (breathe 72, lungs 16, fit-all 4.5, metronome 4.7).

**The three remaining EDGEs are all off the chord.**
- **O3 poles:** the O3 count was never computed for the quiver host. Lefschetz needs the exact h21−.
- **lvs_barrier:** on the LVS line m32 = sqrt(g_s/8π) W0 M_P/V is fixed by g_s (W0 cancels), and H is fixed by the loop inflaton. The ratio is 6.4 or more.
- **scalar_axion:** the fitted dark-energy thread is phantom, so DESI's crossing cannot come from a single scalar. The tension is in the data.

## C290 — flavour on the matter-generation ladder (PREREG C290, lock 9efe166; 2026-12-01)

Danny 09:50: connect the open gaps through the matter-generation scaling, seen as the scalar field unfolding from a single point.

**Test.** The nine flavour ratios (6 mass ratios plus 3 CKM angles) were written as Vol^(-p) and checked against the ladder lattice: step 1/4 (the soft scale and dark wall) or 1/6 (KK thirds).

**Verdict: MISS, as predicted.**
- **Vol fixed at the derived 41491:** 0 of 9 hits on the 1/4 lattice, 1 of 9 on the 1/6 lattice.
- **Vol free:** the best case is 7 of 9 on the 1/6 lattice at Vol = 3.6e3, with corrected p = 0.085. That misses the p < 0.01 bar, and the volume is 12× too small.
- **Generation steps per sector differ** (k = 1.11 / 0.75 / 1.89), so there is no single spiral pitch.
- **M_N2 and M_N3 are not ladder rungs.**

**Reading.** The unfolding from the point generates the scales but not the family hierarchy. That needs the lock at the point, the explicit dP3 quiver Yukawas (intersection and flux numbers). That is the next G48 step, under its own lock.

Result file: field_tests/rules/PREREG_C290_FLAVOUR_LADDER_RESULT.md.

## C291 — the senses layer: one rung under all five senses (exploratory read-out, no lights; 2026-12-01)
Danny 09:56: root the UFE in the senses, and through the seven colour bands (chakras, sins), and look for the clues that balance. Builds on the C187/C188 sense lenses in senses.py; the code is senses_rung.py, the output SENSES_RUNG.md.

**Factual layer.**
- **One rung.** All five senses read one energy rung, the atom's Ry = α²m_e/2 = 13.6 eV:
  - sight: 0.12–0.24 Ry;
  - touch: body heat = Ry/509, contact length = the Bohr radius;
  - smell and taste: bond and docking energies, Ry/3 down to about Ry/100;
  - hearing: air sound at 342 m/s, from kT and 29 m_p; the eardrum threshold is about a fifth of a Bohr radius.
- **Dark copy of the rung.** At the state of record (d_e, d_α) the dark rung is 9.24 MeV, 6.8e5× ours. The dark "visible" band would be 1.1–2.2 MeV gamma rays.
- **Clues** (facts, not claims):
  - the eye sees almost exactly one octave (factor 1.97);
  - the visible window sits between bond-breaking (UV, above about 3.3 eV) and heat or water noise (below about 1.6 eV);
  - nuclear order: β^(1/4) = 0.15 for us vs 0.49 for the dark side [literature criterion, estimate]. So the dark side has atoms but probably no rigid chemistry: the visible side carries the chemistry and the senses, the dark side the mass.
- **Root.** α is derived through unification; m_e is still a flavour knob. The senses rest on the open flavour lock (G48), which agrees with C188 TASTE, where the flavour charges came out as the most delicate ingredient.

**Lens layer** (organising only, never scored):
- The seven colour names are Newton's choice (he matched the seven notes of a scale).
- The chakra column is the common modern rainbow mapping.
- There is no standard pairing of the sins with the chakras, so that column is left for Danny.

## C292 — Danny's "0, 1, 2 as the centre" through vortex math: the Z3 charges and the circulant family pattern (exploratory, post-data; 2026-12-01)
Danny 10:00: a connecting pattern through vortex math along the number scale, with 0, 1, 2 as the centre point and everything built up from it.

**Arithmetic (exact).**
- Take vortex math mod 3:
  - the doubling cycle 1, 2, 4, 8, 7, 5 becomes the charges 1, 2, 1, 2, 1, 2 (it swings between charge 1 and charge 2);
  - the 3-6-9 axis becomes charge 0.
- So vortex math mod 9 is the Z3 charges {0, 1, 2} seen one level finer. The axis is the neutral centre; the cycle is the swing between a charge and its anti-charge.
- This is the same Z3 that sits at ρ, where inflation stops (stage 1 of U24). The lock there passes a coupling only when the charges add to 0 mod 3 (D1790). C173 already traced the 3-6-9 excess among our integers to this Z3.

**Family pattern.**
- Give the three families the Z3 charges 0, 1, 2 and couple them through the three Higgs arrows of the dP3 quiver (18-field phase). The Yukawa matrix is then a Z3-circulant: Y_ij = v_((i+j) mod 3).
- The masses then come out as the discrete Fourier transform of the three Higgs values. In the √m form this is exactly the Koide–Brannen shape: √m_k = μ(1 + a cos(δ + 2πk/3)).

**Fit to the measured masses** (post-data: Koide 1981, Brannen 2006):

| Sector | Amplitude a | Phase δ | Koide Q |
|---|---|---|---|
| charged leptons (pole masses) | 1.414201, vs √2 = 1.414214 (9e-6) | 0.222230 (mod 2π/3), vs 2/9 (3e-5) | 0.666661 |
| up quarks (at M_Z) | 1.82 | — | 0.888 |
| down quarks (at M_Z) | 1.58 | — | 0.748 |

- The charged leptons fit the circulant with round constants; the quarks do not.
- D1823 had already found that a phase of 2/9 in radians cannot come from any finite symmetry and needs a continuous quantity.

**Status.**
- This is a known empirical relation, so it is no evidence for our model.
- What is new is the structural link: 0, 1, 2 → the Z3 at ρ → three Higgs arrows → a circulant → the Koide shape.
- **Caveat:** a circulant Y gives masses linear in the Fourier components. The √m form needs a squared structure (Y = M Mᵀ with M circulant, or a seesaw-type square).
- **As a rail,** the lepton circulant (a = √2, δ = 2/9, scale from m_τ) would swap the two lepton flavour knobs for two postulated constants. That is a postulate, not a derivation. It would need its own lock, and ideally a source for √2 and 2/9 in the geometry.

## C293 — the tree that grows from the centre: the quiver's duality tree is the Markov tree (exact math, exploratory; 2026-12-01)
Danny 10:02: the 0-1-2 centre builds up into a tree. Along each line from the centre outward we should see the strings and the rolling geometry, and with them the primes, the golden and silver ratios and the other classic sequences.

**Facts (computed in c293_markov_tree.py; literature as cited).**
- The C³/Z₃ point is the centre the quiver sits on. Seiberg duality on one node of its three-node quiver changes one rank: x → 3yz − x.
- Starting from (1, 1, 1), that move grows a tree whose every node solves Markov's equation x² + y² + z² = 3xyz. The ranks are Markov numbers, which are the exceptional collections on P²:
  - Cachazo–Fiol–Intriligator–Katz–Vafa, hep-th/0110028;
  - the "duality trees and walls" of Franco–Hanany–He–Kazakopoulos, hep-th/0306092.
- What lies along the tree (51 triples below 10⁷):
  - **Fibonacci branch:** 1, 2, 5, 13, 34, 89, 233, 610, 1597 (every other Fibonacci number). Each step grows by 2.61798, approaching φ² = 2.61803. The **golden ratio** sits on this branch.
  - **Pell branch:** 1, 2, 5, 29, 169, 985, 5741. Each step grows by 5.828426, approaching (1+√2)² = 5.828427. The **silver ratio** sits on this branch.
  - **Lagrange numbers** √(9 − 4/m²): m = 1 gives √5 (golden), m = 2 gives √8 = 2√2 (silver), m = 5 gives 2.9732, and so on, closing on 3. These are the "most irrational" numbers, in order.
  - **Primes** are everywhere along it: 2, 5, 13, 29, 89, 233, 433, 1597, 2897, 5741, 7561, … (37 % of the Markov numbers in range). Whether there are infinitely many is an open problem. No significance is claimed.

**Reading.**
- Danny's tree is a real mathematical object attached to our centre point. Golden and silver are its two outermost branches, and the ranks along each line are where the primes and sequences show up.
- This is the "rolling geometry" read on the quiver. The modular group SL(2,Z) behind it is the same group whose fixed points ρ (order 3) and i (order 2) are where our inflaton stops and our dark-energy thread settles.

**Open.**
- The scales in our UFE do not sit on golden or silver powers (C195/C196: the spiral pitch is √Vol).
- If the tree enters the physics, it is through a duality cascade at the point (unequal ranks from fractional branes). The engine does not have that yet; it would be a new unit under its own lock.

## C295 — the lepton circulant rail (R1a; PREREG C295, deviation D1; 2026-12-01)
- **Result: PASS.** With the rail on and the two lepton knobs off, the score stays 12, Φ stays 34.948 and the lepton masses stay IN.
- **Adopted on the lead.** The lepton masses now come from √m_k = μ(1 + √2 cos(2/9 + 2πk/3)): two knobs become two postulated constants, labelled post-data.
- **D1:** the U55 knob-window light now reads the rail's lepton pair when the rail is on.

## C297 — b–τ unification at M_PS (PREREG C297; 2026-12-01)
**OUT, as predicted.** y_b/y_τ at M_PS = 0.714 (it would be 1 for PS equality), and it barely moves with tan β.
- knob_btau stays. A Clebsch factor or a large threshold correction would be needed.
- **No standard lead:** Georgi–Jarlskog factors act on the second family, not on b/τ.

## C298 — does the lepton circulant fix θ12? (PREREG C298; 2026-12-01)
**REJECT, as predicted.** TM2 (the Z3-invariant column) gives sin²θ12 = 0.341, which is +3.1σ. The neutrino side must break that direction, and knob_pmns12 stays. TM1 fits at 1.2σ but does not come from Z3.

## C299 — the Cabibbo angle from a texture zero (PREREG C299; 2026-12-01)
**ADOPT.** θ12 = √(m_d/m_s) = 0.2243 against 0.2251 (−0.36σ), with the score and Φ unchanged.
- knob_ckm12 is retired; the texture zero is a postulate of the lock-and-key kind.
- Flavour knobs on the lead: 14 → 11 (C295 took 2, C299 took 1).

## M6 — law discovery benchmark: the AI Feynman equations (sieve/discover.py; 2026-12-01)
- **Setup:** 119 equations, with formulas and variable ranges from the PMLB metadata. 600 sampled points each (no noise), split 75/25. The cheapest solver runs first: a monomial log-linear fit with snapped exponents and constants. If that misses, gplearn genetic programming runs (population 600, 12 generations, 30 s cap).
- **Result:**
  - **36 of 119 recovered exactly** (sympy-equivalent to the truth), 30 %;
  - 40 reach R² > 0.9999;
  - 47 reach R² > 0.99.
- **Reading:** the monomial path finds the product-of-powers laws. Sums, square roots of sums, exponentials and trigonometric forms are mostly missed by the short GP. Published modern methods reach roughly 20–70 % exact on this set, so this sits in the low-middle.
- **Next upgrades** (not run): the AI Feynman tricks (separability, symmetry and dimensional reduction) before GP, and a longer GP budget.

## R3 research note — the μ-term and Z in the sequestered LVS (literature, 2026-12-01; no computation)
- **Source:** Aparicio, Cicoli, Krippendorf, Maharana, Muia, Quevedo, arXiv:1409.1931, §3.3.4.
- **Kähler (Giudice–Masiero) route** (their Eq. 3.25): μ̂ = (m_3/2 Z − F̄ ∂Z)(K̃_Hu K̃_Hd)^(−1/2).
  - For D3-branes at a singularity, μ̂ is of order the gaugino mass M_1/2 ≈ c m_3/2 (m_3/2/M_P) [ln(M_P/m_3/2)]^(3/2), with an O(1) coefficient z.
  - Bμ̂ scales like the soft scalar masses squared.
  - The flux-induced μ vanishes for D3-branes at singularities.
- **What this means for knob_zGM = 6.4:**
  - Our Z is the coefficient of the H_u H_d Kähler term that sets the volume modulus's decay to Higgs pairs. That decay dilutes the axion dark radiation; see also Cicoli–Conlon–Quevedo 1208.3562 and Higaki–Takahashi.
  - The literature takes z = O(1) as natural and gives no mechanism for z ≈ 4–6.
  - With the quiver's three Higgs arrows the requirement drops to about 3.7 (computed earlier today). That is still above natural.
- **Status:** calculated but not explained. The knob stays. A large z would need either several light Higgs pairs (the dP3 phases with more arrows) or a desequestered Kähler term. Each would be its own lock.

## C300 — the dark-energy thread without knobs (R2; PREREG C300; 2026-12-01)
**REJECT, as predicted.** The thread on its own sits at ΛCDM (w0 = −1), and the DESI, drift, sound and coupled lights flip. The w0/wa knobs stay. The thread needs a steeper late potential or the DE–DM coupling to reach the thawing data.
- **M6 v2 (11:30):** after adding cheap solvers ahead of GP (transforms of y: y², √y, 1/y, log y; sums of two monomials), the law-finder recovers **42 of 119 exactly (35 %, up from 36)**, with 47 at R² > 0.9999 and 52 at R² > 0.99.

## C294 — the full CMB spectra (PREREG C294 + D1/D2; slow run, 2026-12-01)
**EDGE, as predicted.** Δχ² = 8.57 against ΛCDM on Planck 2018 plik-lite TT/TE/EE.
- The pull is n_s = 0.976 against Planck-only 0.965. The thread's w0/wa actually help (with w = −1, Δχ² = 12.65).
- The dN_dark robustness read (Δχ² 1803) is unphysical and is recorded as a likely CAMB setting failure.
- **Next likelihood upgrade:** Planck+ACT DR6 spectra, where n_s ≈ 0.974.

## C301 — the neutron dark branch, by the model's own physics (PREREG C301; 2026-12-01)
**Adopted.**
- knob_n_dark is retired: C176's closed leak forbids n → dark.
- J-PARC's electron-counting beam value (877.2 ± 4.1 s) is added and is IN.
- NIST's proton-counting value goes EDGE (pull −2.6). The lead score goes from 12 to 16, honestly.
- Knobs: 27.

## C302 — threefold growth from the 0-1-2 centre (PREREG C302; 2026-12-01)
- **Part A, fact:** the C³/Z₃ action term is the closed 0 → 1 → 2 → 0 loop. Its charges sum to 3 ≡ 0, and it is the one invariant ε_ijk X^i Y^j Z^k.
- **Part B, MISS:** 0 of 8 derived energy stages sit on threefold Vol steps (chance gives 0.67). The threefold symmetry sets which couplings exist, not where the energies fall.

## C303 — torus out/in mirror through the Higgs centre (PREREG C303; 2026-12-01): MISS
- **Centre v:** 0 of 11 stages pair up as mirrors (p = 1). The closest pair is reheating × dark recombination, 0.35 in ln, right at the limit.
- **Centre m_h:** 1 pair, dark decoupling × dark recombination (p = 0.35).
- **Post hoc:** Planck × dark energy would mirror through about 2.4 TeV (the known TeV²/M_P coincidence). This is not a derived stage.

## C304 — stages charted from the dark proton (5.28 TeV) outwards (PREREG C304; 2026-12-01): MISS
- **Mirror pairs:** 1, dark decoupling × proton (p = 0.36).
- **Golden/silver/whole-number unfolding ratios:** 1 of 10, reheating → string scale at 1.630 ≈ φ (p = 0.56).
- **Overall:** chance level on both parts.

## C305 — closed loop: (∞) + 0-1-2→3 action + Z₃ vortex = the masses (PREREG C305; 2026-12-01): MISS
- The tree |∂W|² term, plus the regularised CW sum over all modes with self-consistent logs, plus Z₃-neutral terms, is iterated to a fixed point.
- There is one unique fixed point, v_D = v (r = 1), which puts the dark proton at the proton mass instead of 5276 GeV.
- **Diagnosis:** every symmetric piece returns the symmetric point. The wall asymmetry (r = 5.8e5) needs one external seed, dark_mismatch.

## C306 — dark seed = 3/Vol (PREREG C306, post-hoc; 2026-12-01): ADOPT on board survival
- With Δ = 3/Vol (−4% from the fit) the score stays 16 and no light flips.
- Wired as the rail `dark_seed_3vol`. The record switch waits for the C296 posterior on dark_mismatch.
- C306 D1: record switched (Danny 12:38). The board is flat for Δ across ×0.5–×2, so 3/Vol is allowed but not selected by the data. The lead is still 129 IN / 4 EDGE, score 16, with the dark proton at 5169 GeV.

## C296 — MCMC error bars (G37; 2026-12-01)
- 3200 samples, acceptance 0.28, τ ≈ 20 (indicative).
- Tight: g_s 0.1200 ± 0.0007, n_s 0.97619 ± 0.00002, r 1.83e-5.
- Wide: W0 10.0 (+0.7/−1.0), dark_mismatch 6.5e-5 (×2.3 either way), Vol 41.7k–46.8k (the record sits at the low edge).
- 3/Vol sits inside the dark_mismatch band: C306 condition met.

## C307: light bond from the wall separation (2311.10817 eq. 98; 2026-12-01): MISS, now a constraint
- Imported flux-induced mixing: χ ≈ 5e-9 (band 6e-12 to 4e-6). At that value dark-ion direct detection goes OUT, at 1.7e4 × the LZ limit.
- The data need χ ≲ 3.8e-11, so the space between the walls must be flux-poor (about 11× below the bulk average) or sit where the mixing cancels.
- The hand-set eps_D = 1e-12 stays. The flux search (G13) gets a new requirement.

## Jobs bug fixed (teething after the container restart, 12:45)
- A job killed mid-run kept its old output and its key, so it was treated as current and never rerun.
- validate() now clears the key, and kick() treats an output as current only if this key's run wrote it.
- T12 now checks killed_reruns.

## C308: the three bonds reverse-engineered from the observables (measurement, 2026-12-01)
Each bond was scanned with everything else held at the record. The window is where every light keeps its record state, on a grid of one step per decade.

| Bond | Allowed | Record | Lights that set the ceiling |
|---|---|---|---|
| Higgs bond λ_HD | ≤ 1e-4 | 3.1e-7 | U48 Higgs lace, U64 Higgs portal |
| Light bond ε | ≤ 1e-11 | 1e-12 | U68 direct detection, U48 photon lace |
| Neutrino bond θ² | ≤ 1e-20 | 6.3e-23 | U48 neutrino lace |

- No observable sets a lower limit on any bond.
- The joint λ_HD × ε grid is a box, not a diagonal: the data constrain each bond on its own and do not tie them together.
- The ties between the sides come from the theory, as "mixing = bond / mass gap" (for example θ_h = λ_HD v v_D/(m_hD² − m_h²)). The data do not show them.

## C309: O3 count by toric resolution (CYTools tool sieve/toric.py; 2026-12-01): NO VERDICT, the 72 retracted
- **Tool:** teeth 4 of 4 (including the quintic orientifold, 55 + 1 = 56); the host's Hodge numbers are reproduced; T13 is added to the tests.
- **Host x2 flip:**
  - O7 χ = 8 (two components);
  - O5-type fixed curves found (one non-empty, χ = 4);
  - O3 = 9 or 10 depending on the phase.
  - The total, about 21–22, fails the parity rule.
- **Deformation count:** 44 of 49 deformations are polynomial and 22 of those are invariant, so χ(Fix) ∈ {20 … 40}. The old "χ(Fix) = 72" is retracted.
- **Next:** find the fixed points numerically on an explicit invariant hypersurface.

## C310: every orientifold flip of the host, toggleable (Danny 13:00; sieve.toric scan; measurement, 2026-12-01)
- **Scan:** all 15 inequivalent sign flips of a723 (s ~ s·(−1)^w), 3 phases each, 31 s cold and cached afterwards.
- **Clean O3/O7 flips (no O5, the same in every phase, inside the deformation-count Lefschetz window):**
  - **x3 → −x3:** O7 χ = 92 (3 components), 4 O3. χ(Fix) = 96, inside the allowed 80–100.
  - **x2 x3 x4 x5 flip:** O7 χ = 4 (1 component), 24 O3. χ(Fix) = 28, inside the window.
  - **x3 x4 x5 flip:** no O7, 24 O3. Rejected for our model, which needs O7s for the D7 stacks.
- **The board's flip, x2 → −x2, is the inconsistent one:** it has an O5-type curve (χ = 4), its O3 count changes with the phase (9 or 10), and χ(Fix) = 21–22 is outside its allowed set {20, 24, …}.
- **Local D3 charge** (O7s carrying 4 D7s each), N_O3/4 + χ(O7)/4:
  - x3 flip: 1 + 23 = 24;
  - x2x3x4x5 flip: 6 + 1 = 7.
- **Next:** wire the flip as a board rail (host:x2 / x3 / x2345). The board must then rederive the D3 room, the O3 light and the D7 budget from the chosen flip.

## C309 D1: G60 closed. The board's host flip is the clean one; N_O3 = 4, O3 light IN (2026-12-01)
- **Index convention:** the engine counts coordinates from 0, so its "x2" is the weight-12 coordinate. On that flip:
  - O7 χ = 92 (3 components), no O5, N_O3 = 4 in every phase;
  - χ(Fix) = 96, inside the 80–100 window.
  - The broken flip found in the C309 run was the weight-2 coordinate.
- **Wiring:** field.n_o3_toric now feeds N_O3 into the dP3 host path. It takes the toric count only when the flip is clean (no O5, the same in every phase); otherwise N_O3 = −1.
- **Lead:** score 16 → 12; lights 129 → 130 IN, 4 → 3 EDGE (U36:O3_poles goes EDGE → IN).
- **Teething:** tests 12/12; the other candidates also read N_O3 = 4.
- **Correction:** the old "χ(Fix) = 72" was |χ(X)| = 2(h21 − h11), not χ(Fix).

## Full reset and upgrade pass (Danny 13:05, 2026-12-01)
- **Reset:** stopped the runner and its jobs, ran one full cycle, restarted the runner.
  - Controls 44 PASS, tests 12/12 PASS, all teeth PASS, no drift.
  - Lead: score 12, 130 IN / 3 EDGE.
- **Speed:** the slow CMB fit (C294 D3) now runs its two independent fits (ΛCDM and UFE) in parallel, one per core, so the wall time is about halved. The method and the results are unchanged.
- **G52:** every necessary condition is now met on the resolved host:
  - integral D3 charge: 1 + 23 = 24 for local SO(8), Whitney room 136;
  - a spin O7, so no Freed–Witten half-flux;
  - even multiplicities.
  - The full probe-brane parity test needs the D7 placement per divisor. sieve.toric now supplies every intersection number it needs.

## G22 (S8) reclassified as a data tension (2026-12-01)
- The dark wall recombines at T ≈ 0.84 MeV, so its acoustic damping scale (k_D ≈ 170/Mpc, c_lya) is about 100× smaller than the S8 scales.
- No dark-atom transfer function can move S8, so the CLASS install was stopped.
- knob_S8 (2.7%) sets the compromise between DES Y6 (0.789 ± 0.012) and Planck (0.832 ± 0.013); KiDS-Legacy (0.815, arXiv:2503.19441) sits between them.
- G22 is held by a data tension, not a missing derivation (like G57 for the neutron and G23/G58 for lithium-7).

## C311: walls × forces × senses web (readout, Danny 13:13; 2026-12-01)
- 56 links from the engine's dependency map: knob → light → force → sense.
- The walls never touch each other directly. Every crossing runs through the centre dials (W0, g_s, p):
  - the neutron–proton split, neutrinos, the weak/Higgs sector, electroweak unification, the dark photon and lensing all meet the centre;
  - dark energy and the data tensions meet only at the nuclei/Λ unit (U44).
- **Reading:** the centre is the hub. Deriving W0 (the flux solve, G13/G26) would act on every wall at once.
- The colour-band column is an analogy lens only.

## C312: dark-energy thread decaying into dark matter, one rate for two knobs (2026-12-01): MISS
- The locked direction (vacuum → dark matter) only makes the fit worse.
- The reverse (dark matter → vacuum, ξ = −0.11) moves the result from (−0.55, −1.26) to (−0.66, −0.51). That is closer to the data (−0.79, −0.79) but still outside the box.
- A constant-rate exchange cannot replace w0 and wa. The knobs stay.
- C312 follow-up (checked without a run): an exchange whose rate follows how ionised the dark side is still cannot vary at late times. The board keeps the dark ions at X_D = 0.989 (residual ionisation of the dark wall) through the whole dark-energy era, so the rate is flat there and the case reduces to C312's constant rate: a MISS. No new knob was added.

## C313: the braid, a two-axis helix thread (2026-12-01): MISS, as predicted
- **Teeth:** 3/3 pass; T14 added.
- **Result:** the winding unwinds, with the angular charge diluting as a⁻³ (≤ 0.03 turns survive) and the Z3 vortex never helping. The best setting reaches (−0.78, −0.40) against the data's (−0.79, −0.79).
- **Side finding:** the plain thread at amp 0.18 matches w0 = −0.787 by itself, with wa about 2σ low.

## C294 final (D3 slow2, 2026-12-01): Δχ² = 3.25, IN
- ΛCDM 587.59 against UFE 590.84; both converged (183 and 131 of 250 evaluations); 16 minutes with the two fits in parallel.
- It agrees with the fast board check (3.19). The earlier 8.57 was the stuck optimiser. G35 is closed.

## Close of the full pass (2026-12-01 13:35)
- **G47 closed:** the Status Paper is complete. Section 6 now holds the error bars (C296) and the CMB verdict (C294 IN), and the counts are updated. The Equation doc is updated and the Field Explorer is republished (version 4).
- **G35 closed:** CMB, Δχ² = 3.25 (IN).
- **Gaps:** 37 done (16 in writing + 21 on the board), 22 held by knobs, 3 open:
  - G19: waiting on data;
  - G52: K-theory, with every necessary condition met;
  - G57: neutron data tension.
- **Final teething (runner cycle):** controls 44 PASS, tests 13/13 PASS (T13 toric, T14 braid included), teeth all PASS, no drift. The cycle takes 43 s.

## C314: the model's gravitational-wave background, the returning waves (2026-12-01): PASS
- **Teeth:** 3/3 pass; T15 added; the run takes 3 s.
- **Spectrum:**
  - inflation 2.6e-20, flat, with a matter-era step above 0.6 Hz (the fingerprint of T_d);
  - reheating burst about 1e-11 at MHz (estimate);
  - dark snap 2.6e-23 at 0.24 Hz (estimate).
- **Detectors:** the model is far below NANOGrav and LVK, and no planned detector reaches it. The NANOGrav signal is astrophysical.
- **Strings switch:** at Gμ = 6.7e-7 strings would be excluded by 7–10×, which is consistent with Pati–Salam breaking before inflation (network inflated away).
- **Falsifier:** a primordial background ≳ 1e-17 anywhere from nHz to kHz.
- **C314 D1 stage map** (each stage of the unfolding leaves its own step in the returning waves, listed from high frequency to low):

| Stage | Frequency | Feature |
|---|---|---|
| Volume field decays | 0.61 Hz | the matter-era cutoff |
| Dark confinement snap | 0.24 Hz | |
| Top quark leaves | 4.5 µHz | step ×1.035 |
| Electroweak | 2.1 µHz | step ×1.037 |
| Bottom, charm and tau leave | 0.11 µHz | step ×1.044 |
| QCD (quarks bind into hadrons) | 3.7 nHz | step ×1.64, the largest, inside the pulsar-timing band |
| Pions and muons leave | 1.9 nHz | step ×1.07 |
| Dark atoms form | 0.11 nHz | step ×1.0005 |
| Electrons and positrons annihilate | 9 pHz | step ×1.10 |

## C315: onion layers as resonances (2026-12-01): MISS
- **Tests:** even cavity 4/8 (chance 5.0), ratio lens 3/8 (chance 3.0), harmonics 0/8 (chance 0.7); all Holm p = 1.
- **Reading:** the layers are set by the particle masses. The big gap (×5.3e4) is the desert between the dark/string layers and the Standard Model.

## C316: every knob-held gap measured and broken down (2026-12-01)
- 15 live knobs hold the 22 gaps:
  - 10 are sharp targets (the data pin them within ×1.5);
  - 4 are loose (Li7, zD, hid, mgD);
  - 1 is a placeholder (W0flux moves no light from 0.05 to 20).
- The q_up record sits on the upper edge of its window (1.100–1.113); the stored window was stale.
- One knob, the up-quark trio, holds 7 flavour gaps at once.

## C317: every knob measured layer by layer (2026-12-01)
Each knob's lights are placed on the stage of their unit's epoch.

| Layer | Knobs acting there |
|---|---|
| L1 string scale | tauY |
| L2 reheating and moduli decay | zGM, zD, MN3 |
| L3 electroweak | q_up, MN2, MN3 |
| L5 nuclei form | Li7, q_up (n–p split) |
| L6–L7 recombination and the late universe | S8, w0, wa, mgD, OmegaL |

- OmegaL and S8 take their unit's epoch label, not their own.
- At the record, eps_up, pmns12, hid and W0flux move no light at first order: their lights are thresholds (conditions), or the knob is a placeholder.

## C318: volume-field decay done fully (layer L2; 2026-12-01). Knob kept; two corrections adopted.
- The quiver's 3 Higgs pairs replace nH = 1, which lowers the minimum Z from 4.08 to 2.35. The squark/slepton channel is open but tiny (c = 0.082).
- The natural Z = 1 and Z = 2 break the matter asymmetry and the dark radiation, so Z ≳ 3 is needed. knob_zGM stays.
- Teeth pass (44 controls, T16). Rails nH_quiver and sfermion_channel are on for the lead.
- GAP_PLAN now groups the 25 open and held gaps into 8 root problems (R1–R8).

## C319: R5, the dark photon and hidden condensate at their natural values (measurement, 2026-12-01)
- **Massless dark photon** (the exact mirror of our photon): U57 plasma goes OUT. The collective dark-plasma instability exceeds the bound by 18.6 orders of magnitude (2411.11958, weaker form), so the dark photon needs a mass above the dark plasma frequency (window about 2.5e-6 eV to 0.1 GeV).
  - The mirror split (3/Vol) breaks only the Higgs sector, so nothing in the model gives the dark photon a mass.
  - **This is a real tension:** the model needs one extra ingredient here, for example a Stückelberg coupling of the dark U(1) to a closed-string axion.
- **Hidden condensate off:** U22 hidden_EFT goes OUT. The knob is needed.
- **Speed:** full board 3.7 s, re-evaluation 0.02 s (cached); C318 added no measurable cost.

## C320: did today's fixes move the other windows? (measurement, 2026-12-01 14:00)
Each knob was re-scanned on the board, holding every light except the stale CMB cache.

| Knob | Before | Now | What moved it |
|---|---|---|---|
| zGM | 5.07–10.0 | 3.12–7.89 | the C318 n_H = 3 correction; the whole window slides about 40% toward the natural O(1) values |
| zD | up to 0.081 | 1e-4 to 0.068 | the upper edge tightens |
| MN3 | | the record (8.71e12) and 9.07e12 both pass | the window shifts up slightly; the grid is too coarse (4.7% steps) to measure it better |
| tauY | 80.8–85.4 | 80.5–85.0 | unchanged within the grid |

**Reading:** fixing the particle content (counting the quiver's real Higgs pairs) moves the decay windows toward natural values. The flavour and hypercharge windows do not move, because they do not feed through the decay.
- **C318 follow-up:** the fast CMB check was rerun on the corrected N_eff (3.074; it was 3.097). Δχ² = 3.77, IN. The lead is back to score 12, with 130 IN and 3 EDGE.

## C321: R1 flavour ε as a flat-direction vev, ε = √(m_soft/M_s) (post-hoc; 2026-12-01): MISS, but the scale is right
- The rule gives 2.87e-3 against the window 3.18–4.26e-3. Only U55:knob_up goes EDGE.
- Closing it needs an O(1) coefficient λ = 0.46–0.82. The mechanism, from 1002.1790's vev-over-cutoff suppression, sets the order of magnitude of the flavour hierarchy from the soft and string scales.
- The knob stays until the coefficient is derived.

## C322/C323: R1 build, flavour from one quiver flat-direction coupling (2026-12-01)
- **C322 (locked forward test): MISS.** The same quartic operator cannot serve both sectors; their κ windows differ by a factor of about 25.
- **C323 (post-hoc): PASS.** With one κ = 0.088, quartic up and quintic down, both epsilons land in their windows and the board is unchanged. Changing κ breaks both sectors together.
- **Adopted** as the rail flavour_vev with knob_kappa: 27 knobs become 26. flatdir.py; T17.

## Paperwork pass (Danny 14:11, 2026-12-01)
- **Status Paper:** abstract updated (26 knobs, 8 root problems) and an "Afternoon results" table added (C305–C323).
- **Equation doc:** the flavour flat-direction term added; the knob counts set to 26.
- **Field Explorer:** republished (version 5).
- **UFE_DERIVATION:** regenerated.

## C324: explicit flux vacua on the host (R2 build, 2026-12-01): MISS under the aligned-ray approximation
- **Built:** fluxvac.py (LCS periods from the mirror, slow and fast solvers, teeth, T18) and the mirror data (h11 = 49 with 43 toric, χ = +72). Speed: 157k flux choices in 14 s.
- **Result:** along the Kähler-cone ray, κ_eff = 5.1e7 pushes every vacuum beyond the D3 room of 88, leaving 1 unphysical vacuum.
- **Wall:** a real answer needs the full 43-moduli solve plus the 6 non-toric moduli, and special flux lattices rather than random search.

## C325: is the dark plasma a liquid or a swarm? (R5, measurement from the board's own transport; 2026-12-01)
The dark-ion mean free path is λ = 1/(ρ σ/m), using U57's σ/m.

| Environment | σ/m | λ | λ / size | Regime |
|---|---|---|---|---|
| Cluster core (1000 km/s) | 1.6e-6 cm²/g | 2e6 Mpc | 7e6 | collisionless (swarm) |
| Dwarf core (30 km/s) | 1.6 cm²/g | 20 kpc | about 20 | near the boundary, still collisionless |

- In clusters the collisionless instability bound (2411.11958) does apply, so R5 stands. The dark photon still needs a mass, or some other screening.
- The same dark plasma moves toward liquid behaviour at low speed in dense small systems, and toward a swarm at high speed in clusters. Its state depends on the scale and the speed at which it is probed.

## C326: holographic dark energy, the 2D-boundary lens on R4 (2026-12-01): MISS
- For every c, wa > 0. The best case, c = 1.39, gives (−0.75, +0.25) against the data's (−0.79, −0.79).
- The future-horizon vacuum evolves the wrong way for DESI.

## C327: new data lights (2026-12-01)
- **U48 lensing_S8_KiDS:** KiDS-Legacy, S8 = 0.815 ± 0.018 (arXiv:2503.19441). IN.
- **U77, the model's gravitational-wave background** (gw.py), scored against the NANOGrav 15-year signal and the LVK O3 bound. Both lights IN.
  - Locked under C314; control c_gw added.
  - Registered in gates, sectors and epochs.
- **Lead:** 133 of 136 IN, 3 EDGE, score 12.

## C328: the dark photon mass from the dark plasma at its binding epoch (Danny 15:09; 2026-12-01): PASS, adopted (25 knobs)
- m_γD = ω_p of the dark plasma at dark recombination = 1.6e-4 eV. The board is unchanged.
- The window is wide, so this counts as a postulate retiring the knob. G39 (dark-wall small scales) now rests on no knob.

## C329: every knob on one 0-to-infinity ladder, p = ln x / ln 𝒱 (Danny 15:17; 2026-12-01): MISS
- 5 of 23 knobs on sixth-power rungs, against 5.1 by chance (p = 0.65).
- No shared ladder: the remaining knobs are independent numbers.

## C330: which knobs hang from the centre (Danny 15:19; measurement, 2026-12-01)
**Method.** Shift W0, g_s and p each by ±5% and refit every knob with the centre held. The elasticity is d ln(knob)/d ln(centre).

**Attached: 9 knobs, which move with the centre, mostly through the volume (g_s) and the soft scale (p):**

| Knob | W0 | g_s | p | Reading |
|---|---|---|---|---|
| κ | −0.34 | +8.2 | −7.55 | the data fix ε, so κ tracks m_soft (expected −7.8 from Vol^(−p)) |
| zGM | | −10.0 | | follows the volume |
| MN3 | | +4.6 | | |
| MN2 | | +4.5 | | |
| ckmd | | +5.7 | | |
| Li7 | | −1.5 | | |
| q_up | | +0.40 | | |
| q_down | | +0.43 | | |
| S8 | | −0.09 | | |

**Not attached: 14 knobs, which do not move with the centre:** B, OmegaL, W0flux, beta, btau, ckm13, ckm23, hid, nuCP, pmns12, pmns13, pmns23, tauY, zD.

**Reading.** The attached knobs are a fixed pure number times a centre-derived scale. Deriving each one means deriving that pure number. The unattached knobs are threads not yet tied to the centre at all.

## C331: balance points for the loose threads (2026-12-01)
- **Condensate:** PASS, adopted (24 knobs).
- **τ_Y:** MISS (44 against 83).
- **Dark energy:** MISS (it predicts m_ν3 below the oscillation bound).

## C333: dark-energy drift tied to the dark atoms' clumping (Danny 16:09; 2026-12-01): MISS
- The best case, ξ = −0.125 (dark atoms feeding the vacuum as they clump), gives (−0.66, −0.53) against the data's (−0.79, −0.79). That matches C312's constant-rate result.
- The thread itself is too soft to begin with. The knobs stay.

## C333 (recorded) and C334, the neutrino/neutron poll (Danny 16:09–16:10; 2026-12-01)
- **C333, dark-atom drift: MISS.** Best case (−0.66, −0.53), the same as the constant exchange.
- **C334 poll.** Each of MN2, MN3, nuCP, q_up, q_down and κ was nudged by ±5%.
  - None of them moves any of the last three EDGE lights: the LVS barrier, the NIST beam neutron lifetime (−2.62σ) and the scalar axion are unchanged.
  - The nudges flip only their own sector's lights: ν splitting and oscillation scale, the CMB through Σm_ν, the quark masses, n–p and the CKM.

## C335: the neutrino twist as a mirror, μ–τ reflection (Danny 16:15; 2026-12-01): PASS, adopted (22 knobs)
- sin²θ23 = 1/2 and δ = 270°, with the board unchanged. Against the data: δ is 0.1σ away and θ23 is 1.2σ away.
- DUNE and Hyper-K will test it.

## C336: mass-varying neutrinos for the dark-energy drift (2026-12-01): MISS
- With Ω_ν = 0.0015 the coupled fluid gives w ≈ −1 (wa about +0.04). Neutrinos are too light to drive the drift.

## C337: the hypercharge cycle from string loops, natural coefficients (R3 step 1; 2026-12-01): MISS by 11%
- τ_Y = 71.7 against the window 80.8–85.4.
- The window needs C_KK1 = 1.10–1.14 (natural). That puts the mechanism one O(1) loop coefficient from deriving τ_Y.
- Step 2 is the KK loop coefficient on the host's cycle.

## C338: scan of 14,226 candidate rules over every knob (2026-12-01): MISS
- 19 of 20 knobs hit, against 19.2 by chance (p = 0.82).
- Brute force fits anything and so proves nothing. Only rules locked in advance count.

## C339: each multi-light knob triangulated light by light (Danny 16:31; measurement, 2026-12-01)
Each light's IN range was scanned separately, and the crossing is where all of a knob's lights agree.

| Knob | Crossing | Record | Reading |
|---|---|---|---|
| w0 | −0.86 to −0.71 | −0.79 | 5 lights agree |
| wa | −0.95 to −0.63 | −0.79 | 4 lights agree |
| MN3 | 8.71 to 9.00e12 | | 3 lights agree; the record sits on the lower edge |
| zGM | 4.3 to 8.1 | | 2 lights agree |
| κ | 0.082 to 0.132 | | 2 lights agree |
| S8 | 0.0233 to 0.0306 | | DES, Planck and KiDS all overlap |
| q_up | about 1.113 | | the n–p split and the up window pin it tightly |

- Every multi-light knob triangulates: its lights agree on one common value, with no tension inside any knob.
- The crossings are the targets a derivation must hit.

## C340 — single-tie knobs: what each one is tied to (Danny 16:32)
Each knob outside the triangulated set (C339) swept x1/4..x4 on the lead (quiver_onehost_lbu), one at a time; recorded which lights flip and the IN range.
- Tied to one part: Li7 -> BBN Li7/H (2.52-5.04); beta -> birefringence (0.178-0.357); btau -> b/tau (1.30-2.07); ckm13, ckm23, ckmd -> CKM; pmns12, pmns13 -> PMNS.
- Pinned hard (any move flips): MN2 -> nu_split; OmegaL -> Omega_Lambda; tauY -> hypercharge D7, sin2w, alpha(MZ) (three lights, one knob).
- Tied to nothing (flat over x16): B, W0flux, zD. Honest label: unconstrained by the board — dead/placeholder knobs, not evidence.
Measurement only; no adoption. Data: cloud_runs_C58_C60/C340_single_ties.json.

## C341 — knob map: every knob followed to every part it reaches, probed at that part, grown to closure (Danny 16:35)
- **Built:** sieve/knobmap.py — per knob: lights it flips, lights it only moves, values it changes; a bisection probe at each part finds the exact edge factor and which light breaks first; the knob↔light web is grown round by round until nothing new joins. Teeth T21: the bisected btau edges (1.21, 2.22) sit within one grid step of the C340 sweep (1.30, 2.07). 22 dial knobs × (4 probes + 2 bisections).
- **Clusters (closure):**
  - Expansion/neutrino web — 6 knobs (w0, wa, zGM, MN3, MN2, zD) reaching 28 lights; closes in 4 rounds.
  - Flavour web — 6 knobs (κ, q_up, q_down, ckm13, ckm23, ckmd) reaching 6 lights; 3 rounds.
  - Neutrino mixing — pmns12 + pmns13 share the PMNS light.
  - Islands (one knob, own lights): Li7, OmegaL, S8 (three lensing lights), beta, btau, tauY (three electroweak lights), B.
  - 100 of 136 scored lights are reached by no knob at all: they are set by derived/rail quantities only.
- **Edges (factor from the record where the first light breaks):** tightest — MN3, w0, wa, zGM, q_down ±1%; q_up, OmegaL ±2%; tauY −4%/+3%. Loosest — ckmd ×0.25/×3.96, beta ×0.64/×1.56, Li7 ×0.60/×1.40.
- **The three "flat" knobs of C340, probed wider:**
  - B: reaches U61 IGMF only; window 7.1e-16 – 1.0e-9 G (six decades; both ends are the IGMF bounds). Bounded, not measured.
  - zD: moves 7 lights (moduli split, BBN, Neff, LVK, portal) but flips none down to 0; upper edge 0.082 (moduli split). Upper bound only.
  - W0flux: reaches nothing. In code it is an on/off stand-in that declares U36 W0_explicit met (gap G26); its value is never read. Its real home is the multi-moduli flux solve (C324 wall). Labelled: placeholder switch, not a knob.
Measurement only; no adoption. Data: cloud_runs_C58_C60/C341_knobmap.json.

## C342 — weave, twist, and the coupled-dark-energy route (Danny 16:38)
- **Weave:** 21 knob pairs share lights. Strongest threads: w0–wa (12 shared lights, all dark-energy/expansion), zD–zGM (7: BBN, Neff, decay split, LVK, portal), κ–q_down and κ–q_up (quark masses), MN2–MN3 (ν split), MN3 to w0/wa/zGM through the CMB spectra.
- **Twist (all 22 knobs moved together, 300 Latin-hypercube points inside each knob's C341 window):** 0 clean points (the ±1% knobs compound); the margins of U39 lvs_barrier (1.858) and U43 neutron_lifetime_beam (0.271) did not move at all at any point; U63 scalar_axion stayed EDGE. Knobs cannot reach the last three.
- **Coupled DM↔DE (PREREG_C342_COUPLED_CROSSING, locked):** to make the board's dark energy a non-phantom field by a coupling needs |β| ≥ 0.775 vs the Planck bound 0.066 → MISS (RESULT_C342). Data: C342_weave_twist.json, C342_coupled_crossing.json.

## C343 — the stepper: place → twist → connect → contain, stepping until a pass changes nothing (Danny 16:41)
- **Built:** sieve/stepper.py. Places probe knobs on every input wire of a light's unit (local scale factor) plus every board knob that reaches it; twists them (coordinate + paired rotations) toward IN with every other IN light held; connects each wire fix back to its global source and re-spins to show the price; contains the fix by bisecting each knob's window. Every step toggleable (STEPS). Wire knobs are diagnostics, never adoptions. Teeth T22: wire factor 1 = board exactly; b_tau broken on purpose (×1.6, OUT) is stepped back IN.
- **On the last three:**
  - lvs_barrier: closes locally (r at U39 ×0.25, m32 at U39 ×16). Connected globally: r ×0.25 breaks the CMB spectra and the light stays EDGE; m32 ×16 closes it but breaks 6 (soft scale, moduli decay, W0 window, Higgs tanβ, stability, CMB). No consistent fix.
  - neutron_lifetime_beam: nothing on the board moves it (no wire, no knob). The model's lifetime sits with the bottle measurements (pull +1.69) and the JPARC beam (+0.76); the NIST beam (−2.62) disagrees with the bottle data itself.
  - scalar_axion: closes locally only by reading w0 ×0.25 at U63 (w0 ≈ −0.2); connected globally it breaks 6 dark-energy lights (sound, drift, coupled, DESI, growth, CMB).
- Verdict: the stepper does not close them; each closing is local and costs 6 lights when connected. Data: C343_stepper.json.

## C344 — attach every string, bug sweep, and the inflation branch on the host's own numbers (Danny 16:45–17:02)
- **Attach (sieve/stepper.attach):** every board value hung on the input wires of the three EDGE lights in three ways (replace, times, over), plus a chance control of random numbers on the same span. U39: 2806 tries, hit rate 6.5% vs control 11.8%; U63: 30% vs 44%; U43: 0 of 2761 (nothing feeds it). No attachment beats random numbers: no hidden string. Data: C344_attach.json.
- **Bug 1 (probing tools):** the CMB light shows EDGE when its cache key does not match the inputs (= not yet computed). knobmap/stepper/attach counted that as broken. Fixed: pending(e). C341 re-run (v1 kept as C341_knobmap_v1.json): the 6-knob expansion web was mostly this artifact — it splits into w0–wa (11 lights), zD–zGM (12), MN2/MN3; edges widen (w0 −5%/+1%, wa −8%/+15%, zGM ×0.47 to ≥×4). C342 twist "0 clean" and C343 connect lists contained the same artifact; their conclusions on U39/U43/U63 are re-stated below.
- **Bug 2 (speed):** stepper probes re-keyed every unit's memo, so the whole board recomputed per probe. Per-unit memo context (core._uctx) + one dials call per state: 0.10 s → 0.0056 s per probe (18×); identity and after-wrap board checks pass.
- **Bug 3 (field.py reheating):** loopblowup used the blow-up modulus mass for N* but 0.866 H for T_rh (the C234 fix was applied in one of two places). One rule now. Record board unchanged (score 12, same 3 EDGE); T_rh 5.1e7 → 1.5e12 GeV.
- **Bug 4 / derivation (PREREG_C344_LOOP_SELFCONSISTENT, post-hoc labelled):** the loop-blowup branch used the paper benchmark φ* = 0.06 N^(7/22) (2403.04831 / 2604.07288 eq. 28–29: W0 = 2, Vol ≈ 1e4, λ = 1). On the host's own numbers r = 2V0/(3π²A_s), V0 = β g_s W0²/(8π Vol³), β = (3/2) a^(-3/2) λ (ln Vol)^(3/2). Teeth: benchmark reproduces the paper's r = 1.77e-5. Rail loop_selfconsistent (+ loop_lambda, loop_a), off by default.
  - dP3 cycle (λ = 0.192), a = 2π: r = 1.36e-7, q = 0.553 → U39 lvs_barrier IN, nothing else broken (CMB pending).
  - a = π: q = 0.929 IN. a = 2π/3, or λ = 1: q = 1.26 EDGE.
  - Assumptions: inflaton cycle is a dP3; a = 2π. Not adopted until the CMB fit at the new point lands.
- **Neutron beam and scalar axion:** unchanged (nothing reaches U43; U63 needs the phantom crossing, C342 coupling MISS).
- Tests: T23 added (benchmark r, pending rule, reheating rule). 22/22 PASS.

## C344 (adoption) — loop_selfconsistent adopted: LVS barrier IN (2026-12-01 ~17:08)
- PREREG_C344 outcome rule met: q = 0.553 ≤ 1 with every other light IN; CMB recomputed at the record's exact inputs (ns 0.97583, r 1.36e-7, Neff 3.0693): Δχ² = 3.458 (record before 3.773) → IN.
- Record now: 134 of 136 IN, 2 EDGE (U43 NIST beam lifetime, U63 scalar axion), 0 OUT. Labels: dP3 inflaton cycle and a_φ = 2π are POSTULATED. Pre-adoption state kept as C191_fitall_quiver_onehost_lbu_pre_C344.json.

## C345 — system balance and the one-engine front door (Danny 17:06–17:10: "an engine that can solve any equation")
- **Jobs:** at most as many heavy jobs as cores, in priority order (record CMB → explorer → MCMC → slow CMB); the slow CMB job keys on its own code blocks only.
- **CMB speed:** the ΛCDM reference is reused (it does not depend on UFE inputs); fits warm-start from the last best point; every likelihood point ever computed is kept in cloud_runs/cmb_memo.jsonl and shared by all fits. Record refit 542 s → 114 s (44 evaluations), before the memo.
- **Probes through the full engine:** stepper evaluations now run through core.evaluate with wire/glob hooks, so rails (and intake equations) apply; dials cached per state. 0.0044 s per probe; identity and board-after checks pass.
- **Front door (sieve/intake):** new stage F5 — with the equation's rail on, every light still not IN on the lead is stepped (place → twist → connect → contain). An equation goes in and comes out examined, refit, decided and stepped: 9 s end-to-end on the dry spec C286_reentry.
- **Repo sync:** the runner's sync now mirrors the derivation log and every C-numbered result (< 2 MB) to the repo; no hand copies.
- **Tests:** T24 (every engine file compiles), T25 (CMB memo exact), T26 (the whole front door end-to-end).

## C346 — multi-axial probe: every direction, in and out, all knobs at once (Danny 17:13)
- **Built:** sieve/axes.py. Jacobian of all 136 scored margins against ln(every knob) → SVD → principal axes (each a combined direction through all knobs, ranked by how hard the board pushes back); each axis walked outward and inward by bisection to the first light that breaks. 21 knobs, 7 s per full run. Teeth T27: a one-knob axis lands on that knob's own C341 edges (btau ×0.738 / ×1.354, exact).
- **Read-out (record of C344):** rank 16 of 21. Stiffest axes are pairs — w0+wa (expansion lights), MN2/MN3 (ν split vs oscillation scale), q_up/q_down (n–p split) — each a few % either way. B and zD free to ×4 both ways along their axes; zGM free inward. btau, ckm13, ckm23, pmns12, pmns13 show zero stiffness because their lights are pass/fail (no margin), but they still break at their own edges (~×1.2–1.35).
- **On its own:** knobmap and axes are now background jobs keyed on engine code + record state, so every change to the engine or the record re-maps every pole automatically (priority after the record's CMB light).

## C347 — the cube: split, flip and turn the light beam; find where the halves meet; twist back (Danny 17:17–17:20)
- **Built:** sieve/cube.py. Sides: VISIBLE (board knobs), DARK (dilations dD_p/e/a/h/ν, ξ_D, κ_D, ε_D, λ_HD, θ²_D, Λ_D ratio, zD), CENTRE (Vol, W0, m32, g_s). Moves on the dark strings (through core.glob, after the field is built): S fold (dark = visible copy), F flip (x → 1/x through the visible), T turn (sign of the dark asymmetry), all compositions to depth 2. Per orientation: the board, the MIDDLE (lights both halves reach), centre-attached lights, shells grown outward from the middle, axes rank, and a full refit with every free dial (the twist back). Teeth T28: I = record, FF = I, SS = S, TT = I. 78 s for all orientations; runs on its own as a job.
- **Record (I):** middle = 7 lights — S8 lensing (DES, KiDS, Planck), volume-field decay split and order, dark-photon kinetic mixing, LVK gravitational waves; strings in the middle: Vol, m32, dD_p/e/a, ξ_D, ε_D, Λ_D ratio, knobs S8/zD/zGM. 29 lights visible-only, 12 dark-only; shells 7 → 48 → 12. Neither EDGE light (NIST beam, scalar axion) is in the middle: both are neutral to the split.
- **Moves:** 5 distinct shapes. S and F break 14 lights (dark amount, dark condensation, extra radiation, Ω_m, lensing, self-interaction, clusters, cores, Higgs portal, Lyman-α) and the refit cannot twist them back; T breaks dark amount and Ω_m, also not recoverable. The record is the only orientation that holds: the dark side must be heavier (dD_p ≈ 5.5e3) and colder (ξ_D = 0.2) than the visible — the mirror is broken by the data, not by choice.
- Labels: measurement; nothing adopted. Refit holds the moved dark strings fixed (the move), so it twists only the visible and centre dials.

## C348 — string census: every board value, root, inverse, product and ratio, tried as the string behind every knob (Danny 17:23–17:24)
- **Built:** sieve/census.py, vectorised over all pairs (≈ 500 values → 500k candidate strings per knob, 9 s for all 21 knobs). Circular strings excluded (any value the knob itself moves, and dials carrying the knob). Chance control: the same census on board values scrambled by ×[1/10, 10]. The simplest in-window candidates are put on the board in the knob's place and kept only if every light stays IN. Teeth T29 (planted product found; chance count = list count). Runs on its own as a job.
- **Result:** hits sit at the chance rate for every knob (enrichment 0.56–2.3; the top ratios, Ω_Λ ×2.3 and q_up ×2.2, come from board values clustering near order one, not from a single string). Every knob has hundreds to tens of thousands of in-window strings that pass the board — so a number of the right size proves nothing here. No knob is closed by the census; its lists are candidates that each need a physical reason.

## C349 — del Pezzo cycles on the host: the inflaton's dP3 exists (Danny 17:26: run it toward the derivations)
- Locked PREREG_C349 + deviation D1 (Riemann-Roch χ(O_D) = (2D³ + c2·D)/12; test case P11169's P² — the teeth caught the wrong lock statement).
- Host, all 3 phases: dP3 ×4, dP1 ×3, dP7 ×1 toric divisors. The C344 dP3 postulate now has a geometric source; any host dP keeps the LVS barrier IN (q 0.52–0.73).
- Still postulated: which dP3, a_φ = 2π, the diagonal basis. T30 added. Record unchanged (134/136).

## C350 — the instanton exponent, rotated through every orientifold (Danny 17:37)
- Locked PREREG_C350. Board flip: O7 on divisors 3, 6, 12; the host's dP3s 4 and 9 sit off the O7 → O(1) E3, a = 2π (supported by topology); dP3s 6 and 12 are O7 components (χ = 6) → D7/gaugino sites (a = 2π/N). Every one of the 15 flips leaves ≥ 2 dP3 off its O7. Not checked: flux lifting of zero modes, E3–O7 intersections. T31 added.
- With C349, both inflation assumptions of C344 now have a geometric source; what stays postulated is which dP3 (4 or 9) carries the inflaton.

## C351 — full multi-moduli flux solve (43 toric moduli at LCS): MISS (Danny 17:45)
- PREREG_C351 + D1–D2. fluxmm.py (batched Newton, BLAS κ contraction, all finite-difference columns in one call; teeth T32 vs fluxvac to 5e-16 and a 3-modulus derivative check to 5e-10). 1631 flux pairs (tadpole ≤ 88): 18 converged, all unphysical, 0 inside the Kähler cone. The LCS tadpole problem (κ ~ 2e7 at the cone tip). W0 stays fitted; W0flux stays a switch. RESULT_C351.

## C352 — the onion ladder: everything from the centre, tied within each level and across all levels, beginning to end (Danny 18:21)
- **Built:** sieve/onion.py. Levels = the board's temperature rings (R1 Big Bang … R6 today); 88 strings (every dial of the field and every knob) moved through core.glob; ties within a level (components), threads across levels, and per level what each light hangs on. Teeth T33. 9 s. Job.
- **Read-out:** Vol and m32 are the only strings that run from the first ring to the sky today (all six levels). Per level: R1 29 lights (13 on the centre, 2 on knobs: τ_Y); R2 18 (4 / 5: MN3, β, zD, zGM); R3 28 (13 / 11: the flavour knobs); R4 21 (7 / 4: Li7, Ω_Λ, q_up, q_down); R5 16 (1 / 4: S8, w0, wa); R6 24 (4 / 10). The knobs enter mostly at R3 (particles/flavour) and R6 (today's sky); the Big Bang ring is almost all derived. The NIST beam (R4) and scalar axion (R6) are the only not-IN lights.

## C353 — tie each level to the centre, walk level to level, watch the axes turn and flip (Danny 18:24)
- **Built:** sieve/onion.turning (runs with every onion job). One Jacobian of all 136 margins against 37 strings (centre, dark, every knob, the long threads); per level an SVD (its own main axes, oriented by the volume); between levels the turn angle of the main axis, and whether the level's lean on the centre (sum of its margins' response to Vol, m32) changes sign. 6.6 s.
- **Main axis per level:** R1 Big Bang → τ_Y (hypercharge); R2 first fracture → the heavy neutrino MN3; R3 particles → MN3 against MN2 (the neutrino split); R4 nucleons → seq_power (how soft masses fall with the volume); R5 atoms/dark wall and R6 today → dD_p, the dark proton.
- **Turns:** R1→R2 90°, R2→R3 43°, R3→R4 90°, R4→R5 90°, R5→R6 2° (the late universe keeps one axis: the dark proton). The lean on m32 flips sign twice (R1→R2 and R3→R4); the lean on the volume never flips (positive at every level).
- Sensitivity directions of the board, not dynamics; measurement only.

## C354 — all pole maps in one container (Danny 18:26: fastest)
- sieve/poles.py runs knob map → axes → cube → census → onion → turning in one process on one shared engine (memo carried across maps); one job ('poles') replaces five. Timing: 8.4 + 3.4 + 31.8 + 1.6 + 3.5 + 0.5 = 49 s, against ~2 min as separate jobs; 97% of board points reused (62,485 of 64,428 calls in the first two maps). Full suite 32/32 PASS (T9 prize suite 7/7 checks PASS, evidence only).

## C355 — every number, every direction: universal scale toggles (Danny 18:31)
- core.evaluate(scales={name: f}) scales ANY number in the engine: a field dial (after the field is built) or any unit output (where it is computed, so every reader downstream sees it); f < 0 flips a sign; the record can carry toggles as 'scale:<name>' keys. Teeth T34 (identity, output reaches readers, record toggle = call, board restores).
- sieve/scales.py (inside the poles container) walks every number that a deeper unit reads up and down to its first break. Onion speed-up: 224 leaf outputs (read by nothing) skipped; 125 numbers probed in ~20 s. 36 are pinned, 89 free over ×1/4–×4. Tightest (±2%): α_s, dD_p, κ_D, n_s, the Higgs parity, mp_scale and sin²θ_W (±4%); Vol −4%/+16%, m32 ×0.66–×1.38.

## C356 — rigorous numbers by layers (Danny 18:31–18:32)
- sieve/rigorous.py on python-flint ball arithmetic: prove_positive(f, a, b) proves an inequality on a whole interval, coarse layer first, splitting only the undecided pieces; zeros_on_line(T) proves sign changes of Hardy's Z. Teeth T35 (x − sin x > 0 on [0.01, 2] proven; exactly 10 zeros to T = 50).
- Up to T = 200: 79 zeros PROVEN on the critical line; the Riemann–von Mangoldt count is 79.2, so every zero up to 200 is on the line (closing that count rigorously needs Turing's method, not built). Evidence for RH up to T = 200, not a proof. The Navier–Stokes self-similar blow-up search is not built yet.

## C357 — the geometry ladder: from the one centre point out to the whole shape (Danny 18:37)
- sieve/ladder.py reads the host's toric polytope from its single interior point (the centre) outward. Host: 16 strings from the centre (lattice points = divisors); 8 points, 20 lines, 21 faces (18 triangles, 3 squares), 9 cells (5 tetrahedra, 2 five-cornered, 2 six-cornered). Mirror: 9 points, 21 lines, 20 faces (14 triangles, 6 squares), 8 cells — the same ladder turned inside out (dimension d ↔ 3 − d), checked exactly. Any host by toggle. Teeth T36 (quintic = 4-simplex 5/10/10/5).
- Not yet wired: other dimensions of the ladder (2D polygons → elliptic curves, 3D polyhedra → K3, 4D → our threefold, 5D → fourfolds) and the link from each string to the lights it feeds.

## C358 — the onion by states of matter: the axes turn at every change of state (Danny 18:39)
- sieve/onion: toggle RINGS = 'phases' (P1 strings/inflation, P2 reheating plasma, P3 electroweak plasma, P4 electromagnetism on/quark-gluon plasma, P5 quarks bind (QCD), P6 nuclei/e⁺e⁻ (no lights with their own temperature there; BBN lights sit at the P5 edge), P7 plasma → neutral gas/atoms, P8 today).
- Every change of state P1→P2→P3→P4→P5→P7 turns the main axis by 90°; the axis reverses (relative to the volume) at the last three: electromagnetism switching on, quarks binding, and atoms forming. The lean on the volume flips at P3→P4 (to −0.03) and back at P4→P5; the lean on m32 flips at P1→P2 and P4→P5. From atoms to today the axis holds (1.8°): the dark proton. Sensitivity directions, not dynamics.

## C359 — whole-engine speed pass (Danny 18:42)
- Tests: the 35 tests are independent, so they now run on every core at once, longest first (from the last run's timings): 45 s → 17.4 s wall, 35/35 PASS.
- Controls: the 45 controls run on every core at once (each still cached on its own source): 4.4 s, 45 PASS.
- Already in place from this evening: probes 0.1 → 0.004 s (memo per unit, dials cached per state); one pole container (2 min → 49 s, 97% memo reuse); CMB refit 9 → 2 min (ΛCDM reference reused, warm start, shared likelihood memo); flux equations 10× / Newton 6.5×; jobs capped at the core count in priority order; the scale map skips 224 leaf numbers.
- Left as they are (bound by the physics code, not by the engine): CAMB spectra (~2 s each, memoised), the slow CMB robustness job, the cube's refits (~6 s per orientation).
- C359 second pass: the cube's distinct orientations run on every core and merge (48 s → 23 s, results byte-identical to the serial run). Tried and reverted: teeth across candidates in parallel was slower (8.9 s → 11.2 s; the candidates share in-process caches) - kept serial (5.4 s warm).
- C359 third pass: the runner now starts background jobs after its own controls/tests/teeth (they were starving the checks). Full cycle 114 s → 61 s (tests 47 → 13.5 s, controls 9 → 2 s). Pole container 45 s with 97% memo reuse (180,495 of 186,816 calls). Lead after the cycle: 134/136 IN, χ²/dof 1.25 (p = 0.18), n_eff 9.

## C342 correction — the coupled-dark-energy MISS is withdrawn as unreliable (Danny 18:51: update on the last two gaps)
- New literature (Sapone & Arratia, arXiv:2611.12792): canonical coupled quintessence can make the DESI crossing with β ≈ 0.05 (95% lower limits 0.025–0.038; 0.063–0.078 for a late-thawing field), under the CMB limit 0.073. C342's 6.4% dark-matter mass loss matches their 4.6–6.9%; its β = 0.775 came from a point-by-point maximum and a field held still before z = 2.33. Route for U63 scalar_axion: OPEN, to be rerun under a new lock. Predicts a 0.4–0.7% dark-matter fifth force and a 3.8–5.8% lensing deficit at z ≈ 0.8.
- Neutron beam: Blatnik et al. (arXiv:2406.10378) reanalysed UCNτ storage data against the excited-neutron explanation (Koch & Hummel 2024) of the 4.4σ beam–bottle gap: no excited state with a γ lifetime above 139 s (95%); shorter lifetimes not excluded. No new beam measurement found that moves the NIST value. U43 stays EDGE as a data conflict.
- Other candidates (Danny "fix those"): the C344 inflation fix closes the LVS barrier on quiver_onehost and _bu with nothing broken, and on quiver_mirror at the cost of the nHz GW light - but only by switching them to loop blow-up inflation, which makes them copies of the lead; they are kept as the comparison branches (different inflation models), not changed.

## C360 — explicit coupled quintessence for the scalar axion: MISS under the lock (Danny 18:53: close it)
- PREREG_C360. coupled.py integrates a canonical field coupled to dark matter from z = 1100 (teeth: ΛCDM limit, energy conservation). Against the board's CPL expansion history on z ≤ 2.33: uncoupled best 1.55%, coupled within |β| ≤ 0.066 best 1.26%; no |β| ≤ 0.19 reaches the locked 1%. U63 stays EDGE.
- The lock's target (the CPL curve to 1%) is stricter than the data; the fair test is the board's DESI/SNe/CMB lights on the coupled H(z), which needs the dark-energy units to take an H(z) instead of (w0, wa) — the next build if pursued.

## C361 — the coupled field judged by the board's lights: MISS (Danny 18:56: keep going)
- PREREG_C361. Every coupled exponential field with |β| ≤ 0.066 projected onto (w0, wa) and put on the board: best (λ 1.2, β −0.066) → (−0.78, −0.48), breaking U50 sound, U58 drift, U59 coupled. The family's projection never reaches the record's (−0.79, −0.79). U63 stays EDGE. Open: other potentials, a growing coupling.

## C363 — the negative space tied through time: the dark proton drifts with the coupled field (Danny 19:00–19:06)
- core: rail dark_drift (dd_shape, dd_slope, dd_beta, dd_growing, dd_anchor). Every unit that reads the dark proton (dD_p, dD_h: U48 dark wall, U72 Lyman-α, U56 nucleons/twins, U64 portals, U57 cores/clusters, U68 direct, U69 indirect) gets the dark-proton mass of its own epoch from the coupled field's history (coupled2.mass_history; d ln m/dN = −β(N) φ'). Centre-out (dd_anchor 0): the record value is today's mass. Out-in (dd_anchor 1): the record value is the early mass and today's is drifted. Memo keys carry the drift and never outlive the call. Teeth T37.
- Test: constant β = −0.066 (exp, λ 1.2): early dark proton 1.6% heavier; every dark light stays IN either way. Growing β_today = −0.2: centre-out makes the early dark proton 3–4% lighter and breaks dark amount and Ω_m; out-in keeps every dark light IN. In every case the only breaks are the expansion lights U50 sound, U58 drift, U59 coupled (and U62 DESI at λ 1.5) — the (w0, wa) projection, not the dark side. The negative space holds; it does not by itself close U63.

## C362 — other shapes and a growing coupling: MISS
- 778 versions (exp, hilltop, pNGB, inverse power × constant/growing coupling). Best anywhere breaks 3 lights (sound, drift, coupled); no version reaches wa ≈ −0.79 at w0 ≈ −0.8. U63 stays EDGE. RESULT_C362.

## C364 — the scalar axion tied to the coupled field, the drifting dark side and time (Danny 19:09)
- Rail coupled_de (off by default; uses the dd_* settings of C363): the dark energy IS the coupled field — its (w0, wa) as surveys read them replace the w0/wa knobs, and U63 is read on the field itself (canonical, never phantom; its own excursion Δφ). With dark_drift out-in, the dark proton drifts with the same field through every dark unit. Teeth T38 (off = record; on = U63 IN).
- On the board (exp λ 1.2, β −0.066; inverse power n 0.78; growing β −0.2): U63 goes IN in all three (photon coupling needed 21–51, inside 0.1–100; Δφ 0.16–0.40 M_P), every dark light stays IN, but U50 sound, U58 drift and U59 coupled break: one EDGE closed for three new breaks. Net worse — rail stays off. The record keeps the w0/wa knobs and U63 at EDGE.
- Not tied yet: the field's own mass scale to the centre (a field rolling today needs a mass near H0 ≈ 1e-42 GeV; the centre's lightest scales are ~1e11 GeV and up) — the standard dark-energy fine-tuning, unsolved here.

## C365 — the quantum side: the vacuum-energy ledger, tied to the centre, the dark side and time (Danny 19:11)
- vacuum.py + board unit U79 (reported, not scored; ring R1, sector S12). Every scale's natural vacuum energy vs the measured (2.25 meV)⁴, layer by layer from the centre (string 10^105.6, LVS depth 10^105.7, … soft masses 10^85.3, electroweak 10^52.8, dark confinement 10^49.1, QCD 10^41.6, neutrinos 10^3.6). ~106 digits must cancel; the model does not compute the cancellation.
- Chance-controlled tie search: 1 hit (H_inf · m_vol³ / M_P³ = 2.15 meV) vs chance mean 2.3 → numerology, no tie. Teeth T39. 38/38 tests PASS. RESULT_C365.

## C366 — the field tied from the centre out to the proton, the neutron and the dark proton (Danny 19:16)
- Board unit U80 (reported, not scored; ring R6, sector S11) in vacuum.py: the rolling field's binding of each nucleon. Dark proton: the coupling the dark side carries (C360–C363). Visible proton/neutron: the largest coupling MICROSCOPE (η < 2.7e-15) and the Yb⁺ clocks (α̇/α < 1.1e-18/yr) allow for the same field excursion.
- With the coupled field on (exp, β −0.066): dark coupling 0.066 → dark proton 1.6% heavier early; visible coupling ≤ 7e-8 → proton/neutron shift ≤ 2e-8; mirror ratio ≈ 1e6 — the field binds the dark proton and leaves the visible side almost untouched. The n–p splitting can move by ≤ 2e-8 MeV over the whole roll (neutron lifetime ∝ Q⁵: ≤ 1e-7 relative) — the field cannot explain the beam–bottle gap (U43 stays a data conflict). Dark n–p splitting (1.4 TeV) shifts by ~23 GeV.
- Physics note: in the Standard Model the binding fields are the gluons (strong force) and the photon (the n–p electromagnetic part); a scalar or axion couples to nucleon masses only weakly and is limited by exactly these tests.

## C367 — the centre end: two separate dP3 cycles (Danny 19:21: close those)
- PREREG_C367: the two dP3 cycles off the O7 (divisors 4, 9) are disjoint in every phase → one collapses for the visible dP3 quiver, the other stays finite for the inflaton. 'Which dP3' retired as an assumption. PASS. Still open at the centre: the flavour knobs (quiver Yukawas from the dP3 intersection/flux data), the instanton zero modes, W0 (flux wall).

## C368 — fractal test of the hexagon's three-fold rule across the families (Danny 19:22): only the charged leptons
- PREREG_C368. Koide Q = 2/3: leptons 0.66666 (yes); up 0.889, down 0.746 (no); neutrinos 0.580 and no lightest mass can reach 2/3 (no). Dark families not on the board. The pattern is not a fractal through the families. RESULT_C368.

## C369–C372 — lined up and run (Danny 19:24)
- **C369 dark families:** unit U81 (reported): every dark fermion = its visible partner × its dark factor (leptons dD_e, quarks the dark Higgs dD_h, neutrinos dD_ν): dark electron 290 GeV, dark muon 60 TeV, dark tau 1.0 PeV, dark top 9.8e7 GeV. A pure dilation per family, so the hexagon value carries over exactly (dark leptons Q = 2/3; dark quarks and neutrinos miss like ours). T40.
- **C370 rigorous zero count:** sieve/rigorous.zero_count follows arg ζ in ball arithmetic (argument principle), so N(T) is an exact integer; with the proven sign changes: ALL zeros up to T = 200 (79) and up to T = 1000 (649) are PROVEN on the critical line (0.6 s for T = 1000). Evidence for RH up to that height; not a proof of RH. T41.
- **C371 the polygon rung:** a search (not a typed list) finds every reflexive polygon — exactly 16 — and each obeys the 12 rule with its dual. P² (triangle, 3 corners), dP1, dP2, dP3 (hexagon, 6 corners) are among them: the del Pezzo cycles of the host are this rung. T42.
- **C372 blow-up framework:** Constantin–Lax–Majda model (1D vortex stretching) solved pseudo-spectrally to 2e-14 of the exact solution; the blow-up time is recovered as T* = 2.0000000000000 from the growth of |Hω + iω|. The framework a 3D search would use; not a Navier–Stokes result. T43.
- **Not done:** the flavour calculation on the collapsed dP3 (research-level), the 3D Navier–Stokes search, K3/fourfold rungs. 42/42 tests PASS.

## C373–C374 — the rest (Danny 19:40)
- **C373 the dimension ladder climbed:** sieve/ladder.rungs builds one weighted hypersurface per rung with the same tool: elliptic curve (P²[3]), K3 (P³[4], h¹¹ = 20), our threefold host (13, 49), the sextic fourfold (h¹¹ = 1, h³¹ = 426, χ = 2610) — all match the literature. T44.
- **C374 the blow-up family:** De Gregorio / Okamoto–Sakajo–Wunsch w_t + a u w_x = u_x w, two resolutions, blow-up called only when both agree: a = 0 blows up at T* ≈ 2.01 (exact 2); a = 0.5 blows up at T* ≈ 3.15; a = 1 (De Gregorio) — cos x is an exact steady state, no growth; a < 0 grows fast but the resolutions disagree (not resolved, not called). Still a 1D model, not Navier–Stokes. T45.
- **C370 note:** the proof to T = 10,000 did not finish in 15 min (the 0.25 grid is 40,000 ball evaluations); T = 1000 stands.
- **Flavour — the wall, stated:** quiver Yukawas on the collapsed dP3 are fixed by the superpotential's coefficients, which depend on the Kähler and flux data at the singularity — the same data the flux solve could not reach (C351). The topology fixes which couplings exist (the dP3 quiver's terms), not their sizes. No honest number comes out without that data.

## Set aside, then resumed (Danny 19:56 "can it" was a mishearing; 19:57 "keep going for it")
- The flux solve away from large complex structure (full periods with worldsheet-instanton/GV corrections on the 49-modulus mirror) is set aside, not started. W0 stays fitted, W0flux stays a switch, and the 13 flavour knobs stay fitted (C351, C374 note).

## C375 — flux vacua with instanton corrections (in progress; Danny 19:57 "keep going for it", 20:14 "follow how everything moves")
- PREREG_C375. fluxmm.MMI adds F_inst = −(2πi)⁻³ Σ n_q Li3(e^{2πi q·z}) and its first and second derivatives (series polylogs). Teeth T46: no invariants = the LCS solver exactly; with invariants D_aW matches a numerical derivative to 6.5e-10. The GV tool gives the quintic's 2875, 609250. c375_search.py ready (cone c ≥ 0.5, instantons < 10% to trust a vacuum).
- D1 (Danny 20:14): instead of every curve in all 49 directions, the invariants are graded by the direction the search actually moves (the stretched-cone tip) and only the lowest-degree curves along it are kept (50, then 200). A container restart stopped the first full-degree run; the directional run is going.
- C375 D2 (Danny 20:25 "start on the inside, the first mirrors"): the mirror has 37 del Pezzo divisors of 47 (dP1×9, dP2×9, dP3×8, dP4×3, dP5×3, dP6×3, dP7, dP8). Their 46 lines ((−1)-curves, rigid, GV = 1, multicovers via Li3) are the leading instantons; mirror data and line charges rebuilt from one CY object (every line has positive volume at the tip). Solver guard: rows whose instanton series leaves |x| < 0.95 are dropped, never crash a batch (teeth still pass). Search running.

## C376 — the pinch and the twist (Danny 20:37–20:38)
- Twist: turning the two sides opposite ways (z → −z̄) is an exact symmetry: integer period map, every vacuum has a twin with the same W0, g_s, tadpole (1e-14). T47.
- Pinch: a conifold throat on the flux side. 174 allowed throats; 16 lift the LVS minimum to within ×10 — closest (M, K) = (11, 2) and (18, 3) — so the host has room for the uplift (order of magnitude, c'' ~ 1 assumed). T48. RESULT_C376.
- C375 search (instantons + all moduli turning together) still running.

## C377 — the throat turned inward and mirror-turned, with catchers (Danny 20:42)
- conifold.throat_turns: around the throat's circle (12 phases) and under the mirror turn (z_cf → conj, (M, K) → (−M, −K)) for the two best throats (11, 2) and (18, 3): catchers caught nothing — depth, uplift (0.96 and 1.02 of the LVS depth) and tadpole identical at every phase. Reading: the phase of the pinched cycle is a flat direction at this order (a throat axion); its mass comes only from next-order terms (not built).

## C392 — closing pass on the half-turn (Danny 11:50 "do it all together"): h21_- = 42 settled, P1 fixed at tree level if W0 != 0, Lambda scanning borderline
- PREREG_C392 (+ D1). Third count: exact parity split of R_30 gives 36 polynomial h21_- at P1 and at generic invariant points (c67's 35 was off by one); toric Lefschetz chi_fix = 96 (O7 80 + 6 + 6, N_O3 = 4) = L(42): **h21_- = 42**, three methods agree. Board fixed (build_rings H21M_RECORD): bulk_min 16.77, U26 IN.
- Vacuum: with W0 != 0 (allowed at P1: Omega trivial on G_SL), the no-scale spectrum (m_3/2 +- m_lambda)^2 gives the 10 quadratically massless moduli m = m_3/2 = 4.07e13 GeV (teeth 3e-14). No moduli problem (m > H_inf, T_d ~ 9e10 GeV). CONDITIONAL on the explicit P1 flux (G13/G26).
- D7: h^{2,0}(O7) = 7, menace cost >= 3.1 of room_left 88 (estimate). Return half: coupled DE stays MISS (C360-C364); Lambda by flux scanning reaches 1e121.7 only with the full room (1e105.5 at 88) - borderline estimate. Kination absent; palindrome stands. RESULT_C392.

## C393 — the explicit flux at P1 (Danny 12:04 "see how close you can get"): W0 != 0 is impossible at every symmetric point; W0 = 0 vacua exist (tau in Q(i))
- PREREG_C393. Built the exact integral cycle lattice at invertible points (chain Seifert form 2002.10684, Sebastiani-Thom, J-invariant functionals); teeth: elliptic, quintic (204) and chain P11114 (300) all unimodular. P1: rank 88, pairing with 6^4 glue to the twisted sector.
- No-go (number theory): Omega's Galois orbit at P1 has Hodge types (1,3,3,1) on the units of Z_20 with forbidden set {1,7,9,17} - not an index-2 subgroup, so no rational flux can be ISD with W0 != 0 (F = t H on that orbit forces tau real). Same at P2-P4. Consistent with hep-th/0506245.
- What exists at P1: Minkowski SUSY flux with W0 = 0 on two induced orbits (tau in Q(i)), 5 (2,1) flux directions; generic mass rank 18/36 -> 18 + 6 twisted flat at quadratic order. C392 T3 resolved: the board's LVS vacuum (W0 ~ 10) cannot sit exactly at P1. RESULT_C393.

## C394 — the combined vacuum (Danny 12:31 "fix it and combine the two"): W0 != 0 just off P1; explicit flux N = 60 at g_s = 1; weak coupling over budget
- PREREG_C394. Base = the exact W0 = 0 flux at P1 (Q(i) orbit): exact Yukawas 1/75 make all 4 symmetric moduli massive. Add an Omega-orbit flux with the same Q(i) structure: the C393 obstruction reduces to ONE component (k = 7), absorbed by shifting the modulus y1^2 y2^2 y4 y5^2; W0 != 0; the leftover dilaton mix gets m_3/2. Chain period constants via the covering u^a + v^(ab) (exact for 42/46 and 4/6 characters).
- Exact tadpole: N = (q5 + qO)/g_s with minima 50 + 10 -> explicit integral flux at tau = i with N = 60 <= 88. At the board's g_s 0.38 it needs >= 158 (> 136 room). Next: cheaper flux using non-symmetric or twisted directions, or accept g_s ~ 0.5-1. RESULT_C394.

## C398 — pattern-first reach to a W0 != 0 vacuum: first exact hit on host 76d81854c6a2 (P(3,6,5,14,2)[30], Hodge (13,49), O7 x3)
- Speed layer: checkpoint + Freivalds probes; blockwise symmetry action; reach engine. Reach: catalogue 1704 -> 79 (weights CM test) -> 66 (h11 >= 2 + dP)
  -> dP3 + O7 room -> 14 (host, flip) pairs -> per-point orbit test (D4: chain points have their own orbit order) -> W0-direct points on 6 hosts
  (3 are loop-type: lattice code pending).
- Press 76d8 x3 at P1 = y1^10 + y2^5 + y3^6 + y4^2 y5 + y5^15 (mu 2880, untwisted rank 96): Omega part rank 8, CM field Q(sqrt-15), Gauss operator
  T^2 = -15 exactly, tadpole form definite (ISD), sigma-odd. N_flux x g_s = 31.0; half-step tau allowed. Exact SUSY flux with W0 != 0 AT the
  symmetric point: g_s 0.258 (N 120) or 0.172 (N 180) inside room 215; g_s 0.129 needs 240. Compare lead a723: impossible at its point, 60/g_s.

## C399 — measuring tools folded into the board; twin + W0 coexist on 112 hosts
- Board unit U82 (vacuum reach) from vacuum_reach.json: onehost twin IN, point EDGE, budget OUT (500 vs 88 at g_s 0.12).
- Twin-first reach: 1704 -> 662 hosts with two disjoint dP3 (a723 included: 3 pairs). Weights rule: 0 overlap with W0; per-point orbit pass
  (chain points, D4): 112 twin hosts have a W0-direct symmetric point. Calibration: N x g_s = 31.0 (76d8), 33.9 (w1-2-4-6-11, Q(sqrt-2)).
- R6 running: O7 compatible with a W0 point, twin pair off the O7, room.
- C400 pricing rule: N_flux x g_s = phi(n) n / (2 |g|) (n = order of Omega's character at the point, g = Gauss sum of the CM character).
  Fitted on 76d8 (31.0) and w1-2-4-6-11 (33.9); predicted blind for ee57c8774a1b P5 (n 12): q_min 24, Q(i) -> 12.0; press gave 24 / 12.0 exactly.
  The 30-50 min lattice press is no longer needed to price a host (kept for the final winner).

## C401 — ladder forward, trace back: exact W0 != 0 vacua on twin hosts at the board's g_s = 0.12
- Forward: 148 twin-host W0 points priced by fold number n in 17 s (rungs 6, 8, 9, 12, ...). Trace back (room, twin dP3 pair off the O7): 3 winners.
- Lattice code extended to n-chains (Varolin phi = generator); teeth: 2-chain cubic (rank 2, det 1), 3-chain quintic (rank 204, unimodular).
- Exact presses (all: T^2 exact, definite, sigma-odd, half-step tau allowed):
  ead26cec502d P(27,36,49,56,84)[252] h(86,2) x0: n 8, Q(sqrt-2), N x g_s = 1.41 -> N = 12 at g_s 0.12 (room 66).
  63d6637fe780 P(52,63,60,75,125)[375] h(103,1) x0: n 6, Q(sqrt-3), N x g_s = 2.31 -> N = 19 (room 66).
  efd774b3bbe3 P(15,12,13,20,12)[72] h(44,8) x0: n 8, Q(sqrt-2), N x g_s = 4.24 -> N = 35 (room 59).
- Pricing rule phi(n) n / (2|g|) is exact for Fermat/2-chain points (3/3) but an upper bound for longer chains (true costs 33-75 % lower).
- Budget with the board's two quiver walls (2 x 24 D7, C146): ead26 66 - 12 = 54 >= 48 fits; 63d6 47 (1 short); efd7 24 (no).
- Board candidate quiver_ead26 (one-host recipe on ead26cec502d:x0): IN 81 / EDGE 18 / OUT 49 vs lead quiver_onehost IN 105 / EDGE 15 / OUT 28.
  U82 vac_point + vac_budget turn IN; the losses root in the host geometry: no trivial 2-cycle at its dP3 (Y_massless_clean 0: hypercharge has no
  massless home), no O7-swapped pair. dP3 shrinkable (Vol/tau^1.5 ~ 8e12). Gates folded into the reach (C402): hypercharge cycle + shrinkable dP3.
- C402 tree verdict: budget margin = room - 48 (two quiver walls) - N(g_s 0.12). Exact costs: ead26 g_s >= 0.079, 63d6 >= 0.128, efd7 >= 0.39.
  Hypercharge gate (trivial 2-cycle at a dP3): lead a723 has 1; ead26 / 63d6 / efd7 have 0. Over all 126 twin+W0 rings: 8 pairs with a hypercharge
  cycle, none with both a twin off the O7 and room >= 48 + N. Room ~ 2.4 h21 + 3 (best flip, corr 0.72, 82 hosts).
  => On the W0-direct family the four needs (W0 at the point, twin, hypercharge, budget) never meet. The particle-carrying hosts sit at high h21
  (large room) where W0 needs the off-point (combined) vacuum, as on the lead host. Next reach: twin + hypercharge + room hosts, combined vacuum priced.
- C403 pluck (all rules at once, Danny 16:09): 662 twin hosts in 81 s. Hypercharge by rule (4 - rank of I[a,b,dP3]) on 131; 94 also with room > 48.
  Top by the smallest g_s that fits room - 48 - cost/g_s: ead26 (route D, 0.079; rule Y = 1 but the O7-specific ring gives 0 - ring wins),
  w1-4-5-8-18d36 h(11,83) measured room 539, route C at the lead's combined cost 60 (assumed) -> g_s >= 0.122; w1-1-5-8-10d25 h(13,145) room 500 -> 0.133.
  Press next: authoritative ring gates (Y per O7, twin off the O7, base orbit) and the exact combined cost on w1-4-5-8-18d36.

## C404 — press and grab: the pattern converges on the lead host
- Exact per-O7 walk down the pluck: 3 hosts pass twin-off-O7 + O7-specific hypercharge + room + a base point: w3-3-5-16-24d51 x4 (room 307),
  w1-8-9-13-22d53 x4 (room 184), and the lead a723 x2 (room 136, found independently - pipeline control).
- Combined-vacuum closure check (generalised C394: base tau kills Omega components with chi_B = +1; leftovers need a base-induced mass partner):
  control a723: 1 leftover, absorbed (shift along k3) - reproduces C394. w3-3-5-16-24 (n 238): 37 leftovers, 16 unabsorbed; w1-8-9-13-22 (n 200):
  20 leftovers, 7 unabsorbed -> no linear-order combined vacuum at their symmetric points.
- Verdict: of every host checked, only the lead a723 carries twin + hypercharge + room + a closing vacuum. Remaining gap = the budget on the lead:
  N x g_s = 60 vs room_left 88 -> g_s >= 0.68 (board 0.12; gauge fits G04 allow 0.29-0.44). Levers: cheaper base flux, cheaper quiver walls, or g_s.
- C404 levers 1-2-3 together on the lead (room 136): base 50 + Omega 10 per unit Im tau (Z[i]: whole steps, g_s = 1/b); quiver walls from C122 dP3
  phases (18 fields: 2 x 24; 14: 2 x 14 or 2 x 10; 12: 2 x 4). Fits: b = 1 (g_s 1) with any phase; b = 2 (g_s 0.5, N 120) only with the 12-field phase
  (120 + 8 = 128 <= 136). b = 3 (g_s 0.33) never. Gauge fit G04 window 0.29-0.44.
- C405: board phase selector (field.source_quiver_dp3 spec fields/d7). Spin at g_s = 0.5 (12-field walls): LVS volume collapses with g_s
  (Vol 4.5e4 at 0.12, 573 at 0.2, 60 at 0.3, 8.9 at 0.5 -> U8 log domain): the coupling lever is closed; g_s stays ~0.12. Candidate removed.
  Gap restated: on the lead a723 at g_s ~ 0.12 a W0 != 0 vacuum must cost N <= ~128 (12-field walls); symmetric-point constructions cost 60 per unit
  Im tau (~500). Route: numerical vacuum search in the symmetric sector (20 flux integers; 4 moduli + tau) anywhere off P1.
- Wall: period constants of the chain-block thimbles (phase factor per character). Otani-Takahashi 2101.11373: 2-chain distinguished cycle period =
  (1 - e[-omega_2]) x orthant Gamma integral (conjecture-level for the stability function). A first Riemann-bilinear test (period_teeth.py) was set up
  wrongly (pairs e^-W with e^-W; the control Fermat fails) - the correct test pairs with the dual e^+W periods through the variation form. Next phase.
