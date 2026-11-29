"""Who may talk to CubeMind. Pure logic, no sockets.
- It may listen only on this computer (127.0.0.1) or on a private-tailnet address (100.64.0.0/10). Never on a public or wildcard address.
- The Host header must be on the allow-list (stops DNS-rebinding attacks on a local page).
- The desktop itself needs no token. Anything else (the phone) needs a device token; tokens are stored only as hashes and can be revoked."""
import hashlib, hmac, ipaddress, json, secrets
from pathlib import Path

TAILNET = ipaddress.ip_network('100.64.0.0/10')

def bind_allowed(addr):
    try: ip = ipaddress.ip_address(addr)
    except ValueError: return False
    return ip.is_loopback or (ip.version == 4 and ip in TAILNET)

def host_allowed(host_header, allowed_hosts):
    if not host_header: return False
    h = host_header.strip().lower()
    name = h.rsplit(':', 1)[0] if (h.count(':') == 1) else h
    return name in {a.lower() for a in allowed_hosts}

class Devices:
    def __init__(self, path): self.path = Path(path); self._d = json.loads(self.path.read_text()) if self.path.exists() else {}
    def _save(self): self.path.parent.mkdir(parents=True, exist_ok=True); self.path.write_text(json.dumps(self._d, indent=1))
    def add(self, name):
        tok = secrets.token_urlsafe(24); self._d[name] = hashlib.sha256(tok.encode()).hexdigest(); self._save(); return tok  # shown once
    def revoke(self, name):
        ok = self._d.pop(name, None) is not None; self._save(); return ok
    def names(self): return sorted(self._d)
    def who(self, token):
        if not token: return None
        h = hashlib.sha256(token.encode()).hexdigest()
        for n, v in self._d.items():
            if hmac.compare_digest(h, v): return n
        return None

def is_local_desktop(client_ip, host_header, headers):
    """True only for a browser on this same computer talking to localhost directly (not through a forwarder)."""
    try: loop = ipaddress.ip_address(client_ip).is_loopback
    except ValueError: return False
    fwd = any(k.lower() in ('x-forwarded-for', 'forwarded', 'tailscale-user-login', 'x-forwarded-host') for k in headers)
    return loop and not fwd and host_allowed(host_header, ['localhost', '127.0.0.1'])

def tailnet_login(client_ip, header_map, allowed_logins):
    """Tailscale's own forwarder (tailscale serve) runs on this computer and stamps each request with the signed-in account.
    It removes any copy of that header sent by the caller. So: accept it only from this computer, and only for listed accounts."""
    try:
        if not ipaddress.ip_address(client_ip).is_loopback: return None
    except ValueError: return None
    login = (header_map.get('tailscale-user-login') or '').strip().lower()
    return login if login and login in {a.lower() for a in (allowed_logins or [])} else None

def authorise(client_ip, host_header, headers, token, devices, allowed_hosts, header_map=None, allowed_logins=None):
    """Returns (ok, who, reason)."""
    if not host_allowed(host_header, allowed_hosts): return False, None, 'host not allowed'
    if is_local_desktop(client_ip, host_header, headers): return True, 'desktop', ''
    login = tailnet_login(client_ip, header_map or {}, allowed_logins)
    if login: return True, login, ''
    who = devices.who(token)
    return (True, who, '') if who else (False, None, 'device token needed')
