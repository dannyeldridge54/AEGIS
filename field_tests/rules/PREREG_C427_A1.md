# PREREG C427 A1 - the flat direction left at quartic order (written 2 Dec 2026 21:40 CST)
Disclosure: one exploratory run at the N = 85 vacuum (orders 18 and 24, max order 6) was seen before this lock: no 5th-order products
are allowed by the character rules; 90 sixth-order products; at the quartic triple-root direction u, |grad Q4| ~ 5e-12 and |grad Q6| ~ 1e-10
(relative to the largest quadratic mass).
Method: higher_order_test(max_order = 6) at series orders 18 and 24; u = mean of the three clustered quartic roots; grad Q_k(u), k = 4, 5, 6.
Verdict rule: if grad Q_k(u) / s_max > 1e-6 at both orders for some k <= 6 -> PASS (stabilised at order k by the superpotential).
Otherwise u is F-flat in W through order 6 -> its mass comes from supersymmetry breaking: before uplift m^2 = -2 m_3/2^2 (SUSY AdS, Breitenlohner-
Freedman safe), after an e^K-scaling uplift to Minkowski m^2 ~ +m_3/2^2 (order of magnitude; labelled ESTIMATE). Status ESTIMATE with
m_flat ~ m_3/2 of the solved vacuum, compared with the BBN (30 TeV) and fifth-force bounds.
