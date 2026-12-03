# PREREG C429 DGP2 - grab and press on the two lights no dark copy fixes (written 3 Dec 2026 16:52Z, before any spin; Danny 10:48)
Found by DGP: U48:extra_radiation and U56:alpha_MZ are OUT for all 8248 partial dark copies. Diagnosis (read from the code, before spinning):
- extra_radiation: Delta N_eff = 6.14 xi_D^4 + dN_axion; dN_axion = 1.43 is the volume-modulus decay to its own axion (moduli_dr, Cicoli-Conlon-Quevedo
  channel ratio Ga/Gv with Gv = (2 z^2 nH + sfermion) Ga), not the dark copy.
- alpha_MZ: alpha_EM^-1(M_Z) = 86.4 vs 127.95 is the VISIBLE hypercharge running (field.py C148/C176, k_Y = 1.123); U56 only reads it. It is not a dark light.
GRAB: every combination of the existing rails that feed these two: nH_quiver {0,1} (Higgs pairs from the quiver), sfermion_channel {0,1}, winding_running {0,1},
dark_photon_plasma {0,1}, seq power p {0.5, 0.75, 1.0} = 48 rail sets, times the best (r, xi_D) point of each of the 41 dark contents from DGP = 1968 spins.
No continuous knob is tuned (knob_zGM, knob_tauY stay off); instead the values they WOULD need are reported (z_needed from moduli_dr; tau_Y needed =
(127.95 - alpha_EM^-1)/(2 c^2), c = 1/2) and compared with the cycle volumes the vacuum has (tau_s, tau_b = Vol^(2/3)).
PRESS: full board per spin. Rank: total board OUT, then dark OUT (U48, U57, U64, U68, U69, U72, U77; U56 minus alpha_MZ), then the two lights.
VERDICT per light: FIXED if some rail set turns it IN with no new board OUT relative to the lead master; EDGE if EDGE; else STRUCTURAL.
Master values are not changed; any rail the press favours is reported for Danny to decide.
