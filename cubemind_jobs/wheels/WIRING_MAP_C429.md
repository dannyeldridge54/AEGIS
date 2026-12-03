# Wiring map C429 (3 Dec 2026, Danny 12:37 "plan and map where everything goes, wire it in, get it going - all of it")

## Where each piece lives
| Piece | Kind | File / key | Tier it serves | Status |
|---|---|---|---|---|
| Partial dark copy (D6) | derivation | wheel_config master dark_copy = 'partial'; field walls | DERIVED | wired (default) |
| No dark Higgs for the partial copy (DHIGGS) | derivation | field dark_higgs_pairs -> moduli_dr.u60 | DERIVED | wired (default, follows dark_copy) |
| U4 wall fix (U4WALL) | board fix | live_board._u4_safe | all | wired (default) |
| U22, U65 not applicable (E3SMALL, U65) | board fix | wheel_config lead 'na' | all | wired (default) |
| Leptogenesis route (BARYO) | rail | master baryo_mech = 'lepto' | RAILS | wired (off by default) |
| Coupled-field dark energy (C364) | rail | master coupled_de = 1 | RAILS | wired (off by default) |
| Hypercharge on the K3 fibre at its loop minimum (LOOPTAU) | rail + O(1) dial | master tauY_loop = 1, loop_R (1) | NATURAL | wired (off by default) |
| Inflaton holds the volume (VOLSTAB) | rail + O(1) dial | master infl_vol_coupling = 1, beta_vol (1) | NATURAL | wired (off by default) |
| Sfermion channel + soft power | rail + dial | sfermion_channel = 1, p = 0.57 | NATURAL | wired (off) |
| DE thread / coupled-field shape | dials | thread_amp 0.01, dd_beta -0.2, dd_slope 1.5 | NATURAL | wired (off) |
| Dark scale and dark proton (JGP2 ties) | steering point | vD_ratio 3000, dD_p_set 3460, xi_D 0.075 | all tiers | wired (dD_p_set hook) |
| Knobs Li7, S8, mgD, B | knobs | knob_Li7 3, knob_S8 0.01, knob_mgD 0.01, knob_B 1e-15 | CONDITIONAL | wired (off) |
| SM-at-dP3 flavour texture (M7) | fitted texture | fermion.py M7 -> cloud_runs/C114_fermion.json; fermion_model = 7 | CONDITIONAL | this pass |
| Tier report every run | engine stage | ufe_derive_dk.d_TIERS (stage TIERS) | report | this pass |
| Golden snapshots | tooth | golden_snap.py, engine T16 | all | wired |

## Tier definitions (one place: ufe_tiers.py)
- DERIVED: lead vacuum + dark steering point; only derivations and board fixes.
- RAILS: DERIVED + baryo_mech, coupled_de, tauY_loop (no dials changed).
- NATURAL: RAILS + infl_vol_coupling + sfermion channel/p + DE dials (O(1) coefficients and labelled assumption dials).
- CONDITIONAL: NATURAL + knobs + fermion_model 7 (fitted texture).
Each tier: OUT list, then the press (n_s, chi^2, eta_B, uplift).

## Run order (auto run)
engine stages -> derive stages (DGP .. CURVE are heavy, run on demand) -> TIERS (fast, every run) -> Q -> teeth (T1-T16).
