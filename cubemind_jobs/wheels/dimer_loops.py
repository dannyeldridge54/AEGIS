"""C409 brane-tiling solver for loops of any length (generalises C137 dimer.py, which handled triangles only).
Toric rules: every field in exactly one + term and one - term; #terms = #fields - #nodes (torus Euler); face rule: around every node the links
in->out over all terms form ONE cycle. Controls: C^3/Z3 (unique, cubic) and dP3 18-field (count from dimer.py). Target: dP3 12-field phase (Model I,
hep-th/0205144 sec 4.1: W_I = hex - (rect_0 + rect_60 + rect_-60) + (tri_up + tri_down)), derived here from the quiver alone."""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dimer as D1

def cycles(arrows, maxlen=6):
    """simple directed cycles as tuples of arrow indices (canonical rotation)"""
    out = set(); n = len(arrows)
    def rec(path, nodes):
        last = arrows[path[-1]][2]
        if last == arrows[path[0]][1]:
            i = path.index(min(path)); out.add(tuple(path[i:] + path[:i])); 
        if len(path) == maxlen: return
        for j in range(n):
            if arrows[j][1] == last and j not in path and arrows[j][2] not in nodes[1:]:
                if arrows[j][2] == arrows[path[0]][1] or arrows[j][2] not in nodes: rec(path + [j], nodes + [arrows[j][2]])
    for i in range(n): rec([i], [arrows[i][1], arrows[i][2]])
    return sorted(out)

def faces_ok(arrows, plus, minus, nodes):
    """C137 face rule, any loop length: in each term, an arrow entering v is linked to the next arrow (leaving v); every arrow at v needs
    exactly two links (one per sign) and the link graph at v must be ONE cycle"""
    for v in nodes:
        links = {}
        for t in list(plus) + list(minus):
            L = len(t)
            for p in range(L):
                a, b = t[p], t[(p + 1) % L]
                if arrows[a][2] == v: links.setdefault(a, []).append(b); links.setdefault(b, []).append(a)
        inc = [a for a in range(len(arrows)) if v in (arrows[a][1], arrows[a][2])]
        if any(len(links.get(a, [])) != 2 for a in inc): return False
        seen, stack = set(), [inc[0]]
        while stack:
            x = stack.pop()
            if x in seen: continue
            seen.add(x); stack += links[x]
        if len(seen) != len(inc): return False
    return True

def tilings(arrows, nodes, maxlen=6):
    cyc = cycles(arrows, maxlen); nf = len(arrows); nterms = nf - len(nodes)
    covers = []
    by = {f: [c for c in cyc if f in c] for f in range(nf)}
    def rec(used, chosen):
        free = [f for f in range(nf) if f not in used]
        if not free: covers.append(tuple(sorted(chosen))); return
        f = min(free, key=lambda x: len(by[x]))
        for c in by[f]:
            if not any(x in used for x in c): rec(used | set(c), chosen + [c])
    rec(set(), [])
    out = []
    for p, m in itertools.combinations(covers, 2):
        if len(p) + len(m) != nterms or set(p) & set(m): continue
        if faces_ok(arrows, p, m, nodes): out.append((p, m))
    return out, len(cyc), len(covers)

def show(arrows, terms): return [''.join(arrows[a][0] for a in t) for t in terms]

def c3z3():
    arrows = [(f'{x}{i}', a, (a + 1) % 3) for a in range(3) for i, x in enumerate('XYZ')]
    return tilings(arrows, [0, 1, 2], 3)

def dp3_12():
    names = {}
    arrows = [(f'X{i+1}{(i+1)%6+1}', i, (i + 1) % 6) for i in range(6)] + [(f'X{i+1}{(i+2)%6+1}', i, (i + 2) % 6) for i in range(6)]
    return arrows, tilings(arrows, list(range(6)), 6)

def run():
    T, nc, ncov = c3z3(); ctl1 = len(T) >= 1 and all(len(t) == 3 for p, m in T for t in p + m)
    a18, T18, nt18, nc18 = D1.dp3(); arrows18 = a18
    T18b, _, _ = tilings(arrows18, [0, 1, 2, 3, 4, 5], 3); ctl2 = 2 * len(T18b) == len(T18)   # dimer.py counts ordered (+,-) pairs
    arrows, (T12, ncyc, ncov12) = dp3_12()
    lit = dict(plus={'X12X23X34X45X56X61', 'X13X35X51', 'X24X46X62'}, minus={'X23X35X56X62', 'X13X34X46X61', 'X12X24X45X51'})
    def canon(s):          # rotation-invariant word for a cyclic product of X_ij names
        parts = [s[i:i + 3] for i in range(0, len(s), 3)]; k = parts.index(min(parts)); return ''.join(parts[k:] + parts[:k])
    litp, litm = {canon(x) for x in lit['plus']}, {canon(x) for x in lit['minus']}
    sols = [(sorted(canon(x) for x in show(arrows, p)), sorted(canon(x) for x in show(arrows, m))) for p, m in T12]
    match = [s for s in sols if (set(s[0]) == litp and set(s[1]) == litm) or (set(s[1]) == litp and set(s[0]) == litm)]
    return dict(control_C3Z3=ctl1, control_dP3_18=dict(PASS=ctl2, triangle_solver=len(T18), loop_solver=len(T18b)), cycles_12=ncyc, covers_12=ncov12,
                tilings_12=len(T12), solutions=sols, matches_literature=len(match), unique=len(T12) == 1,
                multiplicities='all 1 (12 distinct bifundamentals): no replicated families in this phase',
                cubic_yukawas=[s for s in (sols[0][0] + sols[0][1] if sols else []) if s.count('X') == 3])

if __name__ == '__main__':
    import json; print(json.dumps(run(), indent=1))
