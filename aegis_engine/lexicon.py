"""Terminology layer: every term, constant and connection-number class gets an id, a hash, a value/symbol, links to fields and notes, and aliases.
Connection numbers (Danny's ladder, H-D2578 / D2589 / D2605-D2608): the count of connection points a structure has names its class."""
import hashlib, json, math, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
CONNECTION_CLASSES = {
 0: ('zero bracket (0)', 'the null centre: two opposite factors cancel (H-D2608, D2608 p = 0)'),
 1: ('flip-flop / torus', 'one closed loop: out through the hole, back around the rim (H-D2592, D2605)'),
 2: ('mirror pair', 'equal-and-opposite partners: the volume and its bond (H-D2605), + and - ends of a string (H-D2555)'),
 3: ('triangle / compass triad', 'three vectors and a voter (COMPASS_STANDARD); 1-2-3 triangle (H-D2578)'),
 4: ('cube', '1-2-3 + 4 (H-D2578)'),
 5: ('cube + centre', 'the cube with its centre joined to the triangle (H-D2578)'),
 6: ('hexagon / doubling circle', '1-2-4-8-7-5 mod 9 (D2593)'),
 13: ('thirteen-point ladder', 'left 6 + right 6 + centre (twin ladder; D2589)'),
}
TERMS = [
 # mathematical constants and simplifications
 ('pi', 'π', math.pi, 'constant', None, 'circle constant'),
 ('e', 'e', math.e, 'constant', None, 'Euler number'),
 ('zeta3', 'ζ(3)', 1.2020569031595942, 'constant', None, "Apery's constant; alpha'^3 term (BBHL)"),
 ('zeta2', 'ζ(2)', math.pi**2/6, 'constant', None, 'Basel sum'),
 ('E_rho_3/2', 'E(ρ,3/2)', 8.89274510040, 'constant', None, 'Eisenstein series at rho; = (sqrt3/2)^{3/2} 6 zeta(3/2) L(3/2, chi_-3) (D2592)'),
 ('plateau_7.2983', '16ζ(2)/(3ζ(3))', 16*(math.pi**2/6)/(3*1.2020569031595942), 'constant', None, 'plateau coefficient (A6)'),
 ('rho', 'ρ', complex(0.5, math.sqrt(3)/2), 'point', 3, 'orbifold point e^{i pi/3}; v6 vacuum; Z3'),
 ('i', 'i', complex(0, 1), 'point', 2, 'orbifold point; Z2'),
 ('sqrt3/2', '√3/2', math.sqrt(3)/2, 'constant', None, 'Im rho'),
 ('x_dilution', 'x', 1 - 9*math.sqrt(3)/56, 'derived', None, 'visible dilution 1 - 9 Im(rho)/28'),
 ('chi12', 'χ', 12, 'integer', None, 'Euler number of the carried-forward CY'),
 ('vol_ads', 'Vol_AdS', None, 'derived', None, 'two-term AdS minimum 1.111e4'),
 ('vol_up', 'Vol_up', None, 'derived', None, 'Minkowski-uplifted minimum 1.920e4 (D2603b)'),
 ('r_osc_fit', 'r = 0.598 δ^2.68', None, 'law', None, 'release residual vs misalignment (D2614)'),
 # structures / Danny's terms
 ('flip-flop', '⇄', None, 'structure', 1, 'the volume handed from the inflation hold to the late hold (D2605)'),
 ('torus', '◎', None, 'structure', 1, 'toroidal flow: in through the hole, out the other side (H-D2592)'),
 ('mirror', '⟷', None, 'structure', 2, 'hidden equal-and-opposite partner; corr ~ -1 (D2605)'),
 ('bond', '≈', None, 'structure', 2, 'Kahler bond to the inflation sector, beta (T+Tbar)|X|^2 (D2604)'),
 ('zero-bracket', '(0)', None, 'structure', 0, 'volume-blind inflation energy, n_X = 2 (D2608)'),
 ('compass', '△', None, 'structure', 3, 'triple modular redundancy: three vectors + voter (COMPASS_STANDARD)'),
 ('helix', '⧖', None, 'structure', 2, 'centre axis binding two strands (H-D2607)'),
 ('vortex', '🌀', None, 'structure', 1, 'the field pulled through one string (H-D2592)'),
 ('lock-and-key', '⚿', None, 'structure', 2, 'alignment of the two strands (D2604, D2614)'),
 ('observer-centre', '⊙', None, 'structure', 0, 'central connection point (H-D2606)'),
 ('twin-ladder', '‖', None, 'structure', 13, 'left 6 + right 6 + centre'),
 ('doubling-circle', '⬡', None, 'structure', 6, 'Rodin circle = orbit of 2 mod 9 (D2593)'),
 # pattern wheel (D2624): shapes the derivations keep repeating
 ('PW1_rate_gate', 'Γ=H', None, 'pattern', 1, 'every connection is a rate equality: release (force=heat), capture (m=H), decay/reheat (Γ=H)'),
 ('PW2_gap_growth', 'r·(a2/a1)', None, 'pattern', 2, 'observable = share at gate 1 x growth between gates, counted only in the era where shares diverge (radiation: a ∝ H^-1/2)'),
 ('PW3_smear', 'Γ(3/2)√2', 1.2533141373155003, 'pattern', 3, 'non-sudden smear: Gamma-function factors of order 1 correct each sudden gate (also F_inf 0.939)'),
 ('PW4_knee', 's/(1+ks)', 0.39, 'pattern', 3, 'linear plateau -> back-reaction knee (-0.39 s) -> saturation where the formula breaks'),
 ('PW5_fail_edge', '∂lock', None, 'pattern', 2, 'locked tests fail exactly at regime edges: a FAIL marks the boundary'),
 ('PW6_exponents', '{2/3,1/2,3,4}', None, 'pattern', 4, 'the engine is built from scaling powers: matter a^-3 (t^2/3), radiation a^-4 (t^1/2); curv_hold ∝ a^3'),
]
def _h(*parts): return hashlib.sha256('|'.join(map(str, parts)).encode()).hexdigest()[:12]
def build():
    notes = open(os.path.join(ROOT, 'theory/pending_docs/D72_D75_weak_spots.md'), errors='ignore').read().lower()
    out = []
    for tid, sym, val, kind, conn, desc in TERMS:
        v = (repr(val) if isinstance(val, complex) else val)
        freq = notes.count(tid.lower().replace('_', ' ')) + (notes.count(sym.lower()) if len(sym) > 1 else 0)
        rec = dict(id=tid, symbol=sym, value=v, kind=kind, connection_number=conn, connection_class=CONNECTION_CLASSES.get(conn, (None,))[0] if conn is not None else None,
                   definition=desc, frequency_in_notes=freq)
        rec['hash'] = _h('term', tid, sym, kind); out.append(rec)
    classes = [dict(id=f'conn-{n}', connection_number=n, name=a, definition=b, hash=_h('conn', n, a)) for n, (a, b) in CONNECTION_CLASSES.items()]
    return dict(terms=out, connection_classes=classes)
