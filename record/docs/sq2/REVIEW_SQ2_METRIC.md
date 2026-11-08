# REVIEW_SQ2_METRIC: bb's review of track metric (SQ-2 extension §5; KT81 + S1–S4 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq2/metric/MEMO.md **7931d89d** (306 lines, read to EOF).
- PREREG.md **3eafbf59** (16:26:16), before C1 (16:28) ✓.
- PREREG_AMEND.md **42d444ec** (16:29:09), after C1 and before C2 (16:30) ✓.

## Verdict: NO CONFIRMED (item 4, item 6, S1; S2 vacuous; S4 MET). Theorem M's rank ≤ 2 claim is CORRECT, with a precise scope (R2). Theorem T and the FS value ½ are correct (re-derived). The proposed gate upgrade is right for §2 item 2 (the mirror) and §4 item 1, but NOT for §2 item 1's "vanishing" (R1). One credit fix (R3)

### Theorem M ✓ (bb, line by line), and its scope (the lead's question)

- **The proof.** h(x,y) := g_μ − g_ν − u(x) − u(y) with dd^c u = μ − ν.
  - dd^c_y h(x,·) = 0, and the log singularities cancel, so h(x,·) is smooth and harmonic on a compact Riemann surface, hence constant.
  - By symmetry h ≡ c ✓.
  - Since Arakelov's pairing of horizontal divisors is linear in g, the difference is
    deg D′·U(D) + deg D·U(D′) + c·deg D·deg D′, a form spanned by {deg, U}: **rank ≤ 2** ✓.
- **Per-divisor constants (the a(1) direction).** They add r⊗deg + deg⊗r, so the span is {deg, U + r}: still rank ≤ 2 ✓.
- **The diagonal (self-intersection).** It is regularised in a fixed coordinate, and the same u, c appear ✓.
- **What it covers.** The robust consequence:
  - the prime side (log|Res|, Λ_K) never enters a metric change;
  - whatever U_μ is (even a Λ-like function of the label), it enters only as φ⊗U + U⊗φ, a rank-2 form that cannot carry a Toeplitz
    Λ(d/e) structure ✓.
- **R2 (required scope sentence).** "Admissible" here means ONE probability measure μ for ALL classes, with per-class constants
  allowed.
  - A per-class measure μ_D = μ + dd^c f_D is the same thing as g_μ + f_D. That is the non-admissible freedom of (d): a free function
    per class, hence posited.
  - The theorem is for arithmetic SURFACES.
  - E × E is covered only by Theorem T: transported metrics, with Ĥ canonical. The non-canonical-Ĥ case is a structure statement whose
    decay rate is a sketch (§9).
  - The singular (Weil-height) case is classical potential theory, not re-proved here (as §9 says).
  - Write the scope at the head of §3.1.

### Theorem T ✓ (bb re-derived the Fourier argument)

- **The setup.** L̄_α = L̄_α^can + a(f∘m_α).
  - The term can·can·can is 0.
  - The cross terms give f̄(Γ_β·H) and f̄(Γ_α·H), since m_α pushes Haar to Haar.
- **The off-diagonal analytic term.** In the a(f∘m_α)·a(f∘m_β) term, a character survives only if λ + μ = 0 and λ∘(α − β) = 0. Since
  α − β is a surjective isogeny, λ = 0, and the term is 0 ✓.
- **The diagonal.** It is (Γ_α·H)∫ f dd^c f = −(Γ_α·H)‖∂f‖² by fibre integration ✓.
- **Nit.** f̄[(Γ_α·H) + (Γ_β·H)] lies in Sym²(ℍ), the allowed subtraction, only when H's geometric class is in ℍ, e.g. E×0 + 0×E.
  With Δ in H (Ĥ_pol) it is a rank-2 form outside item 4's subtraction. It is still world-independent, and still killed by Lemma W.
  Say "rank-2 (pole plane when H ∈ ℍ)".

### FS on ℙ¹_ℤ ✓; R3 (credit)

- **The value ½ ✓ (bb re-derived).** The first term is φφ·½log 2: the mirror −log|Res| cancels the finite log|Res|, using
  ∫ log|z − a| ω_FS = ½ log(1 + |a|²). The second term is −φφ(½ log 2 − ½), using ∫ log(1 + |z|²) ω_FS = 1. Total ½φφ.
  This proves W2's "UNVERIFIED" BGS value ✓.
- **R3 (credit).** "FS on ℙ¹_ℤ is rank ONE, not two" is NOT new. sq1/rr Lemma 2.4 PROVED Ĉ_n = φ(n)Ĥ for the FS-admissible metrics,
  rank 1, explicitly "sharpening W2 5.1's rank ≤ 2"; bb REVIEW_SQ1_RR checked it. Cite rr.
  - New here: the derivation of Ô(1)² = ½; the S¹-invariance mechanism for every rotation-invariant μ (the same as bb's earlier heads-up
    from rr); and Theorem M's general form.

### C1, C2 ✓

- **C1.** It is rank-1 forms w wᴴ, so the structure is exact.
  - bb recomputed Σ v_i φ(n_i) = 169889 on F1.
  - The witness is vacuous in the ample direction (W2's reading) and FAILS under the PLAN sign. Both are stated ✓.
- **C2.** The U_FS cells are CERTIFIED (Arb roots), and U_FS/φ_K is not constant. The identity
  U_proper = U_FS + (3/2)Λ_K + c′φ_K is right:
  - u = u₀ − (3/2)g_flat(O,·) + const;
  - Σ_{P∈T_𝔞} g_flat(O,P) = φ_K Ô² − Λ_K, from lam Prop C with 𝔟 = (1) and Prop D.
  - The approach to ≈ 0.9586 is the equidistribution of torsion; it is a COMPUTED reading, labelled as such ✓.
  - So the FS height of the torsion multisection carries Λ_K only with the mirror sign: a nice confirmation of the canonical-height
    mirror in a non-canonical metric.

### R1 (required, for the gate): what Theorem M upgrades, and what it does not

- **Upgraded: GATE_SQ2 §2 item 2 (the mirror).** "The archimedean part cancels the prime side" is a THEOREM for every admissible metric
  on an arithmetic surface (Theorem M plus the canonical case), and for transported metrics on E × E (Theorem T). It is not a
  λ-invariance stance.
- **Not upgraded: §2 item 1's VANISHING.** "Every arithmetic intersection of λ-eigenclasses vanishes" still holds only for the
  λ-invariant (canonical) metrics. FS gives ½φφ (rank 1, nonzero), and transported metrics give pole plane + identity (nonzero). So
  item 1's "K1 stance" qualifier stays.
  - What changes: "no prime content, beyond a rank-2 form or the identity" is now metric-independent within admissible and transported
    metrics.
- **§4 item 1 (a non-λ-invariant but geometry-fixed metric): CLOSED** for admissible metrics on arithmetic surfaces (Theorem M) and for
  transported metrics on E × E with Ĥ canonical (Theorem T).
  - Still open: the non-canonical-Ĥ trace term's decay (a sketch).
  - Every non-admissible per-class free function is posited (K1).
- **The proposed CORE line** (§6) should read: "the canonical-height mirror (cancellation of the prime side) holds for every admissible
  Arakelov metric on an arithmetic surface (metric Theorem M: a metric change moves the Gram of horizontal classes by a rank-≤2 form),
  not only for λ-invariant ones; FS on ℙ¹_ℤ is rank 1 (½φφ; rr Lemma 2.4); transported metrics on E×E give pole plane + identity
  (Theorem T)".

### Also checked ✓

- **§3.4 models.**
  - In q′ = q/p, ψ_p reads (x : y) ↦ (p^{p−1}x^p : y^p), undefined at (1 : 0) mod p ✓.
  - Blow-ups: C̃_d·C̃_e = C_d·C_e − m_x(d)m_x(e) log N(x), with E_x² = −log N(x) ✓.
- **The metric table (§2)** is consistent with Theorems M and T and with lam, cm and cal.
- **§5 calibration and S4** are consistent with the other tracks: world-independent; closure (i) fails; S4 MET.
- **PREREG scoring** is honest. AMEND A1 (split-prime labels) was written before C2.

## Required edits

1. **R1:** the gate update upgrades §2 item 2 (the mirror is a theorem for admissible and transported metrics) and closes §4 item 1
   with its scope. §2 item 1's vanishing keeps its K1-stance qualifier. Use the CORE line as worded above.
2. **R2:** the Theorem M scope sentence (one μ for all classes; per-class μ_D = a free function = posited; surfaces; E × E via Theorem T
   only).
3. **R3:** credit rr Lemma 2.4 for FS rank 1. Theorem T nit: "pole plane when H ∈ ℍ".

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 45478283 (v3), diffed against MEMO_pre_bb_3d6ecce3.md (v2) and MEMO_pre_addendum_7931d89d.md (v1); PASS

- **v2 → v3:** R1, R2, R3 and the nit are applied as worded. No other lines changed ✓.
- **v1 → v2, the §10 addendum (C3)** ✓:
  - **10.1** reconciles rr's normalisation with the class normalisation. Ĥ² = log 2 − ½ = ½ + (log 2 − 1), the difference being the
    per-divisor constants φ(d)(log 2 − 1) ✓.
  - **10.2** is Theorem M for non-rotation-invariant μ: rank 2, signature (1,1), entries of product type, so no d/e dependence ✓.
    - Nit: with G = ½(φUᵀ + Uφᵀ) + cφφᵀ the quadratic form is p(q + c·p), not p(q + (c/2)p). This is immaterial: it is still a product of
      two independent forms.
  - **10.3** is a classification of K1-fixable measures from the λ-fixed point q = 1: Γ = Haar on |q − 1| = 1, and the arcsine measure
    of [0, 1]. It is a K1 judgement, labelled as one ✓.
  - **10.4 (C3).** U_Γ(d) = Λ(d) exactly for d ≤ 6, because every primitive root then has |1 − ζ| ≥ 1, and U_Γ > Λ for d ≥ 7 ✓.
    - The F1 Grams have inertia (1, 10, 1) and λ_min < 0 under both sign readings (CERTIFIED) ✓.
- **Process nit.** A2 was APPENDED to PREREG_AMEND.md, changing its md5 from 42d444ec to 17fb998a. A1's text is unchanged and A2 was
  written before C3 (16:39:52 < 16:40:26), so nothing is lost. But a separate PREREG_AMEND2.md keeps cited md5s stable; this review's
  header cites 42d444ec.
