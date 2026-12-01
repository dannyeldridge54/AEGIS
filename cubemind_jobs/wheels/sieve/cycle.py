"""THE SIEVE - one cycle in one warm process (called by sieve.run): parity gate -> fits -> intake queue -> report -> SYSTEM_MAP -> inventory.
python -m sieve.cycle <code_changed 0|1>  -> prints one JSON line {events, timing}"""
import os, sys, json, time, glob, shutil
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE); os.chdir(HERE)
os.environ.setdefault('WHEEL_NORECORD', '1')
CANDS = ('quiver_onehost_lbu', 'quiver_onehost', 'quiver_onehost_bu', 'quiver_mirror')
Q = os.path.join(HERE, 'sieve', 'specs', 'queue'); DONE = os.path.join(HERE, 'sieve', 'specs', 'done')

def main(code_changed):
    ev, tm = [], {}; t = time.time()
    from sieve import core as CO, fit as FT, graph as GR, report as RP, intake as IN
    import lungs as LG
    C = CO.Core(); tm['build'] = round(time.time() - t, 1)
    if code_changed:
        t = time.time(); P = CO.parity(CANDS); json.dump(P, open(os.path.join(HERE, 'cloud_runs', 'SIEVE_PARITY.json'), 'w'), indent=1, default=str); tm['parity'] = round(time.time() - t, 1)
        ev.append(f"PARITY {'PASS' if P['PASS'] else 'FAIL'} / SIGN {'PASS' if P['SIGN_PASS'] else 'FAIL'}" + ('' if P['PASS'] else ' - verdicts held: ' + str({c: v['light_diffs'][:4] for c, v in P.items() if isinstance(v, dict) and v['light_diffs']})))
        if not P['PASS']: return dict(events=ev, timing=tm)
        C = CO.Core()   # fresh memo after the parity pass
    t = time.time(); fits = {}
    for c in CANDS:
        o = FT.run(c, C, log=lambda *a: None); fits[c] = o
        if o['kept']:   # never backward: an improvement becomes the state of record for every tool (C191 file), the old state is kept beside it
            fn = os.path.join(HERE, 'cloud_runs', f'C191_fitall_{c}.json'); old = json.load(open(fn)); shutil.copy(fn, fn.replace('.json', '_prev.json'))
            old['state'] = o['state']; old['final_not_in'] = o['not_in']; old.setdefault('history', []).append(dict(step=f"sieve LM {time.strftime('%H:%M')}", score=o['end']['score'], phi=o['end']['phi']))
            json.dump(old, open(fn, 'w'), indent=1, default=float)
        F = o['fisher']; ev.append(f"{c}: score {o['end']['score']} ({'improved from ' + str(o['start']['score']) + ', phi ' + format(o['start']['phi'], '.4g') + ' -> ' + format(o['end']['phi'], '.4g') if o['kept'] else 'island holds'}); not IN {sorted(o['not_in'])}; chi2/dof {F['chi2_dof']:.2f} (p {F['p_value']:.2g}); n_eff {F['n_eff']}; dead {len(F['dead'])}")
    tm['fit'] = round(time.time() - t, 1)
    t = time.time(); os.makedirs(Q, exist_ok=True); os.makedirs(DONE, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(Q, '*.json'))):
        try:
            spec = json.load(open(f)); r = IN.examine(spec, C, CANDS, log=lambda *a: None)
            stop = [s for s, x in r['stages'].items() if not x.get('PASS')]
            ev.append(f"intake {spec['name']} (lock {r.get('lock', {}).get('id')}): " + (f"stopped at {stop[0]}: {r['stages'][stop[0]].get('why')}" if stop else f"better with the rail on: {r['examination']['better_on']}; worse: {r['examination']['worse_on']}"))
            json.dump(r, open(os.path.join(HERE, 'cloud_runs', f"SIEVE_INTAKE_{spec['name']}.json"), 'w'), indent=1, default=str)
        except Exception as e: ev.append(f'intake {os.path.basename(f)} CRASHED {type(e).__name__}: {e}')
        shutil.move(f, os.path.join(DONE, os.path.basename(f)))
    tm['intake'] = round(time.time() - t, 1)
    t = time.time(); RP.run(CANDS, C, fits); GR.write(list(CANDS), C, fits); tm['report+map'] = round(time.time() - t, 1)
    t = time.time()
    from sieve import dissect as DS
    for c in CANDS:
        try: DS.write(DS.dissect_ufe(c, C))
        except Exception as e: ev.append(f'dissect {c} FAILED {type(e).__name__}: {e}')
    tm['dissect'] = round(time.time() - t, 1)
    t = time.time()   # plan 16.3 / M3: lens table on the lead (cached by code signature + dissection) and the explorer data
    try:
        from sieve import lens as LN, explorer as EX
        o = LN.run(CANDS[0]); ev.append(f"lens: {len(o['cells'])} cells, {len(o['hits'])} Holm hits")
        sig = __import__('lungs')._solid_sig(); sf = os.path.join(HERE, 'cloud_runs', 'explorer', 'sig.txt')
        if not os.path.exists(sf) or open(sf).read() != sig: EX.export(CANDS[0]); open(sf, 'w').write(sig); ev.append('explorer data re-exported (code changed)')
    except Exception as e: ev.append(f'lens/explorer FAILED {type(e).__name__}: {e}')
    tm['lens'] = round(time.time() - t, 1)
    t = time.time()
    import inventory as INV
    inv = INV.build(CANDS[0]); json.dump(inv, open(os.path.join(HERE, 'cloud_runs', 'UFE_INVENTORY.json'), 'w'), indent=1, default=str)
    open(os.path.join(HERE, 'UFE_INVENTORY.md'), 'w').write(INV.summary(inv, CANDS[0])); tm['inventory'] = round(time.time() - t, 1)
    lo = inv['loose']; ev.append('inventory: ' + ', '.join(f'{k} {len(v)}' for k, v in lo.items() if v and k in ('unproduced_inputs', 'data_unread', 'lights_no_sector', 'unit_errors_at_fit', 'preregs_no_sha')) or 'inventory: no new loose ends')
    return dict(events=ev, timing=tm)

if __name__ == '__main__':
    print(json.dumps(main(sys.argv[1:2] == ['1']), default=str))
