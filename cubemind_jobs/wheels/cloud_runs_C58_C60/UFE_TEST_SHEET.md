# UFE test sheet (C49, 29 Nov 2026)

Board: 31 wheels, **21 IN, 9 EDGE, 0 OUT** at the evened point (chi = 16 fold d7141c5b52c9, m3/2 = 2.1e13 GeV).

| Prediction | UFE value | Data now | Decided by | Status |
|---|---|---|---|---|
| sin²θ₁₂ | 0.3182 (TM1, fixed) | JUNO 0.3092 ± 0.0087 → +1.0σ; with global fit ~+1.5σ | JUNO sub-percent run (few years) | DECISIVE |
| ΔN_eff | 0.134 (U4) / 0.159 total (U19); dark sector adds ≈ 0 (massive dark photon, D1657/D1664) | Planck +1.1σ; ACT DR6 +2.4σ; **LBT Y_p + CMB N_eff 2.990 ± 0.070 (2603.13226) → +2.7…+3.0σ** | Simons Observatory, CMB-S4 (σ ≈ 0.03–0.05) | DECISIVE · PRESSURE |
| Σm_ν | 0.0588 eV | DESI DR2 < 0.064 (inside); **Feldman–Cousins profile < 0.053 (ours above)** | DESI DR3 / Euclid + CMB | DECISIVE · PRESSURE |
| α_s(M_Z) | 0.1175 | PDG 0.1180 ± 0.0009 → −0.6σ; **lattice 0.11876 ± 0.00058 → −2.2σ** | lattice + future e⁺e⁻ | PRESSURE |
| n_s | 0.9702 | SPA+BK+DESI 0.9728 ± 0.0029 → −0.9σ | Simons Observatory / CMB-S4 (σ ≈ 0.002) | TEST |
| r | 4.3e-04 | r < 0.034 (95 %) | LiteBIRD / CMB-S4 (σ ≈ 1e-3): predicts NO detection | FALSIFIABLE (any r ≳ 3e-3) |
| running | -9.0e-04 | Planck −0.0045 ± 0.0067 | CMB-S4 | weak |
| dark energy (w₀, wₐ) | (−0.789, −0.355), thawing, w ≥ −1 | Gaussian Δχ² 4.9 / 5.6 / 5.5; full likelihood beats ΛCDM, not w₀wₐ (D1636) | DESI DR3+, Euclid, Rubin | TEST (tuned ~1–2 %) |
| δ_CP | -86° (TM1 branch −98 to −74°) | T2K+NOvA −85° (1σ −146…−47) | DUNE, Hyper-K | DECISIVE (2030s) |
| m_ββ | 3.8 meV (range 1.6–3.8) | KamLAND-Zen < 28 meV | LEGEND-1000, nEXO (~10 meV): predicts NO 0νββ signal | FALSIFIABLE |
| proton p→e⁺π⁰ | 3.6e+35 yr (×10 band, estimate) | Super-K > 2.4e34 yr | Hyper-K (~1e35 yr reach) | EDGE OF REACH |
| superpartners | M_S ≈ 1.1e+09 GeV, wino/gluino ≈ 3.3e+09 GeV | none seen | LHC / FCC: predicts NO superpartners | FALSIFIABLE (any TeV sparticle) |
| Higgs / tan β | tan β = 1.20; Higgs stable | m_h 125.20, m_t 172.52 | top-mass precision (sets the stability bound) | CONSISTENCY |
| dark matter | asymmetric dark baryon, n_X/n_B = 11/28 → m_X ≈ 12.8 GeV (weave v4); massive dark photon 0.3–5 GeV, ε 1e-11…1e-7 (D1664) | — | direct detection of light ADM; R-parity violated (no stable LSP) | TEST |
| α drift | 3.8e-10 | clocks/Oklo/quasars < 1.7e-6 | optical clocks | safe |

## Pressure points in today's data (watch first)
- **ΔN_eff is now OUT (C51):** the massless negative-space ψ decouples with only the SM in the plasma on this branch (T_rh < M_S) → ΔN_eff ≈ 0.40 (6σ). Without ψ radiation (massive dark photon, D1657/D1664) it drops to 0.025 (1.1σ). Decision pending. Earlier note: +2.7…+3.0σ vs N_eff 2.990 ± 0.070 (2603.13226), +2.4σ vs ACT. The compass (C46) says only dN_base moves it; ≤ 0.06 would fix it but pushes D/H to EDGE. The heavy-modulus value 0.134 (D2614) is the number to re-derive first.
- Σm_ν vs the DESI Feldman–Cousins profile bound (0.0588 vs 0.053 eV).
- α_s vs the 2026 lattice value (−2.2σ; PDG −0.6σ).

## Open theory gap (C51): visible-sector placement
- D3 at C^3/Z3 (3 families, sequestered) predicts sin²θ_W = 3/14 at M_s — clashes with GUT-like unification (U14). D7 on a P2 pair matches f = T + 9S but P2 has one class (no hypercharge flux). Needs a choice.

## Geometry status (C50, cloud fold agent)
- d7141c5b52c9, sigma: x2 -> -x2 (= x3 -> -x3): O7 = D2 + D3, both **K3** (chi 24 each, two methods + resolution); **0 O3**; h11 = 23+ / 8-; h21 = 15- / 8+.
- **Lefschetz PASS** (48 = 48). **D3 tadpole = 12** (integer). **Freed–Witten: no half-flux** (K3 is spin). Tadpole conjecture: needs >= ~6.2 for 16 moduli: fits.
- Hidden condensate: D7 stack on a sigma-swapped P2 pair (away from the O7s, no chiral intersections -> pure SU(N), as U22 assumes).
- Visible sector (S3, sequestered): D3-branes at a collapsed P2 pair = C^3/Z3 (three-family quiver location); f_vis dilaton-dominated (phi_dil = 1).
- Still owed: D7-tadpole bookkeeping for the U(N) condensate stack (Whitney-brane recombination of the O7 stacks), the C^3/Z3 quiver's spectrum and its R-parity couplings (must be single-type), and the flux vacuum giving W0 = 1.75 within N_flux <= 12 - N_D3.
- m_X reconciled: weave v4 / U17 give 12.8 GeV (portal equilibrium, 11/28); D1646's 5 GeV belongs to the separate P-M branch.

Status key: DECISIVE = a planned measurement settles it; PRESSURE = current data already 2σ+ away on one source; FALSIFIABLE = a clean signal would rule the branch out.
### C58 — families on 467f
| Goalpost | Light | Number |
|---|---|---|
| CY data (29, 17, chi 24) | IN | CYTools = Reid counter |
| I = 3 with FW + joint D-terms | IN | U(3)@D3 x U(2)@D4, cost 3.5, budget 8.2 / room 13 |
| No chiral symmetric exotics | OUT | cheapest clean budget 24.2 / room 13 (toric lattice, \|n\| <= 1) |
| Hypercharge flux class | open | needs the non-toric classes |

### C59 — refined ring
| Goalpost | Light | Number |
|---|---|---|
| Refined ring (29 classes, 10 odd) | IN | matches h11 and h11- with no fitting; integrality and Riemann–Roch pass |
| Clean three families | IN | U(3)@E16 dP1 x U(2)@E15, budget 10.4 / 13, no exotics |
| Massless hypercharge | OUT | 0 exotic-free splittings; 16 with Y = 4/3, 3/2 exotics |

### C60 — rotation
| Goalpost | Light | Number |
|---|---|---|
| Clean families with B-field | IN | cost 3.0 (U3@E15 x U2@E16), budget 7.7 / 13 |
| Massless hypercharge | OUT | 166 exotic-free spectra; 0 with D-terms in the Kahler cone; 0 with singlet VEVs (sourced sign) |
| Hidden sector | IN | curly F = 0 on a k=2 copy: non-chiral, no D-term |
| omega'_S | DERIVED-COND | = 1 (alpha' term; A_s S-independent) |
| Compass A/B | null | 5.9615 both directions |

### C61
| Goalpost | Light | Number |
|---|---|---|
| D7 tadpole (residual class effective) | IN | all visible choices + hidden N <= 5 |
| Hidden EFT | EDGE (structural) | Lambda/M_s = 0.29; IN needs Vol > 8e5 |
| a_s choice (E3 vs hidden SU(N)) | robust | no light changes for N = 1..5 |
| U(5) GUT with Y-flux on D4/D7 | OUT | I_A even (2 or 4), never 3 |

### C61 part 2 — Pati–Salam
| Goalpost | Light | Number |
|---|---|---|
| Massless hypercharge | IN | Pati–Salam: Y inside SU(4) x SU(2)_R; 66 models, best budget 9.68 / 13 |
| Whitney flux / FW | IN | half-integral odd F_W cancels the Whitney chirality, int F_W^2 = 0 |
| All U(1)s massive | IN | rank 3 |
| PS Higgs / breaking fields | EDGE | vector-like; needs cohomology |
| v6 f_vis = T + 9S | EDGE | fold: c_S = 0, 1.5, 1.0 |

### C62–C63
| Goalpost | Light | Number |
|---|---|---|
| running (ACT DR6) | EDGE | pred -0.001 vs 0.0062 +- 0.0052, pull 1.4 |
| Higgs / stability (PDG 2026) | IN | m_h 125.13, m_t 172.60 |
| N_Y,u, N_Y,d | DERIVED | 0 in Pati–Salam |
| PS -> SM breaking on 467f | OUT | no vector-like (4,1,2) within the room 13 |

### C65 — fold f3bb
| Goalpost | Light | Number |
|---|---|---|
| Guardrails | IN | 29 / 5 / integral / RR / relations |
| D3 room | — | 85 (467f: 13) |
| Families (copies) | IN | budget 8.35 / 85 |
| PS on big divisors | IN (families) | 14 models, U4@D7 x Sp@D22 x Sp@D13, 62.85 / 85 |
| PS -> SM breaking | OUT | elliptic D7–D13 (Riemann–Roch); D5–D10 parity |
