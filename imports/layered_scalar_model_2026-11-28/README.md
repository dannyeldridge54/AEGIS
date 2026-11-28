# Layered-scalar model completion package

This package presents a **conditional model specification and test plan**, not a completed physical derivation or validated physical fit. The selected test branch is a 4D Einstein-frame canonical scalar tower with universal conformal matter coupling. Under its stated linear, subhorizon, quasistatic assumptions, the scalar tower modifies the force/growth response while the direct Weyl response is conditionally \(\Sigma_*=1\) at the declared \(G_*\) normalization. The higher-dimensional action has not been shown to derive this closure. Nonminimal-curvature and free phenomenological Weyl-tower formulations are kept as separate alternatives.

## Main report and machine-readable specification

- `Full_Gap_Register_and_Test_Ready_Specification.docx` — editable report with conditional derivations, the complete gap register, an audit of all eight original consistency clauses, parameter/identifiability notes, and one test protocol.
- `report_pdf/Full_Gap_Register_and_Test_Ready_Specification.pdf` — rendered report for review.
- `Full_Gap_Register_and_Test_Ready_Specification.md` — cited report source.
- `Full_Gap_Register_and_Test_Ready_Specification_Rendered.md` — build-generated Markdown with display-equation and figure assets.
- `physical_fit_specification.json` — machine-readable branch, assumptions, parameters, required inputs, blockers, and `not_run` physical-fit status. It does not invent priors or report physical results.
- `source_audit.md` — source and KiDS release audit notes.
- `Second_Pass_Equation_Closure_Audit.md` — follow-up audit of equation-level gaps, dimensional consistency, and a conditional EFT closure path; it does not claim to derive or physically fit the original higher-dimensional model.
- `Third_Pass_Gap_Discovery_Audit.md` — a bounded 13-domain audit plus a skeptical sweep, identifying 11 additional conditional closure gaps, followed by one narrowly targeted global-potential/metastability check (12 across the pass and supplement); it explicitly does not claim global exhaustiveness or report a physical fit.
- `Fourth_Pass_Full_Test_Audit.md` — a fresh bounded audit across 13 domains with seven additional conditional closure candidates, plus the rerun test record. It does not claim exhaustiveness, derive the original theory, or report a physical fit.

## Latest bounded audit and reruns

The fourth pass identified conditional checks for active-scalar primordial modes, EFT dispersive positivity under stated UV assumptions, full-sky convergence-to-shear E-mode conversion, composition-dependent WEP, complete positivity of any derived reduced decoherence map, scalar/radion effects on BBN, and local-density-conditioned cosmic shear. These are branch-dependent closure candidates, not demonstrated contradictions.

The available scripts compiled and the fit-specification JSON validated. The eight-site illustrative benchmark reran and its generated CSV invariants passed. The KiDS effective-band-centre summary profile exactly reproduced its saved exploratory output. That profile is not the official likelihood or a physical-model fit. The physical fit remains `not_run` / `blocked_pending_inputs`; see the audit and `physical_fit_specification.json` for scope and blockers.

## Rebuild the report

From this directory, with the project dependencies in `.venv`, system Matplotlib/Pillow available, and the `manus-md-to-pdf` utility installed:

```bash
PYTHONPATH="$PWD/.venv/lib/python3.12/site-packages${PYTHONPATH:+:$PYTHONPATH}" \
  python3 build_test_spec_report.py
manus-md-to-pdf Full_Gap_Register_and_Test_Ready_Specification_Rendered.md \
  report_pdf/Full_Gap_Register_and_Test_Ready_Specification.pdf
```

The DOCX builder renders display equations to PNG assets in `equation_figures/` and inserts the existing benchmark and exploratory-fit figures. Review the generated layouts if editing the source or build script.

## Reproduce the illustrative eight-site benchmark

Requirements: Python 3, NumPy, and Matplotlib.

```bash
python3 benchmark_model.py
```

The script builds an eight-site finite-volume chain with geometric interval ratios, diagonalizes its canonical mass matrix, assigns an explicitly assumed endpoint-weighted Weyl coupling, and writes `benchmark_modes.csv`, `benchmark_parameters.csv`, `benchmark_transfer.csv`, and figures in `completion_figures/`. These values are **illustrative choices**, not observational estimates or physical fit results. In particular, `alpha_W_total=0.10`, `epsilon=0.05`, `q=1.6`, `N=8`, and `m5*a0=0.20` are not fitted physical values.

## Reproduce the limited exploratory KiDS summary fit

The existing script profiles a descriptive log-periodic template against the released KiDS-1000 Blind C `PeeE` summary vector at effective band centres. It uses the matching 120×120 covariance block and a pair-specific affine baseline in log multipole. This is **not** the official KiDS cosmological likelihood.

Download and extract the official KiDS archive from <https://kids.strw.leidenuniv.nl/sciencedata.php>, then run:

```bash
python3 kids_blind_bandpower_fit.py /path/to/bp_KIDS1000_BlindC_...Fid.fits
```

Requirements: NumPy, SciPy, Astropy, and Matplotlib. The script writes `kids_blind_bandpower_fit.json`, `kids_blind_bandpower_fit.csv`, and `kids_blind_fit_plot.png` in its directory. The currently included exploratory output is reproducible but remains only a summary-statistic profile: it samples eight distinct effective band centres, does not convolve through the official band-power response/windows, and omits the official cosmology, redshift, intrinsic-alignment, calibration, scale-cut, and nuisance pipeline. The free-frequency amplitude reaches the imposed `|epsilon| <= 0.1` boundary. The profile improvement is not a detection, posterior, physical constraint, or validated lensing result; it does not fit the physical mass tower or Weyl coupling.

## Physical-fit status and blockers

`physical_fit_specification.json` records the status as **`not_run` / `blocked_pending_inputs`**. A genuine physical fit cannot be run from the supplied information. Hard blockers include the missing internal manifold/group action and dimensional reduction; incomplete variational and interface terms and unresolved `chi` field identity; no derived radion stabilization or 4D matter coupling; no full coupled-potential boundedness/metastability assessment; no physical tower scale or normalized mode-overlap derivation; no microscopic DSI law; and no complete official survey-windowed forward model with its data, response, covariance, nuisance configuration, and priors. The fit plan lists the work and acceptance checks required once these inputs are provided.

## Other included materials

- `Conditional_Derivation_Layered_Scalar_Model.docx` and `derivation_pdf/` — earlier conditional derivation supplement.
- `benchmark_model.py`, `completion_figures/`, and the benchmark CSV outputs — reproducible illustrative tower benchmark.
- `kids_blind_bandpower_fit.py`, `kids_blind_bandpower_fit.json`, `kids_blind_bandpower_fit.csv`, and `kids_blind_fit_plot.png` — limited exploratory fit and its diagnostics.
- `figures/model_pipeline.png` and `equation_figures/` — report figures and rendered display equations.

Do not describe the benchmark or summary fit as a completed derivation or validated physical model fit.
