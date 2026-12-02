"""C376 (PREREG_C376_PINCH_AND_TWIST): the pinch on the flux side - a conifold throat with M units of flux through the shrinking cycle and K through its dual.
z_cf = exp(-2 pi K/(g_s M)); warp at the tip e^(4A0) = |z_cf|^(4/3); anti-D3 uplift (order of magnitude, labelled) V_up ~ (g_s/8pi) |z_cf|^(4/3)/((g_s M)^2 Vol^(4/3));
LVS depth |V_LVS| ~ g_s W0^2/(8 pi Vol^3). Which integer (M, K) with g_s M >= 1, M >= 2, M K <= 88 lift the LVS minimum to within x10?"""
import math, json
def throats(gs=0.121, W0=10.0, Vol=41491.4, room=88):
    lvs = gs*W0**2/(8*math.pi*Vol**3); rows = []
    for M in range(2, room + 1):
        if gs*M < 1: continue
        for K in range(1, room//M + 1):
            z = math.exp(-2*math.pi*K/(gs*M)); up = gs/(8*math.pi)*z**(4/3)/((gs*M)**2*Vol**(4/3))
            rows.append(dict(M=M, K=K, tadpole=M*K, log10_z=math.log10(z), log10_warp=4/3*math.log10(z), log10_uplift_over_lvs=math.log10(up/lvs)))
    hits = [r for r in rows if abs(r['log10_uplift_over_lvs']) <= 1]
    return dict(lvs_log10=math.log10(lvs), throats=len(rows), hits=hits, range_log10_ratio=(min(r['log10_uplift_over_lvs'] for r in rows), max(r['log10_uplift_over_lvs'] for r in rows)))
if __name__ == '__main__':
    r = throats(); print('allowed throats', r['throats'], '| uplift/LVS from 10^%.1f to 10^%.1f' % r['range_log10_ratio'], '| within x10:', [(h['M'], h['K'], round(h['log10_uplift_over_lvs'], 2)) for h in r['hits']])
    json.dump(r, open('cloud_runs/C376_conifold.json', 'w'), indent=1)

# ---- C377 (Danny 20:42): at the throat, turn the mirrors inward and put catchers on them.
# The pinched cycle has its own coordinate z_cf = |z| e^{i phi}. Turning inward = walking phi around the circle; the mirror (opposite) turn = z_cf -> conj(z_cf) with
# (M, K) -> (-M, -K) (both fluxes reversed: same tadpole M K, same depth). Catchers: anything in the throat that changes under either turn is recorded.
def throat_turns(M=11, K=2, gs=0.121, W0=10.0, Vol=41491.4, steps=12):
    import cmath
    base = math.exp(-2*math.pi*K/(gs*M)); lvs = gs*W0**2/(8*math.pi*Vol**3); caught = []
    up = lambda z, MM: gs/(8*math.pi)*abs(z)**(4/3)/((gs*MM)**2*Vol**(4/3))
    for k in range(steps):
        phi = 2*math.pi*k/steps; z = base*cmath.exp(1j*phi)                   # the inward turn: around the throat's circle
        zt, Mt, Kt = z.conjugate(), -M, -K                                      # the mirror turn
        a, b = up(z, M)/lvs, up(zt, Mt)/lvs; tad = (M*K, Mt*Kt)
        if abs(a/b - 1) > 1e-12 or tad[0] != tad[1]: caught.append(dict(phi=phi, uplift=(a, b), tadpole=tad))
    return dict(M=M, K=K, steps=steps, uplift_over_lvs=up(base, M)/lvs, caught=caught,
                reading='nothing changes at this order: the depth |z_cf| and the uplift are the same at every phase and under the mirror turn; the phase is a flat direction (a throat axion) whose mass needs the next-order terms')
if __name__ == '__main__' and 'turn' in __import__('sys').argv:
    for MK in ((11, 2), (18, 3)): r = throat_turns(*MK); print(MK, 'uplift/LVS %.3f' % r['uplift_over_lvs'], '| caught', len(r['caught']), '|', r['reading'][:80])
    json.dump([throat_turns(11, 2), throat_turns(18, 3)], open('cloud_runs/C377_throat_turns.json', 'w'), indent=1)
