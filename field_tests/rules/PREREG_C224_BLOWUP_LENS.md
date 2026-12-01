# PREREG C224 — blow-up inflation as a reference lens on the board (U65, not counted)

Locked 2026-12-01.

## Unit
U65 computes the Conlon–Quevedo blow-up inflaton (blowup.py, C208 model) at the field's own m32, Vol, g_s and χ, with W0 = m32·Vol/(√(g_s/8π) M_P), N* = 55, A = 1.

## Lights
- light_blowup_cobe: IN if |ln(A_s/2.1e-9)| ≤ ln 3; EDGE if ≤ ln 10; else OUT.
- light_blowup_ns: IN within 2σ of Planck 0.9649 ± 0.0042; EDGE within 3σ; else OUT.

## Status
U65 is a knob/reference unit (in knob_units, not counted). The candidates' inflaton is still the SERAPIS/thread branch. U65 shows where in (g_s, χ, Vol) a blow-up inflaton would work, for the next session's branch switch. Its positive control is blowup.control (C208 D1).
