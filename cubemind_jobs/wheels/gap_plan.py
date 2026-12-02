"""GAP_PLAN.md: every gap of the UFE with its live status (read off the lead's board through SYSTEM_MAP) and what was done or is needed.
python gap_plan.py -> GAP_PLAN.md (regenerate any time; nothing here is hand-copied except the WORK notes, each citing its C-test)"""
import os, json, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = {   # what this pass (2026-12-01, plan 16) did per gap; every line cites the locked test or the evidence
 'G21': 'C323: eps_up + eps_down from ONE quiver flat-direction coupling kappa = 0.088 (quartic up, quintic down; post-hoc, board unchanged; 27 -> 26 knobs). Earlier: C295 lepton circulant (2 knobs -> postulate), C299 Cabibbo texture zero (1 knob retired), C290 ladder MISS, C297 b-tau OUT, C298 TM2 REJECT. Left: eps/q up and down, ckm13/23/d, pmns, btau, nuCP',
 'G32': 'see G21; the cubic dP3 superpotential leaves (0, M, M): the hierarchy needs the quartic loops (G48) - not computable without the dP3 operator coefficients',
 'G48': 'C290: the quark hierarchy is not a Vol power (MISS); the quartic coefficients Phi/Lambda remain the missing geometry input',
 'G49': 'C295: charged-lepton masses on the Z3 circulant (postulate); C298: the same Z3 cannot fix theta12 (TM2 3.1 sigma)',
 'G35': 'C294: fast cached check dchi2 3.19 (IN, U76); locked slow run 8.57 (EDGE) had a stuck optimiser; corrected rerun (D3) decides',
 'G37': 'C296 done: 3200 samples, acceptance 0.28, tau ~ 20 (indicative); g_s 0.1200 +- 0.0007, W0 10.0 +0.7/-1.0, Sigma m_nu 0.055-0.062 eV; rerun on the C306 record running',
 'G47': 'the presentable write-up (Docs artifact), generated from the sieve outputs',
 'G50': 'C146 already counts the mirror wall\'s own charge (room 136 - 2 x 24 = 88)', 'G51': 'exact copy of an anomaly-free quiver + its own D7 stack (by construction)',
 'G52': 'necessary conditions now all met on the resolved host (C309 D1): D3 charge integral (N_O3/4 + chi(O7)/4 = 1 + 23 = 24 local SO(8); Whitney room 136), O7 spin (no Freed-Witten half-flux), even multiplicities (identical copies); the full probe-brane parity test needs the explicit D7 placement per divisor (sieve.toric now gives every intersection number: next build)', 'G60': 'C309 D1/C310: N_O3 = 4 from the toric resolution (clean flip, phase-stable, Lefschetz window); O3 light IN; old 72 was |chi(X)|, not chi(Fix) (96)',
 'G19': 'waiting on data (next K_L -> mu e search)', 'G25': 'closed by scale argument: M_PS/H_inf = 1.9e3, so no natural c_H can restore PS during inflation',
 'G45': 'the cosmological constant: no derivation exists anywhere; declared input', 'G23': 'lithium-7: declared nuisance (no standard-physics solution)',
 'G58': 'lithium-7: declared nuisance', 'G30': 'the thread computed on its own lands at w0 ~ -0.55, wa ~ -1.26 (C131); data want -0.79/-0.79: calculated, not yet matched (knobs hold)',
 'G62': 'see G30', 'G22': 'S8 knob is a data-tension knob, not a missing derivation: the dark wall recombines at T ~ 0.84 MeV, so its acoustic cut sits at k ~ 170/Mpc, far below S8 scales (no dark-atom code can move S8); the knob (2.7 %) splits DES Y6 (0.789) and Planck (0.832); KiDS-Legacy (0.815, 2503.19441) sits between. Closes when the surveys agree', 'G41': 'PMNS knobs: see G21/C298',
 'G13': 'C375-C379 (Dec 1-2): no controlled integer flux vacuum at tadpole <= 88 on the 43-modulus mirror (69 census endpoints runaway; bands to 3000 none; PFV full rank needs ~700; no-anchor probe none at g_s 0.05-0.5) - matches the literature tadpole problem at h21 ~ 50 (2207.13721: min N_flux ~ 1400). Routes in R2_FLUX_PLAN.md: symmetric point of THIS host (invertible polynomial), orientifold with h21_+ > 0, host with small h21, JAX speed-up', 'G26': 'see G13', 'G31': 'tau_Y knob: loop stabilisation of the spare Kahler moduli (open)',
 'G33': 'see G31', 'G27': 'dark wall from one number r (C151); C305: a closed symmetric loop (action + regularised all-mode sum + Z3) returns r = 1, so the seed is external; C306: seed = 3/Vol keeps every light (post-hoc rail dark_seed_3vol; record switch waits on the C296 posterior); mgD still fit-held', 'G39': 'dark-wall small scales IN; held by dark_mismatch (C306 rail pending) and mgD',
 'G54': 'moduli lights IN; held by zD and zGM', 'G57': 'C301: knob retired - the model forbids a dark branch (C176); bottle and J-PARC beam IN, NIST proton-counting beam EDGE (-2.6 sigma)', 'G61': 'hidden condensate: hid knob (container)', 'G28': 'all registry lenses on the board',
}
ROOTS = {   # C316/C317 (Danny 13:46): the held gaps are labels of about 8 root problems; closing a root closes all its labels
 'R1 flavour (dP3 four-arrow couplings)': ['G09', 'G10', 'G21', 'G28', 'G32', 'G41', 'G48', 'G49'],
 'R2 the flux number W0 (flux-vacuum search)': ['G13', 'G26'],
 'R3 hypercharge cycle size (loop stabilisation)': ['G31', 'G33'],
 'R4 dark energy evolution + volume-field decay (layer L2/L7)': ['G16', 'G30', 'G54', 'G62'],
 'R5 dark photon and hidden condensate': ['G39', 'G61'],
 'R6 the cosmological constant (no derivation exists)': ['G45'],
 'R7 data tensions (surveys disagree)': ['G22', 'G23', 'G58', 'G57'],
 'R8 waiting on data / exact brane placement': ['G19', 'G52']}
def build():
    M = json.load(open(os.path.join(HERE, 'cloud_runs', 'SYSTEM_MAP.json'))); G = M['gaps']
    c = collections.Counter(g['status'] for g in G.values())
    L = [f'# GAP PLAN: every gap of the UFE, live status (generated {time.strftime("%Y-%m-%d %H:%M")} from SYSTEM_MAP)', '',
         'Statuses are read off the lead (quiver_onehost_lbu) by sieve.graph:',
         '- done: closed in writing;',
         '- done (board): every scored light IN, with no live knob holding it;',
         '- held by knobs: IN only through a fitted knob;',
         '- open: no scored light, or a light not IN.',
         '', f'Counts: {dict(c)}', '',
         '| Gap | What | Status | Lights (lead) | Held by | Work this pass / what is needed |', '|---|---|---|---|---|---|']
    order = {'open': 0, 'held by knobs': 1, 'done (board)': 2, 'done': 3}
    for k, g in sorted(G.items(), key=lambda kv: (order.get(kv[1]['status'], 9), kv[0])):
        ls = ', '.join(f'{a.split(":")[1]}={b}' for a, b in g.get('light_states', {}).items() if b) or '-'
        L.append(f"| {k} | {g['what']} | {g['status']} | {ls} | {', '.join(x.replace('knob_', '') for x in g.get('held_by', [])) or '-'} | {WORK.get(k, g.get('action', ''))[:300]} |")
    L += ['', '## Root problems (the open and held gaps tied together)', '', '| Root | Gaps | Status now |', '|---|---|---|']
    for r, gs in ROOTS.items(): L.append(f"| {r} | {', '.join(gs)} | {', '.join(sorted({G[g]['status'] for g in gs if g in G}))} |")
    open(os.path.join(HERE, 'GAP_PLAN.md'), 'w').write('\n'.join(L) + '\n'); return c
if __name__ == '__main__': print(build())
