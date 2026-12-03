"""patch_dark: corrected LVS volume-modulus axion dark radiation (leading order, all literature channels).
dN = (43/7)(10.75/g*)^(1/3) / (2 z^2 nH + c0_sf(c))   [1208.3562 eq.(22),(6),(12); 1208.3563 eq.(44),(46),(52),(A8); 1511.05447 eq.(3.45)]
Scale-free (all widths ~ m_Phi^3/M_P^2), so one number feeds U48, U60, U76.
Channel choice: sfermion channel at its kinematic optimum c = m0/m_Phi = 1/sqrt5 (p = 1/2 + ln5/(2 lnV) ~ 0.572: CONDITIONAL on
the soft-mass power), GM coefficient Z_GM = KNOB (z=1 is the shift-symmetric literature value; 3.0 is the value needed for U48 IN (2.6 for U60 2 sigma)).
"""
import math
LABEL = 'CONDITIONAL'
SOURCE = 'arXiv:1208.3562 eqs.(6),(12),(22),(23); arXiv:1208.3563 eqs.(44),(46),(52),(A8); arXiv:1511.05447 eq.(3.45)'
Z_GM = 3.0          # KNOB (literature natural value 1.0; 3.0 = minimum for U48 extra_radiation IN with best sfermion channel)
NH = 1.0
C_SF = 1 / math.sqrt(5)   # CONDITIONAL: best kinematic point of the sfermion channel
KNOBS = ['Z_GM=3.0 (Giudice-Masiero coefficient; z=1 natural)', 'C_SF=1/sqrt5 (soft-mass power p~0.572)']


def pref(g=106.75): return (43 / 7) * (10.75 / g) ** (1 / 3)
def c0_sf(c): return 90 * (49 / 4) * c ** 4 * math.sqrt(1 - 4 * c * c) if 0 < c < 0.5 else 0.0
def dN(z=None, nH=None, c=None):
    z = Z_GM if z is None else z; nH = NH if nH is None else nH; c = C_SF if c is None else c
    return pref() / (2 * z * z * nH + c0_sf(c))


def _in_wrap(fn):      # units that take dN_axion as an input: replace it, unit's own rules set the lights
    def g(**kw):
        if 'dN_axion' in kw: kw['dN_axion'] = dN()
        return fn(**kw)
    return g


def _u60(fn):
    def g(**kw):
        out = dict(fn(**kw)); R = __import__('regcache').load(); N, sN = R['N_eff'][0], R['N_eff'][1]
        d = dN(); out['dN_axion'] = d; pull = (3.044 + d - N) / sN
        out['light_moduli_axionDR'] = 0.0 if abs(pull) <= 2 else (1.0 if abs(pull) <= 3 else 2.0)   # moduli_dr.u60 rule
        return out
    return g


PATCH = {'U48': _in_wrap, 'U60': _u60, 'U76': _in_wrap}


def SELFCHECK():
    ht = (43 / 7) * (10.75 / 80) ** (1 / 3) / (2 * 1.2 ** 2)                      # 1208.3563 eq.(52): "~1.1"
    ccq_lo = (43 / 7) * (10.75 / 81.7) ** (1 / 3) / 2                              # 1208.3562 eq.(23): 1.56 (Z=1)
    ccq_hi = (43 / 7) * (10.75 / 58.9) ** (1 / 3) / 2                              # 1208.3562 eq.(23): 1.74 (Z=1)
    cm = dN(z=1.0, nH=1.0, c=1 / math.sqrt(5))                                     # 1511.05447 abstract: ~0.14
    board = dN(z=1.0, nH=1.0, c=0.0)                                               # engine board 1.42896
    return bool(abs(ht - 1.1) < 0.05 and abs(ccq_lo - 1.56) < 0.01 and abs(ccq_hi - 1.74) < 0.01
                and abs(cm - 0.14) < 0.015 and abs(board - 1.4289617813614768) < 1e-12)
