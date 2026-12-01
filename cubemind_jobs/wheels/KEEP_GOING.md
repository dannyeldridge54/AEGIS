# Keep going: the ready-made next run (for the next session, cloud or PC). Read this first.
State at 29 Nov 2026, 17:55 CT: rounds C1–C24 are in `cloud_runs/CLOUD_DERIVATION_LOG.md`; the referee's report is `cloud_runs/REFEREE_C1_C7.md`;
the fold agent's report (if finished) is `cloud_runs/FOLD_AGENT_REPORT.md`; the roadmap is `roadmap/roadmap.json` (15 rungs).

## One command to see the whole model (from the AEGIS repo root, after pointing HERE in the scripts at this folder)
    python3 <this folder>/live_board.py          # 25 wheels, lights, conflicts -> live_board_state.json (repeat spins ~0 s)
    python3 <this folder>/live_board.py seq_power=0.5 m32=3e12    # turn dials; only the touched wheels recompute
    python3 <this folder>/sweep_board.py         # 960-setting map -> sweep_state.json (~7 s once the memory is warm)

## How to add a result (so the board stays the single source of truth)
1. Lock first: write PREREG_Cnn_*.md, then sha256 it.
2. Add a wheel in `live_board.py` (an equation string or an engine function) and a dial (value + source) for any new number. Never hard-code a fixed output.
3. If it should flag something, add a conflict rule.
4. Spin, then sweep, then log the round in CLOUD_DERIVATION_LOG.md and update roadmap.json.

## Next targets, in order (roadmap rungs; status after C24)
1. Wino / LSP on the high-scale branch (C21, C24). Decide: restore a low-scale branch, or re-derive the dark-matter and LSP story at m3/2 ~ 1e13–1e14 with sequestering p ≈ 1.
2. Fold d2b32128761b (rung 5): merge FOLD_AGENT_REPORT.md (O7 tadpole, Freed–Witten, dP1 placement), then the MSSM stacks on two small divisors and the H_u / H_d curves with their hypercharge flux (feeds U12).
3. U18: score the reverse thread on the real DESI DR2 chains (the current numbers assume ρ).
4. U13: a two-loop matching run at m_t 172.52 for the chosen sequestering (the live board uses the Buttazzo fit).
5. Walls needing new physics input: the exponent p = 1 in V ∝ u^p (U2, rung 3/10), the IIB origin of the hold coupling (U5), the centring coincidence (U6).

## Status after C47 (29 Nov 2026, cloud)
Board 31 wheels, 0 OUT. Open, in order: (1) dP divisor check on the chi=16 O7 shapes d7141c5b52c9 / c9d8b18b345d (would let chi=16 replace d2b3 and put n_s IN);
(2) R-parity violation implied by the heavy LSP (check RPV couplings on the fold); (3) U22 EFT edge -> why D2616 chose Vol = 1.92e4 vs the clean Vol > 5e6;
(4) theta12 waits on JUNO; (5) walls: hold-coupling IIB origin, centring, omega_S.
