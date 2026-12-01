"""C316 (measurement, Danny 13:41): break every knob-held gap down - for each live knob: its fitted value, the window the data allow (lungs breath),
how tight that is, which lights it holds and how hard, and which gaps it holds. A narrow window = a sharp target for a derivation."""
import json, math, collections
st = json.load(open('cloud_runs/C191_fitall_quiver_onehost_lbu.json'))['state']; C = json.load(open('cloud_runs/CONTAINERS_quiver_onehost_lbu.json'))
X = json.load(open('cloud_runs/explorer/data.json')); M = json.load(open('cloud_runs/SYSTEM_MAP.json'))
held = {g: v for g, v in M['gaps'].items() if v['status'] == 'held by knobs'}
by_knob = collections.defaultdict(list)
for g, v in held.items():
    for k in v.get('held_by', []): by_knob[k].append(g)
rows = []
for k, gaps in sorted(by_knob.items(), key=lambda t: -len(t[1])):
    val = st.get(k); w = (C.get(k) or {}).get('window')
    if w and val not in (None, 0) and w[0] > 0 and w[1] > 0: width = math.log10(w[1]/w[0]); rel = f'x{w[1]/w[0]:.3g}'
    elif w: width = None; rel = f'{w[0]:.3g} .. {w[1]:.3g}'
    else: width = None; rel = 'no window measured'
    mv = X['moves'].get(k, {}); top = sorted(mv.items(), key=lambda t: -abs(t[1]))[:3]
    rows.append(dict(knob=k.replace('knob_', ''), value=val, window=w, span=rel, decades=width, gaps=sorted(gaps), lights=[l for l, _ in top],
                     sharp=('sharp target' if width is not None and width < 0.3 else 'loose' if width is not None else '-')))
out = dict(knobs=len(rows), held_gaps=len(held), rows=rows)
json.dump(out, open('cloud_runs/C316_knob_measure.json', 'w'), indent=1, default=str)
L = ['# C316 - every knob-held gap broken down (measurement)', '', '| Knob | Fitted value | Window the data allow | Span | Gaps it holds | Main lights it moves |', '|---|---|---|---|---|---|']
for r in rows:
    L.append(f"| {r['knob']} | {r['value']:.4g} | {r['window'] and '%.4g - %.4g' % tuple(r['window'])} | {r['span']} ({r['sharp']}) | {', '.join(r['gaps'])} | {', '.join(r['lights'])} |" if isinstance(r['value'], (int, float)) else f"| {r['knob']} | {r['value']} | {r['window']} | {r['span']} | {', '.join(r['gaps'])} | {', '.join(r['lights'])} |")
open('C316_KNOB_MEASURE.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
