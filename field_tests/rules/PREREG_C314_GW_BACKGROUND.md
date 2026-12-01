# PREREG C314: the returning waves, the model's own gravitational-wave background (Danny 13:28–13:32)
Locked 2026-12-01, before computing.

**Idea (Danny).** The first burst sends waves outwards, and they come back. Gravitational waves stretched outside the horizon during inflation re-enter it later, and the spectrum we see today records every era they passed through.

**Sources** (gw.py). Every source is a switch, and every input is read from the lead's board.

1. **Inflation tensors** that re-enter the horizon:
   - Ω_GW h² = (Ω_r h²/24) · r · A_s · (g* factor 0.39), with r = 1.83e-5 and A_s = 2.1e-9;
   - an early matter era lasts until the volume field decays at T_d = 2.3e7 GeV, which suppresses the spectrum as (f_d/f)² above f_d = 2.6e-8 Hz · (T_d/GeV) · (g*/100)^(1/6).
2. **Cosmic strings:** off by physics. Pati–Salam breaks before inflation (M_PS/H_inf = 1863, never restored), so the string network is inflated away. With the switch on, the plateau is 8.04 Ω_r √(Gμ/50) at the board's Gμ = 6.7e-7, which shows what would happen if strings had formed.
3. **Reheating and oscillon burst** (order-of-magnitude estimate, labelled so): it peaks near f ≈ 4e10 Hz · (k/ρ_e^(1/4)) with k ≈ 10 H_inf.
4. **The dark confinement snap** (order-of-magnitude estimate): a first-order dark SU(3) transition at T_D ≈ LamD_ratio × 0.33 GeV, visible temperature T_D/ξ_D, β/H = 1e4, and α ≈ 0.3 ξ⁴. Sound-wave and collision formulas from Caprini et al. 2016/2020.
5. **Echo:** a reflected copy of sources 1–4 with amplitude factor e. Default e = 0. This is the slot for a returning wave from a future boundary.

**Data.**
- NANOGrav 15-year: A = 2.4e-15 at 1/yr, so Ω_GW h² ≈ 3.6e-9 at 3.2e-8 Hz.
- LIGO/Virgo/KAGRA O3: Ω_GW < 5.8e-9 for a flat spectrum at 25 Hz.
- Reach, not data: LISA about 1e-13 at 3 mHz, BBO/DECIGO about 1e-17 at 0.1 Hz.

**Teeth.**
- The NANOGrav A → Ω conversion must give 2e-9 to 6e-9.
- With r = 0.1, the inflation plateau must sit at 1e-16 to 1e-15.
- At Gμ = 1e-10, the string plateau must sit at 1e-10 to 1e-9.

**Pass.** With the default switches, the model's total must stay below the LVK O3 bound and below the NANOGrav signal at every frequency (the NANOGrav signal is then astrophysical, consistent with the board). Report the predicted spectrum and the earliest detector that could see any part of it.

**Prediction.** PASS, and nothing detectable by any planned detector. The strings switch, if turned on, would be excluded by NANOGrav and LVK.
