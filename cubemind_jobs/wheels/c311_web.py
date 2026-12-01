"""C311 (readout, Danny 13:13): every remaining wall tied to the forces (electric, magnetic, radiation, gravity, weak, strong, dark), the five senses
and the seven colour bands, through the engine's own dependency map (explorer 'moves': which lights each knob moves). FACT columns come from the
engine; the colour/chakra column is an ANALOGY lens (organising only, never scored)."""
import json, collections
X = json.load(open('cloud_runs/explorer/data.json'))
WALL = {'flavour': ['knob_q_up', 'knob_q_down', 'knob_ckmd', 'knob_nuCP', 'knob_MN2', 'knob_MN3'], 'moduli / couplings': ['knob_tauY', 'knob_zGM', 'knob_zD', 'knob_mgD'],
        'dark energy': ['knob_w0', 'knob_wa', 'knob_OmegaL'], 'data tensions': ['knob_S8', 'knob_Li7'], 'centre dials (fitted, not knobs)': ['W0', 'g_s', 'p', 'mp_scale']}
UNIT = {   # unit -> (force channel, how we sense it): FACT (what the observable physically is)
 'U40': ('weak (neutrinos)', 'none directly - detectors turn neutrinos into light'), 'U42': ('weak + Higgs (masses, mixing)', 'taste/smell/touch via m_e: the electron mass sets every chemical bond'),
 'U56': ('strong + electric (neutron-proton split)', 'touch: matter is stable only because of this split'), 'U53': ('electroweak unification (electric + magnetic + weak)', 'sight: alpha sets every colour (Ry = alpha^2 m_e c^2 / 2)'),
 'U4': ('gravity (inflation)', 'sight: the CMB sky'), 'U69': ('radiation (gamma rays from dark baryons)', 'sight (gamma)'), 'U60': ('gravity + dark radiation', 'heat: the extra radiation shifts the expansion'),
 'U44': ('strong + electric (nuclei) / gravity (Lambda)', 'sight: element lines in old stars'), 'U48': ('gravity bending light (lensing)', 'sight: distorted galaxy shapes'),
 'U50': ('sound in the early plasma (photon pressure vs gravity)', 'hearing: the universe\'s sound ruler'), 'U51': ('gravity (growth)', 'sight: clustering'), 'U62': ('gravity + light (supernova standard candles)', 'sight: brightness'),
 'U49': ('gravity + light (stellar ages)', 'time read from starlight'), 'U59': ('dark radiation', 'heat'), 'U57': ('dark electric + dark magnetic (dark photon)', 'dark touch: dark atoms pushing on each other'),
 'U20': ('strong (proton)', 'touch: the mass of everything you hold'), 'U55': ('weak + Higgs', 'chemistry'), 'U36': ('magnetic + light (twist of polarisation)', 'sight: polarisation')}
BAND = 'red/orange: heat and touch (infrared edge, bonds stretching) | yellow/green: sight\'s peak (the Sun, chlorophyll) | blue/indigo/violet: bond-breaking edge (ultraviolet)'
rows = []
for w, ks in WALL.items():
    for k in ks:
        mv = X['moves'].get(k, {})
        for l, s in sorted(mv.items(), key=lambda t: -abs(t[1])):
            u = l.split(':')[0]; f, sense = UNIT.get(u, ('?', '?')); rows.append(dict(wall=w, knob=k, light=l, sensitivity=s, force=f, sense=sense))
by_force = collections.defaultdict(set)
for r in rows: by_force[r['force']].add(r['wall'])
shared = {f: sorted(w) for f, w in by_force.items() if len(w) > 1}
out = dict(rows=rows, walls_meeting_per_force=shared, band_lens=BAND, label='FACT: rows from the engine dependency map; ANALOGY: band_lens')
json.dump(out, open('cloud_runs/C311_web.json', 'w'), indent=1)
L = ['# C311 - the walls, the forces and the senses (readout)', '', '| Wall | Knob | Light it moves | Force | How we sense it |', '|---|---|---|---|---|']
L += [f"| {r['wall']} | {r['knob'].replace('knob_', '')} | {r['light']} | {r['force']} | {r['sense']} |" for r in rows]
L += ['', '## Forces where two or more walls meet (they interact there)', ''] + [f'- **{f}**: {", ".join(w)}' for f, w in shared.items()]
L += ['', '## Seven bands (ANALOGY lens)', '', BAND]
open('C311_WEB.md', 'w').write('\n'.join(L) + '\n'); print(json.dumps(shared, indent=1)); print(len(rows), 'links')
