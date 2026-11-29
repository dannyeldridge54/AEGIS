# PREREG cm_install_gmpy2 (29 Nov 2026, Danny 10:47: "you have every permission to add it")
Locked before queueing. Installs the gmpy2 package (fast big-number arithmetic, the GMP library) for the Python CubeMind uses, into the user's own site-packages (pip install --user gmpy2,
no administrator rights), only if it is not already importable. Then imports it (outside isolated mode) and times one Lucas-Lehmer squaring step at p = 44497 to confirm it is the fast path.
Pass rules: importable == 1 after the job; lucas_lehmer_44497_prime == 1 (2^44497 - 1 proven prime with gmpy2, a few seconds).
