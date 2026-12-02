# C014 — PC session handoff: the flux number W0 (gap R2) — 2 Dec 2026, from the cloud coordinator

For the PC agent. Read this top to bottom before touching anything. Code branch: `cloud-C58-C60`, folder `cubemind_jobs/wheels/`
(on the PC: wherever the wheel is installed per `bridge/WHEEL_SETUP_FOR_PC.md`). Plan sheet: `cubemind_jobs/wheels/R2_FLUX_PLAN.md`.

---

## 1. The one-paragraph picture
The UFE board (lead candidate `quiver_onehost_lbu`, 134/136 scored lights IN, chi2/dof 1.25) needs an explicit type IIB flux vacuum on its
host Calabi-Yau, P(7,2,12,6,3)[30] (h11 = 13, h21 = 49, chi = -72; lead host id a723d5aa1c7b:x2), with string coupling g_s = 0.121 and flux
superpotential W0 = 10 (both DERIVED on the board), inside the D3 tadpole room of 88 (136 total minus 48 used by the dark wall). Gaps G13 and
G26 are held only by the W0 knob until that vacuum exists. Over Dec 1-2 we built a complete flux-vacuum engine and ran it every way we could.
Result: no controlled vacuum exists in the large-complex-structure region at tadpole <= 88. The published literature hits the same wall at
h21 ~ 50. The way forward is structural, and this handoff lays out the plan.

## 2. What was done (all locked before scoring, all committed)
| Test | What | Result | Files (in cubemind_jobs/wheels/) |
|---|---|---|---|
| C375 | random sparse fluxes, 46 worldsheet-instanton lines (GV = 1), 43 toric mirror moduli | 3052 tried, 0 converged | c375_search.py, fluxmm.py (MMI) |
| C378 lattice | fluxes built backwards: Hodge-norm + IASD lattice (Q = 2N exactly on vacua), anchored at the derived g_s, W0 by closest-vector (Kannan) | near-ISD candidates everywhere (gap 0.1-0.5 %, N <= 88) | inverse_flux.py: hodge, anchored_candidates |
| C378 tracer | arclength continuation with EXACT Jacobian; catchers: fold, conifold step, leap at branch points, Gmin; flop-wall continuation (exact polylogs, polylog_c.py; model MMIC); runaway floor; re-lensing; endgame | 69 integer endpoints, 0 controlled: 68 runaway, 1 unphysical; closest g_s 0.03-0.04, W0 15-17 at a conifold point | inverse_flux.py: arc, jac_exact, endgame, classify, census |
| C378 pinch | GKP throat (M, K) on a conifold line, rest kept off the throat | clean throat + derived values needs N ~ 2e4-1e5 | inverse_flux.py: pinch_* |
| C379 B | more tadpole room: bands 89-300, 301-1000, 1001-3000 | 89-300 like <= 88 (hold 93-98 %, run away); 301-1000 no candidates; 1001-3000 lost at once | inverse_flux.py: c379_run |
| C379 C | small-W0 route (perturbatively flat vacua, DKMM 2019) | full-rank N needs tadpole ~700 (rank 10 @ 62 ... 40 @ 606); board breaks at W0 <= 1 (14-17 OUT) | pfv.py |
| C379 probe | anchors off, g_s 0.05 / 0.121 / 0.25 / 0.5 | no controlled vacuum anywhere (best hold 4 %); the anchored search was the best-behaved | inverse_flux.py: run_probe |
| C379 A | higher-degree GV invariants, mirror rebuilt from the weights (Newton polytope, 58 pts) | RUNNING in the cloud (volume-graded CYTools compute_gvs) | c379_mirror.py |
Records: field_tests/rules/PREREG_C378_*, PREREG_C379_* (+ .sha256, _DEVIATIONS.md D1-D23 and D1-D5), RESULT_C375.md, RESULT_C378.md.

## 3. Why it fails (one picture)
The board's values are easy to reach with REAL fluxes: traced paths pass through g_s 0.07-0.12, W0 10.6-12.5 inside the cone. Forcing the
flux to be INTEGER moves the vacuum out along near-flat directions (singular values 1e-5 ... 1e-7 of the largest) to runaways or conifold
points. With 49 complex-structure moduli the integer grid is too coarse under a tadpole of 88: the tadpole problem.

## 4. What other groups found (details and links: R2_FLUX_PLAN.md)
- h21 = 50 at large complex structure: 1e5 vacua, NONE within the tadpole; min N_flux ~1400 (arXiv 2207.13721). Same as us.
- JAXvacua: success < 1 % beyond h21 = 20; min N_flux 270 at h21 = 25; >100x from jit and ~100x from vmap (2306.06160).
- Symmetric fluxes: h21 = 51 fully stabilised at N_flux 32-36 by grouping moduli into symmetric blocks (2304.04789). Needs a symmetry.
- Interior symmetric points: W0 != 0 gives mass to many moduli cheaply (fourfold: N_flux 3, >= 1052 moduli; 2211.05128); for threefolds
  at LG points full mass still costs more (1^9: N_flux 69 vs bound 12; 2210.03706).
- Working de Sitter constructions use h21 3-8 with h11 93-150 (tadpole room 2 + h11 + h21) and small W0 (2406.13751).
- Checked here: our host and mirror polytopes have NO automorphisms. But the host polynomial has an invertible (Berglund-Huebsch) form:
  x1^4 x2 + x2^15 + x3^2 x4 + x4^5 + x5^10 (degree 30; exponent matrix determinant 6000) - a symmetric interior point exists.

## 5. The PC session plan (do in this order; every step: lock -> teeth -> run -> record -> commit)
### Step 0 - setup and teeth (30 min)
1. `git pull` branch `cloud-C58-C60`; `cd cubemind_jobs/wheels`.
2. Python packages: numpy, scipy, mpmath, python-flint, fpylll, cytools (CYTools needs `config.enable_experimental_features()` for this
   host: it is non-favourable). Danny installs packages; agents do not.
3. `python wheel.py status` (positive control must PASS). `python -m sieve.tests` -> 47/47 PASS. `python -m sieve.tests --heavy` adds T49
   (the whole flux engine: lattice, tracer, Hodge = 2 x tadpole, fold catcher, board record, exact Jacobian, polylogs, census pieces;
   needs ~3 GB RAM, a few minutes). Do NOT add T49 to a per-cycle pool.
4. `python -c "import pfv; print(pfv.teeth())"` -> True (PFV flat direction 2e-16, racetrack exact).

### Step 1 - interior symmetric point of OUR host (route 1, the best lead)
Goal: count how many of the 49 complex-structure moduli an invariant flux with W0 != 0 can make massive at small tadpole, at the
invertible-polynomial point. Method of arXiv 2211.05128 / 2210.03706:
1. Phase symmetry group G of W_inv (diagonal actions x_i -> exp(2 pi i q_i) x_i preserving every monomial); its order.
2. The 49 deformations: degree-30 monomials modulo the Jacobian ideal of W_inv (polynomial deformations; count them - if fewer than 49,
   the rest are non-polynomial; record the number). Their G-charges -> the invariant subspace h_inv.
3. Periods at the point: Gamma-function formulas for invertible polynomials (2210.03706 does 1^9 exactly). If too heavy, do step 4 by
   symmetry selection rules only (the Hessian entries allowed by G), as 2211.05128 does.
4. For G-invariant fluxes: the mass matrix M = Hessian + W0-weighted metric term; rank of M vs N_flux. PASS line (lock it first):
   rank = 98 real (all 49 complex moduli massive) with N_flux <= 88; PARTIAL: rank fraction and N_flux reported.
5. If PASS: the vacuum is at the interior point (not LCS) - board inputs g_s and W0 must then be read there; report them.

### Step 2 - orientifold involutions (route 2)
Only h21_- complex-structure moduli need flux stabilisation. Enumerate involutions of the host (coordinate sign flips / swaps compatible with
W) and compute h21_- for each (fixed loci -> O3/O7 content -> tadpole room too). Report a table: involution, h21_+, h21_-, Q_D3.

### Step 3 - speed (route 3)
Port fluxmm.MM/MMI parts + inverse_flux.jac_exact + rel_res to JAX (jit, vmap; float64 on). Teeth: JAX vs numpy outputs agree to 1e-12 on
the quintic and on the mirror (inside and past a wall). Benchmark 1, 10, 100 paths. Only then swap it in behind a flag.

### Step 4 - evolutionary search (route 4)
Differential evolution over integer fluxes seeded by anchored_candidates; fitness = goal score (inverse_flux.swarm's score) after a short
arc trace; local 'spider' moves (+-1 flips). Lock the budget and the pass line first.

### Step 5 - host search (route 5, structural)
Screen hosts with small h21 and large h11 (tadpole room 2 + h11 + h21) that keep the board's other requirements (the GAP_PLAN 'done'
gaps: dP3 inflaton cycles off the O7, the quiver one-host, O3 count, D7 tadpole). Write the screening criteria as a locked list first.

### Step 6 - arm A (if the cloud has not finished it)
`python -c "import c379_mirror as C; print(C.graded_gvs(max_deg=2))"` (slow at h11 = 49; the cloud run is going). Teeth: degree-one curves
must reproduce C375's 46 lines (n = 1) in the rebuilt basis. Then `python inverse_flux.py c379A` with the new GV file.

## 6. Rules (standing, Danny's)
- Lock before scoring: field_tests/rules/PREREG_<id>.md + sha256sum. Changes after the lock: <id>_DEVIATIONS.md BEFORE the results they touch.
- Honest labels: derived / postulated / knob / numerical evidence (not proof).
- Every phase ends with teething. Every long run writes a live progress file. Never pipe long output through tail.
- Never press Zenodo Publish; never type passwords.
- Commit to cloud-C58-C60 ending with the attribution lines; on a rejected push: pull --rebase, push.
- Report each step as an INBOX entry (bridge/CHANNEL.md format, IDs A009+), results in bridge/REPORTS/.

## 7. Pitfalls already paid for (do not repeat)
1. Absolute residual gates fail at the cone tip (|Pi| ~ 2e6): use relative (|DW| / (|G| max|dPi|)).
2. LLL stalls on huge integers: floor the Gram eigenvalues (1e-4) before scaling.
3. The 30-term instanton series truncates (0.5^30 ~ 1e-9 floor): use polylog_c.li (exact, both sides of a wall).
4. Arclength tangent flips in multi-dimensional kernels (flat directions): project the old tangent onto the kernel (in arc).
5. Endgame jumps from t < 0.5 land on unphysical points (e^-K < 0): gated.
6. Conifold pair needs A.B = 1: A along q (X-slots), B = one basis cycle e^b with q_b = +-1; using q twice gives q.q x MK.
7. PFV p = the smallest integer point strictly inside the Kahler cone (LP), not the stretched tip (tadpoles blow up).
8. A flatness check must scale by the size of the pieces, not by f.S.Pi (which vanishes on the flat direction).
9. The detoured homotopy ('gamma trick') FAILS here: the system is not holomorphic (tau = conj(...)). Off.
10. A comment on the same line as code can swallow a statement (T24 exists for this; it happened again on 2 Dec in tests.py, fixed).
11. The C375 mirror data file and a rebuilt CYTools object use different bases: never mix kappa from one with GVs from the other.

## 8. Where the numbers live
cloud_runs/: C378_inverse_flux.json, C378_census_progress.json, C379_B_progress.json, C379_probe_progress.json, C379_pfv_*.json,
C379_d1_mirror.npz (rebuilt mirror), C379_gv.log (arm A). Status Paper (Docs artifact KvVg9r9MQTJqwihRjnRGD7): 'Overnight' section.
