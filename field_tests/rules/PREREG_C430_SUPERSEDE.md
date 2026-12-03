# PREREG C430 SUPERSEDE - model-mismatched units replaced, not hidden (written 3 Dec 2026 13:20 before the board run)
The lead is the SM quiver at dP3 with a PARTIAL dark copy. Two board units assume other models:
- U40 (nu_PSvev, nu_inverse, nu_osc_scale): Pati-Salam inverse seesaw (m_D ~ m_t). Replaced for the lead by U84 = agent N u40_sm (/tmp/claude-0/agentN/u40_sm.py copied verbatim as u40sm.py),
  default mech 'weinberg_cc' (Conlon-Cremades hep-ph/0611144, the only formula-driven route): expected m3 ~5e-4 eV -> U84:nu_osc_scale OUT (kept OUT).
- U57 (plasma etc.): full mirror dark copy. Replaced for the lead by U83 (partial copy, agent K).
Action: the lead's 'na' list gets U40:nu_osc_scale, U40:nu_inverse, U40:nu_PSvev and the U57 lights; U83 and U84 carry the lead's verdicts. Other candidates keep U40/U57.
Pass: the count of OUT may drop or rise; every superseded light has a replacement light on the board. Recorded either way.
Note: agent briefs quoted M_s ~3e15 GeV; the board's M_s_in is 1.7e16 (convention). Units read the board value.
