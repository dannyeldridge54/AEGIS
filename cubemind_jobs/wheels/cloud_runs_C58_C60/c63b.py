exec(open('c60_common.py').read())
pl = [x for x, (r, k) in enumerate(lab) if k == -1 and r not in (0, 1)]; rows = []
for a, b in itertools.combinations(pl, 2):
    if not np.any(np.abs(Ke[a, b]) > 1e-9): continue
    t = float(np.einsum('ijk,i,j,k', Ke, I[a], I[b], I[a] + I[b])); rows.append((lab[a][0], lab[b][0], t, (t + 2)/2))
print([('D%d-D%d' % (a, b), g) for a, b, t, g in rows])
json.dump(rows, open('C63_plain_curves.json', 'w'))
