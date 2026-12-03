# C016 — The node engine: every node a filtration station, centre-out steering, and fold-in of unknown physics (3 Dec 2026), from the cloud coordinator

For the PC agent and anyone joining. Companions: C015 (the UFE state of 2 Dec) and C014 (the flux-vacuum plan). Code lives on branch `cloud-C58-C60`,
folder `cubemind_jobs/wheels/`. Copies of the four engine files and their reports are in `engine/` here. Locks, deviations and results are in
`field_tests/rules/` on `cloud-C58-C60` (PREREG/RESULT C431-C434). The four RESULT files are copied into this folder.

## 1. Where the board stands (3 Dec)
Since C015, parallel sessions corrected the board. Lead: WP4 [7,2,12,6,3], flux vacuum N 100, W0 3.789, g_s 0.1065 (a real vacuum inside the tadpole, one D7 wall,
no mirror copy). The board has 151 lights. Field count: 111 IN / 15 EDGE / 25 OUT. The sieve's official score dedupes groups and drops the U65 reference lens,
giving 107 / 15 / 21. The current status header is in `cubemind_jobs/wheels/UFE_DERIVE_ALL_RESULTS.md`. The C015 numbers (134/136) are superseded.

## 2. What was built today (all locked before scoring; every stage teethed)
| ID | Tool | Command | What it does |
|---|---|---|---|
| C431 | ufe_grab.py | `python ufe_grab.py` | Grab-press-steer: moves every free master dial one step each way, then greedily combines the moves that help |
| C432 | node_station.py | `python wheel.py stations` | Every board unit becomes a station: S1 lens/perturb (elasticities, fragility); S2 fit (IN bands, wants, RIGID); S3 derive (ledger role); S4 perspectives/knot; S5 simplify (vortex / small-number lens with a null); S6 twist ring (link gears and senses, outward chains, loops, shared access points, centre gears) |
| C433 | centre_solver.py | `python wheel.py centre` | Centre-out solver on the exact board (~0.05 s per spin): centre map over g_s x W0 x p; the 51 real vacua; fourth-dial spec (single and paired shifts of the shared values); split into the part the centre can reach and the remainder |
| C434 | fold_in.py | `python wheel.py fold` / `python wheel.py fold theory "lhs = rhs"` | Fold-in of unknown physics: each failing light's margin over 101 points, fitted by constant / linear / quadratic / cubic laws (BIC, Fisher errors); quadratization (each cubic written exactly as a quadratic form in lifted variables); theory fold-in (unknown symbols become fitted coefficients, and the theory must beat the generic cubic by BIC before it may enter sieve.intake) |
| all | | `python wheel.py nodes` | Runs stations, then centre, then fold-in, in one pass (about 2 minutes on 2 cores) |

Speed note: the 28 s "spin" was one-time loading. A warm exact board spin is about 0.05 s (field.wire plus B.spin), so nothing needs a surrogate model.

## 3. Results (plain words; details in the RESULT files)
1. **C431 GRAB: NULL.** No free master dial, alone or in combination, flips any of the 25 OUT lights. The lead sits at its dial optimum.
2. **C432 STATIONS.**
   - Of the 40 failing lights, 32 are RIGID (no single input from x1e-3 to x1e3 frees them), 3 are KNOTS and 5 are free only locally.
   - **g_s is the pinned hub.** It is geared 12:1 into the volume and m3/2, 22:1 into the dark sector and 28:1 into the moduli decay temperature. It is the
     strongest gear of every centre-linked failing node (13 of 13), and its 17 IN consumers leave it no room.
   - Dark energy and flavour are separate threads that do not link to the centre.
   - The board's wiring runs one way, with 0 loops.
   - The vortex lens: 0 of 13 hits (NULL).
3. **C433 CENTRE.**
   - No centre setting beats the lead (122 of 1,827 cells tie it), and every real vacuum scores at least 25 OUT.
   - No shift of any shared value frees more than one light. The best pair frees two.
   - The "missing second scale" idea is NOT supported.
4. **C434 FOLDIN.** Of the 36 failing lights:
   - **17 are exact constants.** The node is blind to the centre: all of flavour, the dark-energy thread, extra radiation at 21σ, Li-7 at 7.8σ, and others.
   - **11 are discrete.** They must be recast as continuous quantities before they can be folded.
   - **8 are laws, and they pull g_s both ways:**
     - smaller g_s: gauge_abs 0.026, leptogenesis 0.030, relic pion 0.038;
     - larger g_s: barrier 0.153, vacuum budget 0.536, sin²θ_W 0.96.
   - gauge_abs and vac_budget are exact log laws, so their crossings are not extrapolations. The gauge coupling needs g_s ≤ 0.026 and the vacuum budget needs
     g_s ≥ 0.536. That is a **proven factor-21 contradiction**.
   - **Reading:** the next work is inside the node formulas themselves (which term each formula is missing), not scales, wiring or dials.

## 4. What to do next (PC or cloud; every step: lock, teeth, run, record, commit)
1. **Recast the 11 discrete lights** as continuous margins (proton, nu_osc_scale, pi0_BBN, relic, scalar_axion, Omega_Lambda, cmb_spectra, birefringence, knob_*).
   Then rerun `wheel.py fold` so every failing light has a size.
2. **Resolve the gauge vs vacuum-budget contradiction.** Read both formulas (U87 and U82). The contradiction is between their g_s dependences: one of the two formulas,
   or the convention linking them (alpha^-1 = 1/g_s per node: agent K2, C430), carries the missing piece.
3. **Fold candidate theories** through `wheel.py fold theory "lhs = rhs"`. A theory only counts if it beats the cubic. Credible ones then go to `sieve.intake`
   (its own auto-lock, F0-F4).
4. **The 17 constant offsets give the exact size of each missing term.** Work the largest first (extra radiation, moduli DR, Li-7).

## 5. Pitfalls paid for today (do not repeat)
1. A comment on the same line as code swallowed `neg = ...` (handoff pitfall #10, again). Keep comments after the last statement.
2. Categorical and on/off dials (fermion_model, '1 = on' flags) are not quantities. Never stretch them by percentages (C431 D1, C432 D2).
3. Teeth must have the power to see what they test: a planted 0.02 curvature under 0.01 noise is invisible (C434 D1).
4. A positive control must be the real formula. LVS needs the sqrt(tau_s) prefactor: Vol = c W0 g_s^-1/2 e^(a/g_s), a = 1.23581 (C434 D2).
5. BIC on constants is rounding noise. Guard constants explicitly (C434 D3).
6. Most links run through the field's string threads (shared values), not unit-to-unit wires. Rings must include shared access points (C432 D3).
7. Spinning writes `live_board_state.json`. Re-spin the lead before committing it, or the file will record a trial point.

## 6. Rules (standing, Danny's)
- Lock before scoring (PREREG + sha256). Deviations go in a DEVIATIONS file before the results they touch, and post-hoc ones are disclosed.
- Labels: derived / postulated / knob / spec / lens. Numerical evidence is not proof.
- Teeth every phase. Live progress files. Never pipe long output through tail.
- Never press Zenodo Publish; never type passwords. Danny installs packages.
- Commit to cloud-C58-C60 with the attribution lines. The GitHub repository moved to github.com/dannyeldridge54/AEGIS (the old URL still redirects).
