# Potter's Wheel — setup for the PC (from the cloud, 30 Nov 2026)

Branch: `cloud-C58-C60`. Everything lives in `cubemind_jobs/wheels/`. Pull the branch, then follow the steps below.

## 1. What it is now
One machine for every UFE calculation. The loom is built from these pieces:

| File | What it does |
|---|---|
| `wheel.py` | Entry point. `status` (run first, every session) · `board` · `goalposts` · `compass` · `layers` · `cycle` (out → centre flip → back) · `breathe` (whole field in/out) · `seeds` (corners + axis ends + centre) · `gps` (multi-anchor fix at one point, leave-one-out names the culprit) · `helix` · `folds` · `triangulate` · `twist` |
| `loom.py` | Runs the whole program in order. `weave <candidate>` gives the fabric report; `warp` lists the shared threads. |
| `live_board.py` | Units U1–U40. Each one is a wheel with dials and IN / EDGE / OUT lights. |
| `wheel_engine.py`, `wheel_memory.py` | The engine (v2–v6: tokens, spin_changed, memory). |
| `fold_wheel.py` | Fold rings, `sa_index` (corrected O7 coefficient), `solve_flux` (exact Smith-normal-form flux), `positive_control` (0811.2936), phase dial. |
| `fold_board.py` | Every cached fold is a row with one light per gate, run through compass rounds, with alerts. |
| `quiver.py` | D3-branes at C³/Z₃ (AIQU rules, validated); the Pati–Salam quiver. |
| `poles.py` | Orientifold fixed points (O7 / O3 "poles"). |
| `embed_screen.py` | Finds global hosts for a Z₃ point (shrinkable P²). |
| `build_rings.py` | Builds the ring cache: `index <part> <NP>` (773-fold index), `new` (generated folds), `phases <hash:O7>`. |
| `wheel_config.json` | Candidates and their dials, compass sequences, layer sets, seed axes, cycle, breathe dials. |
| `goalposts.json` | G01–G20, each with its lights, kind of work and next action. |
| `data_registry.json` | Every data point, with value, sigma, source and date. |
| `WHEEL_PROTOCOL.md` | Rules E1–E24. E21 means the positive control must PASS before any verdict. |
| `cloud_runs/` | Support scripts and the data the modules read. The ring cache itself is not committed (374 MB); rebuild it, see step 3. |

## 2. Install (Python ≥ 3.11)
```
pip install numpy scipy sympy mpmath
pip install cytools        # CYTools: on Windows use WSL2 or the CYTools Docker image
```
Run from the repo; it finds the repo automatically. Override with `AEGIS_REPO=<path>` if needed.

## 3. Spin-up and cache
```
cd cubemind_jobs/wheels
python wheel.py status                 # control PASS + seam "all match: True" + board counts, or stop and fix
cd cloud_runs
python ../build_rings.py new           # generated folds (~176 rings, ~30 min)
python ../build_rings.py index 0 1     # 773-fold index (~1,100 rings, ~1-2 h); resumable
```

## 4. Candidates on the board (`python wheel.py goalposts <name>`)
- **`quiverZ3_host`** (leading): Pati–Salam from D3-branes at a C³/Z₃ point on host P(5,20,3,4,8)[40], h11 9, h21 45, O7 x1, P² = D5, LVS cycle D6, room 264. **55 IN / 30 EDGE / 4 OUT.**
  - 3 families + 3 Higgs pairs, built in.
  - Exact PS unification at M_s = 1e16 GeV: M_PS 7.6e12, α⁻¹ 41.3, Vol 5.9e4.
  - SUSY vs Higgs: IN.
  - Inverse-seesaw m3 = 0.081 eV.
  - Predicts r ≤ 1e-4 (monopoles).
- **`fold45_fibre`**: D7 Pati–Salam on w1-3-6-13-22d45 with fibre inflation (r ≈ 0.005). Its volume balances, but the Higgs fails (bulk D7, p = 0).
- **`fold45`**: the original D7 candidate on the thread branch.

## 5. Locks written today (`field_tests/rules/`)
- PREREG C81: corrected index rerun.
- PREREG C94: step vs buildup.
- PREREG C105: fold fibre inflation.
- PREREG C108: SUSY vs inflation.
- PREREG C109: D3 Z₃ Pati–Salam.

Deviations go to the matching `*_DEVIATIONS.md`.

## 6. Open goalposts (PC jobs welcome)
1. G10 θ12 from the quiver: the mixing depends on the three Higgs VEV directions. TM1 is now 2.3σ out against JUNO 2026.
2. G11 dark matter: axions (an LSP near 1e9 GeV overcloses unless it decays).
3. G12 η_B.
4. G13 explicit W0 on the host.
5. G09: bring the neutrino sum from 0.090 eV down to DESI's 0.064.
6. G20 / G06: r ≤ 1e-4 (quiver) vs r ≈ 0.005 (fibre). The next CMB tensor measurement decides between them.
7. Tool: line-bundle cohomology (Higgs parity on D7 folds).

Full history is in `cubemind_jobs/wheels/cloud_runs_C58_C60/CLOUD_DERIVATION_LOG.md` (C58–C111).
