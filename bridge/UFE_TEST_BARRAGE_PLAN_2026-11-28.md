# UFE test barrage — plan (28 Nov 2026)

**Goal (Danny, 12:15):** weave as many tests as possible into one run, so we get the maximum data for the least compute and credits. This is a plan only: nothing here has been downloaded or run.

## The idea in one line

Compute the model's numbers **once**, save them as one vector, and turn every test into a **filter** applied to that vector against a stored data table. Running 150 tests then costs about the same as running 15, because the expensive part (the model) runs once and the tables never change between runs.

## Stage 0 — one model evaluation (4 engine calls, already built)

| Engine | Run once, gives | Feeds how many checklist rows |
|---|---|---|
| Inflation (rings.pattern) | n_s, r, running, running of running, N*, T_R, f_NL (≈0), inflation gravitational-wave amplitude from r | ~14 |
| Spectrum chain (weave_tools) | α_s, unification scale, wino, gluino, Higgs mass band, proton lifetime, EDM estimates, heavy-scalar decoupling size | ~25 |
| Neutrino/lepton ring | θ₁₂, δ_CP, Σm_ν, m_ββ, m_β, m_τ (Koide) | ~12 |
| Dark ring | dark-matter mass, self-interaction, direct-detection cross-section as a function of the dark-photon mixing, portal decoupling temperature | ~12 |

Output: one file, `model_vector.json`, hashed. Nothing downstream recomputes physics.

## Stage 1 — data tables as filters (each fetched once, hashed, never refetched)

| # | Table | What it filters | Source | Needs |
|---|---|---|---|---|
| T1 | Particle data: masses, couplings, CKM, EDM limits, lifetime limits, rare decays | sections E, F, H of the checklist (~45 rows) | PDG programmatic access (official Python package / data file) | **download OK** |
| T2 | Neutrino global fit with correlations | section G (~12 rows) | NuFIT tables | **download OK** |
| T3 | CMB + BAO + supernova compressed likelihoods | sections I, J, L (~30 rows) | already installed: Cobaya 3.6.2 + CAMB 2.0.5; the DESI DR2 and Planck-lite likelihood data files | **download OK** for the data files only |
| T4 | Direct-detection limit curves (LZ, XENONnT, PandaX) | K4 and the dark-photon ceiling | public digitised curves | **download OK** |
| T5 | Dark-photon exclusion curves (beam dump, collider, supernova) | K5, N1, N2 | DarkCast-style public tables | **download OK** |
| T6 | Gravity and constants bounds (MICROSCOPE, Cassini, clocks, short-range, GW speed) | section M (~16 rows) | about 15 numbers, typed in by hand with a citation each — **no download** |
| T7 | Collider limits (wino, gluino, vector-like doublets) | E, K3, the new doublet-pair prediction | a few numbers from the experiment papers — **no download** |

Four new filter kinds are needed in the scoring code (it already has gauss / upper / lower / band): a **limit curve** (bound depends on mass), a **correlated set** (covariance matrix, for w₀-w_a and the neutrino fit), an **exact** check (maths rows), and a **verdict** row (structural yes/no, not scored).

## Stage 2 — one scoring pass

One lock for the whole barrage, written before anything is fetched or run: it lists every table with its hash, every filter with its rule, and the model point. Then one run produces:

1. the fit card (every pull),
2. the direction test (which change is worth a dial),
3. the fair score (discriminating matches ÷ dials),
4. the checklist with every row's status filled in by the run rather than by hand.

## What it covers and what it cannot

- **Covered by the barrage (my estimate from the checklist):** about 150 of the 244 rows — every row that is a number against a measurement or a limit, including the 30 still marked untested that only needed data tables.
- **Not coverable by any data filter:** the structural rows (why the potential has its form, holding the volume, control at ρ, the fold's spectrum). Those stay with the derivation loop.
- **Not worth including:** rows marked as outside the theory's reach.

## Why this is the cheap way

| Cost driver | Loop-style testing | Barrage |
|---|---|---|
| Model evaluations | one per test | 4 in total |
| Data lookups | a search per test | 5 fetches, once |
| Locks | one per test | 1 |
| Reports | one per test | 1 |
| Reruns | whenever anything changes | only when the model point or a table hash changes, and then only the scoring pass (seconds) |

## Build order (three steps, each one batch)

1. **Step 1 — no downloads:** write the four filter kinds, the model-vector writer, tables T6 and T7 by hand with citations, and wire the checklist rows to filters. Lock, run on what we have (the present 16 terms plus gravity and collider rows).
2. **Step 2 — after Danny's OK on downloads:** fetch T1-T5 once, hash them, extend the lock, run the full barrage.
3. **Step 3 — standing:** any future change to the equation reruns only the scoring pass.

## Decisions needed from Danny

- OK to download the five data sets T1-T5 into the cloud workspace (not the laptop)? Sizes are small except the CMB/BAO likelihood data (hundreds of MB).
- Run Step 1 now while the derivation loop continues, or pause the loop until the barrage is built so they do not compete for credits?
