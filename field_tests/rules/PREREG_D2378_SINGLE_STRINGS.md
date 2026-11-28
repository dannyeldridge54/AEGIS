# PREREG D2378 — Danny 16:48: "are you following the lattices ... all the way to the torus itself, to the singular strings?" — identity check (28 Nov 2026)
Written and pushed before the run. One run. DISCLOSURE: this is a known identity; agreement is expected.
**Statement to check.** The function is literally a sum over single strings, one term per lattice point: E(S, 3/2) = sum over integer pairs (m, n) != (0, 0)
of  y^(3/2) / |m + n S|^3.  Each pair is one string (m units of the fundamental string bound to n units of the other kind); |m + n S| is its tension up to
a common factor.
**Computed:** (1) the direct lattice sum (|m|, |n| <= 2000, with the analytic tail for the remainder) at S = rho and S = i against the engine's stored
function (tools/bridge/bridge.py E32); (2) the n = 0 part alone (fundamental strings only) against the starting profile 2 zeta(3) y^(3/2);
(3) at each knot, how many strings share the lowest tension.
**PASS:** (1) agree to 1e-5 relative (limited by the truncated sum); (2) to 1e-12; (3) two at i, three at rho (counting a string and its reverse once).
