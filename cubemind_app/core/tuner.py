"""Self-improvement with the testers as judge. No model is used.
The tuner may change only the numerical SETTINGS of the tools (how many terms, how many steps). A new setting is kept only if
(1) every tool still PASSES on its sweep, twice, (2) every output still matches a FROZEN reference table made with the original
settings to 1e-9, and (3) it is at least 10% faster. Every candidate, kept or not, is recorded; nothing old is overwritten."""
import json, time
from . import tools

SWEEP_N = 12

def _measure():
    t0 = time.perf_counter(); out = {}; ok = True
    for name, t in tools.TOOLS.items():
        for k in range(SWEEP_N):
            f, c, v = tools.run(name, t['sweep'](k)); out[f'{name}/{k}'] = f; ok = ok and v == 'PASS'
    return ok, out, time.perf_counter() - t0

class Tuner:
    def __init__(self, store):
        self.store = store; cur = dict(tools.SETTINGS)
        tools.SETTINGS.clear(); tools.SETTINGS.update(tools.SHIPPED)
        try: ok, self.reference, self.base_time = _measure()     # frozen, always with the settings as shipped (no drift)
        finally: tools.SETTINGS.clear(); tools.SETTINGS.update(cur)
        self.reference_ok = ok
    def candidates(self):
        cur = dict(tools.SETTINGS)
        for key in sorted(cur):
            for factor in (0.5, 0.75):
                v = max(4, int(cur[key] * factor))
                if v != cur[key]: yield dict(cur, **{key: v})
    def try_one(self, cand):
        old = dict(tools.SETTINGS); tools.SETTINGS.update(cand)
        try:
            ok1, out1, t1 = _measure(); ok2, out2, t2 = _measure()
            match = all(abs(out1[k] - r) <= 1e-9 * max(1.0, abs(r)) for k, r in self.reference.items())
        finally:
            tools.SETTINGS.clear(); tools.SETTINGS.update(old)
        t_new = min(t1, t2); _, _, t_cur = _measure()
        keep = ok1 and ok2 and match and t_new < 0.9 * t_cur
        self.store.add_version(json.dumps(cand, sort_keys=True), t_new, t_cur, ok1 and ok2, match, keep)
        if keep: tools.SETTINGS.update(cand)
        return keep
    def step(self):
        """Try each candidate once; returns how many were kept."""
        if not self.reference_ok: return 0
        n = 0
        for c in list(self.candidates()):
            if self.store.version_tried(json.dumps(c, sort_keys=True)): continue
            n += self.try_one(c)
        return n

def load_kept(store):
    """At start-up: use the most recent kept settings, if any."""
    r = store._rows('SELECT settings FROM versions WHERE kept=1 ORDER BY id DESC LIMIT 1')
    if r: tools.SETTINGS.update(json.loads(r[0]['settings']))
