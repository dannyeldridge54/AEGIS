"""On-call models. They are NOT in the numbers loop. A model is loaded only when someone asks for it (the Ask page, or a job that needs
words or a picture), does its one task, and is unloaded again so the card is free.
Roles are set in config: language (talking, writing text files), coder, vision (reading pictures), image (making pictures)."""
import json, threading, time, urllib.request

DEFAULT_ROLES = {
    'language': {'kind': 'ollama', 'model': 'qwen3:14b'},
    'coder':    {'kind': 'ollama', 'model': 'qwen2.5-coder:14b'},
    'vision':   {'kind': 'ollama', 'model': ''},          # empty = not set up yet
    'image':    {'kind': 'http',   'url': ''},            # a local picture-maker's address; empty = not set up yet
}

def _post(url, body, timeout):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=timeout) as r: return json.loads(r.read().decode())

def call(role_cfg, prompt, host='http://127.0.0.1:11434', timeout=600, post=_post):
    """One request to one on-call model. Returns (text, model_name). Raises on any failure; the caller records it."""
    kind = role_cfg.get('kind')
    if kind == 'ollama':
        if not role_cfg.get('model'): raise RuntimeError('this role has no model set')
        out = post(host + '/api/generate', {'model': role_cfg['model'], 'prompt': prompt, 'stream': False, 'think': False,
                                            'keep_alive': role_cfg.get('keep_alive', 0)}, timeout)
        return out.get('response', ''), role_cfg['model']
    if kind == 'http':
        if not role_cfg.get('url'): raise RuntimeError('this role has no address set')
        if not role_cfg['url'].startswith(('http://127.0.0.1', 'http://localhost')): raise RuntimeError('on-call services must be on this computer')
        out = post(role_cfg['url'], {'prompt': prompt}, timeout)
        return json.dumps(out)[:4000], role_cfg['url']
    raise RuntimeError('unknown role kind')

class OnCall(threading.Thread):
    """Serves the ask queue one at a time, so only one model is ever loaded."""
    def __init__(self, store, roles=None, host='http://127.0.0.1:11434', idle=1.0, post=_post):
        super().__init__(daemon=True, name='oncall')
        self.store, self.roles, self.host, self.idle, self.post = store, dict(DEFAULT_ROLES, **(roles or {})), host, idle, post
        self.stop_flag = threading.Event(); self.beat = time.time()
    def step(self):
        self.beat = time.time(); a = self.store.next_ask()
        if a is None: return False
        try:
            if a['role'] not in self.roles: raise RuntimeError('unknown role ' + a['role'])
            text, model = call(self.roles[a['role']], a['prompt'], host=self.host, post=self.post)
            self.store.finish_ask(a['id'], answer=text, model=model)
        except Exception as e:
            self.store.finish_ask(a['id'], status='unavailable', error=str(e)[:300])
        return True
    def run(self):
        while not self.stop_flag.is_set():
            if not self.step(): self.stop_flag.wait(self.idle)
