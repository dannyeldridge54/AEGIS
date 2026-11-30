"""Polish: remove dead instructions (results never read later and never the first appearance of a needed target). Re-verified."""
import sys, csv, json
from scorer import load_puzzles, run
csv.field_size_limit(10**9)
def trace(p, prog):
    R = list(p['start']) + [None]*(p['regs'] - len(p['start'])); vals = []
    for op, i, j, d in prog:
        a, b = R[i], R[j]
        v = a + b if op == '+' else a - b if op == '-' else a*b if op == '*' else a // b
        R[d] = v; vals.append(v)
    return vals
def dce(p, prog):
    while True:
        vals = trace(p, prog); need = set(p['targets']) - set(p['start']); first = {}
        for n, v in enumerate(vals):
            if v in need and v not in first: first[v] = n
        keep = set(first.values()); live = set()           # registers whose current value is read later
        out = [False]*len(prog)
        for n in range(len(prog) - 1, -1, -1):
            op, i, j, d = prog[n]
            if n in keep or d in live:
                out[n] = True; live.discard(d); live.add(i); live.add(j)
        new = [ins for ins, k in zip(prog, out) if k]
        if len(new) == len(prog): return prog
        ok, _, _ = run(p, new)
        if not ok: return prog
        prog = new
if __name__ == '__main__':
    P = load_puzzles(sys.argv[1]); tot0 = tot1 = 0
    with open(sys.argv[3], 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'program'])
        for r in csv.DictReader(open(sys.argv[2])):
            p = P[r['id']]; prog = json.loads(r['program']); q = dce(p, prog)
            ok, n, _ = run(p, q); assert ok
            tot0 += len(prog); tot1 += n; w.writerow([r['id'], json.dumps(q, separators=(',', ':'))])
    print('before', tot0, 'after', tot1, 'saved %d (%.2f%%)' % (tot0 - tot1, 100*(tot0 - tot1)/tot0))
