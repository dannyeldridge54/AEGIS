# Fisher layer: pinch the whole field at once, exactly (plan of record, 2026-12-01 08:05 CT)

## Goal
Get the real physics: a theory where the host geometry plus a few chord numbers produce the observables, with every fitted number visible as a gap.

## Design iterations
- **v1** χ² + finite-difference Hessian + eigen-decomposition.
  - Weaknesses: about 1,000 spins, local only, badly scaled, misses one-sided limits, never separates theory from fit.
- **v2** Gauss–Newton.
  - Residual vector r(θ) and Jacobian J (one spin per dial, two step sizes as a check); Fisher F = JᵀJ.
  - Log or transformed coordinates.
  - One-sided limits as smooth penalties.
  - Run locally inside the islands found by the global chord and pinch scans.
- **v3** A physics instrument.
  - Schur complement: the string centre's own determination with the knobs marginalised = what the theory predicts.
  - Natural priors on knobs, so tension is visible.
  - Stiff-direction count and Laplace evidence per candidate.
  - Forecast bands for unmeasured observables (r, the running, ΔN_eff, τ_p, GW).
  - J as the weighted interaction map, which feeds the 10:00 inventory.
  - Flat directions frozen or merged; stiff ones locked.
  - J columns cached by unit version.
  - Positive control on a toy board.
- **v4** Every light becomes continuous automatically.
  - Only 14 of 56 lighted units output numeric pulls.
  - The board is exec'd from source, so an AST pass rewrites each `L['IN'] if <cmp> else …`. Every comparison also records a signed margin: log ratio when both sides are positive, otherwise the difference over scale. Chains take the minimum.
  - A light's residual is its IN-threshold margin.
  - Light values are unchanged.
  - A coverage report lists any light the rewriter cannot read.
- **v5** The full system.
  - Steps 1–3 of v4 and v5 assembled.
  - Levenberg–Marquardt joint fit from the island replaces breathe, lungs and the metronome for local pinching.
  - The global scans stay for finding islands.
  - The lights stay as the human verdict.

## Build order
1. **Margin rewriter + coverage report.** Control: every margin's sign matches its light on all candidates.
2. **Residual vector + Jacobian**, with the two-step-size check.
3. **Fisher + eigenvalues + toy-board positive control** (rule E21).
4. **LM fit + Schur centre.**
5. **Priors, evidence, forecasts.**
6. **Cache + wiring** into pinch.py and the auto tracks.

## The honest limit
No framework derives physics. This shows exactly which numbers the theory still has to supply (flat directions and the knob layer), and it tests each new formula in seconds.

## Review rounds (08:04–08:10 CT; Danny: "keep going over it until you can't improve the design")

**Round 1 (flaws in v5)**
1. Classify every light into one of three kinds:
   - data pull → χ²;
   - one-sided bound → smooth penalty;
   - theory-consistency condition → a hard constraint, never χ².
2. The residual's identity is the registry key, not the light, so nothing is double counted (the dedupe groups).
3. Use data covariances where we have them (CMB, BAO, SN). At minimum, group correlated data.
4. Non-smooth units: the two-step check flags their Jacobian columns, which fall back to the scans.
5. Discrete choices (host, χ, inflation branch, fermion model) are model choices, compared by evidence.
6. Near a wall the fit is non-Gaussian: use profile likelihoods along the stiff directions, not F⁻¹.
7. Knob priors are preregistered with sources.
8. Report evidence alongside AIC/BIC and the ledger count.
9. Automatic structural changes write deviation entries.

**Round 2**
10. **Leave-one-sector-out validation**: fit everything except sector S, then predict S. This is the real-physics score, reported beside the Schur centre.
11. Every unit carries its source paper and equation, and the adversarial referee rotates through the units on a schedule. Today's worst errors were wrong formulas: the M_s convention, the U10 branching, cores scored twice.
12. Theory O(1) factors become nuisance parameters, and an "unsettled" verdict is made explicit.

**Round 3**
13. **Geometry engine, moved to the top of the build order.** The host CY's Hodge numbers split by the involution, its divisor and cycle volumes at the island Kähler point, the O-plane loci, and the Kähler-metric pieces. Each number turns a geometry stand-in knob into a prediction, checked against the window the pinch already measured.

**Round 4**
Remaining ideas were marginal: a full sampler, GPU, emulators.

**Round 5 (after the pinch run reached its fixed point with no improvement)**
14. **Knob taxonomy**:
    - geometry stand-in (knob_NO3, τ_Y, q): to be computed, never fitted;
    - theory nuisance;
    - phenomenological fit;
    - dead.

    The pinch sort now calls O3 poles "knob-fixable" only because a stand-in moves it. That is wrong: it belongs on the needs-geometry list.
15. The solid-lock signature now includes the string centre (done, C276).
16. Dead detection needs the box-end census AND the local Jacobian slope to agree, so a knob that matters only mid-range is not missed.
17. Every automatic loop gets a time box and a no-progress exit.
18. Machine lock (done, C277).

## Build order (revised)
1. Geometry engine: exact h21±, the O3 count (Lefschetz + direct), cycle volumes at the island.
2. Margin rewriter + light kinds + residuals by registry key.
3. Jacobian + Fisher + toy control.
4. LM fit + profile likelihoods + Schur centre.
5. Leave-one-sector-out validation.
6. Priors, nuisances, evidence, forecasts.
7. Knob taxonomy in the pinch, ledger and sort.
8. Cache + wiring + stop rules.

**Round 6 (pre-message check)**
19. Controls for C250 (scales.control), C264 (scales.control_mx), C266 (the loop-inflaton formulas) and C267 (the AD cutoff) go into controls.py with build step 3.
20. Physics batch, one prereg, run beside build step 1:
    - the exact barrier depth, H_b = m32·sqrt(c/3V) with c from the engine's own LVS potential;
    - the DE–DM coupling test (2611.12792, β_min ≈ 0.05), with β from the thread's effect on the dark-sector masses;
    - A_s from the full LVS prefactor (2403.04831).
21. The 10:00 self-balancing task builds on this plan: the inventory tree uses J as its weighted wiring, and the balancing is the Fisher, profile and pinch loop. It does not build a second system.

**Round 7**: nothing new. The design is converged for now and reopens when a build step teaches us something.

**Rounds 8–15 (08:08 CT; Danny: "keep going over the plan until you cannot find anything else")**
22. **Observable coverage audit.** Check the 177 lights against a reference list: PDG, plus CMB lensing, Lyman-α, isocurvature, spectral distortions, neutron-star cooling and gravity tests. Missing observables are untested ground.
23. **Global goodness of fit.** χ²/dof with its p-value, plus the expected number of EDGEs under the null (look-elsewhere), reported beside the per-light counts.
24. **Fisher thresholds preregistered** (stiff, flat, solid) before the first run.
25. **Geometry-engine data risk.** Locate the host polytope in the repo first. Fallback: Kreuzer–Skarke data via pip or a GitHub mirror. Report before building if neither is available.
26. **Parallel tracks under the machine lock.** The geometry engine (agent) runs with the margin rewriter (main); heavy compute takes the lock, light work runs niced.
27. **One source of truth: SYSTEM_MAP.json.** Every component writes to it, and the 10:00 page, the pinch, the Fisher layer and the reports all read it:
    - dials and lights with their kinds;
    - J edges;
    - windows and locks;
    - the ledger.

    The schema is defined before step 2.
28. **Never auto-bless regress drift.** A re-bless needs a written reason.
29. **Rotate scan outputs.** Commit summaries, not every turn's raw JSON.
30. **Kill criteria.** Each forecast gets a preregistered value that would rule the candidate out.

Rounds 14–15 found nothing new. Converged.

## Build order (final)
0. SYSTEM_MAP.json schema; Fisher-threshold prereg; kill-criteria template.
1. Geometry engine, with the physics batch in parallel (agent + main, under the lock).
2. Margin rewriter + light kinds + residuals by registry key + coverage audit.
3. Jacobian + Fisher + toy control + the four missing controls.
4. LM fit + profile likelihoods + Schur centre + global goodness of fit.
5. Leave-one-sector-out validation.
6. Priors, nuisances, evidence, forecasts with kill criteria.
7. Knob taxonomy in the pinch, ledger and sort.
8. Cache + wiring + stop rules + rotation; the 10:00 page reads SYSTEM_MAP.json.
