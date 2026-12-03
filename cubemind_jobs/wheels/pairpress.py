"""C440 PAIRPRESS (PREREG_C440_PAIRPRESS): press harder on the requirement-state residue with two-input moves; alternate with single presses until null.
Engine: called by `python wheel.py foldall` (FOLDALL v2). Requirement state only; the lead board is untouched."""
import os, sys, json, math, time, itertools, warnings
import numpy as np
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import foldloop as FL, foldall as FA
OUT = os.path.join(HERE, 'cloud_runs/C440_pairpress.json')
ES = [e for e in np.arange(-3, 3 + 1e-9, 0.5)]

def g13(v, name=None):
    if FL.is_discrete(v, name): return [float(i) for i in range(0, int(max(3, v + 2)) + 1)]   # C447 D3
    if abs(v) < 1e-6: return [0.0] + [s*x for s in (1, -1) for x in (1e-3, 1e-2, 0.03, 0.1, 0.3, 1.0, 3.0)]   # C444 ZEROGRID
    return [v*10**e for e in ES]

def cost(v, v0):
    if abs(v0) < 1e-6 or v == 0 or v/v0 <= 0: return abs(v - v0) + 3.0
    return abs(math.log(v/v0))

NAME = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
def _pair_job(args):
    unit, j, k, V, fails = args
    c = FL.ctx(*FL.LEAD); n = c['units'][unit]; w = c['B'].wheels[n]; ins, _ = c['B']._io(n); best = {}
    for vj in g13(float(V[j]), j):
        for vk in g13(float(V[k]), k):
            try: out = w.fn(**{i: ({j: vj, k: vk}).get(i, V.get(i)) for i in ins})
            except Exception: continue
            cc = cost(vj, V[j]) + cost(vk, V[k])
            for f in fails:
                x = out.get('light_' + f.split(':', 1)[1])
                if x is not None and NAME.get(float(x)) == 'IN' and cc > 0 and (f not in best or cc < best[f][0]): best[f] = (cc, vj, vk)
    return [(f, j, k, b) for f, b in best.items()]

def pair_moves(state, L, V):
    from multiprocessing import Pool
    c0 = FL.ctx(*FL.LEAD); byu = {}
    for f in sorted(FA.bad(L)): byu.setdefault(f.split(':')[0], []).append(f)
    Vs = {k: v for k, v in V.items() if FL.isnum(v) or isinstance(v, (str, bool, int, float))}
    jobs = []
    for u, fails in byu.items():
        n = c0['units'].get(u)
        if not n or not hasattr(c0['B'].wheels[n], 'fn'): continue
        ins = [j for j in c0['B']._io(n)[0] if FL.isnum(V.get(j)) and FA.role(c0, j) not in ('DATA', 'KNOB')]
        jobs += [(u, j, k, Vs, fails) for j, k in itertools.combinations(ins, 2)]
    with Pool(os.cpu_count()) as P: outs = P.map(_pair_job, jobs, chunksize=4)
    moves = {}
    for lst in outs:
        for f, j, k, (cc, vj, vk) in lst:
            key = (j, k, round(vj, 12), round(vk, 12))
            moves.setdefault(key, dict(inputs={j: vj, k: vk}, v0={j: V[j], k: V[k]}, cost=cc, for_lights=[]))['for_lights'].append(f)
    return list(moves.values())

def press_pairs(state, L):
    IN0 = {k for k, v in FL.ctx(*FL.LEAD)['L'].items() if v == 'IN'}; _, V = FA.spin_state(state)
    mv = pair_moves(state, L, V); B0 = FA.bad(L); res = []
    for m in mv:
        Lt, _ = FA.spin_state(dict(state, **m['inputs']))
        if Lt is None: continue
        b = FA.bad(Lt); m.update(net=len(b) - len(B0), fixed=sorted(B0 - b), broke=sorted(b - B0), broke_lead_IN=sorted(IN0 & (b - B0))); res.append(m)
    res.sort(key=lambda m: (m['net'], len(m['broke']), m['cost']))
    cur, Lc, acc = dict(state), L, []
    for m in res:
        if m['net'] >= 0 or m['broke_lead_IN']: continue
        trial = dict(cur, **m['inputs']); Lt, _ = FA.spin_state(trial)
        if Lt is None: continue
        if len(FA.bad(Lt)) < len(FA.bad(Lc)) and not (IN0 & (FA.bad(Lt) - FA.bad(Lc))):
            acc.append(dict(m, traded=sorted(FA.bad(Lt) - FA.bad(Lc)), bad_after=len(FA.bad(Lt)))); cur, Lc = trial, Lt
    return cur, Lc, acc, res

def cycle(state, cycles=6):
    L, _ = FA.spin_state(state); hist = []
    for cyc in range(cycles):
        st1, L1, h1 = FA.foldall(state, rounds=8); single = [a for h in h1 for a in h['accepted']]
        st2, L2, acc2, tried2 = press_pairs(st1, L1)
        hist.append(dict(cycle=cyc, single_accepted=[dict(input=a['input'], value=a['value'], fixed=a['fixed']) for a in single],
                         pair_accepted=[dict(inputs=a['inputs'], fixed=a['fixed'], traded=a['traded']) for a in acc2], n_pair_tried=len(tried2),
                         pair_near_misses=[dict(inputs=m['inputs'], net=m['net'], fixed=m['fixed'], broke=m['broke'][:5]) for m in tried2 if m['fixed'] and m not in acc2][:10],
                         bad_after=len(FA.bad(L2))))
        moved = bool(single or acc2); state, L = st2, L2
        if not moved: break
    return state, L, hist

def teeth():
    c = FL.ctx(*FL.LEAD); T = {}
    one_in = next(k for k, v in c['L'].items() if v == 'IN')
    _, V = FA.spin_state({}); mv = [m for m in pair_moves({}, {one_in: 'IN'}, V)]
    T['T1'] = not mv
    st0 = {'seq_power': c['V']['seq_power']*10, 'Vol': c['V']['Vol']/10}; L0, _ = FA.spin_state(st0)
    lead_in = {k for k, v in c['L'].items() if v == 'IN'}; broken = sorted(lead_in & FA.bad(L0)) if L0 else []
    if broken:
        st, Lf, h = cycle(st0, cycles=3); T['T2'] = not (lead_in & FA.bad(Lf)); T['T2_detail'] = dict(broken=broken, restored_state=st)
    else: T['T2'] = True; T['T2_detail'] = 'planted pair broke no lead-IN light (vacuous)'
    return T

def run():
    t0 = time.time(); T = teeth(); R = dict(teeth=T)
    if not (T['T1'] and T['T2']): R['stopped'] = 'teeth failed'; json.dump(R, open(OUT, 'w'), indent=1, default=str); return R
    start = json.load(open(FA.OUT))['state']; c = FL.ctx(*FL.LEAD)
    st, L, hist = cycle(start)
    res = sorted(FA.bad(L))
    try: eft = {k: v.get('cls') for k, v in json.load(open(os.path.join(HERE, 'cloud_runs/C436_eft.json')))['UFE']['lights'].items()}
    except Exception: eft = {}
    R.update(start_state=start, state=st, roles={k: FA.role(c, k) for k in st}, lead_values={k: c['V'].get(k) for k in st}, history=hist,
             lead_bad=len(FA.bad(c['L'])), final_bad=len(res), residue=res, residue_units=sorted({k.split(':')[0] for k in res}), eft_class={k: eft.get(k) for k in res},
             seconds=round(time.time() - t0, 1))
    json.dump(R, open(OUT, 'w'), indent=1, default=str); return R

def report(R=None, md='PAIR_PRESS.md'):
    R = R or json.load(open(OUT))
    L = ["# Pair press (C440): single + two-input moves alternated to null\n", f"Teeth {R['teeth']}",
         f"Lead OUT+EDGE {R.get('lead_bad')} -> {R.get('final_bad')} ({R.get('seconds')} s). Requirement state only; the lead is untouched.\n", "## Requirement state (all moves)"]
    for k, v in R.get('state', {}).items():
        v0 = R['lead_values'].get(k); L.append(f"- {k} [{R['roles'].get(k)}]: {v0:.4g} -> {v:.4g}" + (f" (x{v/v0:.3g})" if v0 not in (0, None) else ''))
    for h in R.get('history', []):
        L.append(f"\n### cycle {h['cycle']}: {len(h['single_accepted'])} single + {len(h['pair_accepted'])} pair accepted, {h['n_pair_tried']} pairs pressed, failing after {h['bad_after']}")
        for a in h['pair_accepted']: L.append(f"- pair {a['inputs']} fixes {a['fixed']} (traded {a['traded'] or 'none'})")
        for m in h['pair_near_misses'][:6]: L.append(f"- near miss {m['inputs']}: fixes {m['fixed']} but breaks {m['broke']} (net {m['net']:+d})")
    L.append(f"\n## Irreducible residue ({len(R.get('residue', []))}) under one- and two-input moves, by unit: {', '.join(R.get('residue_units', []))}")
    for k in R.get('residue', []): L.append(f"- {k}" + (f" (EFT stage: {R['eft_class'][k]})" if R.get('eft_class', {}).get(k) else ''))
    open(os.path.join(HERE, md), 'w').write('\n'.join(L) + '\n'); return md

if __name__ == '__main__':
    if sys.argv[1:] == ['report']: print(report())
    else: R = run(); print(R['teeth']); print(report(R) if 'stopped' not in R else R)
