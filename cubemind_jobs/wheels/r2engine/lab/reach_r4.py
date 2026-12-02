"""C398 R3b + R4: >= 1 dP3 divisor (the board's visible quiver point), then per (host, O7 flip) the fold ring: guardrails + D3 tadpole room."""
import os, sys, json, time, signal
WH = '/home/claude/wheels_repo/cubemind_jobs/wheels'; sys.path[:0] = ['/home/claude/r2engine', WH]
os.chdir(os.path.join(WH, 'cloud_runs'))
g = {'__file__': os.path.join(WH, 'build_rings.py')}; exec(compile(open(os.path.join(WH, 'build_rings.py')).read().split('\nif __name__')[0], 'br', 'exec'), g)
from r2sys.checkpoint import stage
R3 = json.load(open('/home/claude/r2engine/lab/C398_R3.json')); out = []; t = time.time()
for r in R3:
    if r.get('h11', 0) < 2 or not any(x['dP'] == 3 for x in r.get('dP_divisors', [])): continue
    for k in r['o7_flips']:
        def run(r=r, k=k):
            signal.alarm(300)
            try:
                W, why = g['build'](r['host'], f'x{k}', 0, h21m=0)
                return dict(status=why, room=float(W.room()['room']) if W else None)
            except Exception as ex: return dict(status='error ' + repr(ex)[:80], room=None)
            finally: signal.alarm(0)
        res = stage(f"ring_{r['host']}_x{k}", dict(), run, log=lambda s: None)
        out.append(dict(host=r['host'], w=r['w'], d=r['d'], hodge=(r['h11'], r['h21']), field=r['field'], dP=[x['dP'] for x in r['dP_divisors']], flip=int(k), **res))
json.dump(out, open('/home/claude/r2engine/lab/C398_R4.json', 'w'), indent=1)
ok = sorted([o for o in out if o['status'] == 'ok' and o['room']], key=lambda o: -o['room'])
print('R3b+R4:', len(out), '(host, flip) pairs; ring ok', len(ok), f'({time.time() - t:.0f} s)')
for o in ok: print(o['host'], o['w'], o['d'], o['hodge'], o['field'], 'dP', o['dP'], 'flip x%d' % o['flip'], 'room', o['room'])
print('rejected:', {s: sum(1 for o in out if o['status'] == s) for s in {o['status'][:20] for o in out if o['status'] != 'ok'}})
