# Fourth-Pass Full Test Audit

## Executive summary

This report synthesizes the supplied structured results from a bounded audit across 13 domains. It does not repeat the research or add findings beyond those results. The novelty screen leaves **seven distinct, conditional closure candidates**: (1) primordial perturbation modes of active scalar/moduli fields, (2) dispersive positivity for higher-derivative Wilson coefficients, (3) full-sky convergence-to-shear E-mode conversion, (4) composition-dependent weak-equivalence-principle testing, (5) complete positivity and trace preservation of any derived reduced decoherence dynamics, (6) scalar/radion effects on BBN abundances, and (7) local-density conditioning of cosmic-shear statistics. The primordial-mode candidate appeared independently in two domains and is counted once here.

These are requirements to resolve in specified model branches, **not demonstrated inconsistencies**. Numerous other plausible candidates were screened out because the existing register already covers them or because they only apply under a theory interpretation not established by the supplied equation. There were no domain failures.

This is a **finite, bounded pass, not exhaustive proof**. **No physical fit or derivation of the original higher-dimensional theory has occurred.** Reproducible code checks and a limited KiDS summary-profile rerun are reported below and must not be mistaken for either.

## Net-new conditional closure candidates

### 1. Primordial perturbation modes of active scalar/moduli fields

**Conditionality.** This matters only if the completed cosmological reduction contains light or otherwise dynamically active scalar/moduli fields whose perturbations can affect observables. It may be inapplicable or negligible if the modes are consistently heavy, integrated out, decoupled, or the regular early-time solution enforces only the adiabatic mode. The audit does not claim that an independent scalar-isocurvature mode must exist.

**Why it was missed by the existing register.** The register discusses primordial spectra and cosmological inputs generically, and the third-pass scalar initial-data finding covers homogeneous background field values and velocities. Neither expressly closes the *inhomogeneous scalar-sector mode basis*, including possible entropy/isocurvature amplitudes and correlations. The same distinct candidate was independently identified in the scalar-potential and cosmology-dynamics domains; it is one gap, not two.

**Feasible closure test.** Once the reduced fields, background, mass/mixing matrix, and early-time regime are specified, derive the gauge-invariant linear perturbation equations and regular initial-mode basis. State which adiabatic and scalar entropy modes are allowed, their primordial amplitudes and cross-correlations, or the mechanism that suppresses them. Propagate the allowed modes through the coupled Einstein–scalar–matter system (or a validated Einstein–Boltzmann implementation) and compare the resulting transfer functions and observables with a named CMB/LSS likelihood. If only adiabatic conditions are used, show that this follows consistently for the selected branch. [1] [2] [3]

### 2. Dispersive positivity for higher-derivative Wilson coefficients

**Conditionality.** Applies if a specified low-energy EFT branch is claimed to admit a conventional local, Lorentz-invariant, analytic, unitary UV completion. It requires additional assumptions and a careful treatment of the massless graviton pole if gravity is dynamical. No violation is established by the supplied action.

**Why it was missed by the existing register.** Existing EFT findings already call for power counting, a cutoff, perturbative control/unitarity, and tower matching. Those are not the same as analyticity- and dispersion-relation positivity constraints on Wilson-coefficient signs or combinations, which can imply a new-state threshold even before perturbative unitarity fails.

**Feasible closure test.** Specify the EFT branch, vacuum, relevant fields, amplitude regime, UV assumptions, and leading symmetry-allowed higher-derivative operators. Derive the relevant scalar scattering amplitudes, including loops at a declared matching order, and apply appropriate pole-subtracted dispersion/positivity bounds. With gravity, justify the graviton-pole subtraction, infrared treatment, and high-energy/Regge assumptions. Compare any inferred new-state threshold with the EFT cutoff and perturbative-unitarity scale. [4] [5] [6]

### 3. Full-sky conversion from convergence to shear E-mode power

**Conditionality.** Relevant when the predicted convergence spectrum is compared directly with a spherical-harmonic cosmic-shear E-mode estimator, especially at low multipoles or for wide-area/high-precision analyses. It need not be a gap if the calculation consistently uses a flat-sky/high-ell convention, or the survey response already performs the conversion.

**Why it was missed by the existing register.** The existing lensing entries cover projection choices, full-sky versus Limber accuracy, survey windows/responses, reduced shear, and source-selection effects. They do not state the distinct spin-2 conversion between scalar convergence and spherical shear E-mode spectra.

**Feasible closure test.** Declare the observable and angular convention. For a full-sky prediction, convert using the stated convention—for example, \(C_\ell^{EE}=[(\ell+2)(\ell-1)/(\ell(\ell+1))]C_\ell^{\kappa\kappa}\)—then apply the survey’s E/B, binning, and response conventions. Alternatively, demonstrate that the flat-sky approximation and retained multipoles keep the difference below the target precision. Verify the relation by projecting a common lensing-potential spectrum into both fields. [7] [8]

### 4. Composition-dependent weak-equivalence-principle (WEP) test

**Conditionality.** Applies only if a completed scalar–matter sector induces nonuniversal scalar charges for ordinary test materials. It is not an independent WEP signal if the scalar does not couple to those materials or the effective charges are universal. No model-specific exclusion follows from the supplied portal alone.

**Why it was missed by the existing register.** Earlier entries flag unspecified matter coupling and conditional fifth-force/local-gravity tests; the third-pass Cassini comparison concerns a restricted universal unscreened branch. Differential acceleration of unlike compositions is a distinct observable that tests differences in material charges, rather than only a universal source charge or metric response.

**Feasible closure test.** In the completed, canonically normalized scalar theory, derive each test body’s mass function and scalar charge, the source profile, screening behavior, and finite-range propagation. Predict differential acceleration for the actual experimental materials and source geometry, then compare with the corresponding WEP likelihood over the relevant scalar-mass range (including the Ti/Pt MICROSCOPE result where applicable). If charges are universal or ordinary matter is uncoupled, document why this test adds no bound; keep separate universal fifth-force/PPN tests as appropriate. [9] [10] [11]

### 5. Complete positivity and trace preservation of reduced decoherence dynamics

**Conditionality.** Applies only if a completion derives or uses a reduced density-matrix evolution. The displayed rate-like correlator expression alone is not a reduced evolution map, and the audit demonstrates no positivity failure.

**Why it was missed by the existing register.** Existing decoherence entries already identify missing system/environment definitions, states, couplings, correlators, approximations, and the missing bridge from a decoherence rate to classical observables. They do not expressly require the mathematical admissibility test of complete positivity and trace preservation for a proposed reduced map.

**Feasible closure test.** Specify the system and environment, joint initial state (including whether it is factorized), interaction, and approximation scheme. Derive the reduced map and test trace preservation and Choi-matrix positivity over the claimed domain. For a time-independent Markovian generator, verify that the Kossakowski matrix is positive semidefinite. For non-Markovian dynamics, test complete positivity of finite-time maps without assuming CP-divisibility unless intended. Delimit or replace any approximation that fails. [12] [13] [14]

### 6. Scalar/radion effects on BBN-era expansion and abundances

**Conditionality.** Applies if the reduced scalar/radion affects radiation-era expansion, effective gravitational strength, particle masses/couplings, or energy transfer during nucleosynthesis. It is not an additional model-specific test if the field is demonstrably fixed, decoupled, and negligible well before BBN.

**Why it was missed by the existing register.** The existing BBN-related coverage is focused on hidden-sector radiation and \(N_{\rm eff}\), while the generic cosmological entries require a background and scalar initial data. They do not expressly close a dynamical gravitational scalar’s trajectory and thermal-threshold effects against primordial helium/deuterium abundances.

**Feasible closure test.** Specify the reduced frame, potential and couplings, initial field data, thermal history, matter/radiation content, and hidden-sector temperatures if relevant. Evolve the coupled scalar–Friedmann background through particle thresholds and run a BBN reaction network for light-element abundances. Compare jointly with a named abundance likelihood and the requisite baryon/neutrino inputs, then check consistency with the same branch’s late-time evolution. If the scalar is claimed irrelevant before BBN, quantify that negligibility. [15] [16]

### 7. Local-density-conditioned cosmic-shear correction

**Conditionality.** Relevant only if the selected survey, scales, and precision make conditioning on the observer’s local matter overdensity non-negligible. The supplied results do not establish its size for any particular survey.

**Why it was missed by the existing register.** Existing lensing entries include reduced shear, source-density correlations, magnification/obscuration selection, estimator response, and survey-window effects. They do not expressly identify conditioning the shear statistic on the observer’s local matter overdensity, a distinct local-environment dependence.

**Feasible closure test.** For a specified survey and scale range, estimate or jointly constrain the smoothed local density contrast and smoothing scale. Calculate the conditional shear-spectrum correction using a suitable matter-bispectrum treatment, propagate it through the estimator/window and covariance, and compare parameter shifts or residuals with a predeclared precision threshold. Include the correction or demonstrate with survey-specific mocks/data that it is negligible; check sensitivity to the bispectrum model. [17]

## Overlaps and screened candidates: already covered

The following were screened but do **not** survive as new gaps because the existing register already covers them:

- **Action, boundary, and interface completion:** layer support and measure, coefficient dimensions, one- or two-sided prescriptions, boundary/interface variations and junction data, endpoint/orbifold conditions, localized operators, corner terms where applicable, and interface conservation/exchange are already represented in G3/G5 and the cited prior-pass findings. General junction-condition literature does not create a distinct model-specific omission here. [18] [19]
- **Higher-dimensional reduction and gravity KK modes:** the full compact-space volume, metric/warp convention, orbifold action and fixed strata, background, radion stabilization, and KK spectrum/truncation conditions are already registered in G1–G5 and original condition (iv). Treating gravitational KK modes as an additional omitted tower duplicates this coverage. [20] [21] [22]
- **Orbifold spectrum and defect geometry:** an abstract group order does not determine the action, fixed loci, isotropy, invariant/twisted spectrum, or defect interpretation. Representations, projections, and discrete-torsion/worldsheet conditions where string states are intended are already covered in G2/G12 and prior orbifold findings; string-specific requirements are conditional, not universal field-theory requirements. [23] [24] [25]
- **Layer/tower operator and continuum limit:** kinetic normalization, edge weights, endpoint conditions, physical scale, source overlaps, cutoff, and a genuine refinement/convergence test for a continuum claim are covered by G5 and third-pass addition 5. A geometric spacing is not itself a derived DSI law. [26] [27]
- **Gauge, matter, and anomaly completion:** the SU(N) versus Abelian field content, scalar-versus-spinor \(\chi\) conflict, gauge-invariant vector-mass completion, kinetic-mixing support, and five-form support/boundary/anomaly completion are already registered. Checking localized anomalies sharpens that existing closure rather than creating another candidate. [28] [29] [30]
- **Generic EFT, radiative and stability issues:** portal-induced localized counterterms, power counting/cutoff, perturbative unitarity, source-weighted tower sensitivity, RG control when needed, and global potential stability/vacuum lifetime are already covered. These do not subsume the separate conditional dispersive-positivity test above. [31] [32]
- **Background cosmology and component transfer:** homogeneous scalar initial data, matter/portal energy exchange, conserved-component assumptions, transfer functions, nonlinear power, and the conditions for using the growth equation are already present in the earlier register. Generic primordial-spectrum requirements do not, however, specify active scalar perturbation modes, which is why the distinct candidate above survives.
- **Other lensing and survey corrections:** mixed real-/Fourier-space Weyl expressions, Weyl closure, projection/kernel definitions, Limber/full-sky radial accuracy, survey response and likelihood, reduced shear, source-selection effects, and the exploratory status of a KiDS summary fit are already registered. They are separate from the conditional spin-2 conversion and local-density conditioning above.
- **DSI, hidden-sector history, and decoherence inputs:** DSI’s premise/domain/window and statistical calibration; dark-sector temperature, production, and abundance history; and the open-system partition, bath data, approximations, and decoherence-to-observable bridge are already covered. The CP test above is a new conditional admissibility check only if a reduced map is introduced.
- **General fifth-force/locality and environmental claims:** unspecified scalar charges, radion formula issues, conditional universal fifth-force/PPN tests, hidden-sector/anisotropy questions, and tower decoupling remain in the prior register. They do not make a model-specific claim here; the composition-differential WEP observable is the distinct conditional addition.

These are **already-covered overlaps or conditional prerequisites**, not further net-new gaps. Where the supplied equation does not establish an interpretation—such as string twisted sectors, nonsmooth boundary intersections, an active scalar mode, or a particular survey regime—the conditional requirement is not treated as a universal defect.

## Domain completion and failures

All **13 of 13 domains completed** according to the structured outputs; **failures: none**.

| Domain | Status | Net-new candidate from domain output |
|---|---|---|
| action-variation | Completed | None; screened items already covered |
| gravity-reduction | Completed | None; screened items already covered |
| orbifold-spectrum | Completed | None; screened items already covered |
| tower-spectrum | Completed | None; screened items already covered |
| scalar-potential | Completed | Scalar/moduli primordial perturbation modes |
| gauge-sector | Completed | None; screened items already covered |
| quantum-EFT | Completed | Conditional dispersive positivity |
| cosmology-dynamics | Completed | Scalar/moduli primordial perturbation modes (same candidate as scalar-potential) |
| lensing-observable | Completed | Full-sky convergence/shear E-mode conversion |
| DSI-statistics | Completed | None; screened items already covered |
| defects-constraints | Completed | Conditional composition-dependent WEP test |
| decoherence-hidden | Completed | Conditional complete-positivity/trace-preservation test |
| cross-sector | Completed | Scalar/radion BBN test; local-density-conditioned shear correction |

## Rerun checks and fit status

The available project scripts were syntax-compiled, and `physical_fit_specification.json` parsed successfully. The illustrative eight-site benchmark reran with `N=8`, `q=1.6`, `L_total/a0=43.0726`, and `m5*a0=0.20`. Its eight dimensionless masses are `[0.200000, 0.212152, 0.232114, 0.267152, 0.353068, 0.528183, 0.880407, 1.726874]`. Regenerated CSV checks passed for positive finite masses, endpoint weights summing to one within rounding, finite positive transfer outputs, and total assumed Weyl weight `0.10`. This verifies only the illustrative operator and script outputs under their declared assumptions; the total Weyl weight is assumed, not fitted.

The exploratory KiDS effective-band-centre profile was rerun on the included Blind C bandpower FITS file. It exactly reproduces the saved JSON: 120 `PeeE` points from 15 tomographic pairs; smooth-null `χ²=113.97088`; free-frequency profile `χ²=106.76679`, with `ε=−0.10` at its imposed bound, `q=2.91500`, and phase `2.24434` rad; fixed `q=1.6` gives `χ²=108.07986`. The amplitude-relaxed sensitivity profile gives `χ²=105.46096` at `ε=0.16569`, `q=2.89634`, and phase `5.36756` rad. Eight distinct band centres give an approximate log-sampling Nyquist diagnostic `q≈1.968`. The regenerated plot was visually checked. These descriptive results use effective band centres rather than official response/windows and omit the full cosmological and survey nuisance likelihood; the scanned `Δχ²` is not a calibrated detection statistic. They do not fit the scalar tower, the higher-dimensional action, or its physical coupling.

**Physical model fit:** remains `blocked_pending_inputs` and `not_run`. The missing action, geometry, field couplings, full forward model, official survey likelihood, and branch-specific inputs prevent a physical parameter fit. The checks above do not resolve those blockers.

## Scope and interpretation

This report classifies missing conditional closure tests; it does not assert that any candidate produces a measurable effect, tension, inconsistency, or exclusion. Candidate applicability depends on branch-specific field content, couplings, cosmological history, amplitudes, EFT assumptions, or survey conventions. The audit inputs do not provide those specifications or likelihoods. This finite pass neither establishes exhaustiveness nor substitutes for a derivation of the original theory or a full physical fit.

## References

[1]: https://journals.aps.org/prd/abstract/10.1103/PhysRevD.68.063505 "Gauge-Invariant Initial Conditions and Early Time Perturbations in Quintessence Universes"
[2]: https://journals.aps.org/prd/abstract/10.1103/PhysRevD.70.043532 "Perturbations in Cosmologies with a Scalar Field and a Perfect Fluid"
[3]: https://arxiv.org/abs/astro-ph/0009268 "Cosmological Perturbations with Multiple Scalar Fields"
[4]: https://arxiv.org/html/hep-th/0602178 "Causality, Analyticity and an IR Obstruction to UV Completion"
[5]: https://arxiv.org/html/1702.06134v1 "Positivity Bounds for Scalar Theories"
[6]: https://arxiv.org/html/2007.15009v2 "Gravitational Positivity Bounds"
[7]: https://academic.oup.com/mnras/article/472/2/2126/4093077 "Precision calculations of the cosmic shear power spectrum projection"
[8]: https://www.aanda.org/articles/aa/full_html/2024/04/aa46110-23/aa46110-23.html "Euclid preparation - XXXVI. Modelling the weak lensing angular power spectrum"
[9]: https://arxiv.org/html/1007.2792v2 "MICROSCOPE: First Results of a Space Test of the Equivalence Principle"
[10]: https://arxiv.org/html/1712.00483v3 "MICROSCOPE mission: final results of the test of the equivalence principle"
[11]: https://arxiv.org/abs/2209.15487 "Scalar-tensor constraints and composition-dependent free fall"
[12]: https://ui.adsabs.harvard.edu/abs/1976JMP....17..821G/abstract "Completely positive dynamical semigroups of N-level systems"
[13]: https://link.aps.org/doi/10.1103/PhysRevA.109.062206 "Complete positivity violation of the reduced dynamics in higher-order quantum adiabatic elimination"
[14]: https://arxiv.org/html/2410.00353v1 "Testing quantum master equations for complete positivity: A direct approach"
[15]: https://arxiv.org/html/astro-ph/9807176 "Big Bang Nucleosynthesis and Tensor-Scalar Gravity"
[16]: https://link.aps.org/doi/10.1103/PhysRevD.73.083525 "Big bang nucleosynthesis constraints on scalar-tensor theories of gravity"
[17]: https://academic.oup.com/mnras/article-abstract/486/4/5061/5426827 "Influence of the local Universe on weak gravitational lensing surveys"
[18]: https://iopscience.iop.org/article/10.1088/1361-6382/ad0fb6 "Junction conditions in a general field theory"
[19]: https://arxiv.org/html/1206.1258v2 "Boundary Terms and Junction Conditions for Generalized Scalar-Tensor Theories"
[20]: https://arxiv.org/html/1003.5374v2 "Consistent massive truncations of IIB supergravity on Sasaki-Einstein manifolds"
[21]: https://arxiv.org/html/1101.5312v1 "Consistent truncations with massive modes and holography"
[22]: https://ar5iv.labs.arxiv.org/html/gr-qc/9805018 "Kaluza-Klein Gravity"
[23]: https://jeff-harvey.com/pdf_files/orbiI.pdf "Strings on Orbifolds"
[24]: https://arxiv.org/html/hep-th/9409188 "On Orbifolds with Discrete Torsion"
[25]: https://www.math.toronto.edu/mein/teaching/LectureNotes/action.pdf "Group Actions on Manifolds"
[26]: https://arxiv.org/html/2211.01974v3 "Discrete approximations to Dirichlet and Neumann Laplacians on a half-space and norm resolvent convergence"
[27]: https://link.springer.com/article/10.1007/s10092-018-0288-x "Spectral analysis of finite-dimensional approximations of 1d waves in non-uniform grids"
[28]: https://arxiv.org/html/hep-th/0110073 "Anomalies in orbifold field theories"
[29]: https://journals.aps.org/prd/abstract/10.1103/PhysRevD.68.105002 "Localized anomalies in orbifold gauge theories"
[30]: https://arxiv.org/html/1612.09503v1 "Chern-Simons Five-Form"
[31]: https://arxiv.org/html/hep-ph/0601222 "Effective Description of Brane Terms in Extra Dimensions"
[32]: https://arxiv.org/html/2211.09902v2 "Quantum EFT and higher-derivative operator considerations"
