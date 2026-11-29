"""D2535 (PREREG_D2535_SET3): sectors charged under the hidden SU(4)."""
import json, os
S = {'U4': [(1,0),(3,1),(3,-1)], 'L': [(0,1),(1,0),(0,-1)], 'R': [(0,1),(0,-1),(1,0)], 'h': [(1,0),(1,1),(1,-1)]}
N = {'U4': 4, 'L': 2, 'R': 2, 'h': 4}
for k in list(S): S[k + "'"] = [(n, -m) for n, m in S[k]]; N[k + "'"] = N[k]
I = lambda a, b: [na*mb - ma*nb for (na, ma), (nb, mb) in zip(S[a], S[b])]
rows, nf_chiral, nf_n2 = {}, 0, 0
for b in ['U4', "U4'", 'L', "L'", 'R', "R'", "h'"]:
    t = I('h', b); p = t[0]*t[1]*t[2]; kind = 'chiral' if all(t) else ('N=2' if sum(x == 0 for x in t) == 1 else 'N=4/parallel')
    fl = abs(p)*N[b] if kind == 'chiral' else (abs([x for x in t if x][0]*[x for x in t if x][1])*N[b] if kind == 'N=2' else 0)
    if b == "h'": fl = abs(p)   # h-h' gives antisymmetric/symmetric reps, counted separately
    rows[b] = dict(per_torus=t, product=p, kind=kind, su4_fund_count=fl)
    if b != "h'":
        if kind == 'chiral': nf_chiral += fl
        elif kind == 'N=2': nf_n2 += fl
out = dict(rows=rows, fundamentals_chiral=nf_chiral, fundamentals_N2=nf_n2, Nf_chiral_pairs=nf_chiral/2, Nf_N2_pairs=nf_n2/2)
out['verdict'] = 'SAFE' if out['Nf_chiral_pairs'] < 4 else 'RISK (needs the chiral flavours massive)'
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../field_tests/results/d2535_hidden_flavours.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
