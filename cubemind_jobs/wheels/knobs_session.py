"""C161 hands-on knob session: turn knobs on the live field, watch every light move, roll back and forth.
  base(cand)                         the field with every knob off
  turn(cand, **knobs)                set knobs, show every light that moved vs base, counts with/without knob units
  roll(cand, knob, lo, hi, n)        sweep one knob (others held), print the light trail; returns the fit window (all lights at their best)"""
import math, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import field as FD, wheel as WH, scanner as S
def lights(cand, knobs):
    L, *_ = S.spin(cand, over=dict(knobs)); return L
def turn(cand, base=None, **knobs):
    B = base or lights(cand, {}); L = lights(cand, knobs)
    mv = {k: (B.get(k), L.get(k)) for k in sorted(set(B) | set(L)) if B.get(k) != L.get(k)}
    return WH._count(L), mv, L
def roll(cand, knob, lo, hi, n=25, held=None):
    held = dict(held or {}); xs = [lo*(hi/lo)**(i/(n - 1)) for i in range(n)]; trail = []
    for x in xs: L = lights(cand, {**held, knob: x}); trail.append((x, S.score(S.dedupe(L)), L))
    best = min(s for _, s, _ in trail); win = [x for x, s, _ in trail if s == best]
    return dict(window=(min(win), max(win)), best_score=best, trail=[(x, s) for x, s, _ in trail],
                flips=[(round(math.sqrt(a[0]*b[0]), 6), k, a[2].get(k), b[2].get(k)) for a, b in zip(trail, trail[1:]) for k in set(a[2]) | set(b[2]) if a[2].get(k) != b[2].get(k)])
