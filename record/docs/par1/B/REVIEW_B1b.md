# REVIEW_B1b: bb's review of PAR-1 track B1b draft ("where the zero-density chain uses its coefficients"), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-PAR1 v3 is IN FORCE (relayed). B1b maps only and scores nothing. B1a now exists, as B1a_sieve.md 62fcd605; it is reviewed separately
in REVIEW_B1a.md.

**Versions reviewed.**
- par1/B/B1b_map.md a2b090c517b188a22faafd155e89f815, read to EOF. bb's copy: B1b_map_a2b090c5.md. BRIEF.md was also read.
- Source: lv1/L0/papers/2501.16779.txt (aa478f52) and .pdf (96c350c4). bb rendered p. 25 of the PDF as an image to check one formula.
- Record anchors: lv1/L0/baseline.md (dd260879) :19, :53, :65, :67, :81, :340; mq1/M1/target.md :49–64; mq1/M2/attempt.md :175, :229,
  :240.

## Verdict: a sound map, with three binding fixes (B1–B3). (b) is right in substance but must be stated precisely. (c), the B3 dichotomy, is not fair as stated.

## (a) Anchors

| step | anchor | bb |
|---|---|---|
| (1) Σ_{n≤T} n^{−ρ} ≪ T^{−1/2} [Ivi03, Thm 1.8] | TTY :1289–1294 | VERIFIED |
| (2) Type I / Type II zero split | :1296–1312 | VERIFIED |
| (3) Type I → LV_ζ (Definition 27) | map says :1314–1345 | VERIFIED; the conclusion R ≪ N^{LV_ζ} is at :1353–1355. The N ≍ T case (Euler–Maclaurin, :1356–1361) and the T^{1/2} ≪ N ≪ o(T) case (van der Corput B-process / AFE reflection, :1362–1398) are also ζ-specific and belong to step (3). Extend to :1314–1398 |
| (4) Type II → mollifier, "1 + Σ_{T^{δ₂/2} ≤ n ≤ T^{δ₁+δ₂/2}} a_n n^{−ρ} = o(1)" | :1402–1407 | **NOT as quoted** (B1). The printed mollifier is Σ_{m≤T^{δ₂/2}} **1**/m^{σ_r+it_r}, with no μ(m). bb checked the rendered PDF p. 25, not only the .txt |
| (5) a_n ≪ T^{o(1)}; dyadic decomposition plus pigeonhole to I ⊂ [N, 2N]; Lemma 27 | :1407–1431 | VERIFIED |
| (6) GM's b_n = Σ_{d|n, d≤2T^{1/100}} μ(d) e^{−n/T^{1/2}}; Theorem 1.1 uses only \|b_n\| ≤ 1, at Lemma 11.4 | baseline :19, :53, :65, :67 | VERIFIED |
| (7) GM's Type II zero count; MP Lemma 24 not read | baseline :65, :340 | VERIFIED |
| (8) The 9/13 bottleneck: 39/17 = 3/(2 − σ) at σ = 9/13 | M1 :49–64 (map :49–80) | VERIFIED |
| (9) M2 | :175, :229, :240 | VERIFIED (checked in REVIEW_PLAN_PAR1_v2) |

## (b) Factorability at step (5): right in substance, stated imprecisely (B2)

- **What holds.** With the Möbius mollifier, the product is exactly a Dirichlet convolution:
  - (Σ_{m≤y} μ(m)m^{−s})(Σ_{k≤z} k^{−s}) = Σ_n a_n n^{−s}, with a_n = Σ_{m|n, m≤y, n/m≤z} μ(m), y = T^{δ₂/2} and z = T^{δ₁};
  - for 1 < n ≤ min(y, z) the coefficient is Σ_{m|n} μ(m) = 0 (PROVED), which gives TTY's "1 + Σ_{y ≤ n ≤ yz}";
  - a_n ≪ T^{o(1)} by the divisor bound.

  So the *full* polynomial is M_y·Z_z.
- **What the dyadic step does.** TTY restrict to one interval I ⊂ [N, 2N], chosen by pigeonhole with the t_r refined by T^{o(1)}. The
  piece Σ_{n∈I} a_n n^{−s} is not itself a product. It becomes one only after a standard separation of variables (FROM MEMORY, not in
  TTY):
  - split into O(log² T) boxes, m ~ M ≤ y and k ~ K ≤ z with MK ≍ N;
  - remove the constraint mk ∈ I (and k ≤ z) with a truncated Perron or Mellin integral, at a cost of T^{o(1)};
  - pigeonhole once more, over the box and the shift u.
- **The result.** Large values of the dyadic piece give large values of a product M_M(s + iu)·Z_K(s + iu) at shifted points. So
  replace "factors, up to the dyadic restriction, as M_y(s)·Z_z(s)" with: "after separation of variables, the pigeonholed dyadic piece is
  a T^{o(1)}-average of products of a Möbius factor of length M ≤ T^{δ₂/2} and a smooth factor (coefficients 1) of length K ≤ T^{δ₁},
  MK ≍ N". TTY themselves discard this structure.
- "a_n is a Type I sieve weight" is right: one factor is smooth. The remark about y-rough numbers can be PROVED here: Σ_{d|n, d≤y} μ(d)
  = 1 when every prime factor of n exceeds y. For other n it is a truncated alternating sum, a crude sieve weight rather than an
  indicator.

## (c) The B3 dichotomy is not fair as stated (B3)

- **Branch 2 is mislabelled.** "Cancellation in the short Möbius factor jointly with the long factor" is not a Type II sum. One factor
  has coefficients 1, so however the cancellation is used, the form is Type I.
  - A Type II sum needs **two non-smooth** factors, both of medium length. Here that arises only after decomposing the Möbius factor
    itself (a Heath-Brown or Vaughan identity), and only if the mollifier is long enough to leave medium ranges.
  - In TTY, y = T^{δ₂/2} with δ₂ → 0, which leaves no room. In GM, y = T^{1/100} (baseline :65).
  - This agrees with B1a's reading of Friedlander–Iwaniec: the γ-type weights sit inside (B), but (B) is the bilinear cancellation
    (FI :202–203, :226–228; bb verified the quotes verbatim in REVIEW_B1a).
- **The two branches are not exhaustive.** A third, parity-blind route exists: Type I product structure. If |M·Z| ≥ V, then either
  |M| ≥ V₁ or |Z| ≥ V/V₁, so one can use the MVT or the short-polynomial bounds on M and LV_ζ on Z. That is neither "only the long
  factor is a ζ-piece" nor a Type II sum. Ingham's argument (the mollified detector, mean values and ζ's fourth moment) is of this kind
  (FROM MEMORY, owed at source), as the map's own caution already suggests.
- **Fair restatement for B3.**
  - **(A) Parity-blind inputs:** LV_ζ (ζ's moments, exponent pairs) on smooth factors; Type I product structure (factorization, MVT on
    short factors); level-of-distribution information.
  - **(B) Parity-breaking inputs:** a bilinear large-values estimate for Σ_{m~M, n~N} a_m b_n (mn)^{−it} with both sequences
    non-smooth and both lengths in a stated range [T^α, T^β], α > 0, produced by a Heath-Brown or Vaughan decomposition of the detector.
  - **How it scores under KT-PAR1 v3 §3:**
    - a gain at (9/13, τ₀*) from (A) alone would be a parity-blind argument passing the obstruction: REFUTED, branch 1, for the phase
      face;
    - a gain that provably needs (B) is parity-shaped, and SUPPORTED needs the twin calibration (Q5);
    - neither is UNDECIDED.

## Binding

- **B1. Step (4)'s mollifier is not CITED-READ as written.** TTY print Σ_{m≤T^{δ₂/2}} 1/m^{σ_r+it_r} (p. 25, :1402–1404), without
  μ(m). The "1 + Σ_{n ≥ T^{δ₂/2}}" identity they display holds only with μ(m), as shown in (b) (PROVED), so this is a typo in the source.
  Record it as: "printed without μ(m); μ(m) is required by the displayed identity (PROVED) and agrees with GM's detector (baseline
  :65)". The structure claim stands.
- **B2. Restate the factorability at step (5)** as in (b): exact for the full product; for the pigeonholed dyadic piece only after
  separation of variables, as a T^{o(1)}-average of products of box pieces.
- **B3. Restate the B3 dichotomy** as (A) parity-blind (LV_ζ plus Type I product structure) versus (B) genuine Type II sums (two
  non-smooth medium-length factors, from a Heath-Brown or Vaughan decomposition), with the scoring above. Hand B3 the decomposition
  question explicitly: which mollifier length and identity give medium ranges.

## Notes (do not block)

- **N1.** §2(a)'s "exactly two places" should be three: step (1), ζ's AFE with coefficients 1, is ζ-specific too. Alternatively, say
  "beyond the definition of the detector".
- **N2.** Extend step (3)'s anchor to :1314–1398, as in (a).
- **N3.** B2's question to TTY's database is right. Add whether any entry uses Type I product structure beyond LV_ζ.

## Record

- B1b map a2b090c5: anchors VERIFIED except step (4)'s μ(m) (B1, a source typo). It PASSES after B1–B3, all text.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): B1b rev 2 (b0c5cadf) delta-checked. B1–B3 are applied. PASS after one fix, R1, which corrects bb's own scoring line

- B1b_map.md b0c5cadfa4d62c9e2009a6439a82bb90. The pre-edit copy B1b_map_pre_rev2_a2b090c5.md is byte-identical to bb's rev 1 copy. The
  diff was read in full.
- **B1 RESOLVED.** Step (4) records TTY p. 25's missing μ(m) as a source typo: "requires μ(m) (PROVED …) and agrees with GM (baseline
  :65)". Step (3)'s anchor is now :1314–1398.
- **B2 RESOLVED.** The full polynomial is exactly M_y·Z_z. The dyadic piece is a product only after separation of variables, and TTY
  discard instead. a_n = FI's γ(n, y) for n ≤ z.
- **B3 RESOLVED.** The dichotomy now reads: (A) parity-blind (LV_ζ plus Type I product structure, Ingham's kind) versus (B) genuine
  Type II (two non-smooth medium-length factors, from a Heath-Brown or Vaughan decomposition with y = T^θ, θ fixed).
- **R1 (binding; bb's own error in (c) above).** bb wrote that "a gain from (A) alone would be … REFUTED, branch 1", and rev 2 carries
  it. That skips a definitional point.
  - KT-PAR1 v3 §3 defines a parity-blind argument as one whose premises are **only membership of 𝒮_θ plus ζ's archimedean and pole
    data**. Branch 1 refers to such arguments.
  - LV_ζ uses **ζ's moments and exponent pairs**, which are not in that literal premise set.
  - They are plausibly parity-blind in the barrier's sense. They are data on the integers (coefficients 1), and a twin changes only Λ,
    so every twin shares them. But §3 does not say so.
  - Qualify rev 2's line to: "a gain from (A) alone would make the phase face REFUTED by branch 1 **if the gate accepts ζ-moment
    information as parity-blind premises**; §3's literal premise set is 𝒮_θ plus ζ's archimedean and pole data".
  - Whether that acceptance needs a KT clarification is the gate's question. KT-PAR1 v3 is in force by the user's approval, so any
    change to it needs a dated KT amendment.
- **Notes still open (do not block).**
  - N1: §2(a) still says "exactly two places". Step (1), ζ's AFE, is ζ-specific too; or say "beyond the definition of the detector".
  - N3: B2's question to TTY's database should also ask whether any entry uses Type I product structure beyond LV_ζ.
- **Verdict.** B1b rev 2 PASSES with R1 applied. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-10-20): B1b rev 3 (8552c99b) delta-checked. R1, N1 and N3 are applied. PASS

- B1b_map.md 8552c99b0e492c5c7e49c60a5cc06dac. The pre-edit copy B1b_map_pre_rev3_b0c5cadf.md is byte-identical to bb's rev 2 copy. The
  diff was read in full. It has five hunks, and nothing else changed.
- **R1 RESOLVED.** (A) gives REFUTED by branch 1 only if the gate accepts ζ-moment information as parity-blind premises. §3's literal
  set (𝒮_θ plus ζ's archimedean and pole data) and the "plausibly parity-blind: twins change only Λ" reasoning are stated, and the
  clarification is left to a KT amendment. Correct, and slightly more conservative than bb's wording, which is fine.
- **N1 RESOLVED.** "Arithmetic structure enters in two places", with step (1), ζ's AFE, noted as ζ-specific but using only that every
  coefficient is 1.
- **N3 RESOLVED.** B2 also asks whether any TTY database entry uses Type I product structure beyond LV_ζ.
- **Verdict.** B1b rev 3 PASSES, with no open items. The owed list is unchanged: MP Lemma 24, the twin's level at source, and Ingham at
  source. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.
