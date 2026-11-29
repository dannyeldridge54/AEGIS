"""Start CubeMind: the numbers loop, the on-call model worker, and the local page. One program, one window.
It watches its own parts and restarts any that stop. Run:  python -m cubemind_app.launcher   (or the packaged CubeMind.exe)"""
import json, os, sys, threading, time, webbrowser
from pathlib import Path

if os.name == 'nt':                       # Windows consoles: force UTF-8 so odd characters never crash the program
    os.environ.setdefault('PYTHONUTF8', '1')
    for s in (sys.stdout, sys.stderr):
        try: s.reconfigure(encoding='utf-8', errors='replace')
        except Exception: pass

from cubemind_app.core.store import Store
from cubemind_app.core.engine import Engine
from cubemind_app.core.oncall import OnCall, DEFAULT_ROLES
from cubemind_app.core.toolkit import Toolkit
from cubemind_app.core import tools, fingerprint
from cubemind_app.core.actions import Actions, propose_install, ALLOWED_PACKAGES
from cubemind_app.service import guard, server

DEFAULT_CONFIG = {'owner': 'Danny Eldridge', 'listen': ['127.0.0.1'], 'allowed_hosts': ['localhost', '127.0.0.1'], 'preferred_port': 8765,
                  'ollama': 'http://127.0.0.1:11434', 'roles': DEFAULT_ROLES, 'open_browser': True, 'autoplan': True,
                  'tailscale_logins': [], 'learn_every_min': 0}

def home():
    """Data folder: CUBEMIND_HOME if set; for the packaged .exe, the 'data' folder of the CubeMind_App it was built in; else LOCALAPPDATA."""
    if os.environ.get('CUBEMIND_HOME'): return Path(os.environ['CUBEMIND_HOME'])
    if getattr(sys, 'frozen', False):
        exe = Path(sys.executable).resolve()
        for up in (exe.parent, exe.parent.parent, exe.parent.parent.parent):
            if (up / 'data' / 'config.json').exists(): return up / 'data'
    return Path(os.environ.get('LOCALAPPDATA', Path.home())) / 'CubeMind'

def load_config(h):
    p = h / 'config.json'
    if not p.exists(): h.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(DEFAULT_CONFIG, indent=1))
    cfg = dict(DEFAULT_CONFIG); cfg.update(json.loads(p.read_text())); return cfg

class App:
    def __init__(self, h=None, config=None, post=None):
        self.home = Path(h) if h else home(); self.cfg = config or load_config(self.home)
        self.store = Store(self.home / 'cubemind.sqlite'); self.store.requeue_running()
        from cubemind_app.core.tuner import load_kept; load_kept(self.store)
        self.ledger = fingerprint.Index(str(self.home / 'ledger.sqlite'), owner=self.cfg['owner'], key_file=str(self.home / 'owner.key'))
        self.devices = guard.Devices(self.home / 'devices.json')
        self.toolkit = Toolkit(Path(__file__).resolve().parent / 'core' / 'field_pack.json')
        self._post = post; self.restarts = {'engine': 0, 'oncall': 0}; self.started = time.time(); self.last_backup = None; self.servers = []; self.port = None
        self._spawn_engine(); self._spawn_oncall(); self.actions = Actions(self.store); self.actions.start()
        from cubemind_app.core.research import Runner; self.research = Runner(self.home, self.store, self.ledger); self.research.start()
        try: self._cfg_mtime = (self.home / 'config.json').stat().st_mtime
        except OSError: self._cfg_mtime = None

    def _spawn_engine(self):
        self.engine = Engine(self.store, self.ledger, autoplan=self.cfg.get('autoplan', True), toolkit=self.toolkit, learn_every_min=self.cfg.get('learn_every_min', 0)); self.engine.start()
    def _spawn_oncall(self):
        kw = {'post': self._post} if self._post else {}
        self.oncall = OnCall(self.store, roles=self.cfg.get('roles'), host=self.cfg['ollama'], toolkit=self.toolkit,
                             status=lambda: {'health': self.health(), 'counts': self.store.job_counts()}, **kw)
        if self.toolkit is not None:
            from cubemind_app.core.geometry import Catalog
            self.oncall.catalog = Catalog(self.toolkit, self.store); self.oncall.ledger = self.ledger
            if self.cfg.get('outer_miner', True):
                from cubemind_app.core.outer import Miner; self.miner = Miner(self.store, self.toolkit, self.oncall.catalog); self.miner.start()
        self.oncall.start()
        try:                                                       # Loom C7: the textbook formulas must reproduce their reference numbers first
            from cubemind_app.core.referee import c7_benchmarks
            self.bench = {k: v[0] for k, v in c7_benchmarks().items()}
            self.ledger.stamp('benchmarks', outputs=self.bench, tags={'producer': 'referee_c7', 'all_pass': str(all(self.bench.values()))})
        except Exception as e: self.bench = {'error': str(e)[:100]}

    def health(self):
        return {'loop': 'running' if self.engine.is_alive() else 'stopped', 'on-call': 'ready' if self.oncall.is_alive() else 'stopped',
                'checks done': self.engine.done, 'restarts': sum(self.restarts.values()), 'up for': f"{int((time.time() - self.started) // 60)} min",
                'backup': ('FAILED: ' + self.last_backup['error']) if (self.last_backup or {}).get('error') else
                          (time.strftime('%Y-%m-%d %H:%M', time.localtime(self.last_backup['when'])) if self.last_backup else 'not yet today'),
                'disk free': self._disk(), 'benchmarks': 'all pass' if self.bench and all(v is True for v in self.bench.values()) else f'CHECK: {self.bench}'}

    def _disk(self):
        try:
            from cubemind_app.core import backup
            d = backup.disk(self.home); return f"{d['free_gb']} GB ({d['free_share']:.0%})" + (' - LOW, clear space' if d['warning'] else '')
        except Exception: return 'unknown'

    def code_changed(self):
        """True when any of CubeMind's own code files changed since start-up (new version copied in)."""
        root = Path(__file__).resolve().parent
        now = max((f.stat().st_mtime for f in root.rglob('*') if f.suffix in ('.py', '.json', '.html') and 'tests' not in f.parts), default=0)
        if not hasattr(self, '_code_mtime'): self._code_mtime = now; return False
        return now > self._code_mtime

    def watch_once(self):
        """Restart any part that has stopped. Called every few seconds by the supervisor."""
        if not self.engine.is_alive(): self.restarts['engine'] += 1; self.store.requeue_running(); self._spawn_engine()
        if not self.oncall.is_alive(): self.restarts['oncall'] += 1; self._spawn_oncall()
        if not self.actions.is_alive(): self.actions = Actions(self.store); self.actions.start()
        if not self.research.is_alive():
            from cubemind_app.core.research import Runner; self.research = Runner(self.home, self.store, self.ledger); self.research.start()
        self.reload_settings()
        if time.time() - self.started > 120 and time.time() - (self.last_backup or {}).get('when', 0) > 86400:   # once a day, 2 min after start
            try:
                from cubemind_app.core import backup
                self.last_backup = backup.run(self.home, self.cfg.get('backup_dir'))
            except Exception as e: self.last_backup = {'when': time.time(), 'error': str(e)[:200]}

    def plan(self):
        try: d = json.loads((Path(__file__).resolve().parent / 'core' / 'plan.json').read_text(encoding='utf-8'))
        except Exception: d = {'goal': '', 'steps': []}
        k = self.toolkit; open_items = [{'id': it['id'], 'section': it['section'], 'title': it['title'], 'status': it['status'], 'source': it.get('source', '')}
                                        for it in k.items.values() if it['status'] in ('ASSUMED', 'OPEN', 'FAIL', 'CONDITIONAL')]
        d.update(papers={'last': getattr(getattr(self, 'miner', None), 'last', None), 'list': self.store.papers(12)}, research={'running': self.research.current, 'inbox': str(self.research.inbox), 'done': self.store.research(10)}, catalog={'items': self.store.catalog_count(), 'last_lookup': self.oncall.last_lookup}, versions=self.store.versions(8), settings=dict(tools.SETTINGS), discoveries=self.store.discoveries(6), modes=self.store.mode_summary(), progress=self.store.section_progress(), open_items=open_items, waiting=[a for a in self.store.approvals() if a['status'] == 'waiting'], quiz=self.store.score_summary(),
                 trajectory=self.store.trajectory(14), models=self.oncall.models, roles={r: (c.get('model') or c.get('url') or '') for r, c in self.oncall.roles.items()})
        return d

    def reload_settings(self):
        """Pick up edits to config.json without a restart: roles, allowed host names, sign-in list, learning interval."""
        p = self.home / 'config.json'
        try: m = p.stat().st_mtime
        except OSError: return False
        if m == getattr(self, '_cfg_mtime', None): return False
        self._cfg_mtime = m
        try: new = dict(DEFAULT_CONFIG); new.update(json.loads(p.read_text()))
        except Exception: return False
        self.cfg = new; self.oncall.roles = dict(DEFAULT_ROLES, **(new.get('roles') or {})); self.oncall.host = new['ollama']; self.oncall.models['checked'] = 0
        self.engine.learn_every = new.get('learn_every_min', 0) * 60
        if getattr(self, '_app', None) is not None:
            self._app['hosts'][:] = new['allowed_hosts']; self._app['logins'][:] = new.get('tailscale_logins', []); self._app['roles'] = self.oncall.roles
        return True

    def as_dict(self):
        self._app = {'home': self.home, 'store': self.store, 'devices': self.devices, 'hosts': list(self.cfg['allowed_hosts']), 'roles': self.oncall.roles, 'tools': tools.TOOLS,
                'toolkit': self.toolkit, 'health': self.health, 'logins': list(self.cfg.get('tailscale_logins', [])), 'models': lambda: self.oncall.models,
                'plan': self.plan, 'propose': lambda p, w: propose_install(self.store, p, w), 'allowed': ALLOWED_PACKAGES}
        return self._app

    def serve(self):
        for addr in self.cfg['listen']:
            httpd, port = server.serve(self.as_dict(), addr, self.port or server.free_port(addr, self.cfg['preferred_port']))
            self.port = port; self.servers.append(httpd)
        (self.home / 'port.txt').write_text(str(self.port)); return self.port

    def stop(self):
        self.engine.stop_flag.set(); self.oncall.stop_flag.set(); self.actions.stop_flag.set(); self.research.stop_flag.set()
        for s in self.servers: s.shutdown()

def already_running(h):
    """If another CubeMind is already serving from this data folder, return its address."""
    try:
        port = int((h / 'port.txt').read_text().strip()); import urllib.request
        with urllib.request.urlopen(f'http://127.0.0.1:{port}/api/health', timeout=2) as r:
            if b'loop' in r.read(): return f'http://127.0.0.1:{port}/'
    except Exception: pass
    return None

def main():
    url = already_running(home())
    if url:
        print('CubeMind is already running:', url); webbrowser.open(url); return
    app = App(); port = app.serve(); url = f'http://127.0.0.1:{port}/'

    print('CubeMind is running:', url, '\nData folder:', app.home, '\nClose this window to stop.')
    if app.cfg.get('open_browser'): threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    if getattr(sys, 'frozen', False): app.code_changed = lambda: False   # the .exe's code never changes in place
    app.code_changed()
    try:
        while True:
            time.sleep(5); app.watch_once()
            if app.code_changed():          # a new version was copied in: restart on it, same window, same port
                print('New version found - restarting.'); app.stop(); time.sleep(1)
                sys.exit(3)                 # START_CUBEMIND.bat starts it again on exit code 3 (os.execv was unreliable on Windows)
    except KeyboardInterrupt: app.stop()

if __name__ == '__main__': main()
