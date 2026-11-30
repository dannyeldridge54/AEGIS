# UFE complete-fit checklist — v6 (29 Nov 2026, evening; supersedes the D2577 morning checklist, which predates v6)
Every value below comes from a locked run or a cited record (D-number given). Status codes as before:
DERIVED · COMPUTED · CONDITIONAL · REQUIREMENT · CHOSEN · INPUT · OPEN · FAIL.
The compass column says whether three independent vectors agreed (TRIANGULATED) or not.

## Geometry and the scalar field
| Parameter | v6 value | Status | Compass | Source |
|---|---|---|---|---|
| Vacuum of the coupling | tau = rho | DERIVED | — | knots |
| Potential | E(tau, 3/2) = 6 (sqrt3/2)^1.5 zeta(3/2) L(3/2,chi_-3) = 8.8927451004 | DERIVED | TRIANGULATED (knot split / Epstein engine / v6) | D2629, D2632 |
| Volume | 1.920e4 (proper Minkowski uplift; AdS reference 1.111e4) | COMPUTED | — | D2605 |
| Euler number chi | 12 passes at every volume; centring chi 16-20 at the uplifted volume | CONDITIONAL | 11/16 runs IN CMB+DESI (wheel memory) | D2615 |
| n_s (chi 12, uplifted) | 0.9680 — EDGE CMB+DESI, OUT P-ACT; chi 20-22 pass both | COMPUTED | n_s noise floor 1e-6 | D2615, D2628 |
| running | ~ -9e-4 (engine noise ~0.4%: never quote finer) | COMPUTED | noise flagged | D2628 |
| Gravitino window m3/2 | 2.72e12 - 9.93e14 GeV | CONDITIONAL | — | D2616 |
| W0 | 0.10-36.5 (fibre g_s 1.155) or 0.23-82 (hold g_s 0.23): order one | COMPUTED | — | D2627, D2636a |
| Two couplings (U8) | hold 0.23 vs fibre 1.155; which sets m3/2 is OPEN | OPEN | — | D2636a |
| Volume-mode mass | 0.348 m3/2/sqrt(Vol): 6.8e9 - 2.5e12 GeV (old TENSION with BBN gone) | COMPUTED | — | D2617 |
| Volume during inflation | p = 2 plateau + Kahler bond beta >= 5-10 | CONDITIONAL | — | D2617 |
| Hold alignment delta | <= 2% (5e12) ... 40% (1.4e15); NEW: <~ 1.5% at 2.7e12 from Delta N_eff + Y_p | REQUIREMENT | — | D2614, D2636 |
## Reheating and relics
| Delta N_eff | 0.134 + modulus part: 2.858 y/(1+y), R^4 = s^4(1+R) (closed form, no fitted constant) | DERIVED | TRIANGULATED for s <= 0.075 | D2622, D2626, D2636 |
| Ceiling of Delta N_eff | 2.858 (all late radiation from the modulus) | DERIVED | engine 2.858 at s = 1390 | D2625 |
| T_rh, N* | 3.7-8.9e8 GeV; N* 49.7-50.5 (v6 50.3) | COMPUTED | — | D2619 |
| Baryogenesis | thermal FAILS; inflaton -> NN with Br_N 0.37-0.90% | REQUIREMENT, feasible | TRIANGULATED | D2616, D2636 |
| Dark matter m_X | 12.8 GeV (n_X/n_B = 11/28) | CONDITIONAL (T_dec < T_rh holds) | TRIANGULATED (Planck18, +BAO, record) | D2637 |
| BBN | Y_p IN (codes agree to 0.2%); D/H: the two codes disagree by 5.6% (literature tension) | CONDITIONAL | Y_p TRIANGULATED, D/H SPLIT (codes) | D2636 |
## Visible sector
| alpha_s | 0.1177 (one vector-like pair) | CONDITIONAL | TRIANGULATED on record values, IN vs PDG | D2636 |
| Proton | m_p 914 MeV from the UFE alpha_s via Lambda^(3) 334 MeV (lattice ratio input) | COMPUTED | TRIANGULATED (FLAG 343) | D2637 |
| Higgs m_h | degenerate high-scale SUSY: FAIL (lambda_SM(M_S) -0.010 to -0.014, no tan beta works) | FAIL / CONDITIONAL | TRIANGULATED with 1706.00013 | D2637, D2639 |
| Higgs requirement | tan beta ~ 1 + light higgsinos/heavy gauginos, split xi ~ few-30 in the window | REQUIREMENT | — | D2639 |
| Families | 3, rank-1 Yukawa at tree level | DERIVED / INPUT corrections | — | D2534 |
## Geometry candidates (one fold, U21)
| P^2 shapes with chi +-12/+-18 | 6; top: 0e52f78c5ce6 (36,27) and its mirror 63dba0b6e40c (27,36); e300b44ea36f (21,15); 59cd5a95d4a1 (25,19) | OPEN (layer 3) | chi-consistent; Jacobian not stored | D2637 |
## What blocks "complete" (in order)
1. U13: the Higgs needs a non-degenerate spectrum (light higgsinos) — build the split-spectrum wheel and find a v6 reason for mu << m3/2.
2. U8: which coupling sets m3/2.
3. U5: beta from K(T_b, X) (the hold).
4. U21: one explicit fold; layer 3 (MSSM stacks) on the six candidates.
5. Founding step (U2), dark-energy carrier (U18), hidden condensate (U15), Higgs Z (U12).
6. Referee pass on D2602-D2639.
