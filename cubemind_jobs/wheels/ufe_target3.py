"""C429 TARGET3: TARGET2 over every mechanism parameter field.py implements (PREREG_C429_TARGET3)."""
import os, sys, math
os.environ.setdefault('WHEEL_NORECORD', '1'); os.environ.setdefault('LB_TRACK', f'_t3{os.getpid()}')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ufe_target as T1
T1.RAILS.update({'tauY_loop': [0.0, 1.0], 'baryo_mech': [0.0, 'lepto'], 'coupled_de': [0.0, 1.0], 'dark_drift': [0.0, 1.0], 'dd_growing': [0.0, 1.0], 'dd_shape': [0.0, 1.0, 2.0, 3.0], 'AD_cut_winding': [0.0, 1.0, 2.0]})
T1.DIALS.update({'loop_R': [0.6, 0.8, 0.9, 1.0, 1.1, 1.3, 1.6], 'knob_kappa': [0.01, 0.03, 0.05, 0.07, 0.088, 0.1, 0.15, 0.2, 0.3], 'knob_cpAD': [-3.0, -2.0, -1.0, -0.5, -0.1, 0.1, 0.5, 1.0, 2.0, 3.0],
                 'dd_beta': [-0.3, -0.2, -0.1, -0.066, -0.03, 0.03, 0.1, 0.2, 0.3], 'dd_slope': [0.5, 0.8, 1.0, 1.2, 1.5, 2.0, 2.5],
                 'h_thread': [0.66, 0.67, 0.68, 0.70, 0.72], 'loop_phi_coeff': [0.02, 0.04, 0.08, 0.12, 0.2], 'y_nu1': [0.1, 0.3, 0.6, 1.0, 2.0, 3.0],
                 'T_rh': [1e6, 1e7, 1e8, 1e9, 1e10, 1e11, 1e12], 'N_e': [45.0, 50.0, 55.0, 60.0, 65.0]})
import ufe_target2 as T2
if __name__ == '__main__':
    T2.main(sys.argv[1])
