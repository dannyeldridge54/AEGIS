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
