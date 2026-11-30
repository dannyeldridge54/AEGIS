# Deviations to PREREG_C161_KNOBS
## D1 (2026-11-30, found when the gate count dropped 92 -> 87 / 79 -> 76 after C162)
C161 said the derived gate treats role 'knob' like an assumption. Knobs are OFF in the counted field, so a knob that CAN move a lens is not an input of that lens's counted light;
treating it as one wrongly reopened gates. Now: a knob taints a light only when it is turned on (never in the counted field). Unchanged: knob-lit lights are never counted.
