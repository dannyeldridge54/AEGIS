# PREREG D2587 — the full derivation web: every layer with its goalposts set at once, run to the end (Danny 10:53: "set up the full entire derivation web for the engine at once and have it run till the end")
Locked 29 Nov 2026 before computing. One lock for the whole web. Models reused unchanged: D2576 four-engine (N, D, V, P; DIALS as locked there, chi = 12) and D2585/D2586 modulus layer.
Coupling (new): the modulus layer's total Delta N_eff (axion branch + 0.134 f) is fed into the visible engine V in place of the bare dN, so BBN/CMB pulls see the real radiation.
Dials: log10 m_3/2 in [9, 13]; a (axion channel open) in [0, 1]; x (visible dilution) in [0.40, 1.00]; f (negative-space radiation surviving) in [0, 1].
Goalposts, per layer (all must hold at once):
 G0 geometry/visible: V's unmet list empty (n_s, r, running, alpha_s, D/H, Y_p, N_eff pulls as locked in D2516/D2576) with the coupled Delta N_eff.
 G1 four-engine: forward (N,D,V,P) and backward (P,V,D,N) fixed points agree to 1e-6 at the final point, with the coupled dN.
 G2 hold: Vol in [5e3, 5e4].
 G3 dark photon: CMB annihilation p_ann <= 3.2e-28.
 G4 modulus: T_R > 5 MeV; Omega_wino <= 0.12; gravitino decays before wino freeze-out (T_grav > m_wino/25).
V depends on (chi, dN) only at fixed dials, so its pass window in dN is found once by bisection (tol 1e-9) and checked against 200 direct samples (must agree 200/200, else V is called directly everywhere).
Run to the end: stage 1 grid 17 (m) x 21 (a) x 25 (x) x 11 (f). Stage 2 helix zoom: centre = passing point with the largest minimum normalised margin over G0 and G4
(margins: log10(T_R/5 MeV); (0.12 - Omega)/0.12; log10(T_grav/(m_wino/25)); dN distance to the nearer V-window edge / window width); each round re-grids 9^4 around the centre at half the previous span (clipped to range);
stop when the centre moves < 1e-4 (normalised units) or after 40 rounds. Reverse: rerun the zoom with reversed grid order and starting span from the opposite corner's best point; both must land within 1e-3.
Boundary confirm: at the final centre, helix-bisect each dial to its region edge (tol 1e-6) and confirm the flip at +-1e-4.
Report: region fraction of stage-1 grid; per-m3/2 a and x ranges; whether the v6 point (x = 0.722, a = 1, f = 1) is inside; final centre and its numbers for every layer.
Verdict: CLOSED-REGION (non-empty, zoom converged, reverse agrees, all edges confirmed) / OPEN-EDGE (region reaches a dial range end — named) / EMPTY.
