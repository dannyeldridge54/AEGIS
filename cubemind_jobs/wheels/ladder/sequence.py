import numpy as np, math, json, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
MPL, MPred = 1.22e19, 2.435e18
Nstar, Hinf, Trh, Teq, m32, Vol = 55, 1.067e12, 5.08e7, 0.8e-9, 4.072e13, 4.149e4
gs = lambda T: 106.75 if T > 150 else 61.75 if T > 0.2 else 17.25 if T > 0.1 else 10.75 if T > 5e-4 else 3.36
Hrad = lambda T: 1.66 * math.sqrt(gs(T)) * T * T / MPL          # GeV
z_infl = Nstar / math.log(10)
z_reh = (2 / 3) * math.log10(Hinf / Hrad(Trh))                    # w = 0 era: H ~ a^-3/2
z_rad = math.log10(Trh / Teq) + math.log10((gs(Trh) / 3.36) ** (1 / 3))   # a ~ g*^-1/3 / T
z_mat = math.log10(1 / (1 + 0.3) / 2.9e-4)                        # equality (z ~ 3400) -> matter-Lambda equality (z ~ 0.3)
z_de = math.log10(1 + 0.3)
eras = [('inflation', -1, z_infl), ('reheating (modulus/inflaton oscillation)', 0, z_reh), ('radiation', 1 / 3, z_rad), ('matter', 0, z_mat), ('dark energy (so far)', -0.95, z_de)]
ratios = [round(1.5 * (1 + w), 3) for _, w, _ in eras]; ratios_ideal = [1.5 * (1 + w) for w in (-1, 0, 1 / 3, 0, -1)]
Q1 = ratios_ideal == ratios_ideal[::-1]
with_kin = [0, 3, 1.5, 2, 1.5, 0]; Q2 = with_kin == with_kin[::-1]
mV = m32 / math.sqrt(Vol); Td = mV ** 1.5 / MPred ** 0.5; Q3 = Td / Trh
drops = [(150, 106.75, 61.75, 'top, Higgs, W, Z, ...'), (0.2, 61.75, 17.25, 'quarks and gluons -> pions (QCD)'), (0.1, 17.25, 10.75, 'pions, muons'), (5e-4, 10.75, 3.36, 'e+e- annihilation')]
dNeff = 8 / 7 * (11 / 4) ** (4 / 3) * (3.36 / 2) * 0.2 ** 4
res = dict(durations_zeros={n: round(z, 2) for n, _, z in eras}, ratios=ratios, Q1_palindrome_without_kination=Q1, Q2_palindrome_with_kination=Q2,
           Q3_modulus_decay_T=Td, Q3_ratio_to_Trh=Q3, drops=[(T, a, b, s) for T, a, b, s in drops], dark_strand_dNeff=dNeff)
print(json.dumps(res, indent=1, default=str)); json.dump(res, open('C391_out.json', 'w'), indent=1, default=str)
# vortex spiral: angle advances with zeros of a; radius = log10 T (centre = hottest); colour = zeros ratio
fig, ax = plt.subplots(figsize=(11, 11), facecolor='black'); ax.set_facecolor('black')
cmap = {0: '#ff7b72', 1.5: '#7fdc8a', 2: '#ffe066', 3: '#c792ea'}
theta0, r_of = 0.0, (lambda lz: 22 - lz)        # radius grows outward as temperature falls
Tstart = (Hinf * MPL / (1.66 * math.sqrt(106.75))) ** 0.5   # equivalent bath T at H_inf (for placing the spiral)
segs = [('inflation', 0, z_infl, math.log10(Tstart), math.log10(Tstart)), ('reheating', 1.5, z_reh, math.log10(Tstart), math.log10(Trh)),
        ('radiation', 2, z_rad, math.log10(Trh), math.log10(Teq)), ('matter', 1.5, z_mat, math.log10(Teq), math.log10(2.35e-13 * 1.3)), ('dark energy', 0, z_de, math.log10(2.35e-13 * 1.3), math.log10(2.35e-13))]
tot = sum(s[2] for s in segs); th = 0.0
for name, ratio, dz, l0, l1 in segs:
    tt = np.linspace(th, th + 2 * np.pi * 3 * dz / tot, 200); rr = np.linspace(r_of(l0), r_of(l1), 200)
    ax.plot(rr * np.cos(tt), rr * np.sin(tt), color=cmap[ratio], lw=5, solid_capstyle='round')
    m = len(tt) // 2; ax.text(rr[m] * np.cos(tt[m]) * 1.08, rr[m] * np.sin(tt[m]) * 1.08, f'{name}\nratio {ratio}, {dz:.1f} zeros', color='white', fontsize=10, ha='center')
    if name == 'radiation':
        for T, a, b, s in drops:
            f = (l0 - math.log10(T)) / (l0 - l1); k = int(f * 199); ax.scatter([rr[k] * np.cos(tt[k])], [rr[k] * np.sin(tt[k])], s=60, color='white', zorder=5)
            ax.text(rr[k] * np.cos(tt[k]) * 0.86, rr[k] * np.sin(tt[k]) * 0.86, s, color='#bbb', fontsize=8, ha='center')
    th = tt[-1]
ax.text(0, 0, 'centre:\nhottest', color='white', ha='center', va='center', fontsize=10)
ax.set_title('Era sequence on the vortex: zeros ratio 0 -> 1.5 -> 2 -> 1.5 -> 0 (palindrome)\nkination (ratio 3) would sit between inflation and reheating; dark strand rides at 0.2 T (dN_eff %.3f)' % dNeff, color='white', fontsize=12)
ax.set_aspect('equal'); ax.axis('off'); plt.savefig('era_vortex.png', dpi=100, facecolor='black', bbox_inches='tight')
