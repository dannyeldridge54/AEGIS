import itertools, json, sys
sys.path.insert(0, '.')
exec(open('c13_fold.py').read().split("def fermat")[0])     # Fold, matrix
def monomials(w, d):
    out = []
    for e0 in range(d//w[0] + 1):
        for e1 in range((d - e0*w[0])//w[1] + 1):
            for e2 in range((d - e0*w[0] - e1*w[1])//w[2] + 1):
                for e3 in range((d - e0*w[0] - e1*w[1] - e2*w[2])//w[3] + 1):
                    r = d - e0*w[0] - e1*w[1] - e2*w[2] - e3*w[3]
                    if r % w[4] == 0: out.append((e0, e1, e2, e3, r//w[4]))
    return out
def quasi_smooth(monos):
    for k in range(1, 6):
        for I in itertools.combinations(range(5), k):
            Iset = set(I)
            if any(all(m[j] == 0 for j in range(5) if j not in Iset) for m in monos): continue
            js = set()
            for j in range(5):
                if j in Iset: continue
                if any(m[j] == 1 and all(m[l] == 0 for l in range(5) if l not in Iset and l != j) for m in monos): js.add(j)
            if len(js) < len(I): return False, I
    return True, None
out = {'validation': {}}
for name, ws, d in [('quintic', (1,1,1,1,1), 5), ('P11169[18]', (1,1,1,6,9), 18), ('P11222[8]', (1,1,2,2,2), 8), ('P11226[12]', (1,1,2,2,6), 12),
                    ('P1,1,2,8,12[24]', (1,1,2,8,12), 24), ('P11114[8]', (1,1,1,1,4), 8)]:
    out['validation'][name] = quasi_smooth(fermat(ws, d))[0] if 'fermat' in dir() else None
