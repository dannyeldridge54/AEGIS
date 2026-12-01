# PREREG C303 — torus flow: out from the centre and back in (Danny 12:26)
Locked 2026-12-01 before any scoring.

**Idea (Danny).** The Higgs field sits at the centre and drives the field outwards. The field also returns inwards, like a generator. The stages are not a straight ladder: each outward stage has an inward partner, mirrored through the centre.

**Test.** Centre: v = 246.22 GeV. A stage E_out above the centre and a stage E_in below it are a mirror pair when |ln(E_out·E_in/v²)| ≤ 0.35 (within a factor of 1.42). Pairs are matched one-to-one, greedily, best match first.

**Stages (fixed list, GeV).** These are the 8 derived stages from C302 plus:
- M_P = 2.435e18;
- heaviest neutrino m_ν3 = 5.02e-11;
- dark-energy scale ρ_Λ^{1/4} = 2.25e-12.

**Chance.** 20,000 draws of 11 log-uniform energies over the same range, with the same matching. p = fraction of draws with at least as many pairs.

**Verdict.**
- PASS: at least 3 pairs and p < 0.01.
- Otherwise MISS.
- Robustness only, not used for the verdict: centre at m_h = 125.25 GeV.
- Known prior pattern, so it cannot count as new evidence on its own: the seesaw m_ν·M_R ≈ v².

**Prediction (mine, before the run).** MISS, because the derived stages crowd above the centre.
