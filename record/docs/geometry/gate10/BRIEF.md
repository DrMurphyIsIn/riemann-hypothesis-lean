# Gate 10 brief: can a correction at the archimedean end of the adele class space see the phases n^{−iγ}? (2026-10-13)

conjecture1_proved = False. Research, not a proof of RH. Be precise; do not overclaim.

## Background (read first, all under [Arda checkout] unless noted)
- ASSESSMENT_RH_2026-10-12.md §§ 13-14, especially the gate-9 synthesis ("every sign mechanism controls the Frobenius MODULUS √p,
  never the PHASE") and the foliated addendum: over Q a connected scaling flow cannot be absorbed by p-adic directions (Haar lemma),
  so A_Q/Q^× must have an ARCHIMEDEAN END (the stratum x_∞ = 0); the archimedean part of Connes's cutoff trace,
  2 log Λ f(0) − W_∞, is the end regularisation, with W_∞ = positive cone-point weight e^{u/2}/sinh u + the constant
  ψ(¼) − log π = −5.3721834, which carries the whole archimedean negative band (|t| < r₀ = 6.2898).
- e9's remark: that constant is a modulus-type quantity (a scaling exponent); no end term computed in characteristic one can see the
  Q^× phases n^{−iγ} (CC arXiv:2606.06604 Thm 5: char one sees only |z|; gate9/g9_charone.md).
- gate9/g9_foliated.md (addendum), gate9/g9_charone.md, gate3/g3_coupling.md (Connes cutoff trace checked to 2e−7 for finite S),
  gate3/g3_arch_polarization.md, gate5/g5_dladder_structures.md (Theorem Q; innerness), gate6/g6_transport.md (Lemma A, B).
- Riemann's LY-1 twist obstruction (ly1/gates/gate0.md, A/map.md, B/torus.md; read only): twist-invariant positivity is
  blind; ζ-specificity lives in the POSITION of the Kronecker line relative to the archimedean phase χ.
- e9's Lemma S steps 0-1 ([auditor's tree]/lemma_s/; read only): graphs Cartier only on a space non-compact along the flow with an
  end at the cone point Δ_B, or twisted; e^t = p per loop. Do NOT work on Lemma S itself.

## What "see the phases" must mean (answer each separately)
T1 DEPENDENCE: holding Γ_R and all archimedean data fixed, does the end correction change under the prime-phase twists
   z_p ↦ e^{iθ_p} z_p (equivalently Λ(n) ↦ Λ(n)χ(n) for completely multiplicative unimodular χ, or a Bohr-torus rotation)?
T2 ORIGIN: if it changes, does the dependence come from the end's own geometry (e.g. the product formula coupling x_∞ → 0 to the
   finite components inside A_Q/Q^×, or the Q^× action near the end), or is it the global explicit formula re-read (zero sum moved
   into the "end" by definition)? The latter is a restatement (Lemma B / collapse).
T3 SIGN: does the phase-dependent part come with a sign (a positivity statement not equivalent to RH by construction)?
T4 POSITIONS (added at e9's suggestion): in the function-field version, the end term must depend on WHERE the Frobenius eigenvalues
   lie, not only on how many there are (e9's positions filter, [auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md).
Davenport-Heilbronn control: does the end correction exist for DH, and does it distinguish ζ from DH?

## Output
A memo leading with a verdict on T1, T2, T3 (YES / NO / CONDITIONAL / OPEN with the precise obstruction), then evidence. Label every
claim PROVED, COMPUTED, CONJECTURED or SPECULATIVE. Verify citations against arXiv/Crossref listings or full text; mark what is from
memory. Pin BLAS threads to 1; the machine is loaded; no orphan processes. No Lean; no repository edits; do not modify [local path] auditor's tree
or the internal tree.
