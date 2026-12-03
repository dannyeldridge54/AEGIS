"""C442 SIMPLIFOLD (PREREG_C442_SIMPLIFOLD): simplification as the last stage of the folding mechanism.
Residue lights under the requirement state -> coupling graph -> hubs + ingredients (one missing piece each); requirement moves -> sectors.
Engine: `python wheel.py simplifold`. Grouping only, never a derivation."""
import os, sys, json, math, time, warnings
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL, foldall as FA
OUT = os.path.join(HERE, 'cloud_runs/C442_simplifold.json')
PP = os.path.join(HERE, 'cloud_runs/C440_pairpress.json')

def grid(v):
    if float(v).is_integer() and 0 <= v <= 10: return [float(i) for i in range(0, int(max(3, v + 2)) + 1)]   # C447 D2
    if abs(v) < 1e-6: return [s*x for s in (1, -1) for x in (1e-3, 1e-2, 0.03, 0.1, 0.3, 1.0, 3.0)]   # C444 ZEROGRID
    return [v*10**e for e in np.arange(-3, 3 + 1e-9, 0.25)]

def edges(residue, V):
    c0 = FL.ctx(*FL.LEAD); c = dict(c0, V=V); E = {}
    for f in residue:
        base = FL.call(c, f); E[f] = set()
        for j in FL.inputs(c, f):
            v = V.get(j)
            if not FL.isnum(v): continue
            if any(FL.call(c, f, {j: x}) not in (base, None, 'ERR') for x in grid(float(v))): E[f].add(j)
    return E

class UF:
    def __init__(s, xs): s.p = {x: x for x in xs}
    def f(s, x):
        while s.p[x] != x: s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def u(s, a, b): s.p[s.f(a)] = s.f(b)

def read_edges(residue, V):
    c0 = FL.ctx(*FL.LEAD); E = {}
    for f in residue:
        E[f] = {j for j in FL.inputs(c0, f) if FL.isnum(V.get(j)) and FA.role(c0, j) not in ('DATA', 'KNOB')}
    return E

def ingredients(residue, E, hub_min=4):
    unit = lambda k: k.split(':')[0]
    reach = {}
    for f, js in E.items():
        for j in js: reach.setdefault(j, set()).add(unit(f))
    hubs = sorted(j for j, us in reach.items() if len(us) >= hub_min)
    U = UF(residue)
    for a in residue:
        for b in residue:
            if a < b and (unit(a) == unit(b) or (E[a] & E[b]) - set(hubs)): U.u(a, b)
    comp = {}
    for f in residue: comp.setdefault(U.f(f), []).append(f)
    return hubs, sorted((sorted(v) for v in comp.values()), key=lambda v: (-len(v), v[0]))

def sectors(state):
    c = FL.ctx(*FL.LEAD); readers = {}
    for n in c['B'].order:
        if c['B'].wheels.get(n) is None: continue
        for i in c['B']._io(n)[0]: readers.setdefault(i, set()).add(n.split()[0])
    ks = list(state); U = UF(ks)
    for a in ks:
        for b in ks:
            if a < b and readers.get(a, set()) & readers.get(b, set()): U.u(a, b)
    comp = {}
    for k in ks: comp.setdefault(U.f(k), []).append(k)
    return [dict(moves=sorted(v), units=sorted(set().union(*[readers.get(x, set()) for x in v]))) for v in comp.values()]

def teeth(residue, E, ings):
    T = {}; where = {f: i for i, g in enumerate(ings) for f in g}
    byu = {}
    for f in residue: byu.setdefault(f.split(':')[0], []).append(f)
    T['T1'] = all(len({where[f] for f in fs}) == 1 for fs in byu.values())
    E2 = dict(E, **{'U999:planted': set()}); h2, i2 = ingredients(residue + ['U999:planted'], E2)
    T['T2'] = ['U999:planted'] in i2
    return T

def run():
    t0 = time.time(); PPR = json.load(open(PP)); state = PPR['state']; residue = sorted(PPR['residue'])
    _, V = FA.spin_state(state); E = edges(residue, V); hubs, ings = ingredients(residue, E)
    T = teeth(residue, E, ings); T['T3'] = bool(hubs) or 'no hub'
    try:
        import ufe_simplify as US; blk = US.block
    except Exception: blk = lambda k: None
    try: eft = {k: v.get('cls') for k, v in json.load(open(os.path.join(HERE, 'cloud_runs/C441_eft.json')))['UFE']['lights'].items()}
    except Exception: eft = {}
    try:
        CF = json.load(open(os.path.join(HERE, 'cloud_runs/C438_conflictfold.json')))['conflicts']
        conf = {k: v['status'] for k, v in CF.items()}
    except Exception: conf = {}
    rows = []
    for g in ings:
        ins = sorted(set().union(*[E[f] for f in g]) - set(hubs))
        rows.append(dict(lights=g, units=sorted({f.split(':')[0] for f in g}), inputs=ins, eft={f: eft.get(f) for f in g},
                         blocks=sorted({str(blk(f)) for f in g if blk(f)}), conflicts={f: conf[f] for f in g if f in conf},
                         state_moves=sorted(k for k in state if k in ins), isolated=not ins))
    sec = sectors(state)
    ER = read_edges(residue, V); hubsR, ingsR = ingredients(residue, ER); TR = teeth(residue, ER, ingsR)
    rowsR = []
    for g in ingsR:
        ins = sorted(set().union(*[ER[f] for f in g]) - set(hubsR))
        rowsR.append(dict(lights=g, units=sorted({f.split(':')[0] for f in g}), shared_inputs=ins, eft={f: eft.get(f) for f in g},
                          blocks=sorted({str(blk(f)) for f in g if blk(f)}), conflicts={f: conf[f] for f in g if f in conf}, state_moves=sorted(k for k in state if k in ins)))
    T['T1_read'] = TR['T1']; T['T2_read'] = TR['T2']
    R = dict(teeth=T, residue=residue, n_residue=len(residue), hubs=hubs, hub_reach={j: sorted({f.split(':')[0] for f in residue if j in E[f]}) for j in hubs},
             ingredients=rows, n_ingredients=len(rows), read_hubs=hubsR, read_hub_reach={j: sorted({f.split(':')[0] for f in residue if j in ER[f]}) for j in hubsR},
             read_ingredients=rowsR, n_read_ingredients=len(rowsR), state=state, sectors=sec, n_moves=len(state), n_sectors=len(sec), seconds=round(time.time() - t0, 1))
    json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def report(R=None, md='SIMPLIFOLD.md'):
    R = R or json.load(open(OUT))
    L = ["# Simplifold (C442): the folded residue reduced to its missing ingredients\n", f"Teeth {R['teeth']}; {R['seconds']} s. Grouping only - nothing here is derived.\n",
         f"**Headline (READ graph): residue {R['n_residue']} lights -> {R['n_read_ingredients']} ingredients + {len(R['read_hubs'])} hubs. Requirement moves {R['n_moves']} -> {R['n_sectors']} sectors.**",
         f"Fixability view (FLIP graph): {R['n_ingredients']} groups, {sum(1 for r in R['ingredients'] if r['isolated'])} formula-level isolates.\n",
         "## READ graph: hubs (inputs read by residue lights in 4+ units)"] + [f"- {j}: {', '.join(R['read_hub_reach'][j])}" for j in R['read_hubs']] + [
         "\n## READ graph ingredients (shared non-hub inputs = shared missing physics)\n| # | lights | units | shared inputs | EFT | C430 block | conflict | state moves |\n|---|---|---|---|---|---|---|---|"] + [
         f"| {i} | {', '.join(r['lights'])} | {', '.join(r['units'])} | {', '.join(r['shared_inputs'][:10])} | {', '.join(sorted({str(v) for v in r['eft'].values() if v})) or '-'} | {', '.join(r['blocks']) or '-'} | {r['conflicts'] or '-'} | {', '.join(r['state_moves']) or '-'} |" for i, r in enumerate(R['read_ingredients'], 1)] + [
         "\n# FLIP graph (fixability view)",
         "## Hubs (centre quantities that move lights in 4+ units)"]
    for j in R['hubs']: L.append(f"- {j}: moves {', '.join(R['hub_reach'][j])}")
    L.append("\n## Ingredients (each = one missing piece of physics)\n| # | lights | units | own inputs | EFT class | C430 block | conflict |\n|---|---|---|---|---|---|---|")
    for i, r in enumerate(R['ingredients'], 1):
        ef = sorted({str(v) for v in r['eft'].values() if v})
        L.append(f"| {i} | {', '.join(r['lights'])} | {', '.join(r['units'])} | {', '.join(r['inputs'][:8]) or '(none: formula-level)'} | {', '.join(ef) or '-'} | {', '.join(r['blocks']) or '-'} | {r['conflicts'] or '-'} |")
    L.append("\n## Requirement-state sectors (moves read by a common unit)")
    for s in R['sectors']: L.append(f"- {', '.join(s['moves'])}  (units: {', '.join(s['units'][:8])})")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    if sys.argv[1:] == ['report']: print(report())
    else: R = run(); print(R['teeth']); print(report(R))
