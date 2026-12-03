import kmi, math, numpy as np, itertools
def ratio(Vol, W0, gs, chi, **kw):
    M = kmi.Blowup(Vol, W0, gs, chi, **kw); L0 = math.log(Vol); g = np.linspace(L0, L0+10, 160)
    f = lambda lv, tn: M.U(math.exp(lv), M.ts_at(math.exp(lv)), tn)
    u0 = np.array([f(x, M.tn0) for x in g]); return f(L0, M.tn0*8 + 10)/u0.max(), M
rows = []
for Vol, An, Ns, gs in itertools.product([1e3, 1e4, 6.74e4, 1e6, 1e8], [1.0, 1e-2, 1e-4], [1, 3, 10], [0.1065, 0.05]):
    try:
        q, M = ratio(Vol, 3.79, gs, -72, a_s=2*math.pi/Ns, A_n=An)
        rows.append((Vol, An, Ns, gs, q, M.As, M.ts0, M.tn0, M.N_s_equiv))
    except Exception as e:
        rows.append((Vol, An, Ns, gs, float('nan'), 0, 0, 0, 0))
for r in rows: print('Vol %.0e A_n %.0e N_s %2d gs %.4f  rise/barrier %6.2f  A_stab %.2e ts %.2f tn %.2f Neq %.2f' % r)
