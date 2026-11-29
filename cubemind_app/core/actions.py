"""Actions that reach outside CubeMind's own folder. Each one waits for Danny's yes on the Approve screen and runs at most once.
Only listed kinds and listed packages are possible; anything else is refused before it is even queued."""
import json, subprocess, sys, threading, time

# Packages CubeMind may ask to install (from the blueprint's checked list). Name -> what it is for.
ALLOWED_PACKAGES = {
    'sympy': 'symbolic algebra: checks derivation steps', 'mpmath': 'high-precision special functions', 'scipy': 'numerical methods',
    'numpy': 'arrays', 'networkx': 'graph maths for the neural web', 'psutil': 'measures CPU and memory use',
    'hypothesis': 'property tests for the testers', 'pytest': 'runs the tests', 'CoolProp': 'fluid properties (energy engine)',
    'arxiv': 'arXiv search for the outer miner', 'pyalex': 'OpenAlex search for the outer miner',
}

def propose_install(store, package, reason):
    """Queue a request. Returns the approval id, or raises if the package is not on the list."""
    if package not in ALLOWED_PACKAGES: raise ValueError(f'{package} is not on the allowed list')
    detail = json.dumps({'package': package, 'what': ALLOWED_PACKAGES[package], 'why': reason,
                         'command': f'{sys.executable} -m pip install --user {package}'})
    return store.add_approval('install', detail)

def _pip(package, timeout=900):
    r = subprocess.run([sys.executable, '-m', 'pip', 'install', '--user', '--disable-pip-version-check', package],
                       capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout[-1500:] + r.stderr[-1500:])

class Actions(threading.Thread):
    """Runs each APPROVED action once. Never runs anything that is waiting or declined."""
    def __init__(self, store, runner=_pip, idle=5.0):
        super().__init__(daemon=True, name='actions'); self.store, self.runner, self.idle = store, runner, idle
        self.stop_flag = threading.Event()
    def step(self):
        for a in self.store.approvals(200):
            if a['status'] != 'approved' or a['kind'] != 'install': continue
            if self.store.action_done(a['id']): continue
            d = json.loads(a['detail']); pkg = d.get('package')
            if pkg not in ALLOWED_PACKAGES:
                self.store.record_action(a['id'], 'refused', 'not on the allowed list'); continue
            try: code, out = self.runner(pkg)
            except Exception as e: code, out = -1, repr(e)
            self.store.record_action(a['id'], 'done' if code == 0 else 'failed', out); return True
        return False
    def run(self):
        while not self.stop_flag.is_set():
            if not self.step(): self.stop_flag.wait(self.idle)
