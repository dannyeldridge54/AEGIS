import json, os, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
flags = (0x00000008 | 0x00000200 | 0x00004000) if os.name == 'nt' else 0   # DETACHED_PROCESS | NEW_PROCESS_GROUP | BELOW_NORMAL
kw = dict(cwd=here, stdout=open(os.path.join(here, 'helix_out.log'), 'a'), stderr=subprocess.STDOUT)
if os.name == 'nt': kw['creationflags'] = flags
else: kw['start_new_session'] = True
p = subprocess.Popen([sys.executable, '-I', os.path.join(here, 'helix.py'), '140001', '8'], **kw)
for _ in range(60):
    if os.path.exists(os.path.join(here, 'state.json')): break
    time.sleep(1)
json.dump(dict(pid=p.pid, started=time.time()), open(os.path.join(here, 'helix_pid.json'), 'w'))
print(json.dumps(dict(started=int(p.poll() is None), state_written=int(os.path.exists(os.path.join(here, 'state.json'))), pid=p.pid)))
