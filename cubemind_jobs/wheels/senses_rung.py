"""Senses layer (Danny 09:56): root the UFE in the five senses and the seven colour bands, with the dark mirror beside each.
Factual layer: every sense reads one rung, the atomic Rydberg Ry = alpha^2 m_e c^2 / 2, which the UFE feeds through alpha (unification running)
and m_e (the electron Yukawa, still a flavour knob). The dark copy of each rung uses the engine's dark dilations (state of record).
Interpretive layer: the colour / chakra correspondence is a lens (organising only, never scored). python senses_rung.py -> cloud_runs/SENSES_RUNG.json + SENSES_RUNG.md (C291; extends the C188 sense lenses in senses.py)"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.environ.setdefault('WHEEL_NORECORD', '1')
ALPHA0, ME_EV, HC_EVNM, KB_EV = 1/137.035999, 0.51099895e6, 1239.84198, 8.617333e-5   # CODATA 2018
BANDS = [('red', 620, 750, 'root'), ('orange', 590, 620, 'sacral'), ('yellow', 570, 590, 'solar plexus'), ('green', 495, 570, 'heart'),
         ('blue', 450, 495, 'throat'), ('indigo', 425, 450, 'third eye'), ('violet', 380, 425, 'crown')]   # Newton's seven names; the spectrum itself is continuous

def build(cand='quiver_onehost_lbu'):
    from sieve import ufe_system as US
    S = US.UFESystem(cand); v = S.vals
    de, da, dp = v['dD_e'], v['dD_a'], v['dD_p']; mp = (v.get('m_p_MeV') or 938.272)*1e6
    Ry = ALPHA0**2*ME_EV/2; k = da**2*de; RyD = Ry*k           # the atomic rung and its dark copy (same formula, dilated alpha and m_e)
    beta, betaD = ME_EV/mp, ME_EV*de/(mp*dp)                   # electron / nucleus mass ratio: nuclei sit still (chemistry, solids) only when beta^(1/4) << 1
    bands = [dict(colour=c, nm=(lo, hi), eV=(round(HC_EVNM/hi, 3), round(HC_EVNM/lo, 3)), in_Ry=(round(HC_EVNM/hi/Ry, 3), round(HC_EVNM/lo/Ry, 3)),
                  dark_MeV=(round(HC_EVNM/hi*k/1e6, 3), round(HC_EVNM/lo*k/1e6, 3)), chakra_lens=ch) for c, lo, hi, ch in BANDS]
    kT = KB_EV*310; m_air = 28.97*mp/1e6*1.78266e-30*1e6/1.0   # kg per molecule: 28.97 m_p
    m_air = 28.97*1.67262e-27; c_air = math.sqrt(1.4*1.380649e-23*293/m_air)
    senses = [
        dict(sense='sight', reads='photons that flip one electron state in retinal (cis-trans, about 2 eV)', rung=f'1.65-3.26 eV = {1.653/Ry:.2f}-{3.263/Ry:.2f} Ry', dark=f'{1.653*k/1e6:.2f}-{3.263*k/1e6:.2f} MeV (gamma rays)'),
        dict(sense='hearing', reads='pressure waves in air', rung=f'sound speed sqrt(gamma kT/m), m = 29 m_p: {c_air:.0f} m/s; the faintest sound moves the eardrum about 1e-11 m, a fifth of a Bohr radius', dark='no dark gas of molecules to carry it (see order check)'),
        dict(sense='touch', reads='electron shells pushing back (Pauli + Coulomb) and heat', rung=f'body heat kT = {kT:.4f} eV = Ry/{Ry/kT:.0f}; contact length = Bohr radius 0.053 nm', dark=f'dark Bohr radius {0.0529/(da*de)*1e6:.3g} fm'),
        dict(sense='smell', reads='molecules docking in receptors (shape + hydrogen bonds, 0.1-0.5 eV)', rung=f'bond C-H 4.3 eV = Ry/{Ry/4.3:.1f}; docking 0.1-0.5 eV', dark='needs rigid molecules (see order check)'),
        dict(sense='taste', reads='ions and molecules on receptor channels', rung='same chemistry rung as smell (ion binding about 0.1-1 eV)', dark='needs rigid molecules (see order check)')]
    out = dict(candidate=cand, Ry_eV=Ry, dark_Ry_MeV=RyD/1e6, dark_over_visible=k, dilations=dict(d_e=de, d_alpha=da, d_p=dp), senses=senses, bands=bands,
               octave=dict(span=round(750/380, 3), note='the eye sees almost exactly one octave of frequency (380-750 nm, factor 1.97)'),
               window=dict(top='above about 3.3 eV ultraviolet starts breaking organic bonds (C-N 3.2, C-C 3.6 eV)', bottom='below about 1.6 eV water absorbs and body heat noise rises', reading='the visible window sits between bond-breaking and heat noise, both set by Ry'),
               order=dict(beta=beta, beta_q=beta**0.25, betaD=betaD, betaD_q=betaD**0.25,
                          note='[literature, estimate] nuclei stay localised (Born-Oppenheimer, Lindemann order) when beta^(1/4) is well below 1 (Barrow & Tipler 1986). Ours 0.15; the dark side is read off the engine dilations.'),
               root=dict(alpha='UFE: unification + running (derived)', m_e='UFE: electron Yukawa y_e, held by the flavour knobs (G48) - the senses rest on the open flavour lock'),
               labels=dict(factual='senses, rung, dark copy, octave, window, order', lens='chakra column only: an organising correspondence, not evidence; the 7 colour names are Newton\'s choice (he matched the 7 notes of a scale); there is no standard sin pairing, so that column is left for Danny'))
    json.dump(out, open(os.path.join(HERE, 'cloud_runs', 'SENSES_RUNG.json'), 'w'), indent=1); open(os.path.join(HERE, 'SENSES_RUNG.md'), 'w').write(md(out)); return out

def md(o):
    L = ['# The senses layer: the UFE rooted in what we sense', '', f"Every sense reads one rung: the atom's energy Ry = α²m_e c²/2 = {o['Ry_eV']:.3f} eV. "
         f"The dark mirror has the same rung at {o['dark_Ry_MeV']:.3g} MeV ({o['dark_over_visible']:.3g}× ours).", '', '## The five gates', '| Sense | What it reads | The rung | Dark copy |', '|---|---|---|---|']
    L += [f"| {s['sense']} | {s['reads']} | {s['rung']} | {s['dark']} |" for s in o['senses']]
    L += ['', '## The seven bands', '| Colour | nm | eV | in Ry | dark copy (MeV) | chakra (lens) | sin (lens, yours to set) |', '|---|---|---|---|---|---|---|']
    L += [f"| {b['colour']} | {b['nm'][0]}–{b['nm'][1]} | {b['eV'][0]}–{b['eV'][1]} | {b['in_Ry'][0]}–{b['in_Ry'][1]} | {b['dark_MeV'][0]}–{b['dark_MeV'][1]} | {b['chakra_lens']} | |" for b in o['bands']]
    r = o['order']
    L += ['', '## Clues', f"- **One octave:** {o['octave']['note']}.", f"- **A balanced window:** {o['window']['reading']}: top, {o['window']['top']}; bottom, {o['window']['bottom']}.",
          f"- **Order on each side:** β^(1/4) = {r['beta_q']:.3f} for us and {r['betaD_q']:.3f} for the dark side. {r['note']}",
          f"- **Root:** α comes from the derived unification; m_e is still a flavour knob. So the senses rest on the open flavour lock (G48).",
          '', f"Labels: factual = {o['labels']['factual']}; lens = {o['labels']['lens']}."]
    return '\n'.join(L) + '\n'

if __name__ == '__main__':
    o = build(); print(md(o))
