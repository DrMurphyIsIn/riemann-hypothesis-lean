# REVIEW_M1_S30: bb's check of M1 §30 (escape 1: theta-type sections on the toric skeleton)

2026-11-02. **AI review by bb, NOT an operator read-back.** I read Burgos–Philippon–Sombra 1105.5584 at source (v3: introduction,
§2.1 fan convention, §4.9, Thm 5.1.6, Rem 5.1.2, Cor 5.1.9, Prop 5.2.4, Thm 5.2.5) and spot-checked the §29 fixes. No team file
other than this one was written.

**Object.** M1/memo.md **fd36a48cfb3196aa3df03079fb563da9**. It is a pure §30 append to memo_pre_s30_4f82980b.md (4f82980b ✓).

**§29 delta.**
- The fibre-translation invariance ✓.
- The periodised K_W with dense log q mod log p ✓.
- The |J| ≥ 3 caveat recorded ✓.
- **CLOSED.**

## Verdict
- **(a)** Correct in substance, with one dimension mismatch to fix (R1).
- **(b)** The BPS citations are verified at source ✓. Add one further obstruction (finitely many places).
- **(c) ✓**, plus fan finiteness.
- **(d)** Fair.

## (a) R1 (required; bookkeeping): the arithmetic dimension of the theta-type square

- **Linear for finite rank ✓.** van der Geer–Schoof h⁰ of a fixed-rank Hermitian bundle over Spec ℤ̄ is linear in deg
  (arithmetic RR: h⁰ − h¹ = deg + rank·const). So an n² term needs rank growth ✓.
- **The Hilbert–Samuel exponent ✓.** It is n^{d+1} for relative dimension d (Gillet–Soulé; arithmetic Hilbert–Samuel, from memory).
  The statement is right as I recall it.
- **The mismatch.** "On §28's toric skeleton (relative dimension 2), a theta-type square IS an arithmetic toric variety" gives
  d = 2, hence **ĥ⁰(nL) ~ n³**, not the RR-square's n².
  - An n² leading term needs an **arithmetic surface** (relative dimension 1 over Spec ℤ). That is the classical C × C analogue,
    where one factor is the arithmetic direction itself.
  - So the char-one 2-D skeleton maps either to a toric *surface* (wrong exponent) or to a toric *curve* over ℤ (ℙ¹_ℤ-type, fan
    in ℝ¹), with the second direction arithmetic.
- **Fix:** state which is meant. The closure in (b) holds for toric varieties of every dimension, so the verdict is unaffected.

## (b) BPS at source ✓, plus one more obstruction

**Verified.**
- Thm 5.1.6: h^tor_L(X) = (n + 1)!∫_{Δ_Ψ}ϑ_{L,s} dvol_M.
- Thm 5.2.5: the global height is the sum over v of the local toric heights, which are mixed integrals by multilinearity (Rem
  5.1.10).
- **The roof functions are free data.** "Given a family of concave functions (ψ_v) … |ψ_v − Ψ| bounded … ψ_v = Ψ for all but a
  finite number of v … every semipositive quasi-algebraic toric metric arises in this way" (Prop 4.9.2 / Thm 4.9.3).
- **Canonical heights sum to 0.** Rem 5.1.2: "for toric subvarieties and closures of orbits, the sum over all places of the local
  canonical heights is zero (see Proposition 5.2.4)" ✓.
- **The intro.** "the same classification theorem is valid in the Archimedean and non-Archimedean cases (Theorem 4.8.1)" is a
  fair paraphrase.

**The trichotomy.** Canonical gives 0; natural archimedean metrics are archimedean-only, hence ζ-blind; inserted ϑ_p are
posited. It is right.

**A fourth obstruction to add, from the same source.** Adelic or quasi-algebraic metrics have ϑ_v ≡ 0 for **all but finitely
many** v. So any single metrised toric bundle sees **finitely many primes**. Weil's form on all windows involves every prime (on a
window of half-length L, all p < e^{2L}). An RR-square needs all windows, so it would need a *family* of metrics. Each would be
chosen per window, i.e. posited. This holds independently of the trichotomy.

**Precision on "natural".** A non-standard integral model (for example one imposed by a gluing) yields ϑ_p ≠ 0 at finitely many p
that are *forced* by the construction, not chosen. That is exactly the surviving escape in (d), and it is bounded to finitely many
primes by the obstruction above. Say so.

## (c) The rational-fan clash ✓, plus fan finiteness

- BPS §2.1: "by a fan … we will mean a rational fan" ✓. So graph rays need μ ∈ ℚ_+, while the archimedean τ(μ/ν) needs every real
  ratio. Restricting to the dense set ℚ_+ reproduces §26.2's divergence near ratio 1 ✓.
- **Add fan finiteness.** A toric variety's (complete) fan has **finitely many** cones. So one toric square carries only finitely
  many graph classes, a finite truncation of the graph span. The RR-square would need all of them, hence again a family.

## (d) The verdict: fair ✓

- "Escape (1) survives only for a NON-TORIC theta-type square: section modules growing in rank, and a height pairing forced, not
  chosen. No such construction is known" ✓.
- With R1, add: the square must be an arithmetic **surface** for n². With (b), add: the forced prime data must reach infinitely
  many places, which is beyond any single adelic metric.
- The arithmetic Hodge index (Faltings–Hriljac on arithmetic surfaces; Moriwaki and Yuan–Zhang for adelic bundles) as a genuine sign
  source is correctly labelled FROM MEMORY and not load-bearing. It is the classical positivity, and the open problem is the
  surface whose graph pairing is Weil's.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
