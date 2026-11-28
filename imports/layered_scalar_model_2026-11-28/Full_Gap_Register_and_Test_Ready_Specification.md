# Layered-Scalar Lensing Model: Full Gap Register and Test Specification

**Status:** conditional derivations and a proposed test protocol; not a completed higher-dimensional theory or a physical fit.  
**Date:** 28 November 2026

## What is established—and what is not

Several mathematical steps can be derived once explicit choices are made: dimensional reduction for a specified product or warped geometry; a restricted breathing-mode radion normalization; a positive finite-volume open-chain scalar operator; conditional scalar-tensor growth and lensing relations; and the standard projection from a three-dimensional matter spectrum to tomographic shear. These results do not derive the model’s missing geometry, orbifold action, radion potential, matter coupling, log-periodic law, or Weyl response from the supplied action.

The earlier eight-site calculation is a reproducible benchmark. The KiDS result is a separate exploratory fit to blinded, effective-centre bandpowers. It is not a fit of the higher-dimensional model, the KK/layer mass tower, or the Weyl coupling. A full physical likelihood cannot be evaluated until the specified hard inputs below are supplied and the survey forward model is implemented.

## 1. A closed conditional branch for testing

To avoid combining incompatible lensing prescriptions, this specification chooses one conditional branch: a four-dimensional Einstein-frame tower of canonical scalars with universal conformal matter coupling. It is a **test closure**, not a reduction already established from the user’s D-dimensional action.

Let \(Q_k\) be the canonically normalized scalar mass eigenstates. The minimal effective action is

\[
S_{\rm test}=\int d^4x\sqrt{-g_E}\left[\frac{\bar M_{\rm Pl}^2}{2}R_E-\frac12\sum_k(\partial Q_k)^2-\frac12\sum_k m_k^2Q_k^2\right]+S_m[A^2(\{Q_k\})g^E_{\mu\nu},\psi_m],
\]

with \(\ln A=\sum_k\beta_k Q_k/\bar M_{\rm Pl}+O(Q^2)\), where \(\beta_k\) are dimensionless charges. A specified finite-volume lattice can supply trial values for \(m_k\) and relative overlaps; the absolute \(\beta_k\) still require a source normalization or a fitted effective coupling.

For linear, subhorizon, quasistatic perturbations in this branch, with negligible scalar anisotropic stress and a common matter coupling, define

\[
x_k(k,a)=\frac{k^2}{k^2+a^2m_k^2},\qquad B(k,a)=\sum_k\beta_k^2x_k.
\]

Using the metric convention
\(ds^2=a^2[-(1+2\Psi)d\tau^2+(1-2\Phi)d\mathbf{x}^2]\), where nonrelativistic matter responds to \(\Psi\), define \(\eta=\Phi/\Psi\) and \(\mu\) as the enhancement of the \(\Psi\)-sourced force relative to the Einstein-frame Newton constant. The conditional relations are

\[
\mu_*(k,a)=1+2B(k,a),\qquad
\eta_*(k,a)=\frac{1-2B(k,a)}{1+2B(k,a)},\qquad
\Sigma_*(k,a)=\frac{\mu_*(1+\eta_*)}{2}=1.
\]

Thus this minimal conformal branch modifies growth through \(\mu_*\), but the direct scalar shifts cancel in the Weyl combination \(\Phi+\Psi\); relative to the stated \(G_*\) normalization it has no independent Yukawa Weyl tower. This is why the earlier phenomenological form \(\Sigma_W=1+\sum_k\alpha_k^W x_k\) must not be added to this branch without deriving additional non-conformal physics. The formula for slip depends on the declared ratio convention: if instead one defines \(\eta=\Psi/\Phi\), the displayed slip is inverted, and the associated definition of \(\Sigma\) must be changed consistently. [5–7]

For a background \(H(a)\) and pressureless matter, the conditional growth equation in \(\ln a\) is

\[
D_{NN}+\left(2+\frac{d\ln H}{dN}\right)D_N-\frac32\Omega_m(a)\mu_*(k,a)D=0,\qquad N=\ln a,
\]

where the equation is only valid over the declared quasistatic linear regime. Nonlinear power must use a validated prescription for the chosen modified-gravity branch; a GR nonlinear emulator cannot silently be assumed valid for arbitrary \(\mu_*\).

The geometric layer ratio \(q_{\rm lat}\) and the oscillation ratio \(q_{\rm osc}\) are kept distinct. A log-periodic factor may be tested as an **optional phenomenological extension**:

\[
P_\delta(k,z)=P_\delta^{\rm tower}(k,z)\left[1+\epsilon_{\rm fr}S(z)\cos\left(\frac{2\pi\ln(k/k_\star)}{\ln q_{\rm osc}}+\vartheta\right)\right],
\quad S(z)=\tfrac12\left[1-\tanh\left(\frac{z-z_t}{\Delta z}\right)\right].
\]

The logarithm must be dimensionless. The single harmonic and activation window are chosen closures, not consequences of geometrically spaced layers. In the primary lattice test, set \(\epsilon_{\rm fr}=0\); add this term only as a predeclared nested extension. Positivity of this isolated multiplicative factor is guaranteed by \(|\epsilon_{\rm fr}|\leq1\), but the proposed tighter \(0.1\) is not a universal bound.

For source bins \(i,j\), the conditional flat/general-curvature Limber projection is

\[
C_{\ell,ij}^{\kappa\kappa}=\int d\chi\,\frac{W_i^\kappa(\chi)W_j^\kappa(\chi)}{f_K^2(\chi)}P_\delta\!\left(\frac{\ell+1/2}{f_K(\chi)},z(\chi)\right)|\Sigma_*(k,z)|^2,
\]

\[
W_i^\kappa(\chi)=\frac32\Omega_m\left(\frac{H_0}{c}\right)^2\frac{f_K(\chi)}{a(\chi)}g_i(\chi),\qquad
 g_i(\chi)=\int_\chi^\infty d\chi_s\,n_i(\chi_s)\frac{f_K(\chi_s-\chi)}{f_K(\chi_s)}.
\]

The actual observable is not an ideal \(C_\ell\) evaluated at band centres. It must be mapped through the survey’s estimator response, masks, binning, cuts, nuisance terms, and covariance. A bandpower prediction has the form \(\mu_a(\theta)=\sum_{\ell}R_{a\ell}^{ij}C_{\ell,ij}(\theta)\), using the exact release-matched response and vector ordering. [8–9]

### Distinct alternatives—not ingredients to mix

1. **Universal conformal scalar branch chosen above:** force/growth changes; direct \(\Sigma_*=1\) in the stated regime and normalization.
2. **Nonminimal-curvature branch:** an explicitly supplied \(F(Q)R\) action can generate a different Weyl response, for example a response proportional to \(F_0/F\) in a specified EFT. Its growth and lensing equations must be derived together from that EFT.
3. **Free phenomenological Weyl tower:** \(\Sigma_W=1+\sum_k\alpha_k^W x_k\). This is a separate ansatz, not derived from the conformal branch or the original action. It may be used only if clearly labelled phenomenological and fitted as an alternative model.

Do not add branches 1–3 together by default. In particular, a scalar fifth-force enhancement does not imply an equal Yukawa correction to light deflection. [6–7]

## 2. Conditional derivations

### 2.1 Gravitational reduction and compactification

Let \(n=D-4=1+\delta\) compact dimensions and normalize the Einstein-Hilbert term as \(S_D=(M_D^{D-2}/2)\int d^DX\sqrt{-G}R_D\), with \(M_D^{D-2}=(8\pi G_D)^{-1}\). For an unwarped product \(G=g_4\oplus h_n\), with no localized four-dimensional curvature terms,

\[
V_n=\int_{\mathcal I/G}d^ny\sqrt{h},\qquad
\bar M_{\rm Pl}^2=M_D^{D-2}V_n,\qquad G_4=G_D/V_n.
\]

For \(ds_D^2=e^{2A(y)}g^J_{\mu\nu}dx^\mu dx^\nu+h_{ab}dy^ady^b\), the coefficient instead contains the warp-weighted volume \(\int\sqrt h\,e^{2A}\). The exponent changes if the metric convention changes. A one-coordinate integral can describe a 5D effective theory only after the other compact directions have been integrated out or absorbed into its effective coupling. [1]

This identity does not supply \(\delta\), \(\mathcal I\), its metric or volume, the warp solution, quotient measure, or localized curvature contributions. The group order \(|\mathbb Z_3^3\times\mathbb Z_6|=162\) does not determine fixed points. Fixed sets \(\mathrm{Fix}(g)=\{p:g\cdot p=p\}\) and stabilizers \(G_p=\{g:g\cdot p=p\}\) require a specific action \(\rho:G\to\mathrm{Diff}(\mathcal I)\). If an effective finite action is isometric and fixed strata have zero bulk measure, the quotient volume may be \(V(\mathcal I/G)=V(\mathcal I)/|G|\); this is not a fixed-point count. [2]

### 2.2 Restricted radion normalization and stabilization

For one isotropic, unwarped breathing mode with fixed reference metric, write \(h_{ab}=e^{2\sigma(x)}\bar h_{ab}\) and \(V(x)=V_0e^{n\sigma(x)}\). The 4D Einstein-frame transformation is \(g^E_{\mu\nu}=e^{n\sigma}g^J_{\mu\nu}\). After the conformal transformation and removal of a total derivative, the scalar kinetic term is canonical for

\[
\varphi=\bar M_0\sqrt{\frac{n(n+2)}{2}}\,\sigma,\qquad \bar M_0^2=M_D^{D-2}V_0.
\]

For a single canonical radion, a local minimum requires \(V_E'(\varphi_*)=0\) and \(m_r^2=V_E''(\varphi_*)>0\). With several moduli, positivity applies to the kinetic-normalized physical Hessian. This is only the normalization and stability test for the restricted ansatz. The supplied action does not give the potential, its minimum, radion mass, shape moduli, kinetic mixing, or matter-frame coupling. The claimed radion-slip formula in the original equation is dimensionally inconsistent for canonical \([\varphi]={\rm mass}\) and cannot be used as a prediction. [1,3]

### 2.3 Open-chain layer operator and its limits

For a selected flat effective 5D interval, discretize \(S_5=-\tfrac12\int d^4x\,dy[(\partial_\mu\phi)^2+(\partial_y\phi)^2+m_5^2\phi^2]\) using nodes \(i=0,\dots,N-1\), positive edge lengths \(a_j\), and finite-volume node weights \(w_i\). Let \(B\) be the nearest-neighbour incidence matrix and choose positive gradient stiffness. Then

\[
K=\mathrm{diag}(w_i),\qquad H=B^T\mathrm{diag}(1/a_j)B+\mathrm{diag}(w_i m_5^2),\qquad M^2=K^{-1/2}HK^{-1/2}.
\]

The eigenvectors obey \(O^TM^2O=\mathrm{diag}(m_k^2)\). Since \(v^THv=\sum_j(v_{j+1}-v_j)^2/a_j+m_5^2\sum_iw_iv_i^2\ge0\) for \(m_5^2\ge0\), the chosen quadratic operator has no negative eigenvalue. For Neumann endpoints and \(m_5=0\), the constant profile is a zero mode. These properties follow from this chosen operator, not uniquely from the original layer term. Periodic and open chains have different spectra. [4]

In a canonical-site basis, \(\phi_i=\sum_k(O_{ik}/\sqrt{w_i})Q_k\). An endpoint source has relative overlaps \(|O_{0k}|^2\) summing to one, but its physical coupling is \(g_k=g_bO_{0k}/\sqrt{w_0}\) for a specified source normalization \(g_b\). The existing eight-site values (\(N=8\), \(q_{\rm lat}=1.6\), \(m_5a_0=0.20\)) are illustrative choices, not inferred physics. Increasing \(N\) at fixed \(a_0\) and \(q_{\rm lat}>1\) does not necessarily refine a fixed interval; a continuum claim needs a fixed-domain refinement prescription.

If the literal Lorentzian Lagrangian contains \(+\lambda(\phi_j-\phi_{j+1})^2\), it has the wrong sign for a positive potential under the usual healthy scalar convention. Define \(V_{\rm edge}=\tfrac12\sum_j\lambda_j(\Delta\phi_j)^2\), which enters \(\mathcal L\) as \(-V_{\rm edge}\). If the factor \(1/2\) is omitted from \(V\), the Hessian has an extra factor of two. [4]

### 2.4 Conditional scalar-tensor closure and slip-convention repair

The universal conformal branch in Section 1 is obtained only after adding a 4D Einstein-frame action and a matter metric \(g^J_{\mu\nu}=A^2(\{Q_k\})g^E_{\mu\nu}\). For each mode the scalar propagator gives the quasistatic range factor \(x_k=k^2/(k^2+a^2m_k^2)\). Couplings enter quadratically in the force. With \(\eta=\Phi/\Psi\), the opposite conformal shifts of the two Jordan-frame metric potentials lead to \(\mu_*=1+2B\), \(\eta_*=(1-2B)/(1+2B)\), and \(\Sigma_*=1\). This cancellation relies on the restricted assumptions listed above. Non-universal charges, anisotropic stress, nonminimal curvature coupling, nonlinear screening, or a different reference for Newton’s constant require re-derivation. [5–7]

The prior summary expressed the slip as \(\Psi/\Phi=(1+2B)/(1-2B)\) while also using \(\Sigma=\mu(1+\eta)/2\). That mixes the inverse slip convention with the conventional \(\eta=\Phi/\Psi\) definition. This specification fixes the metric and ratio convention above so the definitions are internally consistent. The original equation’s radion expression is not a substitute for this derivation.

### 2.5 Conditional cosmological projection and likelihood

Given \(H(a)\), the primordial spectrum, matter contents, source distributions, the perturbation closure, and a stated nonlinear prescription, solve the background and growth equations and construct \(P_\delta(k,z)\). Project it through the source kernels. For the selected conformal branch, use \(\Sigma_*=1\) and let the scalar tower affect lensing only through its self-consistent change to growth and \(P_\delta\), not through a second, independently added Weyl factor. A DSI factor, if retained, is a separately labelled phenomenological change to \(P_\delta\). Full-sky/Bessel treatments may be needed where Limber is inaccurate. [8–9]

For a fixed covariance, a Gaussian bandpower likelihood is

\[
-2\ln\mathcal L=(d-\mu(\theta))^TC^{-1}(d-\mu(\theta))+\ln|C|+N_d\ln(2\pi),\qquad \mu_a(\theta)=\sum_\ell R_{a\ell}C_\ell(\theta).
\]

The covariance, vector order, scale cuts and response must match the chosen data release. If covariance depends on parameters, its determinant and parameter dependence must remain in the likelihood. Survey nuisance parameters must be treated as specified by that release. A point-sampled curve at effective band centres is a diagnostic, not the release likelihood. [9,15]

### 2.6 Conditional discrete-scale-invariance result

If, and only if, the residual observable obeys a specified discrete scaling relation such as \(f(qk)=q^{-d}f(k)\), then after factoring out its smooth envelope the remainder is periodic in \(\ln(k/k_\star)\). A Fourier expansion has harmonics \(2\pi n/\ln q\), with the single cosine as a truncation. This mathematical implication does not establish that the layered model obeys the premise, nor derive the amplitude, phase, pivot, number of harmonics, scale interval, late-time switch, or equality of \(q_{\rm lat}\) and \(q_{\rm osc}\). [5]

### 2.7 Gauge, defects, and decoherence

For two canonically normalized Abelian gauge fields with common support, kinetic mixing is gauge invariant and a positive kinetic matrix requires \(|\epsilon_{A'}|<1\). Kinetic mixing alone does not generate a vector mass; a gauge-invariant massive dark photon needs a Higgs or Stückelberg completion (or explicitly specified symmetry breaking). The differential form \(A'\wedge F\wedge F\) has degree five, so for \(D>5\) its support, internal-form structure, pullbacks, normalization and boundary completion must be specified. The written action also lacks the stated \(SU(N)_D\) field-strength and matter content. [10–11]

For a thin, pure-tension codimension-two defect in Einstein gravity, a conical deficit can obey \(\Delta=8\pi G_D\mu\) under the stated normalization. The special cone \(\mathbb C/\mathbb Z_n\) has \(\Delta=2\pi(1-1/n)\), but \(n\) is the local isotropy order for that transverse action—not the total group order 162. Other stress tensors, warping, finite core size, or higher-curvature terms change the relation. A defect filling our four dimensions and transverse internally is not the same object as a four-dimensional cosmic string. [2,12]

A physical decoherence rate needs a defined system, environment, interaction Hamiltonian, state, operator normalization, correlators or bath spectrum, time window, regulator, and the approximations that yield a Markovian master equation. Transition and pure-dephasing rates use different spectral information. The supplied \(\Gamma\) integral alone is not a rate calculation and contains no stated mechanism linking decoherence to the classical matter power or lensing observable. [14]

## 3. Complete gap register

Status words mean: **conditionally derived**—equation follows after named assumptions; **assumed**—a premise or closure is chosen but not derived; **inconsistent**—the supplied formulation contains a sign, definition or sector mismatch; **data-dependent**—requires a specified experiment, likelihood or physical history.

### G1. D-dimensional reduction, Planck normalization, and meaning of the interval — conditionally derived

**What follows:** for an unwarped product, \(\bar M_{\rm Pl}^2=M_D^{D-2}\mathrm{Vol}(\mathcal I/G)\), subject to the action normalization and absence of localized Einstein terms. A warped product uses a warp-weighted volume.

**What is missing:** integer \(\delta\); internal manifold and metric; volume and quotient conventions; warp solution; localized curvature terms; identification of whether \(y\) is the only compact dimension or a 5D interval after integrating over the other \(\delta\) dimensions. The original one-coordinate Newton relation is not the general unintegrated D-dimensional formula.

### G2. Orbifold action, fixed loci, and twisted sectors — assumed

**What follows:** the direct-product group has order 162. An abstract group order gives neither a fixed-point count nor a twisted spectrum. The other listed layer groups \(\mathbb Z_3,\mathbb Z_6,\mathbb Z_7,\mathbb Z_9\) also have no stated actions, and the effective order \(n_{\rm eff}\) is undefined.

**What is missing:** the space \(\mathcal I\); generator-by-generator actions; effectiveness; representations and parities of every field; lifts to spinors and gauge fields; fixed components and intersections; local normal actions; space-group/lattice data; projections; discrete torsion; and boundary conditions. The fractional-charge expression is algebraically writable but not a physical charge derivation. Likewise, \(\phi_m\sim r^{m/n_{\rm eff}}\) is not a derived twisted-mode profile: fractional angular/momentum labels require a specified monodromy and field representation around a local isotropy action, while any radial power must follow from the local field equation and regularity conditions. The supplied expression gives neither. Local isotropy must be known before using a cone/tension formula.

### G3. Variational completeness, support, dimensions, and stability of the action — inconsistent

**What follows:** a healthy canonical bulk scalar can be specified, but the written action is not enough to determine its interface equations or the layer Hessian. A metric Dirichlet problem needs correctly normalized Gibbons–Hawking–York terms on each relevant boundary; internal interfaces need their own matching data. [3]

**What is missing or inconsistent:** metric signature and curvature/normal conventions; boundary and interface terms; one-sided/two-sided brane prescription; layer field definition, measure, support and coefficient dimensions; edge-potential sign and factor; background solution; kinetic, gradient and mass Hessians to check ghosts and tachyons. The brane \(\chi\) has scalar-like kinetic terms but a spinorial current, so it must be chosen as a scalar or fermion and its full action rewritten accordingly.

### G4. Radion kinetic basis, stabilization, and physical mass — conditionally derived

**What follows:** the single unwarped breathing-mode normalization and minimum criterion in Section 2.2.

**What is missing:** bulk and localized sources, internal curvature/flux, boundary data, backreaction, stabilization potential and minimum, all shape moduli, kinetic mixing, physical matter frame and coupling functions. A proposed quadratic stabilizer is a model choice. The supplied radion-slip formula is dimensionally inconsistent for canonical \([\varphi]={\rm mass}\).

### G5. Layer discretization, physical tower, boundary conditions, and continuum limit — conditionally derived

**What follows:** the positive open-chain finite-volume operator in Section 2.3, for the explicitly selected interval, weights and boundary conditions. Positive quadratic form means no negative mass-squared eigenvalues under those choices.

**What is missing:** derivation of the effective 5D theory from the higher-dimensional action; number and locations of nodes; physical lengths and scale; cutoff; finite-volume weights; brane kinetic/mass terms; orbifold parities; endpoints; source locations; and absolute mode couplings. A fixed-domain refinement prescription is required before claiming convergence to a continuum. The chain is a choice, not the unique consequence of the original \(\lambda_\ell\) term.

### G6. Dark gauge sector and localized matter — inconsistent

**What follows:** kinetic mixing does not itself supply a vector mass. The five-form topological term needs five-dimensional support or an explicit higher-dimensional construction. No non-Abelian dark dynamics are defined by the supplied action.

**What is missing:** gauge group and field strengths; normalizations and supports; charges and representations; Higgs/Stückelberg completion; anomaly and boundary cancellation; a consistent scalar/fermion choice for \(\chi\); current pullback; topological cycle, trace and boundary terms; and the link, if any, to the lensing calculation.

### G7. Discrete scale invariance and the log-periodic signal — assumed

**What follows:** an assumed DSI law yields log-periodic Fourier harmonics.

**What is missing:** a microscopic or observationally motivated DSI relation; mapping between \(q_{\rm lat}\) and \(q_{\rm osc}\); domain of validity; scale-breaking; amplitude; phase; pivot; harmonic content; and redshift window. Use \(\ln(k/k_\star)\), not a logarithm of dimensional \(k\). At zero amplitude, frequency and phase are unidentified; amplitude sign can be absorbed by a \(\pi\) phase shift.

### G8. Matter coupling, fifth force, slip, and screening — conditionally derived

**What follows:** the conditional conformal formulas in Section 1 once the canonical fields, universal matter metric, charges and quasistatic regime are declared.

**What is missing:** derivation of the 4D frame and \(A(Q)\) from the higher-dimensional reduction; species dependence; scalar stress and anisotropic stress; screening; and normalization of the reference Newton constant. Without those inputs, the formulas are not predictions of the supplied action.

### G9. Weyl response and incompatible closures — inconsistent

**What follows:** the force law and the lensing/Weyl response are distinct observables. In the selected universal conformal branch the direct scalar terms cancel in \(\Phi+\Psi\) under stated assumptions. A nonminimal \(F(Q)R\) theory can instead give a different response. A free Yukawa Weyl tower is an independent phenomenological ansatz.

**What is missing:** a single chosen covariant action and its linearized equations. If a nontrivial Weyl tower is desired, specify the nonminimal curvature term, additional anisotropic stress or other mechanism and derive the relation. Separate \(\mu\), \(\eta\) and \(\Sigma\); declare metric and slip convention and Newton-constant normalization. Do not double count force/growth and lensing terms.

### G10. Background cosmology, growth, power spectrum, and projected shear — conditionally derived

**What follows:** for a specified background, source kernels, growth law and matter spectrum, the standard conditional Limber projection.

**What is missing:** cosmological parameters, primordial spectrum, transfer function, matter species, linear/nonlinear prescription, true redshift distributions, intrinsic-alignment and calibration model, scale cuts, estimator windows and covariance. The original \(A(k)\), \(d_f\), and \(\delta G_4(k)\) are ambiguous and dimensionally incomplete; \(\delta G_4\) cannot be equated to \(\Sigma\) without derivation.

### G11. Decoherence rate and observable bridge — data-dependent

**What follows:** standard open-system rates can be derived after specifying the system-bath model and approximations; the given integral alone does not do so.

**What is missing:** operators and normalization; initial state and coherence; bath spectrum/correlators; time window and regulator; Markov/secular assumptions; and an explicit path from decoherence to stress-energy, density perturbations or lensing. Without that bridge this sector is outside the present shear likelihood.

### G12. Eight consistency claims and their supporting physics — assumed or data-dependent

**What follows:** only limited conditional statements: codimension-two tension/deficit in a specified GR geometry; kinetic-matrix positivity; scalar stabilization criteria; and DSI-factor positivity. The listed numerical thresholds are not universal theorems of this model.

**What is missing:** the geometry, UV completions, couplings, mass ranges, particle/cosmological likelihoods, hidden-sector history, sequestering mechanism, and observer-position profile described individually in Section 4. Keep fractal \(\epsilon_{\rm fr}\) separate from kinetic mixing \(\epsilon_{A'}\).

### G13. Meaning and limits of the KiDS summary fit — data-dependent

**What follows:** the existing calculation reproducibly profiles a descriptive log-periodic template against the released Blind C \(P_{\rm EE}^{EE}\) summary vector at effective band centres, using the covariance block. It reaches the imposed amplitude boundary in the \(|\epsilon|\le0.1\) profile and samples only eight distinct band centres.

**What it does not establish:** a physical constraint, detection, posterior, full cosmological likelihood, or fit of the action, tower masses or Weyl coefficients. The band-power response/windows, full cosmology and survey nuisance model are omitted; q/phase scanning needs calibrated nulls and look-elsewhere treatment. These distinctions are preserved in the fit outputs and the official KiDS release documentation. [15]

## 4. Audit of the eight original consistency clauses

The thresholds below are preserved as the user’s proposed conditions, not endorsed as universal bounds.

1. **Internal orbifold; exclude 4D cosmic strings.** This is a scope choice, not a deduction from the action. It requires the actual orbifold action, defect dimension and transverse geometry. If only internal-transverse defects filling four-dimensional spacetime are permitted, say so explicitly and exclude ordinary 4D strings by construction.
2. **\(\epsilon\lesssim0.1\); fractal term late-time only.** This is a prior or test hypothesis. Positivity of the isolated cosine factor only requires \(|\epsilon_{\rm fr}|\le1\). A 0.1 ceiling and late-time activation need a stated CMB/LSS data set, parameterization, scale range and likelihood. If “\(n_s\)” means scalar spectral index, specify how the modulation is prevented from affecting primordial scales.
3. **\(m_r\gtrsim1/{\rm Mpc}\) or screened.** Neither alternative is derived. Limits depend on coupling, physical versus comoving units, background, screening, source profile and the tested distance range. Derive the radion mass first, then apply a named fifth-force or cosmological likelihood.
4. **KK tower heavy or projected.** This is an observational requirement, not a universal mass theorem. “Heavy” depends on coupling and the experiment; “projected” requires zero/suppressed source overlaps or a justified observable selection. Compute physical masses and absolute couplings from the declared boundary problem before applying bounds.
5. **\(\epsilon_{A'}\lesssim10^{-8}\), \(g\lesssim10^{-10}\), or \(m_\phi\gtrsim10\,{\rm TeV}\).** These numerical alternatives are model- and mass-dependent and are not established by the supplied action. Identify the particles, processes and data underlying each bound. Most importantly, \(\epsilon_{A'}\) is dark-photon kinetic mixing and is a different parameter from \(\epsilon_{\rm fr}\), the log-periodic modulation amplitude.
6. **Cold dark sector / \(N_{\rm eff}\).** This requires a thermal history, temperature ratio, particle content, entropy transfer, decoupling and abundance calculation, followed by BBN/CMB/LSS likelihoods. “Cold” and a bound on \(\Delta N_{\rm eff}\) are not derived from the current Lagrangian.
7. **Sequestered vacuum energy.** No sequestering fields, global constraints or boundary mechanism are present. This cannot be claimed as a consequence of the action. Either add and derive an explicit mechanism or mark vacuum-energy sequestering as outside the model.
8. **Observer off-centre; anisotropy \(\lesssim10^{-5}\).** This requires a specified spatial profile/geometry, observer location, transfer to CMB or lensing multipoles, and a named anisotropy likelihood. The number is not derivable from the abstract group or lattice ratio.

## 5. Parameters and identifiability

| Parameter block | Role | Status and fitting treatment |
|---|---|---|
| \(\delta,\mathcal I,h_{ab},G\)-action, warp, boundaries | Higher-dimensional geometry and quotient | Must be supplied; do not infer from group order. Freeze a concrete geometry before physical fitting. |
| \(M_D,V_n\) or effective \(G_5,L\) | Gravitational normalization | Related by reduction only after geometry and normalization are fixed. Avoid fitting redundant forms simultaneously. |
| \(N,q_{\rm lat},a_0,m_5\), node weights, endpoint choice | Conditional mass tower | Benchmark choices are not measurements. Report derived \(m_k\) and overlaps; physical scale and spacing can be degenerate. |
| \(\beta_{\rm site}\) or \(\beta_k\) | Scalar-matter coupling | Use a single site coupling mapped through normalized overlaps if the microscopic source model supports it; otherwise identify the fitted coupling as phenomenological. |
| \(m_r\), radion-matter coupling | Stabilized volume mode | Not estimable from supplied action. Include only after a stabilizing potential and frame coupling are specified. |
| \(\epsilon_{\rm fr},q_{\rm osc},\vartheta,k_\star,z_t,\Delta z\) | Optional DSI extension | Set \(\epsilon_{\rm fr}=0\) in the primary tower test. At null amplitude frequency and phase are non-identifiable; use proper scan calibration. |
| \(\alpha^W_{\rm total}\) | Independent Weyl tower strength | Do not include in the selected conformal branch. Use only in a separately declared phenomenological alternative. |
| \(\theta_{\rm cosmo}\) | Background and baseline spectrum | Must be matched to the survey likelihood; degenerate with amplitude, growth and distances. |
| \(\theta_{\rm survey}\) | Redshift shifts, shear calibration, intrinsic alignments, baryons and other prescribed nuisance terms | Use exact released priors and conventions. They are not optional descriptive pairwise slopes in a physical fit. |

A practical minimal benchmark—once the hard inputs are fixed—would vary a physical tower scale (for example \(a_0^{-1}\) or a reference eigenmass), a positive site coupling \(\beta_{\rm site}\), and the baseline cosmology/survey nuisances. Hold \(N\), topology, boundary conditions and dimensionless shape fixed at documented values in the first fit. Only then consider releasing \(q_{\rm lat}\), radion terms or the optional DSI parameters one block at a time. An unconstrained simultaneous fit of all listed symbols is not identifiable with the eight distinct band centres in the exploratory summary.

## 6. Test protocol and acceptance checks

The fit is ready to be executed **after** the hard inputs are supplied, but its outcome is not pre-validated. Use this fixed sequence:

1. **Freeze the model branch.** Use the universal conformal tower defined here. Explicitly set the slip convention, matter frame, Newton-constant reference, scalar validity range, and whether DSI is null or a predeclared nested extension. Do not activate the free Weyl tower in this branch.
2. **Complete the action and geometry.** Declare \(D,\delta,\mathcal I/G\), generator actions and field representations; action and boundary conventions; interface terms; scalar/fermion content; stabilization; and background solution. Compute the reduced Planck coefficient and canonical moduli from that data.
3. **Derive and validate the tower.** Fix interval and boundary conditions, construct \(K,H\), verify positive kinetic eigenvalues and nonnegative mass spectrum, check the massless zero-mode limit, test uniform-chain/open-versus-periodic limits, normalize overlaps, and demonstrate fixed-domain convergence if claimed.
4. **Map theory to physical perturbations.** Derive \(A(Q)\) or a stated effective coupling, calculate the eigenmode charges, verify quasistatic conditions, and solve growth. Document the nonlinear prescription and its validation domain. Reject any implementation that inserts an independent Yukawa Weyl term into the universal conformal branch.
5. **Reproduce the survey baseline first.** Pin the exact KiDS release and config, vector ordering, data cuts, response/window matrix, covariance, nuisance priors, redshift distributions, intrinsic-alignment convention, calibration model, and cosmological/nonlinear theory. Reproduce its baseline outputs before adding the model.
6. **Forward-model the released observable.** Project tomographic spectra and convolve with the exact released response. Match binning, units and cuts. Include cross-covariance as prescribed. Do not substitute effective-centre samples for the main result.
7. **Fit nested models on identical inputs.** Compare the smooth baseline to the tower extension with the same vector, covariance, response, priors, nuisance treatment and cuts. Report likelihood, priors, posterior/profile intervals, and the exact parameters actually varied. Keep any DSI extension a separate nested test.
8. **Check identifiability and calibration.** Examine whitened Jacobian/Fisher singular values, profiles and posterior correlations; run prior sensitivity, null simulations, frequency-scan calibration, injection/recovery, and parameter-recovery checks. Because phase and frequency are unidentified at \(\epsilon_{\rm fr}=0\), a naive \(\chi^2\), AIC/BIC or single-frequency likelihood-ratio interpretation is not sufficient.
9. **Apply physical and numerical checks.** Test covariance conditioning; response stability; positivity and finite integrals; stability/ghost/tachyon conditions; scale cuts; nuisance robustness; and recovery of GR when couplings vanish or all modes decouple. Publish residuals and machine-readable run configuration.
10. **Handle blinding and claims.** Keep results blinded through validation. Unblind only under the dataset’s rules and after the analysis protocol and cuts are frozen. Report a detection or physical constraint only if the full likelihood, calibration and validation support it.

**Hard blockers before a physical fit:** (a) no explicit internal manifold/action of the finite group or quotient volume; (b) incomplete variational action and inconsistent \(\chi\) field type; (c) no stabilization or derived 4D matter coupling; (d) no physical length-to-mass and overlap normalization; (e) no microscopic DSI law; (f) incompatible Weyl branches not selected by the original action; (g) no complete survey-windowed forward model with its nuisance inputs; and (h) no specified likelihood for the decoherence, sequestering, hidden-sector or off-centre sectors. The existing blinded bandpower fit does not remove any of these blockers.

## 7. Existing fit: exact scope and result

The completed exploratory calculation used the public KiDS-1000 Blind C \(P_{\rm EE}^{EE}\) vector with 120 entries from 15 tomographic pairs and the matching 120×120 covariance block. It fitted a descriptive, pair-specific affine baseline in \(\ln(\ell/300)\) multiplied by a shared log-periodic template at the eight released effective band centres. The fit did **not** pass the spectrum through the official bandpower response or include the official cosmological, redshift, intrinsic-alignment, calibration and scale-cut pipeline. [15]

| Profile | Parameters | \(\chi^2\) (nominal dof) | Difference from smooth |
|---|---|---:|---:|
| Smooth affine null | \(\epsilon=0\), 30 pairwise descriptive coefficients | 113.97 (90) | — |
| Free \(q\), \(\lvert\epsilon\rvert\le0.1\) | \(\epsilon=-0.10\) at bound; \(q\approx2.915\); phase \(\approx2.244\) rad | 106.77 (87) | \(\Delta\chi^2=7.20\) |
| Fixed \(q=1.6\), \(\lvert\epsilon\rvert\le0.1\) | \(\epsilon\approx-0.10\) at bound; phase \(\approx2.205\) rad | 108.08 (88) | \(\Delta\chi^2=5.89\) |
| Sensitivity only, \(\lvert\epsilon\rvert\le0.5\) | \(\epsilon\approx0.166\); \(q\approx2.896\); phase \(\approx5.368\) rad | 105.46 (87) | \(\Delta\chi^2=8.51\) |

The amplitude hitting its imposed limit means the first profile has no interior amplitude estimate. The relaxed-bound row is only a sensitivity check. There are eight distinct band centres with median \(\Delta\ln\ell\approx0.339\), corresponding to a rough log-sampling threshold \(q\approx1.97\); the nominal lattice benchmark \(q=1.6\) is below it, even before response-window smoothing. A frequency scan also incurs a look-elsewhere effect. These figures are not a detection, a physical constraint, or an inference of the tower, \(\alpha_W\), or the original action. The existing script, CSV, JSON and plot remain the reproducible record of this limited calculation.

## 8. Files and reproducibility

The current project package includes the conditional eight-site benchmark, plots and tables, exploratory KiDS script/results, source audit, prior derivation notes, and this full-gap specification. Run the benchmark with `python3 benchmark_model.py`. The summary-fit script accepts the released KiDS FITS path as an argument; its own header documents the required libraries and limitations. See the project README for exact commands. Do not label its summary profile a physical model fit.

## References

1. Csaba Csaki, “TASI Lectures on Extra Dimensions and Branes” — https://arxiv.org/html/hep-ph/0404096
2. Eckhard Meinrenken, “Group Actions on Manifolds” — https://www.math.toronto.edu/mein/teaching/LectureNotes/action.pdf
3. Nathalie Deruelle, Yuichi Sasaki, Misao Sendouda, and Artyom Youssef, “Gibbons-Hawking-York Boundary Terms” — https://arxiv.org/html/2304.06752v2
4. Nima Arkani-Hamed, Andrew G. Cohen, and Howard Georgi, “Deconstructing Dimensions” — https://arxiv.org/html/hep-th/0104005
5. Didier Sornette, “Discrete Scale Invariance and Complex Dimensions” — https://arxiv.org/html/cond-mat/9707012
6. Clifford M. Will, “The Confrontation between General Relativity and Experiment” — https://arxiv.org/html/1403.7377v1
7. Alain Schimd, Jean-Philippe Uzan, and Alain Riazuelo, “Weak Lensing in Scalar-Tensor Theories” — https://arxiv.org/html/astro-ph/0412120
8. Mustapha Ishak, “Testing General Relativity in Cosmology” — https://arxiv.org/html/1806.10122v2
9. “KiDS and Euclid Cosmic-Shear Tomography and Band-Power Response” — https://www.aanda.org/articles/aa/full_html/2022/09/aa42481-21/aa42481-21.html
10. James M. Cline, “Status of Dark Photons” — https://arxiv.org/html/2405.08534v1
11. Pak Hang Chris Lau and Shigeki Sugimoto, “Chern-Simons Five-Form” — https://arxiv.org/html/1612.09503v1
12. “Codimension-Two Branes and Conical Deficits” — https://arxiv.org/abs/hep-th/0406141
13. “Planck 2018 Results VI: Cosmological Parameters” — https://arxiv.org/html/1807.06209
14. Gernot Schaller, “Open Quantum Systems Lecture Notes” — https://bildungsportal.sachsen.de/opal/auth/RepositoryEntry/37074993162/CourseNode/1665973938701416008/openqs03.pdf
15. “KiDS Science Data Products and Public Release” — https://kids.strw.leidenuniv.nl/sciencedata.php

[1]: https://arxiv.org/html/hep-ph/0404096 "Csaki, TASI Lectures on Extra Dimensions and Branes"
[2]: https://www.math.toronto.edu/mein/teaching/LectureNotes/action.pdf "Meinrenken, Group Actions on Manifolds"
[3]: https://arxiv.org/html/2304.06752v2 "Deruelle, Sasaki, Sendouda, and Youssef, Gibbons-Hawking-York Boundary Terms"
[4]: https://arxiv.org/html/hep-th/0104005 "Arkani-Hamed, Cohen, and Georgi, Deconstructing Dimensions"
[5]: https://arxiv.org/html/cond-mat/9707012 "Sornette, Discrete Scale Invariance and Complex Dimensions"
[6]: https://arxiv.org/html/1403.7377v1 "Will, The Confrontation between General Relativity and Experiment"
[7]: https://arxiv.org/html/astro-ph/0412120 "Schimd, Uzan, and Riazuelo, Weak Lensing in Scalar-Tensor Theories"
[8]: https://arxiv.org/html/1806.10122v2 "Ishak, Testing General Relativity in Cosmology"
[9]: https://www.aanda.org/articles/aa/full_html/2022/09/aa42481-21/aa42481-21.html "KiDS and Euclid Cosmic-Shear Tomography and Band-Power Response"
[10]: https://arxiv.org/html/2405.08534v1 "Cline, Status of Dark Photons"
[11]: https://arxiv.org/html/1612.09503v1 "Lau and Sugimoto, Chern-Simons Five-Form"
[12]: https://arxiv.org/abs/hep-th/0406141 "Codimension-Two Branes and Conical Deficits"
[13]: https://arxiv.org/html/1807.06209 "Planck 2018 Results VI: Cosmological Parameters"
[14]: https://bildungsportal.sachsen.de/opal/auth/RepositoryEntry/37074993162/CourseNode/1665973938701416008/openqs03.pdf "Schaller, Open Quantum Systems Lecture Notes"
[15]: https://kids.strw.leidenuniv.nl/sciencedata.php "KiDS Science Data Products and Public Release"
