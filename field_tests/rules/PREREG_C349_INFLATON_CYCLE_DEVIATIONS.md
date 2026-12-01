# DEVIATIONS C349
- D1 (before any host result was read as an outcome): the lock wrote chi(O_D) = (D^3 + c2.D)/12 and named the P11169 test divisor a dP8 (D^3 = 1, c2.D = 11). Both wrong:
  Riemann-Roch on a CY gives chi(O_D) = D^3/6 + c2.D/12 = (2 D^3 + c2.D)/12, and P(1,1,1,6,9)[18]'s small divisor is a P^2 = dP0 (D^3 = 9, c2.D = -6). The teeth failed on the
  wrong statement and caught it. Fixed: dP_n means chi = 1 with D^3 = 9 - n (so c2.D = 2n - 6); teeth = the P^2 of P11169. The outcome rules are unchanged.
  (The first host scan ran with the wrong formula and found nothing; it is discarded, not used.)
