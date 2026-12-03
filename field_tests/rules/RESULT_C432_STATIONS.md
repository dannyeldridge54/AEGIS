# RESULT C432 STATIONS - every board node as a filtration station, with a twist ring (PREREG_C432_STATIONS + DEVIATIONS D1-D3)
Engine: cubemind_jobs/wheels/node_station.py (mode `python wheel.py stations`; teeth 5/5 + twist 2/2). Local re-evaluation reproduces all 151 board lights.
Full table: cubemind_jobs/wheels/NODE_STATIONS.md; data cloud_runs/C432_stations.json. All LENS (no master, light or data changes).
1. 40 failing lights (25 OUT + 15 EDGE): 32 RIGID (no single input on x1e-3..1e3 flips them - they need structure), 3 KNOT, 5 FREE (locally).
   KNOT: lvs_barrier (wants m32 x49), gauge_abs (wants g_s x0.24), proton (EDGE; g_s x0.66 or m32 x150 or Vol x0.0013).
   FREE (local cut, upstream ignored): extra_radiation (dN_axion x0.053), hypercharge_D7 EDGE (x0.52), scalar_axion + scalar_dark_energy (w0_thread -0.4%),
   vac_budget (room_left x5 or vac_N_gs x0.2).
2. g_s is the pinned hub: 17 consumers, the band that keeps its IN consumers IN is narrower than the 0.125-dex grid step, and every failing node that links to
   the centre has g_s as its strongest gear (13 of 13). Centre gears from g_s: T_d_moduli +28, dark dilations +-21.7, m32 +12.6, Vol -12.1 (check: LVS
   predicts -a tau_s = -2 pi x 1.85 = -11.6), M_s +6.3. Composed outward gains reach x108 (U83 via dD_h) and x50 (U43, U86 via m32).
3. Dark energy (U50, U58, U59, U62, U63) and flavour (U42, U55) do not link to the centre: separate threads. In the dark-energy thread, U63 wants w0_thread lower while
   U58 and U59 flip IN at +10%: opposite twists on one dial (fragility table).
4. Twist rings: the board's unit wiring is a one-way tree outward from the centre - 0 closed loops. The only restoring loop (moduli stabilisation) lives inside
   the centre (field LVS), not on the board.
5. Simplify (vortex / small-number) lens: 0 of 13 want factors beat the null (expected ~0.1). NULL.
6. Counter-rotation: U43 (neutron lifetime) twists against 91% of its shared-access neighbours; U41 83%, U84 75%.
D2 note: the first run's fermion_model fit and its 9/10 lens hit were artifacts of a model code and are void.
