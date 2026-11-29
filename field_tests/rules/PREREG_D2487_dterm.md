# PREREG D2487 — the visible SU(2) D-term added to the two-field run (locked before running)
Model: tools/bridge/two_field_ns_r.py run(copy=True, rt=True, ak=pi) (identical to D2454's nsr_pi) PLUS V_D(u) = A theta(y)^2 in the code's F units, with
y = e^u, theta(y) from D2483/D2486 (b = 1/2, varrho = sqrt3 y / 2, tan theta = Im/Re of 0708.2285 eq. 2.9), A = (1/g^2) M_s^4 / (8 pi^2 V_inf) from hep-th/0201205 eq. 5.40,
1/g^2 = 25/(4 pi) [alpha_2 from memory], V_inf^(1/4) = 4.63e15 GeV taken as the code's F = 1 [approximation, disclosed]. Gradient of V_D by central difference in u.
Cases: (4,-2,6,-3) and (7,1,0,0), both at M_s = 1e16 GeV.
Comparison: D2454's stored nsr_pi (same code and settings, deterministic; not recomputed).
Rule (as D2437/D2454): SAFE if |n_s shift| < 0.0015 and |r shift| < 10% at N* = 50 and 55; else UNSAFE.
Disclosed expectation (D2486's slope ratios -2.3% and -30%): (4,-2,6,-3) SAFE, (7,1,0,0) UNSAFE (n_s shifted up, the D-term opposing the roll).
One run. Script tools/bridge/dterm_d2487.py.
