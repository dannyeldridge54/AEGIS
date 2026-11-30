"""C60d: visible configs with U(3) on E15^0 (rank 5), U(2) on another copy, all 32 B-fields; best I = 3 per (beta, b)."""
exec(open('c60_common.py').read())
a = cop[(15, 0)]; res = []
for beta in itertools.product((0, 1), repeat=5):
    B = Bfield(beta); Ca = sorted(curly(a, B), key=lambda t: t[0])[:150]
    for rb in (14, 16, 17, 18):
        b = cop[(rb, 0)]
        if not np.any(Ke[a, b]): continue
        Cb = sorted(curly(b, B), key=lambda t: t[0])[:60]; best = None
        for (ca, Fa), (cb, Fb) in itertools.product(Ca, Cb):
            if abs(abs(float(Fa @ Ke[a] @ I[b] - Fb @ Ke[b] @ I[a])) - 3) > 1e-9: continue
            tot = 3*ca + 2*cb
            if tot > 8.32 or (best and tot >= best['total']): continue
            if joint_J([(a, Fa), (b, Fb)])[0]: best = dict(beta=beta, a=lab[a], b=lab[b], total=tot, Fa=Fa.tolist(), Fb=Fb.tolist())
        if best: res.append(best)
res.sort(key=lambda r: r['total']); print(len(res), [ (r['b'], r['beta'], r['total']) for r in res[:6]])
json.dump(res, open('C60_Bfield_families_E15.json', 'w'), indent=1, default=int)
