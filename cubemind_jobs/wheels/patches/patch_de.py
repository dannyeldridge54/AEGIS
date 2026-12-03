"""patch_de: thawing quintessence (single canonical field, string-motivated exponential/fibre slope) replacing the cosmological constant.
V = V0 exp(-lam phi), phi frozen early, V0 shot to Omega_DE; (w0, wa) = CPL least-squares fit of the solved w(a) on z in [0, 1.5].
lam = 2/sqrt(3) (LVS fibre-modulus leading term ~ tau_f^-1 ~ e^{-2 phi/sqrt3}: ESTIMATE/CONDITIONAL, cf. fibre inflation hep-th/0808.0691
and Cicoli-Cunillera-Padilla-Pedro 2112.10779/2112.10783, who find string moduli quintessence is only numerically, not parametrically, controlled).
Thawing calibration wa ~ -1.58 (1+w0): de Putter & Linder 0808.0189 (self-check below reproduces -1.45..-1.57).
Growth: the patch passes the same (w0, wa) to U51 (smooth DE, no DM coupling) - the unit's own growth solver applies.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LABEL = 'CONDITIONAL'
SOURCE = 'arXiv:0808.0189 (thawing calibration wa=-1.58(1+w0)); arXiv:2112.10779, 2112.10783 (LVS moduli quintessence); arXiv:0808.0691 (fibre potential slope); arXiv:2503.14738 (DESI DR2)'
LAM = 2/math.sqrt(3)
KNOBS = ['lam=2/sqrt3 (fibre slope; set by which modulus rolls, not by (gs, W0, Vol)); V0 tuned to Omega_DE (same cc tuning as Lambda)']
_C = {}
def w0wa(lam=None):
    lam = LAM if lam is None else lam
    if lam not in _C:
        import de_candidate as CA
        h = 0.6736; Om, Or = CA.OMH2/h**2, CA.ORH2/h**2; _C[lam] = CA.cpl_fit(CA.background('exp', (lam,), Om, Or))
    return _C[lam]

def _wrap(fn):
    def g(**kw):
        W0, WA = w0wa(); kw = dict(kw)
        if 'w0_thread' in kw: kw['w0_thread'] = W0
        if 'wa_thread' in kw: kw['wa_thread'] = WA
        return fn(**kw)
    return g

PATCH = {u: _wrap for u in ('U50', 'U58', 'U59', 'U62', 'U51', 'U63', 'U49', 'U76', 'U40', 'U18')}

def SELFCHECK():
    """reproduce the published thawing calibration wa/(1+w0) = -1.58 (de Putter-Linder 0808.0189) to 10% for a slow thawer,
    and the LCDM limit (lam -> 0 gives w0 = -1)."""
    w0, wa = w0wa(0.5); r = wa/(1 + w0); w00, _ = w0wa(1e-3)
    return abs(r + 1.58)/1.58 < 0.10 and abs(w00 + 1) < 1e-4
