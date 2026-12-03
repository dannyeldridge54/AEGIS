import numpy as np, volstab as vs

def test_vacuum_is_minimum():
    A, xi = vs.lvs_params()
    assert A > 0 and xi > 0
    vac = vs.lvs_vacuum()
    assert vac["Vads"] < 0 and vac["Vbar"] > 0
    assert abs(vac["m32"]*vs.MP/8.9e12 - 1) < 0.01

def test_evaluate():
    o = vs.evaluate()
    assert o["hold"] is False and o["light_lvs_barrier"] == 2
    assert 3e5 < o["ratio"] < 3e6                      # independent of the agentR estimate 4.5e5
    assert o["cklq_kklt_ok"] and o["cklq_lvs_violation"] > 100
    assert o["kmi_r_max_here"] < 1e-8                   # Kahler-moduli inflation can't give r=4.6e-4 here
    assert 100 < o["kmi_V_required"] < 2000             # CBQ 0808.0691 SV sets: Vol ~1.6-1.7e3
    # numeric barrier reproduces the CKLQ scaling H_max ~ m32^{3/2} to O(1)
    assert 0.1 < o["Hmax_numeric_GeV"]/o["cklq_lvs_Hmax_GeV"] < 10

def test_control_small_volume_holds():
    Vreq = vs.required_volume(1.5*np.pi**2*vs.AS_PL*vs.R_TENS)
    E, _ = vs.crit_inflation(Vreq*0.8, ts=vs.TS + np.log(Vreq*0.8/vs.VOL)/vs.AS)
    assert E > 1.5*np.pi**2*vs.AS_PL*vs.R_TENS
