"""C293 (exploratory, exact math): the tree that grows from the C^3/Z3 quiver's centre. Its node ranks under Seiberg duality are Markov triples
x^2+y^2+z^2 = 3xyz (exceptional collections on P^2). Along the tree: primes, the Fibonacci branch (golden), the Pell branch (silver), Lagrange numbers."""
import math, json, os
def isprime(n): return n > 1 and all(n % p for p in range(2, min(int(n**0.5), 4000) + 1))  # n < 1e7: trial division to 3163 is exact
def tree(depth):
    out, front = {(1, 1, 1)}, [(1, 1, 1)]
    for _ in range(depth):
        new = []
        for t in front:
            for i in range(3):   # mutate one rank: x -> 3yz - x (one Seiberg duality on one node)
                a = list(t); o = [a[j] for j in range(3) if j != i]; a[i] = 3*o[0]*o[1] - a[i]; s = tuple(sorted(a))
                if s not in out: out.add(s); new.append(s)
        front = new
    return sorted(out, key=max)
T = [t for t in tree(12) if max(t) < 10**7]; M = sorted({x for t in T for x in t})
assert all(a*a + b*b + c*c == 3*a*b*c for a, b, c in T)
fib = [m for m in M if m in {1, 2, 5, 13, 34, 89, 233, 610, 1597, 4181, 10946}]   # odd-index Fibonacci: the branch (1, 1, F_odd)
pell = [m for m in M if m in {1, 2, 5, 29, 169, 985, 5741, 33461}]               # odd Pell: the branch (2, P, P')
lag = {m: math.sqrt(9 - 4/m**2) for m in M[:8]}
# growth of the ranks along each branch -> golden^2 and silver^2
gF = 233/89; gP = 5741/985
res = dict(triples=len(T), markov=M[:20], primes=[m for m in M if isprime(m)][:15], prime_share=sum(isprime(m) for m in M)/len(M),
           fibonacci_branch=fib, pell_branch=pell, growth_fib=gF, golden_sq=((1+5**.5)/2)**2, growth_pell=gP, silver_sq=(1+2**.5)**2,
           lagrange={m: round(v, 6) for m, v in lag.items()}, lagrange_first=dict(sqrt5_golden=5**.5, sqrt8_silver=8**.5, limit=3.0),
           labels=dict(fact='Markov tree, primes, Fibonacci/Pell branches, Lagrange spectrum (Markov 1879, Hurwitz); Markov triples = ranks of exceptional collections on P^2, i.e. the Seiberg-duality tree of the C^3/Z3 quiver (Cachazo-Fiol-Intriligator-Katz-Vafa hep-th/0110028; Franco-Hanany-He-Kazakopoulos hep-th/0306092 duality trees and walls)',
                       open='whether the UFE runs this cascade (a duality cascade needs fractional branes / unequal ranks at the point); not in the engine yet'))
os.makedirs('cloud_runs', exist_ok=True); json.dump(res, open('cloud_runs/C293_markov_tree.json', 'w'), indent=1); print(json.dumps(res, indent=1))
