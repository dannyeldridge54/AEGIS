# Conflict fold (C438): every conflict compiled and folded

Teeth {'T1': True, 'T2': True, 'T2_detail': [True, True, True, True, True]}; 8.9 s. Repairs are requirements, never derivations.

## U39:lvs_barrier: m32 (lead 8.92e+12) window [4.34e+14, 8.92e+15] -> **PARTIAL**
- blockers: -; repaired: ['U13:stability']; mechanism-only: ['U38:soft_scale']; geometry-change: -; rounds 2; compiled set ['U39:lvs_barrier', 'U12h:higgs_tanb', 'U13:stability', 'U38:soft_scale', 'U9w:window', 'U12t:ewsb', 'U13w0:wino0', 'U13w:wino', 'U39:susy_inflation']
  - fix m32 = 4.78e+14 (x53.6): board broke ['U12h:higgs_tanb', 'U13:stability', 'U38:soft_scale', 'U9w:window']
    - U12h:higgs_tanb: windows found, no clean repair; best seq_power [DIAL] x [1.12, 3.49] breaks none (fit 0.86)
    - U13:stability: windows found, no clean repair (data would have to move: m_t x 1/2); best m_t [DATA] x [0.001, 0.991] breaks none (fit 1.00)
    - U38:soft_scale: windows found, no clean repair; best seq_power [DIAL] x [1.23, 1e+03] breaks none (fit 0.21)
    - U9w:window: windows found, no clean repair; best Vol [DIAL] x [0.001, 0.349] breaks ['U4:n_s'] (fit 1.00)
  - fix m32 = 1.3e+15 (x146): board broke ['U12h:higgs_tanb', 'U13:stability', 'U38:soft_scale', 'U9w:window']
    - U12h:higgs_tanb: windows found, no clean repair; best seq_power [DIAL] x [1.25, 3.62] breaks none (fit 0.79)
    - U13:stability: JOINT REPAIR seq_power x 3/1 (=3, p_LE 0.85), fit 1.00, robust 0.86, board net +2
    - U38:soft_scale: windows found, no clean repair; best Vol [DIAL] x [33.1, 1e+03] breaks ['U39:r_prediction', 'U45:LVS_closure', 'U4:n_s'] (fit 0.36)
    - U9w:window: windows found, no clean repair; best gs_m [DIAL] x [914, 1e+03] breaks ['U45:LVS_closure', 'U45:small_cycle_control'] (fit 0.93)
  - fix m32 = 4.34e+15 (x487): board broke ['U12h:higgs_tanb', 'U13:stability', 'U38:soft_scale', 'U60:moduli_last', 'U9w:window']
    - U12h:higgs_tanb: windows found, no clean repair; best seq_power [DIAL] x [1.39, 3.75] breaks ['U60:moduli_last'] (fit 0.79)
    - U13:stability: windows found, no clean repair; best seq_power [DIAL] x [1.46, 89] breaks none (fit 1.00)
    - U38:soft_scale: windows found, no clean repair; best Vol [DIAL] x [165, 1e+03] breaks ['U39:r_prediction', 'U45:LVS_closure', 'U4:n_s'] (fit 0.36)
    - U9w:window: windows found, no clean repair; best Vol [DIAL] x [0.001, 0.0127] breaks ['U45:LVS_closure', 'U4:n_s', 'U4:r', 'U4:running', 'U60:moduli_last'] (fit 1.00)
## U63:scalar_axion: w0_thread (lead -1) window [-0.001, -0.991] -> **PROVEN-CONFLICT**
- blockers: ['U51:growth']; repaired: -; mechanism-only: -; geometry-change: -; rounds 1; compiled set ['U63:scalar_axion', 'U51:growth']
  - fix w0_thread = -0.901 (x0.901): board broke []
  - fix w0_thread = -0.33 (x0.33): board broke ['U51:growth']
    - U51:growth: BLOCKER - no input of its own unit repairs it at this fix point
  - fix w0_thread = -0.0991 (x0.0991): board broke ['U49:chronometers', 'U51:growth']
    - U51:growth: BLOCKER - no input of its own unit repairs it at this fix point
## U63:scalar_dark_energy: w0_thread (lead -1) window [-0.001, -0.991] -> **PROVEN-CONFLICT**
- blockers: ['U51:growth']; repaired: -; mechanism-only: -; geometry-change: -; rounds 1; compiled set ['U63:scalar_dark_energy', 'U51:growth']
  - fix w0_thread = -0.901 (x0.901): board broke []
  - fix w0_thread = -0.33 (x0.33): board broke ['U51:growth']
    - U51:growth: BLOCKER - no input of its own unit repairs it at this fix point
  - fix w0_thread = -0.0991 (x0.0991): board broke ['U49:chronometers', 'U51:growth']
    - U51:growth: BLOCKER - no input of its own unit repairs it at this fix point
## U86:proton: gs_m (lead 0.106) window [0.000107, 0.0704] -> **PARTIAL**
- blockers: -; repaired: ['U82:vac_budget']; mechanism-only: -; geometry-change: -; rounds 1; compiled set ['U86:proton', 'U45:LVS_closure', 'U82:vac_budget']
  - fix gs_m = 0.064 (x0.601): board broke ['U45:LVS_closure', 'U82:vac_budget']
    - U45:LVS_closure: windows found, no clean repair; best chi [GEOMETRY] x [0.343, 0.604] breaks none (fit 0.36)
    - U82:vac_budget: JOINT REPAIR room_left x 2/1 (=2, p_LE 0.58), fit 1.00, robust 1.00, board net +0
  - fix gs_m = 0.0235 (x0.22): board broke ['U45:LVS_closure', 'U82:vac_budget']
    - U45:LVS_closure: windows found, no clean repair; best chi [GEOMETRY] x [0.0757, 0.133] breaks ['U4:n_s'] (fit 0.57)
    - U82:vac_budget: JOINT REPAIR room_left x 1/1*Vol^(1/3) (=40.7, p_LE 0.95), fit 1.00, robust 1.00, board net -1
  - fix gs_m = 0.00704 (x0.0661): board broke ['U45:LVS_closure', 'U82:vac_budget']
    - U45:LVS_closure: windows found, no clean repair; best chi [GEOMETRY] x [0.0124, 0.0221] breaks ['U4:n_s'] (fit 0.50)
    - U82:vac_budget: JOINT REPAIR room_left x 2/1*Vol^(1/3) (=81.4, p_LE 0.96), fit 1.00, robust 1.00, board net -1
## U87:gauge_abs: gs_m (lead 0.106) window [0.000107, 0.0255] -> **PARTIAL**
- blockers: -; repaired: ['U82:vac_budget']; mechanism-only: -; geometry-change: -; rounds 1; compiled set ['U87:gauge_abs', 'U45:LVS_closure', 'U82:vac_budget']
  - fix gs_m = 0.0232 (x0.218): board broke ['U45:LVS_closure', 'U82:vac_budget']
    - U45:LVS_closure: windows found, no clean repair; best chi [GEOMETRY] x [0.0743, 0.131] breaks ['U4:n_s'] (fit 0.57)
    - U82:vac_budget: JOINT REPAIR room_left x 1/1*Vol^(1/3) (=40.7, p_LE 0.95), fit 1.00, robust 1.00, board net -1
  - fix gs_m = 0.00849 (x0.0798): board broke ['U45:LVS_closure', 'U82:vac_budget']
    - U45:LVS_closure: windows found, no clean repair; best chi [GEOMETRY] x [0.0165, 0.0292] breaks ['U4:n_s'] (fit 0.50)
    - U82:vac_budget: JOINT REPAIR room_left x 2/1*Vol^(1/3) (=81.4, p_LE 0.97), fit 1.00, robust 1.00, board net -1
  - fix gs_m = 0.00255 (x0.0239): board broke ['U45:LVS_closure', 'U82:vac_budget']
    - U45:LVS_closure: windows found, no clean repair; best chi [GEOMETRY] x [0.00271, 0.00478] breaks ['U4:n_s'] (fit 0.36)
    - U82:vac_budget: windows found, no clean repair; best vac_N_gs [GEOMETRY] x [0.001, 0.0267] breaks none (fit 0.79)

Status counts: {'PARTIAL': 3, 'PROVEN-CONFLICT': 2}
