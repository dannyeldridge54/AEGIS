# PREREG C144 RETRO — locks for the older lenses (RETROSPECTIVE: written 2026-11-30 AFTER these lenses were scored)
These lenses predate the lock-before-scoring rule of this branch. This file freezes their rules exactly as coded in live_board.py at commit 006418a+
(function bodies are the rules; thresholds as coded). Any later change to them is a deviation (PREREG_C144_RETRO_DEVIATIONS.md). Gate cards show 'retro'.
Units: U4, U19, U23, U24, U25, U26, U27, U28, U29, U31, U32, U36, U38, U45, U12h, U12t, U13, U13w, U13w0, U9w, U16, U20, U22, U6, U33, U34, U35, U30
# PREREG C144 LADDER — protocol decision (locked before applying it)
All data-pull lenses move to one ladder: IN |pull| <= 2, EDGE <= 3, OUT above (the board's older gl() used 1 / 2). Yes/no consistency checks are unaffected.
Applied by changing gl() once; counts are reported both ways (old ladder and uniform ladder) so the effect is visible.
