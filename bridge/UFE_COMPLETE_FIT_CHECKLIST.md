# UFE complete-fit checklist — every parameter of the congruent, stabilised fit (29 Nov 2026, D2577)
Status codes: DERIVED (from structure) · COMPUTED (engine output) · CHOSEN-natural (a value set at a natural O(1)/standard size, not fitted) · CHOSEN-scenario (picks one of the open exits) ·
INPUT (put in by hand) · OPEN (not yet fixed) · TENSION (fixed but in conflict with a check).
Fixed point: D2576 = D2577 outside-in (identical to 1e-9). Registry with every particle: geometry/field_registry_v2.json. Run catalogue: geometry/engine_runs_catalog.json.

## Geometry and the scalar field (inner layers)
| Parameter | Value | Status | Source |
|---|---|---|---|
| Vacuum of the coupling | tau = rho = e^{i pi/3} | DERIVED | knots, densest packing (D2474), species scale |
| Potential function | E(tau, 3/2), sum over all (m,n) strings | DERIVED form; origin CANDIDATE (two readings) | D2496, D2501; stable at pulse 14 (D2568) |
| Euler number chi | +12 | CHOSEN from the library, centred by n_s (data asks 11.94) | D2550, D2556, D2569 |
| Tilt C | 1.08e-6 = chi/(4(2pi)^3 Vol) | COMPUTED | D2537, D2556 |
| alpha'^3 coefficient at rho | xi = -0.1076 (full E(rho,3/2)) | COMPUTED | D2574 lock value |
| Positive-space (loop) strength c | 1.62 | CHOSEN-natural (O(1)) | D2576 |
| Volume | 1.11e4 | COMPUTED from c, xi (analytic two-term hold) | D2576 |
| String scale M_s | 6.75e15 GeV | COMPUTED (matches unification 6.6-7.0e15) | D2576 |
| Plateau height V_inf | (4.63e15 GeV)^4 | INPUT (natural size A = 0.19-0.24) | D2528 |
| Inflaton mass at rho | 4.4e12 GeV | COMPUTED (estimate) | D2571 |
| Volume-modulus mass | ~6.6e3 GeV | COMPUTED (estimate; normalisation flagged) -> TENSION: decays at ~0.06 MeV, below BBN | D2577 |
| P^2 modulus | held | OPEN (full two-modulus check not run; D2575 stopped) | D2575 |
| Hidden stack home | P^2 of the shape | OPEN (rigidity, flux, non-chiral crossings) | D2552, D2536 |
## Visible centre
| alpha_s | 0.1175 (pull -0.56) | CONDITIONAL geometric threshold | v5 row 11 |
| n_s, running, r | 0.97274, -9.6e-4, ~4e-4 | COMPUTED | D2576 |
| Families | 3 | DERIVED (index) | D2524, D2534 |
| Yukawa structure | rank 1 at tree level | DERIVED; light masses, CKM, Koide INPUT | D2534 |
| Neutrinos | theta12 0.318, delta_CP -86 deg, Sum 0.0588 eV | COMPUTED with inputs (fluxes) | v5 |
| Higgs | 125.2 GeV | CONDITIONAL | E8 |
| Gravitino m_3/2 | 2e6 GeV | CHOSEN-scenario (S3) | D2565 |
| Wino | 0.687 TeV (non-AMSB) | INPUT (forward test); mass source OPEN | D2565 |
| Gluino | 4.93 TeV | COMPUTED (engine) | engine |
| Reheating T_R | 8.9e8 GeV | INPUT (record) | I12 |
## Dark side and negative space (outer layer L)
| Dark particle X | 12.8 GeV, asymmetric | INPUT | D2318 |
| Dark photon mass | 1 GeV | CHOSEN (band 0.3-12.8) | D2563 |
| Dark coupling alpha_D, string splitting delta | 0.01, 1e-4 | CHOSEN-natural | D2563 |
| Mixing eps | 8.1e-8 | COMPUTED (in band) | D2576 |
| Negative-space link alpha_N | 1e-3 | CHOSEN-natural | D2564 |
| CMB injection | 3.6e-39 (limit 3.2e-28) | COMPUTED, passes | D2576 |
| Dark-sector decoupling g* | 228.75 (above superpartners) | CHOSEN-scenario | D2564 |
| Delta N_eff | 0.134 | COMPUTED | D2564, D2576 |
| psi in the geometry | — | OPEN | — |
| Wino -> dark decay before 0.51 GeV | required | OPEN (channel not computed) | D2565, D2571 |
## Late universe
| Dark energy (w0, wa) | two dials | INPUT / OPEN (carrier) | L2, L4 |
| Lambda | 1e-122 | INPUT | L1 |
## What blocks "complete" (in order)
1. Volume-modulus mass ~6.6 TeV decays below the BBN floor (TENSION, D2577) — needs m_vol >~ 1.3e5 GeV, i.e. m_3/2 ~ 4e7 GeV at this volume (the same range D2547 found for a safe gravitino, 2.4e7).
2. Full two-modulus numerical hold (rerun D2575) and the loop coefficient's sign for a real shape.
3. Wino mass source and its decay into the dark sector.
4. psi's place in the geometry; dark-energy carrier.
5. Referee pass on D2549-D2577.
