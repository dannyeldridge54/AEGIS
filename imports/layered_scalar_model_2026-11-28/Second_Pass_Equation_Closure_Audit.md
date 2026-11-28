# Second-Pass Equation Closure Audit — Addendum

**Scope.** This addendum synthesizes the independent second-pass audits supplied for the layered-scalar equation and its downstream claims. It distinguishes (a) defects or ambiguities demonstrable from the displayed equations, (b) one deliberately conditional minimal effective-theory (EFT) branch that can be tested consistently, and (c) inputs that remain external. Conditional equations below are consistency choices, not a derivation of the proposed higher-dimensional model. No claim of issue-free physical completion, empirical viability, or a fit result is made. References are restricted to works included in the supplied findings.

## 1. Direct verdict

**The original unified equation cannot be completed without additional assumptions.** It is not a closed, uniquely dimensioned variational EFT, does not specify enough geometry or field support to derive its reductions and spectra, and does not define a dimensionally or observationally closed lensing prediction. Multiple incompatible interpretations remain possible. Repairing individual equations does not select among them or establish that they follow from one action.

A minimal, mathematically consistent *test branch* can be stipulated: a four-dimensional Einstein-frame tower of canonical scalars with universal conformal matter coupling, linear subhorizon quasistatic perturbations, the corresponding scalar-force/growth response, and a standard, dimensionally normalized weak-lensing projection. In that branch the direct Weyl response is fixed to its GR-normalized value, \(\Sigma=1\); scalar effects enter lensing through the predicted growth and matter power, not through a second independently appended Yukawa lensing term. This is an adopted conditional EFT, not a reduction derived from the displayed D-dimensional action. A finite-layer mass operator can be tested as a separate conditional origin for a tower only after choosing its geometry, discretization, and boundary problem.

## 2. Newly identified equation-level gaps

The following are gaps in the equations or definitions themselves, not merely missing best-fit parameter values.

1. **Dimensional reduction and Newton normalization.** For a D-dimensional bulk, \([G_D]=\mathrm{mass}^{2-D}\). The displayed relation \(G_4^{-1}=G_D^{-1}\int_0^Ldy\,e^{-2A}\) has mass dimension \(D-3\), whereas \(G_4^{-1}\) must have dimension 2. Integrating only one length is dimensionally valid for an effective five-dimensional coupling, not a full D-dimensional coupling when \(D>5\), unless remaining volumes have already been absorbed. The warp weight also depends on the explicitly declared metric convention.

2. **Mixed representations in the lensing potential.** A real-space convolution is combined with \(\Delta\Phi_{\rm slip}(k)\) without a transform, Fourier convention, or inverse transform. Densities and coefficients in the two terms are not normalized consistently or even fully defined. Under \(\tilde\rho(k)=\int d^3x\,e^{-i\mathbf{k}\cdot\mathbf{x}}\rho(x)\), the Fourier potential has units \(\mathrm{mass}^{-3}\); all terms must be expressed in that same representation and carry compatible units. Lensing is sourced by the Weyl (sum) potential, not automatically by a nonrelativistic fifth-force correction [1].

3. **Unclosed convergence spectrum.** The original \(C_\ell\) expression lacks a defined matter power spectrum \(P_\delta\) with units of volume, and leaves \(W\), \(A\), \(d_f\), and \(\delta G_4\) without units, normalization, or physical meaning. A prefactor alone does not prove that \(C_\ell\) is dimensionless. Its \(\ell/\chi\) argument also omits the usual improved Limber mapping \((\ell+1/2)/f_K(\chi)\), while silently presuming flat geometry. These conventions cannot be repaired by notation alone [2] [3].

4. **Dimensionful log-periodic/profile arguments.** \(r^{m/n_{\rm eff}}\) has units unless \(r\) is divided by a reference length and the field has a separately specified normalization. Likewise, a modulation must use a dimensionless logarithm, such as \(\ln(k/k_\star)\); \(\ln(\ell/\chi)\) is not dimensionally defined.

5. **Bulk, brane, and radion supports are mixed.** The action is integrated over D dimensions but uses Greek-index gauge strengths and a five-form \(A'\wedge F\wedge F\), without stating whether they are bulk components, pullbacks, or terms on a submanifold. A five-form needs five-dimensional support (or an explicit cycle/internal-form construction). A radion is ordinarily a reduced modulus with a reduction-dependent kinetic normalization; writing it as an ordinary D-dimensional bulk scalar requires an explicit uplift ansatz. Neither is supplied.

6. **Action variation and matter-field conflict.** The \(\chi\) kinetic, mass, and quartic operators are scalar-like, but \(\bar\chi\gamma^\mu\chi\) is a spinor current. The action therefore does not describe one consistently specified \(\chi\) field. The layer-difference term has the wrong sign for a positive gradient/potential contribution under the usual mostly-plus Lorentzian convention if its coefficient is positive; its support, measure, field meaning, and normalization are also unstated. “GHY” does not give the required coefficients, normals, boundaries, or interface terms. Consequently, the supplied action does not yield checkable matching equations or establish ghost/tachyon stability [4] [5].

7. **Gauge-sector incompleteness.** No connection, field strength, representations, or boundary data are given for the named \(SU(N)_D\) sector. Abelian kinetic mixing is meaningful only for fields on compatible support, and it is not a vector mass mechanism. A bare Proca mass is not gauge invariant absent symmetry breaking; a Higgs or Stückelberg completion is needed. A nonzero Chern–Simons term additionally needs its support, normalization, gauge variation, and boundary/anomaly completion [6] [7].

8. **Radion slip and matter charge.** For a canonically normalized four-dimensional radion, \([\varphi]=[M_{\rm Pl}]=\mathrm{mass}\), so \([(M_{\rm Pl}^{-1}\partial m_r/\partial\varphi)^2]=\mathrm{mass}^{-2}\). It cannot be added to a dimensionless slip ratio. More fundamentally, a scalar fifth-force charge is a derivative of the logarithm of a source/test-body mass or conformal matter factor, not of the radion's own mass. The supplied equation lacks a metric-potential convention, a matter frame, and physical/comoving wavenumber convention [8] [9].

9. **Orbifold claims are not determined by group order.** \(|\mathbb Z_3^3\times\mathbb Z_6|=162\) is arithmetically correct but implies neither fixed-point counts nor local isotropy orders, fractional oscillator modes, or physical charges. These require the space and actual group action, field representations/projections, and—if “twisted sectors” are meant in a string sense—a worldsheet construction and consistent projections [10] [11] [12].

10. **Discrete scale invariance (DSI) is asserted, not derived.** Geometric layer spacing \(L_\ell=q_{\rm lat}^\ell L_0\) does not imply a discrete scaling equation for the matter spectrum, nor establish \(q_{\rm osc}=q_{\rm lat}\) or its inverse. DSI yields log periodicity only after specifying a scaling functional equation over a domain. A single cosine is a first-harmonic truncation, and its amplitude, phase, pivot, activation window, and validity range are additional modeling choices [13] [14].

11. **Decoherence is not a shear observable as written.** The stated correlator sum lacks operator/coupling dimensions, system Hamiltonian, spectral convention, mode measure, and approximation regime. A generic open-system rate uses bath spectra at system Bohr frequencies; zero-frequency noise is the pure-dephasing special case. Pure dephasing can suppress coherences without damping populations. No bridge is specified from \(\Gamma\) to classical density-amplitude damping, \(P_\delta\), or lensing [15] [16].

12. **Conservation and complete stability remain untestable.** A covariant bulk-plus-interface theory must satisfy distributional Noether/Bianchi balance including exchange across interfaces. Supports, induced measures, and matching conditions are absent, so the balance cannot be checked; no conservation failure is inferred. Positivity of a chosen scalar-chain Hessian alone would not establish stability of the coupled metric, radion, interface, and gauge system.

## 3. Conditional sector-by-sector closures for the selected minimal test EFT

### 3.1 Adopted four-dimensional scalar-tower branch

Use the explicit conditional action

\[
S_{\rm test}=\int d^4x\sqrt{-g_E}\left[\frac{\bar M_{\rm Pl}^2}{2}R_E-\frac12\sum_i(\partial Q_i)^2-\frac12\sum_i m_i^2Q_i^2\right]+S_m[A^2(Q)g^E,\psi_m],
\qquad \ln A=\sum_i\frac{\beta_i Q_i}{\bar M_{\rm Pl}}+O(Q^2).
\]

Here the fields are canonically normalized, \([Q_i]=[m_i]=[k]=[\bar M_{\rm Pl}]=\mathrm{mass}\), and \(a,\beta_i\) are dimensionless. Define \(G_*=(8\pi\bar M_{\rm Pl}^2)^{-1}\). For linear, subhorizon, quasistatic modes, comoving \(k\), negligible scalar anisotropic stress, and a fixed background conformal normalization, put

\[
x_i(k,a)=\frac{k^2}{k^2+a^2m_{i,\rm eff}^2},\quad B=\sum_i\beta_i^2x_i,\quad
\mu_*=1+2B,\quad \eta_*\equiv\frac{\Phi}{\Psi}=\frac{1-2B}{1+2B},\quad
\Sigma_*\equiv\frac{\mu_*(1+\eta_*)}{2}=1.
\]

The convention is \(ds^2=a^2[-(1+2\Psi)d\tau^2+(1-2\Phi)d\mathbf{x}^2]\), with \(k^2\Psi=-4\pi G_*a^2\rho_m\delta_m\mu_*\). If the inverse ratio \(\Psi/\Phi\) is used instead, it is \(1/\eta_*\), and the lensing combination must be transformed consistently. A general nondiagonal mass matrix replaces \(B\) by \(\boldsymbol\beta^T k^2[k^2I+a^2M_{\rm eff}^2]^{-1}\boldsymbol\beta\). The factor 2 is for this canonical universal-coupling convention; it is not a prediction of the original action [8] [9].

A growth equation may be used only with consistent frame definitions. In a physical Jordan frame with conserved pressureless matter and the stated frozen-background assumptions, one conditional form is

\[
D_{,NN}+\left(2+\frac{d\ln H}{dN}\right)D_{,N}-\frac32\Omega_m\mu_*D=0,\qquad N=\ln a.
\]

A varying conformal background or Einstein-frame evolution requires a fresh continuity/Euler and background derivation. Screening is not an unspecified multiplier of \(B\): it requires solving the nonlinear field equation and obtaining source/environment-dependent effective charges. The GR limits are \(\beta_i\to0\) or \(a m_i\gg k\), giving \(\mu=\eta=\Sigma=1\). The unscreened short-range limit gives \(\mu\to1+2\sum_i\beta_i^2\), while \(\Sigma\) remains 1 in this branch. A laboratory Cavendish normalization need not equal \(G_*\) and must not be silently exchanged for it.

### 3.2 Conditional matter spectrum and weak-lensing projection

For a declared homogeneous cosmology and normalized true source distributions \(\int d\chi_s\,n_i(\chi_s)=1\), define

\[
g_i(\chi)=\int_\chi^\infty d\chi_s\,n_i(\chi_s)\frac{f_K(\chi_s-\chi)}{f_K(\chi_s)},\qquad
W_i^\kappa(\chi)=\frac32\Omega_m\left(\frac{H_0}{c}\right)^2\frac{f_K(\chi)}{a(\chi)}g_i(\chi),
\]

and define the matter spectrum by \(\langle\delta(\mathbf{k})\delta^*(\mathbf{k}')\rangle=(2\pi)^3\delta_D(\mathbf{k}-\mathbf{k}')P_\delta(k,z)\), so \([P_\delta]=L^3\). Under the Born/first-order scalar-lensing and Limber assumptions,

\[
C_{\ell,ij}^{\kappa\kappa}=\int d\chi\,\frac{W_i^\kappa W_j^\kappa}{f_K^2(\chi)}\,P_\delta\!\left(\frac{\ell+1/2}{f_K(\chi)},z(\chi)\right)|\Sigma_W(k,z)|^2.
\]

The dimensions give dimensionless \(C_\ell\). In the selected conformal branch set \(\Sigma_W=1\); scalar effects alter the lensing signal through the self-consistent \(P_\delta\), including growth, rather than an additional Weyl/Yukawa term. At sufficiently low multipoles compare against a full projection rather than presume Limber accuracy. Curvature and tomography are handled by \(f_K\) and bin-specific kernels [2] [3] [16] [17] [34] [35].

The proposed log-periodic power modulation may only be added as a separately labelled phenomenological extension:

\[
P_\delta(k,z)=P_{\delta,\rm smooth}(k,z)\left[1+\epsilon_{\rm fr}S(z)\cos\!\left(\frac{2\pi\ln(k/k_\star)}{\ln q_{\rm osc}}+\vartheta\right)\right],
\]

with dimensionless positive \(k,k_\star\) in the same comoving units, \(q_{\rm osc}>1\), dimensionless \(\epsilon_{\rm fr},\vartheta\), and an explicitly chosen window \(S\). The isolated factor is nonnegative for all phases if \(|\epsilon_{\rm fr}|\le1\); tighter caps and late-time activation are assumptions, not theorems. Fix either phase or pivot convention to avoid their reparameterization degeneracy. At zero amplitude, frequency, phase, and activation parameters are unidentified. A search in frequency requires global null calibration. Keep \(\epsilon_{\rm fr}\) distinct from the dark-photon mixing \(\epsilon_{A'}\).

### 3.3 Optional finite-layer operator, not a derived spectrum

If a tower origin is needed for a test, an explicit consistent example is a flat effective five-dimensional interval \([0,L]\) discretized into \(N\) finite-volume cells, with widths \(w_i>0\), centers \(y_i\), edge lengths \(d_i=y_{i+1}-y_i\), and a real canonical scalar. Let \(K=\mathrm{diag}(w_i)\), let each row of incidence matrix \(B_e\) contain \((-1,+1)\) on neighboring sites, and set

\[
H=B_e^T\mathrm{diag}(1/d_i)B_e+m_5^2K+R,\qquad M^2=K^{-1/2}HK^{-1/2},\qquad O^TM^2O=\mathrm{diag}(m_n^2).
\]

For free/Neumann endpoints, \(R=0\). For uniform cells, \(w_i=d_i=a=L/N\),

\[
m_n^2=m_5^2+\frac4{a^2}\sin^2\!\left(\frac{n\pi}{2N}\right),\quad n=0,\ldots,N-1,
\]

and at fixed \(L\), fixed low modes approach \(m_5^2+(n\pi/L)^2\). This chain uses a positive edge potential \((\phi_{i+1}-\phi_i)^2/(2d_i)\), hence a minus sign in the Lorentzian Lagrangian. Boundary conditions, site measures, and any brane terms change the operator and spectrum. This is a conditional discretization only; neither \(q\), \(L_0\), \(N\), \(m_5\), nor the identification of the original \(\lambda_\ell\) with this stiffness is given. Refine at fixed physical \(L\) and check low-mode and source-kernel convergence; the lattice band edge is not a continuum prediction [18] [19] [20].

### 3.4 Dimensional reduction/radion options are separate branches

A possible unwarped compactification would require an explicitly chosen internal space and quotient. For an unwarped product with \(n=D-4\) compact dimensions, \(M_{\rm Pl}^2=M_D^{D-2}V_n\). For a specified metric \(ds_D^2=e^{2A(y)}g^J_{\mu\nu}dx^\mu dx^\nu+h_{ab}dy^ady^b\), no localized Einstein terms, and fixed frame, the curvature coefficient uses the corresponding full internal measure and warp weight (in the stated convention, \(\int d^ny\sqrt h\,e^{2A}\)). A single interval integral is appropriate only after the other dimensions have actually been integrated out. The audits supply a possible \(\mathbb{Z}_3^3\times\mathbb{Z}_6\) action on four hexagonal two-tori as an *illustration* for \(\delta\ge8\); it is an added geometry, not implied by group order 162. Under the supplied relation \(D=5+\delta\), the example \(\delta=8\) has \(D=13\): the separate interval coordinate \(y\) adds one compact dimension beyond the eight dimensions of \(T^8/G\), so this case must not be labeled \(D=12\). It does not by itself furnish string twisted sectors or the supplied fractional spectrum [21] [22].

Likewise, a restricted unwarped breathing-mode reduction with \(n=1+\delta\) compact dimensions could stipulate \(h_{ab}=e^{2\sigma}\bar h_{ab}\), \(g_E=e^{n\sigma}g_J\), and

\[
\varphi=\bar M_{\rm Pl}\sqrt{\frac{n(n+2)}2}\,\sigma,\qquad
\alpha(\varphi)=\bar M_{\rm Pl}\frac{d\ln A}{d\varphi},\qquad m_r^2=V_E''(\varphi_*)>0.
\]

A quadratic local stabilizer around \(V_E'(\varphi_*)=0\) is an independent EFT input. If four-dimensional brane matter is minimally coupled to that Jordan metric, the restricted ansatz gives \(A=e^{-n\sigma/2}\) and \(\beta=-\sqrt{n/[2(n+2)]}\). Neither the ansatz, stabilization, matter localization, nor coupling is established by the original action. A single unscreened radion gives, for point sources, \(U(r)=-G_*m_Am_B[1+2\alpha_A\alpha_B e^{-m_rr}]/r\), with \(\alpha_A=\bar M_{\rm Pl}\,d\ln m_A/d\varphi\). Its force range alone is not a bound; amplitude, source, screening, epoch and the tested likelihood matter [8] [9] [23].

### 3.5 Action, interfaces, gauge fields, and decoherence: excluded from the selected minimal branch

The adopted scalar-tower branch does **not** retain the original ambiguous D-dimensional matter/interface/gauge terms. If an effective 5D interface theory is built separately, one consistent starting choice is \(S_{\rm bulk}=\sum_i\int_{M_i}\sqrt{-g}[M_5^3R/2-(\nabla\phi)^2/2-V_i]\), with properly normalized Gibbons–Hawking–York terms on each region boundary and explicitly declared interface potentials such as \(U_i=\sigma_i(\phi_i^+-\phi_i^-)^2/2\). Vary that specified action to obtain junction and scalar-flux conditions; fix normal conventions, continuity choices, kinetic positivity, and the full kinetic-normalized fluctuation Hessian. This does not follow from the original bulk-integrated layer term [4] [5].

For a separate 4D dark-photon extension, a minimal gauge-invariant choice could be canonical two-U(1) kinetic terms with mixing \(-\epsilon_{A'}F_{\mu\nu}F'^{\mu\nu}/2\), a Stückelberg term \(- (\partial a-m_{A'}A')^2/2\), and explicitly specified vectorlike Dirac matter. The kinetic matrix is positive for \(|\epsilon_{A'}|<1\). This assumes common 4D support and is not a reduction of the original D-dimensional action. Omit the unspecified \(SU(N)_D\) and set the five-form term to zero in the minimal branch; retaining either requires an independent completion, including boundaries/anomalies for Chern–Simons [6] [7].

The decoherence sector is also excluded from the classical shear fit. A well-defined open-system calculation would specify \(H_{\rm int}=\sum_a\lambda_aS_a\otimes B_a\), bath correlator matrix, state and spectral transform. In a stated Markov/secular pure-dephasing limit, zero-frequency spectra enter a dissipator \(-\tfrac12\sum_a\gamma_a(0)[S_a,[S_a,\rho]]\); transition rates use spectra at Bohr frequencies. To multiply a classical power spectrum by \(\exp[-2\int dt\,\Gamma_{\rm eff}(k,t)]\) requires a separate phenomenological identification of a matter-amplitude damping rate and initial time. The supplied correlator does not provide this bridge [15].

## 4. Assumptions newly introduced by the conditional test closure

Every item here is added for consistency and is **not inferred** from the original equation:

- Natural units \(\hbar=c=1\) for field dimensions, with explicit restoration of \(c\) in the displayed lensing kernel; a declared Einstein-frame Planck normalization and metric-potential convention.
- Replacement of the unspecified D-dimensional model by a four-dimensional Einstein-frame effective branch; positive canonical scalar kinetic terms, a diagonal or explicitly specified positive mass matrix, and fixed mode normalization.
- Universal conformal matter coupling \(S_m[A^2g_E,\psi_m]\), dimensionless \(\beta_i\), common reference \(G_*\), and a background conformal normalization fixed over the growth interval. No such universal coupling is derived from the displayed \(g_\ell\phi|\chi_\ell|^2\) term.
- Linear, weak-field, subhorizon/quasistatic response; modes within the relevant sound horizon; negligible scalar anisotropic stress, screening, nonminimal-curvature branch, and additional Weyl sources. Effective masses are the physical background Hessian eigenvalues, not presumed bare masses.
- Pressureless matter and a frame-consistent background/growth equation. For a non-frozen conformal factor or Einstein-frame growth, the perturbation equations must be rederived.
- Born/first-order scalar weak lensing; a declared distance/curvature convention; normalized source distributions; a defined \(P_\delta\), nonlinear prescription and validity range; and response/covariance/nuisances tied to a single survey release.
- Any optional modulation uses a dimensionless pivot and log argument, chosen harmonic/window/range, and fixed phase/pivot convention. It is phenomenological; the positivity bound does not justify a tighter prior.
- Any five-dimensional chain assumes the extra dimensions have already been reduced to a flat effective interval, a real canonical scalar, a specified finite-volume measure, positive edge stiffness, and chosen endpoint conditions. It does not identify the original \(\lambda_\ell\) without an action-level matching.
- Any compactification, radion, dark-gauge, orbifold/string, screening, or open-system sector introduced beyond the selected branch brings its own independent geometry, support, field content, boundary, stability, and approximation assumptions; none is silently bundled into this test EFT.

## 5. Sectors to remove, decouple, or treat as separate extensions

For the minimal test EFT, remove or decouple the following rather than stacking their undefined corrections onto the scalar-tower response:

- **Remove the original real-space Yukawa lensing correction and unspecified \(\Delta\Phi_{\rm slip}\).** In the chosen conformal branch the direct \(\Sigma=1\) response already follows from the same scalar modes. A separately nontrivial Weyl response would need another covariant interaction and joint derivation; do not count the same mode once in growth and again as an unconstrained Weyl term [1] [8] [9].
- **Do not use the original radion slip equation.** Replace it only with a response derived from a specified reduced action, canonical normalization, matter coupling, mass, frame, and screening prescription.
- **Remove or separately close the orbifold/twisted/fractional-charge claims.** They require an actual group action, local isotropy, representations and projections. String twisted sectors additionally need worldsheet data; a mathematical torus quotient does not supply them [10] [11] [12] [21] [22].
- **Omit \(SU(N)_D\), the bare dark-vector mass, and \(A'\wedge F\wedge F\) in the minimal branch.** A separate gauge-invariant 4D Stückelberg/Higgs model, or a fully supported higher-dimensional gauge/Chern–Simons construction with boundary/anomaly completion, is required [6] [7].
- **Omit the decoherence-to-lensing term.** Include it only as a separately named, dimensionful, time- and scale-dependent matter-amplitude damping hypothesis, after deriving or explicitly testing the quantum-to-classical bridge [15] [16].
- **Treat DSI modulation as a separate phenomenological extension**, not an implication of layer spacing. Do not identify \(q_{\rm osc}\) with \(q_{\rm lat}\) without a mapping derivation [13] [14].
- **Treat stabilization, sequestering, cosmic defects, dark relics, and off-centre-observer predictions as separate theories/analyses.** None follows from the group label or present action; claims such as “heavy or projected,” a threshold on mixing, \(\Delta N_{\rm eff}\), a sequestering solution, or an anisotropy ceiling require a specified model and experiment/data likelihood [25] [26] [27] [28] [29] [37] [38] [39] [40] [42].

## 6. Remaining external inputs—and why a KiDS fit cannot determine them

### Theory and normalization inputs still missing

A physical calculation needs: integer \(D,\delta\); whether dimensions beyond \(y\) have already been integrated out; internal topology, metric, volume, warping, quotient action and measure; boundary/interface locations and variational data; localized curvature terms; bulk/brane field supports and index conventions; field representations/parities; complete action and cutoff. The group action, fixed sets, stabilizers, local tangent representations, worldsheet/projection data and physical charge normalization are required before orbifold spectra or fractional charges can be computed.

It also needs the radion uplift/reduction, kinetic basis, stabilization potential, background and physical masses; tower operator, length, sites, boundary conditions, normalized mode profiles and absolute source overlaps; matter frame and universal or species-dependent charges; nonlinear screening mechanism and source/environment; and a covariant definition of any Weyl response. Gauge-sector inputs include the actual gauge fields, representations, charges, mass mechanism, normalization, anomaly/boundary completion, and any hidden-sector thermal history. For decoherence, specify the system, bath, operators, correlator/spectral matrix, time convention, cutoff, and controlled weak-coupling/Markov/secular regime. No numerical masses, couplings, priors, or bounds are supplied by the audit, and none are invented here.

The eight proposed “consistency” thresholds/claims are not consequences of the action and remain unreviewed as empirical limits: (1) **internal orbifold rather than 4D strings** is a scope choice, not implied by group order; a defect statement needs the action, local isotropy, stress and geometry, while observational string bounds need a string-network likelihood [37] [38]; (2) **\(|\epsilon_{\rm fr}|\le0.1\) and late-only activation** are priors, not DSI results—the isolated cosine only gives the mathematical positivity condition \(|\epsilon_{\rm fr}|\le1\), and a primordial-scale effect needs a CMB/LSS forward model [13] [14] [39]; (3) **\(m_r\ge1/{\rm Mpc}\) or screening** is not a model-independent bound without a canonical stabilized mass, dimensionless matter charge, units, environment and named force likelihood [8] [25] [40]; (4) **KK modes heavy or projected** needs a calculated spectrum, normalized overlaps and a selected gravity/astrophysical/cosmological/collider constraint [21] [26]; (5) **dark-photon/scalar thresholds** need particle identity, gauge-invariant mass completion, canonical couplings, production/decay and experiment; mixing \(\epsilon_{A'}\) is distinct from \(\epsilon_{\rm fr}\) [6] [41]; (6) **coldness and \(\Delta N_{\rm eff}\)** need hidden species, masses/distribution, temperature and entropy history, and BBN/CMB/LSS likelihood [27] [28]; (7) **vacuum-energy sequestering** requires an explicit sequestering action/mechanism and its global/boundary assumptions [29]; (8) **off-centre observer and anisotropy \(\le10^{-5}\)** need an inhomogeneous metric/profile, observer position/velocity, defined multipole observable and CMB likelihood; the abstract group or spacing ratio yields none [42]. These are stated as unresolved, not refuted numerical bounds.

### Cosmology and survey inputs still missing

A KiDS inference requires a pinned release/product and blinded status; data vector and ordering; exact bandpower estimator, multipole windows, mask/mode-coupling response and normalization; covariance and its provenance/uncertainty; source redshift distributions and uncertainty; baseline cosmology and priors; shear calibration; intrinsic-alignment, baryonic/nonlinear, photometric-redshift and other nuisance prescriptions; noise/additive-systematic treatment; scale cuts; and the likelihood convention. The theory side also needs primordial normalization/tilt, transfer functions and species, a modified-gravity-valid growth and nonlinear prescription (or defensible scale cuts), and the source/lensing kernels.

The supplied KiDS summary profile is not enough to fill these inputs. It is reported as 120 Blind C entries (15 tomographic pairs by 8 effective multipole centres), with a 120-by-120 covariance block, 30 pair-specific affine coefficients and a searched log-periodic template. The reported minimum \(\chi^2=106.77\), versus 113.97 for a smooth profile (nominal \(\Delta\chi^2=7.20\)), is not reproduced in this audit. Its amplitude reaches the imposed \(-0.1\) boundary; relaxing the bound changes the solution. Frequency and phase are undefined under zero modulation, and frequency was searched, so a regular fixed-parameter \(\chi^2\) likelihood-ratio interpretation is invalid. Only eight multipole centres carry frequency information; projection, mask/window mixing and covariance further reduce or reshape that information. The cited \(q\approx1.97\) spacing threshold is a rough sampling diagnostic, not a theorem for irregular, correlated, windowed bandpowers. Thus this profile is not a release-level cosmological fit, a detection, or physical validation [30] [31] [32] [33].

A KiDS fit can constrain only identifiable combinations of parameters in a fully specified forward model and data likelihood. It cannot, by itself, decide the internal manifold or group action; derive Planck normalization; establish fixed loci or twisted sectors; determine a radion potential or universal matter coupling; assign an absolute tower mass scale/overlap without the source model; establish screening, gauge anomaly completion, sequestering, or a decoherence bridge; or make model-independent bounds from a mass threshold alone. In the tower branch, heavy modes decouple and leave masses/couplings weakly constrained; sufficiently light modes can saturate the scale response. Over a limited projected range, mass scale and coupling trade off, and the sign of a universal charge is invisible in the \(\beta^2\) response. The observable fit cannot resolve unconstrained microscopic assumptions by itself.

## 7. Staged completion and fit protocol

1. **Freeze a theory branch before fitting.** Choose one geometry/reduction and complete the variational action, field supports, boundary/interface terms, matter type, gauge completion, and stability conditions. If these are not supplied, label the exercise a 4D phenomenological EFT test, not a derived higher-dimensional model. Specify the conformal matter coupling, mass basis, source overlaps, reference Newton constant, units, frame and slip convention.
2. **Close the observable.** Define \(P_\delta(k,z)\), source kernels, distances, \(\Sigma_W\), Limber/full-projection regime, and all dimensionful quantities. Apply exactly one Weyl response. Establish how modified gravity changes growth and whether the nonlinear prescription and scale cuts are valid.
3. **Reproduce the pinned GR survey baseline.** Obtain one exact KiDS release/data product and its response, covariance, ordering, cuts, source distributions, nuisance model and likelihood. Reproduce its baseline before adding new physics; centre-evaluated curves are diagnostics, not a substitute for window-convolved theory [30] [31] [32] [33].
4. **Validate implementation.** Check units and normalizations; GR/zero-coupling and heavy-mode recovery; nonnegative finite power/spectra; projection convergence; Limber versus full projection on relevant scales; covariance symmetry, conditioning and positive definiteness; response/noise conventions; and exact data-vector ordering. Test mask/window injection-recovery, E/B and systematics nulls, mock coverage, and parameter recovery.
5. **Fit a restrained tower extension.** Keep geometry, topology, boundary conditions, relative overlaps, cosmology, response, covariance, cuts and survey nuisances fixed relative to baseline. Initially fit at most a physical tower scale and one nonnegative overall coupling strength (or its square), only if those parameters have a defined physical mapping and justified domain. Inspect the whitened Jacobian/Fisher singular directions, profiles, and mass/coupling degeneracies. Calibrate with simulations before expanding to mode-by-mode free masses or charges.
6. **Test DSI only as a later, separate extension.** Predeclare the finite \(q_{\rm osc}\) domain, pivot/phase convention, amplitude parameterization, redshift/scale window, and scale cuts. At fixed frequency, use sine/cosine coefficients if useful; under zero amplitude the frequency remains unidentified. Repeat the entire nuisance fit and frequency scan in null simulations (and injection/recovery) to calibrate look-elsewhere effects and the active amplitude boundary. Do not treat naive \(\Delta\chi^2\) as a regular Wilks statistic; any Bayesian evidence needs explicit proper priors over the scan and is prior-sensitive [31] [32].
7. **Keep optional sectors isolated.** Only after the primary branch is tested should one separately introduce a derived nonminimal-curvature/Weyl response, a DSI-in-power term, nonlinear screening, dark-gauge/relic sector, or decoherence-inspired phenomenology, each with its own action-level closure and predictive likelihood. Freeze implementation and cuts before unblinding; disclose that even a successful conditional fit tests that closure, not completeness of the original theory.

## 8. Authoritative references

These are the sources included in the supplied findings and used for the methodological, mathematical, or conditional statements above. They support general methods and conditional equations; none establishes the specific layered model.

[1]: https://arxiv.org/html/astro-ph/0412120 "Weak lensing in scalar-tensor theories of gravity"
[2]: https://www.aanda.org/articles/aa/full_html/2024/04/aa46110-23/aa46110-23.html "Euclid preparation - XXXVI. Modelling the weak lensing angular power spectrum"
[3]: https://www.annualreviews.org/content/journals/10.1146/annurev.astro.41.111302.102207 "Weak gravitational lensing by large-scale structure"
[4]: https://arxiv.org/html/2304.06752v2 "Gibbons-Hawking-York boundary terms and the generalized geometrical trinity of gravity"
[5]: https://arxiv.org/html/1206.1258v2 "Boundary Terms and Junction Conditions for Generalized Scalar-Tensor Theories"
[6]: https://arxiv.org/abs/2405.08534 "Status of Dark Photons"
[7]: https://arxiv.org/html/1612.09503v1 "Chern-Simons Five-Form"
[8]: https://arxiv.org/html/1403.7377v1 "The Confrontation between General Relativity and Experiment"
[9]: https://arxiv.org/html/1711.09893v1 "A general theory of linear cosmological perturbations: stability conditions, the quasistatic limit and dynamics"
[10]: https://jeff-harvey.com/pdf_files/orbiI.pdf "Strings on Orbifolds"
[11]: https://www.math.toronto.edu/mein/teaching/LectureNotes/action.pdf "Group Actions on Manifolds"
[12]: https://arxiv.org/html/hep-th/9409188 "On Orbifolds with Discrete Torsion"
[13]: https://arxiv.org/html/cond-mat/9707012 "Discrete Scale Invariance and Complex Dimensions"
[14]: https://arxiv.org/html/2403.00432v1 "Revisiting log-periodic oscillations"
[15]: https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.89.015001 "Dynamics of non-Markovian open quantum systems"
[16]: https://academic.oup.com/mnras/article/472/2/2126/4093077 "Precision calculations of the cosmic shear power spectrum projection"
[17]: https://arxiv.org/html/1411.0115v2 "Cosmology with cosmic shear observations: a review"
[18]: https://arxiv.org/html/hep-th/0104005 "Deconstructing Dimensions"
[19]: https://arxiv.org/html/1003.1162v1 "2009 TASI Lecture – Introduction to Extra Dimensions"
[20]: https://arxiv.org/abs/2211.01974 "Discrete approximations to Dirichlet and Neumann Laplacians on a half-space and norm resolvent convergence"
[21]: https://arxiv.org/html/hep-ph/0404096 "TASI Lectures on Extra Dimensions and Branes"
[22]: https://arxiv.org/html/1909.08699 "Introduction to Orbifolds"
[23]: https://arxiv.org/abs/hep-ph/9907447 "Modulus Stabilization with Bulk Fields"
[25]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5856913/ "Tests of Chameleon Gravity"
[26]: https://pdgprod.lbl.gov/~gtest/2026/download/rpp-2025/reviews/rpp2024-rev-extra-dimensions.pdf "85. Extra Dimensions"
[27]: https://arxiv.org/abs/1807.06209 "Planck 2018 results. VI. Cosmological parameters"
[28]: https://arxiv.org/abs/2203.07943 "The physics of light relics"
[29]: https://journals.aps.org/prd/abstract/10.1103/PhysRevD.90.084023 "Vacuum energy sequestering: The framework and its cosmological consequences"
[30]: https://kids.strw.leidenuniv.nl/DR4/KiDS-1000_cosmicshear.php "KiDS-1000 cosmology: Cosmic shear constraints and comparison between two point statistics"
[31]: https://www.robertnz.net/pdf/nuisance2.pdf "Hypothesis testing when a nuisance parameter is present only under the alternative"
[32]: https://arxiv.org/html/1005.1891v3 "Trial factors for the look elsewhere effect in high energy physics"
[33]: https://www.aanda.org/articles/aa/full_html/2022/09/aa42481-21/aa42481-21.html "KiDS and Euclid: Cosmological implications of a pseudo angular power spectrum analysis of KiDS-1000 cosmic shear tomography"
[34]: https://arxiv.org/html/2010.09717v1 "Cosmic shear power spectra in practice"
[35]: https://iopscience.iop.org/article/10.1088/1475-7516/2021/03/067/meta "Cosmic shear power spectra in practice"
[37]: https://arxiv.org/abs/1603.01275 "CMB constraints on cosmic strings and superstrings"
[38]: https://arxiv.org/abs/hep-th/0406141 "Can codimension-two branes solve the cosmological constant problem?"
[39]: https://journals.aps.org/prd/abstract/10.1103/PhysRevD.99.043517 "Searching for oscillations in the primordial power spectrum with CMB and LSS data"
[40]: https://arxiv.org/abs/2009.12399 "Charting the Fifth Force Landscape"
[41]: https://arxiv.org/html/0803.1449v1 "Kinetic Mixing of the Photon with Hidden U1 Gauge Groups in String Phenomenology"
[42]: https://arxiv.org/abs/astro-ph/0607334 "CMB anisotropies seen by an off-center observer in a spherically symmetric inhomogeneous universe"
