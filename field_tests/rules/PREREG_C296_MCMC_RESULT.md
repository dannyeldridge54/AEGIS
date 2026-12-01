# C296 result: real error bars for the lead (emcee, run 12:17–12:28 on the pre-C306 record)
**Run.** 6 centre dials, 16 walkers, 300 steps; 3200 samples after burn-in. Acceptance 0.28, autocorrelation time τ ≈ 20 steps. The chains are 15τ long (short), so the intervals are indicative.

**Dials (16th / 50th / 84th percentiles; record value):**

| Dial | 16% | 50% | 84% | Record |
|---|---|---|---|---|
| W0 | 9.02 | 10.03 | 10.75 | 10.00 |
| g_s | 0.1195 | 0.1200 | 0.1210 | 0.121 |
| p | 0.711 | 0.732 | 0.763 | 0.735 |
| dark_mismatch | 2.8e-5 | 6.5e-5 | 1.51e-4 | 7.53e-5 |
| thread_amp | 2.07e-4 | 3.18e-4 | 4.07e-4 | 3.07e-4 |
| mp_scale | 0.994 | 1.011 | 1.044 | 1.025 |

**Derived quantities (68% bands):**
- Vol 41,700–46,800 (the record, 41,491, sits just below the band: the best fit is at the low edge of a skewed marginal);
- m3/2 3.5–4.1e13 GeV;
- M_s 1.87–1.98e15 GeV;
- n_s 0.97618–0.97621;
- r 1.826–1.829e-5;
- T_rh 5.076–5.083e7 GeV;
- Σm_ν 0.055–0.062 eV;
- m_h 125.13 GeV.

**Bearing on C306.** 3/Vol = 7.23e-5 lies inside the dark_mismatch 68% band, close to its median of 6.5e-5. The condition set in C306 holds.

**Next.** A rerun on the post-C306 record (5 dials) starts automatically; the background jobs restart whenever the record's key changes.
