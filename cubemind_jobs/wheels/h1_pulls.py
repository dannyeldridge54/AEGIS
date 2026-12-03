"""C427 H1 helper: one cold spin of the lead with every Gaussian pull recorded (run in its own process so the board memo is fresh)."""
import os, sys, json, inspect, tempfile
os.environ['LB_TRACK'] = f'_h1_{os.getpid()}'
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
W0, gs = float(sys.argv[1]), float(sys.argv[2]); XO = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}   # C429 JGP: extra over (dark side)
import ufe_engine as UE, field as FD
os.chdir(UE.ROOT)
rec = []
G = FD.WH._board(); old = G['gl']
def gl(z):
    fr = inspect.stack()[1]; t = fr.frame.f_locals.get('t'); loop = 'pv' in fr.frame.f_locals and isinstance(t, dict) and fr.frame.f_locals.get('pv') == z
    tid = t.get('id') if loop else 'line%d' % fr.lineno
    rec.append((fr.function + ':' + str(tid), float(z))); return old(z)
G['gl'] = gl
g_, d_, der_, src_, where_, F_ = FD.wire(UE.LEAD_CAND, over=dict({'W0': W0, 'g_s': gs, 'W0_from': 'flux'}, **XO))
Lx, o = FD.WH._lights(g_, d_)
unit_pulls = {u.split()[0] + ':' + k: float(x) for u, v in o.items() for k, x in v.items() if (k.startswith('pull') or k.endswith('_pull')) and isinstance(x, (int, float)) and x == x}
print('H1JSON' + json.dumps(dict(pulls=rec, n_lights=len(Lx), unit_pulls=unit_pulls)))
