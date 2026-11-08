# REVIEW_C_siegel: bb's review of PAR-1 track C addendum "the Siegel-zero proof as a Frobenius route to parity-breaking over Z", 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
PAR-1 is held open by the user (relayed). KT-PAR1 v3 is in force, with Clarifications 1 and 1a (PLAN 9fabf7ae). Nothing here is RH
progress, and nothing leaves the team without the user's word.

**Versions reviewed.**
- par1/C/addendum_siegel.md a58e9647eb3a6fabc415128465ae361c (agent par1-C-siegel; 236 lines), read to EOF. bb's copy:
  addendum_siegel_a58e9647.md.
- Sources in par1/C/refs2/, md5s re-computed today:

  | source | pdf | txt |
  |---|---|---|
  | Banks | 332ad6c1 | 357667df |
  | Kerr | 9a05808b | ac40ddfd |
  | Green | 45bd676c | 5685b5b7 |
  | Tao (sketch) | html ea67d4e0 | a94ba127 |

- bb read Banks :119–133, :180–184, :810–836, :1005–1036; Green :25–100 (Thm 1.1, (2.1), Lemma 3.1) and :165–192; Tao :15, :28–38,
  :55, :84–100, :169; Kerr :60–70.
- Record anchors: ff1/gates/gate0.md :84–93; CORE.md 9b58f3f3 :21–28; C/memo.md 6e167acf :66–74.

## Verdict: PASS, with one binding correction (B1, to §2(g′)'s closing sentences and the §4 bullet that relies on them)

- Every quote is VERIFIED verbatim, including Banks Lemma 6.1 and Remark 7.2(ii).
- The relative/absolute distinction is FAIR, and it corrects bb's own earlier wording.
- The sign-face verdict (UNDECIDED, leaning NOT) is unchanged, and it is right.
- The §2(g′) derivative computation is correct. But its "irreparable" reading fails for the natural two-variable repair (B1).
  The conclusion that ζ gets nothing survives, for a different reason.

## Quotes: all VERIFIED

| claim | anchor | bb |
|---|---|---|
| "A zero with δ small forces χ(p) = −1 for most primes p" | Banks :121 | verbatim |
| "This inequality is classical, and it is the only place where the zero β enters" | Banks :131–132 | verbatim |
| "rank four, but there are only three variables, and this is the reason for the relation log N = ¾ log M" | Banks :182–183 | verbatim (the txt renders ¾ as "43") |
| Lemma 6.1, the Frobenius congruence θ^p ≡ g_p(θ) mod pO, with g_p = σ or στ by (2/p); the proof via the characteristic-p Frobenius, Fermat and Euler; "In other words, g_p is the Frobenius element of Gal(K/Q) at p" | Banks :812–834 | verbatim |
| Remark 7.2(i) "The zero β enters only through Lemma 2.1" | Banks :1011 | verbatim |
| Remark 7.2(ii) "The condition χ(p) = −1 ensures that the Frobenius element at p is one of the two automorphisms σ and στ that appear among the variables. A prime with Frobenius element τ, that is, with χ(p) = 1 and (2/p) = −1, cannot be used, since τ(θ) is not one of the three variables θ, σ(θ), στ(θ)." | Banks :1018–1021 | verbatim (the txt renders (2/p) as "p2") |
| Remark 7.2(iv) (log N = ¾ log M), (v) (constants independent of d); "a computation that we have not verified" | Banks :1031–1035, :1007 | verbatim |
| Thm 1.1 Σ_{p≤X, χ(p)=−1} (log p)/p ≤ (½ + O(1/C)) log X + O_C(1), X = q^C; "the trivial bound for the LHS is essentially log X" | Green :25–34 | verbatim |
| ψ(z, z′) := z^p − z′, ψ(P) ∈ pZ[√d], "the Frobenius relation" | Green :168–169 | verbatim |
| "all z-derivatives of ψ (of order at least 1) take values in pZ[√d]" | Green :189 | verbatim |
| "the infamous 'parity problem' blocks such methods … said input comes from the polynomial method, whereas in the QRH papers, it appears to be some (still poorly understood) automorphic miracle" | Tao :30 | verbatim |
| the Fermat/Euler step; "the grid E lies close to the curve" {z₁^p − z₂ = 0} | Tao :86–96 | verbatim |
| "adelic polynomial method" (:38); "Stepanov's method … is one well-known example", "One of the innovations in Green's treatment is to also take advantage of multiplicity", "somewhat artificial" (:55); the chain-rule sentence (:169) | Tao | verbatim |
| (√q)^p ≡ χ(p)√q, (√2)^p ≡ (2/p)√2, θ_n^p ≡ σθ_n or στθ_n | Kerr :62–69 | verbatim |
| Lemma Z "(one way) … an UPPER bound kθ(x) ≤ a in Chebyshev's direction" | ff1 :84–87 | verbatim |
| CORE :21–24, the Siegel zero, "none has ever been found"; CORE :66–68 | CORE | verbatim |
| C1's "What is missing over ℤ" | memo :70–71 | verbatim |

## The relative/absolute distinction: FAIR, and it corrects bb

- **It is correct.** In F_q[T], µ(f) is the sign of the fixed base Frobenius permuting the roots of a varying f (Pellet). In the Siegel
  proof, χ(p) is the sign of the varying Frob_p ∈ Gal(K/Q) acting on ±√d, the roots of the fixed x² − d (Banks :823–834). Both are
  Frobenius signs, and the table's "what varies" row captures the difference exactly.
- **It shows that memo :70–71's C1 sentence is too broad.** That sentence reads "The Frobenius route to parity-breaking is missing,
  and the sign source with it". **bb proposed that wording in REVIEW_C (C1)**, so the overreach is bb's.
  - The record now has, read at source, a relative Frobenius route over ℤ that Tao calls parity-breaking (Tao :30, an expert remark).
  - What remains missing is the absolute route: µ(n) as a Frobenius sign, which needs TWOLEG's absolute point (gate1 :35).
  - The addendum's narrowing ("ABSOLUTE missing; RELATIVE exists") is the right correction, and memo §3's "What ℤ lacks" bullet stands.

## B1 (binding): §2(g′)'s irreparability, and the ζ calibration in §4

**What is right.**
- In Green's setting (points (α, σα), α in the rank-2 grid of Z[√d]), a split p gives only Fermat's congruence. In one variable,
  φ = z^p − z has φ′ ≡ −1 mod p, a unit. So a row carrying J derivatives keeps only valuation max(h − J + 1, 0), positive only for
  p < C. bb re-derived this: the higher-derivative terms of φ^h carry an extra factor of p, so the minimum is h − j.
- So split primes contribute nothing there, which matches Banks Remark 7.2(ii). That is PROVED, as labelled.

**What fails: the sentences "For K = Q, that is for ζ itself, every prime is of this kind, and the mechanism extracts nothing" and
§4's "§2(g′) shows the multiplicity step extracts nothing".** The natural repair for K = Q restores the multiplicity. It keeps the
second coordinate and puts the points on the diagonal, P_x = (x, x), with 0 ≤ x < n.
- **The multiplicity survives.** ψ(z, z′) = z^p − z′ gives ψ(x, x) = x^p − x ≡ 0 mod p for every p (Fermat), and
  ∂_z ψ = p z^{p−1} ≡ 0. So Green's item (1) (:186–189) holds on Z × Z at every prime p, and the change of basis (5.1) is still
  unitriangular, since it does not depend on the points.
- **The rows stay independent.** At Green's parameters (2.1), R = X and S = J = ⌊X/C⌋. Lemma 3.1's hypothesis (2) fails for F = z − z′,
  but the conclusion holds directly once n ≥ R + S − 1:
  - if ∂_z^j F(x, x) = 0 for all x < n and j < J, then each ∂_z^j F(t, t) has degree ≤ R + S − 2 < n and vanishes identically;
  - writing F in powers of u = z − z′ then gives u^J | F, which deg_{z′} F < S = J forbids unless F = 0.

  bb first expected the diagonal to degenerate the lattice, as Tao :99 says for a grid lying exactly on the degree-p curve
  z₁^p = z₂. It does not: the diagonal has degree 1.
- **What is lost is the rank, not the multiplicity.** n ≳ X distinct integers have size ≈ X. So the Archimedean growth per degree is
  log X, not Green's log N = ½ log X (§2(f) already locates the ½ there). Run through §2(f), the comparison gives, over ALL primes,
  Σ_{p≤X} (log p)/p ≤ (1 + O(1/C)) log X + O(1).
  - That is a Chebyshev-direction upper bound, weaker than Mertens, and exactly ff1 :84–87's orientation.
  - This is a bb heuristic (PROPOSED, not a full computation), but the multiplicity and independence steps above are elementary.

**Required.**
- Keep (g′)'s split-prime computation; it is correct.
- Replace its last two sentences, and §4's "§2(g′) shows" clause, with the corrected reason. For K = Q, a second coordinate
  restores the multiplicity, but the grid has rank one. The method then yields only the Chebyshev-direction bound over all primes
  (bb, PROPOSED). The ½ needs a rank-two lattice on which Frob_p acts as a nontrivial σ, so a nontrivial K/Q is still required.
- Withdraw "(That the loss cannot be repaired by another basis is PROPOSED)", or narrow it to the one-variable basis.

**Effect on §4 and §5.** "Unavailable for ζ … because Q/Q has trivial Galois group" stands, with the reason sharpened. §5's
branch-2 "(§2(g′))" citation should point to the corrected text. If anything, this strengthens §5's branch-1 point: run on ζ, the
mechanism produces precisely FF-1's Chebyshev-direction bound.

## §5 scoring: CORRECT and unchanged

- SUPPORTED is unavailable: there is no 𝒮-premise argument of the obstruction and no twin.
- Branch 1 does not fire. The argument is not 𝒮_θ-only, and its orientation is FF-1's recorded one: an upper bound on a prime mass,
  obtained from |nonzero integer| ≥ its divisibility, and closed by the zero (Banks 2.1). It orients nothing for ζ.
- Branch 2 does not fire, for REVIEW_C (b)'s reason: an absent object's persistence cannot be demonstrated.
- **UNDECIDED, leaning NOT parity.** The lean is fairly said to be strengthened: there is now a read-at-source parity-breaker over ℤ that
  supplies no sign source for ζ.

## Notes (do not block)

- **N1 (§3's twin is close to tautological).**
  - The premise class {c : c/2 ∈ 𝒮_{1/2}} contains c = 2Λ, which equals c_λ on primes. It violates the comb form of Theorem 1.1 at
    every scale, so "no 𝒮-premise argument proves Theorem 1.1" holds almost by construction.
  - Its content is interpretive: Theorem 1.1 says χ cannot imitate λ on primes up to q^C. The Siegel scenario is "χ ≈ λ" (Banks :121),
    a classical theme of the exceptional-character literature (FROM MEMORY).
  - Label it as an interpretation. Keep caveats (i)–(iii): the q-uniform 𝒮 that PLAN does not define, and the scale mismatch, are
    honest.
- **N2 (§6, CORE :21–24, "excluded twice over").** Both inputs are unrefereed preprints.
  - OpenAI's QRH 7/8 is kernel-checked in Lean (replayed 2026-10-07, locally, not sandboxed).
  - The elementary route is Banks/Kerr/Green. Banks's small-q constant rests on Lu–Zaman–Zhao, "a computation that we have not
    verified" (:1007).
  - Any CORE wording must carry those labels. That is the user's decision, as is the optional CORE :66–68 footnote.
- **N3 (housekeeping).** Applying the C1 correction to memo :70–71, and the addition to gate0 :114's basis line, go through the lead and
  the gate. The wording suggested in §4 is accurate, once B1 is applied to the ζ-calibration bullet.

## Record

- Addendum a58e9647: the quotes are VERIFIED and the distinction is FAIR. The §2(g′) derivative computation is PROVED, but the
  irreparability and the "extracts nothing because the multiplicity is lost" reading fail for the two-variable diagonal repair (B1).
- For K = Q the corrected reason is rank, not multiplicity: the output is a Chebyshev-direction bound (bb, PROPOSED). The §5 scoring is
  correct and unchanged.
- PASS once B1 is applied; notes N1–N3.
- bb's REVIEW_C C1 wording ("the Frobenius route … is missing over ℤ") was too broad. This addendum corrects it: the relative route
  exists; the absolute route is missing.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-21): rev 2 c6a6aca5 delta-checked. B1, N1 and N2 are applied. PASS

- **Files.** par1/C/addendum_siegel.md c6a6aca5cd1c960e445c71b672581653 (264 lines). The pre-edit copy
  addendum_siegel_pre_rev2_a58e9647.md is byte-identical to rev 1 (a58e9647). The full diff was read: all hunks are listed below,
  and nothing else changed.
- **B1 RESOLVED.**
  - §2(g′) keeps the split-prime computation and now says "That is the one-variable loss only".
  - The new §2(g″) carries the diagonal repair accurately: the multiplicity survives, the rows stay independent at (2.1), the
    loss is rank, and the output is the Chebyshev-direction bound. The labels are right: the steps are elementary, and the output
    bound is bb's heuristic, PROPOSED.
  - The irreparability claim is WITHDRAWN (§7).
  - §4's ζ bullet, §5's branch-1 addition and branch-2 citation, and the three-line summary are repointed to §2(g″).
- **N1 RESOLVED.** §3's reading is labelled interpretive and close to tautological, with the reason given. Caveats (i)–(iii) are kept.
- **N2 RESOLVED.** §6 says both routes are unrefereed preprints. The QRH proof is kernel-checked in the 2026-10-07 replay,
  locally and not sandboxed. Banks's small-q constant rests on the unverified Lu–Zaman–Zhao (:1007). CORE :24 and the :66–68
  footnote are left to the user.
- **Nit (does not block).** §2(g″) says the ½ needs a rank-two lattice on which Frob_p acts as a nontrivial σ "at a positive
  proportion of primes". The ½ itself is Archimedean (log N = ½ log X from the rank-two grid). The nontrivial σ matters at the
  primes that contribute, the inert ones. "Positive proportion" is not needed, and it is not in B1. Suggest "at the inert primes",
  or drop the phrase.
- **N3** (memo :70–71 and gate0 :114) is with the lead, as stated.
- **Verdict.** Rev 2 c6a6aca5 PASSES. The sign face stays UNDECIDED, leaning NOT parity. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-10-21): addendum rev 3 fc58dcb8 and memo rev 3 da319667 delta-checked. PASS

- **Addendum rev 3**, C/addendum_siegel.md fc58dcb8a0c21a061b5fb7ba7e264830.
  - The pre-edit copy addendum_siegel_pre_rev3_c6a6aca5.md is byte-identical to bb's rev 2 copy.
  - The diff is one line: §2(g″) now reads "at the inert primes", which is bb's nit. PASS.
- **Memo rev 3**, C/memo.md da3196672fe86a98f5f0b431624ea2eb.
  - The pre-edit copy memo_pre_rev3_6e167acf.md is byte-identical to bb's rev 2 copy.
  - The diff has two hunks: the title, and the C1 bullet (:70–76). The bullet now says the ABSOLUTE route is missing and that a
    RELATIVE route exists.
  - It cites Banks Lemma 6.1 and Green Lemma 5.1 as CITED-READ. bb confirmed Green's Lemma 5.1 statement at :159–163 (e_p ≥ 2 Σ
    min(⌊r/p⌋, S−1−s) for χ(p) = −1).
  - It labels the Chebyshev-direction calibration PROPOSED, and it keeps the FI/HB/MR sentence as FROM MEMORY.
  - It is accurate and it settles N3 for the memo.
- **Note (does not block).** The memo calls the work "the OpenAI/Banks/Green proof" without saying it is unrefereed. Adding
  "(unrefereed preprints)" would match addendum §6 and the record's practice.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

**Addendum 2, follow-up (2026-10-21).** The memo note is applied in C/memo.md da1135a000435ef3fbe2be340a96c75a. The diff against bb's
da319667 copy adds "(unrefereed preprints)" at :73 only. PASS. AI review by bb, NOT an operator read-back.
