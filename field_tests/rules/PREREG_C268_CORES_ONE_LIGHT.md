# PREREG C268: dwarf cores and clusters are scored once, with the full dark-matter mixture (locked 2026-12-01 07:45 CT)

## Finding
At one-host's fitted dials, U57 shows:
- ionised fraction X = 0.937;
- neutral-atom σ/m: 0.0009 cm²/g in dwarfs (30 km/s), 0 in clusters (1000 km/s);
- full mixture, (1 − X)² σ_atom + X² σ_Yukawa: 1081 cm²/g in dwarfs, 0.0011 in clusters.

The light_cores and light_cluster lights use the **neutral-only** σ/m, while light_cores_ions uses the full mixture. That scores one observable, the dwarf cores, twice: once with a model that ignores 94% of the matter. The two lights pull against each other, and no fit can satisfy both.

## Rule (locked)
- **When ions are modelled** (dD_h ≠ 0, which is every field candidate):
  - light_cores = the full-mixture test (0.5 ≤ s30 ≤ 10 IN; 0.2 to 30 EDGE; else OUT);
  - light_cluster = the full-mixture test on s1k (< 0.5 IN; < 1 EDGE; else OUT);
  - light_cores_ions is withdrawn as a separate light, since it is now the same light;
  - the neutral-only values stay reported (sidm_dwarf, sidm_cluster) but are not scored.
- **When dD_h = 0**, the lights stay as they are now.
- **Unchanged.** The cross sections, the ionisation table, the plasma light and the thresholds.

## Predictions (before computing)
- **P1.** At the fitted dials, nothing improves by itself: s30 = 1081 means light_cores stays OUT. Not-IN drops by one, because there is now one light instead of two.
- **P2.** After a refit, the mixture can reach 0.5 ≤ s30 ≤ 10 with s1k < 0.5. The required ×1/100–1/2000 cut in the dwarf value comes from the transport scaling σ ∝ α_D²/(m_pD³ v⁴), with v⁴ keeping the cluster value tiny.
  - Predicted: U57 cores goes IN or EDGE on at least one of the one-host candidates.
  - If not, C268 is reported as not closing G65.
