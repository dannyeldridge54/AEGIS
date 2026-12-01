# PREREG C302: growth from the 0-1-2 centre in threefold steps (Danny 12:21–12:22; locked 2026-12-01, before running)

## Part A (exact math; a fact check, not scored)
- **Setup:** the C³/Z₃ quiver has nodes 0, 1, 2 and three arrows i → i+1 for each node (nine in all). The gauge-invariant superpotential terms are the closed loops 0 → 1 → 2 → 0.
- **Check:** enumerate every cubic term, keep those whose node charges add to 0 mod 3 and close a loop, and count them. Expect ε_ijk X^i Y^j Z^k: 27 index choices, 6 nonzero antisymmetric terms, one invariant.

## Part B (scored)
**Question:** do the model's derived energy stages sit on threefold steps from the centre?

**Stages:** only the scales that are not Vol powers by construction (M_s, M_KK, m_3/2 and μ_ν are excluded, because they are thirds and halves of Vol by formula):

| Stage | Value |
|---|---|
| H_inf | 1.07e12 GeV |
| M_S | 1.64e10 GeV |
| m_vol | 6.96e10 GeV |
| T_rh | 5.08e7 GeV |
| T_d, moduli | 2.30e7 GeV |
| dark proton | 5.28e3 GeV |
| dark recombination T | 8.4e-4 GeV |
| axion mass | 2.86e-18 GeV |

**Rule:**
- **Exponent:** p = ln(M_P/E)/ln Vol.
- **Hit:** |p − round(3p)/3| · ln Vol ≤ 0.15.
- **Null:** 20,000 random sets of 8, log-uniform over the same energy range.
- **PASS** if at least 5 of 8 hit and p < 0.01.

**Prediction (written before running):** MISS. C290 and C195 found no fixed lattice beyond the scales that are Vol powers by construction.
