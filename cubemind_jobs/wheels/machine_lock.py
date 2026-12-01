"""C277 machine lock (Danny's rule: a heavy run gets the whole machine). A heavy job holds cloud_runs/MACHINE_LOCK (its pid); the auto tracks wait while
a live holder has it instead of competing for the cores (or being paused and killed). A lock left by a dead process is ignored."""
import os, time, json, contextlib
LOCK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cloud_runs', 'MACHINE_LOCK')
def holder():
    try: d = json.load(open(LOCK)); os.kill(d['pid'], 0); return d
    except Exception: return None
def wait(poll=10, cap=7200):   # tracks call this before each turn
    t = time.time()
    while holder() and time.time() - t < cap: time.sleep(poll)
@contextlib.contextmanager
def hold(name):
    json.dump(dict(pid=os.getpid(), name=name, since=time.strftime('%H:%M:%S')), open(LOCK, 'w'))
    try: yield
    finally:
        try:
            if json.load(open(LOCK)).get('pid') == os.getpid(): os.remove(LOCK)
        except Exception: pass
