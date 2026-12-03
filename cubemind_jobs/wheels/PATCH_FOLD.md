# Patch fold (C443): candidate terms folded into units and scored on the whole board
Teeth T1-T3 pass (identity, planted break, failed selfcheck refused). One line per patch run; nothing enters live_board.py without its own lock.

- patch_dark [CONDITIONAL] arXiv:1208.3562 eqs.(6),(12),(22),(23); arXiv:1208.3563 eqs.(44),(46),(52),(A8); arXiv:1511.05447 eq.(3.45): ACCEPT-CONDITIONAL-WITH-KNOB; fixed ['U48:extra_radiation', 'U60:moduli_axionDR']; broke []; vacua 1.0; perturb 1.0; knobs ['Z_GM=3.0 (Giudice-Masiero coefficient; z=1 natural)', 'C_SF=1/sqrt5 (soft-mass power p~0.572)']
  - reading: the standard LVS dark-radiation formula (1208.3562 eq 22, 1208.3563 eq A8) is scale-free, which is why U60 never moved. Natural z = 1 gives dN 1.43; the bound needs Gamma_vis/Gamma_a >= 33 -> Giudice-Masiero z ~ 3 (with the sfermion channel) - a KNOB. Dark pions need xi_D ~ 2e-4 (asymmetric reheating, breaks the mirror) and Lambda_D/Lambda_QCD ~ 0.2: both KNOBS, no LVS derivation found.
