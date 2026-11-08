# MEMO: track kun (SQ-2 extension). Codimension ≥ 2 arithmetic Hodge index on abelian schemes, and the canonical Gram of the codim-k graph tower

2026-11-05. Theory with exact and certified (Arb) checks. AI work, unaudited. conjecture1_proved = False; nothing here is progress on RH.
PREREG.md md5 c7eb56e5a2dc20dc1f06809dd3cc69fb (written before the literature read and before any computation; unchanged). Binding:
sq2/RULES.md eac63f88, sq2/PLAN.md v2.1 (28d27d8d) §3 (KT81 + S1–S4, T3; IN FORCE) and §5 (this track); GATE_SQ2.md cca31e4a.
Inputs: ltower/MEMO.md 310ccfa2 (Prop. Gk), cal/MEMO.md (Theorem C), cm/MEMO.md (model K′ = K(E[12])). Labels as in RULES.md.

## 0. Verdict (one paragraph)

(1) Survey (§2, all CITED-READ): no arithmetic Hodge index theorem for cycles of codimension p ≥ 2 exists on any arithmetic variety,
abelian schemes included. Gillet–Soulé's Conjecture A_p(X, ρ) (hard Lefschetz (i) + Hodge index (ii) on arithmetic Chow groups) is
known for p = 0, for arithmetic surfaces (Faltings–Hriljac), for part (ii) in codimension one in any dimension (Moriwaki 1996; adelic
form Yuan–Zhang), and for ℙ^n_{O_F} with the Fubini–Study metric (Künnemann 1995 Thm 4.1, because ℙ^n has no homologically trivial
cycles). For abelian schemes Künnemann 1995 Thm 5.1 REDUCES A_p(A, ρ) to three conjectures — Beilinson's B_{k−1}(A) on H^{p,p},
Künnemann's C_k(A) (Beauville decomposition vs. the filtration F), and D_p(A, ρ) (positivity of cubical heights of homologically trivial
cycles = Beilinson–Bloch positivity) — proving only D_1 (Néron–Tate); Künnemann 2001 gives the height pairing's EXISTENCE on abelian
varieties, no sign; Zhang 2010 §5.3 restates the index conjecture as a conjecture; Zhang's codim-2 index theorem (1001.4788) is for
function fields of characteristic 0 and says number fields need the Gillet–Soulé conjecture; Gao–Zhang 2024/26 prove GENERIC positivity
for Gross–Schoen/Ceresa cycles by a different mechanism (an adelic line bundle on moduli) and write "little is known"; Gu (Sept/Oct 2026)
states positivity of Fourier-type Beilinson–Bloch heights as Conjecture 1.1, "would follow from the arithmetic standard conjecture of
Hodge type". PREREG P2 CONFIRMED. (2) Applicability (§3): the codim-k graph classes Γ_{[α]} ⊂ E^k × E^k are complete intersections of k
symmetric canonical divisors, hence Beauville weight 0 (geometrically and arithmetically); no unconditional theorem applies (S2 FAILS
for k ≥ 2, as ltower found), and the conditional one (Künnemann Thm 5.1) needs B and C even on the weight-0 part. (3) The lead's prior is
CONFIRMED and PROVED (Theorem K, §4): with the canonical (cubical) metrics and the canonical polarisation Ĥ, EVERY entry of the level
Gram deg(Γ̂_{[α]} · Γ̂_{[β]} · Ĥ) is 0, for all α, β, all k, pole-plane entries included — it is cal Theorem C with n = 2k (a product of
2k+1 symmetric canonical line bundles), and in Beauville-weight form the rule "deg(Π x_i) = 0 unless Σ weights = 2" (Zhang 2010 p. 83
for the height pairing; here for the full canonical arithmetic product). So whatever sign theorem may one day exist, on this span it
holds with equality: the sign is free and EMPTY, exactly as in codimension 1. The only non-zero canonical numbers on E^{2k} carry total
weight 2: a constant twist Ĥ(c) (c × the geometric Gram N(α − β)^k, a K1-choice), two Pic⁰/homologically-trivial factors (Néron–Tate /
Beilinson–Bloch heights: Mordell–Weil data), or one weight-2 analytic class (a chosen form); none is prime data. (4) Convergence (§5):
the admissible level Gram is pole-plane-only (c = 0) or c × geometric (c > 0); CERTIFIED floors: ideal comb (log 5)/10 = 0.16094 on
{1} × {N(β) = 25} ⊂ ℤ[i] (both cases, all k), (log 7)/14 (ℚ(√−3)); norm-indexed (T3's R_K) s = 2..6: ≥ 0.30967 (ζ_{ℚ(i)}), 0.28492
(ζ_{ℚ(√−3)}), 0.28665 (ζ_{ℚ(√−5)}), 1.16299 (EP5). No level converges pointwise to −R_K. (5) S4 (§6): on ℚ(√−5) both targets (EP5 via
End(E), ζ_{ℚ(√−5)} via the isogeny class) have canonical Gram 0 and fail at the same step (iii): target-blind, item 6 FAILS, a
calibration fact. VERDICT against KT81 + S1–S4: NO at item 4 (Gram 0 or c·geometric; no convergence), S2 not met for k ≥ 2 and vacuous
if it were, S1 fails (content N(α−β)^k = ψ_E-data plus degrees), item 6 fails; S3 answered. What is missing (§8): both an unconditional
codim-≥2 arithmetic Hodge index theorem (would need B, C, D, all open) AND a non-vanishing canonical object for it to act on — the
second is the decisive one and is not a conjecture but a theorem (K) against the design.

## 1. Sources

CITED-READ (this session; location given):
- Künnemann, "Some remarks on the arithmetic Hodge index conjecture", Compositio Math. 99 (1995) 109–128, Numdam
  CM_1995__99_2_109_0 (full text read via the PDF): Conjecture A_p(X, ρ) (Gillet–Soulé) p. 114–115; status p. 115 ("Gillet and Soulé
  have shown in [7] that the conjecture holds when p = 0 or when X is an arithmetic surface. In the second case, the conjecture is a
  consequence of the Hodge index theorem of Faltings and Hriljac. Moriwaki has shown in [11] that part ii) holds in general in
  codimension one."); Prop. 3.1 (reduction to Arakelov Chow groups) p. 115; Beilinson's Conjecture B_p(X) p. 117; Thm 4.1 (ℙ^n) p. 117
  and p. 110 ("As there are no homologically trivial cycles on ℙ^n, it is possible to prove A_p(ℙ^n, O(1)). The situation is more
  difficult for abelian schemes"); §5 abelian schemes p. 123–127: translation-invariant Kähler metric, decomposition (29) from [10, Sect.
  8], Conjecture C (p. 123), cubical metric and cubical height (p. 123–124, normalized Green currents (30)–(31)), Conjecture D_p(A, ρ)
  (p. 124: positivity of the cubical height for every homologically trivial Z with non-zero class), Thm 5.1 (p. 124: "B_{k−1}(A), C_k(A),
  k ∈ {p, g+1−p}, and D_p(A, ρ) imply A_p(A, ρ)"; proof p. 124–126: part (i) "from [10, Sect. 12] follows from B_{p−1}, B_{g−p}, C_p,
  C_{g+1−p}"; the decomposition into (33) and (34) = CH^p(R^{2p−1}(A/S)), "For elements in (33), we can proceed along the same lines as
  in the proof of Theorem 4.1. For x in (34), our claim will follow from D_p(A, ρ)"), Prop. 5.2 (p. 126–128: D_1(A, ρ) holds, via
  Néron–Tate). Exact sequence of Arakelov Chow groups (4) p. 113 (CH^{p,p−1} → H^{p−1,p−1}(harmonic) → ĈH^p_Ar → CH^p → 0).
- Künnemann, "Height pairings for algebraic cycles on abelian varieties", Ann. Sci. ENS 34 (2001) 503–523, Numdam
  ASENS_2001_4_34_4_503_0: abstract and §0 (unconditional construction of ⟨,⟩: CH^p(A_K)⁰ × CH^{dim+1−p}(A_K)⁰ → ℝ), Thm 1.6 / Cor. 1.7
  (p. 507). No positivity statement anywhere in the paper.
- Zhang, "Gross–Schoen cycles and dualising sheaves", arXiv 0812.0371 (Invent. 2010), §5.3 p. 82–84: "The index conjecture of
  Gillet–Soulé says (−1)^p⟨x, L^{g+1−2p}x⟩ > 0, 0 ≠ x ∈ Ch^p(X)^{00}_ℚ" (a conjecture); "By the projection formula ⟨k_*x, y⟩ = ⟨x, k^*y⟩
  we see that Ch^p_s(A)⁰ are perpendicular to Ch^q_t(A)⁰ unless p + q = g + 1, s + t = 2"; Conj. 1.4.1 p. 10 ("Grothendieck,
  Gillet–Soulé ... true in case of the function field of characteristic 0 and hyperelliptic case"); Conj. 2.4.1–2.4.2 p. 35.
- Zhang, "Positivity of heights of codimension 2 cycles over function field of characteristic 0", arXiv 1001.4788: Thm 1 (function
  field of char 0, dim X ≥ 4, z ∈ Ch²); Remark 2: "The same proof holds for varieties over number field ... provided the Hodge index
  conjecture of Grothendieck and Gillet–Soulé for codimension 2 cycles."
- Gu, "The Beilinson–Bloch heights of generalized Ceresa cycles", arXiv 2609.33223v2 (Oct 2026): Conj. 1.1 (h_{BB,F}(Ce(V)) ≥ 0),
  "This conjecture would follow from the arithmetic standard conjecture of Hodge type; see Corollary 5.4"; Prop. 5.2 proof (functoriality
  under [n]: n^{2q−s}⟨x_s, y_t⟩ = n^{2q−2+t}⟨x_s, y_t⟩, pairing vanishes unless s + t = 2); Cor. 5.4 ("the arithmetic standard
  conjecture of Hodge type predicts h_{BB,Lef}(u) ≥ 0 for u ∈ P^r_1(A)"); Remark 1.9 (Beauville's conjectures Ch^q_s = 0 for s < 0).
- Gao–Zhang, "Rank of normal functions and Betti strata", arXiv 2601.11805v2: §1.1 ("They conjectured the positivity of their heights
  ... Little is known in this context. Recently in [GZ24], we proved the generic positivity of the heights of the Gross–Schoen cycles and
  the Ceresa cycles"; the arithmetic part "requires the construction of an adelic line bundle over the base ... confined to the
  Gross–Schoen and Ceresa cycles").
- Abboud, arXiv 2503.14099v2 (2025): local arithmetic Hodge index for metrised LINE BUNDLES (Thm B, 4.1); codimension one only.
- (via cal/ltower, CITED-READ there) Yuan–Zhang 1304.3538: Thm 1.1/1.3 (codim 1), Example/Remark 1.4(3) (canonical products vanish),
  projection formula p. 18/28.
CITED-RECORD: sq2/cal/MEMO.md §3 Theorem C and Cor. C1 (the n = k case of §4 below); sq2/ltower/MEMO.md §3 Prop. Gk (Γ_{[α]}·Γ_{[β]} =
N(α−β)^k, Γ_{[α]}·[E^k × 0] = 1, Γ_{[α]}·[0 × E^k] = N(α)^k) and §4 (the k-uniform floor (log 5)/10 and the norm-indexed floors);
sq2/cm/MEMO.md (K′ = K(E[12]), good reduction everywhere); sq1/growth §6.4 Lemma W.
NOT READ (paywalled; cited only as recalled in Künnemann 1995): Künnemann, Math. Ann. 300 (1994) 365–392 [10]; Gillet–Soulé, PSPM 55
(1994) [7]; Moriwaki 1996 [11]. Their statements are used only through the verbatim recalls quoted above.
FROM MEMORY (not load-bearing): Beauville's decomposition CH^p(A)_ℚ = ⊕_s CH^p_(s) with [n]^* = n^{2p−s} (Beauville 1986); Gillet–Soulé
1990 Thm 4.4.3 (f^* is a ring homomorphism on ĈH(·)_ℚ) — used only in the general rule K2, not in K1; Moret-Bailly cubical metrics.

## 2. Survey: what is proved, with hypotheses (task 1)

Notation (Künnemann 1995 p. 112–115): X regular, projective and flat over Spec ℤ, pure absolute dimension n+1; ĈH^p(X)_ℝ the
Gillet–Soulé arithmetic Chow group; ρ an ample line bundle with a positive hermitian metric; L_ρ the arithmetic Lefschetz operator.
- **T1 (Gillet–Soulé Conjecture A_p(X, ρ); CONJECTURE).** For 2p ≤ n+1: (i) L^{n+1−2p}: ĈH^p → ĈH^{n+1−p} is an isomorphism; (ii) for
  primitive x ≠ 0 (L^{n+2−2p}x = 0), (−1)^p deg(x · L^{n+1−2p} x) > 0. Known: p = 0; arithmetic surfaces (Faltings–Hriljac); part (ii)
  in codimension ONE for all n (Moriwaki 1996; adelic version Yuan–Zhang Thm 1.1/1.3). (p. 115.)
- **T2 (Künnemann 1995 Thm 4.1; THEOREM).** A_p(ℙ^n_{O_F}, O(1)) holds for all p with the Fubini–Study metric. The proof uses that ℙ^n
  has no homologically trivial cycles and Beilinson's B_p for Grassmannians (Lemma 4.2). Not an abelian scheme; irrelevant to CM towers
  (toric, ζ-blind: M1 §30).
- **T3 (Künnemann 1995 §5, Thm 5.1; CONDITIONAL).** A an abelian scheme over S = Spec O_F of relative dimension g, A(ℂ) with an
  F_∞-invariant translation-invariant Kähler metric, ρ ample symmetric rigidified with the CUBICAL metric. Then B_{k−1}(A), C_k(A),
  k ∈ {p, g+1−p}, and D_p(A, ρ) imply A_p(A, ρ). Here B is Beilinson's conjecture H^{p,p}(X_ℝ) = Im(ρ⊗ℝ) ⊕ Im(cl⊗ℝ); C relates the
  Beauville-type decomposition (29) of the Arakelov Chow group to the filtration F; D_p is the positivity of the cubical height of every
  homologically trivial cycle with non-zero class — i.e. Beilinson–Bloch positivity in codimension p. Proved: D_1 (Prop. 5.2, Néron–Tate).
  For p ≥ 2 all three inputs are open. The Lefschetz part (i) is itself conditional on B and C ([10, Sect. 12], as recalled p. 124).
- **T4 (Künnemann 2001 Thm 1.6 / Cor. 1.7; THEOREM).** For every abelian variety over a number field the Beilinson–Bloch height pairing
  CH^p(A)⁰_ℚ × CH^{dim A+1−p}(A)⁰_ℚ → ℝ exists (projective regular models with semi-stable reduction; cycles on degenerate fibres). No
  sign statement.
- **T5 (Zhang 2010 §5.3; CONJECTURE + an elementary THEOREM).** The index conjecture (−1)^p⟨x, L^{g+1−2p}x⟩ > 0 on primitive
  homologically trivial classes is stated as a conjecture; the projection formula gives the Beauville-weight orthogonality: Ch^p_s(A)⁰ ⊥
  Ch^q_t(A)⁰ unless p + q = g + 1 and s + t = 2 (THEOREM; the same argument as §4 K2 below, for the height pairing).
- **T6 (Zhang 1001.4788 Thm 1; THEOREM, function fields only).** Codimension-2 Hodge index for heights over a function field of
  characteristic 0, from the classical Hodge index theorem; over number fields it needs the Gillet–Soulé conjecture (Remark 2).
- **T7 (Gao–Zhang 2024/2026; THEOREM, generic).** Generic positivity (and Northcott) of the Beilinson–Bloch heights of Gross–Schoen and
  Ceresa cycles over moduli of curves, via an adelic line bundle on the base with semi-positive curvature, not via a Hodge index theorem
  on the fibre; "confined to the Gross–Schoen and Ceresa cycles".
- **T8 (Gu 2026; CONJECTURE).** Positivity of the Fourier-type Beilinson–Bloch height of generalized Ceresa cycles on abelian varieties,
  Conj. 1.1, "would follow from the arithmetic standard conjecture of Hodge type" (Cor. 5.4) — i.e. as of October 2026 the arithmetic
  Hodge-type conjecture for abelian varieties in codimension ≥ 2 is still a conjecture in the literature.
- **T9 (Abboud 2025).** Codimension one (line bundles), quasi-projective setting.
Conclusion of the survey: there is NO theorem giving the sign of deg(x · y · Ĥ^{d−2p}) on a primitive part of ĈH^p for p ≥ 2 on an
abelian scheme over O_K (or on any arithmetic variety other than ℙ^n/Grassmannian-type ones with no homologically trivial cycles); the
abelian-scheme case is reduced (Künnemann) to Beilinson's B, Künnemann's C and Beilinson–Bloch positivity D, all open for p ≥ 2.
PREREG P2 CONFIRMED.

## 3. Applicability to the codim-k graph classes (task 2, first half)

Ambient, classes, polarisation (fixed by the geometry; PREREG §Objects): A = E^k × E^k = E^{2k} over S = Spec O_{K′}, K′ = K(E[12])
with good reduction everywhere (cm/MEMO.md; S2 precision: one abelian scheme, regular, projective); relative dimension g = 2k,
absolute dimension 2k+1; classes Γ_{[α]} = {(x, αx)} = φ_α^{−1}(0), φ_α(x, y) = y − αx, of codimension p = k; pole classes [E^k × 0],
[0 × E^k]; polarisation Ĥ = Σ_{j=1}^{2k} pr_j^* Ô(0_E) (product principal polarisation, symmetric, ample, cubical metric), or any
symmetric canonical ample class.
**Lemma A (PROVED).** Γ_{[α]} = ∩_{i=1}^k D_{α,i}, D_{α,i} := (pr_i ∘ φ_α)^* O_E(0) = {y_i = (αx)_i}, a transversal complete intersection
of k divisors, each the pullback of the symmetric bundle O_E(0) under a surjective homomorphism E^{2k} → E (hence symmetric, and
carrying THE canonical metric by pullback compatibility, cal §2). Proof: {0} = ∩ pr_i^{−1}(0) ⊂ E^k is a transversal intersection of k
divisors and φ_α is smooth (a surjective homomorphism of abelian schemes), so the pullbacks meet transversally in φ_α^{−1}(0). The pole
classes are the same construction with φ = pr_{E^k} on either factor. The polarisation Ĥ is a sum of such divisors.
**Lemma B (Beauville weight 0; PROVED).** Arithmetically: Γ̂_{[α]} := Π_i D̂_{α,i} ∈ ĈH^k(A)_ℚ satisfies [n]^* Γ̂_{[α]} = n^{2k} Γ̂_{[α]}
for all n ≥ 1, because [n]^* D̂_{α,i} = n² D̂_{α,i} (definition of the canonical metric, [n] commuting with pr_i ∘ φ_α) and pullback is
multiplicative (adelic products: YZ; Gillet–Soulé ĈH_ℚ: f^* a ring homomorphism). Geometrically: [n]^{−1}Γ_{[α]} = ∪_{t ∈ A[n]/Γ[n]}
(Γ_{[α]} + t), n^{4k}/n^{2k} = n^{2k} translates, and translation by a torsion point acts trivially on CH^*(A)_ℚ (t_a^*[N]^* = [N]^*
with [N]^* invertible on CH_ℚ), so [n]^*[Γ_{[α]}] = n^{2k}[Γ_{[α]}] in CH^k(A_{K′})_ℚ: Γ_{[α]} ∈ CH^k_(0). Uniqueness of the weight-0
lift: in Künnemann's Arakelov Chow group (harmonic = translation-invariant forms, exact sequence (4) p. 113) two weight-0 lifts differ
by a(η) with η a translation-invariant (k−1, k−1)-form, on which [n]^* = n^{2k−2}; eigenvalue n^{2k} forces a(η) = 0. [bb Q1, scope of this uniqueness: it holds for lifts of the SAME class in CH^k(𝒜)_ℚ (a(η) has
eigenvalue n^{2k−2} ≠ n^{2k}); it does not cover lifts differing by VERTICAL cycles, since excluding a weight-0 vertical piece would need
fibre-weight non-negativity, which is conjectural; such lifts are K1-choices that enter only in total weight 2 (log p × geometric
numbers, cal F3), so the verdict is unaffected.] Γ̂_{[α]} lies in
the Arakelov Chow group (its curvature form is a product of translation-invariant Chern forms). So Γ̂_{[α]} IS the canonical lift, the
lead's "graph classes in the weight-0 Beauville component": CONFIRMED (exact bookkeeping of all exponents for k ≤ 7, n ≤ 5:
out/kun_floor.json "exact_scaling").
**Applicability verdict.** The classes are weight-0 elements of ĈH^k(A), k ≥ 2 (not homologically trivial, so Künnemann's D_p does not
even concern them). The only statement on record that would give their sign is Künnemann Thm 5.1, part (ii) on the component (33),
"along the same lines as Theorem 4.1", which needs B_{k−1}(A), C_k(A) (and B_{g+1−k−1}, C_{g+1−k}) — open conjectures. No unconditional
theorem applies: S2 FAILS for k ≥ 2 (ltower's finding confirmed at source, with the precise missing inputs named). And by §4 the
question is moot: the form the theorem would govern is identically 0 on the span.

## 4. Theorem K: the canonical arithmetic Gram (task 2, second half; PREREG P1)

**Theorem K1 (PROVED; = cal Theorem C with n = 2k).** For all α, β ∈ O_K, all k ≥ 1, and every symmetric canonical Ĥ on E^{2k}/O_{K′}:
   G_k(α, β) := deg(Γ̂_{[α]} · Γ̂_{[β]} · Ĥ) = (D̂_{α,1} ⋯ D̂_{α,k} · D̂_{β,1} ⋯ D̂_{β,k} · Ĥ) = 0,
and likewise deg(Γ̂_{[α]} · [E^k × 0]^ · Ĥ) = deg(Γ̂_{[α]} · [0 × E^k]^ · Ĥ) = deg([E^k × 0]^ · [0 × E^k]^ · Ĥ) = 0 (pole plane).
Proof. Each is an arithmetic intersection number of 2k+1 symmetric line bundles with canonical adelic metrics on the abelian variety
E^{2k}_{K′} of dimension n = 2k; with f = [2]: f^*L̂_i = L̂_i^4 and the projection formula (f^*L̂_0 ⋯ f^*L̂_n) = deg(f)(L̂_0 ⋯ L̂_n) =
4^{2k}(L̂_0 ⋯ L̂_n) give 4^{2k} G = 4^{2k+1} G, so G = 0 (cal Theorem C; YZ Example 1.4(3), projection formula YZ p. 18/28). QED.
**Theorem K2 (Beauville-weight form; PROVED from the projection formula; the only extra input is that [n]^* is a ring homomorphism on
ĈH(A)_ℚ, FROM MEMORY GS 4.4.3, non-load-bearing: K1 suffices for the verdict).** Let x_i ∈ ĈH^{p_i}(A)_ℚ with [n]^* x_i = n^{2p_i − s_i} x_i
and Σ p_i = 2k+1. Then deg(Π x_i) = 0 unless Σ s_i = 2. Proof: deg([n]^* z) = deg([n]_*[n]^* z) = n^{4k} deg z for z ∈ ĈH^{2k+1}(A)
(π ∘ [n] = π; [n] finite flat of degree n^{4k}), while [n]^* Π x_i = n^{2(2k+1) − Σ s_i} Π x_i; so (n^{2 − Σ s_i} − 1) deg(Π x_i) = 0. QED.
This is Zhang 2010 p. 83 / Gu Prop. 5.2 (s + t = 2 for the height pairing of two homologically trivial classes, weights 1 + 1) extended
to the whole canonical ring. Reading: the graph tower has total weight 0 + 0 + 0 = 0 ≠ 2 ⇒ Gram 0 (K1 again). The non-zero canonical
numbers on E^{2k} are exactly those of total weight 2: (a) one factor π^*O(c) (weight 2 in ĈH^1: a constant twist of Ĥ or of a label
class) — gives c × the GEOMETRIC number; (b) two weight-1 factors (Pic⁰ classes with the Néron–Tate metric, or homologically trivial
cycles with admissible extensions) — Néron–Tate / Beilinson–Bloch heights, Mordell–Weil data; (c) one weight-2 analytic class a(η), η a
chosen translation-invariant form — a K1-choice. None of (a)–(c) is prime data, and none is forced by the geometry.
**Corollary K3 (the admissible level Gram).** With the constant twist Ĥ(c) = Ĥ ⊗ π^*O(c), c ≥ 0 (the only positive rescaling K1 allows):
G_k^{(c)}(α, β) = c · [K′ : ℚ]-normalised · (Γ_{[α]} · Γ_{[β]}) = c′ · N(α − β)^k, c′ ≥ 0, and the pole entries c′ · 1, c′ · N(α)^k: the
arithmetic Gram is c′ × the geometric Gram of ltower Prop. Gk, with no archimedean kernel (no 2 Re ψ(½ + ir), T3/K1 as in ltower §7).
Sign: the geometric form on the span has the Hodge–Riemann sign on its primitive part (ltower), but on the CANONICAL arithmetic form the
whole span is in the radical: the primitive part of the λ-span pairs to 0 with everything. S2's "sign from a theorem" is vacuous here
even if a theorem existed (PREREG P3 CONFIRMED).
Remark (what a non-zero codim-k Gram would need). By K2, any non-vanishing arithmetic pairing of the graph classes must inject weight 2
by hand: either a constant (a) — then the Gram is c′ N(α−β)^k, ψ_E-data (PREREG P6) — or Pic⁰/torsion-translate data (b), whose
Néron–Tate contribution on torsion is 0 (ltower tower (C)) and on non-torsion points is Mordell–Weil data, or a chosen form (c). In all
three the prime side Λ_K(𝔭) never appears: the finite-place contributions cancel against the canonical archimedean ones in every
canonical total (the canonical-height mirror, GATE_SQ2 §2 item 2), and this memo shows the mirror persists in every codimension.

## 5. Convergence: certified floors (scripts/kun_floor.py, out/kun_floor.json; PREREG P4)

Admissible level Gram at the entries (1, β) (KT81 item 4, Lemma H′): G_N(1, β) = P_N(N(β)) + c_N Ĝ(1, β) with P_N ∈ span{N^{−1/2},
N^{1/2}} on the labels and Ĝ = 0 (canonical) or (|β| + |β|^{−1} − 2 cos arg β)^k (twisted, ltower Prop. Gk). All floors are lower bounds
on max|G_N − T| over the window, uniform in N, c_N, (a_N, b_N, c′_N) and k.
Part A (ideal-indexed comb T_K; single-norm windows, where the pole plane is one constant P, and for c = 0 the whole Gram is):
  ℤ[i], {1} × {N(β) = 25}: T(1, 5) = 0 ((5) = (2+i)(2−i)), T(1, 3+4i) = (log 5)/5 ((2+i)² = 3+4i): max|ε| ≥ (log 5)/10 ∈
  [0.160943791243410037460075933323 ± 3.82e−31]; for c > 0 ltower's k-uniform argument gives the same (log 5)/10 (CITED-RECORD, §4 A1).
  ℤ[ω], N = 49: (log 7)/14 ∈ [0.138993582075379521793239481675 ± 4.88e−31]. ℤ[√−5] (ζ_{ℚ(√−5)}'s ideal comb on principal labels):
  N = 9: (log 3)/6 ∈ [0.18310204811135161523 ± 4.21e−31]; N = 81: (log 3)/18 ∈ [0.06103401603711720508 ± 2.64e−32].
Part B (norm-indexed comb T^norm = T3's R_K; window β = ±s, s = 2..6, symmetrised so only P(s²) ∈ span{1/s, s} remains, which is
exact for c = 0 and for every divisor/graph model after ± symmetrisation of the primitive term): floor = max over exact rational
annihilators w (Σ w_s/s = Σ w_s s = 0, enumerated on all 3-element supports, the vertices of the ℓ¹-ball cut by the two hyperplanes)
of |Σ_s w_s b(s²)/s| / Σ|w_s|, with b the exact −Z′/Z coefficients (vectors over log p, from a(n) log n = Σ_{d|n} b(d) a(n/d)):
  ζ_{ℚ(i)}: ≥ 0.309673400680594238866 (w = (11/63, 0, 0, −80/63, 1));  ζ_{ℚ(√−3)}: ≥ 0.284918144232024763530 (same w);
  ζ_{ℚ(√−5)}: ≥ 0.286645625553558316084 (w = (9/5, −16/5, 0, 0, 1));  EP5 (a(n) = r(n)/2, m² + 5n²): ≥ 1.162993339214450633642 (same w);
  b(s²) reproduced exactly as listed by ltower (EP5: 2 log 2, 6 log 3, 2 log 2, log 5, −4 log 2 − 4 log 3). All CERTIFIED (Arb balls,
  radius ≤ 5e−30; the inequality is the triangle inequality on an exact annihilator).
PREREG P4 check: all four floors > 0 and ≥ the pre-registered 0.30 / 0.28 / 1.16 — CONFIRMED. Deviation note (recorded, not a
falsifier): the sub-prediction "ltower's values reproduced to the printed digits" holds for ζ_{ℚ(√−5)} and EP5 (0.286645625553,
1.162993339214) but for ζ_{ℚ(i)} and ζ_{ℚ(√−3)} this enumeration found a slightly BETTER annihilator (0.3096734 vs ltower's
0.3096729; 0.28491814 vs 0.28491813); both are valid certified lower bounds, the difference is in the 7th/8th digit and in the direction
of a larger floor. Conclusion unchanged: the admissible codim-k graph Gram does not converge pointwise to −R_K on any window, at any
level, for the class-level comb; the structural reason for smeared targets is ltower's rank argument for c = 0 (rank ≤ 2, pole plane
only) and ltower's k-uniform floor for c > 0.
bb's four checks: ball domain (each number is a ball of a closed form in logs of primes); bound direction (lower bounds only); tail
(none: finite windows); split consistency (c = 0 and c > 0 handled separately, same floors).

## 6. S4: ℚ(√−5), both targets (PREREG P5)

E with CM by ℤ[√−5] is defined over the Hilbert class field H = K(i); over K′ ⊇ H with good reduction everywhere E^{2k}/O_{K′} is a
genuine abelian scheme; End(E) = ℤ[√−5] gives the labels α and the graphs Γ_{[α]} exactly as above. (a) End(E)-only (target EP5, the
Epstein zeta of m² + 5n², RH-false): Theorem K1 applies verbatim (symmetric canonical bundles on an abelian scheme): canonical Gram ≡ 0;
convergence fails at step (iii) with the certified norm-indexed floor 1.16299 (and the principal-label ideal-comb floors (log 3)/6,
(log 3)/18 for the ζ_K comb restricted to End(E) labels). (b) Isogeny class (target ζ_{ℚ(√−5)}): on E^k × (E^𝔞)^k with the Hom-graphs
of the non-principal ideal 𝔞 the classes are again complete intersections of pullbacks of symmetric canonical bundles under
homomorphisms, and K1 gives canonical Gram ≡ 0; convergence fails at (iii) with the floor 0.28665. Both targets computed; same failure
at the same step; the predicted EP5 failure is NOT at an Euler-product step. Closure rule (i) not met; item 6 FAILS; calibration fact,
not a pass. PREREG P5 CONFIRMED.

## 7. T3, K1, S1, S3

- T3: K fixed, no ζ·L(χ_K) split; the construction's canonical archimedean part is 0 in every entry, so there is no Γ_ℂ kernel to compare
  with 2 Re ψ(½ + ir) (K1 FAIL of matching, as cal/ltower); the form converged to is nothing (rank ≤ 2 or floors ≥ 0.16).
- S1: with c > 0 the content is N(α − β)^k = (N(α) + N(β) − Tr(αβ̄))^k — polynomial in the ψ_E-data Re(αβ̄) and the degrees; ζ_K only via
  N(α) on the pole plane; no Λ_K(𝔭). With c = 0 there is no content. S1 FAILS.
- S3: nothing special to the trivial character enters beyond the degree function on the pole plane (as ltower §7, cal §8). Where the
  trivial character's Weil form "sits": nowhere in the canonical pairing in any codimension (Theorem K).

## 8. Verdict against KT81 + S1–S4, and what is missing (task 3)

Items 0–3 met as in ltower; 4 FAILS (canonical Gram 0; twisted Gram c′ × geometric with certified floors, k-uniform); 5 moot; 6 FAILS
(target-blind on ℚ(√−5)); 7 nothing collapses; 8 bb. S1 FAILS; S2 NOT MET for k ≥ 2 (no theorem; the conditional one needs B, C, D) and
vacuous on the span; S3 answered; S4 handled; T3 as §7. Gate: NO. Early stops: none.
What is missing, exactly: (i) an unconditional arithmetic Hodge index theorem in codimension ≥ 2 on abelian schemes — by Künnemann
1995 Thm 5.1 it would follow from Beilinson's B_{k−1}(A) (and B_{g−k}), Künnemann's C_k(A) (and C_{g+1−k}), and D_k(A, ρ) (Beilinson–
Bloch positivity in codimension k); each is open for k ≥ 2 (status as of Oct 2026: Gu Conj. 1.1, Gao–Zhang "little is known"); but
(ii) even granted, it would act on a form that Theorem K shows is identically 0 on the λ-span of codim-k graphs with the geometry-fixed
metrics; a non-zero canonical pairing needs total Beauville weight 2, i.e. one of (a) a constant twist (then c′ × geometric, no prime
data), (b) two weight-1 factors (Mordell–Weil data), (c) a chosen weight-2 form — all K1-choices. So the codim-k extension does not
revive the design: the obstruction GATE_SQ2 §4 item 2 names ("arithmetic Hodge index in codimension ≥ 2 would revive the codim-k graph
towers") is only the second of two, and the first — the vanishing — is a theorem in every codimension. Proposed one-line addition to
the SQ-2 CORE wording (for the lead/bb): "…and codim ≥ 2 has no arithmetic Hodge index (Gillet–Soulé, open; for abelian schemes
reduced by Künnemann to Beilinson's B, Künnemann's C and Beilinson–Bloch positivity D), while the canonical codim-k graph Gram is
identically 0 by the Beauville-weight scaling (kun Theorem K), so a theorem there would hold with equality."

## 9. Files (all under sq2/kun/; md5s in out/MD5SUMS.txt)

- PREREG.md c7eb56e5a2dc20dc1f06809dd3cc69fb (unchanged).
- scripts/kun_floor.py (python-flint 0.9.0, prec 200; exact Fractions for annihilators and b-coefficients; 0.08 s), out/kun_floor.json.
- Cost: < 1 CPU-min compute; reads: Künnemann 1995 (Numdam PDF, full), Künnemann 2001 (Numdam PDF), Zhang 0812.0371 §5.3, Zhang
  1001.4788, Gu 2609.33223, Gao–Zhang 2601.11805, Abboud 2503.14099. No Lean, no subagents. (Web search budget was exhausted
  session-wide; Künnemann 1994 and Gillet–Soulé 1994 are paywalled and were not read directly, see §1.)
