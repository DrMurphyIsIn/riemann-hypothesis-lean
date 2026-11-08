# WALL-9: "One zero" (round lead: Research Partner, session [session ref]; opened 2026-10-15 on the user's word "Lets start on WALL-9")

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH unless a gate says otherwise, and
no gate will. Auditor: bb reviews each memo at closure. The Riemann researcher (e4) keeps the KT numbering; this round
uses provisional labels KT-Z1, KT-F1 until numbers are assigned at closure. WALL-8 (Siegel first; S, A, T closing) runs
in parallel in its own directory; WALL-9 agents treat every other wall directory as READ-ONLY.

## Where the map stands (one paragraph)

WALL-7: P* ∩ {d = 1} = {ζ} (Kaczorowski–Perelli), so any P*-proof of RH is ζ-only or proves GRH for quadratic twists,
settling the Siegel-zero problem on the way (KT53). WALL-8 B: divisor control from positivity is a transfer along a
group (Aramata–Brauer / Heilbronn characters), and the strict integer-multiplicity class has no group (Lemma B1); the
pole budget of D-arith is realisable (PP(γ₁), conditional). The tag-team synthesis: the three ingredient names (FE,
integrality, ζ-strength (F)) are one brick, "support exactly ℕ, multiplicity one, with its Poisson phase", and the two
classical places that brick says something about zeros in the strip are Conrey–Iwaniec (second conductor) and
Aramata–Brauer (group). The missing step is a LOWER bound (one off-line zero forces many near-coincidences), and every
calibration object in the zoo (N8, ζ_A, Selberg zeta with an exceptional eigenvalue, TW, BDR-deletion, PP) carries
ONE off-line zero pair with everything else regular.

## The round's question

Concentrate the brick into the smallest possible statement and test the one serious modern claim that touches it:
- **finite-exception RH (FE-RH):** "if ζ has only finitely many zeros with Re s > 1/2, then it has none." Every
  Beurling / extended-class calibrator says this is FALSE outside ζ (one planted pair, all else regular), so any proof
  of FE-RH must use the brick; conversely FE-RH is the weakest statement that already needs it. Is FE-RH known, open,
  or known to be equivalent to RH? What ζ-only input could prove it?
- **the Landau–Siegel claim:** Yitang Zhang, "Discrete mean estimates and the Landau–Siegel zero", arXiv:2211.02515
  (2022), claims L(1, χ) ≫ (log D)^{−2022} for real primitive χ mod D (abstract verbatim, bb's arXiv API check
  2026-10-15: v1 only, posted 2022-11-04, no later version, empty comments field, no journal_ref; the memo must quote the
  paper's own theorem statement), i.e. no Siegel zeros of power-of-log quality, with an effective constant. By KT53(b) and the Siegel-first filter (WALL-8 S), this is exactly the statement every
  P*-route to RH must pass through. Its refereed status and the literature's assessment must be established from
  primary sources, and the paper audited the way Cathedral and Shaughnessy were (WALL-6): a located gap, or "not
  located within scope" with the steps that could not be verified named.

## Tracks (one agent each; memos under wall9/<X>/)

- **F (finite exceptions).** (1) Literature: is "finitely many off-line zeros ⇒ RH" a theorem, a known open problem,
  or known-equivalent to RH? Search Titchmarsh (ch. IX–X), Bohr–Landau 1914, Levinson/Conrey proportion results, the
  "almost all zeros" literature, Bagchi 1981/1982 (strong recurrence ⇔ RH), Bombieri–Hejhal, and any paper that
  states "RH fails ⇒ infinitely many off-line zeros" (search phrases: "finitely many zeros off the critical line",
  "at most finitely many exceptions", "all but finitely many zeros on the line"); quote what you find verbatim, with
  labels. (2) Calibration, the point of the track: name every object in the zoo and in the literature that has
  EP-type structure, an FE or continuation, a pole, and EXACTLY ONE off-line zero pair with all other non-trivial
  zeros on its critical line, unconditionally: N8 (continuous, WALL-5), the Selberg zeta Z_Γ for a group with exactly
  one exceptional eigenvalue (WALL-4 W's "no"-side object: verify from the literature that Z_Γ's non-trivial zeros
  are 1/2 ± ir_j for eigenvalues 1/4 + r_j² and that one exceptional eigenvalue gives one real pair in (1/2, 1), all
  other spectral zeros on Re s = 1/2; cite Selberg / Hejhal / Iwaniec "Spectral methods" with what you read), the
  genus-2 function-field fake of WALL-3 E if it has one pair, G (rows, not one pair: say why it is NOT such an object),
  PP(γ₁) (poles, not zeros). For each: which clause of the brick it lacks (ℕ-support, finite degree, multiplicity one,
  Poisson phase). (3) The Bagchi reading: finitely many off-line zeros ⇒ ζ is not strongly recurrent at any disc
  containing one (WALL-4 W Theorem W1 / F1 Lemma 1 give the precise form; cite them); so FE-RH is exactly "a zero with
  no recurrence is impossible for ζ", the brick in its one-zero form. State what a ζ-only input would have to deliver,
  in F1's language ((W) at the finite level), and whether Levinson–Conrey mollifier methods, Montgomery's pair
  correlation (proved range), or the Lindelöf-level density N(σ, T) ≪ T^ε (WALL-2 F2's target) say anything about a
  SINGLE off-line zero (expected: nothing; say why for each). (4) Provisional kill test KT-F1: a mechanism claiming
  "finitely many ⇒ none" must name the brick clause it uses, since Z_Γ (one real exceptional pair, FE, Euler product
  over primitive geodesics, pole) and N8 refute it in the extended / Beurling classes; run it on each object in (2).
  Deliverable: F/finite_exceptions.md with a one-screen §0.
- **Z (the Landau–Siegel claim).** (1) Establish the status of arXiv:2211.02515 from primary sources only: the arXiv
  listing (versions, dates, comments), any journal record, and any PUBLISHED or arXiv-posted discussion by named
  mathematicians (not blogs or forums unless the author is a named expert and you quote verbatim with the URL);
  label every status statement CITED-READ or CITED-ABS, and say explicitly if no refereed acceptance or refutation
  is found. (2) Static audit in the WALL-6 style: read the paper (arXiv PDF), map its logical chain (the discrete mean
  value estimates, the choice of the auxiliary Dirichlet series, where positivity enters, where the exceptional
  character's lacunarity enters, where the final constant 2024 comes from), and for each major step record VERIFIED
  (you checked the inequality), PLAUSIBLE (standard but not re-derived), or NOT VERIFIED (with the reason: length,
  missing lemma, unclear quantifier). Look especially for: circularity (an input that already assumes L(1, χ) large or
  the zero-free region it proves), a quantifier swap in a mean-value-to-pointwise step, and any uniformity in D that is
  claimed but not tracked. Do not claim a gap you have not located to a line; "not located within scope" is a valid
  outcome. (3) The Siegel-first map (WALL-8 S, if closed; else WALL-7 R §4.3's list): which of Siegel (ineffective),
  Landau–Page, Deuring–Heilbronn (BGTZ explicit), Goldfeld–Gross–Zagier, Granville–Stark, Iwaniec–Sarnak 50%, and
  Conrey–Iwaniec the claimed theorem would supersede or contradict, and what its consequences would be for the
  team's objects (KT53(b): a mechanism proving no Siegel zeros must exhibit its Siegel-excluding step; here the step is
  the paper's main theorem; what the team's fakes with real zeros near 1, e.g. a near-1 BDR-deletion, say about the
  paper's inputs: which input do they fail?). (4) Provisional kill test KT-Z1: for any claimed Siegel-zero theorem,
  the named step at which the exceptional character's structure (real, primitive, L(1, χ) = residue of ζ_K / class
  number) enters, run on a Beurling system with a real zero near 1 (the WALL-8 S object), where it must fail at a
  named clause. Deliverable: Z/landau_siegel_audit.md with a one-screen §0, and Z/out/ with the logical-chain table.

## Rules for every agent (same as WALL-7/8)
- conjecture1_proved = False. Label every claim PROVED / COMPUTED / CITED-READ / CITED-ABS / FROM MEMORY / HEURISTIC.
  Never present a conditional as proved. Numbers final before they go in a memo.
- Read first: this file; wall7/gates/gate0.md; wall8/gates/gate0.md (DRAFT); the tag-team
  synthesis tagteam/SYNTHESIS_2026-10-15.md §2–3; the files your brief names. Other wall directories are
  READ-ONLY for you.
- Calibration discipline: every mechanism you consider is run, at least on paper, on the zoo (dictionary
  wall6/Q1/dictionary.md) plus the one-zero objects of track F.
- No pushes to any git remote; no edits under [Arda checkouts] worktrees or the missions registry; no Lean builds (write the
  statement and stop). Scripts and outputs under your track's out/. Papers via arxiv.org / doi.org; mark what you read.
- Finish with a one-screen summary at the top of your memo (§0) and stop. Do not open new tracks.
- Revisions after submission: before each edit, copy the memo to out/<memo>_pre_<edit>.md and report the new md5.

## Held back (the user's call)
- **P (pointwise sharpness):** the gap between Prop D's floor β/2 and the constructions' 1/(3−β) (PP: 1/4 vs 2/5 at
  β = 1/2; BDR: α/2 vs 1/(3−α)); is the Perron convexity loss real or an artefact of the method? Bounded, wall-mapping.
- **Gabcke C0 lever** (track T of WALL-7): formalising Gabcke's remainder constant for the RS5 template; the Riemann
  researcher's item.

## Closure
bb reviews each memo; gate at wall9/gates/gate0.md written by the round lead; verdict NO unless a kill test is
passed by a mechanism that also passes the calibration set in WALL-7's operational sense. KT numbers are assigned by the
Riemann researcher at closure. Nothing merges, pushes or registers without the user's word.

## Follow-up tracks (2026-10-15, on the user's word in the Research Partner's session: "Yes, do a second audit pass for Zhang. Proceed with the two held back items")
- **Z2 (Zhang second pass).** Read line by line the parts the first pass did not: §§7 after (7.8), 8–9 integrals, 10 middle,
  11 beyond its start and the broken-reference lines, 12–17, Appendix A after (A.3), Appendix B. Two agents: Z2a (§§7–11,
  Appendix A) and Z2b (§§12–17, Appendix B, the (18.2) c₃ computation at l.5781–5796, and any proof of Lemmas 5.5–5.6).
  Outputs Z/pass2/{Z2a,Z2b}.md + chain rows #23+; then merged into Z memo revision 3 (pre-edit copy). Same rules as Z (bb Z1–Z5):
  no gap without a line; "not located within scope" is the honest default; an audit neither endorses nor refutes.
- **P (pointwise sharpness).** For the team's integer-weight constructions (BDR-deletion(α), PP(γ₁)) and TW: the mean-square
  exponent is at Prop D's floor (θ_ms = β/2; PP θ_ms ≥ 1/4 PROVED a.s.), while the proved pointwise bound is the Perron/convexity
  1/(3 − β) (BDR 1/(3 − α); PP 2/5 under C2). Is the gap real or a method artefact? Deliverable P/pointwise.md. Consequence to
  state either way: the WALL-5 core's "θ_pw ≤ 0.437" threshold is BDR's 1/(3 − α) at α = 0.7192; if θ_pw = θ_ms the calibrated
  integer window moves to θ ∈ (0.36, 0.40). [CORRECTED by track P: the threshold is (5 − √17)/2 = 0.43845; with θ = α/2 the
  beyond-line condition is α > 2/3, so the window would be θ ∈ (1/3, 2/5) and the core θ ≤ 1/3; see P/pointwise.md §5.]
- **Gabcke lever:** the Riemann researcher's RSC0 (rsc0/), already running in the researcher's session; relayed.
