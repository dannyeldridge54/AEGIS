# PREREG D2631 — Riemann ladder R3a: the UFE's E(tau,s) computed three independent ways (2026-11-29)
Code: aegis_engine/runs/riemann/epstein.py (V1 theta/Ewald split, Q < 14 cutoff; V2 Chowla-Selberg, K = 40 Fourier terms; V3 knot factorisation, mpmath dirichlet).
Points: tau in {rho, i} x s in {3/2, 2, 0.5+8.0397i, 0.5+14.1347i, 0.7+3i, 0.3+20i}.
 Off the knots, V1 vs V2 at tau in {0.2+1.1i, -0.3+0.95i+0.05, 1.7i}, same s.
Compass: TRIANGULATED if V1, V2 (and V3 at the knots) agree to |rel| <= 1e-9 (where |E| > 1e-6), else |abs| <= 1e-12.
PASS: every point TRIANGULATED.
