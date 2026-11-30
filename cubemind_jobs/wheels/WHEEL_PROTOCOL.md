# Potter's Wheel protocol — how every calculation is done (living document; upgrade it whenever a run teaches something)

## The rule
Every calculation is a **wheel**: inputs (dials, each with a source), outputs, and **lights** (IN / EDGE / OUT against data with its source and date).
Nothing is computed off-wheel. Every run is **pre-registered** (PREREG_Cnn.md + sha256) before it runs, and its result, pass or fail as locked,
goes in CLOUD_DERIVATION_LOG.md. Post-hoc fixes are labelled post-hoc and never rewrite the locked verdict.

## The cycle (each round)
1. **Spin** the whole board (live_board.py). Read every light.
2. **Compass** every continuous light: direction (up / down / on), headroom, and the signed pull of every dial (C46).
3. **Triangulate** with the hinge loss (an IN light costs nothing; never use a plain median notch — it breaks IN lights, C46).
4. **Rotate** the layers (geometry -> SUSY -> Higgs -> early universe -> hidden), all of a layer's dials stepped together, the whole board re-spun after each
   layer; repeat until two full rotations change nothing. Run **centre-out and outside-in in parallel** (separate memory files). Same resting loss = HOLDS.
5. **Valleys**: Hessian of the loss at rest (wheel_protocol.valleys). Flat directions = knob combinations the data cannot separate (e.g. chi/Vol, C54/C55).
   Exactly flat knobs = the theory's real unknowns -> they go to the top of the derivation list.
6. **Connect** each open light to an established point before changing any dial (C47: the Higgs mass fixed tan beta; the fold scan fixed chi).
7. **Decisions** that change the theory (a target, a sector, a particle) are put on the board as **switches**, scored both ways, and left to Danny.

## Effects every wheel must carry (learned the hard way)
- **E1 code-keyed memory** — cache keys include the wheel's source and the functions it calls (C46/C49: stale answers otherwise).
- **E2 theory error in quadrature** — never score against observational sigma alone when the theory has a sourced error (C55: D/H went OUT -> EDGE; PRIMAT vs PArthENoPE bracket the data).
- **E3 one-sided lights** — bounds (stability, EFT) are one-sided; scoring them two-sided invents problems (C46).
- **E4 assumption lights** — each wheel states what it assumes as its own light (C51: g_dec = 228.75 silently assumed the MSSM in the plasma; U24 now checks it).
- **E5 sourced calibrations beat estimates** — check the repo before estimating (C46: the pivot rho was wrong; D1627's calibration was right).
- **E6 legacy detection** — values inherited from another branch are marked and removed from lights (C49: U4's low-scale wino/gluino).
- **E7 validate before use** — every new engine reproduces known answers first (zeros vs mpmath, LL vs known Mersenne, BSD vs L-values, lattice vs plaquettes).
- **E8 seams** — split jobs must agree; disagreement means a bug (C33: missed Lehmer pairs).
- **E9 lines vs regions** — a narrow target is a line: root-solve it, don't grid it (C40/C42: the wino line).
- **E10 data freshness** — every data point has a date; re-search anything older than a year before a verdict (C50: N_eff 2.990 +- 0.070 replaced Planck).
- **E11 guardrails** — counts that must come out right (pi(x), N(T), Hardy-Littlewood, Lefschetz chi(Fix) = L(sigma)) are lights too.
- **E12 notch / checkpoint** — long chains are re-run notched (different witness / start) and checkpointed (Gerbicz) (C35).
- **E13 both directions** — every rotation is run forward and backward; a fixed point that depends on order is fragile.
- **E14 real Kahler cone** — D-terms are solved in the necessary curve cone (J > 0 on every curve where two prime divisors meet, blow-up moduli included), never in the toric subcone alone; unbounded solutions can sit outside the cone (C60i: 166 -> 0).
- **E15 sourced sign conventions** — when a result depends on a relative sign (FI term vs chiral index), fetch the source and fix it; report the other sign only as a check (C60k: 88 vs 0, 1110.3333 eqs 2.5–2.6).
- **E16 structural gates** — some lights are decided by integrality, parity or genus before any search: I_A parity (U(5) needs an odd count, C61d); genus or reducibility of matter curves (vector-like pairs need g >= 1 or several components, C63); spin divisors (Sp stacks, C63). Check them first: they are cheap and decisive.
- **E17 diagnose zeros** — when a search returns 0, count what each gate removes before concluding (C60b: the Y = 4/3 sector; C60f: the D-term). A zero without a gate count is not a result.
- **E18 refresh before verdict** — re-run E10 at every zoom-out; ACT DR6 moved the running IN -> EDGE (C63).

## Fold battery (fold_wheel.py, C64)
Every fold goes through `FoldWheel(coords, o7_ray, clusters, pair, h11_minus, h21_minus).run()`. Guardrails first (refined-ring rank = h11, odd rank = h11_-,
integrality, Riemann–Roch, linear relations); if they fail, no physics is read. Then: D3 room, Y room, spin divisors, curve map (2g - 2), cheapest clean families
with the B-field, Pati–Salam count and breaking curves, D7 tadpole. Validated on 467f against C58–C63 (C64: 9/9 seams; the seam caught a missing D-term prefilter).
A new fold is read only after its own orientifold battery (C53-style) supplies o7_ray, clusters, pairing, h11_- and h21_-.

## Upgrade queue (next effects to build)
- U-a: assumption lights on every wheel automatically (decorator: @assumes(predicate, why)).
- U-b: a data registry with dates + automatic freshness flags wired into every light (wheel_protocol.stale).
- U-c: theory-sigma registry per observable (BBN codes, lattice ratios, RG truncation) applied by default.
- U-d: discrete-dial layer (fold choice, flux integers, switches) enumerated inside the rotation, not by hand.
- U-e: auto-referee: an independent second method per wheel where one exists (Jacobian vs orbifold chi; two BBN codes; two zero finders).
- U-f: valley map after every rotation, with the flat knobs printed as "derive next".

## Derive-next list (from C55 valleys, exactly flat at rest; C62 zoom-out confirms)
omega'_S (dilaton shift), mu/M_S (Higgs mu-term), phi_dil (dilaton share of f_vis), T_rh (reheating), eps_centre (centring) — the data cannot fix these;
the theory must. Near-flat: (m3/2, delta) valley. Tilt valley: chi/Vol fixed by n_s.

E19 (C74). Placement gates before flux: any light that depends only on which divisors carry the stacks (D7 tadpole, Higgs-curve meet, spin) runs before the flux enumeration. C72 found a stage-3 "pass" that the tadpole killed at stage 4.
E20 (C76). Expensive geometry is lazy: build cone generators etc. only when a light reads them (cytools dualize hung at large h11).
E21 (D2629). Positive control first: the fold wheel must reproduce a published global model (standing control: 0811.2936 Sec. 5, two chiral 10s, I_S = 0) before any physics verdict. The O7 term in I_S/I_A carries coefficient 1 (0811.2936 Table 1), not 1/2.
E22 (C93). Monopoles: when PS breaks after inflation (M_PS < H_inf or T_rh > M_PS), score the Kibble relic (Preskill 1979: one per horizon at T_c ~ M_PS,
  Y ~ 104 (T_c/M_P)^3, m_M ~ 4 pi M_PS/g): IN if Omega_M h^2 < 1e-3. The old M_PS/H_inf test alone over-penalised low-scale breaking.
E23 (C93). Proton: the U23 dim-6 estimate assumes GUT X bosons at M_s. A PS visible sector has none; with a Stuckelberg-massive U(1) of U(4) baryon number is a
  perturbatively exact global symmetry (Ibanez-Uranga), so the light is IN when ps_baryon_protected = 1 (instanton-level violation not scored).
E24 (C94). Gauge couplings from the fold: f_A = T_A + c_A S with c_A = -1/2 int_A F^2, f_B = T_B, f_C = T_C (zero-flux Sp(1)s). The v6 torus value is replaced by the
  candidate's own consistency: tau_B/tau_C = alpha_L^-1/alpha_R^-1 (fixes M_PS), tau_A/tau_B inside the D-term Kahler region, Re S > 0 with g_s < 1. fS_fold_over_v6 = -1 marks it.
