# CubeMind plan v2 — the 28 Nov ideas fitted onto what is already built (28 Nov 2026)

**What this is.** A continuation of `CUBEMIND_BLUEPRINT.md` and `FIVE_RING_ENGINE_DESIGN.md` (both 25 Nov). Those stay in force. This file adds
Danny's 28 Nov ideas — a physics core at the centre, one engine per field with its own catalogue, the laptop fit, phone control, the engineering
fields, and the engineering-and-documents version — and puts them in build order. Nothing here has been run on Danny's machine. Nothing is to be
downloaded until Danny says so.

Labels: BUILT = exists and tested in the repo · SPEC = written, not built · NEW = added today · UNMEASURED = depends on the machine.

---

## 1. Where things stand (short)

| Piece | State |
|---|---|
| Node 1 (ring R1, anchor rho), ledger with fingerprints, neural web with the seven scales, status page | BUILT, installed on the PC |
| Tool hub with regulator (GPU / RAM / CPU shares) | SPEC |
| Outer miners (arXiv, Semantic Scholar, OpenAlex, GitHub) | SPEC (Node 1 has plain GitHub search) |
| Knowledge pack (every D-note, lock and result in one searchable file with its status label) | SPEC |
| Remote guard (tailnet-only, device token, refuses public addresses) | BUILT as pure logic, 6 tests; not wired to a live page |
| Learning ladder (nuclear → reactors → fields → circuits → logic → CPU), 13 tracks | BUILT; last grade C+ (23 Nov) |
| First real run of the field engine on local models | never done — every speed and accuracy figure is UNMEASURED |

The honest headline: the design is far ahead of the measurements. The first job is still a real run.

## 2. The shape, with today's ideas placed

```
                         phone (status · ask · approve)            <- over the private tailnet only
                                   |
   FIELD ENGINES (one per field, each with its own catalogue and saved parameters)
     nuclear · energy transfer · circuits · materials · quantum computing · quantum chemistry (medicine)
                                   |   through named quantities only
   RINGS R1–R5 (the unified-field work: SERAPIS-E, Weave, late thread, matter, bridges and limits)
                                   |
   CENTRE = PHYSICS / MATHS CORE:  tools (formulas with testers) · records (every result with its label) · ledger · planner
```

- **Centre (NEW wording, same machine).** The centre is the physics and mathematics core. It holds the field three ways, in this order of
  trust: as tools (a formula with an independent tester), as records (the text with its label), as lessons (weakest). The labels include FAIL:
  today's record has several (for example the container tests D2396–D2399), and the core must carry them as they are, so no engine builds on a
  step that did not pass.
- **Field engines (NEW).** Each field outside the core is one engine. An engine is a folder with four things:
  1. a **catalogue** — one table: quantity, value, unit, uncertainty, source, date, status, fingerprint;
  2. **saved parameters** — the settings its tools were checked with;
  3. **tools** — each with a second, independent method as tester;
  4. a **baseline** — a locked list of known values the engine must reproduce.
- **"Nothing counts until it is catalogued" (Danny's rule, made testable).** An engine is CLOSED until its baseline passes. While closed, agents
  may read and catalogue but no result from it is used anywhere else. It opens when every baseline value is reproduced within its stated
  tolerance, twice in a row. A new result enters the catalogue only with a source or a passing tester.
- **Fields reach each other only through named quantities.** A fusion rate needs no unified-field input, so the nuclear engine stands alone and
  is never fed untested theory. The same rule keeps the materials and circuit engines honest.

## 3. The field engines: order, baseline, candidate tools

Order is by what already exists and what later fields need. Tool names are candidates from the public scientific Python stack; licences, sizes
and Windows support are to be checked in the research step **before** any download (section 7, step 3).

| # | Engine | Starts from | First baseline (examples of known values to reproduce) | Candidate free tools and catalogues (to verify) |
|---|---|---|---|---|
| 1 | Physics core | the repo's own tools | E_2(rho), E_{3/2}(rho), plateau coefficient 7.2983, Koide ratio | mpmath, sympy, scipy (already in the blueprint) |
| 2 | Nuclear | the learning ladder, NUBASE2020, OPEN-ADAS (on the PC) | binding energies, half-lives, D–T reactivity at a set temperature | existing reactor chain |
| 3 | Energy transfer | new | steam-table points, a heat-exchanger worked example, Carnot limits | CoolProp (fluid properties), Cantera (combustion, kinetics) |
| 4 | Circuits and wiring | ladder tracks | Ohm/Kirchhoff worked cases, RC and RLC responses, a transistor bias point | ngspice with a Python wrapper, KiCad for drawings |
| 5 | Materials | new | lattice constants, densities, elastic constants of common metals; one phase-diagram point | pymatgen, ASE, the Materials Project database (free account; Danny creates the key himself) |
| 6 | Quantum computing | new | Bell state, Grover on 2–3 qubits, a small error-correction code — all on a simulator | Qiskit or PennyLane (simulators only) |
| 7 | Quantum chemistry (medicine) | new | hydrogen and water ground-state energies, a small molecule's geometry | PySCF, RDKit, PubChem (catalogue) |

**Danny's three material ideas** (a grown-crystal processor from cheap materials; better layered or folded alloys and new polymers; a "material
forge" using electromagnetic fields, sound and pressure) enter as **postulates in engine 5**, each with a kill-test written first. What I can say
now, plainly: chip-grade crystals need purity and defect control that is the expensive part, not the raw material, so the first question for
that postulate is what performance a much less pure crystal can still reach. Layered and folded metals are an old, real technique with measured
gains, so that one has literature to catalogue first. The forge idea needs a specific material and a specific measurable claim before it can be
tested. None of these is ruled out; none has a number yet.

## 4. The staged swarm ("hive"), with programs between the stages

Danny's aim: carry an idea from learning to ready-to-use engineering while keeping the model workload on the computer low. So every stage hands
the next a **file with a fixed layout**, checked by plain code, and a model is loaded only where judgement is needed.

| Stage | Does | Who does the work | Hands on |
|---|---|---|---|
| 1 Learn | read, catalogue, build the baseline | miners (code) + small model to frame | catalogue rows |
| 2 Propose | one postulate with its kill-test, locked | model (lens) | lock record |
| 3 Calculate | fitter and independent tester | code only | result with verdict |
| 4 Challenge | argue it is wrong | model (referee) | NULL or FINDING |
| 5 Design | turn a passing result into a design: schematic, part list, drawing | code tools driven by a coder model | design files |
| 6 Simulate | run the design in the field's simulator against its requirement | code only | pass/fail with numbers |
| 7 Document | design report with every number traced to its record | model drafts, code checks the numbers | report draft |
| 8 Lab plan | bill of materials, safety notes, suppliers, cost | model drafts from catalogues | plan draft |

Stages 3 and 6 use no model at all. One model is loaded at a time; jobs for the same model are grouped (already the hub's rule).

## 5. The second version: engineering and documents ("CubeMind-E")

Same centre, same ledger, different outer rings: **Design · Simulate · Document · Lab**. It takes over at stage 5 above. Parked until the core
program below is running on Danny's machine. (Funding and grant work removed from the plan at Danny's instruction, 28 Nov.)

## 6. Fitting the machine, and the phone

**Measure first.** The notes record 64 GB of system memory and an NVIDIA card, but not the card's memory, and they call the machine both "PC"
and "laptop". The whole fit depends on that one number, so step 1 below is a read-only probe (card model and memory, cores, free disk, the
models already pulled).

**How the fit follows from the card's memory** (public guide, updated 11 Nov 2026; figures are that guide's, not measured here):
| Card memory | Coder | Agent / tools | Note |
|---|---|---|---|
| 8 GB | qwen2.5-coder:7b (4.7 GB) | granite4.2:3b (2.2 GB) | small models lose most at 4-bit; prefer the largest that fits whole |
| 12 GB | deepseek-coder-v2:16b (8.9 GB) | granite4.2:8b or qwen3.5:9b | |
| 16 GB | qwen2.5-coder:14b (9.0 GB) | gpt-oss:20b (14 GB) | |
| 24 GB | qwen3-coder:30b (19 GB) or qwen3.6:27b (17 GB) | devstral:24b (14 GB) | the blueprint's current trio fits only here |
- A model that does not fit whole on the card runs several times slower; `ollama ps` must show 100% GPU.
- The default context is only 4,096 tokens; raise it deliberately, and set the cache type to q8_0 to roughly halve its memory.
- The blueprint's trio (qwen3:14b, qwen3-coder:30b, gpt-oss:20b) is right only for a 24 GB card. On a smaller card the 30b coder is the wrong
  choice and the roles should drop one tier. This is the single most likely cause of slow runs so far — UNMEASURED until the probe.
- With 64 GB of system memory, everything that is read again (ledger, web, catalogues, result cache) can live in memory; that part of the
  blueprint stands.

**Phone.** Use the guard already built: the page is reachable only over Danny's private tailnet, with a per-device token he can revoke, and it
refuses to listen on a public address. Three screens: **Status** (what each node did, grades, questions), **Ask** (send a question or a new
equation), **Approve** (the queue of things waiting for his yes: installs, code going live, downloads). Nothing else is exposed.

**On acting without asking.** Danny wants CubeMind self-directing. The plan keeps that for everything inside its own folder: choosing work,
researching, computing, cataloguing, proposing, writing drafts. It keeps Danny's yes for four things only, because they reach outside: installing
software, running code found online, putting new code live, and anything that sends, buys or submits. The Approve screen makes those one tap.

## 7. Build order from here (each step has a gate)

| # | Step | Gate | Needs Danny |
|---|---|---|---|
| 1 | Hardware probe (read-only script: card, memory, cores, disk, pulled models) | a one-page fact sheet | his word to run it |
| 2 | First real run of Node 1 on the models that fit the card whole | speed, single-model accuracy, agreement rate recorded | his word to start |
| 3 | Research pass for engines 3–7: licences, sizes, Windows support, catalogue access; one page per engine | pages written; download list with sizes | none (no downloads) |
| 4 | Engine template (catalogue table, baseline file, open/closed gate) built on engine 1, the physics core | core baseline passes twice | none |
| 5 | Knowledge pack with status labels, FAILs included | a locked quiz beats the model-memory score (0.20 → target ≥ 0.75, the earlier look-up figure) | none |
| 6 | Hub and regulator | 20 jobs from 4 nodes, none starved, CPU under its ceiling | none |
| 7 | Engine 2 (nuclear) moved onto the template | baseline passes; engine opens | none |
| 8 | Phone page behind the guard | reachable from the phone on the tailnet, refused from outside | Tailscale sign-in is his |
| 9 | Engines 3–7, one at a time, each only after its download list is approved | each baseline passes | approve each download list |
| 10 | Stages 5–8 | one small design carried end to end (suggested: an RC filter from requirement to report) | review of the first report |

## 8. What is not settled
- The card's memory (step 1 settles it).
- Whether the neural web's seven scales help accuracy: no before/after measurement exists yet.
- Whether small local models can do stage 5 (driving design tools) reliably: unknown; the RC-filter trial in step 10 is the test.
- The name of the machine: Danny has not chosen one.

## 9. Improvements found online (28 Nov, evening) — each is a change to test, not a claim

| # | Finding (source) | Change to the plan | How we check it |
|---|---|---|---|
| 1 | Small multi-agent systems beat much larger single models on tool-heavy tasks; the gain comes mainly from the ORCHESTRATOR's reasoning; reasoning switched on in the sub-agents helps little and can hurt (ICLR 2026, abstract only — no numbers seen) | Give the centre planner the largest model that fits the card whole; node workers get smaller models with thinking off (the blueprint already sends `think: false`) | step 2: same 40 points, big-planner/small-workers against the current even split |
| 2 | For small models, interaction-heavy methods (debate, iterative verification between models) are hard to use; independent answers combined by a router work, and the samples can be cached so re-combining costs no model calls (NeurIPS 2026 workshop, abstract only) | Keep "no debate"; add a sample cache: every model answer is stored, and the selector can be re-run over stored answers for free | compare selectors offline on the cached answers from step 2 |
| 3 | A planner/executor pair with a SMALL curated tool set (30 tools) and a recover-from-failure loop was reliable enough that one of its designs was made and measured in a lab (TeLLAgent, Chemical Science 2026; uses large hosted models, so the result does not transfer to local models automatically) | Cap each node's visible tool list (start at 30 or fewer, the ones for its field); add one retry path that re-plans after a tool error instead of repeating the call | count tool-call failures before and after on the same task list |
| 4 | Local retrieval: keyword + vector search fused by rank (k = 60) with a small embedding model, plus the neighbouring chunk on each side of a hit. Off-the-shelf rerankers made results WORSE on technical text (0.3–3.1%) and added 0.5–2 seconds. On small collections vector-only sometimes beat the hybrid. "Invest in better embeddings over more complex scoring" (arXiv 2604.15484; small test sets, an LLM judge) | Knowledge pack: hybrid with rank fusion, neighbour expansion, NO reranker. Try two small embedders (the blueprint's nomic-embed-text and bge-small) and keep the one that wins on our own quiz. Later option: tune the embedder on our own notes | step 5's locked quiz, run once per configuration |
| 5 | Ollama and llama.cpp's own server are near parity in speed on one card; Ollama is simpler for one model at a time; the other gives per-model cache and context settings and visible slot state. Ollama now reports cached prompt tokens. Agent work is advised to have a large context (64K), but only if model + context + cache still fit the card (glukhov.org comparison, no speed numbers) | Stay on Ollama. Put a fixed block (rules + tool list) at the start of every prompt so the prompt cache is reused, and log the cached-token count to confirm it. Set context per role on purpose, never by default. Measure cold start and warm running separately | step 2 logs: cached tokens, tokens per second cold and warm, `ollama ps` showing 100% GPU |

**What did not turn up:** nothing that replaces the plan's main rule (code decides, models propose). Every source above points the same way: small
tool lists, independent answers, a strong planner, checks done by code.

**Limits of this pass.** Three of the five sources were read as abstracts or summaries only; none was tested here. The scientific-tool list in
section 3 still needs its own research pass (step 3).

## 10. Second search pass (28 Nov, evening) — memory, skills, circuits, materials, phone

| # | Finding (source) | Change to the plan | How we check it |
|---|---|---|---|
| 6 | **Circuits, on local models.** A three-part loop — write the circuit as code, run it in the SPICE simulator, turn each failure into a short rule kept in memory — raised first-try success for LOCAL Qwen3 models: 8B from 23% to 72%, 14B from 35% to 77% (4B: 28% to 62%). A rule is kept only if it fixes a repeated failure or a constraint broken more than once, and does not depend on particular part values (AnalogAgent, arXiv 2603.23910; code said to be released, licence not stated) | This is the pattern for engine 4 and for stage 6: simulator in the loop, failures become rules, rules are admitted by that three-part test. It is the strongest evidence found today that a 14B-class local model can do real design work when the simulator, not the model, is the judge | the step-10 trial (RC filter, then a transistor stage): first-try pass rate with and without the rule memory |
| 7 | **Skills learned by the machine itself.** A skill counts only after it is frozen and a FRESH agent, seeing nothing but the package, reproduces the result. Built from nothing, a skill library degrades (44% against 75% when it starts from a human-written base); a weak writer-and-checker pair fills it with plausible wrong skills. Skills that survive end up as runnable programs that leave few decisions to the model. Even good packages gave different results run to run on 20 of 85 tasks, mostly from unseeded randomness (reSolve, arXiv 2608.28638; on an open 31B model the gain was smaller: 36% to 41%) | "Composite what it learns into useful code" gets a gate: a new tool or skill enters the hub only after a fresh run reproduces it from the frozen package. Start every engine from a hand-checked base, never from nothing. Seed every random number. Prefer skills that are programs over skills that are instructions | reproduction rate of new skills; share that pass twice |
| 8 | **Memory.** Keep every item with where it came from, an unchangeable time stamp and a pointer to the raw source; corrections are added, never overwritten; an answer may cite only what was actually opened, and must say "unknown" when it cannot. Keyword + meaning search together beat either alone (95.2% against 94.0% and 93.4%). Accuracy moved only 3.4 points across eight models while cost moved thirty-fold (Agent Zero Memory, arXiv 2608.29606; self-reported, not a controlled comparison) | The ledger already does the first two. ADD: citation-locked answers with "unknown" as a required outcome on the Ask path. The small spread across models supports spending on the memory design before a larger model | locked quiz: share of answers with a valid citation; share of wrong answers given instead of "unknown" |
| 9 | **Graph memory against plain vector memory.** In one small test (199 questions, one conversation) the graph memory was not measurably more accurate and used about five times the tokens to load (arXiv 2601.07978; weak evidence, memory steps ran on a hosted model) | The neural web stays, but as an index ON TOP of the plain record store, not instead of it; and section 8's open question gets a concrete test: same quiz with the web's links used and not used | that before/after run |
| 10 | **Materials.** Among 23 open machine-learned force models, the large ones are only 3–5 meV per atom more accurate than the light ones and orders of magnitude slower; the light ones run on modest hardware (arXiv 2607.07647, abstract; model names and licences not read yet) | Engine 5 starts with ONE light force model on the card plus the database look-up; no large model. Names, sizes and licences go into the step-3 research page | baseline: lattice constants and elastic constants of common metals against the catalogue |
| 11 | **Phone.** Turn on device approval; a rule that lets the phone reach only the PC and only the one port; HTTPS for the page; check the Host header (plain HTTP pages can be attacked through DNS rebinding); a host firewall on the port; two-step sign-in on the account; never the public "Funnel" option (Tailscale's own security guide) | Add to step 8's gate: Host-header check in the guard (the guard already refuses public addresses), approval and the one-port rule switched on by Danny in his own account | from the phone on the tailnet: works; from another device or with a wrong Host header: refused |

**What changes in the build order.** Step 10's small end-to-end design moves up beside step 6: finding 6 says the circuit loop is the place where a
local model has been shown to work, so it is the best early proof. Step 5 (knowledge pack) gains the "unknown" rule. Step 9's materials engine is
scoped down to one light model.

## 11. Third search pass (28 Nov, evening) — the new engines, tuning, and the crystal idea

| # | Finding (source) | Change to the plan | How we check it |
|---|---|---|---|
| 12 | **Materials: a specific light model.** On the public Matbench Discovery board the top score is 0.938 with a 99-million-parameter model; a 5.15-million-parameter model (DPA-4.1-Air-OAM) scores 0.918. The next small ones (0.4–3.5 million) drop to 0.75–0.79. Licences were not readable on the page | Engine 5's first candidate is that 5-million-parameter model — about twenty times smaller than the leader for two points of score. Licence and Windows install to be read from its repository before anything is fetched | baseline in section 3 |
| 13 | **An open agent that already drives simulation codes.** QUASAR (planner, operator, checker) runs Quantum ESPRESSO, MACE, LAMMPS, RASPA3 with ASE and pymatgen; code on GitHub. It says it can run with local models but reports NO local-model results. Two failure modes worth copying as tests: a solver can stop at its step limit and still print "Done"; and the model reached for the textbook method twice before the checker pushed it to the right one (arXiv 2602.00185) | Do not adopt it whole (untested on local models). Take two things: (a) every tester must read the solver's own convergence flag, never the word "done"; (b) the checker may send work back with a named reason, capped at two returns | a planted non-converged run must be caught |
| 14 | **Tuning against look-up, at the 4-billion-parameter size.** On a medical exam: plain model 46.4%, with look-up 47.3% (no real gain), tuned on the field 53.3%, tuned plus look-up 51.4%. The authors' own exception: look-up should matter when the answer sits word-for-word in the collection (arXiv 2604.23801; one exam, one model size, a ready-made tuned model) | Our own measurement (0.20 from model memory, 0.75 with look-up) is exactly that exception — questions about our own records — so look-up stays first for RECALL. But the earlier plan's line "tuning pays in speed, not knowledge" is too strong for REASONING in a field: a tuned small model is now a real option for each field engine, after the locked exam | the locked exam split in two: recall questions and reasoning questions, each scored with look-up and (later) with a tuned adapter |
| 15 | **Quantum computing engine: what fits.** A full simulation stores 2^n amplitudes: about 2^n × 8 bytes × 1.2. That is about 29 qubits on an 8 GB card, 30 on 16 GB, 31 on 24 GB (arithmetic from the article's formula, not its own figures); in 64 GB of ordinary memory about 32. Software: Qiskit Aer with its GPU option (AMD technical article, 2026) | Engine 6's baseline stays small on purpose (2–10 qubits); its stated ceiling is about 30 qubits, and anything larger is labelled "not possible on this machine" rather than attempted | Bell state and 3-qubit Grover against the exact answers |
| 16 | **Danny's crystal idea, first literature.** Single crystals of halide perovskites are grown from solution near room temperature, cheaply, by several methods. Transistors made from them reach mobilities of about 7–35 cm²/V·s at room temperature (about 250 only at 50 K). Open problems named by the review: ions moving inside the crystal (reduced, not removed), no wafer-scale integration yet, unknown lifetime under combined stress, tin and bismuth versions oxidise, contacts corrode (RSC Materials Advances review, 2026). For scale, ordinary silicon is around a thousand or more in the same units [from general knowledge, not from the review] | The postulate becomes concrete: "a solution-grown crystal that keeps a mobility of X for Y hours under bias". Today's best is one to two orders below silicon and unstable, so a consumer processor is not the first target; sensors, detectors and flexible parts are where this family already competes. The first catalogue rows for engine 5's postulate list are the review's table | none yet — this is a literature row, labelled as such |

**What changes.** Step 9's order inside the new engines: circuits first (finding 6), then materials with the one light model (12), then quantum
computing (small, exact baselines), then quantum chemistry, then energy transfer — unless Danny's next equation needs one of them sooner.
The Field Machine plan's "fine-tune: LATER, pays in speed" is replaced by "after the locked exam, test a tuned adapter on reasoning questions".

## 12. Fourth search pass (28 Nov, evening) — the forge idea, layered metals, the remaining engines

| # | Finding (source) | Change to the plan | How we check it |
|---|---|---|---|
| 17 | **Danny's "material forge" has a real cousin.** Sintering (pressing powder into a solid) under heat, pressure and an electric field TOGETHER is an active field: over 99% density; zirconia above 99.7% density and 1.8 GPa bending strength with oscillating pressure; up to 80% energy saved; parts made in tens of seconds; "cold" versions below 300 °C. Named needs: watching the process as it happens, machine-learned process control, modular equipment. Sound and magnetic fields were NOT in this source (press release of a 2026 review in the Journal of Advanced Ceramics; figures unverified, no limitations section) | The forge postulate gets its baseline from this literature: three fields are already combined; Danny's version adds sound and a shaped electromagnetic field. The testable question is what the fourth field adds for one named material. Catalogue rows: the release's figures, marked "press release" until the review itself is read | none yet — literature row |
| 18 | **Layered and folded metals.** The technique is established (repeated roll-bonding for layers; several routes for graded structures) and the open problems the reviews name are scalable manufacture and stable interfaces. The one 2026 review that came up is marked RETRACTED on its own page, so nothing is taken from it | Postulate stays; its first catalogue rows must come from other reviews (a 2020 Nature Reviews Materials article and a copper–niobium layered-composite paper came up and are unread). The retraction is the reason for a standing rule: every catalogue source is checked for a retraction notice before its numbers enter | the miner's source check flags a retracted paper |
| 19 | **Quantum chemistry engine, speed and accuracy on ordinary processors.** The fast tight-binding family (xTB) against full calculations: energy-gap error from about 0.09 eV to 1.5 eV depending on the molecule set and method; time per molecule from 15 seconds to about 27 minutes on 8 cores, against about 2.8 hours for the full calculation on larger molecules (arXiv 2505.09606; processors only, no graphics card needed) | Engine 7 uses the fast family for screening and a full calculation (PySCF) only for the few that pass — the same "cheap first, exact for the survivors" shape as the rest of the machine. Runs on the processor, so it does not compete with the language model for the card | hydrogen and water against exact reference energies; one gap against a published value |
| 20 | **Energy-transfer engine, first tool confirmed.** CoolProp 8.1.0 (released 23 Nov 2026): MIT licence, Windows installers, about 11 MB (the package index page) | First row of the step-3 research page is filled: licence fine, size small. Cantera and the heat-transfer libraries still to check | steam-table points |

**Standing after four passes.** Nothing found contradicts the design; the two corrections so far are the tuning line (finding 14) and the place of graph memory (finding 9).

## 13. Fifth search pass (28 Nov, evening) — sound in the forge, the "own encoding" idea, an exam for the physics core, the Windows program

| # | Finding (source) | Change to the plan | How we check it |
|---|---|---|---|
| 22 | **Sound IS used in the forge family.** Hot pressing with ultrasonic vibration added, on boron carbide (a hard-to-press ceramic): near-full density about 50 °C cooler and with a shorter hold; bending strength up 12–21% (about 669 MPa), toughness up 4–11%. The hard part was keeping the ultrasonic parts alive above 2000 °C (solved with water cooling). Why it works on this kind of ceramic is not yet established (press release of a 2025 paper in the Journal of Advanced Ceramics) | Danny's forge now has literature for each field in pairs: heat + pressure + electric (finding 17) and heat + pressure + sound (this one). What has not turned up is all of them together with a shaped magnetic field. That is the gap his postulate sits in; first test question: does adding sound to the electric-field method give more than either pair, for one material | literature rows; a kill-test to be written when a material is chosen |
| 23 | **"A different encoding instead of the usual one."** A model that reads raw bytes and LEARNS where to cut them into pieces, in nested stages (H-Net), beat a standard tokenised model at the same compute; a two-stage version matched a standard model twice its size; much more robust to noisy text; 3.6 times more data-efficient on DNA. Code and trained models are public (arXiv 2507.07955; sizes around a billion parameters and up; key efficiency numbers were past the part of the page I read) | Danny's idea of a nested, self-similar encoding has a working relative. Training one from nothing is beyond one graphics card, so this stays a LATER item — but it is the reference to read first, and a small one could be tried on our own notes once the rest runs | none yet |
| 24 | **An exam for the physics core.** SymPyBench: 15,045 university physics problems, each with code that computes the right answer and with reworded and re-numbered variants. Open models: a 7B model got 16% fully right and stayed right across variants on only 6% of problem groups; 70B-class models 54–62% right, 28–38% consistent (arXiv 2512.05954; non-commercial licence; download link not on the page) | Two things. (a) It measures exactly the weakness our rule guards against — models that get one wording right and the next wrong — so "consistency across variants" becomes a score on our own locked exam: every exam question gets three variants. (b) It sets expectations: a 14B-class local model alone will be right well under half the time on physics; the tools and look-up must carry the rest | our exam reports exact-match AND consistency, with and without tools |
| 25 | **The Windows program.** A common build: a small native window (Tauri) + a local Python service + the Python frozen into one program started alongside. Named traps: the default one-file build misses needed libraries; a busy port makes the service fail silently; if the service crashes the window stays up with nothing behind it; text-encoding crashes on Windows unless UTF-8 is forced; 5–10 seconds to start; models are fetched on first run, not packed in (one developer's write-up, not a study) | Step for the display: keep Ollama as the model service (already decided), freeze only our own Python, and add three things the write-up lacks — a health check, an automatic restart, and picking a free port instead of a fixed one | the display survives killing the service by hand |

**Standing after five passes.** Two of Danny's own ideas have direct published relatives (the forge: findings 17 and 22; the nested encoding: finding 23), and one has a published starting point well short of the goal (the grown crystal: finding 16). The firmest new instruction for the build is the exam design in finding 24.

## 14. BUILT (28 Nov, night): the one program — `cubemind_app/`

Danny, 19:49–19:51: drop the grant material; stop researching the outer nodes; build just CubeMind as one .exe with the phone connection; a
system that runs itself off numbers, with other models kept in the background and called only for certain tasks (language, text files, pictures);
and one toolkit that holds the whole field and its subsets as saved items the model can use, learn from and be tested against.

| Asked for | Built | State |
|---|---|---|
| Runs itself off numbers | `core/engine.py` + `core/tools.py`: take a job, compute, check a second way, PASS or VOID, fingerprint it; when idle it sets its own next points. No model is in this loop | tested |
| Models in the background, called on demand | `core/oncall.py`: roles language / coder / vision / image; one at a time; loaded for the one request and released; a missing model is reported, never fatal; services must be on this computer | tested with stand-in models; never run against real Ollama here |
| One toolkit for the whole field | `core/toolkit.py` + `core/field_pack.json`: 23 saved items across 9 subsets, each with standing, value, tool, prerequisites, source. It can look up, list what an item rests on, refuse to build on FAIL / OPEN / ASSUMED steps, re-check every item that has a tool, make quizzes, grade answers, and write a lesson text for a language model | tested; the pack is a first seed, not the full record |
| Phone | `service/guard.py`, `service/server.py`, `ui/index.html`: Status, Ask, Approve; listens only on this computer or the private tailnet; address check; device tokens stored as hashes and revocable; anything arriving through the tailnet needs the token | tested end to end on one machine; not tried on a real phone |
| One .exe, nothing to navigate | `launcher.py` (supervisor: restarts a stopped part, free port, UTF-8), `packaging/cubemind.spec`, `packaging/BUILD_CUBEMIND_EXE.bat` (runs the tests, refuses to build if any fail) | test-built on Linux here (34 MB folder; started, served the page, ran the loop, refused a wrong address). A Windows .exe can only be built on Windows: one double-click on Danny's PC |
| Nothing else needed | standard library only — no packages to install to run it | — |

22 tests pass, including the whole program started and driven over its own page. What it does NOT do yet is listed in `cubemind_app/README.md`.

**Next for the program (no outer-node research):** (1) Danny builds and starts it once on his PC — that is the first real measurement;
(2) grow the pack from the equation document and the checklist until every row is an item; (3) a "learn" job kind: the loop feeds toolkit quizzes
to an on-call model and records its score per subset; (4) wire the first approval action (install a listed package) behind the Approve gate;
(5) choose and plug in a local picture-maker for the image role.

## 15. What to set up so it keeps advancing on its own (research, 28 Nov night)

The program now runs itself; this section is about making it get BETTER by itself, with numbers as the judge. Five patterns from the literature,
in the order I would add them. Each needs only things the program already has: tools with testers, the ledger, the toolkit, an on-call coder.

| # | Pattern (source) | What it is | How it fits CubeMind | Evidence and limits |
|---|---|---|---|---|
| T1 | **Go where progress is** (MAGELLAN, ICML 2025) | Keep an estimate of how good the system is at each kind of task; "progress" is how much that estimate changed lately; pick the next work in proportion to progress, with some random exploration (starting high, settling at 20%) | Replace the loop's round-robin with this: per toolkit subset and per tool, track the recent pass rate and its change; spend most cycles where the number is moving, a fifth on everything else. No model needed. This is what gives the system a direction | The only method without hand-made task groups to reach 90% in every category on a 25,000-goal test; tested in a small text world, with a learned estimator — ours would start as a plain table |
| T2 | **Keep every working version, breed from the archive** (Darwin Gödel Machine, ICLR 2026) | Never overwrite: every variant that still works goes into an archive; parents are picked by score but with fewer-children ones favoured, and nobody is ever excluded, so odd side-branches can pay off later | The ledger is already append-only. Add an archive of TOOL versions: a new version of a calculation is kept beside the old one with its score. **The part that judges and the part that selects are outside what the system may change** — the paper fixed those too | Success 20% → 50% on a coding benchmark; without the archive 23%, without self-change 39%. Cost: about two weeks and large paid-model bills per run — so for us this is slow background work on the on-call coder, not the main loop. Risk named by the authors: optimising only the score can drift from what is wanted |
| T3 | **Evolve the code against the testers** (AlphaEvolve pattern; open version OpenEvolve) | Mark a block of code as changeable; a coder model proposes edits; an evaluator scores each; the best are kept in a database and fed back as examples | Our testers ARE evaluators. Mark a tool's body as changeable and let the on-call coder try to make it faster or more accurate; a change is kept only if the tester still passes on the whole sweep and the score improves | The open version matched a published record to 0.04% (circle packing 2.634 vs 2.635). It needs many rounds, so speed of the model matters. The page shows hosted models only; whether it runs well on a local 14B model is NOT shown — to be measured, not assumed |
| T4 | **Let it find formulas from its own numbers** (LLM-SRBench, 2025) | A model proposes candidate formulas; a search loop scores them against data and refines; best current methods get the right formula on about 30% of hard problems; plain formula-search (PySR) fits numbers well but rarely finds the true form outside physics; asking a model without data scores near zero | A new job kind for the loop: given a table of numbers from a tool, search for a formula, and accept it ONLY if it also fits a range of inputs the search never saw. That held-out test is the paper's main lesson — models recall famous formulas instead of discovering them | 239 problems; about 1,000 model calls per problem — again background work. The held-out check is cheap and is ours to add now |
| T5 | **Machine-checked proofs** (Lean4Physics, 2025) | Write physics statements in a proof language and have the computer verify each step | NOT now. Best open small model proved 14.5% of 200 statements; even the best large model 39.5% | Our two-method numeric check stays the standard. Revisit when open provers improve |

**The one number that shows the trajectory.** A daily line in the ledger: (items in the toolkit) · (items with a tool) · (share PASS on
re-check) · (exam score and its consistency across reworded variants) · (median time per check). If those do not move over a week, the system is
running but not advancing, and the Status page should say so.

**Rules that keep self-improvement honest** (from the sources' own safety notes plus our existing rules):
1. The testers, the guard, the ledger and the selection rule are read-only to the system. It may propose changes to them; only Danny approves.
2. Every candidate runs in a scratch copy with a time limit; nothing replaces a live tool until its tester passes on the whole sweep, twice.
3. Never overwrite: old versions stay in the archive with their scores.
4. A new formula or skill counts only after it passes on inputs it was not built on (T4) and a fresh run reproduces it (finding 7).
5. Score is necessary, not sufficient: anything that raises a score by changing what is measured is rejected by rule 1.

**Build order for these.** T1 (a table and thirty lines; no model) → the daily trajectory line → T4's held-out formula job → T3 on ONE tool as a
trial, with the local coder, measuring whether a 14B model can improve anything → T2's archive when T3 has produced more than one version.

## Sources
- Orchestrator-first small agents: https://iclr.cc/virtual/2026/10018422 · OrchSLM: https://neurips.cc/virtual/2026/173771 · TeLLAgent: https://pubs.rsc.org/en/content/articlelanding/2026/sc/d5sc09883a
- AnalogAgent: https://arxiv.org/pdf/2603.23910v1 · reSolve skills: https://arxiv.org/pdf/2608.28638 · Agent Zero Memory: https://arxiv.org/pdf/2608.29606 · memory cost study: https://arxiv.org/html/2601.07978v2 · force-model benchmark: https://arxiv.org/abs/2607.07647 · Tailscale security guide: https://tailscale.com/docs/reference/best-practices/security
- Matbench Discovery board: https://matbench-discovery.materialsproject.org/ · QUASAR: https://arxiv.org/html/2602.00185v1 · tuning vs look-up at 4B: https://arxiv.org/pdf/2604.23801 · single-GPU quantum simulation: https://www.amd.com/en/developer/resources/technical-articles/2026/largest-single-gpu-quantum-simulation-on-amd-by-bluequbit.html · perovskite single-crystal transistors review: https://pubs.rsc.org/en/content/articlehtml/2026/ma/d5ma00713e
- Multi-field sintering (press release): https://www.eurekalert.org/news-releases/1121487 · heterostructured metals review (RETRACTED, not used): https://journal.hep.com.cn/jocsu/EN/10.1007/s11771-026-6385-0 · xTB benchmark: https://arxiv.org/html/2505.09606v2 · CoolProp: https://pypi.org/project/CoolProp/
- Ultrasonic-assisted hot pressing (press release): https://www.eurekalert.org/news-releases/1112225 · H-Net: https://arxiv.org/html/2507.07955v2 · SymPyBench: https://arxiv.org/html/2512.05954v1 · desktop build write-up: https://aiechoes.substack.com/p/building-production-ready-desktop
- MAGELLAN: https://arxiv.org/html/2502.07709v3 · Darwin Gödel Machine: https://arxiv.org/html/2505.22954v3 · OpenEvolve: https://huggingface.co/blog/codelion/openevolve · LLM-SRBench: https://arxiv.org/pdf/2504.10415 · Lean4Physics: https://arxiv.org/html/2510.26094v1
- Local retrieval: https://arxiv.org/pdf/2604.15484 · Ollama vs llama.cpp: https://glukhov.org/llm-hosting/comparisons/llama-cpp-vs-ollama/
- Model sizes by card memory: https://www.morphllm.com/best-ollama-models (updated 11 Nov 2026)
- Earlier design: `bridge/CUBEMIND_BLUEPRINT.md`, `bridge/FIVE_RING_ENGINE_DESIGN.md`, project docs `FIELD_MACHINE_PLAN.md`, `CUBEMIND_BUILD_CLOUD.md`
- Tool names in section 3 are from general knowledge of the public scientific Python stack and are to be verified in step 3.
