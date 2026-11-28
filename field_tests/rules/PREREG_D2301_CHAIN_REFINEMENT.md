# PREREG D2301 — K9: does the layer ratio q survive refinement of Danny's 8-site chain? (locked 28 Nov 2026 before running)
Model exactly as benchmark_model.py: flat interval, finite-volume operator H = B^T diag(1/a_j) B + diag(cell_j m5^2), K = diag(cell_j), free ends, m5 = 0.2,
a_j = q^j, q = 1.6, 7 intervals, L = sum a_j = 43.072576.
Refinement: split every interval into 2 equal halves, repeatedly: levels 0,1,2,3,4 -> 7, 14, 28, 56, 112 intervals (8, 15, 29, 57, 113 sites). Same L, same m5.
Continuum target (flat interval, Neumann ends): m_n = sqrt(m5^2 + (n pi / L)^2), n = 0..4.
PASS ("q is a ruler, not physics, in the present coding") if for n = 1..4 the relative error |m_n(level) - m_n(cont)|/m_n(cont) decreases from level 0 to level 4
and is < 2% at level 4. FAIL otherwise (then q has a physical effect that survives refinement and the note says so). Report the level-0 errors too.
One run; fixes only via DEVIATIONS. Added to tools/bridge/bridge.py as check K9 linked to rows 17, 59.
