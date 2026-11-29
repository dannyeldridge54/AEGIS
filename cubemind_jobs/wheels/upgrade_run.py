"""Upgrade without a reset: build the memory (tokenizer v1), then upgrade the tokenizer and re-file every memory in place.
Run from the AEGIS repo root."""
import contextlib, io, json, math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
g = {'__file__': os.path.join(HERE, 'memory_run.py'), '__name__': 'm'}
t = time.time()
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(HERE, 'memory_run.py')).read(), g)
build_s = g['out']['first_pass_s']; mem = g['mem']; W = g['W']; out = {}
v1 = mem.export(os.path.join(HERE, 'cubemind_wheels_v1')); ids_v1 = json.load(open(os.path.join(HERE, 'cubemind_wheels_v1', 'vocab.json')))
out['v1'] = v1

# tokenizer v2: new filing that uses reserved kinds (LIGHT, TENSION, NOISE, UNITS) — no physics recomputed
def v2(engine, inputs, outputs, ctx):
    t = []
    if 'n_s' in outputs:
        for name, c, s in (('CMBDESI', 0.9728, 0.0029), ('PACTLB', 0.9752, 0.0030), ('CMB', 0.9682, 0.0032)):
            z = (outputs['n_s'] - c)/s; t += [f'LIGHT:{name}:{W.light(outputs["n_s"], c, s)["light"]}', f'TENSION:{name}:{round(z)}']
    if 'running' in outputs: t.append('NOISE:running:0.4pct')          # found today: the repo's running jitters ~0.4%
    for o in outputs:
        if o in ('m32', 'm_vol', 'Gphi', 'T_rh', 'H_INF'): t.append(f'UNITS:{o}:GeV')
    return t
r = mem.refile(2, extra=v2); out['refile'] = dict(r, vs_recompute_s=build_s, speedup=round(build_s / r['seconds'], 1))
v2s = mem.export(os.path.join(HERE, 'cubemind_wheels')); ids_v2 = json.load(open(os.path.join(HERE, 'cubemind_wheels', 'vocab.json')))
out['v2'] = v2s
out['ids_unchanged'] = all(ids_v2[t]['id'] == v['id'] for t, v in ids_v1.items())
out['new_tokens'] = sorted(t for t in ids_v2 if t not in ids_v1)[:12]
out['new_ids_start_at'] = min(ids_v2[t]['id'] for t in ids_v2 if t not in ids_v1)

# the new filing is searchable at once
out['query_v2'] = dict(U4_IN_for_CMBDESI=len(mem.find('WHEEL:U4', 'LIGHT:CMBDESI:IN')), U4_OUT_for_PACTLB=len(mem.find('WHEEL:U4', 'LIGHT:PACTLB:OUT')),
                       U4_IN_both=len(mem.find('WHEEL:U4', 'LIGHT:CMBDESI:IN', 'LIGHT:PACTLB:IN')))
both = mem.find('WHEEL:U4', 'LIGHT:CMBDESI:IN', 'LIGHT:PACTLB:IN')
out['U4_IN_both_C'] = sorted(round(x['inputs']['C'] * 4 * (2*math.pi)**3, 3) for x in both)   # = chi/Vol, readable as chi/Vol

# supersede: mechanism test on U17 only (marked, then the mark is lifted; no real correction is claimed)
keys = [x['key'] for x in mem.find('WHEEL:U17')]
mem.supersede(keys, by='TEST', reason='mechanism test only')
out['supersede_test'] = dict(marked=len(keys), visible_after=len(mem.find('WHEEL:U17')), kept_on_record=len(mem.find('WHEEL:U17', include_superseded=True)))
mem.c.execute("DELETE FROM superseded WHERE by='TEST'"); mem.flush()
json.dump(out, open(os.path.join(HERE, 'upgrade_run_results.json'), 'w'), indent=1, default=str)
for k, v in out.items(): print(k, v)
