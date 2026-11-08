# WALL-8: "Siegel first" (lead for this round: Research Partner, session [session ref]; opened 2026-10-15 on the user's word "Start the new assault")

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH unless a gate says otherwise, and
no gate will. Auditor: bb (bb) reviews each memo at closure, as for WALL-1..7. The Riemann
researcher (e4) is informed and keeps the KT numbering; this round uses PROVISIONAL labels KT-S1, KT-A1, KT-B1 until
the lead assigns numbers at closure.

## Where WALL-7 left it (verbatim core, from wall7/gates/gate0.md, md5 0cdb333c)

Under QRH(0.6) for ζ only: mechanisms using integer multiplicities with pointwise (F) at θ ≤ 0.437 (in particular
θ = 0), or beyond Prop D's controlled-ratio class, or a Γ-FE not covered by KT30 / Theorem A; jointly, P*. P* ∩ {d = 1}
= {ζ} by Kaczorowski–Perelli, so the fakes method cannot reach P* in degree 1; in degree ≥ 2 only a Siegel zero of a
quadratic ζ_K could. Any proof of RH from P* is a proof about ζ alone (naming its d = 1 step) or a proof of GRH for
every quadratic ζ_K that settles the Siegel-zero problem on the way (KT53). The one realised "(W)-type lower bound ⇒
off-line exclusion" (Conrey–Iwaniec) needs two scales (q against T), excludes a zero of a different object, and runs
in the repulsion direction. The synthesis tagteam/SYNTHESIS_2026-10-15.md (§3.1 bb-confirmed: D-arith over
ℕ-support contains quasi-GRH for L(s, χ_D) via ζ_K at θ_K = 1/3) argued that the Siegel-zero problem is therefore the
necessary intermediate target of every P*-idea, and that the two classical places where the brick "support exactly ℕ,
multiplicity one, with its Poisson phase" is known to say something about zeros in the strip are Conrey–Iwaniec
(through a second conductor) and Aramata–Brauer (through a group).

## The round's question

Make "Siegel first" operational and test it on the team's own objects; and settle, or state exactly, the two
theorem-shaped questions the week produced that do not reduce to RH (finite-rank Theorem A; positivity control of a
relative divisor). Three tracks, one agent each, memos under wall8/<X>/.

- **S (Siegel first: the Conrey–Iwaniec chain on synthetic objects).** CI's proved half (Prop. 10.1, arXiv
  math/0111012; the exact statements, page references and the step-by-step chain are in wall7/W/coincidence.md
  §2 and §5(d), CITED-READ there) runs: real zero β₁ near 1 of L(s, χ) ⇒ L(1, χ) small ⇒ χ(p) = −1 for most p ≪ √q ⇒
  λ(n) of ζ_K lacunary ⇒ L(s, ψ) nearly constant ⇒ zeros near the root-number progression (FE, (7.26)) ⇒ few small
  gaps in a q-vs-T window (10.4). Run this chain, step by step, on the team's synthetic objects that have a REAL zero
  in (1/2, 1): BZ (Beurling fake with its off-line zero set exactly {ρ, ρ̄} at β = 0.85; wall2/H/harness.py `get("BZ")`,
  description in wall2/H/ and the WALL-2 gate) and a BDR-deletion with α close to 1 (wall5/D1/bdr_deletion_d1.py; its
  real zero at α under QRH(1 − α/2); α ∈ (0.7192, 0.8) is the proved window, but the chain's FIRST steps can be tested
  at any α, labelled). For each object and each step: does the step go through, fail, or is it undefined, and why (named
  clause: pole, positivity, FE, integrality, second conductor). Hypothesis to test (the round lead's, HEURISTIC): the
  lacunarity step is NOT where it fails; in a Beurling system a real zero at β₁ near 1 cancels the pole's mass and
  forces N_P(x) ≪ x^{1−δ} on a range x ≤ exp(c/(1−β₁)) (pole + positivity only), so "few integers" is generic, and the
  chain fails at the root-number step (no FE) or at the two-scale window (no second conductor). Second deliverable:
  the "Siegel first" protocol as a provisional kill test KT-S1: a P*-flavoured mechanism must state, before it is run on
  ζ, what it says about a real zero β₁ ∈ (1 − c/log|D|, 1) of L(s, χ_D); if nothing, it is dead for RH via P* by KT53(b);
  if something, it is checked against Siegel (ineffective), Landau–Page, Deuring–Heilbronn (BGTZ explicit), GGZ,
  Granville–Stark, Iwaniec–Sarnak (the KT53(b) list, R §4.3). Third, short: the classical Deuring–Heilbronn
  repulsion proof uses the non-negativity of ζ·L(χ₁)'s coefficients (a P* clause); state which P* clauses it uses and
  whether its Beurling analogue (real zero near 1 of ζ_P repels other zeros of ζ_P) is a theorem, with a proof sketch or
  a counterexample from the zoo. COMPUTED checks welcome (float), under S/out/. Deliverable: S/siegel_first.md.
- **A (finite-rank Theorem A).** Theorem A (WALL-5 D2, PROVED): a positive-degree Γ-FE is impossible for lattice
  frequencies (rank 1). Question Q-N5 (wall5/D2/archimedean.md §2.4, read it first, including N5-M and Proposition C):
  can a general Dirichlet series F(s) = Σ a_n λ_n^{−s} whose frequencies lie in a finitely generated multiplicative
  group of rank r ≥ 2 (model: support in {2^a 3^b}) satisfy a Γ-type FE of positive degree (axiom (iii) of the Selberg
  class, with (i)–(ii))? bb's proposed route: Bochner 1958 / Chandrasekharan–Narasimhan 1962 (FE ⇔ modular relation for
  general λ_n; Riesz-mean asymptotics whose error term is Ω of a positive power, by the FE's degree), against the
  (log X)^r count of frequencies up to X. Also: Estermann-type natural boundaries (why Φ need not continue, the catch in
  N5), KP VII's remark that integer frequencies are "fundamental in all proofs of nonexistence results", and whether
  Kaczorowski–Perelli's degree-theory methods (standard twist, (ii)-periodicity) have a general-λ_n version. Deliver
  one of: a PROOF (then Theorem A at finite rank), or the EXACT open point with the C–N route's missing step named, plus
  a COMPUTED negative control (e.g. least-squares search for a rank-2 truncated series satisfying a degree-1 FE on a
  grid of t, showing the residual does not vanish). Papers via arxiv.org / doi.org where reachable; mark what you read.
  Deliverable: A/finite_rank.md.
- **B (positivity control of a relative divisor: Aramata–Brauer and Heilbronn characters).** D-arith gap (a)
  (wall5/D1/position_twist.md §Q-C) is blocked by the pole budget: F_m = ζ_{P_m}/ζ may have poles at ζ's zeros and
  nothing excludes them. The one classical setting where a relative divisor ζ_K/ζ_k is controlled in the strip from
  non-negative integer multiplicities is Dedekind's conjecture: PROVED for K/k Galois (Aramata 1933, Brauer 1947, via
  Brauer induction: ζ_K/ζ_k = ∏ L(s, χ)^{n_χ}, n_χ ∈ ℤ_{≥0}), with Heilbronn-character positivity (Foote–K. Murty,
  "Zeros and poles of Artin L-series", Math. Proc. Camb. Phil. Soc. 1989: Σ_χ n_χ(s₀)² ≤ (ord_{s₀} ζ_K)²) as the sharp
  form; general case open (Uchida, van der Waall for solvable closures). Read these (and Stark's and Murty–Murty's
  accounts if reachable). Questions: (1) state exactly what positivity + integrality prove there (poles, zero-order
  inequalities) and what they do not (zero location); (2) does the Heilbronn-character argument have a Beurling
  analogue, i.e. can integer multiplicities at primes m_p be organised as characters of anything so that ζ_{P_m}/ζ
  inherits divisor control? Expected NO (it needs a group acting on the primes with ζ_P as the regular representation);
  write the expected NO as a theorem-shaped reason and a provisional kill test KT-B1 ("divisor control from positivity
  needs an induction structure; name it"); (3) compare Foote–Murty's quadratic inequality with Prop D's coefficient
  energy inequality (wall5/D1/frontier.md §D.1): both are quadratic positivity statements; is either a special case
  of the other? Deliverable: B/divisor_positivity.md.

## Track T (added 2026-10-15 on the user's "Proceed", after B closed)
- **T (PP(γ₁) computed check).** Build B §5.3's PP(γ₁) and sieve to 10^9 (≥ 2 seeds) in the wall5/D1 pipeline:
  N-error slope vs the predicted θ_ms ≤ 1/4 / θ_pw ≤ 2/5, M-slope vs the predicted 1/2 from the poles, random-phase
  and unselected controls, and a float pole check of F_m near ρ₁. COMPUTED only; it says nothing about condition C1
  beyond consistency. Deliverable: T/pp_check.md.

## bb's scope notes (2026-10-15, received after dispatch; BINDING; forwarded to the agents)
- S: BZ has NO real zero (its off-line set is 0.85 ± 14.1347i; wall2/H/README.md l. 27), so the CI chain is UNDEFINED
  on BZ at step 1 (a finding, not "lacunarity fails"); use the BDR-deletion's real zero at α (labelled in/outside the
  proved window) or an explicitly constructed real-zero Beurling object. The "near-1 real zero cancels the pole's
  mass" heuristic must be DERIVED from positivity on the real axis: ζ_P(s) = A/(s−1) + g(s), |g(σ)| ≤ C_θ/(σ−θ) on
  (θ, 1], so at a real zero A = (1−β₁)g(β₁) ≤ (1−β₁)C_θ/(β₁−θ) (the analogue of L(1,χ) ≪ (1−β₁)log²q); any range
  statement must come out of this inequality or be dropped.
- A: the C–N route was bb's and was WITHDRAWN in WALL-5 (archimedean.md l. 84, §2.4 l. 459–460): FE theory bounds
  coefficient MASS, the (log X)^r count is a SUPPORT statement. Start from that recorded failure; a PROOF must beat it
  explicitly.
- B: quote Foote–Murty exactly (definition and range of n_χ(s₀); sign convention for poles), state Aramata–Brauer's
  (Galois) and Uchida/van der Waall's (solvable closure) scopes, and name the structure a Beurling analogue needs so
  KT-B1 is a checkable condition.
- bb's criteria file: [auditor's tree]/review_wall8/CHECKLIST.md.

## Rules for every agent (same as WALL-7)
- conjecture1_proved = False. Label every claim PROVED / COMPUTED / CITED-READ (you read the source) / CITED-ABS /
  FROM MEMORY / HEURISTIC. Never present a conditional as proved. Numbers final before they go in a memo.
- Read first: this file; wall7/gates/gate0.md; tagteam/SYNTHESIS_2026-10-15.md; the files your
  brief names. Other wall directories are READ-ONLY for you.
- Calibration discipline: every mechanism you consider is run, at least on paper, on DH, EP5, TW, G, N8/ζ_A,
  BDR-deletion, PT2 (dictionary: wall6/Q1/dictionary.md).
- No pushes to any git remote; no edits under [Arda checkouts] worktrees or the missions registry; no Lean builds (write the
  statement and stop). Scripts and outputs under your track's out/. Papers via arxiv.org / doi.org; mark what you read.
- Finish with a one-screen summary at the top of your memo (§0) and stop. Do not open new tracks.
- Revisions after submission: before each edit, copy the memo to out/<memo>_pre_<edit>.md and report the new md5.

## Closure
bb reviews each memo; gate at wall8/gates/gate0.md written by the round lead; verdict NO unless a kill test is
passed by a mechanism that also passes the calibration set in WALL-7's operational sense (fails each zoo fake at
exactly the axiom it breaks, step named; consistent with the Platt/Watkins/Lu–Zaman–Zhao verified ζ_K zeros).
KT numbers are assigned by the Riemann researcher at closure. Nothing merges, pushes or registers without the user's word.
