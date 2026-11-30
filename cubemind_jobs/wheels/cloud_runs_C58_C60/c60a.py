"""C60a: sigma-odd B-field (half-shift on E_r^0 - E_r^1) lowers visible flux costs on the copy stacks. Scan all 32 beta choices."""
exec(open('c60_common.py').read())
stk = [cop[(r, 0)] for r in CL]; res = []
for beta in itertools.product((0, 1), repeat=5):
    B = Bfield(beta); C = {a: sorted(curly(a, B), key=lambda t: t[0]) for a in stk}
    best = None
    for a, b in itertools.permutations(stk, 2):
        if not np.any(Ke[a, b]): continue
        for (ca, Fa), (cb, Fb) in itertools.product(C[a][:100], C[b][:100]):
            if abs(abs(float(Fa @ Ke[a] @ I[b] - Fb @ Ke[b] @ I[a])) - 3) > 1e-9: continue
            tot = 3*ca + 2*cb
            if best and tot >= best['total']: continue
            ok, _ = joint_J([(a, Fa), (b, Fb)])
            if ok: best = dict(beta=beta, a=lab[a], b=lab[b], total=tot, Fa=Fa.tolist(), Fb=Fb.tolist())
    if best: res.append(best)
res.sort(key=lambda r: r['total'])
for r in res[:6]: print({k: v for k, v in r.items() if k not in ('Fa', 'Fb')})
json.dump(res, open('C60_Bfield_families.json', 'w'), indent=1, default=int)
