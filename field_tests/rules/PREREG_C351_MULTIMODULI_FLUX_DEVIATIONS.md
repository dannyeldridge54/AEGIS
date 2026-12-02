# DEVIATIONS C351
- D1 (before any accepted vacuum or verdict): the first launch was stopped at Danny's request (no progress visible). Diagnostics on 60 fluxes showed Newton could not move:
  |Im z| ~ 150 at the cone tip and a fixed 0.3 step cap. Fixes: step cap scales with |z|; 100 iterations; kappa contraction as one BLAS matmul, the signed-swap pairing,
  all finite-difference columns in one batched call, early stop of converged rows (equations 10x faster, Newton ~6.5x). Teeth unchanged and passing. Rules and windows unchanged.
- D2: live progress written to cloud_runs/C351_progress.json each round (Danny 17:55).
