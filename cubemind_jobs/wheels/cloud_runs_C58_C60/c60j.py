"""C60j: hidden sector. N D7 on copy E_r^2, image on E_r^3 (disjoint from the visible k=0 copies and from the O7).
FW wants F = E/2 + integral; the sigma-odd B' = 1/2 (E_r^2 - E_r^3) shifts curly F = F - B'. If curly F = 0 is reachable:
no chiral matter, no D-term, pure SU(N) -> gaugino condensation on a rigid dP (chi(O) = 1)."""
exec(open('c60_common.py').read())
out = {}
for r in CL:
    a = cop[(r, 2)]; Bp = 0.5*(I[cop[(r, 2)]] - I[cop[(r, 3)]])
    target = (0.5*I[a] - Bp) @ Ke[a]                         # curly F at L = 0, as a pairing vector
    # need integral L with L.Ke[a] = -target  <=> target integral against H2(X) (pairings of integral L are integral)
    G = lat(a); sol = np.linalg.lstsq((G @ Ke[a]).T, -target, rcond=None)[0]
    exact = np.allclose((sol @ G) @ Ke[a], -target, atol=1e-9); integral = exact and np.allclose(sol, np.round(sol), atol=1e-9)
    vis_touch = [lab[x] for x in range(m) if lab[x][1] == 0 and np.any(np.abs(Ke[a, x]) > 1e-9)]
    O7_touch = bool(np.any(np.abs(Ke[a, lab.index((1, -1))]) > 1e-9))
    chi = float(Ke[a, a, a] + c2e[a]); chiO = float(Ke[a, a, a]/6 + c2e[a]/12)
    out[r] = dict(curlyF_zero=bool(integral), touches_visible_copies=vis_touch, touches_O7=O7_touch, chi=chi, chiO=chiO, surface={3: 'P2', 4: 'dP1', 7: 'chi7 (dP4-like)'}.get(int(chi), '?'))
    print(r, out[r])
# combined: visible B on k=0 pairs and hidden B' on k=2 pairs are independent odd classes -> compatible
print('visible and hidden B-fields live on independent odd classes (k01 vs k23): compatible')
json.dump(out, open('C60_hidden.json', 'w'), indent=1)
