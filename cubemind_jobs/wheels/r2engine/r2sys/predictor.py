"""Orders the queue (never writes verdicts): UCB on what similar tasks scored. Features: kind + block shape of the point."""
import math, json
from .kinds import KINDS
def shape(params):
    t = params.get('terms') or []; return ''.join('F' if j is None else 'C' for i, a, j in sorted(map(tuple, t), key=lambda x: x[0]))
def reprioritise(L):
    stats = {}
    for r in L.results():
        if not r['ok']: continue
        k = (r['kind'], shape(r['data'].get('params', {})) if 'params' in r['data'] else r['kind'])
        s = KINDS[r['kind']]['score'](r['data']); n, m = stats.get(k, (0, 0.0)); stats[k] = (n + 1, m + (s - m) / (n + 1))
    total = sum(n for n, _ in stats.values()) + 1
    for tid, kind, params in L.queued():
        n, m = stats.get((kind, shape(params)), (0, 0.5))
        L.set_priority(tid, m + math.sqrt(2 * math.log(total) / (n + 1)))
