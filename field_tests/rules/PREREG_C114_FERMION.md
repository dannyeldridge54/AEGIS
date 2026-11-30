# PREREG C114 — full fermion wheel on the field mirror (locked before any quiver score)

Date: 2026-11-30. Branch cloud-C58-C60. Engine: cubemind_jobs/wheels/fermion.py, lens U42.

## Anchors (registry, M_Z values; 2510.01312 Antusch et al. updated running parameters, 2024 PDG input; NuFIT 6.0 2410.05380 IC19 NO)
Mass ratios: m_u/m_t, m_c/m_t, m_d/m_b, m_s/m_b, m_e/m_tau, m_mu/m_tau, m_b/m_tau (7).
CKM: theta12, theta23, theta13, delta (4). Neutrinos: dm21/dm3l, sin2 th12 (JUNO registry), sin2 th13, sin2 th23 (4). Total n = 15.

## Error model (fixed now)
Mass ratios compared in log10 with a theory/running width of 0.15 dex (M_Z -> M_s running and thresholds unknown at this order).
b/tau: 0.15 dex as well (b-tau unification is an M_PS statement). Angles: relative width max(data sigma, 10%).
sin2 th23: width 0.05 (covers the octant split between IC19 0.561 and IC24 0.470). delta: 0.5 rad.
Pull p: IN |p| <= 2, EDGE 2 < |p| <= 3, OUT > 3.

## Models
M0 control: SM matrices built from the anchors with random unitary rotations must return the anchors (1e-8) — else no verdict (E21).
M1 quiver leading order: Y_u = eps.u, Y_d = Y_e = eps.d (PS bidoublet), Y_nu(Dirac) = Y_u, inverse seesaw with M, mu proportional to 1.
   Free: directions u, d (4 + 4 real). Prediction locked: heavy pairs degenerate (ratio 1), lightest massless; m_e/m_tau = m_d/m_b (PS).
M2 quiver + symmetric deformation c d_ijk (one complex c shared by all sectors): +2 real parameters.
Score: chi2, k (free real parameters), AIC = chi2 + 2k, BIC = chi2 + k ln 15. Multi-start seeds = 64 per model; best reported.
Predictive only if k < n and chi2/(n-k) <= 2. Otherwise reported as "fit, not prediction".
