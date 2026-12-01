# PREREG C188 — the field through each sense (Danny: sight, hearing - music, whammy bar, distortion - and taste - cooking, alchemy, stability; locked 2026-11-30)

Three lenses. All of them are reports. Only the GW item is a new prediction, and it is fixed here before computing.

SIGHT (light, colour): the C187 colour scale of the axion glow (as locked).

HEARING (music):
- Pitch: the sound ruler (U50). Whammy-bar bend: the ruler drift (U58/U59). Both are reported from the engine as they stand.
- Distortion (the field rings when a layer flips): the dark side's quarks are heavy (masses scale with r), so dark confinement at Lambda_D is close to pure SU(3) Yang-Mills. That transition is first order.
- Gravitational-wave ringing, sound-wave source (Caprini et al. 2016/2020 LISA CosWG form):
  - f_peak = 1.9e-5 Hz (1/v_w) (beta/H) (T/100 GeV) (g*/100)^(1/6)
  - Omega h^2 = 2.65e-6 (H/beta) (kappa alpha/(1+alpha))^2 (100/g*)^(1/3) v_w
- Inputs:
  - T = Lambda_D (breaks.py)
  - v_w = 1
  - beta/H = 1e4 (pure-YM lattice range 1e4-1e5)
  - alpha = alpha_D x F, with alpha_D = 0.3 (pure-SU(3) latent heat) and F = dark share of the total energy = branching x (g_D/g_V) at the knob_branch container's upper edge 0.0067
  - kappa = alpha/(0.73 + 0.083 sqrt(alpha) + alpha)
- Reported: f_peak and Omega h^2, compared with the band and sensitivity of PTA (nHz, ~1e-9), LISA (mHz, ~1e-12), DECIGO/BBO (0.1 Hz, ~1e-16). It is an order-of-magnitude estimate, labelled as such.

TASTE (cooking, alchemy, stability): every container is an ingredient.
- Its window width relative to its centre is its tolerance: log-width for dials that span decades, linear otherwise.
- Ranked from most critical (narrowest - like baking soda) to most forgiving (widest - salt to taste).
- Pinned windows (zero width) and empty ones are listed as the recipe's knife edges.

Positive control:
- The GW formula at the paper's benchmark (T = 100 GeV, beta/H = 100, alpha = 0.1, v_w = 1, g* = 100) gives f = 1.9e-3 Hz.
- The taste ranking reproduces the container file's open/pinned/empty counts.
