"""Reach-and-press (C397, Danny 12:56/12:58): reach out coarsely in exponents with greater-than / less-than gates, prune whole regions,
then press each surviving point with slow high-precision math.

REACH  boxes of variables (log10 ranges by default); every gate is an inequality lo <= g(x) <= hi on a derived quantity; a box is OUT when the
       gate's range over the box misses the window, IN when it lies fully inside, EDGE otherwise. EDGE boxes are split in half along their widest
       side and re-checked (the fractal zoom) until they are IN, OUT, or narrower than tol. Ranges over a box come from corner + centre samples
       (exact for monotone gates; a gate may supply its own interval rule via .bounds).
PRESS  from a surviving box's centre: mpmath findroot / minimise at high precision on the full equations; results checkpointed.
"""
import itertools, math, json


class Gate:
    def __init__(self, name, f, lo=-math.inf, hi=math.inf, bounds=None):
        self.name, self.f, self.lo, self.hi, self.bounds = name, f, lo, hi, bounds

    def range(self, box):
        if self.bounds: return self.bounds(box)
        keys = list(box); pts = []
        for corner in itertools.product(*[(box[k][0], box[k][1]) for k in keys]): pts.append(dict(zip(keys, corner)))
        pts.append({k: 0.5 * (box[k][0] + box[k][1]) for k in keys})
        vals = [self.f(p) for p in pts]
        return min(vals), max(vals)

    def verdict(self, box):
        a, b = self.range(box)
        if b < self.lo or a > self.hi: return 'OUT', (a, b)
        if a >= self.lo and b <= self.hi: return 'IN', (a, b)
        return 'EDGE', (a, b)


def reach(box, gates, tol=0.02, max_boxes=20000):
    """returns surviving boxes with their status; tol = smallest box side (in the variable's units, log10 by default)"""
    todo, keep, n = [box], [], 0
    while todo and n < max_boxes:
        b = todo.pop(); n += 1
        vs = [g.verdict(b) for g in gates]
        if any(v == 'OUT' for v, _ in vs): continue
        if all(v == 'IN' for v, _ in vs): keep.append(dict(box=b, status='IN')); continue
        k = max(b, key=lambda k: b[k][1] - b[k][0])
        if b[k][1] - b[k][0] <= tol: keep.append(dict(box=b, status='EDGE', edge=[g.name for g, (v, _) in zip(gates, vs) if v == 'EDGE'])); continue
        m = 0.5 * (b[k][0] + b[k][1])
        todo += [dict(b, **{k: (b[k][0], m)}), dict(b, **{k: (m, b[k][1])})]
    return keep, n


def merge(keep):
    """summary: union bounding range per variable over IN and over IN+EDGE"""
    out = {}
    for st in ('IN', 'ALL'):
        sel = [k['box'] for k in keep if st == 'ALL' or k['status'] == 'IN']
        if not sel: out[st] = None; continue
        out[st] = {v: (min(b[v][0] for b in sel), max(b[v][1] for b in sel)) for v in sel[0]}
    return out


def press(F, x0, dps=30, **kw):
    """high-precision root from a reach seed: F(list of mpf) -> list of residuals"""
    from mpmath import mp, findroot, mpf
    mp.dps = dps
    sol = findroot(lambda *x: F(list(x)), [mpf(v) for v in x0], **kw)
    sol = [sol] if not hasattr(sol, '__len__') else list(sol)
    res = F(sol)
    return [str(s) for s in sol], max(abs(r) for r in (res if hasattr(res, '__len__') else [res]))


def teeth():
    """toy: x^2 + y^2 = 2 and x = y with x, y in [0.1, 10]: reach must keep a box around (1, 1); press must give 1 to 30 digits"""
    gates = [Gate('circle', lambda p: (10 ** p['x']) ** 2 + (10 ** p['y']) ** 2, 1.9, 2.1),
             Gate('diag', lambda p: p['x'] - p['y'], -0.01, 0.01)]
    keep, n = reach(dict(x=(-1.0, 1.0), y=(-1.0, 1.0)), gates, tol=0.005)
    M = merge(keep)['ALL']; ok1 = M is not None and M['x'][0] <= 0 <= M['x'][1]
    from mpmath import mpf
    sol, res = press(lambda v: [v[0] ** 2 + v[1] ** 2 - 2, v[0] - v[1]], [10 ** (0.5 * sum(M['x'])), 10 ** (0.5 * sum(M['y']))])
    ok2 = abs(mpf(sol[0]) - 1) < mpf('1e-28') and res < mpf('1e-28')
    return dict(boxes_checked=n, survivors=len(keep), x_range=M['x'] if M else None, press=sol[0][:32], PASS=ok1 and ok2)


if __name__ == '__main__':
    print(json.dumps(teeth(), default=str))
