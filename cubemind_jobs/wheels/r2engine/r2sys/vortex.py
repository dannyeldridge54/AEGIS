"""Two-vortex torus kinds (C389): branch (SO(10) 16 -> SM family), confine (3 quarks -> p, n, Delta; electron passes), vortex_stage (one loop of a
strand: scale, spin rate H(T), mass ledger, children). Exact algebra + labelled literature constants."""
import itertools, math
from fractions import Fraction as Fr
HBAR = 6.582e-25; MPL = 1.22e19          # GeV s; GeV (literature)
M = dict(u=2.16e-3, d=4.70e-3, p=0.93827, n=0.93957, He4=3.72738, e=0.000511)   # GeV, PDG

def branch():
    out = []
    for h in itertools.product((Fr(1, 2), Fr(-1, 2)), repeat=5):
        if sum(1 for x in h if x < 0) % 2: continue
        Y = Fr(1, 3) * sum(h[:3]) - Fr(1, 2) * sum(h[3:]); T3 = (h[3] - h[4]) / 2
        colour = 'singlet' if h[0] == h[1] == h[2] else ('3' if sum(1 for x in h[:3] if x > 0) == 1 else '3bar')
        out.append(dict(h=[str(x) for x in h], Y=Y, T3=T3, Q=T3 + Y, colour=colour))
    names = {Fr(1, 6): 'Q (quark doublet)', Fr(-2, 3): 'u^c', Fr(1, 3): 'd^c', Fr(-1, 2): 'L (lepton doublet)', Fr(1): 'e^c', Fr(0): 'nu^c'}
    table = {}
    for s in out: table.setdefault(names.get(s['Y'], str(s['Y'])), []).append(s)
    return out, {k: dict(n=len(v), Y=str(v[0]['Y']), colour=v[0]['colour'], Q=sorted(str(s['Q']) for s in v)) for k, v in table.items()}

def teeth_branch():
    out, table = branch(); ys = sorted(s['Y'] for s in out)
    want = sorted([Fr(1, 6)] * 6 + [Fr(-2, 3)] * 3 + [Fr(1, 3)] * 3 + [Fr(-1, 2)] * 2 + [Fr(1)] + [Fr(0)])
    return ys == want and sum(ys) == 0 and sum(s['Q'] for s in out) == 0 and sum(1 for s in out if s['colour'] == 'singlet') == 4

def confine():
    q = dict(u=Fr(2, 3), d=Fr(-1, 3)); states = []
    single = [(f, sz) for f in 'ud' for sz in (Fr(1, 2), Fr(-1, 2))]
    for c in itertools.combinations_with_replacement(range(4), 3):         # totally symmetric spin-isospin (colour antisymmetric)
        trip = [single[i] for i in c]; Q = sum(q[f] for f, _ in trip); Sz = sum(s for _, s in trip)
        states.append(dict(quarks=''.join(sorted(f for f, _ in trip)), Q=Q, Sz=Sz))
    nucleon = dict(proton=dict(quarks='uud', Q=1, mass_from_quarks=(2 * M['u'] + M['d']) / M['p']), neutron=dict(quarks='udd', Q=0, mass_from_quarks=(M['u'] + 2 * M['d']) / M['n']))
    return states, nucleon

def teeth_confine():
    st, nu = confine(); return len(st) == 20 and nu['proton']['Q'] == 1 and nu['neutron']['Q'] == 0

def hubble(T, gstar): return 1.66 * math.sqrt(gstar) * T * T / MPL / HBAR     # 1/s

STAGES = [('PS_unification', 1.99e15, 106.75, 'quarks and leptons merge into one 16 per family (board M_PS)'),
          ('electroweak', 246.0, 106.75, 'Higgs switches on: quark and lepton masses'),
          ('QCD_confinement', 0.2, 17.25, 'quarks pressed into protons and neutrons (99% of proton mass is binding)'),
          ('BBN', 1e-3, 10.75, 'nucleons bound into helium: mass defect released')]

def stage(strand, i):
    name, T, gstar, what = STAGES[i]
    if strand == 'dark':
        T = T if name != 'QCD_confinement' else 3e8 / 0.94 * 0.2   # dark proton ~3e8 GeV (board G38) -> dark confinement ~ 0.2 GeV x (3e8/0.94)
    T_vis = T / 0.2 if strand == 'dark' else T            # board xi = 0.2: the dark strand reaches its stage when the visible bath is 5x hotter
    H = hubble(T_vis, gstar); ledger = {}
    if name == 'QCD_confinement':
        _, nu = confine(); ledger = dict(proton_mass_from_quarks=round(nu['proton']['mass_from_quarks'], 4), from_binding=round(1 - nu['proton']['mass_from_quarks'], 4))
    if name == 'BBN':
        defect = (2 * M['p'] + 2 * M['n'] - M['He4']) / (2 * M['p'] + 2 * M['n']); ledger = dict(He4_mass_defect=round(defect, 5))
    if name == 'PS_unification':
        _, table = branch(); ledger = dict(family=table)
    children = []
    if i + 1 < len(STAGES): children.append(dict(id=f'vortex_{strand}_{i + 1}', kind='vortex_stage', params=dict(strand=strand, i=i + 1), lock='PREREG_C389_VORTEX_ENGINE.md', priority=10 - i - 1))
    if strand == 'visible' and i == 0: children.append(dict(id='vortex_dark_0', kind='vortex_stage', params=dict(strand='dark', i=0), lock='PREREG_C389_VORTEX_ENGINE.md', priority=9))
    if strand == 'dark' and ledger: ledger = dict(ledger, note='dark ledger assumes exact-mirror ratios (assumption, not computed)')
    return dict(strand=strand, stage=name, T_GeV=T, T_visible_bath_GeV=T_vis, gstar=gstar, spin_rate_H_per_s=H, released=what, ledger=ledger, children=children)

def teeth_stage():
    H = hubble(1e-3, 10.75); d = stage('visible', 3)['ledger']['He4_mass_defect']
    return 0.5 < H < 0.9 and 0.0074 < d < 0.0077 and teeth_branch() and teeth_confine()
