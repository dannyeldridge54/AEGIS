"""File channel with the cloud: queue/in/*.json -> ledger tasks; every new result -> queue/out/<task>.json. Idempotent both ways."""
import os, json, glob
def import_tasks(L, root):
    n = 0
    for f in sorted(glob.glob(os.path.join(root, 'queue', 'in', '*.json'))):
        try: t = json.load(open(f))
        except Exception: continue
        n += L.add(t['id'], t['kind'], t['params'], t['lock'], t.get('priority', 0.0))
    return n
def export_results(L, root):
    n = 0
    for r in L.results():
        p = os.path.join(root, 'queue', 'out', r['task_id'] + '.json')
        if not os.path.exists(p): json.dump(r, open(p, 'w'), indent=1, default=str); n += 1
    return n
