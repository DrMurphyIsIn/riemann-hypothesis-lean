# SQ-2: building the pairing (round plan, v2.1, 2026-11-05; §3 after bb REVIEW_SQ2_KT fdd2aa2d T1–T3 and ac95ef38)

Lead's plan, at the user's request (2026-11-05) to build the target SQ-1 made precise. KT81 (KT-SQ1 v2.1) applies by reference; the SQ-2
items in §3 are IN FORCE: bb PASS (REVIEW_SQ2_KT 8417b88f) and the user's approval, 2026-11-05. A KT number is assigned only at
round closure. conjecture1_proved = False. Nothing here is progress on RH.

## 0. The target (CORE v18.2, SQ-1 sentence)

A pairing on classes D_n (n ∈ ℕ, or a monoid playing its role), at each level N:
- defined from the primes and the geometry, not read off R (KT1);
- of finite rank at level N, with rank → ∞ (Lemma W: R has infinite rank on every window);
- converging pointwise to −R (Weil's form; for ζ_K of an imaginary quadratic K, its Weil form R_K, which contains ζ's);
- with an archimedean part fixed by the geometry (K1);
- with the right sign: negative semidefinite on the primitive part at every level (then the limit gives R_K ≥ 0 on windows; RH by the global transfer, §3 T3).

## 1. Why λ-structures, and why CM (the design argument; to be tested, not assumed)

- Sign. On a GENUINE proper arithmetic variety of finite genus, the arithmetic Hodge index theorem gives the sign at every level
  (Faltings–Hriljac, Moriwaki, Yuan–Zhang; next1104/he Theorem T). So the sign is free if every level is genuine.
- Composition law. R is a function of n/m: the dilation monoid, Γ_m ∘ Γ_n = Γ_{mn}. Hecke operators compose as an algebra
  (Σ_d d T_{mn/d²}) and fail by a theorem (sq1/tower Lemma H/H′). The structure that composes like dilations is a family of
  COMMUTING FROBENIUS LIFTS ψ_p, one per prime: a Borger λ-structure (Borger 2011; Λ-rings and F₁).
- Candidates. Proper arithmetic varieties carrying λ-structures are rare: toric varieties (ζ-blind: M1 §30, twoleg) and abelian
  varieties with complex multiplication (canonical lifts; for E with CM by O_K and a split prime p = ππ̄, the endomorphism π lifts
  Frobenius at π). For K imaginary quadratic of class number one, End(E) = O_K, the degree is the norm, and
  Σ_{α ∈ O_K∖0} N(α)^{−s} = w·ζ_K(s), with ζ_K = ζ·L(χ_K).
- Archimedean part. On abelian varieties the canonical (Néron / cubical) metric fixes it: K1 met by construction, if it is used.
- Rank. NS(E × E) has rank 4 for CM E: bounded. Lemma W needs rank → ∞, so the build is a λ-TOWER (E^k, or isogeny/level covers
  compatible with the λ-structure).
- Sanity. If the construction worked for the Hecke L-functions of K it would prove GRH for them. Track cal locates exactly which
  step must fail, or why it doesn't.

## 2. Tracks (each reports once; RULES.md binds)

- **lam** (literature + theory): classify genuine proper arithmetic varieties with commuting Frobenius lifts for all (or almost all)
  p (Borger; Gurney on Λ-structures on abelian varieties; canonical lifts; Borger–Gurney), at source. For each class: what the
  graphs Γ_{ψ_m} intersect to, whether the Arakelov Gram obeys the dilation law (depends on m/n), and which L-function it sees.
  Decide whether ζ (or ζ_K) can appear and in which class.
- **cm** (the main build): on E × E (E CM by O_K, K = ℚ(i) or ℚ(√−3)), define D_α = Γ_α for α ∈ O_K and the arithmetic intersection
  pairing with Néron/cubical metrics (archimedean part forced). Compute the Gram exactly where possible (Faltings heights,
  Chowla–Selberg, torsion-point heights), check the dilation law, and state precisely what its limit, or its theta transform,
  is in terms of ζ_K's explicit formula. Hodge index on E × E gives the sign; compute both signs and the primitive part.
- **ltower** (rank growth): λ-compatible towers raising the NS rank (E^k with the diagonal O_K-action; isogeny covers [π^k]; level
  covers by torsion). Per level: rank, Hodge-index sign, and whether the normalised Gram converges pointwise to −R_K on windows.
  Use sq1/growth Theorem T′ for what rank growth is tolerated.
- **cal** (calibration and the GRH sanity locator): (a) state, per object, how DH, EP5, Weng's W and W_T enter or why the clause is
  undefined (K3); (b) take the construction as specified by cm/ltower and find the exact step that MUST fail if it would otherwise
  prove GRH for L(s, ψ) (finite rank? the convergence? the archimedean term? the λ-structure's primes of bad reduction?). A precise
  locator is a success even if nothing passes.

## 3. Kill test: KT81 by reference, plus SQ-2 items (IN FORCE 2026-11-05)

KT81 (KT-SQ1 v2.1, sq1/PLAN.md §3, 29e839d7) items 0–8 apply verbatim, with "R" read as R_K where the construction targets ζ_K.
Added:
- S1 (ζ-content). The target form must be ζ's or ζ_K's Weil form (K imaginary quadratic), not only a Hecke L-function's with
  non-trivial character; a construction seeing only L(s, ψ) is recorded as a calibration fact, not a pass.
- S2 (genuineness). The sign must come from an arithmetic Hodge index theorem on a GENUINE proper arithmetic variety at every level,
  cited at source with its hypotheses checked (no posited positivity).
- S3 (locator, bb T2). A falsifier cannot come from GRH-open L-functions (they are believed true; R_K ≥ 0 already includes GRH for
  L(χ_K)). Instead the memo names what in the construction is SPECIAL TO THE TRIVIAL CHARACTER (the poles, the hyperbolic plane ℍ)
  and where the trivial character's Weil form sits in the construction's pairing.
- S4 (the binding guard, bb T1). EP5 is the class-number-2 case of the CM design: for K = ℚ(√−5), Σ_{α ∈ ℤ[√−5]∖0} N(α)^{−s} is
  the Epstein zeta of the principal form m² + 5n² = the record's EP5, which has a certified off-line zero; and E with CM by ℤ[√−5]
  is genuine, so "undefined" is NOT available. On ℚ(√−5) a construction must FAIL at a named step on the EP5 target (End(E) /
  principal form only); with the CM isogeny-class sum it targets ζ_{ℚ(√−5)} (believed RH-true) and MAY pass. A PASS on End(E)
  alone, or not saying which of the two targets it computes, FAILS item 6 (bb Delta ac95ef38). Each track pre-registers its
  treatment of ℚ(√−5) before computing.
- T3 (conditions on R_K). The transfer of positivity must be GLOBAL (not window by window); K is fixed (no splitting of ζ_K into
  ζ·L(χ_K) inside the construction); K1 is checked against Γ_ℂ's archimedean kernel 2 Re ψ(1/2 + ir); and the memo names which form
  the construction converges to (the full idele-class form, or the norm-only restriction R_K).
- S2 (bb precision). The polarisation / auxiliary class Ĥ is fixed by the geometry, the Hodge-index theorem's hypotheses are checked
  at source, and a good-reduction model is fixed once.
Gate default: NO.

## 4. Resources

Theory-first; cm and ltower may compute (Arb, at most 4 workers each, PARI/GP for CM data). Budget about 30 CPU-h in total.
bb reviews §3 now and each memo when it lands.

## 5. Extension (2026-11-05, the user's decision to hold SQ-2 open): two tracks on GATE_SQ2's open items (gate cca31e4a, bb PASS 95e05ce8)

The kill test of §3 (IN FORCE) applies unchanged. Each track pre-registers before computing, including its S4 (ℚ(√−5)) treatment.
- **kun** (codim ≥ 2 Hodge index): ltower's codim-k graph towers have growing rank and failed only S2 (no arithmetic Hodge index
  in codim ≥ 2). For abelian schemes, arithmetic Lefschetz / Hodge-index results may exist (Künnemann; Moriwaki; Beauville–Fourier
  decomposition of arithmetic Chow groups). Read at source; if a theorem applies to the codim-k graph classes on E^{2k} (or the
  relevant products), state it with hypotheses checked; then compute the sign and the canonical-metric arithmetic Gram. The lead's
  prior (to be tested): the canonical Gram vanishes again by a Beauville-weight form of the [n]^* scaling argument.
- **metric** (non-λ-invariant, geometry-fixed metrics): classify natural metrics on the λ-varieties of lam's classification that are
  NOT λ-invariant (Fubini–Study on ℙ¹_ℤ; Arakelov/admissible metrics for other measures; metrics induced by other polarisations
  or models), say what fixes each without reference to R or zeros (K1), and compute the window Gram (Arb) for ζ / ζ_K, DH, EP5 and
  Weng's W, with the telp witness v as the first gate. W2's Fubini–Study rank-2 mirror is the record's baseline.
