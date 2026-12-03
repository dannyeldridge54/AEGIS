# C432 STATIONS deviations (written before any station result is scored; the first run was interrupted at S2 42/45 and is discarded)
D1 (Danny 14:28 CT: "around each of them a smaller node that calculates the twisting patterns of the access points each one is connected to, outwards").
 New stage S6 TWIST RING, a satellite of every station, fixed now:
 - Link twist: for a wire A.output o -> B.input o (auto by name, plus manual B.wires), the twist of the step i -> o inside A is the S1 elasticity e = d ln o / d ln i
   (gear ratio |e|, sense sign(e): + same, - reversed).
 - Ring of A: from each numeric input i of A, follow outward through A's outputs and their consumers to depth 3; path gain = product of the elasticities (first-order,
   linear propagation - not a re-spin), winding = number of sign reversals on the path, and the lights the path's last unit carries. Paths with |gain| < 1e-3 are cut.
 - Loops: a path that returns to A closes a loop; its handedness = sign of the loop gain (+ reinforcing, - restoring) and |gain| (> 1 runaway, < 1 damped).
 - Node summary: out-reach (units and lights reached), total drive (sum |gain| to lights), net twist (share of reversed paths), loops.
 Teeth added: chain x -> y = x^2 -> z = y^-3 gives gain -6 with winding 1; a two-unit loop with gains 2 and -0.25 gives a restoring loop of |gain| 0.5.
 LENS only: twist patterns describe the wiring; they are not evidence of physics.

D2 (found in teething AFTER the first full run's output was seen; disclosed as post-hoc): categorical / on-off dials are not quantities. Excluded from S1, S2, S5:
 fermion_model and every dial whose DIALS note says '1 = on', 'mode', or whose name ends in _model (11 dials). The first run's fermion_model want (x0.9) and its
 S5 '9/10' hit are void.
D3 (after the first run showed S6 reaches only 10 nodes: most links on this board run through the field's string threads, not unit outputs): S6 is extended, fixed now:
 - Centre gears: elasticity of every string-derived dial w.r.t. each master W0, g_s, p (field.wire at x(1 +- 1e-3); no board spin).
 - Shared access points: stations A and B are neighbours through input i if both read i; co-rotating if the dominant elasticity of A's outputs to i has the same sign
   as B's, counter-rotating otherwise.
 - Centre chain: gain master -> string dial i -> A's outputs = product of the two elasticities.
 - Node ring summary: shared access points, neighbours, counter-rotating share, strongest centre gear (master, gain).
