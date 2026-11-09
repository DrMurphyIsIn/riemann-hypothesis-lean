# WALL-6 Gate 0 (lead, session e4), 2026-10-15. All four tracks CLOSED by bb; gate reviewed by bb (4 fixes applied); WALL-6 CLOSED

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH.
- **Tracks.**
  - Q1 (quasicrystal dictionary): wall6/Q1/dictionary.md; reviewed by bb's referee, CLOSED.
  - Q2 (quasicrystal literature): wall6/Q2/literature.md; reviewed by bb's referee, CLOSED.
  - Q3 (moiré, correlation fringes): wall6/Q3/moire.md; reviewed by bb, CLOSED.
  - Q4 (moiré meets Turing): wall6/Q4/turing_moire.md; reviewed by bb (every identity recomputed from the
    cert; Lehmer example confirmed as the classic 7005.0629/7005.1006 pair, 0.0377 apart), CLOSED.
- **Reviews.** [auditor's tree]/review_wall6_{Q1,Q2,Q3}/; Q4 reviewed in-session by bb.
- **External, same round (user's requests):** Cathedral audit (external/cathedral/AUDIT.md, CLOSED),
  Berzai DH census cross-check (external/berzai_dh/CROSSCHECK.md, CLOSED), Zenodo surveys
  (external/SURVEY_zenodo_rh_blur_2026-10-15.md), Mori vs Liu comparison ([auditor's tree]/review_mori_qrh/).
- **Telperion.** Q4's certs (Q4/certs/), Q1's G cert (9fbcd4098 on telperion-certs), the Berzai Arb layer
  (external/berzai_dh/certs/, 1,148 rows), all ARB via arb_fakes on origin/main 36f821b5 (bb-reviewed).

## Verdict: the quasicrystal lens is faithful but gives no leverage. NO on all four tracks

**The user's question**, prompted by seeing a refraction of the quasicrystal in it: is there a quasicrystal or moiré property that
ζ has (under RH) and every calibration fake lacks, and that is not RH restated?

**What WALL-6 found.**
1. **ζ is not a quasicrystal in any strict sense, even under RH** (Q1, Q2; F0, PROVED, known: Arias de Reyna
   2402.10604 p. 2, CITED-READ; Kurasov–Sarnak p. 1 states the consequence, per Q2's reading, CITED-READ by Q2). The prime-side measure Σ Λ(n)n^{−1/2}δ_{±log n} has mass ≍ 4e^{R/2} on
   [−R, R] (PNT), and the zero density grows like log T; Olevskii–Ulanovskii Prop. 1 forbids both for a Fourier
   quasicrystal. Lev–Olevskii, Meyer, the OU/ACV Lee–Yang classification and Favorov are INAPPLICABLE. The only true
   crystals in our zoo are the FF fakes: their pole term is atomic on the same lattice and cancels atom by atom; ζ's pole
   term is absolutely continuous.
2. **Every applicable framework is either a restatement of RH or blind to the fakes** (Q2). Arias de Reyna Thm 3 (RH ⇔
   the explicit-formula measure is tempered; the precise form of Dyson's remark), Gonçalves 2312.11185 and Vedana
   2608.10121 (RH ⇔ η = 0) are restatements. Vedana's strip framework, BRS interpolation and Kurasov–Sarnak stable pairs
   are blind: DH and EP5 satisfy Vedana's five hypotheses (checked), KS pairs are twist-invariant. The Lee–Yang converse
   is circular (real zeros are the input) and dies on LY-1.
3. **Dictionary** (Q1). Twists are complex translations of the spectrum, i.e. perturbations of the prime comb that
   preserve every prime-side QC property (KT24/27 in QC language). The only formal survivor is P* = positive-integer
   comb on {k log p} + Γ-FE + simple pole at 1 + Ramanujan: the known uncalibrated core, which every ζ_K satisfies.
   New calibrator **G = ζ·Z_fake(3^{−s})** (ARB; FE to 3e−41; Λ-weights ≥ 3 log 3 for all m, Lemma G0 PROVED): positive
   integer Bragg atoms + Γ-FE do not force RH; the price is a pole row on Re 1 and Re 0 plus Ramanujan. **Lemma G1
   (PROVED, bb-checked):** any single-prime graft with non-negative weights and an off-line zero forces an infinite
   pole row, so "single pole, Ramanujan or ϑ < 1/2: any one excludes grafts". G refines KT26's calibration set.
4. **Moiré, correlation fringes** (Q3). Three precise blindnesses: height statistics are β-blind (PROVED); fixed-
   resolution averages need ≈ 0.6–0.85·√N defects (COMPUTED); the β-weighted form factor sees a single zero only at
   α > 1/(2β−1) > 1, beyond Montgomery's proven range (BGST 2306.04799 Thm 1 unconditionally gives α ≤ 1), and its
   averaged bound ⇔ RH only for Q3's proxy F_c (PROVED, elementary, not for Montgomery's F). The fringes see the
   dominant Euler product's ensemble ("DH is one GUE" holds; the GUE2 reading of EP5/EPQ2 was WITHDRAWN after bb's
   injection control). The DH bilayer obeys an exact parity lemma (PROVED); its localiser is ~2× beyond the hole.
   Overlay (3), ζ against its own translate, is (W) and reduces to KT19.
5. **Moiré meets Turing** (Q4). The hole in the on-line zero sequence IS the Turing deficit N − S = 2 × #off-line pairs
   (Turing 1953; deficit = 2R is the identity). Q4 is a negative-control CALIBRATION of our Turing implementation and mesh
   on fakes with known off-line zeros, not a new detector.
   On DH to T = 2000 (200 bands, ARB): deficit 168 = 2×84, nonzero in exactly the 80 bands holding off-line zeros (including the four near-line ones,
   β − 1/2 = 0.016–0.045, which the deficit detects) and 0 in all 120 others; exact accounting in every band; agreement with #740 (T ≤ 300) and the
   Báez-Duarte addendum (EP5). All 84 pairs fill certified holes at gap ranks 1–84. A counting certificate (certified S, mesh-sufficient per KT45) separates; unfolded gap SIZE does not:
   ζ's largest natural hole (2.2025) exceeds DH's smallest defect hole (2.0587). Detection is asymmetric (deficit 0
   certifies a band; deficit > 0 needs a localising winding; the Lehmer pair at 7005 gives a false deficit at mesh
   1/4). Uniform detection = RH.

## New kill tests (numbers final)
- **KT38–KT42** (Q2): FQ hypothesis gate vs F0 (with scope caveat); real-support circularity; joint (P, Q) twist test
  for stability/Lee–Yang; self-duality arguments run verbatim on DH first, then TW; local statistics vs Lee–Yang CUE.
- **KT43** (Q1): quasicrystal restatement test (dead if crystalline/FQ/Meyer-type, implies real spectrum or tempered
  prime side, survives decaying perturbations, or is implied by (i)-rows held by a single fake; escape names which of
  {single pole, Ramanujan, ϑ < 1/2} it uses).
- **KT44–KT47** (Q4): gap-threshold detector vs natural holes; unrefined-deficit false alarm (Lehmer pairs);
  uniformity = RH; near-line sensitivity.
- **KT48–KT52** (Q3): β-blindness (escape: prove all heights distinct, = RH + simple zeros); √N averaging; α-threshold
  (L² statements only); hole-size floor; layer test (Euler product used only to exclude sums is killed by G and TW).

## The uncalibrated core after WALL-6
Unchanged from WALL-5: under QRH(0.6), mechanisms using integer multiplicities with pointwise (F) at θ ≤ 0.437 (in
particular θ = 0), or beyond Prop D's controlled-ratio class, or a Γ-FE not covered by KT30 / Theorem A. In QC language:
P* jointly. Q1's G shows positivity + integrality + Γ-FE still need the single pole or Ramanujan; Q3/Q4 show that no
statistic of the zero heights, and no unfolded fringe size, can replace a mesh-sufficient counting certificate.

## Claimed proofs examined (Q2's Shaughnessy; user-requested external audit: Cathedral)
- Shaughnessy arXiv 2410.03673 ("quasicrystal self-duality" proof of RH): INVALID; three independent fatal errors
  (Prop A.5 non-tempered; Perron on the wrong weights; momentum relabelling), and run verbatim on DH it removes DH's
  certified off-line zero (Q2, bb-confirmed).
- "The Cathedral" (Zenodo 20803093, 160k lines of Lean): RH behind renamed axioms (a Gram-form bound the package itself
  calls "This IS the Riemann Hypothesis"; a "Mertens 3/4" axiom asserting an open zero-free region), plus a plausibly
  correct axiom-free formalisation of the easy Nyman–Beurling direction. Static audit only, bb-confirmed.

## What this does NOT establish
- No mechanism toward RH survived. The quasicrystal picture is a faithful dictionary of the wall, not a lever.
- Q3/Q4's numerics are COMPUTED except the listed ARB certificates; ζ's high-height gap data are FLINT output, not
  independently certified; Q4's ζ holes rest on AND_ladder_h8000 (KERNEL-SELF-ATTESTED), not on h11000 (DRAFT).
- G is a calibration object, conditional on nothing, but refines rather than replaces KT26.
- Q3's OPEN item (Goldston + MV ⇒ density-strength counts for locally dominant isolated off-line zeros) is SPECULATIVE
  and an upper bound only.

## Hand-offs
- Berzai cross-check CLOSED (≥ 1,237 ARB-certified off-line DH pairs to T = 20000; a certified subset, not a census).
  Its 1,148 certified zeros above 2000 are available for a 10× extension of Q3/Q4's statistics;
  completeness to 20000 would need our own N(T) and sign count (hours).
- The Mori formalisation round is running separately (mori/PLAN.md).
