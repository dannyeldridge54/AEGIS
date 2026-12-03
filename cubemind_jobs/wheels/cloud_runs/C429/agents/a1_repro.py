"""reproduce the engine's A1 test (read-only import of e2_vacuum.higher_order_test); checkpoints redirected out of the repo"""
import os, sys, json, time
os.environ['R2_CHECKPOINTS'] = '/tmp/claude-0/agentA/ckpt'
LAB = '/home/claude/wheels_repo/cubemind_jobs/wheels/r2engine/lab'; sys.path[:0] = [LAB, os.path.dirname(LAB)]
import e2_vacuum as EV
sol = json.load(open('/home/claude/wheels_repo/cubemind_jobs/wheels/vacuum_reach.json'))['a723d5aa1c7b:x2']['vac_solved']
order = int(sys.argv[1]) if len(sys.argv) > 1 else 18; mo = int(sys.argv[2]) if len(sys.argv) > 2 else 6
t0 = time.time(); r = EV.higher_order_test(sol, order=order, max_order=mo)
print(json.dumps(r, default=str)[:3000]); print('seconds', time.time() - t0)
