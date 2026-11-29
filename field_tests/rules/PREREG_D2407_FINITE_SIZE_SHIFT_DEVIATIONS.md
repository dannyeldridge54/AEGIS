# DEVIATIONS — PREREG D2407 (written 29 Nov 2026, before the rerun)
D1. Run 1 crashed on its first line (the script cut the helper file at the wrong place when loading its functions); no number was computed or seen. Fix: load the helper functions by cutting at the helper's own "out={}" line that starts a line. No change to quantities, grid, stencils or verdict words.
