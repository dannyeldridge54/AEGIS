# UFE derive-all plan (C427, 2 Dec 2026, 20:35)

Danny 20:31: "I want them all in, plus whatever you didn't mention: full UFE derivation, even if not accepted physics; we can lens it through what is."

Every open item becomes an engine stage that **computes**. Reading a board light is not enough. Each stage has:

- a method;
- a pass test, locked in `field_tests/rules/PREREG_C427_<id>.md` + `.sha256` before the first run;
- its inputs from earlier stages;
- an honest verdict: PASS / FAIL / EDGE / ESTIMATE / OPEN / DATA / LENS.

Non-accepted ideas run in a separate **LENS track**. Each is turned into a number that accepted physics or data can check, scored against a null. It is never mixed into the main verdicts.

Integrity rules:

- Locks are written before the run. Deviations are written before any rerun.
- No master value is refit to turn lights green.
- Every new formula passes a published control before it is used.
- Downloads need Danny's yes.

## A. Vacuum closure
| id | gap | method | pass test |
|---|---|---|---|
| A1 | 0.2b flat direction left at quartic order | 5th/6th-order superpotential on the flat plane (same period series, higher products, character rules); then the alpha'^3 Kahler correction (BBHL xi) and the loop corrections along the flat direction | stabilised at order k at two series orders, or Kahler mass^2 > 0 at the point |
| A2 | twisted (non-polynomial) moduli | count from the LG orbifold twisted sectors (Vafa formula) vs h21 = 49; mass from the same series where they enter | count matches h21; masses or EDGE |
| A3 | 0.4 glue lattice | discriminant group of the rank-10 lattice; F, H paired with the 6^4 glue vectors | all pairings integral |
| A4 | 0.6 Lambda | the solved vacuum ensemble itself: W0 distribution, density per unit W0^2 near zero, count with the uplift | ESTIMATE until the count is from solved vacua |
| A5 | 0.7 explicit D7 / O7 / O3 setup | tadpole (D3 + D7), Freed-Witten half-integral flux, K-theory probe parity on the a723 O7 | all three met |
| A6 | uplift + dS | T-brane or anti-D3 term with the solved Vol and W0; Hessian of the full V | metastable dS (all masses^2 > 0) |
| A7 | control | alpha' and g_s expansion parameters at the point (1/Vol^{2/3}, g_s, tau_s^-1) | all < 0.2 |

## B. Gauge and matter
| id | gap | method | pass test |
|---|---|---|---|
| B1 | G48 quartic/quintic superpotential at dP3 | every gauge-invariant closed path of length 4 and 5 on the 18-field dimer (dimer_loops), times blow-up modes Phi/Lambda; Yukawa matrices to second order | hierarchy (0, M, M) lifted: three non-zero eigenvalues |
| B2 | G21/G32 flavour numbers | B1 with eps = Phi/Lambda taken from the solved vacuum (blow-up modulus); singular values and CKM | mass ratios and CKM inside the board windows |
| B3 | G49 leptons | 3-7 (D7) states at the dP3 point; their Yukawas from the D7-quiver couplings | m_e : m_mu : m_tau |
| B4 | G09/G10 neutrinos | inverse seesaw with the 77-sector singlets (mu from instantons); theta12 from the fold symmetry, not the TM1 ring | NuFIT 3-sigma bands |
| B5 | CP | the CKM phase from B2; strong-CP theta-bar (QCD axion from the closed-string axions) | J_CKM; theta-bar < 1e-10 |
| B6 | G33 unification | U(3)xU(2) couplings from the fractional-brane volumes plus KK/threshold terms; two-loop running | alpha_s(MZ), sin2w within 2 sigma |
| B7 | proton decay | dim-6 (M_s) and dim-5 (colour triplets) on the quiver | tau_p > Super-K limits |
| B8 | U22 hidden EFT | hidden-sector gauge group and couplings from the hidden cycles | EFT valid below its gap |

## C. Early universe
| id | gap | method | pass test |
|---|---|---|---|
| C1 | G42 inflaton | blow-up (Kahler moduli) inflation on the second dP3 with the solved Vol, W0, g_s: slow roll, N*, n_s, r, running | n_s on CMB-SPA(+DESI), r < 0.036 |
| C2 | reheating + moduli problem | inflaton and modulus widths -> T_rh; gravitino/moduli abundance | T_rh > 5 MeV; no overproduction |
| C3 | G12/G24 asymmetry | Affleck-Dine along L H_u (A-term phase from the vacuum), dilution by the modulus decay; dark wall with kappa = 5.36 | eta_B = 6.1e-10 within 2 sigma |
| C4 | radiation / IGMF / DR | N_eff from the moduli axions and the dark sector; IGMF from the PS transition | Delta N_eff < 0.3 |

## D. Dark sector
| id | gap | method | pass test |
|---|---|---|---|
| D1 | G27 dark wall | r = v_D / v from the dark dP3 soft terms on a723 | self-interaction band, N_eff |
| D2 | G22 S8 | dark-acoustic transfer function (fitting form; CLASS on the PC if installed) | S8 within 2 sigma of DES Y3 / KiDS |
| D3 | G39 small scales | Lyman-alpha cut-off, satellites, cores from the D1 parameters | limits met |
| D4 | G61 hidden scale | gaugino condensate scale from the hidden cycle volume | inside the knob window, derived |
| D5 | U57-U59, U63 | cores/plasma, coupled DE-DM, drift, scalar axion on the D1 parameters | limits met |

## E. Late universe
| id | gap | method | pass test |
|---|---|---|---|
| E1 | G30/G62 dark energy | the CC result (C390/C392) vs a light-modulus thawing quintessence from the solved spectrum; w0, wa | the DESI band, or CC labelled |
| E2 | U44 lithium-7 | standard BBN with the derived N_eff and eta_B; late decay of the lightest modulus | Li7/H band |
| E3 | birefringence | axion coupling c_gamma/f from the vacuum; beta | DATA (needs a calibrated beta) |

## L. Lens track (labelled LENS, never PASS)
| id | idea | accepted-physics reading | test with a null |
|---|---|---|---|
| L1 | vortex funnel (H-D2592) | contraction ratio of the surviving settings per engine layer, forward and backward | constant ratio and reciprocal, vs shuffled layers |
| L2 | torsion F(a) (TorsionLambda) | an effective w(a) on the expansion history | fit to DESI DR2 + SN vs w0waCDM, same dof (Delta chi^2, AIC) |
| L3 | +/- dual engines (D2593) | residue number system | done (MAPS-EXACTLY), kept as a regression |
| L4 | E(rho, s) = (sqrt3/2)^s 6 zeta(s) L(s, chi_-3) | Eisenstein series at the orbifold point | identity to 30 digits; zeros on the line to t = 30 |
| L5 | stepped growth / unfolding field (H-D2590) | structure counts per epoch | step test vs a smooth null (data: ask) |
| L6 | element vortex (H-D2591) | r-process share per element | needs an abundance table (ask Danny) |

## H. Measurement and infrastructure
- **H1:** extend Q with per-light pulls z wherever the board has a sigma, a global chi^2 and a p-value with the trials factor (vacua searched).
- **H2:** each new stage is registered in PLAN, the display, the teeth (a control per stage) and the planner rules.
- **H3:** the plan ladder loop runs the items in order, checkpointed, until every row has a verdict.

## Order (leverage first)
1. B1 -> B2 -> B3 -> A1. The quartic terms feed flavour, leptons and the 0.2b flat direction.
2. Then C1, C2, C3 (the vacuum fixes Vol, W0 and g_s).
3. Then A3, A2, A5, A6, A7.
4. Then B4–B8, then D1–D5.
5. Then E1, E2.
6. Then L1–L5. L6 waits for Danny.
7. Then H1.
