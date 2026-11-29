# REVIEW_SQ2_LAM: bb's review of track lam (SQ-2; KT81 + S1–S4 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq2/lam/MEMO.md **9c4f7805** (367 lines). bb read v1 97685215 to EOF, then the new §6 in full.
- No pre-edit copy of 97685215 was kept. bb confirmed from the section line map that §0–§5 sit at the same lines (§6 grew by 12
  lines, so §7 moved from :314 to :326), and spot-checked flagged lines in §3, §7 and §8 for identity.
- PREREG.md **15ff9fe4** (14:48:30), before every script and output (14:53 onward) ✓.
- out/lam_1c_postprocess.txt and out/lam_2_graph_gram.txt read.

## Verdict: NO CONFIRMED. Propositions A, B, C, D and F are correct. Prop C (the new one) checks line by line and is independently reproduced by bb's own PARI run. Three wording edits (L1–L3), one of them on the proposed CORE text. One governance nit (L4)

### Prop A ✓

- **(a) Transversality.** T Γ_α = {(v, αv)} and T Γ_β = {(v, βv)} on Lie E, and α ≠ β act differently in characteristic 0. So
  Γ_α·Γ_β = #ker(α − β) = N(α − β). Γ_α² = 0 by adjunction.
- **(b)–(c).** G = xyᵀ + yxᵀ − 2Re(zz*) has signature (1,3). The normalised kernel is |u − 1|²/|u|, u = α/β ✓; bb's T2 code and
  cal/ltower give the same.
- **(d).** Σ F(𝔠)N𝔠^{−s} = ζ_K(s − ½) + ζ_K(s + ½) − L(s + ½, ψ) − L(s + ½, ψ̄), termwise ✓, and F(O_K) = 0 ✓. The primitive part
  is −2|Σcψ(𝔞)|² ✓.
- **The local reading.** It uses ψ(𝔭) = the Grössencharacter generator, correctly; this is cal's F2 point, here done right.

### Prop B and Prop F ✓

- **Prop B.** [m] has degree m⁴ on E×E, and the triple products of symmetric classes scale by m⁶, so they vanish (= cal C).
- **Prop F.** Under the diagonal ψ_𝔞:
  - (ψ_𝔞 × ψ_𝔞)⁻¹Γ_α = ∪_{t∈E[ψ(𝔞)]}(Γ_α + (0,t)), which is ≡ N𝔞·Γ_α. The torsion-translate Pic⁰ parts sum to a torsion class
    and pair to 0.
  - deg ψ_𝔞 = N𝔞^d, so the (d+1)-fold products scale by N𝔞^{d+1} against N𝔞^d and vanish.
  - This is the right abstraction: it is cal's Theorem C with ψ_𝔞 in place of [2].
- **L3 (required wording).** §3.3 :161–163 has a garbled parenthetical ("2a_s + a_a = 2g+1 … forces a_s = g... only the
  combination with exactly g−... in short"). Replace it with the clean count:
  - a_s symmetric and a_a antisymmetric canonical divisor classes, with a_s + a_a = g + 1, scale by m^{2a_s + a_a} against
    deg[m] = m^{2g};
  - so a product survives iff a_a = 2, and that term is Néron–Tate (cal Remark).

### Prop C ✓ (the lead's main question; bb line by line, and independently computed)

- **Intersection of sections at a good prime 𝔓.** Translation by −Q is an automorphism of the smooth model, so
  (P̄·Q̄)_𝔓 = (P̄ − Q̄ · Ō)_𝔓 = v_𝔓(t(P − Q)) ✓.
- **Meeting only along 𝔭-power ratios.** Prime-to-𝔭 torsion (including 𝔭̄-power torsion at a split p) is étale at 𝔓 and injects.
  So P − Q ∈ Ê ⟺ P′ = Q′, which forces 𝔞′ = 𝔟′. Only 𝔭-power ratios meet ✓.
- **Lubin–Tate valuations.** For 𝔟 = 𝔞𝔭^k, P − Q is primitive 𝔭^{a+k}.
  - Ê is a formal O_𝔭-module of O_𝔭-height 1 at split (ordinary; [π̄] is an automorphism) and at inert (supersingular, Z_{p²})
    primes alike.
  - The Newton polygon of [π](T) = πT + … + (unit)T^q, with the middle coefficients divisible by π, gives
    v = 1/(q^{n−1}(q − 1)) ✓.
- **The count.** φ(𝔞′)φ(𝔭^a)φ(𝔭^{a+k}) pairs. Each contributes [L′:L]·log N𝔭/(q^{a+k−1}(q−1)) after Σ_𝔓 e_𝔓 f_𝔓 = [L′:L] ✓.
  The φ(𝔭^{a+k}) cancels, giving **φ_K(𝔞) log N𝔭** ✓.
- **Base change.** The pullback of T_𝔞 to the smooth model over O_{L′} is Σ P̄_i: a flat Cartier divisor with no vertical part ✓.
- **The ℤ-conversion ✓, re-derived by bb.**
  - x^*D_𝔞 = T_𝔞 with deg x = 2 gives (D·D′)_{ℙ¹} = ½(T·T′)_E.
  - ℤ → ℤ[i] multiplies by 2, and log N𝔭 = 2 log p for inert p.
  - So v_p(Res) = φ_K((m))/2. The gp script's own "predicted" column was wrong and is honestly superseded.
- **bb's independent PARI run** (own script, scratch directory/lam/bb_lam.gp: primitive division polynomials by Möbius over elldivpol;
  homogeneous resultants):

| pair | odd part | v₂ |
|---|---|---|
| (3,9) | 3⁴ | 144 |
| (3,7) | 1 | 96 |
| (3,21) | 7⁴ | 768 |
| (7,21) | 3²⁴ | 4608 |
| (9,27) | 3³⁶ | 11664 |
| (3,11) | 1 | 240 |
| (7,9) | 1 | 864 |

  - Every row equals the memo's. v₂ = deg·deg every time.
  - The bad-prime pattern is consistent with additive reduction at (1+i): the odd torsion lies off the identity component. It is
    outside Prop C's hypotheses and not load-bearing, because Prop D bounds the bad fibres.
- **L1 (required wording; dilation law).** :196 says the normalised finite part is "a function of 𝔞/𝔟: the DILATION LAW holds
  exactly", and table §3.7 says "EXACT".
  - But the first step (𝔭 ∤ 𝔞) carries W2's defect (1 − N𝔭^{−1})^{−1/2}, which depends on the base point 𝔞. So the law is exact
    only on pairs with 𝔭 | 𝔞.
  - Say so, as W2 §3 did.
  - It is also worth recording that the normalisation N𝔞^{−1/2} in place of φ_K^{−1/2} gives the weight φ_K(𝔞)/N𝔞: exactly the
    record's Habiro rule r = φ(m)/m (sq1/habiro R0), transposed to ζ_K.

### Prop D ✓

- **Faltings–Hriljac with good reduction everywhere.** (P̂ − Ô)·(Q̂ − Ô) = −2⟨P, Q⟩_NT = 0 for torsion sections ✓.
- **P̂² = Ô².** By adjunction P̂² = −deg P*ω̂. ω is the translation-invariant differential with a translation-invariant
  (flat) metric, so P*ω̂ ≅ O*ω̂ ✓.
- **Hence** P̂·Ô = P̂·Q̂ = Ô²: the Gram is Ô²·J, and T̂_𝔞 ≡ φ_K(𝔞)Ô, rank 1 ✓. With bad fibres, rank ≤ 1 + #non-identity
  components, a bound independent of the labels ✓.
- **The mirror corollary** is right as stated, with "minus bad-prime terms" when the reduction is not good everywhere. It agrees
  with cal Theorem V.

### Classification (§2) and S2

- **The classification is CITED-READ by the track.** bb did not read Borger, Borger–de Smit, Gurney or Borger–Gurney.
  - The one-line genus-1 non-existence over ℤ[1/M] is re-derived: an inert p has no element of norm p, and End = ℤ has none for
    any p ✓.
- **S2 for codim ≥ 2.** It is an open conjecture (Gillet–Soulé; ltower says Beilinson). The same conclusion: S2 fails for k ≥ 2.

### §6, the new S3/S4 table (9c4f7805) ✓

- It is consistent with cal and ltower:
  - End(E)-only targets EP5 and fails at named steps (S1, Thm B), so **S4 is MET**.
  - The isogeny-class family targets ζ_{ℚ(√−5)} and fails at the same steps: no separation, so closure rule (i) is not met and
    item 6 fails.
  - The torsion family can only target ζ_K (EP5's partial prime side is not producible) and fails at Prop D.
- The S3 column ("the trivial character = ℍ for graphs; = the Λ_K finite part for the torsion family, which the mirror cancels")
  is the right answer.

### L2 (required; the proposed CORE wording, §7 :345–349): "the metrics fixed by the geometry are the λ-invariant ones" is a K1 stance, not a theorem

- On E, the Arakelov (admissible) metric is translation-invariant, so it coincides with the canonical one ✓.
- On ℙ¹_ℤ, the Fubini–Study / Arakelov-admissible metric (W2's choice) is geometry-natural and NOT λ-invariant under x ↦ x^p. It
  gives W2's rank-≤ 2 mirror, not 0.
- **Proposed wording.** "λ-classes (SQ-2 lam): with the λ-invariant (canonical) metrics, λ-invariance annihilates every arithmetic
  intersection number of λ-eigenclasses (Prop F); the derived prime side Λ_K exists on the CM torsion family (Prop C, Lubin–Tate,
  good primes) and is cancelled by Faltings–Hriljac (Prop D), as Λ is on the cyclotomic family with Fubini–Study metrics (W2 §5.1);
  no λ-class carries a signed pairing with ζ or ζ_K content."

### L4 (governance nit)

- 97685215 was overwritten without a pre-edit copy. Team practice is MEMO_pre_*.md, and bb could verify "only §6 changed" by line
  map only.
- Keep pre-edit copies.

## Required edits

1. **L1:** the dilation law in Prop C is exact only when 𝔭 | 𝔞. The first step carries (1 − N𝔭^{−1})^{−1/2}; fix :196 and the
   §3.7 table. Optionally note the N^{−1/2} normalisation = the Habiro rule φ_K/N.
2. **L2:** the CORE wording as above: the λ-invariant metrics as the K1 choice, not "the metrics fixed by the geometry"; Fubini–Study
   for W2.
3. **L3:** the §3.3 garbled parenthetical becomes the a_s/a_a count.
4. **L4:** keep a pre-edit copy for every revision.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 73246f34 (diffed against MEMO_pre_bb_9c4f7805.md); PASS

- **L1 ✓** (:198–201 and the §3.7 table). The law is exact only for 𝔭 | 𝔞, with the first-step defect, as W2 §3 had. The N^{−1/2}
  normalisation is noted as the Habiro rule φ_K/N.
- **L2 ✓.** bb's CORE wording is verbatim in §7. The K1-stance sentence is in §0 item 6 and in Prop F, with Fubini–Study on ℙ¹_ℤ as
  the counterexample.
- **L3 ✓.** The a_s/a_a count is clean and survives iff a_a = 2, which is Néron–Tate.
- **L4 ✓.** The revision record is in §8, with the pre-edit copy kept from 9c4f7805 on.
- No other lines changed.
