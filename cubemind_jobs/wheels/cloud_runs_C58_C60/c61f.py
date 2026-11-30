"""C61f: Whitney sector for the top Pati-Salam models. W = 8 D0 - sum N (D + D') (visible + hidden); I_aW = int D_a W (F_a - F_W),
for F_W = 0 and for the minimal FW shift. Net SU(4) count over every sector (anomaly) and per-sector counts."""
exec(open('c60_common.py').read())
ps = json.load(open('C61_PatiSalam.json')); D0 = I[lab.index((1, -1))]; out = []
for x in ps[:8]:
    A, Bs, Cs = cop[tuple(x['U4'])], cop[tuple(x['U2L'])], cop[tuple(x['U2R'])]
    Fa, Fb, Fc = map(np.array, (x['Fa'], x['Fb'], x['Fc']))
    W = 8*D0 - 4*(I[A] + I[sig[A]]) - 2*(I[Bs] + I[sig[Bs]]) - 2*(I[Cs] + I[sig[Cs]])
    for Nh in (0, 4):
        Wv = W - Nh*(I[cop[(14, 2)]] + I[cop[(14, 3)]])
        IAW = float(np.einsum('ijk,i,j,k', Ke, I[A], Wv, Fa)); IBW = float(np.einsum('ijk,i,j,k', Ke, I[Bs], Wv, Fb)); ICW = float(np.einsum('ijk,i,j,k', Ke, I[Cs], Wv, Fc))
        net4 = 2*x['I_AB'] + 2*x['I_AC'] + IAW
        out.append(dict(U4=x['U4'], U2L=x['U2L'], U2R=x['U2R'], beta=x['beta'], N_hidden=Nh, I_AW=IAW, I_BW=IBW, I_CW=ICW, net_SU4=net4))
for o in out[:8]: print(o)
json.dump(out, open('C61_PS_whitney.json', 'w'), indent=1, default=float)
