# PREREG cm_helix (29 Nov 2026, Danny 10:33-10:35: a double-helix Mersenne engine scaling upward, no stop time; reset to the furthest link; strands take turns; CubeMind at the helm)
Locked before queueing. The research job (run.py) launches helix.py as a detached, below-normal-priority process and returns at once (so the inbox is not blocked); CubeMind's runner is the
helm that starts it. helix.py never ends by itself.
Strands: A = prime exponents p = 1 (mod 4), B = p = 3 (mod 4), from p = 140,001 upward; they take turns: A tests its next batch, then B its next, back and forth.
Each exponent: wheel trial factoring (start W = 60060, rings 17..61) then ring-fold Lucas-Lehmer; every factor tagged by its string type (q = 1 mod 3 splits at rho; q = 1 mod 4 splits at i);
every Mersenne prime gets its rho string (verified) and hash sha256("rho|m|n")[:12]; every exponent's record gets hash sha256("mersenne|p")[:12] -> helix_index.jsonl.
Reset: state.json holds each strand's furthest tested p; any restart resumes from there (no exponent is skipped or repeated).
Evolving: every 25 turns the factor layer tries folding its next ring prime into the wheel for one batch; the fold is kept only if mean trial time per exponent falls (results cannot change:
the wheel only skips non-candidates). Wheel capped at W <= 2e7.
Pass rule for the launch job: started == 1 and state.json written. (The helix itself has no end; its results are read from helix_index.jsonl and state.json; any Mersenne prime it finds
above p = 140,001 must be in the known list 216091, 756839, 859433, ... or it is a candidate that needs an independent second test before any claim.)
