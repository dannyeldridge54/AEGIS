"""C427 H1 helper: one cold spin of the lead with every Gaussian pull recorded (run in its own process so the board memo is fresh)."""
import os, sys, json, inspect, tempfile
os.environ['LB_TRACK'] = f'_h1_{os.getpid()}'
WH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, WH)
W0, gs = float(sys.argv[1]), float(sys.argv[2])
import ufe_engine as UE, field as FD
os.chdir(UE.ROOT)
rec = []
G = FD.WH._board(); old = G['gl']
def gl(z):
    fr = inspect.stack()[1]; t = fr.frame.f_locals.get('t'); loop = 'pv' in fr.frame.f_locals and isinstance(t, dict) and fr.frame.f_locals.get('pv') == z
    tid = t.get('id') if loop else 'line%d' % fr.lineno
    rec.append((fr.function + ':' + str(tid), float(z))); return old(z)
G['gl'] = gl
r = FD.spin_field(UE.LEAD_CAND, quiet=True, over={'W0': W0, 'g_s': gs, 'W0_from': 'flux'})
print('H1JSON' + json.dumps(dict(pulls=rec, n_lights=len(r['L']))))
