"""teeth for kmi.py (run: python test_kmi.py)."""
import math, kmi

def test_vacuum_stationary():      # the solved vacuum is an uplifted Minkowski stationary point at the input Vol
    M = kmi.Blowup(6.74e4, 3.79, 0.1065, -72); h = 1e-6; L = math.log(M.Vol)
    f = lambda l: M.U(math.exp(l), M.ts_at(math.exp(l)), M.tn0)
    assert abs((f(L + h) - f(L - h))/(2*h)) < 1e-6*abs(M.F(M.Vol, M.ts0, M.tn0)) and abs(f(L)) < 1e-10*abs(M.D/M.Vol**M.nup)

def test_blowup_cq_limit():        # CQ hep-th/0509012: n_s ~ 1 - 2/N*, r tiny (< 1e-9)
    o, _, _ = kmi._run(6.74e4, 3.79, 0.1065, -72, 'blowup')
    assert abs((1 - o['n_s']) - 2/o['N_star'])/(2/o['N_star']) < 0.05 and o['r'] < 1e-9

def test_blowup_stability_matches_cq():   # numeric runaway <=> CQ footnote 9.5 lnV rho > 1
    o, _, _ = kmi._run(6.74e4, 3.79, 0.1065, -72, 'blowup')
    assert o['hold'] is False and o['cq_index'] > 1 and o['rise_over_barrier'] > 1

def test_fibre_benchmark():        # CBQ 0808.0691: R -> 0, N ~ 58 gives n_s ~ 0.970, r ~ 0.005 (6(1-n_s)^2-ish)
    M = kmi.Fibre(1e3, 1.0, 0.1065, C2=1e-3); tr = M.trajectory()
    o = kmi._readout(tr['phi'], tr['U'], tr['dU'], tr['d2U'], lambda Vs, Ve: 58.0)
    assert abs(o['n_s'] - 0.970) < 0.004 and 0.003 < o['r'] < 0.008

def test_cobe_roundtrip():
    for m in ('blowup', 'fibre'):
        V = kmi.vol_cobe(3.79, 0.1065, -72, m); o, _, _ = kmi._run(V, 3.79, 0.1065, -72, m)
        assert abs(math.log(o['A_s']/kmi.A_OBS)) < 1e-3

def test_front_door():
    o = kmi.kmi(6.74e4, 3.79, 0.1065, -72, 'blowup')
    for k in ('A_s', 'n_s', 'r', 'N_star', 'H', 'Vol_COBE', 'light_ns', 'light_cobe', 'verdict'): assert k in o
    assert o['light_hold'] == 2 and o['verdict'].startswith('OUT')

if __name__ == '__main__':
    for n, f in list(globals().items()):
        if n.startswith('test_'): f(); print('PASS', n)
