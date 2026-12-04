# PREREG C441 NS_PC - Navier-Stokes blow-up search, built here, run on the PC (written 4 Dec 2026 ~10:05Z, before any run)
Danny 04:01 CT: "Do them" (the NS counterexample path + the Zenodo package). Label: a numerical blow-up SIGNAL is not a counterexample. A Clay counterexample needs a
rigorous (computer-assisted, interval-arithmetic) proof of finite-time blow-up of a smooth, finite-energy 3D NS solution; this job is the search stage only.
Engine ns_pc.py: 3D incompressible NS, pseudo-spectral on the 2pi-periodic box, real FFTs (rfftn), 2/3 dealiasing, RK4, adaptive dt (CFL 0.5), float64; initial data
 Taylor-Green or Kerr-type antiparallel vortex tubes; live progress file (cloud_runs/C441_ns_progress.json) every 0.05 time units; checkpoints every 0.5; memory estimate
 refused if > 80 % of free RAM.
Monitors (every 0.05): max |omega| (BKM), enstrophy, energy, spectral tail (enstrophy in the last resolved shell / peak).
Signal rule (fixed now): a run is RESOLVED while the tail < 1e-6; inside the resolved window the fold of max|omega|(t) compares A/(T*-t) (blow-up form, BKM-critical) vs
 A e^{bt} vs the generic cubic (BIC, > 2). 'Blow-up signal' = A/(T*-t) preferred AND T* stable (+-5 %) when N doubles (256 -> 512). Anything else: 'no signal'.
TEETH (cloud, N = 32): divergence < 1e-12; dE/dt(0) = -2 nu Omega(0) = -0.75 nu for Taylor-Green (relative 1e-6); energy non-increasing; the RK4 step halves -> error drops ~16x.
PC plan (bridge C023): N 128 -> 256 (-> 512 if RAM allows: ~0.4 GB per real field at 256^3, RK4 needs ~10 fields), nu 1/1600 and 1/5000, both initial data.
