import json, math, os, collections
V = collections.OrderedDict(); C = collections.Counter(); out = open('tokens.jsonl', 'w'); n_in = n_out = mism = 0; dups = 0
def tid(t):
    if t not in V: V[t] = len(V)
    C[t] += 1; return V[t]
def emit(h, src, toks, fields, seen):
    global n_out, mism, dups
    if h in seen: dups += 1
    seen.add(h); ids = [tid(t) for t in toks]; inv = {i: t for t, i in V.items()}
    dec = [inv[i] for i in ids]
    back = {}
    for t in dec:
        k, v = t.split(':', 1); back.setdefault(k, []).append(v)
    if any(sorted(back.get(k, [])) != sorted(str(x) for x in v) for k, v in fields.items()): mism += 1
    out.write(json.dumps(dict(h=h, s=src, t=ids)) + '\n'); n_out += 1
def nb(x, base=2): return int(math.floor(math.log(x, base))) if x and x > 0 else 'na'
# strings
for knot in ('rho', 'i'):
    f = f'../cm_field_map/index_{knot}.jsonl'
    if not os.path.exists(f): continue
    seen = set()
    for line in open(f):
        r = json.loads(line); n_in += 1
        fl = dict(KNOT=[knot], ORIENT=[r['o']], NORMBIN=[nb(r['N'])])
        for k, flag in (('PRIM', r['prim']), ('PRIME', r['prime']), ('MERS', r['mersenne']), ('MERSPRIME', r['mersenne_prime'])):
            if flag: fl[k] = ['1']
        emit(r['h'], 'string', [f'{k}:{v}' for k, vs in fl.items() for v in vs], fl, seen)
# shapes
cy = json.load(open('data/cy_index_v1.json'))['by_hash']; seen = set()
for h, e in cy.items():
    n_in += 1
    fl = dict(D=[e['d']], CHI=[e['chi']], Z=list(e['point_orders']), CURVES=[e['singular_curves']], P2=[int(e['P2'])], PRIMEDEN=list(e['prime_denominators']),
              MERSDEN=list(e['mersenne_numbers_in_denominators']))
    if e.get('hodge'): fl['HODGE'] = [f"{e['hodge'][0]}-{e['hodge'][1]}"]
    if e.get('ufe_tilt_D2556'): fl['TILT'] = sorted(set(e['ufe_tilt_D2556'].values()))
    emit(h, 'shape', [f'{k}:{v}' for k, vs in fl.items() for v in vs], fl, seen)
# particles
reg = json.load(open('data/field_registry_v2.json'))['registry']; seen = set()
for r in reg:
    n_in += 1
    fl = dict(KIND=[r['kind']], FIELD=[k for k, v in r['connections'].items() if v], MASSBIN=[nb(r['mass_GeV'], 10) if r.get('mass_GeV') else 'na'], EVENT=[r['event']],
              TBIN=[nb(r['T_event_GeV'], 10) if r.get('T_event_GeV') else 'na'])
    emit(r['hash'], 'particle', [f'{k}:{v}' for k, vs in fl.items() for v in vs], fl, seen)
# Mersenne primes (cloud index + CubeMind range progress)
seen = set()
for e in json.load(open('data/mersenne_index_v2.json')).get('found', []) + (json.load(open('../cm_mersenne_range/progress.json')).get('found', []) if os.path.exists('../cm_mersenne_range/progress.json') else []):
    if not e.get('hash') or e['hash'] in seen: continue
    n_in += 1
    fl = dict(P=[e['p']], DIGBIN=[nb(e['digits'], 10)], STRINGOK=[int(e['string_ok'])])
    emit(e['hash'], 'mersenne', [f'{k}:{v}' for k, vs in fl.items() for v in vs], fl, seen)
# engine runs
seen = set()
for r in json.load(open('data/engine_runs_catalog.json'))['runs']:
    n_in += 1; fl = dict(CAT=[r['category']], VERDICT=[r['verdict']])
    emit(r['hash'], 'run', [f'{k}:{v}' for k, vs in fl.items() for v in vs], fl, seen)
out.close()
json.dump({t: dict(id=i, count=C[t]) for t, i in V.items()}, open('vocab.json', 'w'))
st = dict(records_in=n_in, records_out=n_out, mismatches=mism, dup_hashes=dups, vocab=len(V), top=C.most_common(15))
json.dump(st, open('stats.json', 'w'), indent=1)
print(json.dumps(dict(records_ok=int(n_in == n_out), mismatches=mism, dup_hashes=dups, records=n_out, vocab=len(V))))
