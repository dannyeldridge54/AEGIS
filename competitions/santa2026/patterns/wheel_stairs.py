"""Wheel over the current best solutions: per puzzle bits needed vs instructions used. Spokes: type, bits/instruction,
setup share. Stairs: what the total would be if every puzzle reached the 50th / 75th / 90th / best percentile of
bits-per-instruction already achieved by puzzles of its own type, and the bits/instruction 123,456 needs."""
import json, csv, math, sys, collections, statistics as st
sys.path.insert(0, 'src'); from scorer import load_puzzles
csv.field_size_limit(10**9)
P = load_puzzles('data/puzzles.csv'); M = {json.loads(l)['id']: json.loads(l) for l in open('map_scored.jsonl')}
best = {r['id']: len(json.loads(r['program'])) for r in csv.DictReader(open('sub_net_polished.csv'))}
rows = []
for i, p in P.items():
    S = set(p['start']); bits = sum(math.log2(t) for t in p['targets'] if t not in S and t > 1)
    rows.append(dict(id=i, type=M[i]['type'], bits=bits, n=len(p['targets']), cost=best[i], bpi=bits / max(best[i], 1)))
tot = sum(r['cost'] for r in rows); allbits = sum(r['bits'] for r in rows)
print('now %d instructions, %.0f target bits -> %.2f bits/instruction overall; 123,456 needs %.2f' % (tot, allbits, allbits / tot, allbits / 123456))
by = collections.defaultdict(list)
for r in rows: by[r['type']].append(r)
print('\nspokes by type: puzzles | cost | bits/instr median, p90, best | puzzle at best')
for t, rs in sorted(by.items()):
    b = sorted(r['bpi'] for r in rs); top = max(rs, key=lambda r: r['bpi'])
    print('  %-14s %4d | %6d | %.2f  %.2f  %.2f | %s (%d targets, %d instr)' % (t, len(rs), sum(r['cost'] for r in rs), st.median(b), b[int(.9*len(b))], b[-1], top['id'], top['n'], top['cost']))
print('\nstairs (every puzzle lifted to the given percentile of its own type, never made worse):')
for q in (.5, .75, .9, .99):
    s = 0
    for t, rs in by.items():
        b = sorted(r['bpi'] for r in rs); lvl = b[min(int(q*len(b)), len(b) - 1)]
        s += sum(min(r['cost'], r['bits'] / lvl) for r in rs)
    print('  p%-3d -> %7.0f' % (int(q*100), s))
json.dump(rows, open('wheel_rows.json', 'w'))
