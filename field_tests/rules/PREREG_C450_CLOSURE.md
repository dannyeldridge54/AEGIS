# PREREG C450 CLOSURE - every gap closed as a stated requirement, in one ledger (written 3 Dec 2026 ~22:15Z CT 16:05, before code or run)
Danny 16:01 CT: run the UFE through it; close all the gaps.
Honest meaning of 'closed' here: every failing light of the lead gets exactly one closure route, labelled; nothing is called derived unless a derivation supplies it.
Inputs: the C447 requirement state (cloud_runs/C440_pairpress.json after the C447 chain), C449 node slots (joint-kept set), C443 accepted patches (patch_dark, CONDITIONAL-WITH-KNOB).
L1 compose: board with requirement-state moves + accepted patches + jointly kept slots; score once (fixed / broke / still failing). Clash fold-back as C449 S4 (drop slots first, then patches).
L2 ledger, one row per lead-failing light, first route that closes it in this order:
   MOVE (a requirement-state move closes it), SLOT (a node slot closes it: a factor in that node's formula), PATCH (a literature patch closes it, label carried),
   then for lights still failing: MECHANISM (a discrete switch turns it IN: C437), DATA-TENSION (pull light no move touches: C441 TENSION), NEW-PHYSICS (none of the above: a ticket naming the
   missing input from C442's ingredient table and the C443 literature verdict).
L3 every MOVE / SLOT / PATCH row carries its label (REQUIREMENT / KNOB / CONDITIONAL) and its derivation ticket; the ledger counts each route.
L4 the closure board must keep every lead-IN light IN (checked) and goldens must PASS on the lead (unchanged).
Engine: closure.py, `python wheel.py closure` (last stage of foldall full). Outputs: cloud_runs/C450_closure.json, CLOSURE.md.
