# Third-Pass Gap-Discovery Audit — Bounded, Not Exhaustive

**Status:** bounded comparative gap-discovery pass; not a proof of completeness, an endorsement of the model, or a physical fit.  
**Date:** 28 November 2026

## What this pass found

Comparing the exact supplied equation with the *Full Gap Register and Test-Ready Specification* and the *Second-Pass Equation Closure Audit*, then consolidating the supplied domain audits and skeptical sweep, yields **11 distinct conditional closure gaps** that were not expressly closed in those earlier reports. They concern: layer-localized scalar counterterms; EFT power counting and perturbative control; possible nonsmooth-boundary joint terms; the dimension of the stated brane; UV matching of the source-weighted tower; scalar cosmological initial data; matter–scalar energy exchange; strong hyperbolicity; a conditional unscreened-radion local-gravity test; reduced shear; and source-selection correlations in shear.

These are added assumptions, calculations, or empirical checks—not eleven demonstrated contradictions. Most apply only after selecting a particular interpretation or observable branch. A subsequent, narrowly targeted literature check adds one further conditional closure item: global boundedness of the coupled scalar potential and, if the chosen vacuum is metastable, its decay lifetime (Finding 12). The accumulated audit therefore records twelve additional closure items across the original pass and this supplement; none is a newly demonstrated contradiction. The audit establishes no general no-go theorem, and it does not certify physical consistency or viability. No physical fit was run.

The one skeptical sweep returned **zero further net-new material findings**. In particular, compactification/reduction, DSI, decoherence and hidden-sector history, orbifold data, and multiple gauge-sector issues were not counted again where the prior reports had already registered them. A string-theory modular-invariance refinement was also not counted as new: the second-pass report already requires a worldsheet construction and consistent projections if the twisted labels are asserted to be string states.

## Scope and comparison method

The audit takes as its scope the equation in `/home/ubuntu/upload/pasted_content.txt`, including its stated bulk dimension `D=5+δ`, codimension-one supports `y=y_ℓ`, orbifold labels, layer/KK tower, radion and slip expressions, lensing potential, convergence spectrum, defect and decoherence expressions, and eight proposed consistency clauses. It compares those claims with both prior reports at:

- `/home/ubuntu/quantum_latticing_model/Full_Gap_Register_and_Test_Ready_Specification.md`
- `/home/ubuntu/quantum_latticing_model/Second_Pass_Equation_Closure_Audit.md`

The supplied domain audits were screened for novelty against those reports, overlapping claims were merged, and the skeptical sweep’s zero-net-new result was retained. External references below are the source URLs supplied with the audits and reported as opened/read there. The sources support general methods or conditional tests; none establishes the specific model. Claims are stated conditionally where the equation does not fix the relevant theory branch.

## Findings surviving the novelty screen

### 1. Brane-localized scalar counterterms from the displayed portal

**Conditional finding.** If `χ_ℓ` is made a scalar, as suggested by its kinetic, mass, quartic and `g_ℓ φ|χ_ℓ|²` terms, the portal permits loops localized on the layer to generate local `φ` operators there. These can include a `φ` tadpole and `φ²` term, and, depending on symmetries and EFT order, localized kinetic and higher operators. Such coefficients are independent matching data unless forbidden by a stated symmetry or fixed by a renormalization prescription. They can affect the background and the physical fluctuation operator, but their size, divergence structure and running cannot be calculated from the supplied information. This is an unclosed quantum-EFT assumption, not evidence of a quantified instability. The brane-EFT literature supports including symmetry-allowed localized operators and matching them; the result is not a model-specific loop calculation. [1] [2]

**Closure test.** Fix `χ` statistics and layer symmetries, regulator/cutoff and renormalization scale. Include and renormalize the allowed localized operators (at minimum testing the tadpole and `φ²` terms), or establish a protection mechanism consistent with the portal. Then recompute the background, matching conditions and kinetic-normalized bulk-plus-layer Hessian.

**Novelty status.** The earlier reports list missing brane terms and a cutoff, and identify the `χ` field-type ambiguity. They do not trace this particular portal into localized scalar counterterms or specify whether their coefficients are protected, tuned or matched. Two supplied audits independently raised this point; they are merged here as one finding.

### 2. EFT power counting and perturbative control

**Finding.** The equation displays a two-derivative truncation but specifies no power counting establishing that omitted bulk and layer operators are negligible for the claimed observables. Nor does it establish that the relevant energies, curvatures, KK/layer modes and interactions lie below both the EFT cutoff and any strong-coupling or perturbative-unitarity scale. General covariance permits higher-curvature terms, and the defect EFT can contain localized operators. Discretizing an extra coordinate does not by itself regulate arbitrarily large momentum in the remaining dimensions. This is a missing validity test, not a demonstrated unitarity violation. [2] [3] [4]

**Closure test.** State the EFT cutoff, matching prescription, power counting, and energy/curvature regime. Include or bound the leading omitted operators to the target precision; compare the predicted modes and observables with the applicable cutoff and strong-coupling scale; and test relevant coupled-channel amplitudes for perturbative control. No numerical scale is implied by the equation.

**Novelty status.** Both prior reports note that the cutoff is missing. They do not close the separate questions of operator ordering and whether the tower/observable regime remains predictive and perturbative below that cutoff.

### 3. Joint terms, if the eventual geometry has nonsmooth intersections

**Conditional finding.** If bulk-region boundaries, layers, orbifold strata or outer boundaries meet at corners where the boundary normal changes discontinuously, face GHY terms alone do not specify the full gravitational variational action: a joint contribution and its orientation/signature conventions may be required. The original equation does not establish that such joints exist, so this is not an unconditional defect. [5] [6]

**Closure test.** Specify the region decomposition and interface intersections. If the relevant boundaries are smooth and have no joints, state and verify that condition. If nonsmooth joints occur, supply the appropriate joint action and derive the associated variation and junction conditions; include a separate localized intersection source only if the model places one there.

**Novelty status.** The prior reports already require GHY/interface and matching data and note unspecified fixed-locus intersections. They do not separately close the codimension-two corner term in the case of a nonsmooth meeting.

### 4. Stated brane dimension versus four-dimensional observer matter

**Finding.** With `D=5+δ`, a locus specified only by `y=y_ℓ` has dimension `D−1=4+δ`; for `δ>0`, the displayed `d^(D−1)x` layer integral is not, by itself, a four-dimensional matter action. If `χ_ℓ` is intended as four-dimensional observer-sector matter, the other `δ` dimensions require additional localization, wrapping/reduction data or a transverse profile. If it is higher-dimensional brane matter, its spectrum and couplings must be reduced before identifying it with four-dimensional matter. The dimension count is direct; the intended interpretation remains unspecified. [7] [8]

**Closure test.** Give the embedding/wrapping or localization in each internal direction, induced metric and transverse profile, and the pullback of `A'`. Then derive and normalize the resulting lower-dimensional fields and couplings.

**Novelty status.** Prior reports flag ambiguous supports, induced measures and pullbacks, but do not explicitly compare this codimension-one support with `D=5+δ` to establish the conditional `4+δ` worldvolume dimension.

### 5. UV prescription and matching of the source-weighted tower response

**Finding.** The Yukawa observable in the equation uses an unrestricted mode sum with unspecified `c_k`. A finite lattice has a finite spectral top, but that top shifts under refinement; neither finiteness at finite size nor convergence of a particular continuum Yukawa sum proves that the prediction is insensitive to modes above the physical EFT cutoff. For a localized source, the response depends on overlaps/residues as well as eigenmasses. A relevant object to test is the source-to-source resolvent, schematically `Jᵀ(p²I+M²)⁻¹J = Σ_n |J·u_n|²/(p²+m_n²)`. This observation does **not** assert that the sum diverges. [9] [10]

**Closure test.** Specify the physical cutoff and source profile/form factor, including the mode treatment above the cutoff. With canonically normalized eigenvectors, calculate the source-weighted response over the claimed EFT momentum/separation range; compare a finite-lattice result with the continuum Green function under fixed-domain refinement; and test sensitivity to admissible cutoff/form-factor changes. Treat unresolved UV sensitivity as matched local data, not a prediction.

**Novelty status.** Prior reports already flag a generic cutoff, low-mode convergence and overlaps. They do not explicitly require cutoff-stability and continuum Green-function matching for the full source-weighted sum entering the stated Yukawa observable.

### 6. Cosmological initial data for the scalar background

**Finding.** After a four-dimensional FLRW reduction and a specified scalar potential, the homogeneous scalar equation is second order. Its trajectory depends on initial field value and velocity, or on an explicitly justified regular/attractor prescription; tracker behavior is conditional on the potential and its dynamics. A symbolic `V(φ)` or a candidate minimum therefore does not determine the scalar fraction, `H(a)` or subsequent growth history. This is a missing initial-value input, not evidence for a particular cosmological outcome. [11]

**Closure test.** Specify the reduction, frame, complete effective potential, matter content, and initial `φ` and `φ̇` at a stated epoch, consistent with the Friedmann constraint. Integrate the coupled background and growth equations and test sensitivity to allowed initial data against a named cosmological likelihood.

**Novelty status.** Earlier reports identify the missing background, potential and cosmological parameters, but do not expressly register the independent scalar initial conditions or a potential-specific attractor prescription.

### 7. Energy exchange from the explicit scalar–matter interaction

**Conditional finding.** If `g_ℓ φ|χ_ℓ|²` is retained as a physical scalar–matter portal, separately conserved matter does not follow automatically: under a scalar interpretation it makes the matter mass term `φ`-dependent, and a consistent fermionic/Yukawa repair would likewise need its exchange law derived. Total conservation does not imply separate conservation of the matter and scalar components. Thus a growth equation derived assuming conserved pressureless matter cannot simply be applied to this interaction without a justified negligible-exchange limit or a frame/redefinition that restores the stated conservation equation. No exchange magnitude or violation is inferred. [12] [13]

**Closure test.** Choose a consistent `χ` field and physical matter frame; derive the stress tensors and transfer current from the completed action. For example, state the convention `ρ̇_m+3H(ρ_m+p_m)=Q`, `ρ̇_φ+3H(ρ_φ+p_φ)=−Q`, derive `Q`, and include the corresponding perturbation continuity/Euler terms. Recover the conserved-matter growth formula only after demonstrating that the exchange vanishes or is negligible in the relevant regime.

**Novelty status.** The prior reports note the `χ` type and frame ambiguities and the need to rederive continuity equations in some frames. They do not explicitly connect the displayed portal to component energy exchange in the growth closure.

### 8. Strong hyperbolicity and Cauchy well-posedness

**Finding.** Ghost/tachyon checks or positivity of a mass Hessian are not the same as strong hyperbolicity of the gauge-fixed coupled field equations with their boundary/interface evolution conditions. The supplied action and data do not define enough of that system to evaluate its principal symbol. Hyperbolicity depends on the completed theory and formulation; no failure of the displayed model is established. [14] [15]

**Closure test.** Once the action, gauge, background and interface conditions are fixed, derive the principal symbol and test strong hyperbolicity and well-posed boundary/interface evolution. Assess the conditional canonical bulk branch on its own terms rather than extending its healthy principal part to the unspecified full system.

**Novelty status.** Earlier reports flag stability, variation and matching gaps, but do not distinguish the gauge-fixed Cauchy/hyperbolicity test from Hessian, ghost or tachyon checks.

### 9. Conditional local-gravity test of the unscreened radion branch

**Conditional correction to the proposed threshold.** The second-pass audit’s *restricted* unwarped breathing-mode reduction gives `n=1+δ` and a universal matter coupling `β=−√[n/(2(n+2))]` if its stated ansatz and Jordan-matter coupling are adopted. For the canonical, unscreened, long-range single-scalar branch, the point-source relation is `γ=(1−2β²)/(1+2β²)=1/(n+1)`. For `n≥1`, this is far from the Cassini result `γ−1=(2.1±2.3)×10⁻⁵` at 1σ. A radion mass near `1/Mpc` in inverse physical-length units has a range far greater than the Solar-System impact scale, so the lower condition `m_r≳1/Mpc` alone is not a local-gravity pass criterion for this conditional branch. This is a conditional empirical conflict, **not** a verdict on the original theory or a screened/short-range branch. [16] [17] [18]

**Closure test.** Fix whether the mass is physical or comoving, derive the actual stabilized mass and matter charges, and either compare the finite-range force with the experiment’s source/impact geometry or calculate screening and effective source charges for the relevant bodies. A claim of screening must be a solution, not an unspecified multiplier.

**Novelty status.** The prior reports say the threshold depends on coupling, units, screening and tested distance and derive the conditional `β`, but do not propagate that `β` through this PPN comparison. No equation correction is made to the original action; this is a correction to how the stated mass threshold could be interpreted under one branch.

### 10. Reduced shear between ideal projection and observed galaxy shapes

**Conditional finding.** The equation’s first-order convergence/shear projection is not automatically the spectrum measured from galaxy ellipticities. The shape estimator responds to reduced shear `g=γ/(1−κ)`; the resulting higher-order corrections can affect the inferred E-mode spectrum and may involve higher-order matter statistics. This is a survey/scale-dependent precision issue, not a contradiction if the intended target is explicitly ideal first-order convergence. [19] [20] [21]

**Closure test.** For the actual statistic, calculate the reduced-shear correction (and required bispectrum) consistently with the gravity model before applying the survey response, or use its scale cuts and end-to-end mocks to show that the effect is below target precision.

**Novelty status.** The prior reports address Born/first-order projection, nonlinear power and estimator response, but do not explicitly distinguish the observed reduced-shear estimator from ideal first-order shear/convergence.

### 11. Source-lens clustering and selection weighting in tomographic shear

**Conditional finding.** A mean source redshift distribution `n_i(z)` and a bandpower response do not necessarily encode correlations between source-galaxy density and foreground lensing (source-lens clustering), or selection changes from magnification/obscuration. These can alter the estimator-weighted tomographic signal. Their size and relevance depend on the survey’s selection, source bias, redshift overlap, scales and estimator; no target-survey correction is asserted. [19] [21]

**Closure test.** Include the relevant source-density weighting and magnification/obscuration selection terms using the survey’s selection response and source information, then forward-model them through the same estimator. Alternatively, bound them below target precision with survey-specific end-to-end mocks and scale cuts. Do not transfer another survey’s numerical estimate without a target-specific test.

**Novelty status.** Earlier reports require true `n_i(z)`, nuisance models, survey responses and scale cuts, but do not expressly list these source-density correlations and selection-weighting effects.

### 12. Global boundedness and metastability of the coupled scalar potential

**Conditional finding.** The prior audits require a specified potential and check local stabilization or a kinetic-normalized Hessian around a selected background. They do not explicitly require checking whether the *full coupled scalar potential* is bounded from below in every large-field direction within the stated EFT domain, or whether lower-lying vacua exist and are sufficiently long-lived. A positive local Hessian establishes only local stability. For the displayed model, the relevant field space would depend on the completed theory and could include `φ`, the radion and other moduli, layer modes, and `χ_ℓ` if `χ_ℓ` is consistently chosen to be a scalar; the portal can affect mixed directions. General multi-scalar boundedness conditions and vacuum-decay calculations are established methods, but neither can be applied without the actual potential, symmetries, coefficients and cutoff. [22] [23] [24]

This is not an unconditional defect. An EFT need only be predictive over its declared field/energy domain; apparent instability beyond its cutoff requires a specified UV completion or stabilizing terms, not an automatic rejection of the low-energy EFT. A metastable vacuum may also be acceptable if its decay probability over the relevant cosmological history is sufficiently small. The current equation supplies neither the necessary potential nor the inputs to make either determination, so no instability or lifetime bound is inferred.

**Closure test.** Specify a consistent field content, all symmetry-allowed scalar interactions and Wilson coefficients, the EFT cutoff and background. Test boundedness of the large-field potential over all coupled scalar directions up to the validity boundary, including renormalization-group running when the claimed range requires it, and identify any competing minima. If the selected vacuum is metastable, calculate the relevant multi-field tunneling rate and integrated decay probability, adding thermal or gravitational effects only where justified by the chosen cosmological history. Alternatively, state and derive the UV stabilization that applies beyond the EFT cutoff.

**Novelty status.** The second-pass report says complete stability is untestable and correctly warns that a positive chosen-chain Hessian is not full coupled-system stability; the radion subsection gives a local-minimum criterion. Neither report expressly distinguishes global bounded-from-below conditions and competing-vacuum lifetime from those local checks. This finding refines that broader stability caveat into a separate test, rather than asserting a new inconsistency.

## Corrections and items deliberately not counted as new gaps

1. **The original equation remains uncorrected here.** The evidence supplied supports no unconditional algebraic repair to the equation on this pass. Findings above are closure requirements or conditional comparisons. The earlier reports already document direct equation-level issues, including the `χ` scalar/spinor conflict, dimensional/support ambiguities, the radion-slip dimension problem, the layer-gradient sign concern under the stated convention, and the unclosed spectrum and lensing expressions.
2. **Make the brane dimensional statement explicit.** `y=y_ℓ` is codimension one; given `D=5+δ`, its measure is over `4+δ` dimensions. This sharpens a prior support ambiguity but is counted once as conditional finding 4, not as an unconditional error.
3. **Qualify the radion threshold.** `m_r≳1/Mpc` or “screened” cannot be read as an established local-gravity compatibility condition. In the restricted universal unscreened breathing-mode branch it admits a long-range scalar conditionally in strong tension with Cassini; the mass threshold alone does not establish screening or short range. This is included once as finding 9.
4. **Do not upgrade conditional issues into contradictions.** No joint is established to exist; no portal loop size is computed; no hyperbolicity failure is shown; and reduced-shear/source-selection corrections have no supplied target-survey magnitude. String modular invariance is not claimed as a new finding because the prior audit already requires worldsheet construction and consistent projections under a literal string interpretation.
5. **No new claim from the zero-net-new sweep.** The sweep confirms the need for EFT validity checks but supplies no further novel item beyond the accumulated cutoff/power-counting and tower-response findings above.
6. **Keep global vacuum tests conditional.** Finding 12 registers a bounded-from-below and, where applicable, vacuum-lifetime calculation as an unclosed test. The symbolic equation does not demonstrate that its potential is unbounded, that a lower vacuum exists, or that any decay is too rapid.

## Prior-audit coverage retained

The first and second reports already identify the main structural closure problems. In particular, they cover:

- Full-D versus one-coordinate Newton normalization; missing internal manifold, quotient, warp measure, group action, fixed sets, representations and reduction frame.
- Action dimensions/supports, missing boundary/interface variation and matching data, layer sign/factor and Hessian concerns, and the scalar-versus-spinor `χ` conflict.
- Radion normalization/stabilization and the dimensional flaw in the supplied slip expression; missing physical matter coupling and source normalization.
- Incomplete gauge sector, bare vector mass, kinetic-mixing support, five-form/Chern–Simons construction, and required anomaly/boundary data.
- Conditional finite-chain construction, boundary conditions, overlaps, fixed-domain refinement and low-mode convergence; missing physical cutoff and generic tower validity.
- DSI premise and log argument, `q_lat`/`q_osc` non-equivalence, finite range/window, phase/pivot and null-amplitude degeneracies, response limitations and scan calibration.
- Conditional growth/lensing branches and their frame, Weyl, nonlinear, survey-window, covariance and likelihood requirements.
- Decoherence bath/spectral assumptions and the absent bridge to classical matter power; dark-sector thermal/abundance history, sequestering mechanism and off-centre observer profile/likelihood.
- Orbifold group order not determining fixed loci or local isotropy; fractional labels/profiles not derived; defect/tension relation conditional on local geometry.

These are not restated as third-pass discoveries. For example, the group-order arithmetic, quotient and warp weights, candidate compactification examples, the generic cutoff, interface matching, conservation balance, DSI inference limits, decoherence conditions and hidden-sector inputs were rechecked but not promoted to new findings. The supplied compactification, orbifold, gauge, DSI and decoherence audits reported no justified addition in their respective comparisons. Their negative findings are retained as scope limits, not claims of global completeness.

## Bounded stopping criterion and exhaustiveness limit

The original third pass stopped under the following **bounded criterion**: (a) compare the original equation and both complete prior reports; (b) screen the supplied domain findings for a distinct claim, a supported source and a closure test; (c) merge duplicate claims; (d) exclude issues already expressly registered and claims that are speculative, branch-dependent without qualification, or unsupported by the supplied evidence; and (e) conduct one skeptical cross-sector sweep for further distinct material findings. On that basis, eleven additions survived and the supplied skeptical sweep contributed zero additional items. A later targeted literature check surfaced Finding 12, showing why this criterion is a stopping rule for that finite pass rather than proof of completeness. This supplement does not justify another broad audit loop before the theory branch and its full scalar potential are specified.

No finite search loop proves that every conceivable gap has been found. The equation leaves its geometry, field representations, symmetries, UV completion, interface structure, background, observables and even some sector interpretations unspecified. Each choice can expose different consistency conditions; the space of possible EFT operators, realizations, observables and relevant literature is not finite or fixed by the input. A further pass could discover another issue, especially after the model is completed or a new branch is selected. “Third-pass exhaustiveness” therefore means systematic closure against the declared inputs and this finite set of audits, **not** mathematical exhaustiveness over all possible completions or theorems.

## Unresolved inputs required to go further

At minimum, the following remain open; several were already listed in the prior audits and are repeated here to make the bounded conclusion actionable:

1. **Geometry and reduction:** exact `δ` and `D`; whether dimensions beyond `y` have already been integrated out; internal manifold, metric, volume and quotient convention; explicit orbifold generator actions, fixed sets, local isotropy, field representations/lifts and boundary conditions; warp solution and frame; localized curvature terms.
2. **Complete action and quantum definition:** signature and curvature conventions; complete field content and consistent `χ` statistics; layer supports, measures and dimensions; boundary/interface/joint geometry; variational and matching conditions; symmetries; regulator, cutoff, renormalization scheme/scale, UV matching, localized Wilson coefficients and power counting.
3. **Background and spectrum:** complete potentials and sources; stabilized background, scalar initial data and matter history; physical kinetic-normalized Hessian; radion and shape-modulus masses/couplings; tower operator, physical interval/length, nodes, endpoint conditions, source profiles and absolute normalized overlaps; fixed-domain continuum matching.
4. **Perturbative validity and evolution:** relevant energy/curvature range, strong-coupling scale and unitarity analysis; gauge-fixed principal symbol and interface evolution data; matter frame, portal transfer current and perturbation equations; screening/source charges; any claimed local-gravity comparison’s physical/comoving mass convention.
5. **Gauge, orbifold and optional sectors:** gauge representations and mass completion; topological-term support and boundary/anomaly completion; worldsheet/lattice/projection data if a literal string spectrum is claimed; open-system state, operators, correlators, cutoff and approximations; hidden-sector production, temperature, decay and abundance; explicit sequestering or observer-profile mechanisms if those claims are retained.
6. **Cosmology and survey:** background parameters and initial conditions; primordial/transfer and nonlinear spectra; source distributions and relevant source-selection information; reduced-shear treatment; exact survey estimator, response, mask, covariance, nuisance model, scale cuts and likelihood; end-to-end validation and null calibration for searched oscillations.

This list is a practical blocker inventory, not a proof that the list exhausts every possible input.

## Physical-fit status

**No physical fit was run for this third-pass audit.** No new numerical likelihood, parameter estimate, exclusion, or empirical bound was computed. The first report’s existing KiDS summary fit is described there as exploratory and not a fit of the physical higher-dimensional model; this audit neither reproduces nor extends it. The conditional Cassini comparison in finding 9 is a sourced analytic consistency check under the stated restricted radion assumptions, not a model fit. The survey-estimator findings identify missing corrections/tests and do not produce target-survey numbers.

## References

[1]: https://arxiv.org/html/hep-ph/0601222 "Effective description of brane terms in extra dimensions"
[2]: https://www.ictp-saifr.org/wp-content/uploads/2020/06/ICTP-EFT-notes-v4.pdf "An Introduction to Effective Field Theories"
[3]: https://arxiv.org/html/2211.09902v2 "Quantum General Relativity and Effective Field Theory"
[4]: https://arxiv.org/html/hep-th/0104005 "Deconstructing Dimensions"
[5]: https://ui.adsabs.harvard.edu/abs/1993PhRvD..47.3275H/abstract "Gravitational action for spacetimes with nonsmooth boundaries"
[6]: https://arxiv.org/html/1704.03232v3 "Comments on Joint Terms in Gravitational Action"
[7]: https://arxiv.org/html/hep-ph/0404096 "TASI Lectures on Extra Dimensions and Branes"
[8]: https://arxiv.org/html/2006.06858v3 "Kinetic Mixing, Dark Photons and Extra Dimensions III: Brane Localized Dark Matter"
[9]: https://arxiv.org/html/2102.05674v1 "Continuum-Mediated Self-Interacting Dark Matter"
[10]: https://link.aps.org/doi/10.1103/PhysRevD.108.045007 "Naturalness and UV Sensitivity in Kaluza-Klein Theories"
[11]: https://arxiv.org/html/1304.1961 "Quintessence: A Review"
[12]: https://arxiv.org/html/1802.09216v2 "Coupled quintessence with a ΛCDM background: removing the σ8 tension"
[13]: https://arxiv.org/html/1709.07087 "Scalar-tensor cosmology at the general relativity limit: Jordan vs Einstein frame"
[14]: https://arxiv.org/html/0801.2372v2 "Hyperbolicity of scalar-tensor theories of gravity"
[15]: https://arxiv.org/html/1710.10155v2 "On the hyperbolicity of the most general Horndeski theory"
[16]: https://arxiv.org/html/1403.7377v1 "The Confrontation between General Relativity and Experiment"
[17]: https://arxiv.org/html/1410.7914v1 "Testing scalar-tensor theories and parametrized post-Newtonian parameters in Earth orbit"
[18]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5856913/ "Tests of Chameleon Gravity"
[19]: https://arxiv.org/html/1411.0115v2 "Cosmology with cosmic shear observations: a review"
[20]: https://link.aps.org/doi/10.1103/PhysRevD.73.023009 "Reduced shear power spectrum"
[21]: https://www.aanda.org/articles/aa/full_html/2024/04/aa46110-23/aa46110-23.html "Euclid preparation - XXXVI. Modelling the weak lensing angular power spectrum"
[22]: https://link.springer.com/article/10.1140/epjc/s10052-016-4160-3 "Vacuum stability of a general scalar potential of a few fields"
[23]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6405039/ "Impact of vacuum stability, perturbativity and XENON1T on global fits of Z2 and Z3 scalar singlet dark matter"
[24]: https://arxiv.org/abs/2608.00216 "Large-Field Vacuum Decay in General Multi-Scalar Theories"
