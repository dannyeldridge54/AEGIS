# PREREG C447 DOMAINS - the fold engine takes any physics or other domain (written 3 Dec 2026 ~22:55Z CT 16:00, before code or run)
Danny 15:51 CT: the whole engine must take any kind of physics and fold it in, and spread to chemistry, medical science, computer science.
D1 PACK interface (packbase.py): a domain pack declares UNITS [(name, inputs, outputs, fn)], each fn returning outputs incl. light_* in {0 IN, 1 EDGE, 2 OUT}; DIALS(key) -> dict of
   input values for a master key (2-tuple); ROLES {input: DATA | DIAL | KNOB | GEOMETRY}; EPOCHS {unit: scale}; SECTORS {unit: name} (optional); LEAD (key); VACUA [keys]; DATA sources.
   The pack is built on the same wheel_engine Board as the UFE live board, so every fold stage runs on it unchanged.
D2 adapter: foldloop gains use(pack) (switch domain; caches cleared) and lights(ctx, dials); every stage calls FL.lights / FL.ctx / FL.vacua instead of UFE-only calls.
   The UFE stays the default domain and must reproduce its results exactly (goldens PASS; C437 teeth T1-T3; C439 teeth T1-T2; C443 teeth T1-T3).
D3 demo packs (textbook formulas, data labelled ILLUSTRATIVE, not real measurements, not medical advice), each with ONE planted failing light whose fix is known in advance:
   chem_arrhenius (rate k = A exp(-Ea/RT) vs a target rate; van 't Hoff K(T)) - planted: Ea 20% too high -> fold must ask Ea down by ~x0.8 at T fixed;
   med_pk (one-compartment PK: C(t) = D/V exp(-CL t/V), Cmax and trough inside an illustrative window) - planted: clearance 3x too high -> fold must ask CL down;
   cs_queue (M/M/1: utilisation rho = lambda/mu, mean latency 1/(mu - lambda) vs an SLA) - planted: service rate too low -> fold must ask mu up.
D4 TEETH: each pack: foldloop on the planted light returns a window containing the known fix (factor within the window), and foldall's requirement state turns it IN without breaking
   a lead-IN light. UFE regression: goldens PASS and foldloop teeth unchanged after the adapter.
Engine: `python wheel.py domain <pack> <stage>` (stage in foldloop, foldall, pairpress, simplifold, cubefold). Outputs: cloud_runs/C447_<pack>_<stage>.json, DOMAINS.md.
