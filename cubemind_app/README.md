# CubeMind — one program

**What it is.** One program that runs by itself on numbers. A loop takes a calculation, computes it, checks it a second way, and files the
result with a fingerprint. No language model is in that loop. Language, code, vision and picture models sit outside it, **on call**: one is
loaded only when asked, does its one task, and is released.

**What is in the box.**
| Part | File | Does |
|---|---|---|
| Numbers loop | `core/engine.py`, `core/tools.py` | runs itself; fitter + independent tester + tolerance; PASS or VOID; a bad job is recorded and skipped |
| Field Toolkit | `core/toolkit.py`, `core/field_pack.json` | the whole field as saved items with standing, value, tool, prerequisites and source; look-up, re-check, quiz, grade, lesson text |
| On-call models | `core/oncall.py` | roles: language, coder, vision, image; one at a time; unloaded after use; a missing model is reported, never fatal |
| Ledger | `core/fingerprint.py` | every result hashed and signed; append-only |
| Page | `ui/index.html`, `service/server.py` | Status, Ask, Approve; works on a phone |
| Guard | `service/guard.py` | listens only on this computer or the private tailnet; Host check; device tokens stored as hashes, revocable |
| Supervisor | `launcher.py` | restarts any part that stops; picks a free port; forces UTF-8 on Windows |
| Chat | `core/oncall.py` | look-up first: the matching toolkit records, live status and the last turns are put in front of every question; the model is told to say the standing and to say when it does not know |
| Learning | `core/engine.py` | every N minutes (setting `learn_every_min`) one toolkit question goes to the language model and is graded; scores per subset |
| Trajectory | `core/engine.py` | one line per day: checks, pass share, toolkit size, quiz score |
| Tests | `tests/test_app.py` | 27 tests, including the whole program end to end |

**Needs.** Python 3.10+ only. No other packages to run it. Ollama is optional: without it the numbers loop still runs and Ask reports
"unavailable".

**Run from source:** `python -m cubemind_app.launcher` (from the repository root).
**Build the .exe:** double-click `packaging/BUILD_CUBEMIND_EXE.bat`. It runs the tests first and refuses to build if any fail.
**Settings:** `%LOCALAPPDATA%\CubeMind\config.json` (written on first start): which model serves each role, the port, the allowed host names.

## Phone
1. Install Tailscale on the PC and the phone, signed in to the same account. In the Tailscale admin page turn on **device approval**.
2. On the PC, in a terminal: `tailscale serve --bg http://127.0.0.1:8765` — this gives a private `https://<pc-name>.<tailnet>.ts.net` address that
   only your own devices can open. Do **not** use `tailscale funnel` (that one is public).
3. Add that name to `allowed_hosts` in `config.json` and restart CubeMind.
4. Either put your Tailscale sign-in name in `tailscale_logins` in `config.json` (then your own devices need no token), or double-click `ADD_PHONE.bat` and type the token it prints into the page on the phone. Lost phone: `python -m cubemind_app.devices revoke phone`.
The page refuses any request whose address it does not recognise, and anything arriving through the tailnet needs the token even though it
reaches the program from the same computer.

## Adding to it
- **A calculation:** add a function pair in `core/tools.py` with `@tool(name, tolerance, sweep)`. It is picked up by the loop, the page and the tests.
- **A saved item of the field:** add an entry to `core/field_pack.json` (id, section, title, statement, status, source, needs, optional value and tool).
  The toolkit refuses packs with unknown or circular prerequisites.
- **Another model:** set it in `config.json` under `roles`. The picture-maker role takes the address of a program on this computer.

## Not done yet (said plainly)
- Installed and started on Danny's PC from source on 28 Nov (Desktop\\CubeMind_App, START_CUBEMIND.bat); the .exe itself has only been test-built on Linux.
- The phone link needs Tailscale, which is not installed on the PC yet.
- The picture role is a socket to plug a local picture-maker into; none is chosen.
- Approvals are recorded and enforced as a gate (`is_approved`), but no installer action is wired behind them yet.
- The toolkit pack has 23 items; the full record has far more.
