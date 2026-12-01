"""C332 lens (Danny 15:57-16:02): every knob through three slits - past, present, future - and the three threads woven into one.
ORGANISING lens (labelled ANALOGY, never scored): it tags each knob with the time its measurements come from (unit epochs, C317) and shows
the weave: which knobs link the slits through a shared centre dial (C330). python c332_three_slits.py -> cloud_runs/C332_three_slits.json + C332_THREE_SLITS.md"""
import json
SLIT = {'past': ['knob_kappa', 'knob_q_up', 'knob_q_down', 'knob_ckm13', 'knob_ckm23', 'knob_ckmd', 'knob_pmns12', 'knob_pmns13', 'knob_pmns23', 'knob_nuCP',
                 'knob_MN2', 'knob_MN3', 'knob_tauY', 'knob_zGM', 'knob_zD', 'knob_Li7', 'knob_btau', 'knob_beta', 'knob_B', 'knob_W0flux'],
        'present': ['knob_S8', 'knob_OmegaL'], 'future': ['knob_w0', 'knob_wa']}
WHY = {'past': 'fixed in the first second and carried ever since (sustain pedal)', 'present': 'what acts today (sostenuto)', 'future': 'what steers the fate (soft pedal)'}
el = json.load(open('cloud_runs/C330_threads.json'))['elasticities']
weave = {k[5:]: v for k, v in ((k, el.get(k[5:], {})) for s in SLIT.values() for k in s) if any(x and abs(x) > 0.05 for x in v.values())}
hub = sorted({c for v in weave.values() for c, x in v.items() if x and abs(x) > 0.05})
out = dict(label='ANALOGY lens (organising only, never scored)', slits={s: dict(why=WHY[s], knobs=[k[5:] for k in ks]) for s, ks in SLIT.items()},
           weave=dict(threads_through_centre=weave, shared_dials=hub,
                      reading='the past threads that move with the centre dials (mostly g_s, i.e. the volume) are tied to the same knot as the present and future: '
                              'one centre, three times. The future threads (w0, wa) do not yet pass through the centre - the open end of the weave.'))
json.dump(out, open('cloud_runs/C332_three_slits.json', 'w'), indent=1)
L = ['# C332 - the three slits: past, present, future (organising lens)', '']
for s, d in out['slits'].items(): L.append(f"- **{s}** ({d['why']}): {', '.join(d['knobs'])}")
L += ['', f"**The weave:** {len(weave)} threads pass through the centre dials ({', '.join(hub)}): {', '.join(weave)}.", '', out['weave']['reading']]
open('C332_THREE_SLITS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
