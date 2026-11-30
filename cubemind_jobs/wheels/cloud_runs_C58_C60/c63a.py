"""C63a: curves between each copy (k=0) and each plain divisor: meet?, 2g-2 = int E D (E + D), genus. Vector-like pairs need g >= 1 (or several components)."""
exec(open('c60_common.py').read())
rows = []
for r in CL:
    e = cop[(r, 0)]
    for x, (rr, k) in enumerate(lab):
        if k != -1 or rr in (0, 1): continue
        if not np.any(np.abs(Ke[e, x]) > 1e-9): continue
        t = float(np.einsum('ijk,i,j,k', Ke, I[e], I[x], I[e] + I[x])); rows.append((r, rr, t, (t + 2)/2))
print('copy-plain curves:', len(rows)); [print('  E%d x D%d: 2g-2 = %g, g = %g' % row) for row in rows]
json.dump(rows, open('C63_copy_plain_curves.json', 'w'))
