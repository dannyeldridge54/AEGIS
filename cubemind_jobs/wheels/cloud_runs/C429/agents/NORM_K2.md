# D3 / dP3 node gauge-coupling normalisation — verdict k = 1

**Result:** alpha_a^-1 = 4 pi/g_a^2 = 1/(6 g_s) for each node at the symmetric Z6 point of dP3. So c = 1/6. Summed over the nodes of a regular brane, the couplings give 1/g_s = Re S.

## 1. Flat-space D3 coupling (DBI)
S = -T_3 ∫ e^-phi sqrt(-det(g + 2 pi a' F)), T_3 = 1/((2pi)^3 a'^2).
sqrt(det(1+M)) = 1 + (1/4) M_{mn}M^{mn} + ..., which gives L = -(T_3 (2pi a')^2 / g_s) (1/4) Tr F_{mn}F^{mn}.
T_3 (2pi a')^2 = 1/(2pi).
- With Tr(T^aT^b) = (1/2) delta^ab, L = -(1/(4 g^2)) F^aF^a, where **1/g^2 = 1/(4 pi g_s)**. So **g_YM^2 = 4 pi g_s** and **alpha^-1 = 1/g_s**.
- With Tr(T^aT^b) = delta^ab (Polchinski's form, g_D3^2 = 2 pi g_s; recalled, not re-read), you would get alpha^-1 = 2/g_s. This is the only source of "k = 2". It is not the coupling that enters alpha = g^2/4pi for SM-normalised generators, where the fundamental has Tr = 1/2.

I checked this symbolically in sympy: 1/g^2 = 1/(4 pi g_s), alpha^-1 = 1/g_s, and 2/g_s if Tr = 1.

**A check independent of conventions:** MAGOO (hep-th/9905111), §3.1, **eq. (3.8)** gives tau = 4 pi i/g_YM^2 + theta/2pi = i/g_s + chi/2pi.
- The theta-period 2pi (integer instanton number, (1/8pi^2)∫Tr F∧F with Tr = 1/2) fixes the trace normalisation.
- SL(2,Z) acts on tau_YM and on tau_IIB = C0 + i e^-phi in the same way.

So 4 pi/g^2 = 1/g_s exactly. Note that MAGOO eq. (1.35) writes the brane term as -(1/4) e^-phi Tr F^2 with residue-one normalisation. That fixes a field normalisation, not the coupling.

## 2. Orbifold / quiver projection
Lawrence–Nekrasov–Vafa (hep-th/9803015), §2.1, gives **tau_i = n_i tau / |Gamma|** with sum_i n_i tau_i = tau. The ar5iv text shows no equation number. Here n_i = dim R_i. This is the Douglas–Moore result, which I did not re-read (arXiv is blocked here).
- For abelian Gamma: alpha_i^-1 = 1/(|Gamma| g_s), and the sum over nodes is 1/g_s.
- Moving off the orbifold point, through B-field or blow-up twisted moduli, shifts the individual node couplings but keeps sum_a n_a alpha_a^-1 = 1/g_s. In C^2/Z2, for example, 4pi/g_{1,2}^2 = b/g_s and (1-b)/g_s.

**dP3 (not an orbifold).** The fractional branes E_a obey sum_a n_a Z(E_a) = Z(D3), and Re f_a ∝ Z_a Re S at tree level.
- Toric dP3, phase I: 6 nodes, all with n_a = 1 (standard Feng–Hanany–He quiver, recalled).
- At the Z6-symmetric point all Z_a are equal to 1/6.
- So **alpha_a^-1 = 1/(6 g_s)** and the sum is 1/g_s.

## 3. Sugra / LVS conventions
- Standard 4d sugra: L = -(1/4) Re f F^aF^a, so g^-2 = Re f and alpha^-1 = 4 pi Re f. In that convention f_D3 = S/(4pi).
- Agent NC writes "alpha^-1 = Re f with f = S". This is the same physics with f rescaled by 4pi. The statement alpha^-1 = Re S = 1/g_s is correct, but the line "L = -(1/4) Re f F^2 *and* alpha^-1 = Re f" is not self-consistent as written. It should be relabelled, not changed numerically.
- D7: DBI gives alpha^-1 = Vol_s(Sigma)/(g_s l_s^4) with l_s = 2pi sqrt(a') (sympy check). That is alpha^-1 = tau_E, the Einstein-frame 4-cycle volume in l_s units. "tau_SM ~ 25" in LVS therefore means alpha^-1 = tau, not 4pi tau.
- Conlon–Quevedo hep-th/0605141 **eq. (2.2)** writes f_i = T_i/(2pi) with T = tau + i b. Read with g^-2 = Re f, this gives alpha^-1 = 2 tau. The factor of 2 sits in their unit for tau and does not affect S: tau_IIB = C0 + i/g_s has a fixed normalisation through SL(2,Z), with C0 having period 1.
- I could not reach the D3 gauge-kinetic formulas in 0810.5660 (truncated fetch).

## Verdict
**k = 1, c = 1/6.**
- Each node: alpha_a^-1 = 1/(6 g_s) (tree level, symmetric point).
- Regular-brane sum: sum_a alpha_a^-1 = 1/g_s = Re S.
- The k = 2 option (2/g_s) only arises from using Tr = 1 generators. It is not the alpha that is compared with SM alpha_2^-1 and alpha_3^-1.
