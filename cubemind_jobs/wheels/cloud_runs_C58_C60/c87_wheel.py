"""C87 filtration wheel: every candidate on one wheel, dials set, cheapest gates first, then compass-narrow and rerun until nothing changes.
Population: C84 triangle-pass pairs (cy_index_v2, h11 <= 45) + C66 library pairs + 467f.
 S0 room > ROOM_MIN (dial)          S1 toric triangle (C84)          S2 refined exact stage 3 (c87_stage3x: tadpole, Higgs H1, breaking curve, Smith-normal-form flux, LLL quad window, D-term)
 S3 stage 4 (tadpole W, Whitney, anomaly, I_S)                     compass: per round, survivors with solvable > 0 and quad_window == 0 are re-run with a wider
 quad dial (KBOX, KDIM); solvable == 0 is an exact closure (no search limit) and leaves the wheel. Stops when a round changes nothing.
Signals per pair per round -> C87_wheel_rounds.json; identifier compass (Spearman vs depth) each round."""
import json, glob, os, subprocess, sys, numpy as np
from scipy.stats import spearmanr
HERE = '/home/claude/wheels/cloud_runs'; os.chdir(HERE)
ROOM_MIN = float(os.environ.get('ROOM_MIN', 0)); DIALS = [dict(KBOX=1, KDIM=10), dict(KBOX=2, KDIM=9), dict(KBOX=3, KDIM=7), dict(KBOX=1, KDIM=16)]
tri = [r for f in glob.glob('C84_triangle_[01].json') for r in json.load(open(f)) if r.get('stop') == 'PASS' and r['room'] > ROOM_MIN]
pairs = {f"{r['hash']}:{r['O7']}": dict(hash=r['hash'], O7=r['O7'], weights=r['weights'], room=r['room'], hodge=r['hodge']) for r in tri}
json.dump(list(pairs.values()), open('c87_todo.json', 'w'))
src = open('c87_stage3x.py').read()
if 'c87_todo.json' not in src: open('c87_stage3x.py', 'w').write(src.replace('c86_todo.json', 'c87_todo.json'))
def run_round(keys, dial, tag):
    open(f'c87_{tag}_list.txt', 'w').write('\n'.join(keys) + '\n')
    cmd = f"""ulimit -v 3300000; cat c87_{tag}_list.txt | xargs -P 2 -I{{}} bash -c 'h={{}}; KBOX={dial["KBOX"]} KDIM={dial["KDIM"]} HIGGS=1 OUTP=C87_{tag}_ ALARM=1200 timeout 1400 python c87_stage3x.py 0 1 $h > c87_{tag}_${{h/:/_}}.log 2>&1'"""
    subprocess.run(['bash', '-c', cmd])
    res = {}
    for k in keys:
        f = f"C87_{tag}_{k.replace(':', '_')}.json"
        try: r = json.load(open(f))[0]; res[k] = r
        except Exception: res[k] = dict(error='no output (killed or timeout)')
    return res
rounds = []; active = list(pairs); state = {}
for i, dial in enumerate(DIALS):
    if not active: break
    res = run_round(active, dial, f'r{i}'); nxt = []
    for k, r in res.items():
        g = r.get('gate_counts', {}); state[k] = dict(round=i, dial=dial, PASS3=r.get('PASS3'), error=r.get('error', ''), gates=g, found=r.get('found'))
        if r.get('PASS3'): continue
        if r.get('error'): nxt.append(k); continue                                  # timeout: OPEN, retry next round
        if g.get('solvable', 0) > 0 and g.get('quad_window', 0) == 0: nxt.append(k)  # linear OK, quadratic window empty at this dial: widen
    summary = dict(round=i, dial=dial, n=len(active), PASS3=sum(1 for k in active if state[k]['PASS3']), widen=len(nxt),
                   closed_exact=sum(1 for k in active if not state[k]['PASS3'] and not state[k]['error'] and state[k]['gates'].get('solvable', 0) == 0))
    rounds.append(summary); print('ROUND', summary, flush=True)
    json.dump(dict(rounds=rounds, state=state), open('C87_wheel_rounds.json', 'w'), indent=1, default=str)
    if set(nxt) == set(active) and i > 0 and summary['PASS3'] == 0 and all(state[k]['error'] for k in nxt): break
    active = nxt
# compass over identifiers: depth = furthest gate reached
LAD = ['A_tadpole_ok', 'ABC_tadpole_BC_meet', 'breaking_curve', 'H1_higgs_curve', 'solvable', 'quad_window', 'mixed_degrees']
D, X = [], {k: [] for k in ('room', 'h11', 'h21')}
for k, s in state.items():
    d = 0
    for j, g in enumerate(LAD, 1):
        if s['gates'].get(g, 0) > 0: d = j
        else: break
    if s['PASS3']: d = len(LAD) + 1
    D.append(d); X['room'].append(pairs[k]['room']); X['h11'].append(pairs[k]['hodge'][0]); X['h21'].append(pairs[k]['hodge'][1])
from collections import Counter
print('stop gate counts:', Counter(LAD[d] if d < len(LAD) else 'PASS' for d in D))
for k, v in X.items(): print('compass', k, 'rho', round(spearmanr(D, v).correlation, 2))
print('PASS3:', [(k, state[k]['found']['budget'], state[k]['found']['room'], state[k]['found']['higgs_2g2']) for k in state if state[k]['PASS3']])
