"""D2586 (PREREG_D2586_HELIX_BRACKET): two strands bracket each open dial to its pass/fail boundary, then reverse to confirm."""
import json, math
MP = 2.435e18; VOL = 1.11e4; MW = 687.0; SV0 = 3e-24/1.1676e-17
def gstar(T): return 228.75 if T > 3e3 else (106.75 if T > 170 else (86.25 if T > 80 else (61.75 if T > 1 else (17.25 if T > 0.15 else 10.75))))
def field(m32, x, a, f):
    mv = 0.348*m32/math.sqrt(VOL); unit = mv**3/MP**2; gaug = mv > 2*MW
    Gvis = unit*(12*(4/3)*x*x*(2 if gaug else 1) + 2*(4/3))/(128*math.pi); Gax = a*unit/(48*math.pi)
    T = 1.0
    for _ in range(40): T = (90/(math.pi**2*gstar(T)))**0.25*math.sqrt((Gvis + Gax)*MP)
    dN = (43/7)*(10.75/gstar(T))**(1/3)*Gax/Gvis + 0.134*f
    if T > MW/25: Om = 0.12*(MW/2700)**2
    else:
        g = gstar(T); H = math.sqrt(math.pi**2*g/90)*T*T/MP; s = 2*math.pi**2/45*g*T**3; Om = max(2.74e8*MW*H/(SV0*s), 0.12*(MW/2700)**2)
    Td = 0.033*(m32/2.6e5)**1.5
    ok = T > 5e-3 and Om <= 0.12 and Td > MW/25 and 0.04 <= dN <= 0.29
    return ok, dict(T_R=T, dN=dN, Omega=Om, T_grav=Td)
def helix(pred, lo, hi, tol=1e-6):
    """strand L at lo, strand H at hi; returns the boundary b and which side passes, or None."""
    pl, ph = pred(lo), pred(hi); turns = 0
    if pl == ph: return dict(boundary=None, passes_everywhere=pl, turns=0)
    while hi - lo > tol:
        mid = (lo + hi)/2; pm = pred(mid); turns += 1
        if pm == pl: lo = mid
        else: hi = mid
    b = (lo + hi)/2
    rev = dict(below=pred(max(b - 1e-4, 0)), above=pred(b + 1e-4))
    return dict(boundary=b, pass_side='low' if pl else 'high', turns=turns, reverse_confirms=rev['below'] != rev['above'], reverse=rev)
out = {}
for m32 in (1e9, 1e10, 1e12):
    r = {}
    for f in (1.0, 0.0):
        r[f'a_max(x=0.722,f={f})'] = helix(lambda a: field(m32, 0.722, a, f)[0], 0.0, 1.0)
        r[f'x_min(a=1,f={f})'] = helix(lambda x: field(m32, x, 1.0, f)[0], 0.40, 1.00)
    am = r['a_max(x=0.722,f=0.0)']['boundary']
    if am: r['f_max(x=0.722,a=a_max/2)'] = helix(lambda ff: field(m32, 0.722, am/2, ff)[0], 0.0, 1.0)
    out[f'{m32:.0e}'] = r
found = [(m, k, v['boundary'], v.get('pass_side'), v.get('reverse_confirms')) for m, r in out.items() for k, v in r.items() if v.get('boundary') is not None]
nob = [(m, k, v['passes_everywhere']) for m, r in out.items() for k, v in r.items() if v.get('boundary') is None]
res = dict(brackets=out, found=found, no_boundary=nob, all_confirmed=all(x[4] for x in found), verdict='ENDPOINTS-FOUND' if found and all(x[4] for x in found) else 'NO-BOUNDARY')
json.dump(res, open('field_tests/results/d2586_helix_bracket.json', 'w'), indent=1, default=float)
for m, k, b, side, c in found: print(m, k, f'boundary {b:.6f}', 'passes on the', side, 'side', 'confirmed' if c else 'NOT CONFIRMED')
for m, k, pe in nob: print(m, k, 'no boundary in range —', 'passes everywhere' if pe else 'fails everywhere')
print(res['verdict'])
