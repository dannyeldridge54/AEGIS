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
