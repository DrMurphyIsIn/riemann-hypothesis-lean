# WALL-5 Gate 0 (lead, session e4), 2026-10-15. Reviewed by bb (six fixes applied)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH.
- **Tracks.**
  - D1 (θ–β frontier): wall5/D1/frontier.md; reviewed by bb, CLOSED.
  - D2 (archimedean place): wall5/D2/archimedean.md; reviewed by bb, CLOSED.
  - Lead notes N1–N9: wall5/LEAD_NOTES.md.
- **Reviews.** [auditor's tree]/review_wall5_{D1,D2}/. N8 and N9 were checked in-session by bb.
- **Telperion.** Arb certificates are on wall3/telperion-certs (PR #743: merging by the user's instruction, NOT reviewed by bb
  as a PR; the individual certs cited here were reviewed by bb as scripts and outputs). Lean is at
  wall3/T/lean/N9Lemmas.lean.

## Verdict: the wall HOLDS. Its location is now "integer multiplicities", and the Γ-factor's role is pinned down

**Where WALL-3 left it.** Under RH, the uncalibrated core was mechanisms using integer coefficients, a Γ-FE, or (F) at
θ ≤ 0.382. The conjecture Beurling-RH(θ) (β ≤ θ + 1/2) was stated in two classes.

**What WALL-5 adds.**
1. **The measure and atomic versions of Beurling-RH(θ) are FALSE, unconditionally and constructively.**
   - **N8.** The continuous system dΠ = (1 − 2u^{β0−1}cos(γ0 log u)) du/log u on [u0, ∞) has
     ζ_P = e^γ v0 (s−ρ0)(s−ρ̄0)/(s−1)·exp(Ein(a) − Ein(b) − Ein(b̄)).
     - Its only pole is s = 1 and its only zeros are ρ0 and ρ̄0. ζ_P − 1 ≪_σ 1/|t|, so N = Ax + B + O_a(x^{−a}),
       with constants exp(O(u0^{1+a})).
     - ARB (T, N8_continuous.cert.json): the zero box, an exact count of one zero (plus the pole), and the vertical
       decay.
     - Confirmed independently by D1 and checked in-session by bb.
   - **D1 B.3, atomic.** A locally finite atomic system with positive real weights gives θ = 0 as an infimum (not
     O(1)), POINTWISE, with a zero at any β0 < 1. PROVED (sketch); bb: SOUND.
   - So finitely many zeros are unconstrained unless the multiplicities are integers. Broucke's (1+θ)/2 is a density
     line only. Novelty is not claimed (likely a known exercise).
2. **The surviving conjecture is the discrete (integer-multiplicity) version, and it is OPEN.**
   - It is open relative to D1's literature check. READ: Neamah–Hilberdink, BDV 2004.11501, BDR 2309.01567,
     Broucke–Vindas, Broucke 2409.10051, and (2026-10-15, by bb, fetched by the user) Hilberdink 2005 (JNT 112): Thm 1
     max(α, β) ≥ 1/2; Cor 2(b): N-exponent β < 1/2 forces infinitely many zeros in η' < Re s < 1 for every η' ∈ (β, 1/2),
     a lower bound only, so the conjecture stays OPEN; footnote 4 is prior art for the triviality of continuous systems.
     Also READ (bb, 2026-10-15; fetched by the user): Hilberdink's 2025 Correction (JNT 269, 460–464): corrected Thm 1+,
     for discrete systems with N-exponent β < 1/2, gives ∫_1^T|ζ_P(σ+it)|² = Ω(T^{2−2σ−ε}) on (β, 1/2), FE-sized mean
     square left of 1/2 with no FE assumed; the 2010 Cor 2 "further" case is withdrawn by the author. This makes D-arith's
     gap (a) a literature theorem: no mean-value counting approach works left of 1/2. NOT READ: the 2010 original (its
     Thm 1 is restated in the Correction) and Diamond–Zhang ch. 17.
   - **KT36.** The Diamond–Zhang ch. 17 [1, β0] system (distinct real g-primes, multiplicity 1) has N-exponent ≤ 1/2,
     "most likely" = 1/2 (BDR footnote 4, read verbatim). It is unproved either way.
3. **Prop D: a rigorous method bound, and it is sharp** (D1 §D.1; PROVED (sketch); bb: SOUND as a conditional method
   bound).
   - For controlled-ratio constructions, hypotheses (H1)–(H6):
     - real weights on support exponent κ give β0 ≤ σ + κ/2;
     - integer perturbations give β0 ≤ 2σ.
   - So integer constructions of this kind need θ > 1/3.
   - It is the rigorous controlled-ratio form of the lead's N9 heuristic. N9.1's summability core is KERNEL-checked
     (N9Lemmas.lean, 16 theorems, standard axioms only; bb: FAITHFUL).
   - **Sharpness: BDR-deletion** (D1 §D.4; bb's referee sketch, independently re-derived by D1 with its own script).
     - A random deletion of rational primes: integer coefficients, support ⊆ ℙ.
     - Under QRH(1 − α/2), and so under RH, it has θ_ms ≤ α/2 and θ_pw ≤ 1/(3−α), and a real zero at α beyond
       (1+θ)/2 for α ∈ (0.7192, 0.8). It attains β0 = 2σ.
     - It REPLACES TWI (Lemma L GAP) as the integer-weight calibration object.
     - COMPUTED, 11 realizations to 10^9: M_P slope = α; controls give 0.49–0.50.
     - It does NOT refute Beurling-RH(θ).
4. **The twist frontier is exact** (D1 §A).
   - θ_ms = max(β0 − 1 + η, 0) exactly (PROVED, with a matching Ω for generic γ0).
   - Pointwise θ_pw ≤ 1/(3 − 2(β0−1+η)), via Perron using only the unconditional first-moment bound for ζ on vertical
     lines (no Lindelöf). Both windows close at η = 3/4.
   - The project's 7/8 and Liu's 0.874957 give no θ < 1/2 object, and Vinogradov–Korobov gives nothing.
5. **The archimedean place** (D2; bb: N4 SPLIT stands).
   - **Theorem A, PROVED (elementary).** A Γ-FE of positive degree is impossible for any t-periodic meromorphic object
     (support in {c^k}, real c > 1). For ordinary Dirichlet series this is equivalent to support in the powers of one
     integer.
     - Three proofs. One is bb's own, so its review is not independent; one is from bb's referee.
     - This excludes FF-type fakes.
   - **"Γ necessary": NO.** Positive degree, (ii)/(R), ϑ < 1/2 and independence each exclude FF fakes. This refutes N4's
     ARGUMENT only. It is not evidence that Γ-free mechanisms survive: TW already refutes those, under RH.
   - **"Γ sufficient": NO.** Already shown by DH and EP5. ZP adds the Euler product only (its coefficients are not
     integers); H (and WALL-6's G) add the Euler product AND integer coefficients.
   - Anything purely archimedean is shared with DH: L(s,χ5) and DH have identical Γ-factors.
   - **Prop C** (sound, probably classical), with the KP16 (7) consequence c + κ ≥ 1/2 + 1/(2d). Positive degree plus
     any coefficient bound n^c with c < 1/2 + 1/(2d) forces infinite rank.
   - **Finite rank with unbounded coefficients is OPEN** (B4 / Q-N5): it needs a support-count lower bound, and none
     is known.

## New kill tests (numbers final)
- **KT30** redundancy test (D2, re-scoped). It applies to claims that Γ matters *because* it excludes FF, periodic or
  degree-0 objects.
- **KT31** TW feasibility: no twist-type unconditional object from η ≥ 3/4, by the (V2) method or any method.
- **KT32** zero-free vs density: HT(3/4) does not imply TW-feasibility.
- **KT33** support sparsity: a mechanism must use integer multiplicities or sparse support (refuted otherwise by N8 or
  ζ_A). Caveat: BDR-deletion.
- **KT34** the Prop D energy floor, with checkable conditions.
- **KT35** η-calibration (ITW), with tolerance k ∈ [0.8, 1.2]; controls |k| ≤ 0.15.
- **KT36** the Diamond–Zhang ch. 17 object (OPEN): a claimed proof of the discrete conjecture must imply its
  β0 ≥ 1/2.
- **KT37** BDR-deletion calibration, with tolerances.
- (KT31 of D2 is retired: it was merged into KT26 as a calibration addendum, ZP/ZP5/H.)

## The uncalibrated core after WALL-5 (bb's wording)
- **Real weights:** fully calibrated (N8 and the atomic system, at θ = 0).
- **Integer multiplicities:** calibrated only by BDR-deletion, in θ_pw ∈ (0.437, 0.455), i.e. 1/(3−α) for
  α ∈ (0.7192, 0.8), under QRH(0.6).
- **So, under QRH(0.6), the uncalibrated core is** mechanisms using integer multiplicities with pointwise (F) at
  θ ≤ 0.437 (in particular θ = 0), or beyond Prop D's controlled-ratio class, or a Γ-FE not covered by KT30 / Theorem A.
- WALL-6 Q1 restates this in quasicrystal language: P* = positive-integer comb on {k log p} + Γ-FE + single pole +
  Ramanujan, which every ζ_K satisfies. KT26's silence applies.

## What this does NOT establish
- No mechanism toward RH survived.
- Every object here is a calibration object, or a theorem about construction methods.
- Prop D is a method bound, not a non-existence theorem. ζ's own zero cloud escapes the analogous floor.
- The TW, TWI and BDR-deletion properties need RH or QRH for ζ.
- "Discrete Beurling-RH(θ) OPEN" depends on one paper not yet read (DZ ch. 17; Hilberdink 2010's Thm 1 is restated in
  the read 2025 Correction). Hilberdink 2005 and the Correction are read and do not settle it.
- BDR-deletion's pointwise θ bound is Perron-derived under QRH, and its 10^9 numerics are float sieves, not certified.
- N8's ARB certificate covers a finite box and decay window. Its global zero-freeness is analytic (exp of entire
  functions), not certified.
- N9's step from V(σ) = ∞ to θ_2 ≥ σ is rigorous only within Prop D's hypotheses. Outside them it remains HEURISTIC.

## Hand-offs
- WALL-4 gate: waiting on track W's scans.
- WALL-6 (quasicrystal lens) is running: Q1 and Q2 are reviewed (NO), and Q3 (moiré) is in progress.
- Paper, registry and release are the user's call.
