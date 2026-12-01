# PREREG C192 — derive the dark Higgs ratio r instead of dialling it (Danny 21:26: "derive that number, it should settle the rest"; locked 2026-11-30)

Now: r = sqrt(Delta) * M_soft / v, with M_soft = m32 * Vol^(-seq_power) (the visible sector's sequestering, seq_power = 3/4) and Delta an assumption dial (1 by default). At Delta = 1 the dark atoms do not collide (cores OUT), and the core window on the engine needs Delta ~ 3e-4 to 2e-3.

Hypothesis (no fitting):
- The dark wall is NOT tuned (Delta = 1: its Higgs sits at its natural soft scale, unlike ours, which is tuned to v).
- It sits at its own singularity, so it is sequestered with its own power p_D taken from the field's LVS ladder: p_D in {1/2, 3/4, 1, 5/4, 3/2, 2}.
- Then r(p_D) = m32 * Vol^(-p_D) / v. Nothing is tuned.

Test (both candidates):
- For each p_D on the ladder, set r via dark_mismatch = (r(p_D) / r(3/4))^2 (the same field path).
- Spin the board at the C191 fit-all state (all other knobs at their centres).
- Read U57 (cores, cores_ions, plasma), U48, U56 and the dark-sector lights, plus the total not-IN count.

Verdict:
- IN if some ladder p_D puts U57:cores_ions IN without turning any other light from IN to not-IN.
- EDGE if it is EDGE.
- OUT if no ladder value works.
- If two or more p_D work, report all (no pick).

Report: which p_D, the r it gives, the dark proton mass, and whether one shared asymmetry (C177) then holds.

Positive control: p_D = seq_power (3/4) reproduces the field's current r (dD_h) to 1e-9.
