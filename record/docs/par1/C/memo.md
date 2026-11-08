# PAR-1 track C: what breaks parity over F_q[T], and does ζ have it? (lead, 2026-10-20; rev 3, 2026-10-21)

conjecture1_proved = False. AI work. bb's REVIEW_C (8520ed06): PASS after C1–C4, applied in this rev 2 (pre-edit copy
memo_pre_rev2_b4800fdc.md). Nothing here is progress on RH. KT-PAR1 v3 is IN FORCE (PLAN 033c93b5); §4 is a
proposal for the gate. Done by the lead before the subagent reset, as a literature track (PLAN §2 C). Labels: **CITED-READ** (read at
source this session, file and line given), **FROM MEMORY**, **PROPOSED** (the lead's reading, for review).

**Sources** (downloaded 2026-10-20 to par1/C/refs/, text by pdftotext; line numbers are in the .txt files):
- Sawin–Shusterman, "On the Chowla and twin primes conjectures over F_q[T]", arXiv:1808.04001v2 (pdf 2f7bcb5d).
- Carmon–Rudnick, "The autocorrelation of the Möbius function and Chowla's conjecture for the rational function field",
  arXiv:1205.1599v3 (pdf 910fd4c0).
- Keating–Rudnick, "Squarefree polynomials and Möbius values in short intervals and arithmetic progressions", arXiv:1504.03444v2
  (pdf 0c5d99d4).
- Not read, not load-bearing below: Bary-Soroker; Katz's equidistribution theorems (used by Keating–Rudnick).

## 1. The regimes (answers v1's falsifier C, and bb's O3)

| paper | regime | anchor |
|---|---|---|
| Sawin–Shusterman, Chowla (Thm 1.3) | **fixed q**, with q > p²k²e²; X → ∞ (degree grows) | 1808.04001.txt:113–121 |
| Sawin–Shusterman, twin primes (Thm 1.1) | fixed q > 685090p²; X → ∞ | :57–62 |
| Carmon–Rudnick, Chowla (Thm 1.1) | **n fixed, q → ∞** | 1205.1599.txt:69–78 |
| Keating–Rudnick, Möbius in short intervals and APs | q → ∞ | 1504.03444.txt:14, :196 |

- Sawin–Shusterman call their key step "the removal of the 'parity barrier'" (1808.04001.txt:89–90). Their Remark 1.6 places the q → ∞
  results (Carmon–Rudnick and others) in the separate "large finite field limit" (:206–214).
- bb's O3 point is confirmed: full-interval Möbius sums vanish in degree n > 1 (1205.1599.txt:66, "For r = 1 and n > 1 we have
  Σ_{F∈M_n} µ(F) = 0").
- **Consequence.** The parity-breaker does not need q → ∞: Sawin–Shusterman work at fixed q. v1's early falsifier C fires, and v1's
  identification of the sign face with CORE's "two scales" (CORE :54) fails as stated. This is the outcome PLAN v3 §0 anticipated.
- **Three qualifications (bb's (c), C4).**
  - (i) The condition q > p²k²e² depends on k, so a fixed q gives k-point Chowla only for k < √q/(pe). The 2-point case needs
    q > 4e²p².
  - (ii) v1's wording "only Weil II at fixed q" is inexact. The fixed-q route also needs characteristic p (d(s^p) = 0) and q ≫ p.
    That is a size condition on F_q over F_p, i.e. base-field structure, not a second scale.
  - (iii) Pellet's formula is the input common to the Carmon–Rudnick (q → ∞) and Sawin–Shusterman (fixed q) routes.

## 2. The mechanism: parity is the sign of Frobenius

Both fixed-q and q → ∞ proofs start from the same identity.
- **Pellet's formula** (Carmon–Rudnick, 1205.1599.txt:83–87): for q odd, µ(F) = (−1)^{deg F} χ₂(disc F), with χ₂ the quadratic
  character of F_q.
- Sawin–Shusterman give the meaning (1808.04001.txt:146–152). For squarefree f, the parity of the number of prime factors is the sign,
  in the symmetric group, of Frobenius acting on the roots of f. In odd characteristic that sign is χ₂ of the discriminant, the
  resultant of f and f′.
- Sawin–Shusterman's fixed-q step (:136–156) uses characteristic p. For f = r + s^p the derivative is r′, independent of s, so
  µ(r + s^p) is essentially a quadratic Dirichlet character χ_{D_r}(s + c_r). Chowla then becomes a short sum of a Dirichlet character.
  They bound it geometrically, with vanishing cycles following Katz (:184–198), and the bound gets stronger as q grows relative to p
  (Remark 1.5, :200–204).

So over F_q[T], **parity is the sign of a Frobenius permutation**, and it is broken by three inputs:
- (a) a discriminant, which exists because f is a polynomial over a base field and has roots for Frobenius to permute;
- (b) a derivation that kills p-th powers (characteristic p), needed only for the fixed-q route;
- (c) Deligne–Katz geometry for the resulting character sums.

## 3. The number-field analogue (H-C), scored

- **H-C (PROPOSED statement).** An integer n would need a "Frobenius sign" sgn(n) = µ(n) computable as a quadratic character of a
  discriminant-like invariant of n, together with geometric control of its short sums.
- **What ℤ lacks.**
  - An integer is not a polynomial over a base field, so it has no roots for a Frobenius to permute and no discriminant whose
    character is µ(n). This is exactly the base object whose absence TWOLEG recorded: "an arithmetic analogue of the absolute point
    Spec k" (twoleg/gates/gate1.md:15, :35).
  - ℤ also has no derivation killing a large subring as d(s^p) = 0 does. Buium's p-derivations are an arithmetic analogue of d/dT, but
    they do not do this (FROM MEMORY).
- **Link to the sign face (PROPOSED, C3).** CORE's sign-source line lists "a relative Frobenius with a ψ-type fixed count" among the
  three missing pieces, which CORE itself labels "a literature-survey result, not a theorem" (CORE :66–68; ff1 :91). The lead's
  reading is that the same q-power Frobenius gives the ψ-type fixed count and, on the roots V(f), has sign (−1)^{deg f}µ(f) (Pellet).
  So in the function-field model one Frobenius is both the sign source and the parity-breaker.
- **What is missing over ℤ (C1; narrowed in rev 3 by the Siegel addendum).** The ABSOLUTE Frobenius route to parity-breaking is
  missing, and the sign source with it: an integer has no base field and no roots for a Frobenius to permute, and ζ (K = ℚ) has a
  trivial Galois group. A RELATIVE Frobenius route over ℤ does exist. In the OpenAI/Banks/Green proof of the non-existence of Siegel
  zeros (unrefereed preprints), χ(p) = −1 is read as Frob_p = σ in Gal(K/ℚ), giving a congruence α^p ≡ σ(α) mod p on ℤ[√d]. That congruence feeds a
  Stepanov-type multiplicity step and the product formula (CITED-READ: Banks Lemma 6.1, Green Lemma 5.1; see
  C/addendum_siegel.md rev 3, bb PASS). Run on ζ, it yields only a Chebyshev-direction bound: the ½ needs a rank-two lattice with
  nontrivial σ (addendum §2(g″), PROPOSED). This does not mean parity cannot be broken over ℤ. Other routes break it in
  specific problems without any sign source: Friedlander–Iwaniec (x² + y⁴), Heath-Brown (x³ + 2y³) and Matomäki–Radziwiłł, with
  Tao's and Tao–Teräväinen's logarithmic Chowla. These are FROM MEMORY, for B1 to read at source.
- **No collapse and no new candidate.** H-C presupposes the object TWOLEG and FF-1 found absent, so it is not a candidate under
  KT-PAR1 items 0–4. It names an already-recorded gap from a new side.

## 4. Proposed answers for the gate (for bb, then the user)

- **Gate question (c).** The function-field parity-breaker does not need q → ∞: Sawin–Shusterman break parity at fixed q, so v1's
  two-scales identification fails (falsifier C fires). Qualifications: the fixed-q route needs characteristic p and q ≫ p, with
  k-point Chowla only for k < √q/(pe); that is base-field structure, not a second scale; and Pellet's formula is common to both
  routes.
- **Sign face, under KT-PAR1 v3 §3: UNDECIDED, leaning NOT parity (C2).**
  - SUPPORTED is unavailable: it needs an 𝒮-premise argument and a twin, and there are none.
  - The Pellet coincidence is model-specific and one-way. Over ℤ, parity is broken in specific problems by routes with no sign
    source (C1).
  - Branch 2 applies in principle: the absent absolute point is unmoved by exact Λ data or by those parity-breaking inputs. But
    persistence cannot be demonstrated for an undefined object, and the record says only "not known", which is not a theorem.
  - Recorded finding: in the function-field model the parity-breaker is the sign of Frobenius (CITED-READ: Pellet; Sawin–Shusterman
    :146–152). Its identification with CORE's missing relative Frobenius is the lead's PROPOSED reading (C3).
- **Nothing new about RH.** This links two recorded gaps; it does not narrow either.

Owed: Bary-Soroker and Katz were not read; nothing above rests on them. Buium is FROM MEMORY and not load-bearing.
