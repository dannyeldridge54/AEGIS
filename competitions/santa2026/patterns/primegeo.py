"""Simplify every target to its prime geometry: smooth part (primes <= 1000) x rough part (primes > 1000).
Ask: do targets in the same puzzle share rough primes (a hidden prime node), and do relation strings share them?"""
import json, sys, collections, statistics as st, math
sys.path.insert(0, 'src'); from scorer import load_puzzles
from sympy import factorint
P = load_puzzles('data/puzzles.csv'); G = json.load(open('compass_groups.json'))['groups']
def rels(a, b, qmax=4096):
    x, y = b, a; h0, h1, k0, k1 = 0, 1, 1, 0
    while y:
        c = x // y; x, y = y, x - c*y; h0, h1 = h1, c*h1 + h0; k0, k1 = k1, c*k1 + k0
        if k1 > qmax: return None
        e = b*k1 - a*h1
        if h1 and abs(e) < max(a // h1, 1) >> 12: return h1, k1, e
out = {}; nodes_all = {}
for g, ids in G.items():
    shared_t = []; string_share = []; rand_share = []; smooth_bits = []; node_sizes = []
    for i in ids:
        T = sorted(P[i]['targets']); F = {t: factorint(t) for t in T}
        rough = {t: {q for q in F[t] if q > 1000} for t in T}
        smooth_bits.append(st.mean(math.log2(math.prod(q**e for q, e in F[t].items() if q <= 1000)) / math.log2(t) for t in T))
        cnt = collections.Counter(q for t in T for q in rough[t])
        node = {q: n for q, n in cnt.items() if n >= 2}
        node_sizes += list(node.values()); nodes_all[i] = sorted(node.items(), key=lambda z: -z[1])[:5]
        shared_t.append(st.mean(any(q in node for q in rough[t]) for t in T))
        for a_i, a in enumerate(T):
            for b in T[a_i+1:]:
                s = bool(rough[a] & rough[b])
                (string_share if rels(a, b) else rand_share).append(s)
    out[g] = dict(puzzles=len(ids), smooth_share_of_bits=round(st.mean(smooth_bits), 3), targets_on_shared_prime_node=round(st.mean(shared_t), 3),
                  node_size_mean=round(st.mean(node_sizes), 2) if node_sizes else 0, node_size_max=max(node_sizes) if node_sizes else 0,
                  string_pairs_sharing_prime=round(sum(string_share) / max(len(string_share), 1), 3), n_string_pairs=len(string_share),
                  other_pairs_sharing_prime=round(sum(rand_share) / max(len(rand_share), 1), 4))
for g, v in out.items(): print(g, v)
json.dump(dict(summary=out, nodes=nodes_all), open('prime_geometry.json', 'w'))
