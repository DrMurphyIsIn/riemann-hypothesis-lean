# GATE_SQ1 (lead, 2026-11-05): round SQ-1 against KT-SQ1 v2.1

Revision 2, after bb REVIEW_GATE_SQ1 e872a3fc (G1–G6). The gate verdict needs bb's delta check, then the user's word.
Nothing here is progress on RH. conjecture1_proved = False.

Kill test of record: KT-SQ1 v2.1, sq1/PLAN.md §3 (29e839d7), IN FORCE 2026-11-05 (bb PASS REVIEW_KT_SQ1 b5103e7e; user approval).
Gate default: NO.

## 1. Verdict per track

| Track | Memo (md5) | bb review | Verdict | The decisive result |
|---|---|---|---|---|
| growth | growth/MEMO.md 40650018 | REVIEW_SQ1_GROWTH 83e5544d (delta PASS) | constrains; no construction | Theorem T′ (exact rank condition, bb's D2 form), Theorem S (sharp counter-model), Theorem Z (type S decided by liminf N(T(n))/n = 0); early stop (a) NOT triggered. Lemma W: R has infinite rank on every window, so a finite-genus level pairing is a finite-rank approximation of −R; truncation by zeros is KT1; truncation by primes does not truncate zeros. |
| tower | tower/MEMO.md a88c7eb9 | REVIEW_SQ1_TOWER e3488198 (delta PASS) | NO (item 4, theorem-grade) | Lemma H/H′ (N squarefree PROVED; general odd N CITED-pending): Hecke self-adjointness + T_mT_n = Σ d T_{mn/d²} vs the dilation group; error floor ≥ 0.027 (comb) and ≥ 0.034 (smeared window target), uniformly in level, class, spectral weights and global normalisation, for the canonical label scalings m^{−1/2} and σ(m)^{−1/2}; other label scalings are K1-excluded. The scattering-function sentence (ζ enters X_0(N) only via φ_{0∞} at s = 1 or on |φ| = 1) is the memo's CITED-READ, not read by bb. |
| telp | telp/MEMO.md 2c5a37e2 | REVIEW_SQ1_TELP 6a194b94 (delta PASS) | baseline | The W2 §4.2 Habiro negative is KERNEL-CHECKED (Lean v4.34.1 + nanoda; seam: the Arb enclosure of the W2 formula as coded). Hand-off witness v. |
| habiro | habiro/MEMO.md ace0e620 | REVIEW_SQ1_HABIRO d367cb55 (delta 2 PASS) | NO (item 4) | Theorem H1: R*_+-equivariance forces the Toeplitz form in log(n/m), blind to deg C_n = φ(n); the kernel from the CITED-RECORD trace formula is Weil's Γ_ℝ term, giving W2's candidate R0. Every other kernel, including a conductor shift c·F(0) (which moves λ_min by exactly c and passes every family for c > 1.26), is a parameter not fixed by the geometry (K1). The radial completion RAISES the numerical rank to full: rank is not the issue, the SIGN is lost. CERTIFIED λ_min(ζ) < 0 on 7 of 12 distinct window families (R0 passes F8–F12); telp witness vᵀMv = −1.094e7 on R0, +3.08e6 under Weil. |
| rr | rr/MEMO.md d91281d9 (R1–R5 applied; pre MEMO_pre_bb_6fc19a5d.md) | REVIEW_SQ1_RR 8f8100de | NO (item 4) | Theorem R (PROVED, EXACT on 1248 divisors, bb +10): deg R_D = h⁰_θ − h¹_θ = −½(D, D + K) with the cyclotomic Gram, where (K + C_n)·C_n = log|d_n| (the different) and K_λ = φ(n) log λ is archimedean. The He-shape surface RR fails: on A¹_ℤ the surface quadratic term is the normal-bundle degree, algebraically trivial, so purely archimedean, and no C¹ metric on the unit-circle fibre reproduces the cyclotomic cross terms (orbit-sum / Möbius argument, bb's proof; "continuous" open). Item 4's failure rests on this (§4.3, PROVED). The needed jet scale grows with the truncation: λ_N ≳ N^0.82 at N = 2520, ratio rising (COMPUTED, not proved unbounded). Item 5 is moot at λ = 1. |

## 2. What the round established (proposed record entries; each needs bb, and CORE changes need the user)

1. The SQ-1 question is no longer "infinite genus": W2 is not the obstruction for towers (growth, Theorem Z), and the burden is a
   prime-defined, finite-rank pairing converging pointwise to −R with an archimedean part fixed by the geometry (Lemma W).
2. The two natural sources of such a pairing are closed at item 4: Hecke-generated towers by an algebraic incompatibility with the
   dilation group (Lemma H/H′); and the cyclotomic/Habiro configuration, because Theorem H1 forces the Toeplitz form with the
   kernel of the CITED-RECORD trace formula (Weil's Γ_ℝ term, negative on ζ), and because no C¹ archimedean metric makes the
   cyclotomic cross terms normal-bundle data (rr §4.3 with bb's proof); the needed jet scale grows with the truncation (COMPUTED).
3. One positive structural fact: Theorem R, the exact adjunction identity for the cyclotomic configuration, with
   (K + C_n)·C_n = log|d_n| (the different); the cyclotomic Gram is the gluing (CRT) index of the structure orders. It is the first
   RR-type identity on this round's record with a prime-defined quadratic term and no fitted parameter.
4. The baseline negative is kernel-checked, so any future positive window Gram is measured against a kernel-checked negative.

## 3. Proposed gate verdict

NO under KT-SQ1 v2.1: no construction meets items 2–7. Items 2 and 3 pass for habiro and rr; item 4 fails for habiro (the trace-formula
kernel is negative on ζ; other kernels K1), for the towers (Lemma H′, an item-4 theorem) and for rr (§4.3). Item 5 has no
surviving candidate; item 6 is vacuous or pre-registered on every track; item 7 has nothing to collapse. Early stop (a) is NOT
triggered (growth); nothing closes by early stop (b).

Proposed CORE wording (for the user, after bb): append to the (Sign source over Z) line: "SQ-1 (gate GATE_SQ1.md <md5>): the
remaining target needs a prime-defined, finite-rank level pairing converging pointwise to −R with an archimedean part fixed by the
geometry (Lemma W); Hecke-generated towers fail by the Hecke–dilation incompatibility (Lemma H′; N squarefree, general odd N
CITED), and the cyclotomic configuration's radial completion, with the kernel of the cited trace formula, is Weil's Γ_ℝ term
(Theorem H1), any other kernel being a parameter not fixed by the geometry (K1)."

## 4. What would still be open after SQ-1 (honest)

- CM-discriminant configurations on modular curves: open, no mechanism (tower §1.3).
- A dilation-structured configuration whose archimedean completion, fixed by the geometry, gives the right SIGN. The rank can be
  raised (habiro: the radial completion gives full numerical rank), but the only completion fixed by the cited trace formula is
  Weil's Γ_ℝ term, whose Gram is negative on ζ.
- Theorem R's adjunction identity extended to a surface RR on a different ambient surface (not A¹_ℤ, whose normal bundles are
  algebraically trivial): rr §4.3 says what the ambient would need.
- Whether rr's "no C¹ metric" extends to continuous metrics (open).
