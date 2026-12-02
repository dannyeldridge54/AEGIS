"""UFE sectors (2026-12-01): every light belongs to exactly one physics sector, centre outward (FISHER_PLAN section 4, plus S15 found by the inventory).
Rules are light-name prefixes, first match wins; inventory.py fails its null check if any light is unmapped."""
SECTORS = {
    'S0': 'host geometry and construction (CY host, quiver, branes, tadpoles, O-planes)',
    'S1': 'string centre (W0, g_s, volume, LVS closure)',
    'S2': 'scales (M_s, M_X, m32, M_KK)',
    'S3': 'gauge sector (couplings, running, unification, PS breaking and its defects, QCD)',
    'S4': 'inflation',
    'S5': 'reheating and moduli (decays, dark radiation, portals)',
    'S6': 'BBN',
    'S7': 'matter asymmetry',
    'S8': 'flavour (quark and charged-lepton masses, mixing, FCNC)',
    'S9': 'neutrinos',
    'S10': 'Higgs, EWSB and SUSY spectrum',
    'S11': 'dark matter and the dark sector',
    'S12': 'dark energy',
    'S13': 'late universe and gravity (structure, lensing, clocks, drifts, GW backgrounds, sky backgrounds)',
    'S14': 'rare processes and precision (EDMs, g-2, LFV, n lifetime, n-nbar, proton decay)',
    'S15': 'everyday matter (nucleons, atoms, molecules) - not in the plan sheet before the inventory',
}
RULES = [
    ('U4:alpha_s', 'S3'), ('U4:dNeff', 'S5'), ('U4:alpha_drift', 'S13'), ('U4:sum_mnu', 'S9'), ('U4:theta12', 'S9'), ('U4:delta_CP', 'S9'), ('U4:m_bb', 'S9'),
    ('U4:Yp', 'S6'), ('U4:DH', 'S6'), ('U4:', 'S4'),
    ('U30:', 'S0'), ('U31:dark_mixing', 'S11'), ('U31:thread_visible', 'S12'), ('U31:', 'S0'), ('U27:', 'S0'), ('U16:', 'S0'), ('U25:', 'S0'), ('U26:', 'S0'), ('U6:', 'S0'),
    ('U36:G3_room', 'S0'), ('U36:O3_poles', 'S0'), ('U36:W0_explicit', 'S1'), ('U36:birefringence', 'S12'), ('U36:cosmic_strings', 'S3'), ('U36:', 'S7'),
    ('U45:', 'S1'), ('U9w:', 'S1'), ('U35:', 'S1'),
    ('U53:', 'S3'), ('U56:alpha_MZ', 'S3'), ('U56:np', 'S15'), ('U28:', 'S3'), ('U32:GW_PS', 'S3'), ('U32:monopole_flux', 'S3'), ('U32:KL_mue', 'S14'), ('U32:', 'S13'),
    ('U40:nu_PSvev', 'S3'), ('U40:mono_r', 'S3'), ('U40:', 'S9'), ('U20:', 'S3'),
    ('U44:electroweak_M_PS', 'S3'), ('U44:PS_breaking', 'S3'), ('U44:inflation', 'S4'), ('U44:reheating', 'S5'), ('U44:moduli', 'S5'), ('U44:gravitino', 'S5'),
    ('U44:BBN', 'S6'), ('U44:dark_matter', 'S11'), ('U44:dark_energy', 'S12'),
    ('U37:', 'S4'), ('U39:', 'S4'), ('U29:', 'S4'), ('U65:', 'S4'),
    ('U60:', 'S5'), ('U64:', 'S5'), ('U24:', 'S5'), ('U52:moduli_BBN', 'S5'), ('U52:', 'S13'),
    ('U19:', 'S6'),
    ('U41:leptogenesis', 'S7'), ('U41:flavour_hierarchy', 'S8'), ('U41:nu_ordering', 'S9'), ('U41:axion_DM', 'S11'),
    ('U42:nu_', 'S9'), ('U42:PMNS', 'S9'), ('U42:', 'S8'), ('U55:knob_lepton', 'S8'), ('U55:', 'S8'), ('U34:yukawa', 'S8'), ('U34:light_generation', 'S8'), ('U34:neutrino', 'S9'), ('U34:', 'S11'),
    ('U67:', 'S8'),
    ('U54:0vbb', 'S9'), ('U74:', 'S9'),
    ('U12h:', 'S10'), ('U12t:', 'S10'), ('U13:', 'S10'), ('U13w0:', 'S10'), ('U13w:', 'S10'), ('U38:', 'S10'), ('U23:gluino', 'S10'), ('U23:proton', 'S14'), ('U54:LHC_wino', 'S10'),
    ('U66:', 'S10'), ('U75:', 'S10'), ('U76:', 'S13'), ('U77:', 'S13'),
    ('U33:', 'S11'), ('U48:lensing', 'S13'), ('U48:gravity_omega_m', 'S13'), ('U48:', 'S11'), ('U57:', 'S11'), ('U68:', 'S11'), ('U69:', 'S11'), ('U72:', 'S11'), ('U22:', 'S11'), ('U70:', 'S11'), ('U73:', 'S11'),
    ('U79:', 'S12'), ('U80:', 'S11'), ('U81:', 'S11'), ('U18:', 'S12'), ('U62:', 'S12'), ('U63:', 'S12'), ('U59:', 'S12'), ('U58:', 'S12'), ('U50:', 'S12'),
    ('U49:', 'S13'), ('U51:', 'S13'), ('U54:nHz_GW', 'S13'), ('U61:', 'S13'), ('U46:', 'S15'), ('U47:', 'S15'),
    ('U43:', 'S14'),
]
def sector_of(light):
    for p, s in RULES:
        if light.startswith(p): return s
    return None
