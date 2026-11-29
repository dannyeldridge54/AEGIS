"""The local page and its small API. Standard library only. Three screens: Status, Ask, Approve."""
import json, socket, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from . import guard

UI = Path(__file__).resolve().parent.parent / 'ui' / 'index.html'

def free_port(addr, preferred=8765, tries=20):
    for p in [preferred + i for i in range(tries)] + [0]:
        s = socket.socket()
        try: s.bind((addr, p)); port = s.getsockname()[1]; s.close(); return port
        except OSError: s.close()
    raise OSError('no free port')

def make_handler(app):
    class H(BaseHTTPRequestHandler):
        server_version = 'CubeMind'
        def log_message(self, *a): pass
        def _send(self, code, body, ctype='application/json'):
            b = body if isinstance(body, bytes) else json.dumps(body, default=str).encode()
            self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(b)))
            self.send_header('Cache-Control', 'no-store'); self.send_header('X-Content-Type-Options', 'nosniff'); self.end_headers(); self.wfile.write(b)
        def _auth(self):
            tok = (self.headers.get('Authorization') or '').removeprefix('Bearer ').strip() or None
            return guard.authorise(self.client_address[0], self.headers.get('Host'), list(self.headers.keys()), tok, app['devices'], app['hosts'],
                                   header_map={k.lower(): v for k, v in self.headers.items()}, allowed_logins=app.get('logins'))
        def _body(self):
            n = int(self.headers.get('Content-Length') or 0)
            if n > 200_000: raise ValueError('too large')
            return json.loads(self.rfile.read(n) or b'{}')
        def do_GET(self):
            if not guard.host_allowed(self.headers.get('Host'), app['hosts']): return self._send(403, {'error': 'host not allowed'})
            if self.path in ('/', '/index.html'): return self._send(200, UI.read_bytes(), 'text/html; charset=utf-8')   # the page itself holds no data
            if self.path == '/api/health': return self._send(200, app['health']())
            ok, who, why = self._auth()
            if not ok: return self._send(401, {'error': why})
            st = app['store']
            if self.path == '/api/status': return self._send(200, {'who': who, 'health': app['health'](), 'counts': st.job_counts(), 'jobs': st.jobs(25),
                                                                     'toolkit': app['toolkit'].summary() if app.get('toolkit') else None,
                                                                     'trajectory': st.trajectory(7), 'quiz': st.score_summary(), 'models': app['models']()})
            if self.path == '/api/asks': return self._send(200, {'asks': st.asks(30, chat_only=True), 'roles': sorted(app['roles'])})
            if self.path == '/api/approvals': return self._send(200, {'approvals': st.approvals()})
            if self.path == '/api/toolkit' and app.get('toolkit'): return self._send(200, app['toolkit'].export())
            if self.path == '/api/plan': return self._send(200, app['plan']())
            self._send(404, {'error': 'not found'})
        def do_POST(self):
            ok, who, why = self._auth()
            if not ok: return self._send(401, {'error': why})
            try: b = self._body()
            except Exception: return self._send(400, {'error': 'bad request'})
            st = app['store']
            if self.path == '/api/ask':
                role, prompt = str(b.get('role', 'language')), str(b.get('prompt', '')).strip()
                if role not in app['roles'] or not prompt or len(prompt) > 20000: return self._send(400, {'error': 'role or prompt not accepted'})
                return self._send(200, {'id': st.add_ask(role, prompt)})
            if self.path == '/api/job':
                tool, args = str(b.get('tool', '')), b.get('args', {})
                if tool not in app['tools'] or not isinstance(args, dict): return self._send(400, {'error': 'unknown tool'})
                return self._send(200, {'id': st.add_job(tool, args, source=who)})
            if self.path == '/api/approve':
                try: aid, yes = int(b['id']), bool(b['yes'])
                except Exception: return self._send(400, {'error': 'bad request'})
                return self._send(200, {'changed': st.decide(aid, yes, who)})
            self._send(404, {'error': 'not found'})
    return H

def serve(app, addr='127.0.0.1', port=None):
    if not guard.bind_allowed(addr): raise ValueError('refusing to listen on ' + addr + ': only this computer or a private-tailnet address')
    port = port or free_port(addr)
    httpd = ThreadingHTTPServer((addr, port), make_handler(app)); httpd.daemon_threads = True
    t = threading.Thread(target=httpd.serve_forever, daemon=True, name='server-' + addr); t.start()
    return httpd, port
