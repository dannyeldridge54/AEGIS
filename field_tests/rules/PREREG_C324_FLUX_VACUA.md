# PREREG C324: explicit flux vacua on the host (R2 build)
Locked 2026-12-01 14:40. The search is already running; this lock is written before any of its results are read.

**Tool.** fluxvac.py. LCS periods from the mirror's data (CYTools on the M polytope: h11 = 49, of which 43 are toric). The flux equations are solved as 4 real equations (hybr).

Teeth, both passing:
- the monodromy is integer and symplectic, on the quintic and on the host ray;
- 11 quintic vacua solve to |DW| ~ 1e-14.

**Approximation (labelled).** One ray v inside the mirror's Kähler cone (the stretched-cone tip, integer, min q·v = 1), giving κ_eff = 5.13e7 and c2·v = 7304, with χ(X) = −72. The other 48 directions are assumed stabilised by fluxes aligned with v.

**Search.**
- Random integer fluxes with |f|, |h| ≤ 40 and N_flux ≤ 88 (the D3 room left on the board).
- Vacua are kept when Im z ≥ 0.5, as an LCS proxy.

**Question.** Do explicit vacua exist at weak coupling (g_s ≤ 0.3), and does any land in the board's band g_s 0.10–0.14 with W0 10–11.4?

**Verdicts.**
- **PASS:** at least one vacuum lands in the band. Report the explicit fluxes, and G13/G26 move from placeholder to explicit, under the approximation.
- **PARTIAL:** vacua exist at weak coupling but none in the band. Report the W0 and g_s distribution.
- **MISS:** no weak-coupling vacua.
