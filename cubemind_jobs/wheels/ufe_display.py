"""UFE engine display (C413): a local dashboard for the engine running on this machine.
    python ufe_display.py [port]      -> serves http://127.0.0.1:8765 and opens the browser
Reads only what the engine writes: ufe_live.json (current stage, vacuum round), ufe_status.json (last full pass), ufe_teeth.json (self-test),
ufe_status_history.jsonl (flips per pass) and the run log tail. Standard library only; nothing leaves the machine."""
import os, sys, json, http.server, socketserver, webbrowser, threading
WH = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(WH, '..', '..'))
PAGE = os.path.join(WH, 'ufe_display.html')
_JC = [os.path.join(os.path.expanduser('~'), 'Desktop', 'Neural Net', 'node1', 'node1_data', 'dashboard.html'), os.path.join(os.path.expanduser('~'), 'CubeMind_janus', 'node1', 'node1_data', 'dashboard.html')]
def janus_path():
    """C428: the live CubeMind node's dashboard (most recently written), not a stale copy"""
    if os.environ.get('JANUS_DASH'): return os.environ['JANUS_DASH']
    have = [p for p in _JC if os.path.exists(p)]
    return max(have, key=os.path.getmtime) if have else _JC[0]
JANUS = janus_path()
LOGS = [os.path.join(ROOT, 'ufe_run.log'), os.path.join(ROOT, 'ufe_teeth.txt')]

def _load(fn, default=None):
    try: return json.load(open(fn))
    except Exception: return default

def snapshot():
    st = _load(os.path.join(WH, 'ufe_status.json'), {}) or {}
    items = {}
    for k, v in (st.get('items') or {}).items():
        vals = v.get('values') or {}
        keep = {}
        if k == '0.2':
            keep = {x: vals.get(x) for x in ('n_candidates', 'n_controlled', 'n_in_window', 'n_distinct_in_window', 'rounds', 'W0_quartiles', 'N_hist', 'best', 'isolated', 'N_min_controlled', 'gs_range', 'board_rank', 'board_reference', 'focused_rounds')}
            if keep.get('best'): keep['best'] = {x: keep['best'].get(x) for x in ('N', 'g_s', 'W0', 't_abs', 'trunc', 'resid', 'tau', 'board')}
        elif k == '0.2b': keep = {x: vals.get(x) for x in ('n_polynomial_moduli', 'n_invariant', 'n_noninvariant', 'n_flat_quadratic', 'all_massive', 'converged', 'min_over_max', 'higher_order')}
        elif k == 'Q': keep = {x: vals.get(x) for x in ('n_lights', 'n_vacua', 'solid_IN', 'solid_OUT', 'vacuum_sensitive', 'selection', 'n_fragile', 'share_of_IN_that_is_solid', 'sensitive_list', 'convergence')}
        elif k == 'E3': keep = {x: vals.get(x) for x in ('lights', 'over')}
        elif k == 'TIERS': keep = {t: dict(counts=(x or {}).get('counts'), OUT=(x or {}).get('OUT'), press=(x or {}).get('press')) for t, x in vals.items()}   # C429: the four tiers
        elif k == 'LANDSCAPE': keep = {x: vals.get(x) for x in ('points', 'vacua', 'separability_residual', 'coflip_blocks', 'volume_cliffs', 'axis_spread', 'best')}
        elif k in ('EXTRAS', 'RADMASS'): keep = {x: y for x, y in vals.items() if not isinstance(y, (list, dict)) or len(str(y)) < 300}
        items[k] = dict(status=v.get('status'), title=v.get('title'), seconds=v.get('seconds'), note=v.get('note'), values=keep)
    hist = []
    try:
        for line in open(os.path.join(WH, 'ufe_status_history.jsonl')).read().splitlines()[-30:]: hist.append(json.loads(line))
    except Exception: pass
    tail = []
    for fn in LOGS:
        try: tail += [f'[{os.path.basename(fn)}] ' + l for l in open(fn, errors='replace').read().splitlines()[-25:] if '[checkpoint]' not in l]
        except Exception: pass
    plan = _load(os.path.join(WH, 'ufe_plan.json'), {}) or {}
    plan = dict(state=plan.get('state'), iteration=plan.get('iteration') or plan.get('iterations'), history=(plan.get('history') or [])[-12:], next_path=(plan.get('next_path') or [])[:40], compass=plan.get('compass'))
    return dict(plan=plan, live=_load(os.path.join(WH, 'ufe_live.json'), {}), status=dict(t=st.get('t'), seconds=st.get('seconds'), flips=st.get('flips'), items=items),
                teeth=_load(os.path.join(WH, 'ufe_teeth.json'), {}), history=hist, log=tail[-40:])

class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, body, ctype):
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Cache-Control', 'no-store'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path.startswith('/api'): return self._send(200, json.dumps(snapshot(), default=str), 'application/json')
        if self.path.startswith('/janus'):                       # C418: the Janus (CubeMind node1) dashboard, served from its own file
            try: return self._send(200, open(janus_path(), encoding='utf-8', errors='replace').read(), 'text/html; charset=utf-8')
            except OSError: return self._send(200, '<body style="background:#0f141a;color:#8d9aa7;font:14px Segoe UI,sans-serif;padding:24px">Janus dashboard not found at ' + JANUS + ' - start CubeMind node1 (Start_CubeMind_Node1.bat) or set JANUS_DASH.</body>', 'text/html; charset=utf-8')
        if self.path in ('/', '/index.html'): return self._send(200, open(PAGE, encoding='utf-8').read(), 'text/html; charset=utf-8')
        self._send(404, 'not found', 'text/plain')

def main():
    port = next((int(a) for a in sys.argv[1:] if a.isdigit()), 8765)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(('127.0.0.1', port), H) as srv:
        url = f'http://127.0.0.1:{port}/'; print('UFE display at', url)
        if '--no-browser' not in sys.argv: threading.Timer(1.0, lambda: webbrowser.open(url)).start()
        srv.serve_forever()

if __name__ == '__main__': main()
