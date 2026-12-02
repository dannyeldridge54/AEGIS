"""C355 every number, every direction (Danny 18:31: toggles throughout the engine to scale numbers up and down in every direction).
Any number in the engine - a field dial or any unit's output - can be scaled through core.evaluate(scales={name: f}) or by a 'scale:<name>' key in the
record (f < 0 flips its sign). This map walks EVERY number on the board up and down (bisection to x4 and x1/4) and records where the first light
breaks: the window each number lives in, which light holds it on each side, and which numbers are free (nothing on the board pins them).
Runs inside the poles container. Teeth: scale 1 is the record; a scaled output reaches its readers; the record's toggle equals the call argument."""
import json, math, os
REACH, STEPS = math.log(4), 6

def edge(C, cand, st, keep, name, side, pend):
    def bad(t):
        try: e = C.evaluate(cand, st, scales={name: math.exp(side*t)})
        except Exception: return ['CRASH']
        return [l for l in keep if e['lights'].get(l) != 'IN' and l not in pend(e)]
    first = bad(REACH)
    if not first: return None, []
    lo, hi = 0.0, REACH
    for _ in range(STEPS):
        mid = (lo + hi)/2; b = bad(mid)
        if b: hi, first = mid, b
        else: lo = mid
    return math.exp(side*hi), sorted(first)[:4]

def run(cand='quiver_onehost_lbu', state_file='cloud_runs/C191_fitall_quiver_onehost_lbu.json', out='cloud_runs/C355_scales.json'):
    from sieve import core as CO, stepper as SP
    C = CO.Core(); st = json.load(open(state_file))['state']; base = C.evaluate(cand, st); keep = [l for l in base['scored'] if base['lights'][l] == 'IN']
    names = sorted(k for k, v in base['values'].items() if isinstance(v, (int, float)) and not isinstance(v, bool) and v and math.isfinite(v)
                   and not k.startswith(('light_', 'pull_', 'margin_', 'knob_')))
    read = set()   # C355 onion speed-up: only numbers that a deeper unit READS can move a light; a leaf (an output nobody reads) is skipped, not called free
    for u in C.B.order:
        if C.B.wheels.get(u) is not None or u in C.fns: read |= set(C.B._io(u)[0])
    leaves = sorted(n for n in names if n not in read); names = [n for n in names if n in read]
    rows = {}
    for n in names:
        dn, bd = edge(C, cand, st, keep, n, -1, SP.pending); up, bu = edge(C, cand, st, keep, n, 1, SP.pending)
        rows[n] = dict(value=base['values'][n], down=dn, up=up, held_down_by=bd, held_up_by=bu)
    free = sorted(n for n, r in rows.items() if r['down'] is None and r['up'] is None)
    tight = sorted(((max(r['up'] or 4, 1/(r['down'] or 0.25)), n) for n, r in rows.items() if r['down'] or r['up']))[:25]
    res = dict(numbers=len(rows), leaves_skipped=len(leaves), free=len(free), pinned=len(rows) - len(free), tightest=[dict(name=n, within=round(w, 4), **rows[n]) for w, n in tight], rows=rows)
    json.dump(res, open(out, 'w'), indent=1, default=float); return res

def teeth():
    from sieve import core as CO
    C = CO.Core(); st = json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']; b = C.evaluate('quiver_onehost_lbu', st)
    i = C.evaluate('quiver_onehost_lbu', st, scales={'T_d_moduli': 1.0})['lights'] == b['lights']
    e1 = C.evaluate('quiver_onehost_lbu', st, scales={'T_d_moduli': 2.0}); e2 = C.evaluate('quiver_onehost_lbu', dict(st, **{'scale:T_d_moduli': 2.0}))
    x2 = abs(e1['values']['T_d_moduli']/b['values']['T_d_moduli'] - 2) < 1e-12; same = e1['lights'] == e2['lights']
    back = C.evaluate('quiver_onehost_lbu', st)['lights'] == b['lights']
    return i and x2 and same and back, dict(identity=i, output_scaled=x2, record_toggle=same, restored=back)

if __name__ == '__main__':
    import sys, time; os.environ.setdefault('WHEEL_NORECORD', '1')
    if 'teeth' in sys.argv: print(teeth()); raise SystemExit
    t = time.time(); r = run(); print('numbers', r['numbers'], 'leaves skipped', r['leaves_skipped'], 'pinned', r['pinned'], 'free', r['free'], 'seconds', round(time.time() - t, 1))
    for x in r['tightest'][:15]: print('  %-28s within x%-7s down %s up %s | %s / %s' % (x['name'], x['within'], x['down'] and round(x['down'], 4), x['up'] and round(x['up'], 4), x['held_down_by'][:1], x['held_up_by'][:1]))
