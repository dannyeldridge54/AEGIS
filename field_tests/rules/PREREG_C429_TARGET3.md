# PREREG C429 TARGET3 - every mechanism the engine has, spun together (written 3 Dec 2026 18:25Z, before the run; Danny 11:58 "put all the derivations ... plug it
# into the machine so it can do it all in spinning ... all at once")
Same method, base, scoring and classes as TARGET2 (+D1). The move set is widened to every mechanism field.py implements, with its own parameters:
 new RAILS: coupled_de {0,1} (dark energy as the coupled field, C364), dark_drift {0,1}, dd_growing {0,1}, dd_shape {0..3}, AD_cut_winding {0,1,2},
            flavour_vev {0,1} (already), knob_dark_sign excluded (it overrides r).
 new DIALS (mechanism parameters, assumptions): knob_kappa (one flat-direction coupling -> eps_up and eps_down, C323; acts with flavour_vev = 1),
            knob_cpAD (Affleck-Dine CP phase, rad, -pi..pi), dd_beta (-0.3..0.3), dd_slope (0.5..2.5), h_thread (0.66-0.72), loop_phi_coeff (0.02-0.2),
            y_nu1 (0.1-3), T_rh (1e6-1e12 GeV), N_e (45-65).
 KNOBs (per-observable: knob_w0, knob_wa, knob_MN2, knob_MN3, knob_tauY, knob_zGM, knob_eps_up/down) stay out of the steering; only needs reported.
Pairs include conditional ones (a dial that acts only with a rail on). Ascent over singles + pairs, no new OUT. Report OUT after rails, after rails + dials, and
what remains by bridge root. Master values unchanged.
