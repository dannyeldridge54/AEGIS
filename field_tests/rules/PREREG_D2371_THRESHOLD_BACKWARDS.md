# PREREG D2371 — pp: the two threshold numbers of term 11 from the same backward construction on one torus (28 Nov 2026)
Written and pushed before the run. One run. DISCLOSURE: the numbers 1.0335 and 1.0547 are known to equal -ln(y |eta|^4) at rho and i (checked by hand
from our stored |eta| values before this lock), so agreement is expected; what the run adds is the construction with no input and the count of what
the construction does NOT fix.
**Setup.** The threshold function is the same family's member with a constant source: y^2 (f_xx + f_yy) = 1. Backward construction on one torus:
    f(x, y) = -ln y + a y + b + sum_{n=1..6} c_n exp(-2 pi n y) cos(2 pi n x)
with a, b, c_n unknown; condition: the torus's own symmetry f(z) = f(-1/z) at 12 points z = x + 0.6 i (as D2369). The constant b cancels in that
condition, so it is NOT fixed by the construction; report with b = 0.
**PASS:** a within 1e-6 of pi/3; f(i) and f(rho) at b = 0 within 1e-6 of the stored 1.0546882809956721 and 1.0335192759626157.
**Reported:** c_1 (expected 4); the difference f(i) - f(rho), which is b-independent; and the statement of what b means for term 11's alpha_s number.
