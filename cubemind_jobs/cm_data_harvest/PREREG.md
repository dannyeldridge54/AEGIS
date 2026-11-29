# PREREG cm_data_harvest (2026-11-29) — open data sets per field for the fractal lens

Order (Danny 13:56): "start looking for all the data sets ... per field, whether it's engineering, robotics ... programming ... We'll be able to overlay this onto it."

Phase A (runs now): METADATA ONLY. Public catalogue APIs, no keys, 1 s pause between calls.
 Sources: Zenodo, Hugging Face, data.gov (CKAN), Harvard Dataverse.
 Fields: 16 — nuclear/nucleosynthesis, particle, astronomy/cosmology, chemistry, materials, medical/clinical,
 biology/genomics, neuroscience, mechanical engineering, robotics, programming/CS, electrical/power,
 climate/earth, seismology, fluid dynamics, economics.
 Output: out/catalogue.jsonl (title, url, licence, open-licence flag, tabular files with sizes).
Phase B (OFF by default; needs Danny's "yes downloads", then set config.json {"download": true}):
 - open licence only (CC0/CC-BY/PDDL/ODC/MIT/Apache/public domain), CSV/TSV only;
 - <= 5 MB per file, <= 3 files per field, <= 200 MB total;
 - files are untrusted data, parsed by the csv module only, never executed; sha256 recorded.
Phase C: lens v2 (D2620a; standalone lens.py) on numeric columns with >= 32 rows -> out/lens_reports.json.
 Known limitation: x = row index, so log-periodicity is only meaningful where rows are evenly spaced in the variable.
Pass (fixed now):
 c1 = at least 10 of the 16 fields have >= 1 catalogue entry;
 c2 = every entry has a URL;
 c3 = zero downloads when download is off (or every cap held when on).
Mock dry run in the cloud (APIs blocked there): 148 entries, 16/16 fields; with download on, 35 files / 0.2 MB, 35 lens reports, c1-c3 = 1.
Findings from any data set are SCREENING ONLY: a lens flag is a lead to lock and test, not a result.
