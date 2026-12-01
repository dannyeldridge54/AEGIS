# PREREG C307: the light bond (photon-dark photon kinetic mixing) derived from the wall separation
Locked 2026-12-01, before computing.

**Idea (Danny 12:42–12:44).** The resonance is the bonds within the links. The light bond's strength should come from how far apart the two walls are, not from a hand-set number. The engine currently sets eps_D = 1e-12 by hand.

**Formula (imported, with its label).** From arXiv:2311.10817, eq. (98), for D3-brane sectors separated in a large Calabi–Yau with 3-form flux:

χ ≈ 5·2¹⁰/(4!·π⁹) · g_s⁻¹ · V^(−4/3)

- V is the volume in 10d Planck units.
- The authors quote an uncertainty of 1–2 orders of magnitude.

**Caveat.** The paper treats smooth D3-branes. Our walls are quiver branes at singularities, which the paper names as future work. So this is an imported estimate, not a derivation on the quiver.

**Inputs from the lead.**
- g_s = 0.121 and Vol = 41491.40973884928.
- Unit conventions: (A) V = Vol, taken as already in Planck units; (B) V = Vol·g_s^(−3/2), converted from string units.
- Central value: the geometric mean of A and B.
- Band: from B/100 to A×100.

**Pass.**
- With eps_D at the central value, every light on the board must keep its record state (U64 kinetic portal, U68 direct detection and the rest).
- Robustness: the band's upper end must stay below U64's eps_max.

If both hold, the rail `eps_from_flux` replaces the hand-set eps_D (label: imported estimate). Otherwise the result is MISS, with the conflict recorded.

**Prediction.** The central value lands around 1e-9 to 1e-8, below the limit. The upper end may come close to it.
