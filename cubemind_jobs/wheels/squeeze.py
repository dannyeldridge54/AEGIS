"""C165 squeeze toolkit (Danny: trap the light between mirrors and push them in).
  squeeze1d   start from last pass's walls; confirm each wall (2 spins if it held), open outward until caught if it moved, halve the gap to tol
  box2d       four mirrors for a pair that acts together: squeeze each axis through the centre of the other, twice
  sig         what a dial's answer depends on: the versions of the units it moved last time + the registry. Unchanged sig + walls held twice -> skip ('holds still')
State in cloud_runs/SQUEEZE_STATE.json: per (candidate, dial): band, sig, stable count, lenses moved."""
import json, os, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
SF = os.path.join(HERE, 'cloud_runs', 'SQUEEZE_STATE.json')
def load():
    try: return json.load(open(SF))
    except Exception: return {}
def save(st): json.dump(st, open(SF, 'w'), indent=1, default=float)
def unit_versions(g):
    out = {}
    for n, w in g['B'].wheels.items():
        r = getattr(w, 'readings', {}) or {}; out[n.split()[0]] = r.get('version') or hashlib.sha256(repr(getattr(getattr(w, 'fn', None), '__code__', b'')).encode()).hexdigest()[:12]
    return out
def sig(g, lenses, extra=''):
    uv = unit_versions(g); units = sorted({l.split(':')[0] for l in lenses})
    reg = hashlib.sha256(open(os.path.join(HERE, 'data_registry.json'), 'rb').read()).hexdigest()[:12]
    fld = hashlib.sha256(open(os.path.join(HERE, 'field.py'), 'rb').read()).hexdigest()[:12]
    return hashlib.sha256((repr([(u, uv.get(u)) for u in units]) + reg + fld + extra).encode()).hexdigest()[:16]
def squeeze1d(score, x0, box, prev, lin, tol=0.01):
    """score(x) -> number (lower better). Returns (band, n_spins, outside_points). prev = (lo, hi) from last pass or None."""
    lo_b, hi_b = box; n = [0]; best = None
    def f(x): n[0] += 1; return score(x)
    best = f(x0); mid = (lambda a, b: (a + b)/2) if lin else (lambda a, b: math.sqrt(a*b))
    def close(inside, outside):
        while (abs(outside - inside) > tol*(hi_b - lo_b)) if lin else (max(outside, inside)/min(outside, inside) > 1 + tol):
            m = mid(inside, outside)
            if f(m) == best: inside = m
            else: outside = m
        return inside, outside
    band, outs = [], []
    for sgn, edge0, bound in ((-1, prev[0] if prev else None, lo_b), (+1, prev[1] if prev else None, hi_b)):
        if edge0 is None or not (min(edge0, x0) >= lo_b and max(edge0, x0) <= hi_b): edge0 = x0
        if edge0 != x0 and f(edge0) != best: inside, outside = x0, edge0           # the wall moved inward
        else:
            inside = edge0; step = (tol*(hi_b - lo_b) if lin else 1 + tol) if edge0 != x0 else ((hi_b - lo_b)*0.05 if lin else 1.25); outside = None   # a remembered wall: first peek just past it
            while True:                                                               # open the mirror until caught
                nxt = inside + sgn*step if lin else (inside*step if sgn > 0 else inside/step); nxt = min(max(nxt, lo_b), hi_b)
                if f(nxt) != best: outside = nxt; break
                if nxt == bound: inside = bound; break
                inside = nxt; step = step*4 if lin else step**4
        if outside is None: band.append(inside); outs.append(None); continue
        inside, outside = close(inside, outside); band.append(inside); outs.append(outside)
    return (min(band), max(band)), n[0], outs
def box2d(score2, c, boxes, prev, lins, tol=0.01, rounds=2):
    """four mirrors: squeeze axis 0 through the centre of axis 1 and vice versa; recentre; repeat."""
    x, y = c; bx = prev[0] if prev else None; by = prev[1] if prev else None; n = 0
    for _ in range(rounds):
        bx, n1, _ = squeeze1d(lambda v: score2(v, y), x, boxes[0], bx, lins[0], tol); x = (bx[0] + bx[1])/2 if lins[0] else math.sqrt(bx[0]*bx[1])
        by, n2, _ = squeeze1d(lambda v: score2(x, v), y, boxes[1], by, lins[1], tol); y = (by[0] + by[1])/2 if lins[1] else math.sqrt(by[0]*by[1]); n += n1 + n2
    return bx, by, n
