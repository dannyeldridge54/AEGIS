# PREREG D2464 — shape-free visible sectors among the stored Z6' survivors (locked before running)
Question (D2463 way-out i): is there a stored survivor whose SU(2) stack b — or every stack — is supersymmetric for ANY varrho, so visible SUSY does not pin our rolling shape?
Data: tools/seed/z6p_scan3a.json (the 2,000 stored survivors of D2152), bulk part = first 4 entries (P, Q, U, V) of each cycle.
Shape-free rule (0708.2285 eq. 2.9, ABa, b = 0): (P - Q)/(2 varrho) = U + V for all varrho  <=>  P = Q and U + V = 0. A stack and its orientifold image share this.
Counts reported: N_b = survivors with stack b shape-free; N_all = survivors with a, b, c, d and all hidden stacks shape-free.
Verdict: WAY OUT if N_all >= 1; PARTIAL if N_b >= 1 and N_all = 0; CLOSED (for the stored sample) if N_b = 0.
Disclosed expectation: the 4 shape-free bulk cycles in z6p_checks3.json ((0,0,1,-1), (0,0,3,-3), (0,0,7,-7), (1,1,0,0)) have zero bulk intersection with
each other (checked by hand), so chirality would have to come from exceptional parts; I expect N_all = 0 and N_b small or zero.
One run. Sample only (2,000 of 3.7e6, the first stored, not random): a CLOSED verdict holds for the sample, not the class.
