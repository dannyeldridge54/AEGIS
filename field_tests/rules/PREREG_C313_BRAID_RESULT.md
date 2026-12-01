# C313 result: MISS (as predicted). The braid unwinds.
**Teeth: all pass** (0.2 s).
- The braid with no kick and no vortex reproduces the thread: (−0.9111, −0.1551) against (−0.9111, −0.1550).
- A rotated start changes nothing without the vortex.
- amp → 0 gives ΛCDM.

**Scan.** 60 settings: amp 0.15–0.20, kick 0–3, vortex ε 0–0.6. The run takes 92 s.
- **Best:** amp 0.19, kick 0.3, ε = 0, giving (w0, wa) = (−0.78, −0.40). That is 1.6 box-units off: w0 matches, but wa is too weak by 0.39.
- **The winding dies out.** At most 0.03 turns survive to today, because the angular charge dilutes as a⁻³, as predicted. Larger kicks only freeze the field toward w = −1, for example kick 1 → (−0.97, −0.04).
- **The Z3 vortex term never helped.** The best result is always at ε = 0.

**A side finding (measurement).** The plain single thread at amp 0.18 already gives w0 = −0.787, which matches the data (−0.79). Only wa (−0.39 against −0.79) is off. The field could therefore take over knob_w0 if wa is allowed to sit about 2σ from DESI's central value. That is a choice for the record, not adopted here.

**Verdict:** MISS. The w0/wa knobs stay.

**Tooling:** braid.py is toggleable (strands, kick, θ0, ε) and cached. T14 added.
