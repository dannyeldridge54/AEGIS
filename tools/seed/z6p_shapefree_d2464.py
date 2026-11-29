"""D2464: count shape-free stacks among the stored Z6' survivors (PREREG_D2464)."""
import json, os
s = json.load(open(os.path.join(os.path.dirname(__file__), 'z6p_scan3a.json')))['survivors']
free = lambda c: c[0] == c[1] and c[2] + c[3] == 0
nb = sum(free(x['b']) for x in s)
nall = sum(all(free(x[k]) for k in 'abcd') and all(free(h[1]) for h in x['hidden']) for x in s)
per = {k: sum(free(x[k]) for x in s) for k in 'abcd'}
out = dict(n=len(s), N_b=nb, N_all=nall, per_stack_free=per,
           verdict='WAY OUT' if nall else 'PARTIAL' if nb else 'CLOSED (sample)')
print(json.dumps(out)); json.dump(out, open('field_tests/results/d2464_shapefree.json', 'w'), indent=1)
