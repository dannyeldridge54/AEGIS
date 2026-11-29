import json, math
def N(s): gp = 7/4; gD = 3 + gp + 3.5; s['dN'] = 4/7*gp*(gD/gp)**(4/3)*(10.75/s['g_dec'])**(4/3); return s
def D(s):
    g = math.sqrt(4*math.pi*s['aD']); s['eps'] = 0.36*g*s['delta']/(16*math.pi**2); a = 1/137.036
    s['f_e'] = a*s['eps']**2/(a*s['eps']**2 + s['aN']); s['p'] = 3.8197e-26*s['f_e']/0.5; s['cmb_ok'] = int(s['p'] <= 3.2e-28); return s
def P(s):
    xi = 12*8.89274510040/(4*(2*math.pi)**3); s['xi'] = xi; s['Vol'] = (40*s['c']/(27*xi))**3
    s['M_s'] = (2/math.sqrt(3))**0.25*2.435e18/math.sqrt(4*math.pi*s['Vol']); return s
D0 = dict(g_dec=228.75, aD=0.01, delta=1e-4, aN=1e-3, c=1.62)
f = dict(D0); [f := e(f) for e in (N, D, P)]
b = dict(D0); [b := e(b) for e in (P, D, N)]
keys = ['dN', 'eps', 'f_e', 'p', 'Vol', 'M_s']
same = int(all(f[k] == b[k] for k in keys))
V = dict(n_s=0.9727420442310561, running=-0.0009601866864636869, alpha_s=0.1175, pull_DH=-1.117599546655399, pull_Yp=1.3266374850453482, source='D2576 cloud fixed point')
out = dict(dN=f['dN'], eps=f['eps'], f_e=f['f_e'], cmb_p=f['p'], cmb_ok=f['cmb_ok'], Vol=f['Vol'], M_s=f['M_s'], order_same=same,
           dN_err=abs(f['dN'] - 0.134055411002), eps_rel=abs(f['eps']/8.081420495632e-8 - 1), Vol_rel=abs(f['Vol']/11111.718849203 - 1), Ms_rel=abs(f['M_s']/6.754928454074e15 - 1), visible=V)
json.dump(out, open('fixed_point.json', 'w'), indent=1); print(json.dumps(out))
