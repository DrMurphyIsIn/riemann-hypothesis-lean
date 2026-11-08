# WALL-7: attack on the uncalibrated core P* (lead, session e4, opened 2026-10-15 on the user's word "Launch another attack at the newly defined wall")

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH unless a gate says otherwise, and no gate will.

## The wall as it stands after WALL-6 (verbatim from wall6/gates/gate0.md)

> Unchanged from WALL-5: under QRH(0.6), mechanisms using integer multiplicities with pointwise (F) at θ ≤ 0.437 (in
> particular θ = 0), or beyond Prop D's controlled-ratio class, or a Γ-FE not covered by KT30 / Theorem A. In QC language:
> P* jointly. Q1's G shows positivity + integrality + Γ-FE still need the single pole or Ramanujan; Q3/Q4 show that no
> statistic of the zero heights, and no unfolded fringe size, can replace a mesh-sufficient counting certificate.

P* = positive-integer comb on {k log p} (an Euler product over the actual primes with non-negative integer local data)
+ Γ-type functional equation + simple pole at s = 1 and no other + Ramanujan. Every ζ_K satisfies P*; every fake in our zoo
breaks exactly one axiom (DH: no Euler product; EP5/EPQ2: no Euler product, degree 2; TW: planted zero via a twist, FE not
Γ-type; G: pole rows and Ramanujan; N8/ζ_A: real weights; BDR-deletion and PT2: no FE). The round attacks P* itself, from
four directions that earlier rounds did not take: what theorem makes P* uncalibratable, what the integers alone can give,
where in the literature a near-coincidence LOWER bound already excludes off-line zeros, and what the certified zero data say
about that bound.

## Tracks (one agent each; memos under wall7/<X>/; kill tests numbered as assigned; WALL-6 ended at KT52)

- **R (rigidity): the theorem-level shape of the wall.** P* is the Selberg class S restricted to elements with a pole.
  Degree 1: Hamburger 1921 (conductor 1) and Kaczorowski–Perelli (degree 0 ≤ d ≤ 1): the degree-1 elements of S are ζ and
  shifted L(s+iθ, χ), so P* ∩ {d = 1} = {ζ}: the calibration set is EMPTY by theorem, not by our failure to build a fake.
  1 < d < 2 empty (Kaczorowski–Perelli). Degree 2 of S is NOT classified (KP's conjecture is open): say what is KNOWN, which
  P* objects of degree 2 we can name (ζ·L(s+iθ, χ), including quadratic ζ_K), and that their candidate off-line zeros are
  GRH-violating zeros of L(s, χ_d), of which the exceptional (Siegel) zero, real and near 1, is the one surviving the
  classical zero-free region (plus the range of Platt's numerical GRH verification). Keep "Siegel zero" and "off-line zero"
  apart. P* ⊆ S needs the Euler-product growth condition b(n) ≪ n^θ, θ < 1/2; non-negativity plus Ramanujan supply it: say
  that first, then KP applies (bb). Hypothesis scope (contrarian C4): the wall's "under QRH(0.6)" is a hypothesis on ζ, the
  base object of every fake, not on ζ_K; a mechanism tested by KT53 may assume QRH(0.6) for ζ only, since assuming it for
  ζ_K would exclude a Siegel zero (Re s = 1 − c/log q > 0.6) by hypothesis and make KT53 vacuous. KT54 can be stated as a
  theorem: Kaczorowski–Kulas 2007 (Monatsh. Math. 150, 217–232; corrected from "Acta Arith." by R, read via the zbMATH
  review) prove that every combination of N ≥ 2 pairwise-inequivalent degree-1 S# elements with non-zero
  Dirichlet-polynomial coefficients has ≫ T off-line zeros in every strip (stronger than "generic"), so S#-rigidity is
  maximally zero-blind and separating ζ from DH must use the Euler product or the pole, nothing from the functional equation. The extended class S#: its degree-1 elements include Davenport–Heilbronn (Kaczorowski–Kulas),
  so every FE-rigidity statement valid in S# is zero-blind. Kill tests: **KT53** (degree / Siegel test: a mechanism using
  only P* axioms, run on ζ_K, must break at a step that uses d = 1, named, or else it proves GRH for L(s, χ_d), in
  particular no Siegel zero: check that step), **KT54** (rigidity blindness: Hamburger / KP / standard-twist arguments hold for DH in S#, so they carry
  no zero information). Deliverable: R/rigidity.md.
- **I (integrality): what the integers alone can prove at θ = 0.** The core's first clause names integer multiplicities
  at exact prime positions as uncalibrated. The one classical mechanism that uses exactly that and nothing else is
  Gelfond–Schnirelman (integrals of integer-coefficient polynomials; denominators divide lcm(1..n); Nair 1982, Chudnovsky
  1983, Pritsker). DEFINE "integrality-only" exactly before arguing. The ceiling is a theorem for the ONE-variable method
  only: Pritsker, "Small polynomials with integer coefficients", J. Anal. Math. 96 (2005) = arXiv math/0101166, Thm 3.1
  (p. 12) gives 0.4213 < t_Z([0,1]) < 0.4232, i.e. the limit constant in (0.85991, 0.86441) (READ by I; the Canad. J. Math.
  57 paper, arXiv:1307.5361, has different numbering: Thm 1.1, Cor 1.2, Prop 1.3, Problem 1.4), and Sanna, JTNB 29 (2017)
  637–646 (READ) states it cannot give ψ(x) ≥ c x with c > 0.86441 and proves the denominator step is LOSSLESS
  (∫_0^1 P = exp(−ψ(N)) for minimal-integral P), so the whole cap sits in the real-analysis step; Pritsker's MANY-variable
  generalisation is bounded through weighted capacity and whether its supremum reaches 1 is an OPEN problem stated by
  Pritsker. So the honest conclusion is "one-variable GS is capped at 0.86441 (theorem); the many-variable reach is open;
  every elementary proof of PNT (Selberg–Erdős) adds multiplicativity, the Euler product's combinatorics, not integrality
  alone", and nothing more general. Note that GS uses the FULL integer support (it fails on BDR-deletion and PT2), so it is
  the one mechanism in our zoo that genuinely uses θ = 0. Kill test: **KT55** (one-variable GS ceiling test; many-variable
  claims are referred to Pritsker's open problem, not refuted). Deliverable: I/integrality.md with one explicit integer
  polynomial and the explicit constant it certifies, as a finite COMPUTED fact.
- **W (near-coincidences): where a lower bound on near-coincidences already excludes off-line zeros.** F1's (W)
  (wall2/F1/) is the lower bound RH needs and every tool fails to give. The literature has one place where such a
  lower bound IS the hypothesis of an off-line exclusion: Conrey–Iwaniec 2002 (Acta Arith. 103), enough zeros of ζ with
  consecutive gaps below HALF the mean spacing imply no Siegel zeros, i.e. exclude the real candidate zeros near 1 of the P*
  objects ζ_K (NOT all off-line zeros: GRH for L(s, χ_d) stays open; keep the two apart). The hypothesis is a COUNTING one:
  per secondary sources (Farmer–Ki arXiv:1002.1616; Stopple arXiv:1307.0867; CITED-ABS) it needs ≫ T (log T)^α such zeros
  up to height T, with an effective conclusion; the exponent α and the exact quantifier must be quoted from the paper, not
  from us. The small-gap frontier (Feng–Wu 0.5155, Preobrazhenskii, Bui–Milinovich–Ng, Goldston–Turnage-Butterbaugh) is
  "infinitely often" and, as far as bb knows, every μ < 1 is proved UNDER RH; so the record misses CI on both counts
  (fraction above ½, no density) and the table carries a "conditional on" column. The de Bruijn–Newman side: Lehmer pairs
  (Csordas–Smith–Varga) give LOWER bounds on Λ, superseded by Λ ≥ 0 (Rodgers–Tao; Dobner, kernel-checked here): one line.
  Synthesis: is (W) → exclusion realised anywhere, for which object, with what gap to proved technology; any
  self-referential version for ζ (expect NO; the contrarian's candidate reason to verify: CI trades TWO scales, the
  conductor q against the height T, and ζ alone has one scale, no second conductor in its explicit formula). Calibrate on
  DH / EP5 with track T's numbers. Kill tests: **KT56** (a mechanism yielding, for ζ, the quoted CI density of gaps below ½
  the mean spacing has excluded Siegel zeros: check the gap lemma against the record on both fraction and density; a
  mechanism yielding only "infinitely often" has not met CI's hypothesis), **KT57** (one line: near-coincidence inputs
  give lower bounds on Λ, the proved direction; cut if it adds nothing). Deliverable: W/coincidence.md.
- **T (Telperion, numbers): the small-gap statistics of certified and float zeros.** Normalised consecutive gaps for ζ
  (certified ladders where accessible, else float, labelled), proportions below 0.5, 0.5155, 0.6 against GUE (Gaudin);
  smallest gaps (Lehmer pairs); the same for DH (certified off-line pairs in external/berzai_dh/ and
  wall6/Q4/certs; on-line zeros via arb_fakes if computable) and EP5 (zoo data). Purpose: show that small gaps
  are abundant for fakes with off-line zeros too, so small-gap existence is blind to RH by itself; only the specific
  coupling in Conrey–Iwaniec gives an exclusion. Deliverable: T/gaps.md + out/*.json + scripts. COMPUTED unless the inputs
  are certified; say which.

## Rules for every agent
- conjecture1_proved = False. Label every claim PROVED / COMPUTED / CITED-READ (you read the source) / CITED-ABS / FROM
  MEMORY. Never present a conditional as proved. Numbers final before they go in a memo.
- Read first: this file; wall6/gates/gate0.md; wall5/gates/gate0.md; the files your brief names.
- Calibration discipline: every mechanism you consider is run, at least on paper, on DH, EP5, TW, G, N8/ζ_A, BDR-deletion,
  PT2 (dictionary: wall6/Q1/dictionary.md; fakes_library in telperion/).
- No pushes to any git remote; no edits under [Arda checkouts] worktrees or the missions registry; no Lean builds (write the
  statement and stop). Scripts and outputs under your track's out/. Papers via arxiv.org / doi.org; mark what you read.
- Finish with a one-screen summary to the lead and stop. Do not open new tracks.
- Revisions after submission: before each edit, copy the memo to out/<memo>_pre_<edit>.md and report the new md5, so the
  auditor can diff instead of re-reading (bb's process request, 2026-10-15; standing rule for later rounds too).

## Closure
bb (Riemann Auditor) reviews each memo; gate at wall7/gates/gate0.md; verdicts NO unless a kill test is passed by
a mechanism that also passes the calibration set. "Passes the calibration set" is operational (contrarian C5), because R is
expected to show the P* calibration set itself is EMPTY (degree 1 by theorem, degree ≥ 2 because GRH is open) and an empty
set is passed vacuously: a mechanism passes iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks,
with the failing step named, and (ii) run on every ζ_K inside Platt's verified range it is consistent with the verified
zeros. Finite-height gap proportions (track T) say nothing about CI's asymptotic density and are labelled calibration.
