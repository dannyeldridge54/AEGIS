# DEVIATIONS — PREREG D2421 (written 29 Nov 2026 before the rerun)
D1. The run crashed at load, before computing anything: my split of two_object_handover.py on the text "out={" also matched inside that file's own
line 5 (split("out={}")), leaving an unterminated string. No number was produced or seen. Fix, loading only: split on "\nout={'path'" (the start of
the file's main section). Model, case, step sizes and verdict unchanged.
