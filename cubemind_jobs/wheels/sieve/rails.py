"""THE SIEVE - rails (SIEVE_DESIGN pass 1B / pass 2.4). A rail is a switch between implementations of one piece of the field:
  master   : a categorical master dial read by field.py (the inflaton branch, the AD cutoff, the fermion model, ...)
  data     : which registry key a data slot reads (regcache.slot), e.g. the DES supernova slot (C287)
  equation : a node implementation registered by intake (sieve.intake), on or off
  vote     : one observable, several mechanisms (wheel_config 'alternatives'): the best one carries the vote
Rails are switched per evaluation; the core puts the active rails into every memo key, so a switch never serves a stale result."""
import json, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = {
    'inflation': dict(options=['fibre', 'blowup', 'loopblowup', 'serapis', 'thread'], what='inflaton branch (field.py)', src='C206-C266'),
    'winding_running': dict(options=[0.0, 1.0], what='gauge running ends at the winding scale M_X (0901.4350)', src='C264'),
    'AD_cut_winding': dict(options=[0.0, 1.0, 2.0], what='AD lift cutoff: M_s / M_X / M_P V^(-1/3) (1207.2771)', src='C266-C267'),
    'fermion_model': dict(options=[1.0, 2.0, 3.0, 4.0, 5.0], what='Yukawa structure on the fermion wheel', src='C114'),
    'AD_flat_n': dict(options=[4.0, 6.0, 8.0], what='AD flat-direction lift order', src='C217'),
    'nu1_cubic_Ms': dict(options=[0.0, 1.0], what='assumptions A1+A2 of the AD route (1 = adopted)', src='C156'),
    'nH_quiver': dict(options=[0.0, 1.0], what='Higgs pairs in the modulus decay from the quiver', src='C318'),
    'sfermion_channel': dict(options=[0.0, 1.0], what='modulus decay into squarks and sleptons', src='C318'),
    'loop_selfconsistent': dict(options=[0.0, 1.0], what='loop blow-up inflation on the host V0 (r = 2 V0/3pi^2 A_s), not the paper benchmark', src='C344'),
    'coupled_de': dict(options=[0.0, 1.0], what='dark energy as the coupled field (C360-C364), dark proton drifting with it via dark_drift', src='C364'),
    'mu_tau_mirror': dict(options=[0.0, 1.0], what='mu-tau reflection symmetry for the neutrino twist', src='C335'),
    'hid_balance': dict(options=[0.0, 1.0], what='hidden condensate at sqrt(m_soft M_s)', src='C331'),
    'dark_photon_plasma': dict(options=[0.0, 1.0], what='dark photon mass = dark plasma frequency at dark recombination', src='C328'),
    'flavour_vev': dict(options=[0.0, 1.0], what='flavour epsilons from one flat-direction coupling knob_kappa (orders 4 up, 5 down)', src='C323'),
    'dark_seed_3vol': dict(options=[0.0, 1.0], what='dark seed dark_mismatch = 3/Vol (post-hoc postulate)', src='C306'),
    'lepton_circulant': dict(options=[0.0, 1.0], what='Z3 circulant lepton rail (Koide-Brannen, postulated)', src='C295'),
    'ckm12_gst': dict(options=[0.0, 1.0], what='Cabibbo from the down-sector texture zero (GST)', src='C299'),
}
EQUATIONS = {}   # filled by sieve.intake: name -> dict(node=..., fn=..., on=False, spec=..., lock=...)

def data_slots():
    try: import regcache as RC; return dict(getattr(RC, 'SLOTS', {}))
    except Exception: return {}

def describe(cand_master):
    """every rail with its options and the setting this candidate uses"""
    import wheel as WH
    out = {k: dict(v, kind='master', active=cand_master.get(k)) for k, v in MASTER.items()}
    for g, ls in WH.CFG.get('alternatives', {}).items(): out['vote:' + g] = dict(kind='vote', options=ls, what='one observable, several mechanisms (best carries the vote)', src='C203', active='best')
    for k, v in data_slots().items(): out['data:' + k] = dict(kind='data', options=v.get('options', []), active=v.get('active'), what=v.get('what', ''), src=v.get('src', ''))
    for k, v in EQUATIONS.items(): out['equation:' + k] = dict(kind='equation', options=[False, True], active=v.get('on', False), what=v.get('what', ''), src=v.get('lock', ''))
    return out

def signature(rails):
    return json.dumps(sorted((rails or {}).items()), default=str)
