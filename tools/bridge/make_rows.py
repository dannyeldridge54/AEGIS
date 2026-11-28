"""Row registry for the Bridge Engine (D2300). Labels are short copies from D2289, D2291, D2293, D2295, D2296, D2299.
bin: S span, B support, K breaker, X parked.  status: have / partial / candidate / open / fail / conditional / fit / none / parked."""
import json, os
R = """1|One action / host fold|B|open|
2|Compactification: explicit fold with 3 families|B|open|
3|alpha_s -4.2 sigma (threshold Btilde)|S|candidate|K2
4|wino vs alpha_s lever|S|conditional|K2
5|CP phase source (gCP + tau_q)|S|open|
6|rho vs i: both held by Zhinu|S|partial|K7
7|32 vs 8 dilaton mass ratio|B|open|
8|Quark sector dial (conflicts with row 94)|S|open|
9|Higgs mu / electroweak scale|S|open|
10|Unchecked maths (perturbations, LaSalle, resonance, ADM)|B|open|
11|dS tension / TCC|B|candidate|
12|Hubble tension|X|parked|
13|Initial singularity|X|parked|
14|EFT positivity|B|open|
15|Decoherence map complete positivity|X|parked|
16|Scalar trajectory through BBN|S|candidate|
17|Layered-scalar link (q from the fold)|B|candidate|K5
18|Which modulus is tau|B|candidate|K3
19|Heterotic scale mismatch (void if IIB host)|B|conditional|
20|SUSY-breaking mediation|B|open|
21|Hypercharge normalisation k_Y|B|open|
22|Gauge group and three families|S|partial|
23|Three gauge couplings at M_Z|S|partial|K1
24|Charged-lepton masses, Koide 2/3|S|partial|
25|Six quark masses|S|fit|
26|CKM angles and phase|S|none|
27|Neutrino splittings, angles, ordering|S|have|K1
28|Higgs mass, vev, top mass|S|none|
29|Charge quantisation, anomalies, proton stability|S|partial|K1
30|Strong-CP angle|S|candidate|
31|Baryon asymmetry|S|have|
32|Dark-matter abundance and identity|S|have|K1
33|Dark energy size and evolution|S|partial|
34|Inflation A_s, n_s, r, running|S|have|K1
35|Reheating to BBN, light elements|S|partial|
36|H0 tension|X|parked|
37|Neutrino-mass sum vs cosmology|S|have|
38|S8, A_L, curvature hints|X|parked|
39|Cosmic birefringence|S|have|
40|Gravitational-wave backgrounds|X|parked|
41|PBHs, magnetic fields, early galaxies|X|parked|
42|Flatness, horizon, monopoles|S|have|
43|Recover GR at tested scales|S|have|
44|Quantum gravity UV completion, BH information|X|parked|
45|Arrow of time, why 3+1|X|parked|
46|Cosmological-constant problem proper|X|parked|
47|Measurement problem|X|parked|
48|Swampland checks|B|partial|
49|Anomaly-free spectrum, tadpole, modular invariance|B|open|
50|Stabilise ALL moduli|B|partial|
51|Decouple vector-like exotics|B|open|
52|SUSY breaking: scale, flavour and CP safety|B|partial|
53|Radiative stability of fitted numbers|B|partial|
54|Uniqueness: why this fold; dials vs predictions|B|open|K8
55|Forward predictions scored on new data|S|open|
56|Independent replication|B|none|
57|Independent expert review|B|none|
58|Look-elsewhere accounting|B|partial|
59|Layered-scalar audit items mapped|B|open|K4
60|What our audits have not imagined|X|parked|
61|S-T seam: fields doing two jobs|B|open|
62|Kallosh-Linde: inflation lifts the volume (H/m32 = 2.2e7)|K|fit|
63|W0 origin|B|candidate|
64|D3 tadpole|K|conditional|
65|Mirage / gaugino masses|B|conditional|
66|alpha_s on the KL+GM branch; gluino 2.8-3.4 TeV|S|conditional|
67|T1 threshold seam +0.044 (= rows 3-4)|B|fit|K2
68|g_s > 1: no controlled expansion at rho|K|open|K6
69|mu-term|B|candidate|
70|Dark SU(12) cannot be the dark force|B|fail|
71|Dark-glueball safety|B|have|
72|Exotics|K|fail|
73|Hidden-sector signals we do not explain|X|parked|
74|eta_B from the construction|S|partial|
75|Collider predictions not in the forward lock|S|open|
76|Species-gradient principle is assumed|K|open|
77|Dimension D at horizon exit|S|have|
78|Tilt C needs chi > 0 and volume|B|partial|K6
79|One-loop signs|B|partial|
80|Heterotic lens indices by analogy|B|open|
81|Koide phase 2/9|S|open|
82|Koide pole vs running|S|open|
83|Modular S4 for TM1 is assumed|S|open|
84|Quark thread, CKM phase with theta-bar = 0|S|open|
85|Dark-energy thread start: 0.3% coincidence|S|open|
86|Data prefer w < -1; coupling not detected|S|open|
87|Dark/visible ratio; DM mass quoted 0.94 / 5.0 / 12.8 GeV|S|open|
88|Cold dark sector (P-brane), portal|S|candidate|
89|Dark photon in the dim strip|S|candidate|
90|Asymmetry from inflaton -> N|S|have|
91|Hypercharge fractional step, massless U(1)_Y|B|candidate|
92|F-theory treatment at rho|B|open|
93|BBN toolkit; lithium not solved by us|S|partial|
94|Quark sector has no modular home (one spurion)|S|fit|
95|Dark-energy thread: non-Kahler source only|S|open|
96|T_R boxed; non-thermal leptogenesis|S|open|
97|v/m_SUSY tuned (edge number)|S|fit|
98|Honest input list I1-I8|B|have|K8
99|Branching layer: typicality and Born-rule tests|X|candidate|
100|Split-stack caveat: alpha_s a test only for one stack|B|partial|"""
rows = []
for line in R.strip().split('\n'):
    i, label, b, st, chk = line.split('|')
    rows.append(dict(id=int(i), label=label, bin={'S': 'SPAN', 'B': 'SUPPORT', 'K': 'BREAKER', 'X': 'X'}[b], status=st, check=chk or None))
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rows.json'), 'w'), indent=0)
print(len(rows))
