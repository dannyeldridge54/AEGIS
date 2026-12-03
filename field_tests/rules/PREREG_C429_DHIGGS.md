# PREREG C429 DHIGGS - the volume modulus's dark branch follows the chosen dark copy (written 3 Dec 2026 18:31Z, before the change)
Found while steering: U60:moduli_split is OUT because moduli_dr.calc gives the dark copy the SAME Higgs channel as ours (nHD = nH, mirror assumption, C186):
branching Gd/Gv ~ 1 > 0.0067. The lead now uses the PARTIAL dark copy (D6, master dark_copy = 'partial'): an SU(n_c) + U(1) quiver with no dark Higgs doublets.
Its Higgs-channel width is therefore 0; the only dark channel is the loop-suppressed gauge one (JGP2 tie T1, B ~ 1e-5).
CHANGE: field passes dark_higgs_pairs = 0 when dark_copy == 'partial' (else nH, unchanged); moduli_dr.u60/calc use it for nHD. No other input changes.
CONTROL: with dark_copy != 'partial' every light is identical to before (mirror models unchanged). Expected: U60:moduli_split goes IN for the lead; nothing else moves.
