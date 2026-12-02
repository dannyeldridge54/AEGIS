import numpy as np, math, matplotlib, json
matplotlib.use('Agg'); import matplotlib.pyplot as plt
GeV_s = 1 / 6.582e-25; H0 = 67.4e3 / 3.0857e22; Om, OL, Or = 0.315, 0.685, 9.1e-5; T0 = 2.35e-13
# smooth LCDM (no g* steps) for L1: H(T) = H0 sqrt(Or x^4 + Om x^3 + OL), x = T/T0
x = np.logspace(-0.5, 25.5, 6000); H = H0 * np.sqrt(Or * x**4 + Om * x**3 + OL); lT = np.log10(x * T0); lH = np.log10(H)
slope = np.gradient(lH, lT)
rho_r, rho_m, rho_L = Or * x**4, Om * x**3, OL * np.ones_like(x); tot = rho_r + rho_m + rho_L
w_eff = (rho_r / 3 - rho_L) / tot; pred = 1.5 * (1 + w_eff)
dev = np.abs(slope - pred)[5:-5]; L1 = float(dev.max())
eras = dict(radiation=float(np.median(slope[x > 1e8])), matter=float(np.median(slope[(x > 300) & (x < 2000)])), today=float(slope[np.argmin(abs(x - 1))]))
r = 1.826e-5; eps = r / 16; w_inf = -1 + 2 / 3 * eps
w0, sw0 = -0.949, 0.046; L3 = abs(w0 + 1) / sw0
thread_w0 = -0.55; L4 = abs(thread_w0 - w0) / sw0
Hinf = 1.067e12; H0_GeV = H0 / GeV_s; L5 = (Hinf / (H0_GeV * math.sqrt(OL))) ** 2
res = dict(L1_max_dev=L1, L1_PASS=L1 < 0.02, era_slopes=eras, L2_w_inflation=w_inf, L2_one_plus_w=2 / 3 * eps, L3_sigma_from_minus1=L3, L3_PASS=L3 < 2,
           L4_thread_gap_sigma=L4, L5_rho_ratio=L5, L5_log10=math.log10(L5))
print(json.dumps(res, indent=1)); json.dump(res, open('C390_out.json', 'w'), indent=1)
fig, ax = plt.subplots(1, 2, figsize=(17, 6.5), facecolor='black')
for a in ax: a.set_facecolor('black'); a.tick_params(colors='white'); [s.set_color('#666') for s in a.spines.values()]
ax[0].plot(lT, slope, color='#7fdbff', lw=3, label='measured zeros ratio'); ax[0].plot(lT, pred, color='#ffe066', lw=1.2, ls='--', label='3(1+w)/2')
ax[0].plot([15.3, 13], [0, 0], color='#ff7b72', lw=3); ax[0].text(15.3, 0.12, 'inflation: ratio 0\n(w = -1 + %.1e)' % (2 / 3 * eps), color='#ff7b72', fontsize=9)
ax[0].invert_xaxis(); ax[0].set_ylim(-0.2, 2.3); ax[0].legend(facecolor='black', labelcolor='white'); ax[0].set_xlabel('log10(T / GeV)', color='white'); ax[0].set_ylabel('zeros ratio', color='white')
ax[0].set_title(f'Inner swirl: ratio = 3(1+w)/2 (max deviation {L1:.1e})', color='white')
th = np.linspace(0, 2 * np.pi, 400); ax[1].plot(np.cos(th), np.sin(th), color='#333', lw=1)
pts = [('inflation\nw = -1', -1, '#ff7b72'), ('radiation\nw = +1/3', 1 / 3, '#ffe066'), ('matter\nw = 0', 0, '#7fdc8a'), (f'dark energy today\nw0 = {w0} +- {sw0}', w0, '#c792ea')]
ang = [np.pi / 2 + 0.25, -np.pi / 6, -5 * np.pi / 6, np.pi / 2 - 0.45]
for (lab, w, c), a in zip(pts, ang):
    ax[1].scatter([np.cos(a)], [np.sin(a)], s=260, color=c, zorder=5); ax[1].text(1.18 * np.cos(a), 1.18 * np.sin(a), lab, color='white', ha='center', va='center', fontsize=10)
for a1, a2 in ((ang[0], ang[1]), (ang[1], ang[2]), (ang[2], ang[3])):
    aa = np.linspace(a1, a2 + (2 * np.pi if a2 < a1 and a1 - a2 > np.pi else 0), 60) if False else np.linspace(a1, a2 - (2 * np.pi if a2 > a1 else 0), 60)
    ax[1].plot(np.cos(aa), np.sin(aa), color='white', lw=1.5)
ax[1].annotate('', xy=(np.cos(ang[0]) + 0.02, np.sin(ang[0]) - 0.02), xytext=(np.cos(ang[3]), np.sin(ang[3])), arrowprops=dict(arrowstyle='->', color='#c792ea', ls='--', lw=1.5))
ax[1].text(0, 0.15, f'outer swirl: the w loop\nends differ by 10^{math.log10(L5):.0f} in energy density\nboard thread alone: w0 = {thread_w0} ({L4:.1f} sigma from data)', color='white', ha='center', fontsize=10)
ax[1].text(0, -0.35, f'today vs -1: {L3:.1f} sigma (loop can close)', color='#c792ea', ha='center', fontsize=10)
ax[1].set_aspect('equal'); ax[1].axis('off'); ax[1].set_xlim(-1.7, 1.7); ax[1].set_ylim(-1.5, 1.6); ax[1].set_title('Outer swirl: w goes round and comes back toward -1', color='white')
plt.tight_layout(); plt.savefig('two_swirls.png', dpi=100, facecolor='black')
