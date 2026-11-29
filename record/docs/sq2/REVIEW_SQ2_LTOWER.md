# REVIEW_SQ2_LTOWER: bb's review of track ltower (SQ-2; KT81 + S1–S4 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq2/ltower/MEMO.md **f6a0a1b2** (240 lines, read to EOF).
- PREREG.md **68d492d8** (14:47:41).
- PREREG_AMEND.md **6923e154** (14:50:44). Both precede the scripts and outputs (14:51:55 to 14:52:31) ✓.
- out/ltower_floor.json read.

## Verdict: NO at item 4 CONFIRMED. Theorems Sc and O are correct. The floors are correct lower bounds, uniform in the level, c_N, the Sym²(ℍ) parameters and the starting class. Part A is also uniform under any norm-dependent label scaling; Part B is uniform only in the Weil normalisation (U1). One mislabelling (F1), one structural strengthening (F2), one nit

### Theorem Sc ✓ (bb, by hand)

- NS(E^k)_ℚ ≅ Herm_k(K): the Rosati-symmetric part of M_k(K), of ℚ-dimension k². The pullback by an endomorphism f acts as
  H ↦ f†Hf. For f = λI this is λ̄Hλ = N(λ)H, a scalar.
- Push-forward is also scalar: f_* = deg f·(f*)⁻¹ = N(λ)^{k−1}H. This is consistent with [n]*L = L^{n²} for symmetric L.
- So a diagonal-λ orbit of divisor classes has rank 1, and its normalised Gram lies in Sym²(ℍ) ✓.

### Theorem O ✓ (bb, by hand)

- (1 ⊕ λ)†H(1 ⊕ λ) = [[A, Bλ], [λ̄B*, N(λ)C]] ✓.
- With Q(H, H′) = tr H tr H′ − tr(HH′) (the polarised e₂ of det(I + sA + tB), i.e. D_A·D_B·L^{n−2}/(n−2)! from L_H^n = n!·det H;
  the memo labels this FROM MEMORY, and it is standard):
  - tr(H_λH_μ) = tr A² + 2Re(λμ̄) tr BB* + NλNμ tr C²;
  - so Q(H_λ, H_μ) = [(tr A)² − tr A²] + (Nλ + Nμ) tr A tr C + NλNμ[(tr C)² − tr C²] − 2 tr(BB*) Re(λμ̄) ✓.
- **The first three terms** are exactly the pole forms A, B, D after dividing by √(NλNμ). These are the subtractions item 4
  allows ✓.
- **"Every starting class" is right for a DILATION-INDEXED family.** One class per label λ means the family is one orbit. A linear
  combination Σc_j H^{(j)} is again one orbit, so the rank is ≤ 2 ✓.
  - Several families with labels (j, λ) would reach rank ≤ 2 dim_ℂ span{B_j} ≤ 2k². But those are not indexed by the dilation
    monoid, so they are outside item 4's comparison with R_K.
  - Say this in one line.
- **Scope.** O covers the scalar (central) one-sided action. Non-central λ-structures (§8(c)) would change K to K′ with the level,
  which T3(b) forbids. They are lam's classification ✓.

### The floors ✓, and the lead's uniformity question (U1)

- **Part A** (ideal-indexed comb, single-norm windows). The window has a constant norm, so every Sym²(ℍ) term, the archimedean
  term of R_K and the poles are one constant P on it. bb checked the three-line algebra:
  - divisor towers: t = 0.8ε(5) + 0.2ε(−5) − ε(3+4i), so max|ε| ≥ t/2 = log 5/10;
  - ℤ[√−5] at N = 9: weights 5/6 and 1/6, so the floor is log 3/6 ✓.
  - **These floors are uniform** in N, in c_N of either sign, in (a, b, c′), in |B|², and in ANY norm-dependent label scaling,
    which multiplies all window entries by one factor and is absorbed into P and c.
- **Part B** (norm-indexed, s = 2..6).
  - Symmetrising over ±s kills the primitive term, cos = ±1 ✓.
  - The annihilators are EXACT: bb recomputed Σw/s = Σws = 0 in rationals for all four.
  - The ℚ(i) floor recomputes to 0.30967.
  - bb's own Dirichlet-inverse sieve reproduces the EP5 coefficients b(4, 9, 16, 25, 36) = 2 log 2, 6 log 3, 2 log 2, log 5,
    −4 log 2 − 4 log 3 ✓.
- **U1 (required wording).** Part B uses several norms, so it is uniform only in the canonical Weil normalisation e_α = D_α/√N(α).
  - A free per-norm label weight would fit any five values, giving floor 0. That weight is K1-excluded, exactly as in SQ-1 tower
    Q2.
  - State this, and state Part A's stronger uniformity.
- **The codim-k nit.** ρ_k = (4^k − 3.2^k)/(7.2^k − 3.2^k) ∈ (0, 1) for every k, so the coefficient sum is
  1 + (1 − ρ_k) + ρ_k = 2, and the floor is t/2 = log 5/10 for ALL k, not t/2.4.
  - The certified 0.1341 is a valid lower bound, as pre-registered, but not sharp. Optional.
- **Scope.** The floors are for the class-level comb target (Lemma H's T; Z5 M1). As in SQ-1 R1, a smeared-window target is not
  covered by them. F2 below covers it structurally.

### F2 (recommended strengthening): the NO does not need the floors

- At every divisor level, the admissible Gram G_N = c_N·(primitive, rank ≤ 2) + Sym²(ℍ)-part (span{u, v} with u = N^{−1/2} and
  v = N^{1/2}, rank ≤ 2) has **rank ≤ 4** on every finite label set.
- Pointwise limits keep rank ≤ 4. Smearing is linear, so the smeared level Grams also have rank ≤ 4.
- −R_K has infinite rank on every window: Lemma W, whose proof (independent exponentials ĝ(ρ)) carries over to ζ_K verbatim.
- So no divisor λ-tower converges pointwise to −R_K, for class-level and smeared targets alike, in every normalisation.
  - The floors then QUANTIFY this on fixed windows.
  - The codim-k graph tower (unbounded rank) is the one case where the floor, uniform in k, is the actual argument ✓.

### F1 (required): S4's "EP5 target" floors are mislabelled

- Part A3 and §7 call 0.183 (N = 9) and 0.061 (N = 81) EP5-target floors. They use T_K = Λ_K((β))N^{−1/2}: **ζ_{ℚ(√−5)}'s ideal
  comb restricted to principal labels**, not EP5's.
- EP5 has no ideal structure. AMEND A1 says so itself.
- The only EP5-target floor is the norm-indexed **1.163**.
- Relabel A3 as "ζ_{ℚ(√−5)} ideal comb on End(E) labels" and keep 1.163 as the EP5 floor. S4's conclusion is unchanged: both
  targets fail at (iii), with no separation.

### Also checked ✓

- **Theorem G.** The primitive Gram −2Re(αβ̄) has rank 2 and matches bb's T2 / cal ✓. **Lemma U** (ideal-indexed means the
  primitive part is 0) ✓, same as cal U.
- **Theorem Ar.** On E × E, 4³ ≠ deg[2] = 16, so every symmetric canonical triple product vanishes (= cal C). The constant twist
  L̂(c) gives c × the geometric Gram ✓ (= cal C′).
- **The YZ Thm 1.3 hypothesis** as quoted ("L_i nef with L_i big" on X) is GEOMETRIC bigness. So canonical Ĥ qualifies, and S2 is
  met for divisor towers, with an empty sign. This settles the open point in bb's REVIEW_SQ2_CAL.
- **Proposition Gk.** For codimension k ≥ 2 there is no arithmetic Hodge index on record (Beilinson's conjecture), so S2 FAILS ✓.
  The numbers N(α − β)^k are right.
- **§5 (T′).** Not load-bearing. "r_n = 0" needs H_g nondegenerate, i.e. B invertible; for singular B, r_n is bounded instead, and
  the conclusion is the same.
- **Proposition ψ.** "−2 cos arg π = −a_𝔭/√N𝔭" needs π = ψ_E(𝔭), the Grössencharacter generator (cal F2: for y² = x³ − x at
  (2+i) it is −1 + 2i). The memo's "up to the unit normalisation" covers it, but say "π = ψ_E(𝔭)".
- **Item 2** holds for every prime, bad ones included: choose α − β a generator of 𝔭. The "α ≡ Frob" phrasing is unnecessary.

## Required edits

1. **U1:** Part B is uniform in the Weil normalisation only (per-norm label weights are K1); Part A is uniform in any
   norm-dependent scaling.
2. **F1:** relabel the A3 floors (0.183, 0.061) as ζ_{ℚ(√−5)}'s ideal comb on principal labels; the EP5 floor is 1.163.
3. **Scope line:** the floors are for the class-level comb. Add F2 (rank ≤ 4 plus Lemma W) as the structural reason covering
   smeared targets.
4. **Wording:** "every starting class" means a dilation-indexed family (one orbit); π = ψ_E(𝔭) in Proposition ψ.
5. **Optional:** the codim-k floor sharpens to log 5/10 for all k.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 310ccfa2 (diffed against memo_pre_bb_f6a0a1b2.md); PASS

- **F1 ✓.** A3 is relabelled as ζ_{ℚ(√−5)}'s ideal comb on principal labels; EP5's only floor is 1.163 (§0, §4, §7).
- **F2 ✓.** Rank ≤ 4 plus Lemma W is stated as the structural reason, covering smeared targets (§0, §4).
- **U1 ✓.** Part A is uniform in norm-dependent scalings; Part B is uniform in the Weil normalisation only (K1).
- **(O) ✓, ψ ✓.** "One dilation-indexed orbit" and "central action only" are stated; π = ψ_E(𝔭) (−1 + 2i at (2+i)).
- **Codim-k ✓.** log 5/10 for all k, honestly labelled "bb's sharpening". It is PROVED for every k, since ρ_k ∈ (0, 1) trivially;
  the certified ball is the same number as the divisor-tower floor. The pre-registered 0.1341 is kept as a valid, looser bound.
- **Item 2 and the T′ caveat (singular B) ✓.**
- out/MD5SUMS.txt matches the files ✓. The PREREG, AMEND, scripts and outputs are unchanged.
