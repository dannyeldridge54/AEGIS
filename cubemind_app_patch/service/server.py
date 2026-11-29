"""The local page and its small API. Standard library only. Screens: Status, Plan, Ask, Approve, Primes."""
import json, socket, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from . import guard

UI = Path(__file__).resolve().parent.parent / 'ui' / 'index.html'

ICON = (b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="96" fill="#14130f"/>'
        b'<g fill="none" stroke="#e0a95a" stroke-width="22" stroke-linejoin="round"><path d="M256 96 396 176v160L256 416 116 336V176z"/>'
        b'<path d="M256 96v160m0 0 140-80M256 256l-140-80M256 256v160"/></g><circle cx="256" cy="256" r="26" fill="#e0a95a"/></svg>')
MANIFEST = json.dumps({'name': 'CubeMind', 'short_name': 'CubeMind', 'start_url': '/', 'display': 'standalone', 'background_color': '#14130f',
                       'theme_color': '#14130f', 'icons': [{'src': '/icon.svg', 'sizes': 'any', 'type': 'image/svg+xml', 'purpose': 'any maskable'}]}).encode()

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
            if self.path == '/manifest.webmanifest': return self._send(200, MANIFEST, 'application/manifest+json')    # lets a phone add it to the home screen
            if self.path in ('/icon.svg', '/favicon.ico'): return self._send(200, ICON, 'image/svg+xml')
            if self.path == '/api/health': return self._send(200, app['health']())
            ok, who, why = self._auth()
            if not ok: return self._send(401, {'error': why})
            st = app['store']
            if self.path == '/api/status': return self._send(200, {'who': who, 'health': app['health'](), 'counts': st.job_counts(), 'jobs': st.jobs(25),
                                                                     'toolkit': app['toolkit'].summary() if app.get('toolkit') else None,
                                                                     'trajectory': st.trajectory(7), 'quiz': st.score_summary(), 'progress': st.section_progress(), 'models': app['models']()})
            if self.path == '/api/asks': return self._send(200, {'asks': st.asks(30, chat_only=True), 'roles': sorted(app['roles'])})
            if self.path == '/api/approvals': return self._send(200, {'approvals': st.approvals_with_outcome()})
            if self.path == '/api/toolkit' and app.get('toolkit'): return self._send(200, app['toolkit'].export())
            if self.path == '/api/plan': return self._send(200, app['plan']())
            if self.path == '/api/primes':
                from cubemind_app.core import primes; return self._send(200, primes.status(app['home']))
            if self.path == '/api/picture/field.svg':
                from cubemind_app.core import pictures; return self._send(200, pictures.field_svg().encode(), 'image/svg+xml')
            if self.path == '/api/picture/trajectory.svg':
                from cubemind_app.core import pictures; return self._send(200, pictures.trajectory_svg(st.trajectory(14)).encode(), 'image/svg+xml')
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
            if self.path == '/api/propose_install':
                try: aid = app['propose'](str(b.get('package', '')), str(b.get('why', ''))[:500])
                except ValueError as e: return self._send(400, {'error': str(e)})
                return self._send(200, {'id': aid})
            if self.path == '/api/primes/start':
                from cubemind_app.core import primes; return self._send(200, primes.start(app['home']))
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
