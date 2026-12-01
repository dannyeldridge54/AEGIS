"""Particle containers and unfolding rails (C115, lock PREREG_C115_CONTAINERS_RAILS).
CONTAINERS  one per species, hung on the strings: each carries its measured properties (registry) and the field's prediction for each,
            classed null (field = SM value, shift computed and shown below the error), disc (field picks between data / predicts a deviation),
            inherited (SM/QCD value carried unchanged), open (no field prediction yet -> EDGE, never IN).
RAILS       the unfolding ladder in time: inflation -> reheating -> PS breaking -> EW -> QCD -> nu decoupling -> BBN (elements) -> equality ->
            recombination (light) -> dark-energy era, with ordering checks, relic decays before BBN, element yields and dark proportions.
Lenses U43 (containers) and U44 (rails) call contain() and rails() with the field strings.  python particles.py [candidate] prints the full map."""
import json, os, math, sys
HERE = os.path.dirname(os.path.abspath(__file__))
MP = 2.435e18; GEV_S = 6.582e-25
def REG(): return __import__('regcache').load()
def lt(p): return 0.0 if abs(p) <= 2 else (1.0 if abs(p) <= 3 else 2.0)
def ub(pred, bound):          # upper bound (90% CL ~ 1.64 sigma): pull = 1.64 pred/bound
    return 1.64*pred/bound
def contain(m32, Vol, seq_power, tanb, M_PS, f_a=0.0):
    R = REG(); M = max(m32*Vol**(-seq_power), 100.0); tb = tanb if tanb > 0 else 10.0; rows = []
    def add(species, prop, cls, pull, pred, data, note=''): rows.append(dict(species=species, prop=prop, cls=cls, pull=pull, light=lt(pull) if cls != 'open' else 1.0, pred=pred, data=data, note=note))
    # muon g-2: field shift vs (exp - SM)
    da = 1.3e-9*(100/M)**2*tb; dexp = R['a_mu_exp'][0] - R['a_mu_SM'][0]; s = math.hypot(R['a_mu_exp'][1], R['a_mu_SM'][1])
    add('muon', 'g-2', 'null', (dexp - da)/s, da, dexp, 'exp - SM(WP25) = %.1e +- %.1e' % (dexp, s))
    add('muon', 'mu->e gamma', 'null', ub(3e-5*tb**2*(100/M)**4, R['mu_e_gamma_90'][0]), 3e-5*tb**2*(100/M)**4, R['mu_e_gamma_90'][0])
    add('electron', 'EDM', 'null', ub(5e-27*(1e3/M)**2*tb/10, R['d_e_90'][0]), 5e-27*(1e3/M)**2*tb/10, R['d_e_90'][0])
    add('electron', 'mass, alpha', 'inherited', 0.0, None, R['alpha_inv'][0])
    dn = 1e-25*(1e3/M)**2
    add('neutron', 'EDM', 'null' if f_a > 0 else 'open', ub(dn, R['d_n_90'][0]) if f_a > 0 else 0.0, dn, R['d_n_90'][0], 'theta-bar relaxed by the axion' if f_a > 0 else 'no axion: strong CP not solved')
    # neutron lifetime: SM with no dark decay channel picks bottle vs beam
    tau = 4908.6/(R['Vud'][0]**2*(1 + 3*R['gA_lambda'][0]**2))
    st = tau*math.hypot(2*R['Vud'][1]/R['Vud'][0], 2*3*R['gA_lambda'][0]**2/(1 + 3*R['gA_lambda'][0]**2)*R['gA_lambda'][1]/R['gA_lambda'][0])
    add('neutron', 'lifetime (bottle)', 'disc', (tau - R['tau_n_bottle'][0])/math.hypot(st, R['tau_n_bottle'][1]), tau, R['tau_n_bottle'][0])
    _tb = tau/(1 - (globals().get('KNOB_N_DARK') or 0.0)); add('neutron', 'lifetime (beam)', 'disc', (_tb - R['tau_n_beam'][0])/math.hypot(st, R['tau_n_beam'][1]), _tb, R['tau_n_beam'][0], 'beam sees only n -> p (C162 knob: dark branch)')
    if 'tau_n_beam_jparc' in R: add('neutron', 'lifetime (beam JPARC)', 'disc', (_tb - R['tau_n_beam_jparc'][0])/math.hypot(st, R['tau_n_beam_jparc'][1]), _tb, R['tau_n_beam_jparc'][0], 'C301: electron-counting beam (J-PARC 2412.19519)')
    tnn = M_PS**5/0.25**6*GEV_S
    add('neutron', 'n-nbar', 'null', ub(R['nnbar_free_90'][0], tnn), tnn, R['nnbar_free_90'][0], 'lifetime: pull = bound/pred')
    add('neutron', 'm_n - m_p', 'inherited', 0.0, None, R['m_n_minus_m_p'][0])
    add('proton', 'charge radius', 'inherited', 0.0, None, R['r_p'][0])
    add('W boson', 'mass', 'inherited', 0.0, None, R['M_W'][0], 'heavy SUSY: oblique shift ~ (M_W/M)^2 negligible')
    return rows
def rails(M_s, H_INF, M_PS, T_rh, m32, Vol, f_a, theta_a, Om_axion):
    R = REG(); rows = []
    def add(epoch, check, cls, ok, val, note='', margin=None, pull=None): rows.append(dict(epoch=epoch, check=check, cls=cls, light=(0.0 if ok == 1 else 2.0 if ok == 0 else 1.0), val=val, note=note, margin=margin, pull=pull))   # sieve companions: margin > 0 = violated (log ratio), pull = signed pull
    add('inflation', 'H_inf < M_s (EFT)', 'disc', 1 if H_INF < M_s else 0, H_INF/M_s, margin=math.log(H_INF/M_s))
    add('reheating', 'T_rh > 5 MeV (BBN start)', 'disc', 1 if T_rh > 5e-3 else 0, T_rh, margin=math.log(5e-3/T_rh))
    add('PS breaking', 'T_rh < M_PS (not restored)', 'disc', 1 if T_rh < M_PS else 0, M_PS/T_rh, margin=math.log(T_rh/M_PS))
    mv = m32/math.sqrt(Vol); G = mv**3/(16*math.pi*MP**2); Td = 0.55*math.sqrt(G*MP)
    add('moduli', 'volume modulus decays before BBN', 'disc', 1 if Td > 5e-3 else 0, Td, 'm_vol ~ m32/sqrt(Vol)', margin=math.log(5e-3/Td))
    G32 = m32**3/(MP**2*4*math.pi); T32 = 0.55*math.sqrt(G32*MP)
    add('gravitino', 'decays before BBN', 'disc', 1 if T32 > 5e-3 else 0, T32, margin=math.log(5e-3/T32))
    add('electroweak', 'M_PS > 160 GeV', 'disc', 1 if M_PS > 160 else 0, M_PS, margin=math.log(160/M_PS))
    # elements
    _f = globals().get('KNOB_LI7', 0.0) or 1.0; pLi = (R['Li7_H_SBBN'][0]/_f - R['Li7_H'][0])/math.hypot(R['Li7_H_SBBN'][1]/_f, R['Li7_H'][1])
    add('BBN elements', 'Li7/H (SBBN, no late decays)', 'disc', 1 if abs(pLi) <= 2 else (-1 if abs(pLi) <= 3 else 0), pLi, 'lithium problem: field adds nothing after BBN', pull=pLi)
    # C143: the same lithium with stellar diffusion (separate container; the raw lens above stays as locked in C115)
    pLd = (math.log10(R['Li7_H_SBBN'][0]) - math.log10(R['Li7_H_diffusion'][0]))/math.hypot(R['Li7_H_diffusion'][1], R['Li7_H_SBBN'][1]/R['Li7_H_SBBN'][0]/math.log(10))
    add('BBN elements', 'Li7/H with stellar diffusion', 'disc', 1 if abs(pLd) <= 2 else (-1 if abs(pLd) <= 3 else 0), pLd, 'Korn 2006 depletion-corrected', pull=pLd)
    # light
    Trec = R['T_cmb'][0]*8.617e-5*(1 + R['z_star'][0])
    add('recombination', 'T_cmb (1+z*) ~ 0.26 eV', 'inherited', 1 if abs(Trec - 0.2595) < 0.01 else 0, Trec)
    # dark proportions
    rc = R['omega_c'][0]/R['omega_b'][0]
    pc = (Om_axion - R['omega_c'][0])/R['omega_c'][1] if Om_axion > 0 else None
    add('dark matter', 'Omega_c h2 from the field (axion)', 'disc' if pc is not None else 'open', (1 if abs(pc) <= 2 else -1 if abs(pc) <= 3 else 0) if pc is not None else -1, Om_axion, 'Omega_c/Omega_b data = %.2f; eta_B not derived -> ratio open' % rc, pull=pc)
    _ol = globals().get('KNOB_OL', 0.0)
    if _ol: _pl = (_ol - R['Omega_L'][0])/R['Omega_L'][1]; add('dark energy', 'Omega_Lambda', 'disc', 1 if abs(_pl) <= 2 else (-1 if abs(_pl) <= 3 else 0), _pl, 'C162 knob: vacuum energy the uplift/thread must give', pull=_pl)
    else: add('dark energy', 'Omega_Lambda', 'open', -1, R['Omega_L'][0], 'not derived (cosmological constant); w0-wa thread is U18')
    return rows
def atoms(thread_static):
    R = REG(); a = 1/R['alpha_inv'][0]; me_mp = R['me_over_mp'][0]; rows = []
    E = a*a*R['m_e_MeV'][0]*1e6/2/(1 + me_mp); pE = (E - R['E_H_ion'][0])/R['E_H_ion'][0]/1e-4
    nu = 8/3*R['g_p'][0]*me_mp*a*a*R['cRinf_Hz'][0]*(1 + R['a_e'][0])*(1 + me_mp)**-3/1e6; pn = (nu - R['nu_21cm'][0])/R['nu_21cm'][0]/1e-3
    rows.append(dict(name='hydrogen ionization', cls='control', pred=E, data=R['E_H_ion'][0], pull=pE))
    rows.append(dict(name='21 cm line', cls='control', pred=nu, data=R['nu_21cm'][0], pull=pn))
    st = thread_static >= 0.5
    rows.append(dict(name='alpha drift (quasars)', cls='null' if st else 'open', pred=0.0, data=R['dalpha_quasar'][0], pull=(0 - R['dalpha_quasar'][0])/R['dalpha_quasar'][1] if st else 0.0))
    rows.append(dict(name='m_p/m_e drift (methanol)', cls='null' if st else 'open', pred=0.0, data=R['dmu_methanol'][0], pull=(0 - R['dmu_methanol'][0])/R['dmu_methanol'][1] if st else 0.0))
    for r in rows: r['light'] = lt(r['pull']) if r['cls'] != 'open' else 1.0
    return rows
UNFOLD = [('z ~ 1090', 'recombination: hydrogen atoms form, light decouples (CMB)'), ('z ~ 100-20', 'first molecules: H2 and HD cool the gas'),
          ('z ~ 20-10', 'first stars: carbon via the Hoyle state, oxygen'), ('z ~ 10-6', 'first supernovae seed C, O, Si, Fe; water forms in molecular clouds'),
          ('z < 6', 'dust grains and ices (crystal lattices) in clouds and disks'), ('late', 'white-dwarf cores: a plasma freezes into a crystal (Coulomb coupling > ~175; seen by Gaia)')]
def ladder():
    import statistics as S
    R = REG(); lg = lambda x: math.log10(x)
    def lat(vals):
        st = [lg(a) - lg(b) for a, b in zip(vals, vals[1:])]; m = S.mean(st); rms = math.sqrt(S.mean([(x - m)**2 for x in st])); return st, m, rms
    E = [R['He4_BperA_MeV'][0]*1e6, R['E_H_ion'][0], R['H2_D0_eV'][0], R['ice_sub_eV'][0]]
    Lr = [R['ice_a_A'][0], R['OH_bond_A'][0], R['H2_bond_A'][0], R['a0_A'][0], R['He4_radius_fm'][0]*1e-5]
    H = [R['H2_Te_B_eV'][0], R['H2_omega_e_eV'][0], R['H2_2Be_eV'][0]]
    k = math.sqrt(R['me_over_mp'][0]*2); out = {}
    for name, v in (('chain_energy', E), ('chain_length', Lr), ('H2_BO', H)):
        st, m, rms = lat(v); out[name] = dict(steps=[round(x, 2) for x in st], mean=m, rms=rms, light=0.0 if rms <= 0.3 else (1.0 if rms <= 0.6 else 2.0))
    out['H2_BO']['predicted_step'] = -lg(k); out['H2_BO']['step_light'] = 0.0 if abs(out['H2_BO']['mean'] + lg(k)) <= 0.3 else 2.0
    return out
def board_u47(thread_static):
    o = ladder(); k = math.sqrt(REG()['me_over_mp'][0]*2)
    return dict(light_chain_energy_lattice=o['chain_energy']['light'], light_chain_length_lattice=o['chain_length']['light'],
                light_H2_BO_lattice=o['H2_BO']['light'], light_H2_BO_step=o['H2_BO']['step_light'],
                margin_chain_energy_lattice=math.log(o['chain_energy']['rms']/0.3), margin_chain_length_lattice=math.log(o['chain_length']['rms']/0.3),
                margin_H2_BO_lattice=math.log(o['H2_BO']['rms']/0.3), margin_H2_BO_step=math.log(max(abs(o['H2_BO']['mean'] + math.log10(k)), 1e-300)/0.3))   # sieve companions (C281 margins)
def board_u46(thread_static):
    out = {}
    for r in atoms(thread_static):
        k = r['name'].split(' (')[0].replace(' ', '_').replace('/', '_'); out['light_' + k] = r['light']
        if r['cls'] != 'open': out['pull_' + k] = r['pull']   # sieve companion
    return out
def board_u43(m32, Vol, seq_power, tanb_in, M_PS, M_s_in, knob_n_dark=0.0):
    global KNOB_N_DARK; KNOB_N_DARK = knob_n_dark   # C162 knob
    rows = contain(m32, Vol, seq_power, tanb_in, M_PS, f_a=M_s_in)
    out = {}
    for r in rows:
        if r['cls'] == 'inherited': continue      # carried, not tested: listed in the container, no light
        k = 'light_' + (r['species'] + '_' + r['prop']).replace(' ', '_').replace('-', '_').replace('>', '').replace(',', '').replace('(', '').replace(')', '')
        out[k] = r['light']
        if r['cls'] != 'open': out['pull_' + k[6:]] = r['pull']   # sieve companion (the signed pull behind the light)
    return out
def board_u44(M_s_in, H_INF, M_PS, T_rh, m32, Vol, theta_a, knob_Li7=0.0, knob_OmegaL=0.0):
    global KNOB_LI7, KNOB_OL; KNOB_LI7, KNOB_OL = knob_Li7, knob_OmegaL   # C162 knobs
    fa = M_s_in; th = theta_a; Om = 0.12*th**2*(fa/1e12)**(7/6) if th > 0 else 0.12   # theta_a = 0 means tuned to 0.12 (U41 carries the tuning/isocurvature cost)
    rows = rails(M_s_in, H_INF, M_PS, T_rh, m32, Vol, fa, th, Om); out = {}
    for r in rows:
        if r['cls'] == 'inherited': continue
        k = (r['epoch'] + '_' + r['check'].split(' (')[0]).replace(' ', '_').replace('<', 'lt').replace('>', 'gt').replace('/', '').replace('~', '').replace('.', '')[:40]; out['light_' + k] = r['light']
        if r.get('pull') is not None: out['pull_' + k] = r['pull']   # sieve companions
        elif r.get('margin') is not None: out['margin_' + k] = r['margin']
    return out
if __name__ == '__main__':
    sys.path.insert(0, HERE); import field as FD
    cand = sys.argv[1] if len(sys.argv) > 1 else 'quiver_field'; g, d, der, src, where, F = FD.wire(cand)
    N = {0.0: 'IN', 1.0: 'EDGE', 2.0: 'OUT'}
    print(f'CONTAINERS on {cand} (soft scale M = {d["m32"]*d["Vol"]**(-d["seq_power"]):.3g} GeV)')
    for r in contain(d['m32'], d['Vol'], d['seq_power'], d.get('tanb_in', 10), d['M_PS'], d.get('M_s_in', 0)):
        print(f"  {r['species']:9s} {r['prop']:20s} {r['cls']:9s} {N[r['light']]:4s} pull {r['pull']:+.2g}  pred {r['pred'] if r['pred'] is None else f'{r[chr(112)+chr(114)+chr(101)+chr(100)]:.3g}'}  data {r['data']:.4g} {r['note']}")
    fa = d.get('M_s_in', 0); th = d.get('theta_a', 0)
    print('ATOMS AND LIGHT')
    for r in atoms(d.get('thread_static', 1.0)): print(f"  {r['name']:26s} {r['cls']:8s} {N[r['light']]:4s} pull {r['pull']:+.2g}  pred {r['pred']:.10g}  data {r['data']:.10g}")
    print('ELEMENT / LIGHT UNFOLDING (inherited astrophysics, order only)'); [print(f'  {z:12s} {t}') for z, t in UNFOLD]
    print('RAILS (unfolding ladder)')
    for r in rails(d.get('M_s_in', __import__('scales').MS(d['Vol'], d.get('gs_m', 0.38))), der['H_INF'], d['M_PS'], d['T_rh'], d['m32'], d['Vol'], fa, th, 0.12*th**2*(fa/1e12)**(7/6) if th > 0 else 0.12):
        print(f"  {r['epoch']:14s} {r['check']:36s} {r['cls']:9s} {N[r['light']]:4s} {r['val']:.3g} {r['note']}")
