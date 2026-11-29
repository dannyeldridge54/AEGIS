"""Add or remove a phone.  python -m cubemind_app.devices add phone   |   revoke phone   |   list
The token is printed ONCE; type it into the page on the phone. Only its hash is stored."""
import sys
from cubemind_app.launcher import home
from cubemind_app.service.guard import Devices

def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]; d = Devices(home() / 'devices.json')
    if a[:1] == ['add'] and len(a) == 2: print('Token for', a[1], '(shown once):', d.add(a[1]))
    elif a[:1] == ['revoke'] and len(a) == 2: print('revoked' if d.revoke(a[1]) else 'no such device')
    elif a[:1] == ['list']: print('\n'.join(d.names()) or '(none)')
    else: print(__doc__)
if __name__ == '__main__': main()
