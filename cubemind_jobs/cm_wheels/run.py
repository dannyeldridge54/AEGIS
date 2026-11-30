"""cm_wheels self-test: run the Wheel Engine's improve_run (reverse spin vs control, vocab round trips, null rejection)."""
import hashlib, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
try: import sympy, numpy  # noqa
except ImportError as e:
    print(json.dumps(dict(c1_ok=0, c2_ok=0, c3_ok=0, error='missing package: ' + str(e), category='tools/wheels'))); sys.exit(0)
r = subprocess.run([sys.executable, os.path.join(HERE, 'improve_run.py')], cwd=HERE, capture_output=True, text=True, timeout=900)
o = json.load(open(os.path.join(HERE, 'improve_run_results.json')))
c1 = o['reverse_v2']['verdict'] == 'REAL PATTERN' and o['reverse_v2']['exps'] == {'chi': 1.0, 'Vol': -1.0, 'g_s': 0.0}
c2 = o['null_v2']['verdict'] == 'NOT BEYOND CHANCE'
c3 = all(v['round_trip'] for v in o['vocab']['round_trips'].values())
res = dict(c1_ok=int(c1), c2_ok=int(c2), c3_ok=int(c3), recovered=o['reverse_v2']['equation'], null_p=o['null_v2']['look_elsewhere_p'], vocab=o['vocab']['size'], category='tools/wheels')
res['hash'] = hashlib.sha256(json.dumps(res, sort_keys=True).encode()).hexdigest()[:12]
print(json.dumps(res))
