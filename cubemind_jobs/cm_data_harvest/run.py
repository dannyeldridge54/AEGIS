"""cm_data_harvest — find open data sets per field so the fractal lens (lens.py, D2620a v2) can be laid over them.
Phase A (always): catalogue METADATA ONLY from public catalogue APIs (no keys): Zenodo, Hugging Face, data.gov (CKAN), Harvard Dataverse.
Phase B (only if config.json has "download": true — needs Danny's yes): small open-licence CSV/TSV files under hard caps.
Phase C: lens overlay on every downloaded table (numeric columns with >= 32 rows).
Downloaded files are untrusted data: parsed with the csv module only, never executed. Output in ./out/. Prints one JSON line."""
import csv, hashlib, io, json, os, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, HERE)
CFG = dict(download=False, max_file_bytes=5_000_000, max_total_bytes=200_000_000, max_files_per_field=3, per_query=20, pause_s=1.0)
try: CFG.update(json.load(open(os.path.join(HERE, 'config.json'))))
except Exception: pass
FIELDS = {
 'nuclear_nucleosynthesis': ['nuclear binding energy', 'nuclear half-life', 'nucleosynthesis', 'neutron cross section'],
 'particle_physics': ['particle physics', 'collider events'],
 'astronomy_cosmology': ['cosmology', 'supernova light curve', 'galaxy catalog'],
 'chemistry': ['chemical properties', 'reaction kinetics'],
 'materials': ['materials properties', 'crystal structures'],
 'medical_clinical': ['clinical vital signs', 'ECG', 'medical isotope', 'patient time series'],
 'biology_genomics': ['gene expression', 'protein'],
 'neuroscience': ['EEG', 'neural spike'],
 'engineering_mechanical': ['vibration bearing', 'fatigue test', 'structural health monitoring'],
 'robotics': ['robot trajectory', 'robot manipulator', 'robot sensor'],
 'programming_cs': ['software metrics', 'github repositories', 'network traffic'],
 'electrical_power': ['power grid load', 'battery cycling'],
 'climate_earth': ['temperature time series', 'climate'],
 'seismology': ['earthquake catalog'],
 'fluid_dynamics': ['turbulence'],
 'economics': ['economic indicators'],
}
OPEN = ('cc0', 'cc-by', 'cc-by-4.0', 'cc-by-sa', 'pddl', 'odc-by', 'odc-pddl', 'mit', 'apache-2.0', 'public', 'us-pd', 'other-pd', 'cc-zero', 'creative commons')
TAB = ('csv', 'tsv', 'txt')
def get(url, raw=False, limit=None):
    req = urllib.request.Request(url, headers={'User-Agent': 'CubeMind-research/1.0 (metadata catalogue)'})
    with urllib.request.urlopen(req, timeout=40) as r:
        b = r.read(limit + 1 if limit else -1)
    time.sleep(CFG['pause_s']); return b if raw else json.loads(b.decode('utf-8', 'replace'))
def lic_open(l): return bool(l) and any(k in str(l).lower() for k in OPEN)
def zenodo(q):
    d = get('https://zenodo.org/api/records?' + urllib.parse.urlencode(dict(q=q, type='dataset', size=CFG['per_query'])))
    for h in d.get('hits', {}).get('hits', []):
        md = h.get('metadata', {}); lic = (md.get('license') or {}).get('id') if isinstance(md.get('license'), dict) else md.get('license')
        files = [dict(name=f.get('key'), size=f.get('size'), url=(f.get('links') or {}).get('self')) for f in h.get('files', [])]
        yield dict(source='zenodo', title=md.get('title'), url=(h.get('links') or {}).get('self_html') or f"https://zenodo.org/records/{h.get('id')}", license=lic, files=files)
def hf(q):
    for h in get('https://huggingface.co/api/datasets?' + urllib.parse.urlencode(dict(search=q, limit=CFG['per_query']))):
        lic = next((t.split(':', 1)[1] for t in h.get('tags', []) if t.startswith('license:')), None)
        yield dict(source='huggingface', title=h.get('id'), url='https://huggingface.co/datasets/' + str(h.get('id')), license=lic, files=[])
def ckan(q):
    d = get('https://catalog.data.gov/api/3/action/package_search?' + urllib.parse.urlencode(dict(q=q, rows=CFG['per_query'])))
    for h in d.get('result', {}).get('results', []):
        files = [dict(name=r.get('name'), size=r.get('size'), url=r.get('url'), format=(r.get('format') or '').lower()) for r in h.get('resources', [])]
        yield dict(source='data.gov', title=h.get('title'), url='https://catalog.data.gov/dataset/' + str(h.get('name')), license=h.get('license_id') or h.get('license_title'), files=files)
def dataverse(q):
    d = get('https://dataverse.harvard.edu/api/search?' + urllib.parse.urlencode(dict(q=q, type='dataset', per_page=CFG['per_query'])))
    for h in d.get('data', {}).get('items', []):
        yield dict(source='dataverse', title=h.get('name'), url=h.get('url'), license=None, files=[])
SOURCES = [zenodo, hf, ckan, dataverse]
cat, errors, seen = [], [], set()
for field, qs in FIELDS.items():
    for q in qs:
        for src in SOURCES:
            try:
                for e in src(q):
                    if not e.get('url') or e['url'] in seen: continue
                    seen.add(e['url']); e.update(field=field, query=q, open_licence=lic_open(e.get('license')))
                    e['tabular_files'] = [f for f in e['files'] if f.get('url') and (str(f.get('format') or '') in TAB or str(f.get('name') or '').lower().endswith(('.csv', '.tsv')))]
                    cat.append(e)
            except Exception as ex: errors.append(dict(source=src.__name__, query=q, error=str(ex)[:160]))
with open(os.path.join(OUT, 'catalogue.jsonl'), 'w') as fh:
    for e in cat: fh.write(json.dumps(e) + '\n')
# Phase B + C
downloads, total, reports = [], 0, []
def numeric_cols(text):
    rows = list(csv.reader(io.StringIO(text), dialect=csv.Sniffer().sniff(text[:4096], delimiters=',\t;') if text else 'excel'))
    if len(rows) < 33: return {}
    head, body = rows[0], rows[1:]; cols = {}
    for j, name in enumerate(head):
        vals = []
        for r in body:
            try: vals.append(float(r[j]))
            except Exception: vals = None; break
        if vals and len(vals) >= 32 and len(set(vals)) > 3: cols[str(name)[:40] or f'c{j}'] = vals
    return cols
if CFG['download']:
    import lens
    for field in FIELDS:
        n = 0
        for e in [e for e in cat if e['field'] == field and e['open_licence'] and e['tabular_files']]:
            for f in e['tabular_files']:
                if n >= CFG['max_files_per_field'] or total >= CFG['max_total_bytes']: break
                if f.get('size') and int(f['size']) > CFG['max_file_bytes']: continue
                try:
                    b = get(f['url'], raw=True, limit=CFG['max_file_bytes'])
                    if len(b) > CFG['max_file_bytes']: continue
                    total += len(b); n += 1; h = hashlib.sha256(b).hexdigest()
                    d = os.path.join(OUT, 'data', field); os.makedirs(d, exist_ok=True); open(os.path.join(d, h[:16] + '.csv'), 'wb').write(b)
                    downloads.append(dict(field=field, url=f['url'], sha256=h, bytes=len(b), licence=e['license'], title=e['title']))
                    cols = numeric_cols(b.decode('utf-8', 'replace'))
                    if cols:
                        r = lens.scan(f'{field}/{h[:8]}', list(range(len(next(iter(cols.values()))))), cols)
                        reports.append(dict(field=field, sha256=h, title=e['title'], report=r))
                except Exception as ex: errors.append(dict(stage='download', url=f['url'], error=str(ex)[:160]))
    json.dump(downloads, open(os.path.join(OUT, 'downloads.json'), 'w'), indent=1)
    json.dump(reports, open(os.path.join(OUT, 'lens_reports.json'), 'w'), indent=1, default=float)
json.dump(errors, open(os.path.join(OUT, 'errors.json'), 'w'), indent=1)
per = {f: sum(1 for e in cat if e['field'] == f) for f in FIELDS}
per_open_tab = {f: sum(1 for e in cat if e['field'] == f and e['open_licence'] and e['tabular_files']) for f in FIELDS}
c1 = sum(1 for v in per.values() if v >= 1) >= 10
c2 = all(e.get('url') for e in cat)
c3 = (len(downloads) == 0) if not CFG['download'] else (total <= CFG['max_total_bytes'] and all(d['bytes'] <= CFG['max_file_bytes'] for d in downloads))
res = dict(c1_ok=int(c1), c2_ok=int(c2), c3_ok=int(c3), entries=len(cat), per_field=per, open_tabular_per_field=per_open_tab,
           downloads=len(downloads), download_bytes=total, lens_reports=len(reports), errors=len(errors), download_enabled=CFG['download'], category='data/harvest')
res['hash'] = hashlib.sha256(json.dumps(res, sort_keys=True).encode()).hexdigest()[:12]
print(json.dumps(res))
