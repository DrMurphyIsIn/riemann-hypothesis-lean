# GATE_SQ2 (lead, 2026-11-05): round SQ-2 against KT81 + S1–S4 (sq2/PLAN.md v2.1 §3, IN FORCE, ad25e799)

All six memos (four + the extension tracks kun and metric) are final and bb-passed; the gate verdict needs bb's check, then the user's word. Nothing here is progress on RH.
conjecture1_proved = False. Gate default: NO.

## 1. Verdict per track

| Track | Memo (md5) | bb review | Verdict | The decisive result |
|---|---|---|---|---|
| cal | cal/MEMO.md 5b522c2e | REVIEW_SQ2_CAL 4f779d54 (delta PASS) | NO (item 4), theorem-grade | Theorem C (= Yuan–Zhang 1304.3538 Ex 1.4(3), CITED-READ; the classical vanishing of canonical heights): on E^k every arithmetic intersection number of k+1 symmetric, canonically (cubical/Néron) metrized bundles is 0. The graphs Γ_α = φ_α*O(0) and every geometric polarisation are such, so with the archimedean part fixed by the geometry (K1) the design's Gram is identically 0 at every level; any other metric is archimedean in every term (C′). The finite part's support is Bad ∪ Supp(β) ∪ Supp(γ − 1) in the Γ_α∩Γ_β-first decomposition, not dilation-invariant (bb F1); the finite/archimedean split is not intrinsic, only the totals are (bb b5e6a8ec (b)). The Frobenius lift is ψ_E(𝔭) (= −1 + 2i for E: y² = x³ − x at 5). |
| ltower | ltower/MEMO.md 310ccfa2 | REVIEW_SQ2_LTOWER 7479b7de (delta PASS) | NO (item 4, item 6, S1) | ψ_λ acts on NS(E^k) = Herm_k(K) by the scalar N(λ): on every λ-compatible family the primitive Gram has rank ≤ 2, the level Gram rank ≤ 4, so by Lemma W no divisor tower converges, smeared or not. Codim-k graphs grow in rank but no arithmetic Hodge index exists there (S2; for E^k, k ≥ 2, the open Gillet–Soulé conjecture). Certified floors ≥ log 5/10 (divisor and codim-k towers), 0.28–0.31 (R_K comb), 1.163 (EP5). |
| lam | lam/MEMO.md 73246f34 (L1–L4 applied; pre MEMO_pre_bb_9c4f7805.md) | REVIEW_SQ2_LAM 615856ba NO CONFIRMED; ec545771 delta PASS | NO (S1; S2 vacuous) | Classification at source (Borger, Borger–de Smit, Gurney, Borger–Gurney): positive genus occurs only as CM abelian schemes over O_K. Graph Gram: exact dilation law, Hecke-only primitive part; canonical = λ-invariant metrics, so the Arakelov Gram ≡ 0 (Prop F). NEW (Prop C): the elliptic Habiro torsion multisections T_𝔞 carry Λ_K on a genuine genus-1 surface at good primes, exact for 𝔭 | 𝔞 and with W2's first-step defect (1 − N𝔭^{−1})^{−1/2} otherwise (bb L1; 21/21 resultant pairs); Prop D: Faltings–Hriljac (Néron–Tate of torsion = 0) makes the full Gram rank 1: the archimedean part MIRRORS the prime side. |
| cm | cm/MEMO.md 13e59774 (rev 4: M1–M4, C1/C2 applied; §0a + §11 decisive 3×3 test and split; pre-edit MEMO_pre_rev4_ddd07b1e.md; reviewed c3402fe6 reconstructed and md5-verified) | REVIEW_SQ2_CM 0e5c7192 NO CONFIRMED; 2e9d2e25 delta PASS (after C1/C2) | NO (item 4) | §0a (CERTIFIED, cal's pre-registered test): every entry of the 3×3 block {Γ_1, Γ_π, Γ_π²} is 0 by the PRODUCT FORMULA: per torsion annihilator δ the canonical archimedean part is −log N(δ) exactly and the finite part +log N(δ); for the primitive δ-torsion divisor the finite part of ⟨ê, D̂^prim_δ⟩ is Λ_K((δ)) and the archimedean part −Λ_K((δ)) (the canonical-height mirror, entry by entry). Theorem A (EXACT to 186 labels): Γ_α·Γ_β = N(α − β), exact dilation law, primitive part −Tr(αβ̄) negative definite of rank 2. Theorem B (from YZ Ex 1.4(3)): over K′ = K(E[12]) with good reduction everywhere, the arithmetic Gram = N(α − β)·λ(Ĥ) for every auxiliary Ĥ, with λ(Ĥ_pol) = 0. Theorem C: the Mellin transform of a row is w(ζ_K(s−1) + N(β)ζ_K(s)), ζ_K only as the label lattice's Epstein zeta (the poles); the kernel is four characters of K^×, and no |r|^{it}, t ≠ 0, occurs at any level (a per-level statement; the tower is closed by rank ≤ 4 + Lemma W and ltower's k-uniform floor, bb M3). cm's window bound is primitive-only, not a floor over item 4's normalisations (bb M2). |
| kun (ext.) | kun/MEMO.md 334dd0c9; MEMO_ADD1.md c370cfbb | REVIEW_SQ2_KUN abd717e5 NO CONFIRMED; d5d57e35, 1c99c026 delta PASS | NO (item 4, S1, item 6) | No arithmetic Hodge index theorem in codim ≥ 2 exists for abelian schemes (Künnemann 1995 reduces it to Beilinson's B, C and D_p and proves only D_1; open as of Oct 2026, Gu Conj 1.1). Theorem K: the codim-k graph classes have pure Beauville weight 0, so their canonical Gram is 0 in every codimension; rule K2: a canonical product is nonzero only if the weights sum to 2. ADD1 Prop W0: the whole λ-natural span is weight 0. Prop W1 (CONDITIONAL on Deninger–Murre, Künneth and the CM splitting): ζ_K's content is the Tate pieces, which contribute only in weight 0; leaving weight 0 needs an injected point and sees only Hecke data (Beilinson–Bloch, conjectural). |
| metric (ext.) | metric/MEMO.md 45478283 (v3: R1–R3 + nit; §10 non-rotational addendum; pre MEMO_pre_bb_3d6ecce3.md) | REVIEW_SQ2_METRIC 7bbdeff9 NO CONFIRMED; b9390889 delta PASS | NO (items 4, 6, S1) | Theorem M: on an arithmetic surface, changing the admissible metric (one μ for all classes) moves the Gram of any horizontal family by a rank-≤2 form, so the prime side is mirrored by the product formula in EVERY admissible theory; a per-class μ_D is a free function (posited). FS on ℙ¹_ℤ: rank 1, ½φφ (rr Lemma 2.4). Theorem T: transported metrics on E×E give pole plane + identity, world-independent. Certified: FS window Gram on all habiro families has rank 1; the telp witness gives a vacuous pass under W2's reading and FAILS under the PLAN sign. §10: any NON-rotation-invariant admissible μ gives rank exactly 2, signature (1,1), entries of product type in (d,e), never a function of d/e (no dilation law; prime side still mirrored); the K1-fixable ones (built from the λ-fixed point q = 1) FAIL on F1 under both sign readings (CERTIFIED). |

## 2. What the round established (proposed record entries; bb, then the user for CORE)

1. The design's three requirements pull against each other on genuine varieties. The dilation law needs commuting Frobenius lifts
   (λ-structures), which over a number field means CM abelian schemes (lam). Taking K1 to mean the canonical (λ-invariant) metrics (lam Prop F; a K1 STANCE, not a theorem: e.g. Fubini–Study on ℙ¹_ℤ
   is natural and not λ-invariant, W2's rank-2 mirror, bb L2), every arithmetic intersection of the relevant symmetric classes vanishes (cal
   Theorem C; cm Theorem B; Yuan–Zhang Ex 1.4(3)).
2. THE CANONICAL-HEIGHT MIRROR (unifying obstruction, proposed name; Kronecker for 𝔾_m, W2 §5.1; Néron–Tate for E, lam Prop D).
   It is a THEOREM for every admissible Arakelov metric on an arithmetic surface (one μ for all classes; metric Theorem M) and for
   transported metrics on E×E (Theorem T), not only for λ-invariant ones; exact VANISHING remains the λ-invariant case (item 1).
   torsion has canonical height 0, so the archimedean part cancels the prime side that the finite part derives. (For the graph family's
   triple products on E×E the split depends on the order of intersection and only the vanishing totals are intrinsic; on the
   surface E/O_K the pairing of two distinct torsion multisections is proper, its split canonical, its totals φ_K(𝔞)φ_K(𝔟)·Ô².) On a genuine genus-1
   surface ζ_K's prime side appears in the finite part (lam Prop C, at good primes) and Faltings–Hriljac mirrors it away, leaving
   rank 1 (lam Prop D); W2's cyclotomic mirror for ζ on A¹_ℤ (rr's Ĉ_n = φ(n)Ĥ) is the 𝔾_m case.
3. Rank: on λ-compatible families the primitive Gram has rank ≤ 2 at every level (ltower Theorem O), so Lemma W excludes
   convergence to −R_K; the only rank-growing λ-span (codim ≥ 2) lacks an arithmetic Hodge index theorem.
4. Zero content: the graph pairing's kernel is a sum of four characters of K^× (poles and ψ_E's infinity type), never |r|^{it}
   (cm Theorem C): it carries no information about zeros at any level.
5. S4 (EP5): on ℚ(√−5) both targets (End(E) → EP5, isogeny class → ζ_{ℚ(√−5)}) fail at the same steps as h = 1: the design cannot
   tell an RH-false target from an RH-true one (closure rule (i) fails; S4 MET, no false pass).

## 3. Proposed gate verdict

NO under KT81 + S1–S4: every construction fails item 4 (cal Thm C, cm Thms B/C, lam Prop F/D, ltower Thm O + Lemma W, kun Thm K,
metric Thms M/T); S1 fails
everywhere; S2 is met only vacuously (the sign is 0 ≤ 0) or not at all (codim ≥ 2). No early stop is involved.

Proposed CORE wording (bb REVIEW_GATE_SQ2 89ccbba2 G3, verbatim, extended for the extension tracks with bb REVIEW_SQ2_METRIC
7bbdeff9's line and kun Theorem K; append to (Sign source over Z), after the SQ-1 sentence):
"SQ-2 (gate sq2/GATE_SQ2.md <md5>; KT number at closure): a dilation law from commuting Frobenius lifts (λ-structures) exists on
genuine positive-genus varieties only for CM abelian schemes over O_K (none over ℤ; lam, classification CITED-READ); there, with the
canonical (λ-invariant) metrics, the K1 reading, every arithmetic intersection of λ-eigenclasses vanishes (Yuan–Zhang Ex 1.4(3);
cal C, cm B); where ζ_K's prime side does appear (torsion multisections, good primes) the canonical-height mirror cancels it
(Faltings–Hriljac, lam D); λ-compatible divisor classes have primitive rank ≤ 2 at every level (ltower O), and codim ≥ 2 graph classes have
canonical Gram 0 in every codimension (pure Beauville weight 0; kun Theorem K), arithmetic Hodge index there being open
(Gillet–Soulé); the canonical-height mirror (cancellation of the prime side) holds for every admissible Arakelov metric on an
arithmetic surface (metric Theorem M: a metric change moves the Gram of horizontal classes by a rank-≤2 form), not only for
λ-invariant ones; FS on ℙ¹_ℤ is rank 1 (½φφ; rr Lemma 2.4); transported metrics on E×E give pole plane + identity (Theorem T);
the design does not separate EP5 (ℚ(√−5), End(E)) from ζ_{ℚ(√−5)} (S4)."

## 4. What would still be open after SQ-2 (honest)

- A non-λ-invariant but geometry-fixed metric: CLOSED by the extension track metric within its scope (Theorem M: every admissible
  metric on a surface, one μ for all classes; transported metrics on E×E, Theorem T). What remains is a non-admissible Green's
  function, a free function and so posited (K1), or settings outside surfaces and transported metrics.
- Arithmetic Hodge index in codimension ≥ 2: SUPERSEDED by the extension track kun (Theorem K, bb abd717e5): the codim-k graph
  classes have pure Beauville weight 0, so their canonical Gram is 0 in every codimension, even granted such a theorem; and no
  such theorem exists for abelian schemes (Künnemann 1995 reduces it to Beilinson's B, C and D_p, all open).
- The bad primes in the torsion-multisection family (lam Prop C covers good primes only).
