# PREREG D2552 — UFE geometry ladder, layer 2 on the 14 saved shapes (geometry/cy_library_v1.json): where can a hidden del Pezzo surface sit?
Locked 29 Nov 2026 before computing. Danny 08:42-08:44: "make a checklist for what you need and run it through the engine" — for the UFE.
## Checklist (what the UFE needs from a shape, in order; this run does items 1-3)
1. chi = +4..+14 (tilt + string scale) — DONE, D2550.
2. Isolated point singularities of the hypersurface (stratum of coordinates with common factor g > 1 meeting the CY in points), their local type C^3/Z_g (a1, a2, a3)
   (transverse weights mod g; must sum to 0 mod g — CY check).
3. Compact exceptional divisors of each point = group elements k (1..g-1) with all three fractional parts {k a_i/g} > 0 and sum = 1 (age-1 interior points).
   Flag P^2 (dP0): type Z_3 (1,1,1). These are local surfaces away from everything else -> candidate hidden-stack homes (the D2536 cure).
4. (next) h11, h21 and the full divisor list from toric data.  5. (next) c2 and intersections: room for the MSSM stacks.  6. (next) engine: hold the volume ~1e4, modulus mass vs D2547.
7. (next) F-theory lift with constant coupling at rho.
Method: |I| = 2 strata with W|_I != 0 (points; transverse = the other 3 coordinates) and |I| = 1 vertices lying on the CY (W has no pure x_i^a; the coordinate x_j with x_i^a x_j in W
is eliminated; transverse = the other 3). Sanity check BEFORE scoring: P(1,1,1,6,9)[18] must show a Z_3 (1,1,1) point -> P^2 (the standard LVS example); if not, stop.
Verdict per shape: HAS-COMPACT (>= 1 compact exceptional divisor), HAS-P2, or NONE. Overall: count.
