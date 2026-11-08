# WALL-9 Gate 0 (round lead: Research Partner, session [session ref]), 2026-10-15. CLOSED: recorded by bb (gate 6aeef0f4; Z b3577c13, F 6c1bb5d4)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Round opened on the user's word
"Lets start on WALL-9, give me your best approaches" (typed in the Research Partner's session); plan
wall9/PLAN.md; bb's criteria [auditor's tree]/review_wall9/CHECKLIST.md (F1–F5, Z1–Z5); bb's gate review
[auditor's tree]/review_wall9/REVIEW_GATE.md (the previous gate, md5 cf2d5dfb, was NOT recorded; pre-edit copy
gates/out/gate0_pre_g9review.md). KT numbers are the Riemann researcher's; closure order Z then F (Z's version of record
was recorded first), so KT-Z1 → KT62, KT-F1 → KT63. WALL-8's "KT-S1" is KT60 in these memos' references.
CORE.md (version 2026-10-15.5, md5 25099a1c) is the core wording of record; this gate does not restate it.

- **Tracks.**
  - Z (Landau–Siegel audit) wall9/Z/landau_siegel_audit.md: revision 2 md5 b3577c133703e58cd2b2057e764d97e5 (lineage 145d070c →
    818370ee → b3577c133703e58cd2b2057e764d97e5; pre-edit copies in Z/out/); chain table Z/out/chain.md md5 8872f503… (23 rows, #0–#22); SOURCES.md
    md5 c701ce49…; bb PASS as an audit (REVIEW_Z.md); Z-N6 (bb, REVIEW_GATE.md) applied in revision 2; VERSION OF RECORD.
  - F (finite exceptions) wall9/F/finite_exceptions.md: revision 3 md5 6c1bb5d4e3c716ca04850ecc27ffb5b5 (lineage 5b547bcc → 23d4d8fe →
    587d978f → 6c1bb5d4e3c716ca04850ecc27ffb5b5; pre-edit copies in F/out/); SOURCES.md md5 913f04eb…; out/f_onepair.py/.json; bb PASS with F-N1..N6
    (REVIEW_F.md); F-N7 (bb, REVIEW_GATE.md) applied in revision 3; VERSION OF RECORD.
- **Hypothesis scope (inherited, binding).** As WALL-7/8: "under QRH(0.6)" binds ζ only; "passes the calibration set"
  is the operational rule; an empty set is never passed. An audit neither endorses nor refutes (bb Z5).

## Verdict: NO on both. Z: gap not located within scope; no refereed acceptance and no published refutation found. F: FE-RH is OPEN; it is false in the Beurling class at θ = 1/2 + ε (Révész Thm 8) and for every unconditional one-pair object; no one-zero object in the zoo has the brick's Poisson phase.

**The question.** Concentrate the brick into the smallest statement that already needs it (finite-exception RH), and
test the one serious modern claim on the necessary intermediate target of every P*-route (no Siegel zeros).

**What WALL-9 found.**

1. **Zhang's Landau–Siegel claim: no refereed acceptance and no published refutation found; its Siegel-excluding steps use
   two scales (D against p) and the full twist family, exactly WALL-7 W's "second conductor"; a gap was not located
   within scope** (Z; labels inline).
   - **Status and audit lines, quoted verbatim from Z §0 item 6 (bb Z5):** "Status line: arXiv v1 only (2022-11-04); no
     refereed acceptance, no published refutation, one primary expert statement (Tao, Nov 2022: correctness unconfirmed,
     issues in §§11–12), author says (Sept 2025) a paper is "nearly complete". Audit line: no gap located within scope;
     unverifiable core = (18.2) Re c3 < −6.9951 and the §§11–17 steps resting on non-existent references. Nothing here
     moves the wall; KT53(b) remains the test." (Gloss: the (18.2) step sits at l.5781–5796 of the text extraction.)
   - **Record.** arXiv:2211.02515 v1 only (4 Nov 2022), empty comments field, no journal_ref (CITED-READ; matches bb's API
     check). Theorem 1: L(1, χ) ≫ (log D)^{−2022}, effective; Theorem 2: the zero-free exponent −2024 (via L′ ≪ log² D,
     FROM MEMORY); both quoted verbatim. Index searches (CITED-ABS): OpenAlex, zbMATH Open (no reviewer) and Semantic
     Scholar list it as a preprint only; Crossref has no record of it (arXiv DOIs are DataCite). Named-expert statements,
     quoted with URLs (CITED-READ): Tao (blog comment, 14 Nov 2022): "the essential correctness of the manuscript is
     unconfirmed… misprints and technical issues… mostly centering around Sections 11 and 12"; Zhang, National Science
     Review (Sept 2025, published): "an important paper in progress on Landau–Siegel zeros, which is nearly complete";
     citing papers by named authors (Wong, QJM 2024; Wright; Li) call it "announced", "posits", "to be treated with caution".
   - **Static audit (23-row chain table, #0–#22).** The chain is Conrey–Iwaniec's "Siegel zero ⇒ rigid twisted zeros" run
     on the family of characters ψ mod p with p ~ exp((log D)^9): Lemma 3.1 VERIFIED; Lemma 4.4 error exponent VERIFIED,
     contour shifts PLAUSIBLE; the root-number Rouché (Lemmas 4.5–4.7 / Prop 2.2) VERIFIED; the reality of M and the
     positivity step C* ≥ 0 (Lemma 2.3) VERIFIED; then a discrete-mean contradiction (Props 2.4–2.6, about 80 pages: NOT
     VERIFIED, length). No circularity located; both mean-to-pointwise passages tracked (Chebyshev at Lemmas 3.4–3.6;
     Hölder with the exceptional count at (7.3)–(7.5), VERIFIED exponent by exponent; bb reproduced the −5.5 margin and notes
     the paper quotes the weakest count −739 for all three lemmas). Lemmas 5.5–5.6 (Deuring–Heilbronn under hypothesis (A))
     carry no proof or citation at their statements (l.1426–1446); none located in the parts read. The final contradiction
     rests on c₁ + c₂ + 2 Re c₃ < 0.001 with c₁, c₂ < 6.9955 and Re c₃ < −6.9951, a cancellation of relative size 6·10^{−5};
     c₁, c₂ recomputed from the paper's tabulated numbers (COMPUTED: 6.995450, 6.987102; bb by hand: 6.99544, 6.98709, c₁
     clearing by 5·10⁻⁵ and c₂ by 0.0084); the inputs to c₃ are never displayed ("Direct calculation shows"). Every item in
     Tao's misprint list is confirmed at a line (the "(14)" on page 109 and the missing reference before it at
     l.6381–6382, located by grep in Appendix B; bb's Z-N6), plus a few more: textual defects, not a located mathematical
     gap. Not read line by line: §§7 after (7.8), 8–9 integrals, 10 middle, 11 beyond its start and the broken-reference
     lines, 12–17, Appendix A after (A.3), Appendix B.
   - **Siegel-first map (KT53(b) list; PROVED as comparisons of statements).** Would supersede Siegel in effectivity and
     Goldfeld–Gross–Zagier in size (GGZ's class-number constant FROM MEMORY); incomparable with Granville–Stark
     (unconditional but exponent −2022 against −1 under abc); delivers the output type of Iwaniec–Sarnak (CITED-ABS) and
     Conrey–Iwaniec without their hypotheses, but CI's (log q)^{−90} is stronger, so CI Theorem 1.2 is NOT implied and its
     small-gap hypothesis stays open; Landau–Page untouched; Deuring–Heilbronn not voided but CONSUMED as an input (Lemmas
     5.5–5.6). Its Siegel-excluding steps use two scales (D against p) and the full twist family, exactly W's "second
     conductor", together with single-object ingredients (positivity from the FE and the reality of M; the Thm 1 ⇒ Thm 2
     conductor-growth step). Consistent with the wall map, not a crack in it.
   - **KT-Z1** (Z §4; → KT62). A claimed Siegel-zero theorem must declare its output against the KT53(b) list, name where
     the exceptional character's structure enters, and name its Siegel-excluding step(s); those steps (not the lacunarity
     step, which is generic by WALL-8's Lemma S1), run on BZ-real / BDR-deletion / INFL, must fail at a named clause. For
     Zhang's claim the Siegel-excluding steps are the twist family + large sieve, the FE of every twist (Lemma 4.4), the
     root-number Rouché (Lemmas 4.5–4.7) and the reality of M (Lemma 2.3), the Gauss-sum reciprocity (7.8), and the
     Thm 1 ⇒ Thm 2 step; run on paper, BZ-real FAILS at the family definition (no characters on a random real support),
     BDR-deletion FAILS at Lemma 4.4 (the relative factor has no FE and no continuation left of Re s = α), INFL FAILS at
     Thm 1 ⇒ Thm 2 (conductor-growth clause; hypothesis (A) false). Zhang's claim PASSES KT-Z1 as a candidate mechanism;
     PASS says nothing about its correctness; KT-Z1 kills no theorem.

2. **Finite-exception RH is OPEN; no source located states it; it is false in the Beurling class and for every
   unconditional one-pair object; and no one-zero object in the zoo has the brick's Poisson phase** (F; labels inline).
   - **Literature (F1).** No source located states "finitely many off-line zeros ⇒ RH" as a theorem, a named problem, or
     an RH-equivalent ("nothing found" is a statement about this search, not a theorem; search list in F/SOURCES.md;
     NOT OPENED: Titchmarsh, Steuding, Bagchi 1987, Hejhal, Iwaniec, Selberg 1956). Quoted, with per-item labels:
     Bohr–Landau (CITED-SECOND); Selberg/Levinson/Conrey/BCY proportions; Alpöge–Furman 2026 (two thirds; not audited,
     refereed status unknown) with their own §1.4 "insensitive to o(N) off-line zeros and hold for Davenport–Heilbronn and
     Epstein zeta functions"; Bagchi Thm A (via Nakamura–Pańkowski); Bombieri–Hejhal (CITED-SECOND); Gonek Thm 3.5 (RH is
     the hypothesis of the forward direction; the converse does not assume RH and gives finitely many zeros right of a
     moving curve, not none); Levinson–Montgomery (CITED-SECOND) / Speiser; "all but finitely many" theorems (Ki,
     CITED-ABS; Velásquez Castañón) where the exceptions stay; Hashimoto's finite real zeros for Z_Γ. **FE-RH is FALSE in
     the Beurling class at θ = 1/2 + ε:** Révész, arXiv:2202.01837v3 Theorem 8 (CITED-READ; = IMRN 2023 Theorem 7.4)
     realises any prescribed finite symmetric zero set in Re s > 1/2 exactly, with one simple pole (silent on Re s = 1/2
     itself; bb F-N3).
   - **One-pair table (F3/F4).** Unconditional strip-isolated-zero objects: N8 (ARB; COMPUTED here on a float grid,
     0.01 step, 32 boundary points, margin 3.76: E(T) ⊂ {τ ≤ 0.02} to T = 2000), ζ_A, the Révész Thm 8 / BZ / BZ-real
     systems, and the COCOMPACT genus-2 Selberg zeta Z_Γ with λ₁ < 1/4 (existence Buser 1977; exactly one simple small
     eigenvalue by Schmutz 1991 / Otal–Rosas λ₂ > 1/4; all CITED-SECOND via Ballmann–Matthiesen–Mondal, READ; zeros via
     Marklof Thm 5, READ; no scattering zeros since φ ≡ 1 for cocompact Γ (Momeni–Venkov, READ; Friedman–Jorgenson–Smajlović
     supply the cusped divisor); a ZERO, not a pole, at s = 1; entire of order 2). Conditional: BDR-deletion(α), one real
     zero at α, under QRH(1 − α/2) (ℕ-support + multiplicity one + pole, lacking only the FE). Non-examples with reasons:
     the FF fake (rows, κ = 1; COMPUTED meas E/T = 0.0267), G (rows + pole rows, Lemma G1), PP(γ₁) (divisor-side poles on
     the line, CONDITIONAL on C1–C2).
     **Reading (bb's F-N7, replacing the withdrawn "every pair" sentence):** No one-zero object has the brick's Poisson
     phase (the Γ_ℝ-type FE of finite degree with its χ-phase on ℤ). The only one-zero object with any FE is the cocompact
     Z_Γ, whose Selberg-type FE has no Poisson phase and which holds none of the other brick clauses. Every zoo object that
     does carry a Poisson phase (the FF fake, G; outside the table DH, EP5, Epstein) pays with ≍ T off-line zeros. Among
     ℕ-support, multiplicity one and the pole: {multiplicity one, pole} is held unconditionally (Révész Thm 8 / BZ /
     BZ-real); every pair with ℕ-support is held only by BDR-deletion, conditionally on QRH(1 − α/2), which holds all three
     of those.
   - **Bagchi reading (F2).** Prop F1-1 (as corrected by bb's F-N1): "no off-line zero of ζ is strip-isolated" ⇒ FE-RH
     (PROVED, trivial), the two coinciding when ζ has finitely many off-line zeros; the converse does not follow (with
     infinitely many off-line zeros FE-RH holds vacuously while one zero could still be isolated). Prop F1-2: (W₀) =
     unbounded recurrence at every hypothetical zero disc ⇒ no strip-isolated zero ⇒ FE-RH via WALL-4 W Theorem W1(b).
     (W₀) is strictly stronger than the count form (Prop W2: count ≠ recurrence); both imply FE-RH, and the count form
     coincides with FE-RH only when ζ has finitely many off-line zeros (F-N1). Per-disc vs all-discs quoted from CORE.md.
     (F5) Mollifiers count on-line zeros and move by O(1) under one off-line zero; one zero shifts Montgomery's F(α) by
     O(1/T) in the proved range 0 ≤ α ≤ 1 (Goldston Thm 1, READ); N(σ, T) ≪ T^ε is an upper bound that cannot separate 0
     from 1. Corollary of the Siegel-first filter: FE-RH for ζ_K would forbid an isolated Siegel zero (KT53(b) / KT60),
     the direction Deuring–Heilbronn points away from; FE-RH for quadratic ζ_K is OPEN (F §3.2).
   - **KT-F1** (F §4; → KT63): a mechanism claiming "finitely many off-line zeros ⇒ none" (or the stronger count /
     recurrence forms, which imply FE-RH; testing on them is legitimate) must name the brick clause it uses and fail at it
     on the unconditional one-pair set (N8, ζ_A, the Révész Thm 8 / BZ-real systems, cocompact Z_Γ); a pass on quadratic
     ζ_K is routed to KT53(b); six-step protocol, admissible and inadmissible failing data; kills no theorem.
   - **§5 (HEURISTIC).** A ζ-only input would have to deliver (W₀) from the Dirichlet-polynomial side with a collective
     return of the phases via Poisson on ℤ, which is false for continuous, random-discrete and geodesic Euler products;
     none is known (none in the literature).

## New kill tests (numbered by the Riemann researcher in closure order: Z then F)
- **KT62 = KT-Z1** (Z §4): a claimed Siegel-zero theorem declares its output against the KT53(b) list, names where the
  exceptional character's structure enters, and names its Siegel-excluding step(s); those steps (not the lacunarity
  step), run on BZ-real / BDR-deletion / INFL, must fail at a named clause; "L(1, χ) small ⇒ lacunary" is inadmissible as
  sole content; PASS says nothing about correctness; kills no theorem.
- **KT63 = KT-F1** (F §4): "finitely many ⇒ none" mechanisms (or the stronger count / recurrence forms) must name the
  brick clause used and fail at it on the unconditional one-pair set (N8, ζ_A, the Révész Thm 8 / BZ-real systems,
  cocompact Z_Γ); a pass on quadratic ζ_K goes to KT53(b); six-step protocol; kills no theorem.

## What this does NOT establish
- The audit neither endorses nor refutes Zhang's claim; "gap not located within scope" is an outcome about the audit's
  reach (the 80-page core is NOT VERIFIED for length), not a statement about the paper's truth.
- The c₃ inputs could not be recomputed (not displayed in the paper); the 6·10^{−5} relative cancellation is reported as
  the point where the proof's margin lives, not as an error.
- "No source located" and "none in the literature" are statements about the searches recorded in F/SOURCES.md and
  Z/SOURCES.md, not theorems.
- The cocompact Z_Γ sourcing is CITED-SECOND for existence and uniqueness of the small eigenvalue.
- Nothing here constrains any zero of ζ or of any L-function.

## Hand-offs
- To the Riemann researcher: KT-Z1 and KT-F1 for numbering, in closure order (KT62, KT63); the Zhang status paragraph as
  a dated record (Tao 2022; NSR 2025).
- To the user: whether the unread parts (§§7–17, Appendices A–B) warrant a second audit pass; not started without your
  word.

## Dated addendum (2026-10-16): follow-up tracks on the user's word ("Yes, do a second audit pass for Zhang. Proceed with the two held back items…", typed in the Research Partner's session, 2026-10-15)

This addendum adds records; it changes nothing above. Plan: wall9/PLAN.md "Follow-up tracks"; bb's criteria
[auditor's tree]/review_wall9/CHECKLIST_followups.md.

- **Z, second audit pass and merge (RECORDED by bb, REVIEW_Z2.md §8, md5 4cd0a825…).** Version of record of the Z track is
  now the merged memo wall9/Z/landau_siegel_audit.md revision 5, md5 243477fd170e7ba109dd0d63510aac66 (899 lines),
  and chain wall9/Z/out/chain.md revision 5, md5 aacfbdada9f41c1c4a86f393e9ad1fc7 (164 lines), superseding
  b3577c13 / 8872f503. Inputs of record: Z2a wall9/Z/pass2/Z2a.md (148442f8…) and Z2b Z2b.md (eed86a6e…).
  **Outcome label of record (bb, verbatim):** "GAP LOCATED at l.2744–2758 against l.2781 (c12). The written argument does
  not establish (8.24), and therefore does not establish (2.32). Which of the two lines is in error is not settled. This is
  not a refutation of Theorem 1." The printed defining integrals (8.21)–(8.22) give c12 = −0.4574716 − 0.2013834i, the table
  at l.2781 gives −0.45757 − 0.18179i; with the printed formulas c1 = 7.0501 > 6.9955 and, with κ4 read as ϰ2 (CONJECTURED;
  κ4 is undefined in the text), (2.32) fails for every ι (minimum 0.0249 > 0.001); with the tabulated value and the
  0.504 → 0.5 prefactor correction it holds (0.00068). Independently replicated by bb's agents from page images. (18.2) is a
  located ERROR at l.5795, repairable on its own. This supersedes the Z verdict line above ("gap not located within scope"),
  which described the first pass. Nothing goes to the author or is posted without the user's word.
  [Dated note 2026-10-17: the revision-5 pointer in this bullet is dated history. The current version of record of the Z
  track is the merged memo revision 6, md5 ba3aca9d21e9253b1b72c3996cd2f9af (976 lines), with chain revision 6, md5
  309ac64bbd53373cfc1d3a96ec23d183 (172 lines), RECORDED by bb in REVIEW_Z2.md §9 (file md5 e9770f9b…). The outcome label
  of record and the figures quoted above are unchanged in revision 6.]
- **Z-ARB certificate artefact (RECORDED by bb, REVIEW_ZARB.md §6, md5 288a0eb3…).** wall9/Z/pass2/arb/zarb.md
  revision 4, md5 633f2a42079f36435101026e7fb11027: Arb certificates of the above (c12 exclusion ≥ 0.0195936826; c1 ≥ 7.0501;
  the minimum over ι via exact-rational positive-definite boxes, with κ4 in (17.4) read as ϰ2 (CONJECTURED; κ4 is undefined
  in the text)). An audit artefact only: not in
  the missions registry or Arda's lean_libs. [Updated 2026-10-17 from "revision 3, record PENDING"; κ4 clause written in
  full 2026-10-17.]
- **P, pointwise sharpness (RECORDED by bb, REVIEW_P.md §8, md5 2bad52ce…).** wall9/P/pointwise.md revision 5,
  md5 162f68792b873c10f56e791bf110f242 (635 lines). Answer of record: UNDECIDED (no proof that θ_pw = θ_ms for BDR-deletion,
  PP or TW, and no Ω-result showing the Perron value is attained); nothing constrains a zero of ζ. Carried into CORE.md
  v2026-10-15.7 by the lead (current CORE.md version 2026-10-15.9): the threshold is (5 − √17)/2 ≈ 0.4385 (the earlier
  "0.437" was a mis-rounding), and the Mellin-side clause θ ≤ 1/3 is "PROVED (sketch) on BDR's standing inputs for
  θ ∈ (1/3, 3/5); θ > 1/2 by DMV (CITED-SECOND via BDV p. 1)" (CORE wording: CORE.md v2026-10-15.9, md5 fa659d08…, :84–85, in the
  v.7 history line's scope bracket, not the core statement; the same words stand in v2026-10-15.10, md5 4883caad…, :88–89).
  New kill test KT-P1 = KT64 (lead's numbering). [Clause wording updated 2026-10-17 to CORE's scope precision; CORE pin by
  version + md5 added 2026-10-17.]
- **Gabcke lever:** the Riemann researcher's RSC0, run in the researcher's session; not part of this gate.

conjecture1_proved = False.
