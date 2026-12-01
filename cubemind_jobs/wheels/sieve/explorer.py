"""THE SIEVE - export for the click-through explorer page (field -> ring -> sector -> unit -> quantity, with lights, holds, moves, edges,
explanations, term trees, patterns, timeline). python -m sieve.explorer [cand] -> cloud_runs/explorer/data.json"""
import os, sys, json, time
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
os.environ.setdefault('WHEEL_NORECORD', '1')

def _num(x):
    try: x = float(x); return x if x == x and abs(x) != float('inf') else str(x)
    except (TypeError, ValueError): return None if x is None else str(x)[:120]

def export(cand='quiver_onehost_lbu', out=None):
    from sieve import dissect as DS, exprtree as XT, core as CO
    t = time.time(); C = CO.Core(); D = DS.dissect_ufe(cand, C)
    DS.all_sensitivities(D)   # one pass for every light, so explain() never re-spins per light
    M = json.load(open(os.path.join(HERE, 'cloud_runs', 'SYSTEM_MAP.json')))['candidates'].get(cand, {})
    nodes = []
    for nid, v in D['nodes'].items():
        r = dict(id=nid, p=v.get('parent'), L=v['layer'], t=v['label'].strip())
        if 'value' in v: r['v'] = _num(v['value'])
        if v['layer'] == 'quantity':
            key = f"{v['unit']}:{nid.split('/')[-1]}"; r['k'] = key
            lk = f"{v['unit']}:{nid.split('/')[-1].removeprefix('light_')}"
            if lk in D['lights']: r['s'] = D['lights'][lk]
            if key in D['terms']:
                try: r['tree'] = XT.render(D['terms'][key], max_depth=5)[:4000]
                except Exception: pass
            if 's' in r or key in D['light_dials']:   # speed: the plain-words chain for lights; every other quantity shows its term tree
                try: r['ex'] = DS.explain(D, key)[:3000]
                except Exception: pass
        elif v['layer'] in ('unit', 'ring'):
            try: r['ex'] = DS.explain(D, v.get('unit') or nid)[:3000]
            except Exception: pass
        nodes.append(r)
    lights = {k: dict(s=s, r={a: _num(b) for a, b in (D['residuals'].get(k) or {}).items()}) for k, s in D['lights'].items()}
    holds = {k: {a: _num(b) for a, b in v.items()} for k, v in D['light_dials'].items()}
    moves = {k: {a: _num(b) for a, b in v.items()} for k, v in D['dial_moves'].items()}
    dials = {k: dict(kind=v.get('kind'), role=v.get('role'), value=_num(v.get('value')), frozen=v.get('frozen')) for k, v in (M.get('dials') or {}).items()}
    data = dict(candidate=cand, generated=time.strftime('%Y-%m-%d %H:%M'), nodes=nodes, lights=lights, holds=holds, moves=moves, dials=dials,
                edges=D['unit_edges'], patterns=json.loads(json.dumps(D['patterns'], default=str)), timeline=json.loads(json.dumps(D['timeline'], default=str)),
                scales={k: _num(v) for k, v in (M.get('scales') or {}).items()}, seconds=round(time.time() - t, 1))
    lf = os.path.join(HERE, 'cloud_runs', f'LENS_{cand}.json')
    if os.path.exists(lf): L = json.load(open(lf)); data['lens'] = dict(rule=L['rule'], cells=[{k: c[k] for k in ('lens', 'set', 'n', 'hits', 'chance_mean', 'p', 'p_holm', 'hit', 'words', 'which')} for c in L['cells']], readouts=L['readouts'])
    out = out or os.path.join(HERE, 'cloud_runs', 'explorer', 'data.json'); os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(data, open(out, 'w'), separators=(',', ':')); return out, data

if __name__ == '__main__':
    p, d = export(*(sys.argv[1:2] or []))
    print(p, os.path.getsize(p), 'bytes;', len(d['nodes']), 'nodes;', sum('ex' in n for n in d['nodes']), 'explained;', sum('tree' in n for n in d['nodes']), 'trees;', d['seconds'], 's')
