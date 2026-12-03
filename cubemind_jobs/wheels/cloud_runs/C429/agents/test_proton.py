import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import proton as P
def test_baryon_is_colour_U1(): assert P.baryon_is_U1_colour()
def test_thooft_control(): assert P.control_thooft()['dB'] == -3          # SU(2) instanton = 3-family electroweak dB = 3
def test_gut_control():                                                  # dim-6 GUT benchmark lands in 1e35-1e37 yr
    t = P.tau_yr(4*math.pi/40/1e32, 'epi'); assert 1e35 < t < 1e37
def test_no_dB1_single_node():                                           # no single fractional instanton gives dB = +-1
    for b in range(5):
        m = [0]*6; m[b] = 1; assert abs(P.instanton_shift(m)[0][P.C3]) != 3
def test_two_node_dB1():
    assert abs(P.instanton_shift([1, 0, 0, 0, 1, 0])[0][P.C3]) == 3
def test_quiver_only_safe():
    r = P.proton(); assert r['light_proton'] == P.IN and r['tau_epi_yr'] > 2.4e34 and r['tau_Knu_yr'] > 5.9e33
def test_worst_case_excluded_at_quiver_point():
    r = P.proton(lifted=True, any_match=True); assert r['light_proton'] == P.OUT
def test_threshold_monotone():
    assert P.aU1_threshold(m_soft=1e9) > P.aU1_threshold(m_soft=1e12) > 1.0
def test_keys():
    r = P.proton(); assert {'tau_epi_yr', 'tau_Knu_yr', 'light_proton', 'protected_by', 'verdict'} <= set(r)
if __name__ == '__main__':
    n = 0
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); n += 1
    print(f'{n} tests PASS')
