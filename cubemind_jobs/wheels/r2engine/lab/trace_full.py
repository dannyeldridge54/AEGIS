"""C402 trace back, all rungs, with the folded particle gates: W0 point + O7 + twin off the O7 + budget (room - 2x24 quiver D7 >= N at g_s 0.12)
+ hypercharge (a dP3 divisor with >= 1 trivial 2-cycle, dpquiver.trivial_cycles) + shrinkable dP3 (fold_board.maxratio > 1e3). Checkpointed."""
import os, sys, json, time, signal, itertools
WH = '/home/claude/wheels_repo/cubemind_jobs/wheels'; sys.path[:0] = ['/home/claude/r2engine', WH, '/home/claude/r2engine/lab']
os.chdir(os.path.join(WH, 'cloud_runs'))
exec(open('/home/claude/r2engine/lab/trace_back.py').read().split("rows = json.load")[0].split("from r2sys.checkpoint import stage")[1].join(["", ""]) if False else "")
g = {'__file__': os.path.join(WH, 'build_rings.py')}; exec(compile(open(os.path.join(WH, 'build_rings.py')).read().split('\nif __name__')[0], 'br', 'exec'), g)
exec(open('c67_inputs.py').read().split("\nif __name__")[0])
from r2sys.checkpoint import stage
import numpy as np, dpquiver as DQ, fold_board as FB
src = open('/home/claude/r2engine/lab/trace_back.py').read(); exec(src[src.index('def o7_index'):src.index('rows = json.load')])
rows = json.load(open('/home/claude/r2engine/lab/C401_ladder.json')); twins = {h['host']: h['disjoint'] for h in json.load(open('/home/claude/r2engine/lab/C399_twin_W0_points.json'))}
press = {'ead26cec502d': 1.414, '63d6637fe780': 2.309, 'efd774b3bbe3': 4.243}             # exact presses override the rule (an upper bound)
out = []; t = time.time(); seen = set()
for r in rows:
    for k in r['flips']:
        if (r['host'], k) in seen: continue
        seen.add((r['host'], k))
        def run(r=r, k=k):
            signal.alarm(600)
            try:
                W, why = g['build'](r['host'], f'x{k}', 0, h21m=0); room = float(W.room()['room']) if W else None
                o7, meets = o7_index(tuple(r['w']), r['d'], k)
                good = [(a, b) for a, b in twins[r['host']] if a != o7 and b != o7 and not meets[a][0] and not meets[b][0]]
                return dict(status=why, room=room, o7=o7, twin_off_O7=good)
            except Exception as ex: return dict(status='error ' + repr(ex)[:80], room=None, twin_off_O7=[])
            finally: signal.alarm(0)
        res = stage(f"r6_{r['host']}_x{k}", dict(), run, log=lambda s: None)
        if res['status'] != 'ok' or not res['room'] or not res['twin_off_O7']: continue
        cost = press.get(r['host'], r['N_gs']); N = cost / 0.12
        if res['room'] - 48 < N: continue                                                    # budget incl. both quiver walls
        def gates(r=r, k=k):
            signal.alarm(900)
            try:
                tc = DQ.trivial_cycles(f"{r['host']}:x{k}", 3); Y = max([x['trivial'] for x in tc], default=0)
                c, Wf = FB.load(f"ring_cache/{r['host']}_x{k}.pkl"); xs = [x['divisor'] for x in tc]
                rat = 0.0
                for dv in xs[:2]:
                    P = [Wf.lab.index(tuple(eval(dv)))]; rat = max(rat, float(FB.maxratio(Wf, P, None, starts=4)))
                return dict(Y_trivial=Y, n_dP3_invariant=len(tc), shrink_ratio=rat)
            except Exception as ex: return dict(error=repr(ex)[:100])
            finally: signal.alarm(0)
        gt = stage(f"gates_{r['host']}_x{k}", dict(), gates, log=lambda s: None)
        row = dict(host=r['host'], w=r['w'], d=r['d'], hodge=r['hodge'], flip=k, n=r['n'], cost=cost, exact=r['host'] in press, room=res['room'],
                   N_at_012=round(N, 1), margin=round(res['room'] - 48 - N, 1), twin=res['twin_off_O7'][:2], **gt)
        row['PASS'] = bool(gt.get('Y_trivial', 0) >= 1 and gt.get('shrink_ratio', 0) > 1e3)
        out.append(row); print(f"{'PASS' if row['PASS'] else '----'} {r['host']} x{k} h{tuple(r['hodge'])} n {r['n']} cost {cost:.2f} room {res['room']:.0f} margin {row['margin']} Y {gt.get('Y_trivial')} shrink {gt.get('shrink_ratio', gt.get('error'))}", flush=True)
json.dump(out, open('/home/claude/r2engine/lab/C402_trace_full.json', 'w'), indent=1)
print('done', len(out), 'budget-passing pairs;', sum(o['PASS'] for o in out), 'pass every gate', f'({time.time() - t:.0f} s)')
