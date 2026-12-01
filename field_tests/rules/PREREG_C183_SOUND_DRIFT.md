# PREREG C183 — does the sound ruler change pitch over time? (Danny: "time and sound adjusting frequency plus return wave"; locked 2026-11-30)

Field prediction: the sound ruler r_d is set once, at the drag epoch, and its pitch is fixed after that (beta = 0).

Test (sound.py data: DESI DR2 BAO + CMB theta*): allow the ruler to drift with time,
r_d(z) = r_d * (1 + beta * ln(1+z)).
- beta is fitted with h free, at the registry omega_m and omega_b.
- Run on two backgrounds: LCDM and the field's thread (w0, wa).
- sigma_beta comes from the curvature (delta chi^2 = 1).

Lights (U58:drift):
- IN if |beta| < 2 sigma
- EDGE if < 3 sigma
- OUT otherwise

Both backgrounds are reported; the thread background is scored.

Positive control: inject beta = +0.01 into mock data, made from the LCDM best fit at the real errors with no noise. The fit must recover 0.01 within 1e-3.

Return wave: the CMB's even peaks are the rarefaction half of the standing wave. The wheel reads only theta* (G35: no full spectra), so that part is reported as NOT TESTABLE here, not scored.
