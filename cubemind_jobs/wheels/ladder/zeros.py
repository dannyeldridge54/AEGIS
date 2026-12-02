import numpy as np, matplotlib, math
matplotlib.use('Agg'); import matplotlib.pyplot as plt
HBAR = 6.582e-25; MPL = 1.22e19; MPred = 2.435e18; T0 = 2.35e-13          # GeV s; GeV; GeV; today's CMB T in GeV
H0 = 67.4 * 1e3 / 3.0857e22                                             # 1/s
Om, OL = 0.315, 0.685; Or = 9.1e-5
def gstar(T):   # effective relativistic degrees of freedom (step model, literature)
    return 106.75 if T > 150 else 61.75 if T > 0.2 else 17.25 if T > 0.1 else 10.75 if T > 5e-4 else 3.36
def H_of_T(T):
    a = T0 / T * (3.91 / (gstar(T) if gstar(T) < 4 else gstar(T))) ** (1 / 3) if T > 1e-12 else T0 / T
    rad = 1.66 * math.sqrt(gstar(T)) * T * T / MPL / HBAR                  # radiation-era formula
    lcdm = H0 * math.sqrt(Or * (T / T0) ** 4 + Om * (T / T0) ** 3 + OL)    # LCDM (no g* steps) for the late universe
    return rad if T > 1e-6 else lcdm
Ts = np.logspace(math.log10(MPL), math.log10(T0), 600); Hs = np.array([H_of_T(T) for T in Ts])
slope = np.gradient(np.log10(Hs), np.log10(Ts))
board = [('Planck wall', MPL), ('inflation energy V^1/4 (board)', (3 * (1.067e12) ** 2 * MPred ** 2) ** 0.25), ('M_PS = M_s (board)', 1.989e15),
         ('reheating T_rh (board)', 5.08e7), ('electroweak', 246), ('QCD', 0.2), ('BBN', 1e-3), ('matter-radiation equality', 0.8e-9),
         ('recombination', 0.26e-9), ('today (CMB)', T0)]
for n, T in board: print(f'{n:32s} T = {T:9.3g} GeV  zeros {math.log10(T):6.2f}  spin H = {H_of_T(T):9.3g} /s  zeros {math.log10(H_of_T(T)):6.2f}')
print('zeros-ratio (spin zeros per temperature zero): radiation era %.2f, matter era %.2f, today %.2f' % (np.median(slope[(Ts > 1e-6) & (Ts < 1e18)]), np.median(slope[(Ts < 5e-10) & (Ts > 5e-12)]), slope[-1]))
fig, ax = plt.subplots(1, 2, figsize=(17, 6.5), facecolor='black')
for a in ax: a.set_facecolor('black'); a.tick_params(colors='white'); [s.set_color('#666') for s in a.spines.values()]
ax[0].plot(np.log10(Ts), np.log10(Hs), color='#ffe066', lw=2.5)
for n, T in board:
    ax[0].scatter([math.log10(T)], [math.log10(H_of_T(T))], color='#ff7b72', zorder=5); ax[0].text(math.log10(T), math.log10(H_of_T(T)) + 1.5, n, color='white', fontsize=8, rotation=35)
ax[0].invert_xaxis(); ax[0].set_xlabel('temperature zeros  log10(T / GeV)   (centre = left)', color='white'); ax[0].set_ylabel('spin zeros  log10(H x 1 s)', color='white')
ax[0].set_title('How far the zeros scale: Planck wall to today', color='white')
ax[1].plot(np.log10(Ts), slope, color='#7fdbff', lw=2.5); ax[1].axhline(2, color='#7fdc8a', ls='--'); ax[1].axhline(1.5, color='#c792ea', ls='--')
ax[1].text(10, 2.05, 'radiation era: 2 spin zeros per temperature zero', color='#7fdc8a'); ax[1].text(-5, 1.55, 'matter era: 1.5', color='#c792ea'); ax[1].text(-10, 0.2, 'dark energy: decouples', color='#ff7b72')
ax[1].invert_xaxis(); ax[1].set_ylim(-0.2, 2.4); ax[1].set_xlabel('log10(T / GeV)', color='white'); ax[1].set_ylabel('zeros ratio', color='white'); ax[1].set_title('Does the doubling hold?', color='white')
plt.tight_layout(); plt.savefig('zeros_scaling.png', dpi=100, facecolor='black')
