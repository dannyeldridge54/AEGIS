"""Picture role, no model: draws its own numbers as SVG pictures (plan step 14).

field_svg()      the potential F = (4/9) y^2 |grad ln E(S,3/2)|^2 over the lattice's home region, knots i and rho marked
trajectory_svg() how many tool checks passed over time, from the store
Pictures are drawn from computed numbers only; nothing is invented.
"""
import math, threading
from . import tools

_cache = {}
_lock = threading.Lock()

def _colour(t):                       # t in [0,1] -> dark blue .. teal .. yellow
    stops = [(0, (20, 24, 82)), (0.5, (30, 150, 140)), (1, (250, 220, 70))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if t <= b:
            u = (t - a) / (b - a)
            return '#%02x%02x%02x' % tuple(int(ca[i] + u * (cb[i] - ca[i])) for i in range(3))
    return '#fadc46'

def field_grid(nx=24, ny=20, x0=-0.5, x1=0.5, y0=0.75, y1=2.0):
    cells = []
    for j in range(ny):
        y = y0 + (j + 0.5) * (y1 - y0) / ny
        for i in range(nx):
            x = x0 + (i + 0.5) * (x1 - x0) / nx
            inside = x * x + y * y >= 1.0
            cells.append((i, j, x, y, tools._F(x, y) if inside else None))
    return cells, (nx, ny, x0, x1, y0, y1)

def field_svg(W=480, H=400):
    with _lock:
        if 'field' in _cache: return _cache['field']
    cells, (nx, ny, x0, x1, y0, y1) = field_grid()
    vals = [c[4] for c in cells if c[4] is not None]
    lo, hi = min(vals), max(vals)
    L, B = 40, 30; pw, ph = W - L - 30, H - B - 30; cw, ch = pw / nx, ph / ny
    X = lambda x: L + (x - x0) / (x1 - x0) * pw
    Y = lambda y: 20 + ph - (y - y0) / (y1 - y0) * ph
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="11">',
           f'<rect width="{W}" height="{H}" fill="#0d1117"/>',
           f'<text x="{L}" y="14" fill="#e6edf3">Potential F, home region (colour: {lo:.2g} dark to {hi:.2g} bright)</text>']
    for i, j, x, y, f in cells:
        if f is None: continue
        t = math.sqrt((f - lo) / (hi - lo)) if hi > lo else 0
        out.append(f'<rect x="{L + i * cw:.1f}" y="{20 + ph - (j + 1) * ch:.1f}" width="{cw + 0.5:.1f}" height="{ch + 0.5:.1f}" fill="{_colour(t)}"/>')
    pts = ' '.join(f'{X(math.cos(a)):.1f},{Y(math.sin(a)):.1f}' for a in [math.pi / 3 + k * (math.pi / 3) / 40 for k in range(41)])
    out.append(f'<polyline points="{pts}" fill="none" stroke="#e6edf3" stroke-width="1"/>')
    for nm, (x, y) in (('i', (0, 1)), ('rho', (-0.5, math.sqrt(3) / 2)), ('rho', (0.5, math.sqrt(3) / 2))):
        out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="none" stroke="#ff7b72" stroke-width="2"/><text x="{X(x) + 6:.1f}" y="{Y(y) - 6:.1f}" fill="#ff7b72">{nm}</text>')
    for v in (-0.5, 0, 0.5): out.append(f'<text x="{X(v) - 8:.1f}" y="{H - 10}" fill="#8b949e">{v:g}</text>')
    for v in (1.0, 1.5, 2.0): out.append(f'<text x="4" y="{Y(v) + 4:.1f}" fill="#8b949e">{v:g}</text>')
    out.append(f'<text x="{X(0.25):.1f}" y="{H - 10}" fill="#8b949e">x</text><text x="4" y="{Y(1.75):.1f}" fill="#8b949e">y</text></svg>')
    svg = '\n'.join(out)
    with _lock: _cache['field'] = svg
    return svg

def trajectory_svg(rows, W=480, H=200):
    """rows: store.trajectory() daily lines; draws the share of checks that passed, day by day."""
    pts = sorted((r['day'], r.get('pass_share'), r.get('checks', 0)) for r in rows or [] if r.get('pass_share') is not None)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="11"><rect width="{W}" height="{H}" fill="#0d1117"/>',
           '<text x="40" y="14" fill="#e6edf3">Share of its checks that passed, by day</text>']
    if pts:
        n = len(pts); X = lambda k: 40 + (k + 0.5) * (W - 50) / n; Y = lambda v: H - 30 - v * (H - 55)
        out.append('<polyline fill="none" stroke="#2dd4bf" stroke-width="2" points="%s"/>' % ' '.join(f'{X(k):.1f},{Y(p[1]):.1f}' for k, p in enumerate(pts)))
        for k, (d, v, c) in enumerate(pts):
            out.append(f'<circle cx="{X(k):.1f}" cy="{Y(v):.1f}" r="3" fill="#2dd4bf"/><text x="{X(k) - 14:.1f}" y="{H - 12}" fill="#8b949e">{d[5:]}</text>')
        out.append(f'<text x="4" y="{Y(1) + 4:.1f}" fill="#8b949e">100%</text><text x="4" y="{Y(0) + 4:.1f}" fill="#8b949e">0%</text>')
    else:
        out.append('<text x="40" y="100" fill="#8b949e">no days recorded yet</text>')
    out.append('</svg>')
    return '\n'.join(out)

def warm():
    threading.Thread(target=field_svg, daemon=True).start()
