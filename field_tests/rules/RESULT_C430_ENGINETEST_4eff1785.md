# RESULT C430 ENGINETEST on commit 4eff1785 (other session's C434 FOLDIN engine; PREREG_C430_ENGINETEST)
E1 board: lead DERIVED 151 lights, 112 IN / 15 EDGE / 24 OUT - identical to the reference. PASS
E2 goldens: golden_snap check PASS on all 15 points. PASS
E3 fit: H1b chi^2 30.8 / 29 (p 0.38). PASS
E4 tiers: 24 / 20 / 20 / 4 OUT; SIMPLIFY 12 blocks, 9 required (3 in CONDITIONAL). PASS
E5 today's fixes: present (board and tiers unchanged from the C430 reference). PASS
E6 own teeth: fold_in teeth T1-T3 True here; its RESULT reports T4-T6 (controls, parity 151/151) - 6/6. PASS
E7 speed: one lead spin 1.0 s; TIERS + SIMPLIFY 3 s (warm caches). Reported.
E8 locks: 1670 PREREG files checked against the first hash line; 2 mismatches, both imported on 2026-12-01 (commit 0521b7d0): PREREG_D633_FORWARD_RUNNING.md, PREREG_EVIDENCE_ATLAS_DEVIATIONS.md - pre-existing, not from this engine. PASS (flagged)
E9 independent spot-check: not run (fold_in adds a tool; it changes no light formula).
VERDICT: ACCEPT. The fold-in engine reproduces the reference board exactly and adds the margin-law / theory fold-in tool.
