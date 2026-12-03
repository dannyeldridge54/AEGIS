# PREREG C446 NODEWEB - every node a fold point with rings 1-9 around it, two-way message passing (written 3 Dec 2026 ~22:40Z CT 15:55, before code or run)
Danny 15:49 CT: wire the fold ability into every node; outer nodes get the same polar quantification and folding; rings scaling out 1..9 along the fold axis; both directions; a web.
W1 WEB: nodes = live-board units. Edges: producer -> consumer (an output wired into an input) and shared-input (two units read the same input). Rings of node n: BFS shells 1..9 (undirected).
W2 CONSTRAINTS (every light, IN or failing): for each numeric input of its unit, the IN window of that input with all others at lead (C437 window method, grid x10^+-3, zero-grid C444).
   IN lights at the lead give HARD windows (must keep); failing lights give WANTED windows. A light with no window on an input imposes nothing on it.
W3 MESSAGES, both directions, synchronous rounds, max 9 (one ring per round):
   inward/backward: a window on an input that some unit PRODUCES is pushed back through the producer: scan each of the producer's numeric inputs (others at lead) and keep the values whose
   output lands inside the window -> a window on that upstream input (message to the producer's own inputs).
   outward/forward: a window on an input is pushed forward to every consumer of that input: the consumer's lights at the window ends (IN/broken) are recorded (what the demand does to that ring).
   A variable's state = intersection of all HARD windows and, separately, of all WANTED windows arriving at it. Stop when no state changes.
W4 POLAR QUANTIFICATION per variable and per node: pole IN = the wanted window, pole OUT = the hard window. Consistent if they overlap; else TENSION = the log10 gap (decades) between them,
   with the demanding lights listed. Per node: rings 1-9 (unit lists), the variables it reads with their tension, and the ring at which each tension first appears.
W5 FOLD at every node: each failing node gets the C445 cube fold on its ring-0+1 failing lights (focus = those lights), reported per node.
Outputs: cloud_runs/C446_nodeweb.json, NODE_WEB.md; engine nodeweb.py, `python wheel.py web` (all) / `python wheel.py web U87` (one node); appended to `foldall full`.
TEETH: T1 ring shells are disjoint and ring 1 = direct neighbours; T2 a variable read only by IN lights has no tension; T3 backward push through a planted linear unit y = 2x recovers the x window = y window / 2.
Labels: windows and tensions are requirements; nothing derived.
