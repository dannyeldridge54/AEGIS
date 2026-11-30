# PREREG C162 — a knob on every gap, fitted by turning, kept as containers (locked before wiring)
Date 2026-11-30. Extends C161. Every OUT/EDGE lens of the live candidates gets a knob that stands for the missing physics; default OFF (0) = lights unchanged.
Knob lenses are never counted as derived; the derived gate treats role 'knob' like an assumption. The fit window of each knob (where its lens is IN and nothing else worsens)
is kept as a CONTAINER: the target its derivation must land in. Containers never move to meet a derivation.
| gap (lens) | knob | physics it stands for |
| U42 masses, b/tau, CKM, nu split, PMNS, nu CP | knob_eps_*, knob_q_*, knob_btau, knob_ckm12/23/13/d, knob_pmns12/13/23, knob_MN2 (+ knob_MN3), knob_nuCP | flavour at the dP point: (M, m, 0) + radiative lightest; mixing; heavy partners. Knob mode replaces the U42 prediction, scored with the fermion wheel's own anchors and weights |
| U43 neutron lifetime (beam) | knob_n_dark | neutron dark-decay branching: tau_beam = tau / (1 - BR) |
| U44 Li7/H (SBBN) | knob_Li7 | late Li7 destruction factor (dark-sector photodisintegration or stellar): Li7/H = SBBN / f |
| U44 Omega_Lambda | knob_OmegaL | the vacuum energy the uplift/thread must give, as Omega_Lambda (pull vs data) |
| U48 lensing S8 (DES) | knob_S8 | extra small-scale suppression from dark-wall interactions: S8 -> S8 (1 - s) (both S8 lenses move: a trade) |
| U36 birefringence | knob_beta | rotation angle (deg) of a light axion, scored against the registry angle as if calibrated |
| U36 W0 explicit | knob_W0flux | an explicit G3 flux in the compass W0 band exists (switch) |
| U36 O3 poles | knob_NO3 | number of isolated O3 points (count) |
| U38 radiative EWSB | knob_EWSB | factor on the zero-crossing scale Q_x (RG input not on the wheel) |
| U50 sound (DESI+CMB) | knob_w0, knob_wa | dark energy not from the thread (overrides w0_thread, wa_thread) |
| U41 leptogenesis (thermal) | knob_M1 | lightest heavy Majorana mass: IN if 1e9 GeV <= M1 < T_rh |
| U22 hidden EFT | knob_hid | factor on the hidden condensate scale (Lambda, glueball) |
| dark Higgs sign branch | knob_dark_sign | -1: dark EW unbroken until dark QCD -> r = 1e-3 |
Every knob is breathed by the engine from its data/knot centre; containers.py keeps the windows; the gap map closes a container when its derivation lands inside.
