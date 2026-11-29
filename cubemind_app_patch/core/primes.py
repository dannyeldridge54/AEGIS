"""Prime sequencing with the geometry attached (Danny 29 Nov 2026): the double-helix Mersenne engine, started from the page, endless, resets to its furthest link.
Each Mersenne prime found carries its string on the rho lattice (geometry) and the Calabi-Yau shapes whose symmetry orders or charge denominators contain it (super geometry)."""
import json, os, shutil, subprocess, sys, time
from pathlib import Path
SRC = Path(__file__).resolve().parent / 'helix'
def _dir(home): d = Path(home) / 'primes'; d.mkdir(parents=True, exist_ok=True); return d
def running(home):
    s = _dir(home) / 'state.json'
    return s.exists() and time.time() - json.loads(s.read_text()).get('updated', 0) < 900
def start(home, start_p=140001, batch=8):
    d = _dir(home)
    if running(home): return {'started': False, 'why': 'already running', 'dir': str(d)}
    shutil.copy2(SRC / 'helix.py', d / 'helix.py')
    flags = (0x00000008 | 0x00000200 | 0x00004000) if os.name == 'nt' else 0
    kw = dict(cwd=str(d), stdout=open(d / 'helix_out.log', 'a'), stderr=subprocess.STDOUT)
    if os.name == 'nt': kw['creationflags'] = flags
    else: kw['start_new_session'] = True
    exe = sys.executable
    if exe.lower().endswith('cubemind.exe') or getattr(sys, 'frozen', False): exe = shutil.which('python') or exe   # the packaged .exe cannot run a .py; use the installed Python
    p = subprocess.Popen([exe, str(d / 'helix.py'), str(start_p), str(batch)], **kw)   # not -I: lets it see gmpy2 in the user site-packages
    (d / 'helix_pid.json').write_text(json.dumps({'pid': p.pid, 'started': time.time()}))
    return {'started': True, 'pid': p.pid, 'dir': str(d), 'resumes_from': 'furthest link in state.json (if any)'}
_SHAPES = None
def _shapes():
    global _SHAPES
    if _SHAPES is None:
        try: _SHAPES = json.loads((SRC / 'shapes.json').read_text())
        except Exception: _SHAPES = {}
    return _SHAPES
def super_geometry(p):
    M = (1 << p) - 1 if p < 64 else None
    out = []
    for h, s in _shapes().items():
        if M and (M in s['orders'] or M in s['dens']):   # the Mersenne prime itself is a symmetry order or a charge denominator of the shape
            out.append({'hash': h, 'chi': s['chi'], 'sig': s['sig'], 'via': 'order' if M in s['orders'] else 'denominator'})
    return out[:12], len(out)
def status(home):
    d = _dir(home); st = {}
    try: st = json.loads((d / 'state.json').read_text())
    except Exception: return {'running': False, 'state': None, 'dir': str(d)}
    fac = rho = isp = n = 0
    try:
        with open(d / 'helix_index.jsonl') as f:
            for line in f:
                r = json.loads(line); n += 1
                if r.get('status') == 'factor': fac += 1; rho += bool(r.get('q_rho_split')); isp += bool(r.get('q_i_split'))
    except Exception: pass
    found = []
    for e in st.get('found', []):
        sg, total = super_geometry(e['p'])
        found.append(dict(e, digits=int(e['p']*0.30103) + 1, super_geometry=sg, super_geometry_total=total))
    return {'running': running(home), 'dir': str(d), 'furthest': st.get('furthest'), 'turn': st.get('turn'), 'wheel_primes': st.get('wheel_primes'),
            'folds': st.get('folds', [])[-6:], 'used_gmpy2': st.get('used_gmpy2'), 'tested': n, 'factors': fac, 'factors_split_rho': rho, 'factors_split_i': isp,
            'found': found, 'updated': st.get('updated')}
