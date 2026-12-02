cd /home/claude/r2engine/lab
python3 - <<'P'
import json, subprocess
pairs=json.load(open('C398_R5_pairs.json')); out=[]
for h,w,d,f,room in pairs:
    r=subprocess.run(['python3','host_scan2.py',','.join(map(str,w)),str(d),str(f)],capture_output=True,text=True,timeout=3000)
    pts=[json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
    good=[p for p in pts if p.get('W0_direct')]
    out.append(dict(host=h,w=w,d=d,flip=f,room=room,n_points=len(pts),o7_points=sum(1 for p in pts if p.get('O7_compatible')),
                    W0_direct=[dict(point=p['point'],terms=p['terms'],omega_order=p['omega_order'],omega_hodge=p['omega_hodge'],mu=p['mu']) for p in good]))
    print(h,w,d,'x%d'%f,'room',room,'O7 pts',out[-1]['o7_points'],'W0-direct pts',[(g['point'],g['omega_order'],g['mu']) for g in out[-1]['W0_direct']],flush=True)
json.dump(out,open('C398_R5_scan.json','w'),indent=1)
P
