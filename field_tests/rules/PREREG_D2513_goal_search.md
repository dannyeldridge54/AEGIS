# PREREG D2513 — goal-locked search: one equation with every engine goal met, run until found or proven unreachable (locked before running)
Danny 07:14-07:15: "load up the engine with everything on the UFE checklist ... make goal parameters on a new equation that will lock to where everything is met and just run it until you find it."
ENGINE: tools/rings/hex.py (six nodes on one bus, settled each evaluation) with its data scoreboard (bloom terms: alpha_s, n_s, r, running, dNeff, wino, gluino, proton, alpha_drift, sum_mnu,
theta12, delta_CP, m_bb) plus the nuclear node's local pulls (Y_p, D/H).
GOALS (fixed here; "everything met"): every gauss term |pull| <= 2; every upper/lower bound satisfied; wino inside its band; nuclear |pull_Yp| <= 2 and |pull_DH| <= 2.
KNOBS (the "new equation" = v4/v5 + these, each one costs a fitted parameter, counted): C (tilt, [1e-8, 1e-5] log), T_R ([1e8, 4e9] GeV log), s_m32 ([0.3, 3] log) — the engine's own —
plus ONE new knob Delta3 = the gauge threshold in 1/alpha_s units (checklist C18's single number), alpha_s = 1/(1/0.11446 - Delta3), Delta3 in [-1, 1].
METHOD: scipy differential_evolution maximising the engine's target (lnL - (k/2) ln N) PLUS a goal penalty (-100 per unmet goal), seed 2026, popsize 15, up to 200 generations; stop at the first
generation whose best point meets all goals (callback). Then report: that point, which goals each knob was needed for (switch each fitted knob back to its adopted value one at a time and
recount unmet goals), and if no point meets everything, the goals that stay unmet in the best point (= the structural misses).
Labels: every knob value found is FITTED; nothing found here is a prediction. Disclosed expectation: alpha_s needs Delta3 ~ +0.26 (record: threshold Btilde = -3.54, C18);
D/H's -2.07 pull is driven by ombh2 / dNeff, not by these knobs, and may stay unmet.
One run. Script tools/rings/goal_search_d2513.py.
