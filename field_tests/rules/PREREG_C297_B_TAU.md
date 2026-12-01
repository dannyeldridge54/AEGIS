# PREREG C297: b–τ unification at the Pati–Salam scale, against knob_btau (locked 2026-12-01, before running)

## Question
Pati–Salam puts b and τ in one multiplet, so y_b = y_τ at M_PS. If the running from M_PS down to M_Z gives the measured y_b/y_τ, then knob_btau (1.64) is derived, and a rail can replace it.

## Computation
- **Order:** one-loop, third generation only. A cross-check with two-loop gauge running is reported.
- **Inputs at M_Z** (data_registry, SM MS-bar, 2510.01312): y_t 0.967, y_b 0.0163, y_τ 0.0099378; α_s 0.118, α^-1 = 127.95, sin²θ_W = 0.2312 (GUT-normalised g1).
- **SM RGEs** from M_Z up to M_S = 1.643e10 GeV (the lead's sequestered soft scale).
- **Matching at M_S** with tan β = 1.098 (the lead's value): y_t → y_t/sin β, y_b and y_τ → y/cos β.
- **MSSM RGEs** from M_S up to M_PS = M_s = 1.989e15 GeV.
- **Statistic:** R = y_b/y_τ at M_PS.

## Verdict
- **IN** if |ln R| ≤ 0.10. This allowance covers threshold corrections at M_S and M_PS.
- **EDGE** if |ln R| ≤ 0.25.
- **OUT** otherwise.

## If IN
A rail `btau_unified` replaces knob_btau. Its prediction is the running of R = 1 down to M_Z, scored on U42:b_tau with the wheel's own weight. It goes through the census rule: the score is unchanged and Φ rises by no more than 1.

## Prediction (written before running)
**OUT, with R ≈ 0.7–0.8.** Near tan β ≈ 1, b–τ unification fails in the SM-like running, as is well known for low tan β without large threshold corrections.
