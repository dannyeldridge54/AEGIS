"""Pattern in our solutions: split each program into preamble (builds kept registers) and per-target segments; tag each target
by what it is made of (string-linked / smooth / near-duplicate / rough) and measure what each kind costs."""
import json, sys, csv, math, collections, statistics as st
sys.path.insert(0, 'src'); from scorer import load_puzzles
from sympy import factorint
csv.field_size_limit(10**9)
P = load_puzzles('data/puzzles.csv'); G = json.load(open('compass_groups.json'))['groups']; grp = {i: g for g, ids in G.items() for i in ids}
SUB = {r['id']: json.loads(r['program']) for r in csv.DictReader(open('sub_net.csv'))}
def rels(a, b, qmax=4096):
    x, y = b, a; h0, h1, k0, k1 = 0, 1, 1, 0
    while y:
        c = x // y; x, y = y, x - c*y; h0, h1 = h1, c*h1 + h0; k0, k1 = k1, c*k1 + k0
        if k1 > qmax: return None
        e = b*k1 - a*h1
        if h1 and abs(e) < max(a // h1, 1) >> 12: return h1, k1, e
agg = collections.defaultdict(lambda: collections.defaultdict(list)); pre = collections.defaultdict(list); ops = collections.defaultdict(collections.Counter)
mults = collections.Counter()
for pid, prog in SUB.items():
    g = grp.get(pid)
    if not g: continue
    p = P[pid]; T = set(p['targets']); Ts = sorted(T); R = list(p['start']) + [None]*(p['regs'] - len(p['start']))
    seen = set(v for v in R if v in T); seg = 0; npre = 0; link = set(); started = False
    for i, a in enumerate(Ts):
        for b in Ts[i+1:]:
            if rels(a, b): link |= {a, b}
    for op, i, j, d in prog:
        a, b = R[i], R[j]; v = a + b if op == '+' else a - b if op == '-' else a*b if op == '*' else a // b; R[d] = v
        if not started and v not in T: npre += 1; continue
        started = True
        seg += 1; ops[g][op] += 1
        if op == '*' and d >= 46: mults[R[j] if i == d else R[i]] += 1
        if v in T and v not in seen:
            seen.add(v); f = factorint(v); sm = math.log2(math.prod(q**e for q, e in f.items() if q <= 1000)) / math.log2(v)
            kind = 'string' if v in link else 'smooth' if sm >= 0.4 else 'rough'
            agg[g][kind].append((seg, math.log2(v))); seg = 0
    pre[g].append(npre)
for g in agg:
    tot = sum(len(v) for v in agg[g].values())
    print(f'== {g}: preamble {st.mean(pre[g]):.0f} instr/puzzle | op mix', dict(ops[g].most_common()))
    for k, v in sorted(agg[g].items()):
        c = [x[0] for x in v]; b = [x[1] for x in v]
        print(f'   {k:7s} {100*len(v)/tot:4.0f}% of targets  cost/target {st.mean(c):5.2f}  bits {st.mean(b):4.1f}  bits per instruction {sum(b)/sum(c):.2f}')
print('most used multipliers (per-target segments):', mults.most_common(15))
