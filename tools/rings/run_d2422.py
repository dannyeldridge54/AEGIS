import json, os, sys, time, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import hex as X
from container_node import copy_state, Container
t0 = time.perf_counter(); out = {}
e1 = subprocess.run([sys.executable, os.path.join(HERE, 'test_hex1.py')], capture_output=True, text=True, cwd=X.AEGIS)
v = json.loads(e1.stdout[e1.stdout.index('{'):]) if '{' in e1.stdout else {}
out['E1_hex_tests'] = dict(verdict=v.get('verdict'), stderr=e1.stderr[-500:])
a, b = copy_state(0.1)['m2_over_H2'], copy_state(1.0)['m2_over_H2']
out['E2_reproduce_D2394a'] = dict(h0p1=a, h1=b, ok=abs(a / 0.223 - 1) <= 0.01 and abs(b / 3.528 - 1) <= 0.01)
F, H, R = X.loop(log=lambda *x: None)
n7 = [h for h in H if h.get('node') == 'N7 container']
out['E3_loop'] = dict(rounds=R, ended_null=all(h['decision'] != 'ACCEPT' for h in H if h['round'] == R), n7_entries=n7, n7_only_flags=all(h['decision'] == 'FLAG' for h in n7))
rows = Container().scan(); both = [r for r in rows if r['heavy'] and r['matched']]
out['scan'] = dict(answer='YES' if both else 'NO', both=both, first_heavy=next((r for r in rows if r['heavy']), None), matched=[r for r in rows if r['matched']])
out['board'] = X.board(F); out['seconds'] = time.perf_counter() - t0
json.dump(out, open(os.path.join(X.AEGIS, 'field_tests', 'results', 'd2422_engine_container.json'), 'w'), indent=1, default=str)
print(json.dumps({k: out[k] for k in ('E2_reproduce_D2394a', 'scan', 'seconds')}, indent=1, default=str)); print('E1', out['E1_hex_tests']['verdict']); print('E3', {k: out['E3_loop'][k] for k in ('rounds', 'ended_null', 'n7_only_flags')}); print(out['board'])
