"""Index everything in the engine: fields, runs (store + catalogue), shapes (CY library), terms. Each node: hash, integers, prime / Mersenne flags, connection class, links.
Prime statistics are reported against a null (random integers over the same range) — never a claim on their own (H-D2558)."""
import json, math, os, random, sqlite3
from . import lexicon, store
from .registry import REGISTRY
from . import fields  # noqa: registers the tree
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def is_prime(n):
    n = abs(int(n))
    if n < 2: return False
    if n % 2 == 0: return n == 2
    r = int(math.isqrt(n))
    for p in range(3, r + 1, 2):
        if n % p == 0: return False
    return True
MERSENNE_P = [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127]
MERSENNE_N = {2**p - 1 for p in MERSENNE_P}
def flags(n):
    n = abs(int(n)); return dict(n=n, prime=is_prime(n), mersenne_prime=n in MERSENNE_N, mersenne_form=((n + 1) & n) == 0 and n > 0)
def build():
    lex = lexicon.build(); nodes, edges = [], []
    for t in lex['terms']:
        nodes.append(dict(kind='term', id=t['id'], hash=t['hash'], conn=t['connection_number'], cls=t['connection_class'], ints=[flags(t['connection_number'])] if t['connection_number'] else []))
    for name, f in REGISTRY.items():
        kids = [g.name for g in REGISTRY.values() if g.parent == name]; c = len(kids) + (1 if f.parent else 0)
        h = lexicon._h('field', name, f.parent, f.status)
        nodes.append(dict(kind='field', id=name, hash=h, status=f.status, conn=c, cls=lexicon.CONNECTION_CLASSES.get(c, (None,))[0], ints=[flags(c)]))
        if f.parent: edges.append(dict(a=f.parent, b=name, kind='tree'))
    cat = json.load(open(os.path.join(ROOT, 'geometry/engine_runs_catalog.json')))
    runs = cat.get('runs', cat if isinstance(cat, list) else [])
    for r in runs:
        rid = r.get('id') or r.get('D') or r.get('name'); nodes.append(dict(kind='run', id=rid, hash=r.get('hash', lexicon._h('run', rid)), category=r.get('category'), verdict=r.get('verdict')))
    for r in store.query():
        k = store.key(r['engine'], 'any', r['inputs']); nodes.append(dict(kind='stored-run', id=r['engine'] + ':' + k, hash=k, category=r['category'], lock=r['lock']))
        edges.append(dict(a='volume_release', b=r['engine'] + ':' + k, kind='computed-by'))
    cy = json.load(open(os.path.join(ROOT, 'geometry/cy_index_v2.json')))['by_hash']
    for h, s in cy.items():
        ints = [flags(s['d']), flags(s['chi'])] + ([flags(s['hodge'][0]), flags(s['hodge'][1])] if s.get('hodge') else [])
        nodes.append(dict(kind='shape', id=h, hash=h, chi=s['chi'], d=s['d'], hodge=s.get('hodge'), P2=s.get('P2'), ints=ints))
    for h in ('e300b44ea36f', '59cd5a95d4a1', '70ddd85daa95'):
        if h in cy: edges.append(dict(a='moduli', b=h, kind='carried-forward geometry (v6 4b)'))
    edges += [dict(a=t['id'], b=f, kind='term-of') for t, f in ((t, 'volume_release') for t in lex['terms'] if t['id'] in ('flip-flop', 'mirror', 'bond', 'lock-and-key', 'zero-bracket'))]
    # prime statistics with a null
    allints = [i['n'] for nd in nodes for i in nd.get('ints', []) if i['n'] > 1]
    pf = sum(is_prime(n) for n in allints)/len(allints) if allints else 0
    random.seed(13)
    def draw(n):   # matched null: same parity, magnitude within +-50%
        while True:
            m = random.randint(max(2, n//2), max(3, n*3//2))
            if m % 2 == n % 2: return m
    null = [sum(is_prime(draw(n)) for n in allints)/len(allints) for _ in range(20)]
    stats = dict(n_ints=len(allints), prime_fraction=pf, null_mean=sum(null)/len(null), null_min=min(null), null_max=max(null),
                 mersenne_prime_hits=sum(1 for nd in nodes for i in nd.get('ints', []) if i['mersenne_prime']), null='matched: same parity, magnitude +-50%', verdict_note='compare prime_fraction with the matched null band; no claim without a locked test')
    out = dict(note='aegis_engine index v1 (29 Nov 2026): fields, runs, stored runs, shapes, terms; edges; prime flags with a null', nodes=nodes, edges=edges, lexicon=lex, prime_stats=stats)
    json.dump(out, open(os.path.join(ROOT, 'geometry/aegis_index_v1.json'), 'w'), indent=1, default=str)
    with open(os.path.join(ROOT, 'geometry/aegis_tokens.jsonl'), 'w') as f:
        for t in lex['terms']: f.write(json.dumps(dict(surface=[t['id'], t['symbol']], hash=t['hash'], kind=t['kind'], conn=t['connection_number'], freq=t['frequency_in_notes'])) + '\n')
        for c in lex['connection_classes']: f.write(json.dumps(dict(surface=[c['name']], hash=c['hash'], kind='connection-class', conn=c['connection_number'])) + '\n')
    return out
if __name__ == '__main__':
    o = build(); from collections import Counter
    print(Counter(n['kind'] for n in o['nodes'])); print('edges', len(o['edges'])); print(o['prime_stats'])
