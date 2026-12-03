"""patch_flav: U42 fermion wheel re-scored with the standard leading-order flavour mechanism for D3-branes at toric
del Pezzo singularities (Krippendorf-Dolan-Maharana-Quevedo, arXiv:1002.1790, eqs.(9)-(11),(17)-(21),(26)-(31)).
Tree level: holomorphic Yukawas are +-1 dimer couplings times Higgs vevs; det Y = 0 always (eq.(10)/(11) zero mode), so the
first family is exactly massless in every sector; m/M and CKM are fixed by vev ratios <Phi>/Lambda = KNOBS; for dP>=2 the
paper finds tree-level CKM not realistic (Sec. 5.1.2). The mechanism is silent on neutrinos (nu_split, PMNS untouched).
Result: the honest lights for up/down/lepton masses and CKM are OUT (first-family ratio = 0 gives log-pull ~ -46..-60;
best knob-tuned CKM th13 pull +20). The patch therefore cannot turn U42 IN; it records the mechanism's verdict."""
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LABEL = 'CONDITIONAL'
SOURCE = 'arXiv:1002.1790 eqs.(10),(11),(17)-(21),(26)-(31); Sec.5.1.2 (dP>=2 tree-level CKM not realistic)'
KNOBS = ['r_u=<Phi>/Lambda (up)', 'r_d (down)', 'r_e (lepton)', 'vev ratios Lambda Y/(X Phi), Z/X (CKM)']
_OUT = 2.0   # live_board L['OUT']

def _scored():
    import flav_candidate as C
    Yu, Yd, Ye = C.knob_best(); _, lights, P = C.score(Yu, Yd, Ye); return lights, P

def wrap(fn):
    def new(**kw):
        out = dict(fn(**kw))
        lights, _ = _scored()
        val = {'IN': 0.0, 'EDGE': 1.0, 'OUT': 2.0}
        for k in ('up_masses', 'down_masses', 'lepton_masses', 'CKM'):
            out['light_' + k] = max(out.get('light_' + k, _OUT), val[lights[k]])   # never better than the mechanism allows
        return out
    return new

PATCH = {'U42': wrap}

def SELFCHECK():
    """Reproduces 1002.1790 eq.(10) (dP0 eigenvalues (0,s,s)) and eq.(11) (dP1 eigenvalues (0, |Y|^2+r^2(|X|^2+|Z|^2), |X|^2+|Y|^2+|Z|^2))."""
    import flav_candidate as C
    c = C.selfcheck(); return bool(c['eq10_dP0_(0,s,s)'] and c['eq11_dP1_PASS'])
