import math, sys; sys.path.insert(0, '/tmp/claude-0/agentC')
from cores import cores, resonant_EB_for, sig_eff_range, sigma_m, A_S, A_T, fm, L3
def test_np_threshold():      # visible: pi(a_s^2+3a_t^2) = 20.4 b
    s = sig_eff_range(1e-9, A_S, 0, .25) + sig_eff_range(1e-9, A_T, 0, .75); assert abs(s*0.3894e-27/1e-24 - 20.4) < 0.3
def test_unitarity_matches_board():   # same ceiling as u57p.sidm_strong at kappa 3500 (3.1e-5)
    assert abs(cores(3500.0)['unitarity_dwarf'] - 3.096e-5)/3.096e-5 < 1e-3
def test_kappa11_natural_out():
    o = cores(11.0); assert 1e-5 < o['sigma_m_dwarf'] < 1e-4 and o['light_cores'] == L3['OUT'] and o['requirement_status'] == 'LENS'
def test_kappa11_np_out():
    o = cores(11.0, model='np_scaled'); assert 1e-3 < o['sigma_m_dwarf'] < 1e-2 and o['light_cores'] == L3['OUT']
def test_kappa3460_unreachable():
    assert resonant_EB_for(3460.0) is None and 'unreachable' in cores(3460.0)['verdict']
def test_resonant_window():
    EB = resonant_EB_for(11.0); o = cores(11.0, model='resonant', E_B=EB)
    assert abs(o['sigma_m_dwarf'] - 1) < 0.05 and o['light_cores'] == L3['IN'] and o['light_cluster'] == L3['IN'] and 2e-3 < EB*1e3 < 6e-3
def test_longrange_negligible():
    o = cores(11.0, alpha_D=0.1); assert o['sigma_dipole_frac'] < 0.01 and o['R7_over_range'] < 1
    assert cores(11.0, alpha_D=1.0)['sigma_m_dwarf'] < 1e-3   # even alpha_D=1 long-range stays tiny
def test_required_flag():
    assert cores(11.0, require_cores=True)['requirement_status'] == 'REQUIRED'
if __name__ == '__main__':
    n = 0
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); n += 1
    print('PASS', n)
