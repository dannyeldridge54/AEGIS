# PREREG C429 BARYO + U65 - two board corrections found while steering (written 3 Dec 2026 18:40Z, before the change; Danny 12:03 "all of them")
U65: the unit is labelled "blow-up inflation reference lens (C224, not counted)", but its lights are scored for the lead, which inflates with SERAPIS. Fix: U65
lights join the lead's not-applicable list (as the other reference lenses already are). No other change.
BARYO: the derive stage C3b computes leptogenesis on this vacuum (E3 Majorana mass M1 = M_s exp(-2 pi tau_s), Davidson-Ibarra eps_max = 3 M1 m_atm /(16 pi v_u^2),
thermal if T_rh >= max(M1, 1e9 GeV), non-thermal from inflaton decay if m_inflaton > 2 M1: eta_max = 7.04 (28/79) 1.5 (T_rh/m_inflaton) eps_max), but the board
only knows the Affleck-Dine route. New RAIL baryo_mech = 'lepto' (default off = unchanged): the board reads this route. Its lights use the same rules as AD:
rotation_mechanism = 1 if eta_max >= eta_obs (6.1e-10); AD_tuning_P = the fraction of a uniform CP phase delta with |sin delta| eta_max >= eta_obs
= 1 - (2/pi) arcsin(eta_obs / eta_max) (0 if eta_max < eta_obs). Control: with baryo_mech off every light is identical.
The rail is a derivation the engine already has (C3b), moved onto the board; adopting it is Danny's call.
