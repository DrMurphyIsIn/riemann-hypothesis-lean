# PREREG: track kun (SQ-2 extension). Codimension >= 2 arithmetic Hodge index on abelian schemes; the canonical Gram of the codim-k graph tower

2026-11-05, written BEFORE any literature read beyond the record and before any computation. Binding: sq2/RULES.md eac63f88,
sq2/PLAN.md v2.1 (28d27d8d) §3 (KT81 by reference + S1–S4, T3, IN FORCE) and §5 (this track); GATE_SQ2.md cca31e4a. Inputs:
ltower/MEMO.md 310ccfa2 (Prop. Gk: codim-k graphs Γ_{[α]} ⊂ E^k × E^k, Γ_{[α]}·Γ_{[β]} = N(α−β)^k, rank growing in k, S2 failed for want
of a theorem); cal/MEMO.md Theorem C (every product of k+1 symmetric canonically metrised line bundles on E^k is 0, from YZ Ex 1.4(3)).
conjecture1_proved = False. Nothing here is progress on RH.

## Objects (fixed by the geometry, before anything is computed)

- K imaginary quadratic (h = 1: ℚ(i), ℚ(√−3); h = 2: ℚ(√−5) for S4), E/K with End(E) = O_K; K′/K finite with E of good reduction
  everywhere over K′ (cm/MEMO.md: K′ = K(E[12]); for ℚ(√−5), E is defined over the Hilbert class field H and K′ ⊇ H). Model: the
  abelian scheme 𝒜 = ℰ^{2k}/O_{K′} (Néron model, projective, regular), fixed once (S2 precision).
- Ambient: A = E^k × E^k = E^{2k}, relative dimension 2k, arithmetic dimension 2k+1.
- Classes: for α ∈ O_K, Γ_{[α]} = {(x, αx)} = φ_α^{−1}(0), φ_α(x, y) = y − αx (diagonal action), codimension k; it is the transversal
  complete intersection of the k divisors D_{α,i} = (pr_i ∘ φ_α)^* O_E(0), each symmetric, each carrying its canonical (cubical /
  Néron, [2]^*-invariant) metric. Pole classes: [E^k × 0] and [0 × E^k], likewise complete intersections of canonical symmetric divisors.
- Polarisation: Ĥ = any symmetric canonical class on E^{2k} (e.g. the product principal polarisation Σ_i pr_i^* O(0) with cubical
  metrics); Ĥ(c) := Ĥ ⊗ π^*O(c) its constant twist (c ∈ ℝ, a choice: K1-excluded except as a positive rescaling).
- The arithmetic class of Γ_{[α]}: Γ̂_{[α]} := Π_{i=1}^k D̂_{α,i} ∈ ĈH^k(𝒜)_ℚ (Gillet–Soulé / Zhang adelic). Level Gram:
  G_k(α, β) := deg(Γ̂_{[α]} · Γ̂_{[β]} · Ĥ) (codim k + k + 1 = 2k + 1 = dim 𝒜).

## Predictions (what would falsify each)

- P1 (the lead's prior, to be TESTED). Γ̂_{[α]} is the unique lift of Γ_{[α]} that is an [n]^*-eigenclass with eigenvalue n^{2k}
  (Beauville weight 0 in Künnemann's convention [n]^* = n^{2p−s} on ĈH^p_(s)); hence the canonical Gram VANISHES IDENTICALLY:
  G_k(α, β) = 0 for all α, β, all k, together with every pole-plane entry, by the scaling argument ([n]^* multiplies the degree-(2k+1)
  product by n^{4k+2} while deg ∘ [n]^* = n^{4k} deg). Equivalently: it is cal Theorem C with n = 2k (a product of 2k+1 symmetric
  canonical line bundles). With Ĥ(c): G_k = c · N(α − β)^k · [K′:ℚ]-type positive constant (c × the geometric Gram of ltower Prop. Gk).
  Falsifier: a non-zero canonical total, or a lift of Γ_{[α]} of weight 0 different from Π D̂_{α,i}.
- P2 (literature). No arithmetic Hodge index theorem for cycles of codimension ≥ 2 is proved on any arithmetic variety, abelian schemes
  included: Gillet–Soulé's arithmetic standard conjectures (1994) state it as a conjecture; Künnemann (Math. Ann. 1994 / later)
  proves the LEFSCHETZ-type statements (arithmetic Fourier transform, Beauville decomposition, hard Lefschetz) for abelian schemes and
  discusses the Hodge index conjecture without proving it in codim ≥ 2; Moriwaki (1996) proves codim 1 only; Yuan–Zhang (2013/2017)
  codim 1 adelic. Falsifier: a theorem found at source giving the sign of deg(x · y · Ĥ^{d−2p}) on a primitive part of ĈH^p, p ≥ 2.
- P3. Even if such a theorem existed, on the graph span it would hold with EQUALITY (the span lies in the radical: P1), so the sign is
  vacuous; and the arithmetic part fixed by the geometry carries no Γ_ℂ kernel (T3/K1), exactly as in codim 1.
- P4 (convergence). The admissible level Gram (KT81 item 4: c_N · Ĝ + Sym²(ℍ) terms) is therefore pole-plane-only (c = 0) or
  c × geometric (c > 0); ltower's k-uniform certified floor max|ε| ≥ (log 5)/10 on {1} × {N(β) = 25} ⊂ ℤ[i] applies verbatim, so no
  level converges pointwise to −R_K's comb; for the pole-plane-only case the floor on the same window is (log 5)/10 as well (single-norm
  window: the admissible Gram is one constant P). I will re-certify these two numbers independently (Arb) and the norm-indexed
  floors on s = 2..6 for ζ_{ℚ(i)}, ζ_{ℚ(√−5)} and EP5 in the pole-plane-only model (predicted ≥ 0.30, ≥ 0.28, ≥ 1.16; ltower's values
  0.30967, 0.28664, 1.16299 are predicted to be reproduced to the printed digits, since the symmetrised model is the same).
  Falsifier: any certified floor ≤ 0, or a value disagreeing with ltower's beyond ball width.
- P5 (S4, ℚ(√−5), pre-registered treatment). Two targets are computed: (a) End(E)-only labels α ∈ ℤ[√−5] (target EP5 = Epstein zeta of
  m² + 5n², RH-false, certified off-line zero in the record); (b) the CM isogeny class (E × E^𝔞 and Hom-graphs, target ζ_{ℚ(√−5)}).
  Prediction: both canonical Grams are 0 (P1 applies to any product of symmetric canonical bundles on the abelian scheme E^k × (E^𝔞)^k
  over K′ as well), both fail at step (iii) (convergence) with pole-plane-only floors (EP5 norm-indexed ≥ 1.16; ζ_{ℚ(√−5)} ≥ 0.28), at
  the SAME step: the construction does not separate the RH-false from the RH-true target; closure rule (i) is not met; item 6 FAILS;
  recorded as a calibration fact, not a pass. Falsifier: a non-zero EP5-target entry, or a step that fails on (a) and not on (b).
- P6 (S1/S3). The content of the codim-k graph Gram, when non-zero (c > 0), is N(α−β)^k = (N(α) + N(β) − Tr(αβ̄))^k: polynomial in the
  ψ_E-data Re(αβ̄) and the degrees; ζ_K appears only through the degrees N(α) (pole plane); no Λ_K(𝔭) = log N𝔭 anywhere. S1 fails;
  S3 as in ltower §7.

## Verdict predicted

NO under KT81 + S1–S4: item 4 fails (Gram 0 or c·geometric, no convergence, k-uniform floor), S2 is not met in codim ≥ 2 (no theorem)
AND would be vacuous if met, S1 fails, item 6 fails (target-blind on ℚ(√−5)). The missing object, if P2 holds: an arithmetic Hodge index
theorem in codim ≥ 2 (Gillet–Soulé / Beilinson positivity), which would still only govern a form that is identically 0 on this span.

## Compute plan (after the literature read; python-flint 0.9.0, prec 200, single process, < 1 CPU-min)

scripts/kun_floor.py: (i) exact check of the scaling exponents and the translate count |[n]^{−1}Γ_{[α]} / Γ_{[α]}| = n^{2k} (sympy /
integers); (ii) Arb floors as in P4–P5, with the rational annihilators printed; output out/kun_floor.json + MD5SUMS.
