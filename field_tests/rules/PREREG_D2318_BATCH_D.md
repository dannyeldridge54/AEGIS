# PREREG D2318 — Batch D: the remaining failing rows, one yes/no each (locked 28 Nov 2026 before running)
Only ONE of the five items is a computation; the other four are verdicts from the record with a one-sentence requirement (goalpost 1).
**D1 (row K2) dark-matter mass recount with the superpartners in the bath — computation.**
Batch A (A6) found the portal decouples at ~3e7 GeV, above all superpartner masses. Method: chemical potentials for quark doublets q, lepton doublets l,
Higgs h, dark particle X; constraints (i) electroweak sphalerons 3 mu_q + mu_l = 0 per generation sum, (ii) hypercharge neutrality, (iii) portal X^2 L H_u
in equilibrium 2 mu_X + mu_l + mu_h = 0; Yukawas mu_u = mu_q + mu_h, mu_d = mu_q - mu_h, mu_e = mu_l - mu_h.
 - SM bath (reproduces D1676): fermions weight 1, the Higgs doublet (complex scalar) weight 2.
 - Supersymmetric bath: every chiral multiplet weight 3 (fermion 1 + complex scalar 2); two Higgs multiplets H_u (mu_h) and H_d (-mu_h); gauginos carry no
   charge; X a full chiral multiplet (weight 3 per state).
 Because the portal freezes far above the electroweak scale, the conserved quantities afterwards are X-number and B - L; the final baryon number is
 B = (28/79)(B - L) (Standard Model content at the electroweak transition). So m_X = 5.364 m_p x B_final / n_X with n_X/(B - L) taken at decoupling.
 Expectation written now (to be confirmed or refuted by the run): the supersymmetric weights multiply all matter terms by 3 and the Higgs term by 6/2 = 3,
 so the constraint matrix is unchanged and m_X stays 12.8 GeV. Rule: if |m_X(SUSY) - 12.8| < 0.2 GeV, row K2 returns to HAVE (and A6's MISS is withdrawn
 by correction note); otherwise K2 takes the new value and the direct-detection rows must be redone.
**D2 tadpole (C2), D3 exotics (C8), D4 control at rho (C13), D5 dark-sector force carrier (C19):** verdict YES / NO / CONDITIONAL from the locked record
(D2075-76, D2102 B2/B3, D2058/D2073, D2098) combined with today's batch results (B: the threshold wants 1-3 vector-like doublet pairs; C: the volume
needs a condensing pair of rank >= 9 at size 20). No new computation; each gets one requirement sentence.
One run: tools/bridge/batch_d.py. Fixes via DEVIATIONS.
