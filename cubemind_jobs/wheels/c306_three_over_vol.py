"""C306 (PREREG_C306_MISMATCH_THREE_OVER_VOL): dark_mismatch = 3/Vol on the lead; every light must keep its record state, score must not rise."""
import os, json; os.environ.setdefault('WHEEL_NORECORD', '1')
from sieve import core as CO
C = CO.Core(); cand = 'quiver_onehost_lbu'; st = json.load(open(f'cloud_runs/C191_fitall_{cand}.json'))['state']
a = C.evaluate(cand, st); Vol = a['values']['Vol']; b = C.evaluate(cand, dict(st, dark_mismatch=3.0/Vol))
rank = {'IN': 0, 'EDGE': 1, 'OUT': 2}
worse = {k: (a['lights'][k], b['lights'].get(k)) for k in a['lights'] if k in a.get('scored', a['lights']) and rank.get(str(b['lights'].get(k)), 3) > rank.get(str(a['lights'][k]), 3)}
better = {k: (a['lights'][k], b['lights'].get(k)) for k in a['lights'] if rank.get(str(b['lights'].get(k)), 3) < rank.get(str(a['lights'][k]), 3)}
keys = ('m_pD_MeV', 'dD_e', 'dD_p', 'sidm_dwarf_ions', 'sidm_cluster_ions', 'dark_rec_T_GeV', 'dN_dark')
out = dict(Vol=Vol, record_mismatch=st['dark_mismatch'], new_mismatch=3.0/Vol, shift_pct=100*(3.0/Vol/st['dark_mismatch'] - 1), score_record=a['score'], score_new=b['score'],
           worse=worse, better=better, values={k: (a['values'].get(k), b['values'].get(k)) for k in keys})
out['verdict'] = 'ADOPT' if not worse and b['score'] <= a['score'] + 1e-9 else 'REJECT'
json.dump(out, open('cloud_runs/C306_three_over_vol.json', 'w'), indent=1, default=str); print(json.dumps(out, indent=1, default=str))
