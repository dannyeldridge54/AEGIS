"""C446 NODEWEB (PREREG_C446_NODEWEB): every node a fold point with rings 1-9 around it and two-way message passing.
W1 web + rings, W2 windows from every light on every input, W3 messages backward (through producers) and forward (to consumers), W4 polar tension per variable/node,
W5 cube fold at every failing node (focus = failing lights in rings 0-1). Engine: `python wheel.py web` / `python wheel.py web U87`. Works on any domain pack (FL.use)."""
import os, sys, json, math, time, warnings
from multiprocessing import Pool
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL, foldall as FA
OUT = os.path.join(HERE, 'cloud_runs/C446_nodeweb.json')
NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}

# ---------------- W1 web
def web(c):
    nodes = [n.split()[0] for n in c['B'].order if c['B'].wheels.get(n) is not None and hasattr(c['B'].wheels[n], 'fn')]
    ins = {u: set(c['B']._io(c['units'][u])[0]) for u in nodes}; outs = {u: set(c['B']._io(c['units'][u])[1]) for u in nodes}
    adj = {u: set() for u in nodes}; kinds = {}
    for a in nodes:
        for b in nodes:
            if a == b: continue
            if outs[a] & ins[b]: adj[a].add(b); adj[b].add(a); kinds[(a, b)] = 'wire'
            elif ins[a] & ins[b]: adj[a].add(b); kinds.setdefault((a, b), 'shared')
    return nodes, adj, ins, outs, kinds

def rings(adj, n, kmax=9):
    seen = {n}; shell = {n}; R = []
    for k in range(kmax):
        nxt = {m for s in shell for m in adj[s]} - seen
        if not nxt: break
        R.append(sorted(nxt)); seen |= nxt; shell = nxt
    return R

# ---------------- W2 windows (unit evaluated once per grid point; every light of the unit read)
def _unit_scan(args):
    u, inp, Vsub, lights = args
    c = FL.ctx(*FL.LEAD); n = c['units'][u]; w = c['B'].wheels[n]; ins = c['B']._io(n)[0]
    v0 = Vsub[inp]; g, mult = FL.grid(float(v0), name=inp); pts = sorted(set(g) | {float(v0)})
    states = {k: [] for k in lights}
    for v in pts:
        try: o = w.fn(**{i: (v if i == inp else Vsub.get(i)) for i in ins})
        except Exception: o = {}
        for k in lights:
            x = o.get('light_' + k.split(':', 1)[1]); states[k].append(NAME.get(float(x)) if x is not None else None)
    out = {}
    for k, ls in states.items():
        ins_i = [i for i, l in enumerate(ls) if l == 'IN']
        if not ins_i: out[k] = None; continue
        i0 = min(ins_i, key=lambda i: abs(math.log(abs(pts[i]/v0))) if v0 and pts[i]/v0 > 0 else 99 + abs(pts[i] - v0))
        lo = hi = i0
        while lo - 1 in ins_i: lo -= 1
        while hi + 1 in ins_i: hi += 1
        a, b = sorted((pts[lo], pts[hi]))
        out[k] = dict(lo=a, hi=b, open_lo=lo == 0, open_hi=hi == len(pts) - 1, contains_v0=a <= v0 <= b)
    return u, inp, out

def windows(c):
    nodes, adj, ins, outs, kinds = web(c); jobs = []
    for u in nodes:
        lights = [k for k in c['L'] if k.split(':')[0] == u]
        if not lights: continue
        Vsub = {i: c['V'].get(i) for i in ins[u]}
        for i in ins[u]:
            if FL.isnum(c['V'].get(i)): jobs.append((u, i, Vsub, lights))
    with Pool(os.cpu_count()) as P: res = P.map(_unit_scan, jobs, chunksize=2)
    W = {}
    for u, i, out in res:
        for k, w in out.items():
            if w: W.setdefault(i, []).append(dict(light=k, state=c['L'][k], **w))
    return W

# ---------------- W3 / W4 messages and tension
def inter(ws):
    lo = max(w['lo'] for w in ws) if ws else -math.inf; hi = min(w['hi'] for w in ws) if ws else math.inf
    return (lo, hi)

def gap_dec(a, b):
    (alo, ahi), (blo, bhi) = a, b
    if alo <= bhi and blo <= ahi: return 0.0
    x, y = (ahi, blo) if ahi < blo else (bhi, alo)
    if x > 0 and y > 0: return abs(math.log10(y/x))
    return abs(y - x)

def back_push(c, var, window):
    """window on var produced by unit P -> windows on P's numeric inputs (others at lead) whose output lands inside"""
    p = c['prod'].get(var)
    if not p: return {}
    n = c['units'][p]; w = c['B'].wheels[n]; ins = c['B']._io(n)[0]; lo, hi = window; res = {}
    for j in ins:
        v0 = c['V'].get(j)
        if not FL.isnum(v0): continue
        g, _ = FL.grid(float(v0), name=j); ok = []
        for v in sorted(set(g) | {float(v0)}):
            try: x = w.fn(**{i: (v if i == j else c['V'].get(i)) for i in ins}).get(var)
            except Exception: continue
            if x is not None and FL.isnum(x) and lo <= x <= hi: ok.append(v)
        if ok: res[j] = (min(ok), max(ok))
    return res

def forward(c, var, value):
    """what a value of var does to every consumer's lights (IN at lead -> broken?)"""
    broke = []
    for u, n in c['units'].items():
        wh = c['B'].wheels.get(n)
        if wh is None or not hasattr(wh, 'fn') or var not in c['B']._io(n)[0]: continue
        ins = c['B']._io(n)[0]
        try: o = wh.fn(**{i: (value if i == var else c['V'].get(i)) for i in ins})
        except Exception: continue
        for k in [k for k in c['L'] if k.split(':')[0] == u]:
            x = o.get('light_' + k.split(':', 1)[1])
            if x is not None and c['L'][k] == 'IN' and NAME.get(float(x)) != 'IN': broke.append(k)
    return broke

def propagate(c, W, rounds=9):
    state = {}
    for var, ws in W.items():
        hard = [w for w in ws if w['state'] == 'IN']; want = [w for w in ws if w['state'] != 'IN']
        state[var] = dict(hard=inter(hard), want=inter(want) if want else None, hard_from=[w['light'] for w in hard], want_from=[w['light'] for w in want], ring=0, via=None)
    frontier = [v for v, s in state.items() if s['want']]
    for r in range(1, rounds + 1):
        new = []
        for var in frontier:
            s = state[var]
            if not s['want'] or not all(map(math.isfinite, s['want'])): continue
            for j, win in back_push(c, var, s['want']).items():
                t = state.setdefault(j, dict(hard=(-math.inf, math.inf), want=None, hard_from=[], want_from=[], ring=r, via=var))
                prev = t['want']; t['want'] = win if prev is None else (max(prev[0], win[0]), min(prev[1], win[1]))
                t['want_from'] = sorted(set(t['want_from']) | {f'via {var}'}); t.setdefault('ring', r)
                if t['want'] != prev: new.append(j)
        frontier = new
        if not frontier: break
    for var, s in state.items():
        if s['want']:
            s['tension_dec'] = gap_dec(s['want'], s['hard']) if s['want'][0] <= s['want'][1] else float('inf')
            mid = s['want'][0] if not math.isfinite(s['want'][1]) else (s['want'][1] if not math.isfinite(s['want'][0]) else
                  (math.sqrt(s['want'][0]*s['want'][1]) if s['want'][0] > 0 and s['want'][1] > 0 else 0.5*(s['want'][0] + s['want'][1])))
            s['want_mid'] = mid; s['forward_broken'] = forward(c, var, mid) if math.isfinite(mid) else []
    return state

# ---------------- W5 fold at every failing node
def node_folds(c, adj, cycles=2):
    import cubefold as CF
    bad = FA.bad(c['L']); out = {}
    for u in sorted({k.split(':')[0] for k in bad}):
        focus = [k for k in bad if k.split(':')[0] in ({u} | adj.get(u, set()))]
        r = CF.cell_fold(focus, cycles=cycles); out[u] = dict(focus=focus, moves=r['state'], still_failing=r['cell_bad_after'])
    return out

def teeth(c, nodes, adj):
    T = {}
    R = {u: rings(adj, u) for u in nodes[:20]}
    T['T1'] = all(len(set(sum(r, []))) == sum(len(x) for x in r) and (not r or set(r[0]) == adj[u]) for u, r in R.items())
    W = {'x': [dict(light='a', state='IN', lo=1, hi=5), dict(light='b', state='IN', lo=2, hi=9)]}
    st = {v: inter(ws) for v, ws in W.items()}; T['T2'] = st['x'] == (2, 5)
    T['T3'] = abs(gap_dec((1, 2), (20, 30)) - 1.0) < 1e-12
    return T

def run(full=True):
    t0 = time.time(); c = FL.ctx(*FL.LEAD); nodes, adj, ins, outs, kinds = web(c); T = teeth(c, nodes, adj)
    W = windows(c); S = propagate(c, W)
    node = {}
    for u in nodes:
        rs = rings(adj, u)
        reads = sorted(ins[u]); tens = {v: S[v].get('tension_dec') for v in reads if v in S and S[v].get('want') is not None}
        node[u] = dict(rings=rs, n_rings=len(rs), lights={k: v for k, v in c['L'].items() if k.split(':')[0] == u}, tension=tens,
                       max_tension=max([t for t in tens.values() if t is not None] or [0.0]))
    folds = node_folds(c, adj) if full else {}
    try:   # C449 S6: node slots as a node property
        import nodeslot as NSL
        SL = json.load(open(NSL.OUT))['slots'] if FL.DOMAIN is None and os.path.exists(NSL.OUT) else {}
        for k, r in SL.items():
            u = k.split(':')[0]
            if u in node: node[u].setdefault('slots', []).append(dict(light=k, status=r['status'], input=r.get('input'), factor=r.get('factor')))
    except Exception: pass
    R = dict(teeth=T, n_nodes=len(nodes), n_edges=sum(len(a) for a in adj.values())//2, variables={k: v for k, v in S.items()}, nodes=node, node_folds=folds,
             seconds=round(time.time() - t0, 1))
    json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def fmt(x): return 'open' if x is None or (isinstance(x, float) and not math.isfinite(x)) else f'{x:.3g}'

def report(R=None, md='NODE_WEB.md', one=None):
    R = R or json.load(open(OUT))
    L = ["# Node web (C446): every node with rings 1-9, two-way messages, polar tension\n", f"Teeth {R['teeth']}; {R['n_nodes']} nodes, {R['n_edges']} edges; {R['seconds']} s. Requirements, not derivations.\n",
         "## Variables in tension (wanted window by failing lights vs hard window kept by IN lights)", "| variable | wanted (pole in) | hard (pole out) | tension (decades) | ring | wanted by | consumers broken at the wanted value |", "|---|---|---|---|---|---|---|"]
    V = R['variables']; rows = sorted(((k, v) for k, v in V.items() if v.get('want') and (v.get('tension_dec') or 0) > 0), key=lambda kv: -float(kv[1]['tension_dec']))
    for k, v in rows[:40]:
        L.append(f"| {k} | [{fmt(v['want'][0])}, {fmt(v['want'][1])}] | [{fmt(v['hard'][0])}, {fmt(v['hard'][1])}] | {float(v['tension_dec']):.2f} | {v.get('ring')} | {', '.join(v['want_from'][:4])} | {', '.join(v.get('forward_broken', [])[:5]) or '-'} |")
    ok = [k for k, v in V.items() if v.get('want') and (v.get('tension_dec') or 0) == 0]
    L.append(f"\n**Consistent (wanted window overlaps the hard window): {len(ok)} variables** - {', '.join(sorted(ok)[:40])}")
    L.append("\n## Nodes: rings and the largest tension they read")
    for u, n in sorted(R['nodes'].items(), key=lambda kv: -kv[1]['max_tension'])[:30]:
        if one and u != one: continue
        sl = '; '.join(f"{x['light']}: {x['status']}" + (f" {x['input']} x{x['factor']:.3g}" if x.get('factor') else '') for x in n.get('slots', []))
        L.append(f"- {u}: rings {[len(r) for r in n['rings']]} (ring 1: {', '.join(n['rings'][0][:8]) if n['rings'] else '-'}), max tension {n['max_tension']:.2f} dec" + (f"; slots: {sl}" if sl else ''))
    if R.get('node_folds'):
        L.append("\n## Fold at every failing node (cube fold on rings 0-1)")
        for u, f in R['node_folds'].items(): L.append(f"- {u}: moves {f['moves'] or 'none'} -> still failing {len(f['still_failing'])}/{len(f['focus'])}")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'report': print(report())
    elif a and a[0].startswith('U'): R = json.load(open(OUT)); print(json.dumps(R['nodes'].get(a[0]), indent=1, default=str)[:4000])
    else: R = run(full='quick' not in a); print(R['teeth']); print(report(R))
