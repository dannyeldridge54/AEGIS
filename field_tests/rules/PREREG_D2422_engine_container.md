# PREREG D2422 — the container as a node in the Hexagon engine, locked 29 Nov 2026 ~05:00Z before running
**What is added.** tools/rings/container_node.py: node N7 "container" for tools/rings/hex.py. It computes (no fit, no data term): the separate copy's
resting size during inflation (push fs s^-3 with fs = 1, plus h F_T(s), F_T exactly D2418's), its mass m^2/H^2 = (2/3) s^2 U'' / ((1 + U_min)/3)
(D2394a convention), the racetrack minimum s* = 3.275, and it reads D2418's stored runs. Its postulate step scans h over 81 values, 0.01-100 (log).
**Question.** Is there a copy strength h that is BOTH heavy during inflation (m^2/H^2 >= 9/4) AND rests within 1% of s*?
**Expectation by hand (disclosed).** No: from D2394a, heavy needs h of order 1 (rest near 1.8), and the match is at h near 0.1 (light).
**Engine checks (must all hold, else the node is removed):** (E1) with N7 in, the engine's own tests H1-H5 (tools/rings/test_hex1.py) still pass;
(E2) N7 reproduces D2394a's corrected i-line values at h = 0.1 and 1 (0.223, 3.528) to 1%; (E3) the loop ends NULL and N7's entry is a FLAG
(it can never change a knob).
**Verdict.** The scan's answer is reported as computed (YES with the h, or NO with the two ranges). One run.
