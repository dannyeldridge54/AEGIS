# DEVIATIONS C375
- D1 (Danny 20:14): grade the Gopakumar-Vafa computation by the direction the search moves (stretched-cone tip) and keep the lowest-degree curves. Ran 10 min without
  finishing the first 50 curves (49-modulus mirror); stopped.
- D2 (Danny 20:24-20:25, "start on the inside, the first mirrors"): the instantons are taken from the lines INSIDE the mirror's del Pezzo divisors. The mirror has 37 del Pezzo
  divisors of 47 (dP1 x9, dP2 x9, dP3 x8, dP4 x3, dP5 x3, dP6 x3, dP7, dP8). Their torus-invariant (-1)-curves (C = D_j|D_i with C^2 = -1 in D_i) are rigid (-1,-1) curves in
  the CY, GV = 1 each, with multicovers through Li3: 46 distinct lines. Degree 1 only (labelled: curves not inside a del Pezzo, and higher-degree classes, are omitted;
  inside a del Pezzo the higher degrees alternate in sign).
- D2 also fixes a consistency issue found on the way: the mirror's intersection numbers, Kahler cone, tip and the line charges are now taken from ONE CY object and basis
  (C375_mirror.npz; every line has positive volume at the tip, min 1). C351 was internally consistent with its own saved object, so its verdict stands.
- Rules, windows and the trust test are unchanged.
- D3 (Danny 20:37, "all of them rotating at the same speed, counterclockwise"): the D2 run was stopped after 324 s (122 fluxes, 0 converged). Starting points now turn all
  moduli together: Re z^a = theta for every a, theta stepped counterclockwise 0, 1/4, 1/2, 3/4 for every flux choice (one full turn; monodromy makes one turn complete).
  Random real parts are dropped. Rules, windows, instantons and the trust test unchanged.
- D4 (Danny 20:41, "catch and turn everything like we did"): the opposite turn (C376) is carried to all 43 moduli with the del Pezzo instantons on (an integer 88x88
  period map, the same as at LCS); every accepted vacuum is checked for its twin (twin_ok). Batches 40 and eight per round on two cores (one worker had idled).
  The D3 run was stopped before its first round returned (one 120-row batch ran > 13 min).
- D5 (Danny 20:43, speed): solver hot paths made faster without changing the equations (teeth unchanged: LCS match 5e-16, instanton derivative 6.5e-10): instanton second
  derivatives as one matmul over precomputed curve outer products, series length cut to the terms above 1e-17, matmuls for the period contractions (2.5x); and rows
  that have not improved 10% in 15 Newton steps are dropped as non-converging (quintic control: 33 vacua vs 34 - one slow converger lost; labelled). A full
  100-step solve of 40 rows: ~21 s (about 7x faster than D4). The D4 run was stopped and restarted on the faster solver; its partial counts are in the log.
- D6 (21:00, found while building C378): the acceptance gate |D W| < 1e-8 was ABSOLUTE; at the stretched-cone tip |Pi| ~ 2e6, so it sits at machine precision and an exact vacuum
  could fail it. The C375 count of 0 converged is therefore an upper-bound statement about the gate, not proof that no random flux converged; C378 uses the relative gate.
