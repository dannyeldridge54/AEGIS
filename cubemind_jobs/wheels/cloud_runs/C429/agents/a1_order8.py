"""A1 to order 8 (read-only import of e2_vacuum.higher_order_test). On the flat plane the G_SL characters reduce to Z10 with X charge 1, Y charge 3
(a1_chars.py): allowed plane monomials X Y^3 (k=4), X^4 Y^2 (6), X^2 Y^6 + X^7 Y (8), ... The quartic triple-root line is Y = 0 (pure X);
F-flat along it until a term linear in Y with no other Y: first X^7 Y at order 8. Test: |grad Q_k| at the pure-X unit vector, k = 4, 6, 8."""
import os, sys, json, time
os.environ['R2_CHECKPOINTS'] = '/tmp/claude-0/agentA/ckpt'
LAB = '/home/claude/wheels_repo/cubemind_jobs/wheels/r2engine/lab'; sys.path[:0] = [LAB, os.path.dirname(LAB)]
import numpy as np, e2_vacuum as EV
sol = json.load(open('/home/claude/wheels_repo/cubemind_jobs/wheels/vacuum_reach.json'))['a723d5aa1c7b:x2']['vac_solved']
order = int(sys.argv[1]); t0 = time.time()
r = EV.higher_order_test(sol, order=order, max_order=8, return_store=True)   # stabilised_order stays None (root test sees the double root); we read the store
P = EV.periods_cached(order); S = P.S; inv = set(P.defs); non = [K for K in EV.all_deformations(S) if K not in inv]
keys = [EV.char_key(K, S) for K in non]; null = np.array(r['_null']); st = r['_store']; smax = r['_smax']
sup = sorted({i for v in null for i in range(len(non)) if abs(v[i]) > 1e-8}); cls = sorted({keys[i] for i in sup})
def pure(c):                                                     # vector in the null plane supported only on character class c
    mask = np.array([keys[i] != c for i in range(len(non))]); A = null[:, mask].T
    _, s, Vh = np.linalg.svd(A); w = Vh[-1].conj(); v = w @ null; return v / np.linalg.norm(v), s[-1]
out = dict(order=order, counts={k: len(st.get(k, [])) for k in range(3, 9)})
for name, c in zip(('X', 'Y'), cls):
    v, res = pure(c)
    Qv = lambda k, vv: sum(w * np.prod([vv[i] for i in combo]) for combo, w in st.get(k, []))
    def grad(k, h=1e-5):                                         # gradient in the plane (2 complex directions: null basis)
        return np.linalg.norm([(Qv(k, v + h * e) - Qv(k, v - h * e)) / (2 * h) for e in null])
    out[name] = dict(purity_residual=float(res), **{f'grad{k}_rel': float(grad(k) / smax) for k in (4, 6, 8)},
                     **{f'Q{k}_rel': float(abs(Qv(k, v)) / smax) for k in (4, 6, 8)})
out['Q8_max_rel'] = (r.get('order8') or {}).get('Q_max_rel'); out['seconds'] = time.time() - t0
print(json.dumps(out, indent=1)); json.dump(out, open(f'/tmp/claude-0/agentA/a1_order8_{order}.json', 'w'), indent=1)
