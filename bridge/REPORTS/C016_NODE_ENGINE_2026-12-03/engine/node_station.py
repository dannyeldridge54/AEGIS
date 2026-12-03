"""C432 node stations: every board unit as a filtration station (PREREG_C432_STATIONS).
S1 lens/perturb (elasticities, fragility) -> S2 fit (IN bands, wants, RIGID) -> S3 derive (ledger role of each want) ->
S4 perspectives/knot (every consumer of an input seen together) -> S5 simplify (vortex / small-number lens with a null).
Local cuts: one unit, one input moved, everything else held at the board's spun values."""
import os, sys, json, math, time, warnings
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
BASE = dict(W0=3.789, g_s=0.1065, W0_from='flux')
GRID = 10.0**np.linspace(-3, 3, 49)
NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
_S = {}

def _num(v):
    try: f = float(v); return f if math.isfinite(f) else None
    except Exception: return None

def load(cand=None):
    if _S: return _S
    import field as FD, ufe_engine as UE, wheel as WH
    cand = cand or UE.LEAD_CAND
    g, d, der, src, where, F = FD.wire(cand, over=dict(BASE))
    L, _ = WH._lights(g, d); B = g['B']
    cwd = os.getcwd(); os.chdir(WH.REPO)
    try: vals = B.spin()['values']
    finally: os.chdir(cwd)
    na = set(WH.CFG.get('applies', {}).get(F['source']['type'], {}).get('na', [])) | set(F.get('na', []))
    units = {}
    for n in B.order:
        w = B.wheels.get(n)
        if w is None or not hasattr(w, 'fn'): continue
        units[n.split()[0]] = w
    _S.update(g=g, B=B, vals=vals, L={k: v for k, v in L.items() if k not in na}, where=where, units=units, repo=WH.REPO); return _S

def ev(u, over=None):
    S = load(); w = S['units'][u]; v = S['vals']; over = over or {}
    cwd = os.getcwd(); os.chdir(S['repo'])
    try: r = w.fn(**{i: over.get(i, v.get(i)) for i in w.inputs})
    except Exception: return None
    finally: os.chdir(cwd)
    return r if isinstance(r, dict) else None

def lights(r, u):
    if r is None: return None
    S = load(); out = {}
    for k, x in r.items():
        if k.startswith('light_'):
            key = f'{u}:{k[6:]}'
            if key in S['L']:
                f = _num(x); out[key] = NAME.get(f, 'ERR') if f is not None else 'ERR'
    return out

def categorical():
    S = load()
    if 'cat' not in S:
        D = S['g'].get('DIALS', {})
        S['cat'] = {k for k, v in D.items() if k.endswith('_model') or '1 = on' in str(v[1]) or 'mode' in str(v[1]).lower()} | {'fermion_model'}
    return S['cat']

def numeric_inputs(u):
    S = load(); w = S['units'][u]; out = []; cat = categorical() if 'g' in S else set()
    for i in w.inputs:
        if i in cat: continue
        f = _num(S['vals'].get(i))
        if f is not None and f != 0.0: out.append((i, f))
    return out

# ---------------- S1 lens / perturb
def s1(u, h=1e-3):
    base = ev(u); bl = lights(base, u)
    if base is None: return dict(error='unit does not evaluate locally')
    el, frag = {}, {}
    for i, x in numeric_inputs(u):
        rp, rm = ev(u, {i: x*(1 + h)}), ev(u, {i: x*(1 - h)})
        if rp and rm:
            for k in base:
                if k.startswith('light_'): continue
                a, b = _num(rp.get(k)), _num(rm.get(k))
                if a and b and a*b > 0:
                    e = (math.log(abs(a)) - math.log(abs(b)))/(math.log(1 + h) - math.log(1 - h))
                    if abs(e) > 1e-6: el.setdefault(i, {})[k] = round(e, 6)
        for tag, fac in (('+10%', 1.1), ('-10%', 1/1.1), ('x3', 3.0), ('/3', 1/3)):
            lt = lights(ev(u, {i: x*fac}), u) or {}
            fl = {k: f'{bl[k]}->{v}' for k, v in lt.items() if k in bl and v != bl[k]}
            if fl: frag.setdefault(i, {})[tag] = fl
    return dict(lights=bl, elasticity=el, fragility=frag)

# ---------------- S2 fit + S4 knot (one grid per (input, consumer))
def grid_table(i, u):
    S = load(); x = _num(S['vals'].get(i)); tab = []
    for f in GRID: tab.append(lights(ev(u, {i: x*f}), u) or {})
    return tab

def bands(col):
    """contiguous IN runs on the grid -> list of (lo_factor, hi_factor)"""
    out, st = [], None
    for j, s in enumerate(col + ['x']):
        if s == 'IN' and st is None: st = j
        if s != 'IN' and st is not None: out.append((float(GRID[st]), float(GRID[j - 1]))); st = None
    return out

def refine_edge(i, u, key, f_in, f_out, it=24):
    S = load(); x = _num(S['vals'].get(i)); a, b = math.log(f_in), math.log(f_out)
    for _ in range(it):
        m = 0.5*(a + b); s = (lights(ev(u, {i: x*math.exp(m)}), u) or {}).get(key)
        if s == 'IN': a = m
        else: b = m
    return math.exp(0.5*(a + b))

def want(i, u, key, tab):
    col = [t.get(key, 'ERR') for t in tab]
    if 'IN' not in col: return None
    j0 = int(np.argmin(abs(np.log10(GRID)))); js = [j for j, s in enumerate(col) if s == 'IN']
    j = min(js, key=lambda k: abs(k - j0))
    # refine the edge nearest the current value (between the IN point and its neighbour toward the current value)
    nb = j - 1 if j > j0 else j + 1
    f = refine_edge(i, u, key, GRID[j], GRID[nb]) if 0 <= nb < len(GRID) and col[nb] != 'IN' else float(GRID[j])
    return dict(factor=f, direction='up' if f > 1 else 'down', dex=round(math.log10(f), 3), bands=bands(col))

# ---------------- S5 simplify (vortex / small numbers) with a null
PHI = (1 + 5**0.5)/2
def _forms():
    F = {}
    for p in range(1, 13):
        for q in range(1, 13): F.setdefault(p/q, f'{p}/{q}')
    for k in range(-4, 5):
        if k: F.setdefault(math.pi**k, f'pi^{k}'); F.setdefault(PHI**k, f'phi^{k}')
    for a in range(-4, 5):
        for b in range(-4, 5): F.setdefault(2.0**a*3.0**b, f'2^{a} 3^{b}')
    return np.array(list(F)), list(F.values())
FV, FN = _forms()

def simplest(f):
    """reduce f by powers of 10 into [0.1, 10) first? No: test f itself and its mantissa-free log -- f is a ratio, test directly"""
    d = np.abs(np.log(FV) - math.log(f)); k = int(np.argmin(d)); return FN[k], float(FV[k]), float(d[k])

def dr(n, base):
    n = int(round(n));  return 0 if n == 0 else 1 + (n - 1) % (base - 1)

def null_prec(lo=1e-3, hi=1e3, n=20000, seed=4320):
    r = np.random.default_rng(seed); xs = np.exp(r.uniform(math.log(lo), math.log(hi), n))
    return np.sort(np.min(np.abs(np.log(FV)[None, :] - np.log(xs)[:, None]), axis=1))
_NULL = None
def s5(f):
    global _NULL
    if _NULL is None: _NULL = null_prec()
    name, v, prec = simplest(f); p = float(np.searchsorted(_NULL, prec)/len(_NULL))
    return dict(form=name, value=v, rel=round(math.exp(prec) - 1, 6), p_null=round(p, 4), lens_hit=p < 0.01,
                dr9=dr(f*1000, 10), dr12=dr(f*1000, 12))   # digital root of the factor's first digits, base 10 (vortex 9) and base 12

# ---------------- S6 twist ring (satellite of every station: the twisting of its links, outwards)
def wiring(G):
    """G: {u: dict(inputs=[...], el={i: {o: e}}, lights=[...])}, plus optional manual wires [(srcU, out, dstU, inp)] in G['_wires'].
    returns consumers: {(u, out): [(v, inp)]}"""
    cons = {}
    for u, d in G.items():
        if u.startswith('_'): continue
        outs = {o for m in d['el'].values() for o in m}
        for o in outs:
            for v, e in G.items():
                if not v.startswith('_') and v != u and o in e['inputs']: cons.setdefault((u, o), []).append((v, o))
    for (a, o, b, i) in G.get('_wires', []):
        if a in G and b in G: cons.setdefault((a, o), []).append((b, i))
    return cons

def ring(G, A, cons=None, depth=3, cut=1e-3, keep=20):
    cons = cons or wiring(G); paths, loops = [], []
    def walk(u, i, gain, wind, chain, sgn):
        for o, e in G[u]['el'].get(i, {}).items():
            g2 = gain*e
            if abs(g2) < cut: continue
            w2 = wind + (1 if (e < 0) else 0)
            for v, inp in cons.get((u, o), []):
                ch = chain + [f'{u}.{o}>{v}']
                if v == A: loops.append(dict(path=ch, gain=g2, handed='reinforcing' if g2 > 0 else 'restoring', runaway=abs(g2) > 1)); continue
                paths.append(dict(path=ch, gain=g2, winding=w2, lights=G[v]['lights']))
                if len(chain) + 1 < depth: walk(v, inp, g2, w2, ch, sgn)
    for i in G[A]['el']: walk(A, i, 1.0, 0, [f'{A}<{i}'], 1)
    lit = [p for p in paths if p['lights']]
    S = dict(reach_units=len({p['path'][-1].split('>')[-1] for p in paths}), reach_lights=len({l for p in lit for l in p['lights']}),
             drive=round(sum(abs(p['gain']) for p in lit), 6), reversed_share=round(sum(p['winding'] % 2 for p in paths)/len(paths), 3) if paths else None,
             loops=len(loops), runaway_loops=sum(l['runaway'] for l in loops))
    lit.sort(key=lambda p: -abs(p['gain']))
    return dict(summary=S, top=[dict(p, gain=round(p['gain'], 6)) for p in lit[:keep]], loops=loops[:keep])

def centre_gears(masters=('W0', 'g_s', 'p'), h=1e-3):
    """D3: elasticity of every string-derived dial w.r.t. each master (field.wire only)"""
    import field as FD, ufe_engine as UE
    _, d0, *_ = FD.wire(UE.LEAD_CAND, over=dict(BASE)); out = {}
    for m in masters:
        x = BASE.get(m) if m in BASE else d0.get(m, d0.get('visible_p'))
        x = _num(x)
        if not x: continue
        dd = []
        for s in (1 + h, 1 - h):
            _, d1, *_ = FD.wire(UE.LEAD_CAND, over=dict(BASE, **{m: x*s})); dd.append(d1)
        for k in d0:
            a, b = _num(dd[0].get(k)), _num(dd[1].get(k))
            if a and b and a*b > 0 and _num(d0.get(k)):
                e = (math.log(abs(a)) - math.log(abs(b)))/(math.log(1 + h) - math.log(1 - h))
                if abs(e) > 1e-6: out.setdefault(m, {})[k] = round(e, 6)
    return out

def shared_ring(R, gears):
    """D3: neighbours through shared access points; co/counter-rotation; centre chain gain"""
    U = R['units']; readers = {}
    for u, d in U.items():
        for i in d['s1'].get('elasticity', {}): readers.setdefault(i, []).append(u)
    def dom(u, i):
        m = U[u]['s1']['elasticity'].get(i, {});
        return max(m.values(), key=abs) if m else 0.0
    out = {}
    for u, d in U.items():
        el = d['s1'].get('elasticity', {}); nb, counter, chains = set(), 0, []
        for i in el:
            a = dom(u, i)
            for v in readers.get(i, []):
                if v == u: continue
                nb.add(v); b = dom(v, i)
                if a*b < 0: counter += 1
            for m, gm in gears.items():
                if i in gm: chains.append((m, i, gm[i]*a))
        pairs = sum(len([v for v in readers.get(i, []) if v != u]) for i in el)
        best = max(chains, key=lambda c: abs(c[2])) if chains else None
        out[u] = dict(access_points=len(el), neighbours=len(nb), counter_share=round(counter/pairs, 3) if pairs else None,
                      centre_gear=dict(master=best[0], via=best[1], gain=round(best[2], 4)) if best else None)
    return out

def board_graph(R):
    S = load(); G = {}
    for u, d in R['units'].items():
        G[u] = dict(inputs=d['inputs'], el=d['s1'].get('elasticity', {}), lights=sorted((d['s1'].get('lights') or {}).keys()))
    G['_wires'] = [(w['src'].split()[0], w['out'], w['dst'].split()[0], w['inp']) for w in getattr(S['B'], 'wires', []) if isinstance(w, dict) and {'src', 'out', 'dst', 'inp'} <= set(w)]
    return G

def teeth_twist():
    G = dict(A=dict(inputs=['x'], el={'x': {'y': 2.0}}, lights=[]), B=dict(inputs=['y'], el={'y': {'z': -3.0}}, lights=['B:z']),
             C=dict(inputs=['z'], el={}, lights=[]))
    r = ring(G, 'A'); p = [q for q in r['top'] if q['path'][-1].endswith('>B')][0]
    ok_chain = abs(p['gain'] - 2.0) < 1e-12 and p['winding'] == 0
    G2 = dict(A=dict(inputs=['x'], el={'x': {'y': 2.0}}, lights=['A:l']), B=dict(inputs=['y'], el={'y': {'z': -3.0}}, lights=['B:z']),
              C=dict(inputs=['z'], el={'z': {'w': 1.0}}, lights=['C:w']))
    c = [q for q in ring(G2, 'A')['top'] if q['path'][-1].endswith('>C')][0]; ok_chain = ok_chain and abs(c['gain'] + 6) < 1e-12 and c['winding'] == 1
    G3 = dict(A=dict(inputs=['x'], el={'x': {'y': 2.0}}, lights=['A:l']), B=dict(inputs=['y'], el={'y': {'x': -0.25}}, lights=['B:l']))
    L = ring(G3, 'A')['loops']; ok_loop = len(L) == 1 and abs(L[0]['gain'] + 0.5) < 1e-12 and L[0]['handed'] == 'restoring' and not L[0]['runaway']
    return ok_chain and ok_loop, dict(chain=ok_chain, loop=ok_loop)

# ---------------- driver
def run(out='cloud_runs/C432_stations.json', workers=None):
    S = load(); t0 = time.time(); R = dict(base=dict(OUT=sorted(k for k, v in S['L'].items() if v == 'OUT'), EDGE=sorted(k for k, v in S['L'].items() if v == 'EDGE')))
    R['units'] = {}; R['progress'] = {}
    save = lambda: json.dump(R, open(os.path.join(HERE, out), 'w'), indent=1, default=str)
    us = list(S['units'])
    for n_, u in enumerate(us):                                   # S1 for every unit
        R['units'][u] = dict(inputs=list(S['units'][u].inputs), s1=s1(u))
        R['progress'] = dict(stage='S1', done=n_ + 1, of=len(us), t=round(time.time() - t0)); save()
    bad = {u: [k for k in (R['units'][u]['s1'].get('lights') or {}) if S['L'].get(k) in ('OUT', 'EDGE')] for u in us}
    bad = {u: v for u, v in bad.items() if v}
    X = sorted({i for u in bad for i, _ in numeric_inputs(u)})
    cons = {i: [u for u in us if i in S['units'][u].inputs] for i in X}
    R['knots'] = {}; R['wants'] = {}
    for n_, i in enumerate(X):                                    # S2 + S4 per input, all its consumers
        tabs = {u: grid_table(i, u) for u in cons[i]}
        keep = None
        for u, tab in tabs.items():                               # currently-IN lights of every consumer: the band that keeps them IN
            for key, s in (lights(ev(u), u) or {}).items():
                if s != 'IN': continue
                ins = {j for j, t in enumerate(tab) if t.get(key) == 'IN'}
                keep = ins if keep is None else keep & ins
        keep = keep if keep is not None else set(range(len(GRID)))
        for u in bad:
            if u not in tabs: continue
            for key in bad[u]:
                w = want(i, u, key, tabs[u])
                R['wants'].setdefault(key, {})[i] = w if w else 'RIGID'
                if w:
                    ins = {j for j, t in enumerate(tabs[u]) if t.get(key) == 'IN'}
                    w['role'] = S['where'].get(i, 'internal (unit output)')                       # S3
                    w['compatible_with_IN_consumers'] = bool(ins & keep)
                    w['simplify'] = s5(w['factor'])                                                 # S5
        kb = [GRID[j] for j in sorted(keep)]
        R['knots'][i] = dict(consumers=len(cons[i]), keep_band=[float(min(kb)), float(max(kb))] if kb else None,
                              role=S['where'].get(i, 'internal (unit output)'))
        R['progress'] = dict(stage='S2-S5', done=n_ + 1, of=len(X), input=i, t=round(time.time() - t0)); save()
    # per light: RIGID if no input can flip it; else the cheapest want
    R['verdict'] = {}
    for key, ws in R['wants'].items():
        good = {i: w for i, w in ws.items() if w != 'RIGID'}
        if not good: R['verdict'][key] = 'RIGID (no single input flips it)'; continue
        best = min(good.items(), key=lambda kv: abs(kv[1]['dex']))
        knot = all(not w['compatible_with_IN_consumers'] for w in good.values())
        R['verdict'][key] = dict(best_input=best[0], factor=best[1]['factor'], role=best[1]['role'], knot=knot,
                                 n_inputs_that_flip=len(good), free_inputs=[i for i, w in good.items() if w['compatible_with_IN_consumers']])
    G = board_graph(R); cons = wiring(G); R['rings'] = {}                 # S6 twist ring around every station
    for u in R['units']: R['rings'][u] = ring(G, u, cons)
    R['gears'] = centre_gears(); R['shared'] = shared_ring(R, R['gears'])
    R['progress']['finished'] = round(time.time() - t0); save(); return R

# ---------------- teeth (synthetic units, no board)
def teeth():
    class W_:
        def __init__(s, inputs, fn): s.inputs, s.fn = inputs, fn
    saved = dict(_S); _S.clear()
    _S.update(vals=dict(x=1.0, z=5.0), L={'T1:sq': 'OUT', 'T1:deaf': 'OUT', 'T2:a': 'IN', 'T3:b': 'OUT'}, where=dict(x='master'), repo=os.getcwd(), units=dict(
        T1=W_(['x', 'z'], lambda x, z: dict(y=x*x, light_sq=0.0 if 4 <= x*x <= 9 else 2.0, light_deaf=2.0)),
        T2=W_(['x'], lambda x: dict(light_a=0.0 if x < 1.5 else 2.0)),
        T3=W_(['x'], lambda x: dict(light_b=0.0 if x > 2.5 else 2.0))))
    try:
        e = s1('T1')['elasticity']['x']['y']; ok_el = abs(e - 2) < 1e-6
        tab = grid_table('x', 'T1'); w = want('x', 'T1', 'T1:sq', tab); ok_band = abs(w['factor'] - 2) < 1e-4
        ok_rigid = want('x', 'T1', 'T1:deaf', tab) is None and want('z', 'T1', 'T1:deaf', grid_table('z', 'T1')) is None
        keep = {j for j, t in enumerate(grid_table('x', 'T2')) if t.get('T2:a') == 'IN'}
        ins3 = {j for j, t in enumerate(grid_table('x', 'T3')) if t.get('T3:b') == 'IN'}; ok_knot = not (keep & ins3)
        ok_null = not s5(2.718281828*1.37)['lens_hit'] and s5(math.pi**2)['lens_hit']
    finally: _S.clear(); _S.update(saved)
    res = dict(elasticity=ok_el, band_edge=ok_band, rigid=ok_rigid, knot=ok_knot, null=ok_null)
    return all(res.values()), res

def report(fn='cloud_runs/C432_stations.json', md='NODE_STATIONS.md'):
    R = json.load(open(os.path.join(HERE, fn))); V = R['verdict']; L = []
    rig = sorted(k for k, v in V.items() if isinstance(v, str)); knot = sorted(k for k, v in V.items() if isinstance(v, dict) and v['knot'])
    free = sorted(k for k, v in V.items() if isinstance(v, dict) and not v['knot'])
    L.append('# Node stations (C432) - every board unit as a filtration station\n')
    L.append(f"Lead at the C429 vacuum. OUT {len(R['base']['OUT'])}, EDGE {len(R['base']['EDGE'])}. Stations: {len(R['units'])} units.\n")
    L.append(f'## Verdict per failing light\n- RIGID (no single input flips it - needs structure): {len(rig)}\n- KNOT (flips only by breaking an IN neighbour): {len(knot)}\n- FREE (a single input flips it without breaking a neighbour, locally): {len(free)}\n')
    L.append('| light | state | verdict | best input | factor | role | free inputs |\n|---|---|---|---|---|---|---|')
    for k in sorted(V):
        v = V[k]; st = 'OUT' if k in R['base']['OUT'] else 'EDGE'
        if isinstance(v, str): L.append(f'| {k} | {st} | RIGID | | | | |')
        else: L.append(f"| {k} | {st} | {'KNOT' if v['knot'] else 'FREE'} | {v['best_input']} | {v['factor']:.3g} | {v['role']} | {', '.join(v['free_inputs'][:4])} |")
    L.append('\n## Knot table (each input seen from every consumer)\n| input | role | consumers | band keeping its IN consumers IN (factor) | OUT lights wanting it |\n|---|---|---|---|---|')
    wantby = {}
    for k, ws in R['wants'].items():
        for i, w in ws.items():
            if w != 'RIGID': wantby.setdefault(i, []).append(f"{k.split(':')[1]} x{w['factor']:.2g}")
    for i, kn in sorted(R['knots'].items(), key=lambda kv: -len(wantby.get(kv[0], []))):
        if i in wantby: L.append(f"| {i} | {kn['role']} | {kn['consumers']} | {kn['keep_band']} | {'; '.join(wantby[i][:6])} |")
    hits = [(k, i, w['simplify']) for k, ws in R['wants'].items() for i, w in ws.items() if w != 'RIGID' and w['simplify']['lens_hit']]
    nw = sum(1 for ws in R['wants'].values() for w in ws.values() if w != 'RIGID')
    L.append(f'\n## Simplify lens (vortex / small numbers; LENS only, never evidence)\n{len(hits)} of {nw} want factors beat the null at p < 0.01 (expected by chance ~{0.01*nw:.1f}).')
    for k, i, s in hits[:12]: L.append(f"- {k} via {i}: {s['form']} (rel {s['rel']}, p_null {s['p_null']})")
    fr = {u: d['s1'].get('fragility') for u, d in R['units'].items() if d['s1'].get('fragility')}
    L.append(f'\n## Fragility (lights that flip at +-10% of one input): {sum(1 for u, f in fr.items() for i, t in f.items() if "+10%" in t or "-10%" in t)} input-unit pairs')
    for u, f in fr.items():
        for i, t in f.items():
            for tag in ('+10%', '-10%'):
                if tag in t: L.append(f'- {u} {i} {tag}: {t[tag]}')
    RG = R.get('rings', {})
    if RG:
        L.append('\n## Twist rings (S6; first-order link propagation, LENS only)\n| node | reach units | reach lights | drive | reversed share | loops (runaway) |\n|---|---|---|---|---|---|')
        for u, r in sorted(RG.items(), key=lambda kv: -kv[1]['summary']['drive'])[:25]:
            s = r['summary']; L.append(f"| {u} | {s['reach_units']} | {s['reach_lights']} | {s['drive']:.3g} | {s['reversed_share']} | {s['loops']} ({s['runaway_loops']}) |")
        lp = [(u, l) for u, r in RG.items() for l in r['loops']]
        L.append(f'\nClosed loops: {len(lp)} (restoring {sum(l["handed"] == "restoring" for _, l in lp)}, reinforcing {sum(l["handed"] == "reinforcing" for _, l in lp)}, runaway {sum(l["runaway"] for _, l in lp)})')
        for u, l in sorted(lp, key=lambda t: -abs(t[1]['gain']))[:10]: L.append(f"- {' '.join(l['path'])}: gain {l['gain']:.3g} ({l['handed']})")
    if R.get('gears'):
        L.append('\n## Centre gears (master -> string dial elasticity; |e| = gear ratio, sign = sense)')
        for m, gm in R['gears'].items():
            L.append(f"- {m}: " + ', '.join(f'{k} {v:+.3g}' for k, v in sorted(gm.items(), key=lambda kv: -abs(kv[1]))[:12]))
    if R.get('shared'):
        bad = {k.split(':')[0] for k in R['base']['OUT'] + R['base']['EDGE']}
        L.append('\n## Shared-access rings (nodes carrying OUT/EDGE lights)\n| node | access points | neighbours | counter-rotating share | strongest centre gear |\n|---|---|---|---|---|')
        for u, s in sorted(R['shared'].items(), key=lambda kv: -(abs(kv[1]['centre_gear']['gain']) if kv[1]['centre_gear'] else 0)):
            if u in bad:
                cg = s['centre_gear']; L.append(f"| {u} | {s['access_points']} | {s['neighbours']} | {s['counter_share']} | {(cg['master'] + ' via ' + cg['via'] + ' x' + format(cg['gain'], '+.3g')) if cg else '-'} |")
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'run'
    if c == 'teeth': print(teeth(), teeth_twist())
    elif c == 'report': print(report())
    else: run(); print(report())
