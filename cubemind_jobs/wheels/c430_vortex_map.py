"""C430 vortex map: every engine point and what it uses (edges from today's engine + agent results), then reduce to the centre."""
import networkx as nx, json, collections
# node: (kind, ring, rung)  kind: ROOT input / GEO geometry / SCALE / LIGHT;  ring = discrete symmetry it is charged under; rung = power of sqrt(Vol) below M_p (scales)
N = {
 'WP4 weights (7,2,12,6,3)': ('ROOT', 'Z30', None), 'flux N=100': ('ROOT', None, None), 'g_s': ('ROOT', None, None), 'W0': ('ROOT', None, None),
 'dP3 quiver (18 fields)': ('ROOT', 'U(1)^6 / D6', None), 'dark copy (partial)': ('ROOT', None, None),
 'Z12 point (7,2,3)': ('GEO', 'Z12', None), 'chi = -72': ('GEO', None, None), 'h21 = 43+6': ('GEO', 'Z30', None), 'twisted moduli (sectors 10,15,20)': ('GEO', 'Z30', None),
 'flat direction (X^7 Y)': ('GEO', 'Z10', None), '7 junior cycles / 7 O3': ('GEO', 'Z12', None), 'tadpole room 112': ('GEO', None, None),
 'K3 fibre (alpha 1/2)': ('GEO', None, None), 'small cycle tau_s (SU(3) condensate)': ('GEO', None, None),
 'Vol': ('SCALE', None, 0), 'M_s': ('SCALE', None, 1), 'm32': ('SCALE', None, 2), 'H_inf': ('SCALE', None, 2), 'm_Phi (volume modulus)': ('SCALE', None, 3),
 'H ceiling (CKLQ)': ('SCALE', None, 3), 'E3 Majorana M1': ('SCALE', 'U(1)_B-L', 3), 'm_soft': ('SCALE', None, 3), 'T_rh': ('SCALE', None, 3), 'T_d (modulus decay)': ('SCALE', None, 4),
 'flavour r = m32/M_s': ('SCALE', 'D6 -> S2', 1), 'gauge couplings 1/(6 g_s)': ('SCALE', 'U(1)^6 / D6', None), 'Lambda_D (dark QCD)': ('SCALE', None, None),
 'L:n_s / r': ('LIGHT', None, None), 'L:volume hold U39': ('LIGHT', None, None), 'L:baryogenesis U36': ('LIGHT', 'U(1)_B-L', None), 'L:proton U86': ('LIGHT', 'U(1)_5=3B', None),
 'L:flavour U42': ('LIGHT', 'D6', None), 'L:hypercharge U53/U56': ('LIGHT', 'U(1)_Y', None), 'L:gauge abs U87': ('LIGHT', 'U(1)^6 / D6', None),
 'L:dark radiation U48/U60': ('LIGHT', 'U(1)_U2 (z=0)', None), 'L:neutrino scale U84': ('LIGHT', None, None), 'L:dark pions U83': ('LIGHT', 'dark U(1)', None),
 'L:dark energy U62/U85': ('LIGHT', None, None), 'fitted textures M1-M8': ('ROOT', None, None), 'dark-energy dials (beta, slope)': ('ROOT', None, None), 'kappa_decay dial': ('ROOT', None, None), 'A_s (data)': ('ROOT', None, None), 'steered vD_ratio, xi_D': ('ROOT', None, None), 'alpha_G running (registry)': ('ROOT', None, None), 'L:Higgs stability U13': ('LIGHT', None, None), 'L:tadpole U82': ('LIGHT', None, None), 'L:O3/uplift A5c/A6': ('LIGHT', None, None),
}
E_ = [('WP4 weights (7,2,12,6,3)', x) for x in ('Z12 point (7,2,3)', 'chi = -72', 'h21 = 43+6', 'K3 fibre (alpha 1/2)', 'small cycle tau_s (SU(3) condensate)')] + [
 ('h21 = 43+6', 'twisted moduli (sectors 10,15,20)'), ('WP4 weights (7,2,12,6,3)', 'flat direction (X^7 Y)'), ('Z12 point (7,2,3)', '7 junior cycles / 7 O3'),
 ('7 junior cycles / 7 O3', 'tadpole room 112'), ('7 junior cycles / 7 O3', 'L:O3/uplift A5c/A6'), ('flux N=100', 'tadpole room 112'), ('tadpole room 112', 'L:tadpole U82'),
 ('flux N=100', 'W0'), ('flux N=100', 'g_s'), ('chi = -72', 'Vol'), ('g_s', 'Vol'), ('W0', 'Vol'), ('small cycle tau_s (SU(3) condensate)', 'Vol'),
 ('Vol', 'M_s'), ('g_s', 'M_s'), ('Vol', 'm32'), ('W0', 'm32'), ('m32', 'm_Phi (volume modulus)'), ('Vol', 'm_Phi (volume modulus)'), ('m32', 'H ceiling (CKLQ)'),
 ('M_s', 'E3 Majorana M1'), ('small cycle tau_s (SU(3) condensate)', 'E3 Majorana M1'), ('m32', 'm_soft'), ('Vol', 'm_soft'),
 ('H_inf', 'T_rh'), ('kappa_decay dial', 'T_rh'), ('A_s (data)', 'H_inf'), ('g_s', 'Lambda_D (dark QCD)'), ('steered vD_ratio, xi_D', 'L:dark pions U83'), ('alpha_G running (registry)', 'L:hypercharge U53/U56'), ('m_soft', 'L:hypercharge U53/U56'), ('M_s', 'L:hypercharge U53/U56'), ('m_Phi (volume modulus)', 'T_d (modulus decay)'), ('dP3 quiver (18 fields)', 'T_d (modulus decay)'),
 ('m32', 'flavour r = m32/M_s'), ('M_s', 'flavour r = m32/M_s'), ('dP3 quiver (18 fields)', 'flavour r = m32/M_s'),
 ('g_s', 'gauge couplings 1/(6 g_s)'), ('dP3 quiver (18 fields)', 'gauge couplings 1/(6 g_s)'), ('dark copy (partial)', 'Lambda_D (dark QCD)'),
 ('H_inf', 'L:n_s / r'), ('Vol', 'L:n_s / r'), ('H_inf', 'L:volume hold U39'), ('H ceiling (CKLQ)', 'L:volume hold U39'),
 ('E3 Majorana M1', 'L:baryogenesis U36'), ('T_rh', 'L:baryogenesis U36'), ('T_d (modulus decay)', 'L:baryogenesis U36'), ('L:volume hold U39', 'L:baryogenesis U36'),
 ('dP3 quiver (18 fields)', 'L:proton U86'), ('alpha_G running (registry)', 'L:proton U86'), ('m_soft', 'L:proton U86'),
 ('fitted textures M1-M8', 'L:flavour U42'), ('dP3 quiver (18 fields)', 'L:flavour U42'), ('K3 fibre (alpha 1/2)', 'L:hypercharge U53/U56'),
 ('gauge couplings 1/(6 g_s)', 'L:gauge abs U87'), ('m_Phi (volume modulus)', 'L:dark radiation U48/U60'), ('dP3 quiver (18 fields)', 'L:dark radiation U48/U60'), ('m_soft', 'L:dark radiation U48/U60'),
 ('E3 Majorana M1', 'L:neutrino scale U84'), ('M_s', 'L:neutrino scale U84'), ('Lambda_D (dark QCD)', 'L:dark pions U83'), ('M_s', 'L:dark pions U83'),
 ('dark-energy dials (beta, slope)', 'L:dark energy U62/U85'), ('m_soft', 'L:Higgs stability U13'), ('twisted moduli (sectors 10,15,20)', 'L:O3/uplift A5c/A6'), ('flat direction (X^7 Y)', 'L:O3/uplift A5c/A6')]
G = nx.DiGraph(); G.add_nodes_from(N); G.add_edges_from(E_); assert nx.is_directed_acyclic_graph(G)
roots = [n for n in G if G.in_degree(n) == 0]; lights = [n for n in G if N[n][0] == 'LIGHT']
depth = {n: 0 for n in roots}
for n in nx.topological_sort(G):
    for m in G.successors(n): depth[m] = max(depth.get(m, 0), depth[n] + 1)
print('ROOTS (the centre):', roots)
print('rings (around):', dict(collections.Counter(N[n][1] for n in G if N[n][1])))
print('layers out from the centre:')
for d in range(max(depth.values()) + 1): print(f'  {d}:', sorted(n for n in G if depth[n] == d))
# reduction 1: hub = the node most lights depend on (through any path)
reach = {n: len([l for l in lights if l in nx.descendants(G, n)]) for n in G if N[n][0] != 'LIGHT'}
hubs = sorted(reach.items(), key=lambda kv: -kv[1])[:8]; print('hubs (lights downstream):', hubs)
# reduction 2: minimal set of non-root nodes that separates roots from all lights (vortex throat)
H = G.copy(); s, t = '_S', '_T'; H.add_edges_from((s, r) for r in roots); H.add_edges_from((l, t) for l in lights)
for n in list(H): 
    if n in (s, t): continue
cut = nx.minimum_node_cut(H, s, t); print('throat (min node cut roots->lights):', sorted(cut), len(cut))
json.dump(dict(roots=roots, depth=depth, hubs=hubs, throat=sorted(cut)), open('cloud_runs/C429/VORTEX_MAP.json', 'w'), indent=1)
# reduction 3: smallest set of INTERMEDIATE nodes through which every root->light path passes (the vortex throat), brute force
import itertools
mid = [n for n in G if n not in roots and N[n][0] != 'LIGHT']
def covers(S):
    H = G.copy(); H.remove_nodes_from(S)
    return all(not any(nx.has_path(H, r, l) for r in roots if r in H) for l in lights if l in H)
for k in range(1, 6):
    sols = [S for S in itertools.combinations(mid, k) if covers(S)]
    if sols: print(f'throat size {k}:', [sorted(s) for s in sols[:6]], f'({len(sols)} sets)'); break
# lights that do NOT pass through Vol (the off-arm lights)
H = G.copy(); H.remove_node('Vol'); off = sorted(l for l in lights if any(nx.has_path(H, r, l) for r in roots))
print('lights with a path that avoids Vol:', off)
