"""D2537 (PREREG_D2537_SET4): tilt C = chi/(4(2pi)^3 Vol), Vol from M_s."""
import json, math
MP = 2.435e18; K = 4*(2*math.pi)**3
def vol(Ms, gs): return (gs**0.25*MP/Ms)**2/(4*math.pi)
rows = []
for gs in (1.1547, 0.6, 0.2):
    for Ms in (6.6e15, 7.0e15):
        V = vol(Ms, gs); rows.append(dict(g_s=gs, M_s=Ms, Vol=V, chi_lo=K*V*3.4e-7, chi_hi=K*V*1.25e-6))
main = [r for r in rows if r['g_s'] == 1.1547]
lo, hi = min(r['chi_lo'] for r in main), max(r['chi_hi'] for r in main)
evens = [c for c in range(2, 501, 2) if lo <= c <= hi]
vol_ok = all(1e4 <= r['Vol'] <= 3e5 for r in main)
out = dict(K=K, rows=rows, chi_range_gs_rho=(lo, hi), even_chi=evens, vol_in_B6=vol_ok, verdict='CONSISTENT' if evens and vol_ok else 'TENSION')
json.dump(out, open('field_tests/results/d2537_tilt_volume.json', 'w'), indent=1); print(json.dumps(out, indent=1))
