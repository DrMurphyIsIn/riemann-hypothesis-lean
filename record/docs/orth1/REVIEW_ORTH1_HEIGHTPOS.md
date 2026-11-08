# REVIEW_ORTH1_HEIGHTPOS: bb's review of the heightpos gate (ORTH-1; KT-ORTH1 v2 in force)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF).
- MEMO.md **5541b725**. The earlier 82ad01cd was not kept, so the delta was checked by reading 5541b725 in full; the new scope
  paragraph in §6a is present.
- PREREG.md **2afce905** (17:38:17); PREREG_AMEND.md **62466a46** (e90bd984 not kept); PREREG_LEAD.md 9a4f898a; VERDICT_V2.md
  **34014037**.
- Scripts: probe_curve.gp f4fb3d2e (17:26); ellxn_convention.gp 84caa32b (17:34); resultants.gp 74346a3c (17:40);
  torsion_control_int.gp 1f11437d (17:43); check_predictions.py ce1586a4; gram_growth.py 81d987ac.
- Outputs: resultants.txt 863930d2; torsion_control_int.txt a36dba88; check_predictions.txt 91462760; gram_growth.txt 8169c4c3.
- bb's own checks: scratch directory/orth1/heightpos/bb_hp.gp → bb_hp.out. Independent division-polynomial recursion (no ellxn), exact
  integers, 0.7 s.

## Verdict: NO CONFIRMED

- **Early stop (a) is CONFIRMED for sub-class H-N** (Z-label division points of an integral non-torsion P on a CM curve with h_K = 1, at
  good primes). This is subject to **H-1**, a required re-wording: the Lemma W step is applied to the wrong form.
- **Theorem HP holds**, re-derived and checked exactly, and it holds more strongly than claimed (S1, S2).
- **The probes did not shape P1 or P2**, except for a conservative weakening at p = 3, which is in fact unnecessary (S1).

### The lead's question: did the probes shape P1/P2? NO (item 6 PASS with disclosure ✓)

- **probe_curve.gp** computes, for three congruent-number curves (n = 5, 7, 6), only:
  - curve data and ĥ(P);
  - B_k for k ≤ 16;
  - the order of P mod p for p ≤ 41.
- **ellxn_convention.gp** computes only the degrees, leading coefficients and integrality of ellxn for m = 2, 3, plus the degree and lead of elldivpol(E, 7).
- **Neither probe computes Ψ_m, a resultant, or any intersection quantity.** P1 and P2 are statements about R(m, n), which was first
  computed at 17:39–17:40, after the PREREG.
- **P1's support set B_{n±m} follows a priori from Lemma C.** If Q̄ = εQ̄′, then [n − εm]P ∈ Ê. P2's Newton-polygon multiset can only
  come from theory.
- **Only one detail is traceable to a probe:** the p = 3 caveat, from ord₃(P) = 2. It weakens P2 at p = 3 to an inequality, i.e. it
  makes the test easier to pass, not harder, and S1 shows it was unnecessary.
- **The curve choice cannot bias the result**, because Theorem HP is curve-agnostic.
- **Nit:** the PREREG says "PROVED in MEMO §3", but MEMO §3 was written at 17:48, after the run. This is harmless, since the predictions
  were fixed at 17:38.

### Theorem HP ✓: re-derived, with two strengthenings (recommended)

**bb's derivation.** For coprime (m, n), the difference map S_m × S_n → {R : [mn]R = [n − εm]P} is a bijection (CRT on
E[m] + E[n]), and by Lemma N the formal-group preimages under [N] of a point S have valuations summing to v(t(S)).

**bb's exact check** (own ψ_n recursion; Ψ_m = φ_m − x_P ψ_m², identical to the ellxn route for all 11 labels):
- For **all 46 coprime pairs**, R^g = B^g_{n−m}·B^g_{n+m} as an integer identity. This holds at every good prime, not only p ≤ 200, and
  including p = 3.
- At the bad primes, v₂ and v₅ of R/(B_{n−m}B_{n+m}) are both exactly (m² − 1)(n² − 1) on all 36 coprime pairs with m > 1, and 0 for
  m = 1 (COMPUTED; a rank-1 kernel; not load-bearing).

**S1 (p = 3).** The hypothesis P̄ ∉ E[2] can be dropped for odd good p.
- At a 2-torsion reduction both Q ∓ Q′ lie in Ê.
- Using x(T + r) − e = (e − e′)(e − e″)/(x(r) − e), which is a unit factor at good odd p, the formula
  v(x(Q) − x(Q′)) = v(t(Q − Q′)) + v(t(Q + Q′)) holds.
- So the ε-sum, and hence HP(ii), holds unchanged.
- All 20 p = 3 cells in check_predictions.txt are equalities, not strict inequalities.

**S2 (non-coprime pairs).**
- **The formula:** v_p(R) = d²·[v_p(B_{(n−m)/d}) + v_p(B_{(n+m)/d})] for good p, where d = gcd(m, n).
- **Why:** the difference map hits one coset of E[lcm], with fibres of size d², and [lcm](Q − εQ′) = [(n − εm)/d]P.
- **Check:** 9 of 9 pairs are exact integers. For example, (3, 9) gives 9·ln(B^g₂B^g₄) = 119.13, matching gram_growth.txt.
- **Consequence:** VERDICT's OPEN entry "non-coprime label pairs" can be dropped or restated. The (A)/(B) question was already decided
  for every pair by P1, and the exact count is now PROVED (bb) and checked.

### H-1 (required): "Gram rank 2 + bounded, so Lemma W" is not what HP proves; apply Lemma W to the height form

**What HP(ii) actually proves.** F(m, n) := ln R^g = ln B^g_{n−m} + ln B^g_{n+m}. Write
ln B^g_k = ĥ_Sil([k]P) − Λ(k), with Λ(k) := λ_∞([k]P) + λ₂([k]P) + λ₅([k]P). Then

  F = ĥ_PARI(P)(m² + n²) − Λ(n − m) − Λ(n + m).

**Λ is not bounded.**
- λ_∞(R) → +∞ as R → O in E(ℝ), and {[k]P} accumulates at O.
- Its growth is O(log k) only through lower bounds for linear forms in elliptic logarithms (David; FROM MEMORY).
- On the 46 coprime pairs in the run, the remainder ĥ_PARI(m² + n²) − F ranges from 1.64 to 10.88 (gram_growth.txt).

**The remainder is not finite-rank.**
- −Λ(n − m) − Λ(n + m) is a Toeplitz-plus-Hankel kernel.
- By Kronecker's theorem (FROM MEMORY), a Hankel kernel c(n + m) has finite rank iff c is an exponential polynomial.
- An exponential polynomial that is unbounded but o(k) does not exist. So the remainder generically has infinite rank, and Lemma W
  does not apply to F as worded.

**Fix (verdict unchanged).**
- **(a) Lemma W for the height form.** The positivity that class H uses is Néron–Tate. Σ_{Q∈S_m} Q = [m]P (because Σ E[m] = O), so the
  height Gram of the family is ⟨[m]P, [n]P⟩ = mn·ĥ(P), which has rank 1 by bilinearity (PROVED). This is G-H failure mode (ii), and it
  is the Arakelov total by Faltings–Hriljac.
- **(b) The finite part by content.** The part of F beyond rank 2 is the archimedean and bad-prime local heights of [n ± m]P. It
  contains no good prime and no ζ_K, so item 3 and G-H's "content is ζ's Weil form" fail; Lemma W is not the reason.

**Where to change it.**
- MEMO §3 "What the family's form is" and §6a(ii).
- VERDICT item 4 ("Lemma W — INSIDE: Gram rank 2 + bounded (PROVED…)") and the early-stop line ("reduces to Lemma W (rank-2
  Gram)").
- "Bounded" should read "bounded below; O(log k) above (David, FROM MEMORY)".
- **Normalisation nit:** Corollary HP's "2ĥ(P)(m² + n²)" uses Silverman's normalisation, while §3/§5's "ĥ(P)(m² + n²)" uses PARI's
  (= 2·Silverman). State which is meant at each.

### The rest ✓

- **T1 / AMEND ✓.** PREREG §1 defines Ψ^tors as the Möbius product of elldivpol, which is integral. The first script's monic division
  was a deviation from the PREREG, and the correction restores the registered object.
  - bb reproduced T1 from bb's own ψ_n: 3⁴ for (3, 9), 7⁴ for (3, 21), 3²⁴ for (7, 21), and 1 for the other seven pairs.
  - These match φ_K((m_min))/2 at the inert ratio prime: 8/2, 8/2 and 48/2.
- **Scope (AMEND §2) ✓.**
  - Only H-N was pre-registered before the proof and the run.
  - Rows K/D/M/Z/B had their hypotheses written after the reading, so by the rule they close nothing and stand as a labelled literature
    reading. The lead decides whether a fresh pass is wanted.
- **Lemma C, HP(i), HP(ii) and Lemma N proofs ✓.**
  - Nit: Lemma N's "Weierstrass degree N^{2a′}-type" should read "Weierstrass degree p^{h·v_p(N)}".
  - HP(iii) (the torsion limit) is a sketch; it is carried by lam Prop C (CITED-RECORD) and by T1.
- **§4 N1 reading ✓.** On E(K̄)⊗ℝ, N𝔞^{−1/2}[α] acts as the unit scalar α/|α| for the ℤ[i]-complex structure. Its spectral measure is
  therefore finitely many point masses, a finite rank that Lemma W correctly excludes.
- **VERDICT_V2 scores ✓.** Items 3, 4 and 5 FAIL; 2 PASS (ĥ(P) > 0 is derived); 6 PASS with disclosure; 7 PASS.
  - The OPEN list (O_K ideal labels; h_K > 1 including S4; bad primes; the archimedean part; non-integral P) is right, except for
    non-coprime pairs (S2).
- **(iii′) for SYNTHESIS note 2** is the user's call. If adopted, scope it to division-point families (Theorem HP); as worded ("a
  height-type construction") it generalises beyond the proved class.

## Required edits

1. **H-1:** apply Lemma W to the Néron–Tate height form (mn·ĥ(P), rank 1). Close the finite part's beyond-rank-2 remainder (the
   archimedean and bad local heights of [n ± m]P) by item 3, not by Lemma W. Also replace "bounded" and state the ĥ normalisation.
2. **Recommended:** S1 (drop P̄ ∉ E[2] for odd good p) and S2 (the d² formula; move non-coprime pairs out of OPEN), citing bb's check.
3. **Nits:** keep pre-edit copies (82ad01cd and e90bd984 are lost; this is the second time in ORTH-1); fix the PREREG's forward
   reference "PROVED in MEMO §3"; fix the Lemma N wording.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 0ee6b65a, VERDICT_V2 0e3ec593, PREREG_AMEND 01963a4a, diffed against the kept copies (5541b725, 34014037, 62466a46; md5s verified); PASS

- **H-1 ✓.** §3(a) gives the height form: ⟨[m]P,[n]P⟩ = mnĥ(P), rank 1 by bilinearity (Σ S_m = [m]P), and Lemma W applies to it.
  §3(b) gives the finite part: F = ĥ_PARI(m²+n²) − Λ(n−m) − Λ(n+m), with Λ unbounded and generically infinite-rank, closed by item 3.
  The same reading is now in §0, §4, §5, item 4 and §6a(ii), and in VERDICT item 4 and the stop line.
  - ĥ_PARI = 2ĥ_Sil is stated.
  - David and Kronecker are labelled FROM MEMORY; neither is load-bearing, since item 3 closes on content.
  - No residual "rank 2 + bounded" claim remains.
- **S1 ✓.** HP(ii) holds for odd good p, with the proof note.
- **S2 ✓.** HP(ii′) (the d² formula) is credited and checked 9/9, and non-coprime pairs are off OPEN.
- **Lemma N wording ✓.**
- **AMEND §3 ✓.** It records the nits, including the PREREG forward reference, and lists the pre-edit copies (82ad01cd and e90bd984 are
  lost, as disclosed).
- **Final: NO CONFIRMED.**
  - Early stop (a) for H-N: Lemma W on the Néron–Tate form, plus item 3 on the finite part, with the mirror escaped only by loss of
    content (Theorem HP).
  - Rows K/D/M/Z/B close nothing.
  - OPEN: O_K ideal labels; h_K > 1 (including S4); bad primes; the archimedean part; non-integral P.

AI review by bb, NOT an operator read-back.
