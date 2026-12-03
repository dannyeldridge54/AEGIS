"""C436 NODEDIALS (PREREG_C436_NODEDIALS): the C434 fold-in extended to each failing node's own dials.
For every failing light: which dials move it, the fold law in that dial, the value that turns it IN, and what that costs the rest of the board.
Labels: a value that turns a light IN is a REQUIREMENT, never a derivation."""
import os, sys, json, math, time, itertools, warnings
import numpy as np
from multiprocessing import Pool
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import fold_in as F
OUT = os.path.join(HERE, 'cloud_runs/C436_nodedials.json')
SKIP = {'W0', 'g_s', 'W0_from'}
_C = None

def core():
    global _C
    if _C is None:
        from sieve import core as CO; _C = CO.Core()
    return _C

def ev(over):
    try: r = core().evaluate(F.CAND, state=dict(F.LEAD, **over))
    except Exception as e: return dict(over=over, err=repr(e)[:160])
    mg = {}
    for k, x in r['residuals'].items():
        if x.get('kind') == 'pull' and x.get('pull') is not None: mg[k] = float(x['pull'])
        elif x.get('margin') is not None: mg[k] = float(x['margin'])
    bad = sum(1 for v in r['scored'].values() if v in ('OUT', 'EDGE'))
    return dict(over=over, lights=r['scored'], margins=mg, bad=bad)

def grid(v0):
    if isinstance(v0, bool): v0 = int(v0)
    if float(v0).is_integer() and 0 <= v0 <= 10: return [float(i) for i in range(0, int(max(3, v0 + 2)) + 1) if i != v0]
    if v0 == 0: return [-1.0, -0.1, -0.01, 0.01, 0.1, 1.0]
    s = math.copysign(1.0, v0); a = abs(v0)
    g = [s*a*10**e for e in (-2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2)]
    if v0 < 0: g.append(a)
    return g

def tiers():
    import ufe_tiers as T; lab = {}
    for name in ('DARK', 'RAILS', 'NATURAL', 'TUNED', 'KNOBS'):
        for k in (getattr(T, name, {}) or {}): lab.setdefault(k, name)
    return lab

def label(d, lab): return lab.get(d, 'KNOB' if d.startswith('knob_') else 'internal')

def law(us, ys):
    us = np.asarray(us, float); ys = np.asarray(ys, float); best = None
    for deg in (0, 1, 2, 3):
        if len(ys) <= deg + 2: break
        X = np.column_stack([us**i for i in range(deg + 1)]); c, *_ = np.linalg.lstsq(X, ys, rcond=None); r = ys - X @ c
        rss = float(r @ r); n = len(ys); b = n*math.log(max(rss/n, 1e-300)) + (deg + 1)*math.log(n)
        if best is None or b < best['bic']: best = dict(deg=deg, coef=c.tolist(), bic=b, rms=math.sqrt(rss/n))
    return best

def teeth(base, scans):
    def moves(d, L):
        ys = [s['margins'].get(L) for s in scans.get(d, []) if 'margins' in s]; y0 = base['margins'].get(L)
        return any(y is not None and y0 is not None and abs(y - y0) > max(0.01*abs(y0), 1e-6) for y in ys)
    t3 = ev({'zz_fake_dial_c436': 7.0}); same = t3.get('margins') == base['margins']
    return dict(T1=moves('knob_S8', 'U48:lensing_S8_DES'), T2=not moves('chi', 'U48:lensing_S8_DES'), T3=same)

def run():
    t0 = time.time(); base = ev({}); lab = tiers()
    dials = core().evaluate(F.CAND, state=dict(F.LEAD))['dials']
    num = {k: float(v) for k, v in dials.items() if k not in SKIP and isinstance(v, (int, float)) and math.isfinite(float(v))}
    skipped = sorted(k for k in dials if k not in num and k not in SKIP)
    jobs = [{d: v} for d, v0 in num.items() for v in grid(v0)]
    with Pool(os.cpu_count()) as P: res = P.map(ev, jobs, chunksize=16)
    scans = {}
    for j, r in zip(jobs, res): scans.setdefault(next(iter(j)), []).append(r)
    T = teeth(base, scans)
    R = dict(lead_bad=base['bad'], teeth=T, n_dials=len(num), skipped=skipped, n_evals=len(jobs), lights={})
    if not all(T.values()): R['stopped'] = 'teeth failed'; json.dump(R, open(OUT, 'w'), indent=1, default=str); return R
    fail = sorted(k for k, v in base['lights'].items() if v in ('OUT', 'EDGE'))
    for L in fail:
        y0 = base['margins'].get(L); rec = dict(lead=base['lights'][L], lead_margin=y0, movers=[])
        for d, sc in scans.items():
            pts = [(s['over'][d], s['margins'].get(L), s['lights'].get(L), s['bad']) for s in sc if 'margins' in s]
            if y0 is None or not any(m is not None and abs(m - y0) > max(0.01*abs(y0), 1e-6) for _, m, _, _ in pts): continue
            v0 = num[d]; logu = v0 != 0 and all(v/v0 > 0 for v, *_ in pts)
            us = [math.log(v/v0) if logu else v for v, m, *_ in pts if m is not None] + [0.0 if logu else v0]
            ys = [m for v, m, *_ in pts if m is not None] + [y0]
            ins = [(v, bad) for v, m, l, bad in pts if l == 'IN']
            best_in = min(ins, key=lambda t: (t[1], abs(math.log(abs(t[0]/v0))) if v0 and t[0] and t[0]/v0 > 0 else 99)) if ins else None
            rec['movers'].append(dict(dial=d, tier=label(d, lab), v0=v0, swing=float(max(ys) - min(ys)), law=law(us, ys), var='ln(v/v0)' if logu else 'v',
                                      turns_IN_at=best_in[0] if best_in else None, board_net=(best_in[1] - base['bad']) if best_in else None,
                                      scan=[(v, m, l) for v, m, l, _ in pts]))
        rec['movers'].sort(key=lambda m: -m['swing'])
        fix = [m for m in rec['movers'] if m['turns_IN_at'] is not None and m['board_net'] <= 0]
        cls = 'NO-SINGLE-DIAL'
        if any(m['tier'] not in ('KNOBS', 'KNOB', 'TUNED') for m in fix): cls = 'FIX-DERIVED'
        elif any(m['tier'] == 'TUNED' for m in fix): cls = 'FIX-TUNED'
        elif fix: cls = 'FIX-KNOB'
        elif any(m['turns_IN_at'] is not None for m in rec['movers']): cls = 'FIX-BREAKS-OTHERS'
        rec['class'] = cls; rec['fixers'] = [dict(dial=m['dial'], tier=m['tier'], v0=m['v0'], at=m['turns_IN_at'], board_net=m['board_net']) for m in fix]
        R['lights'][L] = rec
    pj = []
    for L, rec in R['lights'].items():
        if rec['class'] in ('NO-SINGLE-DIAL', 'FIX-BREAKS-OTHERS'):
            top = [m['dial'] for m in rec['movers'][:4]]
            for a, b in itertools.combinations(top, 2):
                for va in grid(num[a]):
                    for vb in grid(num[b]): pj.append((L, {a: va, b: vb}))
    if pj:
        with Pool(os.cpu_count()) as P: pr = P.map(ev, [o for _, o in pj], chunksize=16)
        for (L, o), r in zip(pj, pr):
            if 'lights' in r and r['lights'].get(L) == 'IN':
                R['lights'][L].setdefault('pair_fixes', []).append(dict(over=o, board_net=r['bad'] - base['bad']))
        for L in R['lights']:
            pf = R['lights'][L].get('pair_fixes')
            if pf: pf.sort(key=lambda x: x['board_net']); R['lights'][L]['pair_fixes'] = pf[:5]
        R['n_pair_evals'] = len(pj)
    R['seconds'] = round(time.time() - t0, 1); json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def report(R=None, md='NODE_DIALS.md'):
    R = R or json.load(open(OUT)); L = [f"# Node dials (C436): the fold-in on each failing node's own dials\n",
        f"Teeth {R['teeth']}; lead OUT+EDGE {R['lead_bad']}; {R['n_dials']} dials, {R['n_evals']} single + {R.get('n_pair_evals', 0)} pair evaluations, {R.get('seconds')} s.",
        "A value that turns a light IN is a REQUIREMENT, not a derivation. board net = change in OUT+EDGE count (negative = net gain).\n",
        "| light | class | movers | best fixers (dial [tier] lead -> needed, board net) |", "|---|---|---|---|"]
    from collections import Counter
    for k, r in R['lights'].items():
        fx = '; '.join(f"{f['dial']} [{f['tier']}] {f['v0']:.3g} -> {f['at']:.3g} ({f['board_net']:+d})" for f in sorted(r['fixers'], key=lambda f: f['board_net'])[:3])
        if not fx and r.get('pair_fixes'): fx = 'pair: ' + '; '.join(f"{p['over']} ({p['board_net']:+d})" for p in r['pair_fixes'][:2])
        L.append(f"| {k} | {r['class']} | {', '.join(m['dial'] for m in r['movers'][:5]) or '-'} | {fx or '-'} |")
    L.append('\nClasses: ' + str(dict(Counter(r['class'] for r in R['lights'].values()))))
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    if sys.argv[1:] == ['report']: print(report())
    else: R = run(); print(R['teeth'], R.get('stopped', '')); print(report(R))

# ---------------- S5 node-local fold (DEVIATIONS D1-D2)
def grid_local(v0, step=0.25):
    if isinstance(v0, bool): v0 = int(v0)
    if float(v0).is_integer() and 0 <= v0 <= 10 and v0 in (0, 1, 2, 3): return [float(i) for i in range(0, int(max(3, v0 + 2)) + 1) if i != v0]
    if v0 == 0: return [s*x for s in (1, -1) for x in (1e-3, 1e-2, 0.1, 1.0, 10.0)]
    s = math.copysign(1.0, v0); a = abs(v0); es = np.arange(-3, 3 + 1e-9, step)
    g = [s*a*10**e for e in es if abs(e) > 1e-12]
    if v0 < 0: g.append(a)
    return g

def node_local():
    import field as FD, ufe_engine as UE, wheel as WH
    g, d, der, src, where, Fc = FD.wire(UE.LEAD_CAND, over=dict(W0=3.789, g_s=0.1065, W0_from='flux'))
    L0, o = WH._lights(g, d); B = g['B']
    L = FD.spin_field(UE.LEAD_CAND, quiet=True, over=dict(W0=3.789, g_s=0.1065, W0_from='flux'))['L']   # na-filtered board (151 lights)
    V = dict(B.spin()['values'])
    producer = {}
    for n in B.order:
        ins, outs = B._io(n)
        for x in outs: producer.setdefault(x, n.split()[0])
    NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}; R = {}
    fail = sorted(k for k, v in L.items() if v in ('OUT', 'EDGE'))
    units = {n.split()[0]: n for n in B.order}
    for key in fail:
        u, lt = key.split(':', 1); n = units.get(u); w = B.wheels.get(n)
        if w is None or not hasattr(w, 'fn'): R[key] = dict(error='no engine unit'); continue
        ins, _ = B._io(n)
        def call(over):
            try:
                out = w.fn(**{i: over.get(i, V.get(i)) for i in ins}); x = out.get('light_' + lt)
                return NAME.get(float(x)) if x is not None else None
            except Exception: return 'ERR'
        base = call({}); rec = dict(lead=L[key], unit_reproduces=base, inputs=[])
        for i in ins:
            v0 = V.get(i)
            if not isinstance(v0, (int, float)) or isinstance(v0, bool) and False or not math.isfinite(float(v0)): continue
            v0 = float(v0); pts = [(v, call({i: v})) for v in grid_local(v0)]
            flips = [p for p in pts if p[1] != base]
            role = ('upstream:' + producer[i]) if i in producer and producer[i] != u else str(where.get(i, 'dial'))
            ins_in = [v for v, l in pts if l == 'IN']
            need = min(ins_in, key=lambda v: abs(math.log(abs(v/v0))) if v0 and v/v0 > 0 else 99 + abs(v)) if ins_in else None
            rec['inputs'].append(dict(input=i, role=role, v0=v0, needed=need, factor=(need/v0 if need is not None and v0 else None), n_flips=len(flips),
                                      lights=[l for _, l in pts]))
        fixers = [x for x in rec['inputs'] if x['needed'] is not None]
        if any(x['role'].startswith('upstream:') for x in fixers): cls = 'NODE-FIXABLE-UPSTREAM'
        elif any('knob' in x['role'].lower() or x['input'].startswith('knob_') for x in fixers) and not any(not (x['input'].startswith('knob_') or 'knob' in x['role'].lower()) for x in fixers): cls = 'NODE-FIXABLE-KNOB'
        elif fixers: cls = 'NODE-FIXABLE-DIAL'
        else:
            cls = 'NODE-STUCK'; top = sorted(rec['inputs'], key=lambda x: -x['n_flips'])[:2]
            if len(top) == 2:
                a, b = top[0], top[1]; hits = []
                for va in grid_local(a['v0'], 0.5):
                    for vb in grid_local(b['v0'], 0.5):
                        if call({a['input']: va, b['input']: vb}) == 'IN': hits.append({a['input']: va, b['input']: vb})
                rec['pair'] = dict(inputs=[a['input'], b['input']], hits=hits[:5], n_hits=len(hits))
                if hits: cls = 'NODE-FIXABLE-PAIR'
        rec['class'] = cls; R[key] = rec
    return R

def report_local(R, md='NODE_DIALS.md'):
    L = ['\n## S5 node-local fold (DEVIATIONS D1-D2): each failing light\'s own unit, one input at a time\n',
         '| light | class | inputs that turn it IN: input [role] lead -> needed (x factor) |', '|---|---|---|']
    from collections import Counter
    for k, r in R.items():
        if 'error' in r: L.append(f'| {k} | {r["error"]} | |'); continue
        fx = '; '.join(f"{x['input']} [{x['role']}] {x['v0']:.3g} -> {x['needed']:.3g} (x{x['factor']:.3g})" if x['factor'] else f"{x['input']} [{x['role']}] {x['v0']:.3g} -> {x['needed']:.3g}"
                       for x in sorted([x for x in r['inputs'] if x['needed'] is not None], key=lambda x: abs(math.log(abs(x['factor']))) if x['factor'] and x['factor'] > 0 else 99)[:4])
        if not fx and r.get('pair'): fx = f"pair {r['pair']['inputs']}: {r['pair']['n_hits']} hits, e.g. {r['pair']['hits'][:1]}"
        L.append(f"| {k} | {r['class']}{'' if r['unit_reproduces'] == r['lead'] else ' (unit gives ' + str(r['unit_reproduces']) + ')'} | {fx or '-'} |")
    L.append('\nS5 classes: ' + str(dict(Counter(r.get('class', 'error') for r in R.values()))))
    open(os.path.join(HERE, md), 'a').write('\n'.join(L) + '\n')
