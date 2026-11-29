"""On-call models. They are NOT in the numbers loop. A model is loaded only when someone asks for it (the Ask page, or a job that needs
words or a picture), does its one task, and is unloaded again so the card is free.
Roles are set in config: language (talking, writing text files), coder, vision (reading pictures), image (making pictures)."""
import json, re, threading, time, urllib.request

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
        # num_ctx set on every request: otherwise Ollama uses 4096 tokens on cards under 24 GB and silently cuts the FRONT
        # of a longer prompt (the rules and records). 8192 fits an 8B model in about 8 GB of video memory.
        out = post(host + '/api/generate', {'model': role_cfg['model'], 'prompt': prompt, 'stream': False, 'think': False,
                                            'keep_alive': role_cfg.get('keep_alive', 0),
                                            'options': {'num_ctx': int(role_cfg.get('num_ctx', 8192))}}, timeout)
        return out.get('response', ''), role_cfg['model']
    if kind == 'http':
        if not role_cfg.get('url'): raise RuntimeError('this role has no address set')
        if not role_cfg['url'].startswith(('http://127.0.0.1', 'http://localhost')): raise RuntimeError('on-call services must be on this computer')
        out = post(role_cfg['url'], {'prompt': prompt}, timeout)
        return json.dumps(out)[:4000], role_cfg['url']
    raise RuntimeError('unknown role kind')

_NUM = re.compile(r'(?<![\w.])[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?%?')
def check_numbers(answer, source):
    """Code check on a chat answer: every number in it with 3+ significant digits must appear in the records it was given
    (to 0.5%, so honest rounding passes). Small counts and years are not judged. Returns {'ok', 'unsupported', 'judged'}."""
    def vals(t):
        out = []
        for m in _NUM.findall(t):
            try: out.append(float(m.rstrip('%')))
            except ValueError: pass
        return out
    have = vals(source); bad, judged = [], 0
    for m in _NUM.findall(answer):
        digits = len(m.lstrip('+-').replace('.', '').lstrip('0').rstrip('%').split('e')[0].split('E')[0])
        try: v = float(m.rstrip('%'))
        except ValueError: continue
        if digits < 3 or (1900 <= v <= 2100 and float(v).is_integer()): continue
        judged += 1
        if not any(abs(v - h) <= 0.005 * max(abs(h), 1e-300) for h in have): bad.append(m)
    return {'ok': not bad, 'unsupported': bad[:10], 'judged': judged}

RULES = ("You are CubeMind's on-call voice. Numbers come from the records below, never from memory. Every record has a standing: "
         "say it. If a record is ASSUMED, OPEN or FAIL, say so plainly. If the records do not cover the question, say you do not know. Be brief.")

def _get(url, timeout=3):
    with urllib.request.urlopen(url, timeout=timeout) as r: return json.loads(r.read().decode())

class OnCall(threading.Thread):
    """Serves the ask queue one at a time, so only one model is ever loaded."""
    def __init__(self, store, roles=None, host='http://127.0.0.1:11434', idle=1.0, post=_post, toolkit=None, status=None, get=_get):
        super().__init__(daemon=True, name='oncall')
        self.store, self.roles, self.host, self.idle, self.post = store, dict(DEFAULT_ROLES, **(roles or {})), host, idle, post
        self.stop_flag = threading.Event(); self.beat = time.time(); self.toolkit = toolkit; self.status = status; self.get = get
        self.models = {'checked': 0, 'reachable': None, 'present': []}; self.catalog = None; self.ledger = None; self.last_lookup = None
    def check_models(self):
        """Is the model service up, and which of the configured models does it have? Never fatal."""
        try:
            names = {m.get('name', '') for m in self.get(self.host + '/api/tags').get('models', [])}
            want = {r: c.get('model') for r, c in self.roles.items() if c.get('kind') == 'ollama' and c.get('model')}
            self.models = {'checked': time.time(), 'reachable': True, 'present': sorted(r for r, m in want.items() if m in names),
                           'missing': sorted(r for r, m in want.items() if m not in names)}
        except Exception:
            self.models = {'checked': time.time(), 'reachable': False, 'present': [], 'missing': []}
        return self.models
    def build_prompt(self, question):
        """Look-up first: the matching toolkit records, the live status and the last turns go in front of the question."""
        parts = [RULES]
        if self.toolkit is not None:
            if getattr(self, 'catalog', None) is not None:      # our pattern first: closest records by geometric address AND tokens
                hits, addr, toks = self.catalog.pattern_first(question, 4)
                self.last_lookup = {'address': addr, 'tokens': toks, 'hits': hits}
                if self.ledger is not None:
                    try: self.ledger.stamp('lookup', inputs={'question': question[:500]}, outputs={'hits': hits},
                                           tags=dict({'producer': 'pattern_first'}, **{k: str(v) for k, v in addr.items()}))
                    except Exception: pass
                head = 'OUR PATTERN FIRST (start from these; build only on what they allow). Address: ' + ', '.join(f'{k}={v}' for k, v in addr.items())
            else:
                hits = self.toolkit.search(question, 3); head = 'RECORDS:'
            if hits:
                parts.append(head + '\n' + '\n---\n'.join(self.toolkit.lesson(i) for i in hits))
                miss = self.store.missed(hits)     # its own mistake notebook: items it answered wrong last time it was quizzed
                if miss: parts.append('CAREFUL: last time you were quizzed on ' + ', '.join(miss) + ' you answered wrong. Use the record above exactly.')
        if self.status is not None: parts.append('STATUS NOW: ' + json.dumps(self.status(), default=str))
        for t in self.store.recent_turns(3): parts.append('EARLIER — asked: ' + t['prompt'][:400] + '\nanswered: ' + (t['answer'] or '')[:400])
        parts.append('QUESTION: ' + question)
        parts.append('Remember: numbers only from the records, give each one its standing, say plainly when you do not know.')   # rules again at the end
        return '\n\n'.join(parts)
    def step(self):
        self.beat = time.time()
        if time.time() - self.models['checked'] > 120: self.check_models()
        a = self.store.next_ask()
        if a is None: return False
        try:
            if a['role'] not in self.roles: raise RuntimeError('unknown role ' + a['role'])
            meta = json.loads(a['meta']) if a.get('meta') else None
            prompt = a['prompt'] if (meta or a['role'] != 'language') else self.build_prompt(a['prompt'])
            text, model = call(self.roles[a['role']], prompt, host=self.host, post=self.post)
            if meta and meta.get('quiz') and self.toolkit is not None:      # a learning question: grade it against the toolkit
                q = meta['quiz']; ans = text.strip().split('\n')[-1].strip()
                if q['kind'] == 'number':
                    m = re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?', ans); ans = m[-1] if m else ''
                else:
                    m = re.findall(r'DERIVED|COMPUTED|FITTED|INPUT|ASSUMED|CONDITIONAL|OPEN|FAIL', ans.upper()); ans = m[-1] if m else ''
                self.store.add_score(q['id'], self.toolkit.get(q['id'])['section'], q['kind'], self.toolkit.grade(q, ans), model, meta.get('mode', 'closed'))
            chk = None
            if not meta and a['role'] == 'language':                   # every number traced to the records; overclaim words flagged (Loom C5)
                from .referee import c5_lint
                c = check_numbers(text, prompt); ok5, msg5 = c5_lint(text); c['lint'] = None if ok5 else msg5; c['ok'] = c['ok'] and ok5
                chk = json.dumps(c)
            self.store.finish_ask(a['id'], answer=text, model=model, checked=chk)
        except Exception as e:
            self.store.finish_ask(a['id'], status='unavailable', error=str(e)[:300])
        return True
    def run(self):
        while not self.stop_flag.is_set():
            if not self.step(): self.stop_flag.wait(self.idle)
