"""D2468: hidden/visible shape-slope ratios in stored Z6' survivors (PREREG_D2468)."""
import json, os, collections
s = json.load(open(os.path.join(os.path.dirname(__file__), 'z6p_scan3a.json')))['survivors']
slope = lambda c: abs(-(2/3)*(c[3] - c[2]))
acount = collections.Counter(tuple(x['a'][:4]) for x in s)
rmins = []; zero_a = 0
for x in s:
    sa = slope(x['a'])
    if sa == 0: zero_a += 1; continue
    hs = [slope(h[1]) for h in x['hidden'] if slope(h[1]) > 0]
    if hs: rmins.append(min(hs)/sa)
best = min(rmins) if rmins else None
out = dict(n=len(s), a_cycles={str(k): v for k, v in acount.items()}, zero_slope_SU3=zero_a, n_with_hidden_slope=len(rmins),
           R_min_smallest=best, R_min_hist=dict(collections.Counter(round(r, 3) for r in rmins)),
           verdict=('REACHABLE' if best is not None and best <= 0.44 else 'OUT OF REACH (sample)'))
print(json.dumps(out)); json.dump(out, open('field_tests/results/d2468_slopes.json', 'w'), indent=1)
