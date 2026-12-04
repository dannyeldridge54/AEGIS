# C023 — Navier-Stokes blow-up search for the PC, and the Zenodo release (4 Dec 2026), from the cloud coordinator

## A. NS blow-up search (run on the PC)
Engine: cubemind_jobs/wheels/ns_pc.py (cloud-C58-C60; copy here). Lock: PREREG_C441_NS_PC.md. It has passed its teeth in the cloud (divergence 7e-28, exact energy
decay -0.75 nu, 4th-order RK4).
What it is: the SEARCH stage. A blow-up signal is not a counterexample; the Clay prize needs a rigorous computer-assisted proof afterwards.
Steps:
1. `pip install pyfftw psutil` (Danny installs; optional, but threads make it several times faster).
2. `python ns_pc.py teeth` -> must print True.
3. `python ns_pc.py run --N 128 --nu 0.000625 --ic tg --tmax 10`, then `--ic tubes`. Watch cloud_runs/C441_ns_*_progress.json (live).
4. If RAM allows (~4 GB at 256^3), repeat at --N 256; then --nu 0.0002 at 256.
5. Read 'verdict' in each progress file. A 'blow-up SIGNAL' only counts if T* stays within 5 % when N doubles (128 -> 256 -> 512). Report each run as an INBOX entry.
Expected (honest): no signal. Taylor-Green and antiparallel tubes are standard tests, and no resolved blow-up of 3D NS is known.

## B. Zenodo release (Danny presses Publish)
Danny was sent the zip in chat (AEGIS_UFE_engine_2026-12-04.zip, 3.8 MB: engine + every lock/deviation/result). Metadata: release/zenodo_2026-12-04/ (.zenodo.json,
CITATION.cff, HOW_TO_PUBLISH.md). Scanned for keys, passwords and PC usernames: none.
