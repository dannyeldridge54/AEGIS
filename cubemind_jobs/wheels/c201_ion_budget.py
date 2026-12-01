"""C201 (lock PREREG_C201) ion budget, committed (referee C204 R3), with the dark temperature from the registry allowance AND from the fitted split, and alpha_D scanned with the solver."""
import math, json, os
import darkmirror as DM, field as FD
HERE = os.path.dirname(os.path.abspath(__file__))
def budget(xi=None, aD_scale=1.0):
    g, d, *_ = FD.wire('quiver_mirror', quiet=True); r = d['m32']*d['Vol']**-1.5/246.0; D = DM.dilations(r)
    da = D['d_a']*aD_scale; X = DM.ionization_at(r, D['d_e'], da, D['d_p'], xi=xi) if (xi is not None or aD_scale != 1.0) else DM.ionization_at(r, D['d_e'], da, D['d_p'])
    if aD_scale != 1.0 and xi is None: X = DM.residual_ionization(D['d_e'], da, D['d_p'], float('%.3g' % DM.dark_radiation(r, DM.branching_max(r, DM._dN_allow()))['xi_today']))
    s = DM.coulomb_sigma_m(da, D['d_p'], 30); Xmax = math.sqrt(1/s); return dict(r=r, X=X, sigma=s, Xmax=Xmax, F=X/Xmax)
if __name__ == '__main__':
    print('control', DM.ionization_control())
    print('registry allowance (dN 0.086):', budget())
    st = json.load(open(os.path.join(HERE, 'cloud_runs', 'C191_fitall_quiver_mirror.json')))['state']; br = st.get('knob_branch', 6.3e-5)
    g, d, *_ = FD.wire('quiver_mirror', quiet=True); r = d['m32']*d['Vol']**-1.5/246.0
    xi_fit = DM.dark_radiation(r, br)['xi_today']; print('fitted split %.3g -> xi %.3g:' % (br, xi_fit), budget(xi=xi_fit))
    for s in (2, 5, 10, 23): print('alpha_D x%d:' % s, {k: round(v, 4) if isinstance(v, float) else v for k, v in budget(aD_scale=s).items()})
