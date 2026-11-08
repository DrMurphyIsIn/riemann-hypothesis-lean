# CE-1/TC: the Turing-constant question (Amberger's "factor of 2") and whether Platt–Trudgian 2021 is affected

> **Revision v2 (2026-10-19), on bb's note N1 (REVIEW_TC 139867d0, memo v1 e9fa3ff6 recorded HOLDS):** §2.3 now states
> that its PROVED argument fixes N(t1) from above only, and adds the lower-side (backward-window) step. Nothing else
> changed; the verdict on (2) is unchanged. Pre-edit copy: out/memo_pre_v2.md (e9fa3ff6).
> **Revision v3 (2026-10-19), on bb's note N4 (v2 499bbfdf recorded HOLDS):** the §2.3 parenthetical on the bracket
> width corrected to 2c/h + 2c'/h' (so h = h' > 4c, about 64 zeros at 3·10^12), replacing "h, h' > 2(a + b log T), a
> few hundred". Nothing else changed.

Track CE-1/TC, 2026-10-19. AI work (Claude, Fable 5.1, [session id], teammate of the Riemann
researcher lead). conjecture1_proved = False. Nothing here is a claim about the cloud session's window; bb reviews that.

Labels: **PROVED** (my own derivation, written out below); **CITED-READ** (read in the source itself, location given);
**CITED-SECOND** (seen only as quoted elsewhere, quoting source named); **COMPUTED** (my arithmetic, floating point,
not load-bearing); **FROM MEMORY** (never load-bearing); **NOT ESTABLISHED**.

Source files I read are copied in `sources/` next to this memo (PDFs and the pdftotext extractions; Brent 1979 is a
scan without a text layer and was read page by page as images).

---

## 0. Ten-line labelled summary

1. Amberger (arXiv 2512.23064v3, 4 Jan 2026, unrefereed) states, p. 3 after Theorem 1.1: "there is a minor mistake in
   Lehman's argument and ... the lower bound on K is off by a factor of 2. This error is also present in Brent's and
   Trudgian's estimates for K." His corrected Theorem 2.3 has 3π where Brent–Lehman–Trudgian have 6π. **CITED-READ.**
2. I re-derived the Gram-block form of Turing's method from the S1 bound alone (§1.3). The argument proves
   K > (1/3π)·log(g_p/2π)·(a + b log g_p), i.e. Amberger's constant. The 6π statements (Brent Thm 3.2, Trudgian Thm 2.1
   and Cor. 2.3) are **not supported by that argument**: both inequalities in the chain are essentially tight, so no
   rearrangement of the same ingredients recovers the factor. **PROVED.**
3. The factor enters between the S1 bound and the block count, at the step Brent calls "Theorem 4 of Lehman"
   (Brent p. 1365, inequality (3.5)). Brent's (3.5) coefficients 0.152 and 0.0091 are exactly (A log 2π + B)/4π and A/4π
   with Lehman's (A, B) = (0.114, 1.70); the correct chain needs 1/2π there. **CITED-READ (Brent) + COMPUTED.**
4. Lehman 1970 is Proc. London Math. Soc. (3) 20, 303–320 (not Math. Comp. 24 as in the brief); Wiley, paywalled,
   unreachable from here. Where inside Lehman the slip sits (Lemma 16 vs the proof of Theorem 4) is **NOT ESTABLISHED**.
   Lemma 16 as quoted by Amberger agrees with my own integration by parts, so the slip is presumably in Theorem 4.
5. Verdict on (1): **I agree with Amberger.** The 6π theorems are unproved as stated, not refuted (no counterexample is
   known; Brent's 15 Rosser failures to 75·10^6 zeros were all compensated by an adjacent block, p. 1365).
6. At g_p = H0 = 3 000 175 332 800 the corrected requirement with Trudgian 2011's constants (2.067, 0.059) is
   K > 10.73, so 11 blocks (Trudgian Cor. 2.3 gives 5.72, so 6; "2 × Trudgian" gives 11.44; Amberger's own constants
   give 9.15, so 10). **COMPUTED.**
7. Platt–Trudgian 2021 (read in full, arXiv 2004.09765v1, 8 pp.) contains no K, no Gram blocks, no Rosser's rule: it
   says only "We used the algorithm described in [21]" (Platt 2017) and "a variation of Turing's method (see [34, 35])"
   (Trudgian 2011, 2016). **CITED-READ.**
8. Platt 2017, Math. Comp. 86, §4.1 (author's accepted manuscript, read in full): Turing's method is Booker's integral
   form, I_comp = ∫_{t1}^{t3} N(t) dt against I_max = 2.067 + 0.059 log t3 + ∫_{t1}^{t3}(θ/π + 1) dt, accepted when
   I_max − I_comp < t3 − t2. The S1 bound (Trudgian 2011 Thm 2.2) is used directly; Gram blocks never appear. The same
   form is in Platt's GRH paper (arXiv 1305.3087 §3, Thm 3.2). **CITED-READ.** I re-derived the integral criterion and it
   is correct with the S1 bound in its natural normalisation (§2.3). **PROVED.**
9. Verdict on (2): **PT21's count at H0 is not affected by the factor of 2**, because the quantity that is off by 2 (the
   Gram-block count K) is not an input to their method. Their only Turing-method input is the S1 bound, which Amberger
   does not dispute (he improves it; his Table on p. 15 lists Trudgian's values beside his own without objection).
10. What PT21 does not give: the actual t1, t2, t3 and the margins Δ at the top of the range, and whether the 2011 or
    the 2016 constants were used. None of that bears on the factor-2 question. Side note for bb: FLINT's
    `acb_dirichlet_turing_method_bound` is ceil(min(Brent (3.2), Trudgian Cor. 2.3)) and is consumed by
    `isolate_hardy_z_zero.c`; FLINT's Gram-block Turing step therefore inherits the 6π constant. **CITED-READ (source).**

---

## 1. Question 1: is Amberger's factor-of-2 claim correct?

### 1.1 What Amberger states (CITED-READ, arXiv 2512.23064v3, sources/amberger.pdf)

- p. 2, Theorem 1.1 (Brent–Lehman [Bre79, Theorem 3.2]), quoted as: "Let a and b be positive real constants that
  satisfy |S1(t2) − S1(t1)| ≤ a + b log t2 for all t2 > t1 ≥ t0. Furthermore, let K consecutive Gram Blocks with union
  [g_n, g_p) satisfy Rosser's rule, such that g_n ≥ t0 and K ≥ (b/6π) log² g_p + ((a − b log 2π)/6π) log g_p, then
  N(g_n) ≤ n + 1 and N(g_p) ≥ p + 1."
- p. 3, first paragraph: "Regrettably, however, there is a minor mistake in Lehman's argument and the due to that the
  lower bound on K is off by a factor of 2. This error is also present in Brent's and Trudgian's estimates for K. We
  will present a corrected version of this theorem in section 3."
- p. 3, Theorem 2.3 (the corrected version): same hypotheses with |S1(t2) − S1(t1)| ≤ a + b log log t2 + c log t2, and
  "K > (1/3π)(log(g_p/2π) + 0.048π²/g_p²)(a + b log log g_p + c log g_p), then N(g_n) ≤ n + 1 and N(g_p) ≥ p + 1."
  Remark 2.4: "Substituting b = 0 and neglecting the very small O(g_p^{−2}) error term yields the corrected version of
  Theorem 1.1."
- p. 4, Lemma 3.1 ([Leh70, Lemma 16]): with κ(t) = θ(2πt)/2π, "|∫_y^x S(2πt)κ'(t) dt| ≤ (1/4π)(log x + 0.012/x²)
  max_{y≤t≤x}|S1(2πx) − S1(2πt)| for t* < y < x. Equivalently, |∫_{2πy}^{2πx} S(t)θ'(t) dt| ≤ (1/2)(log x + 0.012/x²)
  max_{y≤t≤x}|S1(2πx) − S1(2πt)|."
- pp. 4–5, proof of Theorem 2.3: for a Gram block [g_m, g_{m+k}) inside the union, assuming N(g_n) = n + 1 + 2q with
  q ≥ 1, he gets (1/π)∫_{g_m}^{g_{m+k}} S(t)θ'(t) dt ≥ 1 + k/2, sums over the K blocks to ∫_{g_n}^{g_p} Sθ' dt ≥
  π(K + (p − n)/2) ≥ 3πK/2 (using p − n ≥ K), and contradicts Lemma 3.1. The other direction (q' < 0) is symmetric.
- p. 15, last paragraph: with his constants "one needs 9 consecutive Gram blocks that satisfy Rosser's rule to apply
  theorem 2.3 at height ≤ 3.6·10^12".
- Amberger's reference [Leh70] is "Proc. Lond. Math. Soc. 3.20 (1970), pp. 303–320". The paper does not say anything
  about Platt–Trudgian 2021 beyond citing it (p. 2) for the 3·10^12 height; a grep of the full text for "Platt" finds
  only that citation and the bibliography entry.
- Acknowledgement, p. 16: "I thank Andrew Fiori for pointing out a mistake in a previous version of this paper." (v3
  is the third version in a week: v1 28 Dec 2025, v2 30 Dec, v3 4 Jan 2026.)

### 1.2 The original statements

**Brent 1979, Math. Comp. 33 (148), 1361–1372 (CITED-READ, scan sources/brent1979.pdf, read as page images).**

- p. 1364, Theorem 3.1 (Lehman's version of Turing's theorem): "If A = 0.114, B = 1.71, C = 168π, and C < u < v, then
  |∫_u^v S(t) dt| < A·ln(v) + B." Brent writes: "We give Lehman's version [12] of the theorem, as Turing's constants A
  and B are larger than necessary, and his proof is incorrect."
- p. 1364, Theorem 3.2: "If K consecutive Gram blocks with union [g_n, g_p) satisfy Rosser's rule, where
  (3.2) K ≥ 0.0061[ln(g_p)]² + 0.08 ln(g_p), then (3.3) N(g_n) ≤ n + 1 and (3.4) N(g_p) ≥ p + 1."
- p. 1365, proof: "Since p − n ≥ K, it follows from (3.2) that (3.5) K + ½(p − n) > 0.152 ln(g_p/(2π)) +
  0.0091[ln(g_p/(2π))]². The result now follows from Theorem 4 of Lehman [12] (which is itself a consequence of
  Theorem 3.1)."
- p. 1364, definitions: a Gram block of length k is [g_j, g_{j+k}) with g_j, g_{j+k} good and the interior Gram points
  bad; "We say that B_j satisfies 'Rosser's rule' if Z(t) has at least k zeros in B_j."
- p. 1365, §4: Brent found the required sign changes, "ran the computation a little further" to get 4 Gram blocks in
  [g_n, g_{n+5}) all satisfying Rosser's rule, and applied Theorem 3.2 at n = 75,000,000. His 15 Rosser-rule failures
  each had k − 2 zeros with "the preceding or following Gram block of length k'" containing k' + 2 zeros.

**Trudgian 2011, Math. Comp. 80 (276), 2259–2279 (CITED-READ, arXiv 0903.1885v3, sources/trudgian2011.pdf).**

- §2.1: "Brent [3, Thm 2] used the result of Lehman [op. cit., Thm 4] to prove the following. Theorem 2.1
  (Lehman–Brent). If N consecutive Gram blocks with union [g_n, g_p) satisfy Rosser's Rule, where
  (2.1) N ≥ (b/6π) log² g_p + ((a − b log 2π)/6π) log g_p, then N(g_n) ≤ n + 1; N(g_p) ≥ p + 1." Trudgian does not
  re-derive (2.1); he cites Brent and Lehman for it.
- Theorem 2.2: "If t2 > t1 > 168π, then |∫_{t1}^{t2} S(t) dt| ≤ 2.067 + 0.059 log t2." (Proved in §2.2–2.3.)
- Corollary 2.3: "If N consecutive Gram blocks with union [g_n, g_p) satisfy Rosser's Rule where N ≥ 0.0031 log² g_p +
  0.11 log g_p, then N(g_n) ≤ n + 1; N(g_p) ≥ p + 1." Followed by: "in order to apply Turing's Method at height
  g_p = 2π·10^12, one needs to find only 6 Gram blocks in which the Rosser Rule is valid."
- Footnote 2 defines Gram blocks with "Rosser's Rule then states that a Gram block of length p contains exactly p
  zeroes"; the bound (2.1) is the Brent–Lehman form with Theorem 2.2's constants substituted: 0.059/6π = 0.00313 and
  (2.067 − 0.059·log 2π)/6π = 0.1039, rounded up to 0.0031 (sic, down) and 0.11.
- His reference [11] for Lehman is "Proceedings of the London Math Soc" (1970).

**Trudgian 2016, "Improvements to Turing's Method II", Rocky Mountain J. Math. 46 (1), 325–332 (CITED-READ, arXiv
1406.3416v2, sources/trudgian2016.pdf).** Theorem 1: |∫_{t1}^{t2} S(t) dt| ≤ 1.698 + 0.183 log log t2 + 0.049 log t2 for
t2 > t1 > 10^5, with Table 1 giving (a, b, c) per height (row 10^12: 1.764, 0.179, 0.047). This paper improves the S1
bound only; it contains no Gram-block statement. Its reference [5] for Lehman 1970 is again Proc. Lond. Math. Soc.
(3) 20, 303–320.

**Lehman 1970 (NOT READ).** "On the distribution of zeros of the Riemann zeta-function", Proc. London Math. Soc. (3)
20 (1970) 303–320. The brief gave Math. Comp. 24; that is wrong (Lehman's Math. Comp. paper is the 1966 "Separation of
zeros", vol. 20, 523–541). Wiley's page returns 403 to this session; the Wayback Machine has no copy; no other legal
copy was found. So Lehman's Lemma 16 and Theorem 4 are CITED-SECOND only: Lemma 16 via Amberger's Lemma 3.1 (quoted
above), Theorem 4 only via Brent's (3.5) and Trudgian's attribution.

### 1.3 My derivation (PROVED)

Notation: θ(t) = Im log Γ(1/4 + it/2) − (t/2) log π; θ(g_n) = nπ; N(t) = 1 + θ(t)/π + S(t) (Brent (3.1)); S1(t) =
∫_0^t S(u) du. A Gram block [g_m, g_{m+k}) has (−1)^m Z(g_m) > 0, (−1)^{m+k} Z(g_{m+k}) > 0, and (−1)^{m+j} Z(g_{m+j}) ≤ 0
for 0 < j < k. Rosser's rule for the block: at least k zeros of ζ in [g_m, g_{m+k}) (Brent's definition; "exactly k" is
stronger and implies it). Hypothesis: K consecutive Gram blocks tile [g_n, g_p), all satisfying Rosser's rule, and the
S1 bound |S1(t2) − S1(t1)| ≤ M(t2) := a + b log t2 for t2 > t1 ≥ t0 with g_n ≥ t0.

**Step 0 (parity).** At a good Gram point g_j, N(g_j) ≡ j + 1 (mod 2). (Standard: the sign of Z(g_j) is (−1)^j times
(−1)^{N(g_j) − 1}, as both Brent §3 and Amberger p. 4 use. I take it as the common ground of all parties.) So
N(g_n) = n + 1 + 2q for an integer q, and the claim N(g_n) ≤ n + 1 is q ≤ 0.

**Step 1 (sign pattern inside a block).** Interval j of the block is (g_{m+j}, g_{m+j+1}), 0 ≤ j ≤ k − 1. Writing
s_j for the sign of (−1)^{m+j} Z(g_{m+j}) (s_0, s_k > 0, s_j ≤ 0 inside), Z(g_{m+j}) has sign (−1)^{m+j} s_j, so the
signs of Z at the two ends of interval j multiply to −s_j s_{j+1}. For j = 0 and j = k − 1 this is ≥ 0 (same sign:
an even number of sign changes, possibly none); for 1 ≤ j ≤ k − 2 it is ≤ 0 (opposite signs: an odd number, at least
one). Hence for t in interval j with j ≥ 1 there are at least j − 1 zeros of Z in [g_m, t) (one in each of the
interior intervals 1, …, j − 1), and nothing is guaranteed for j = 0.

**Step 2 (lower bound on S inside the union, assuming q ≥ 1).** Each earlier block contributes at least its length,
so for every block start g_m in the union, N(g_m) ≥ N(g_n) + (m − n) = m + 1 + 2q. With Step 1, for t in interval j:
N(t) ≥ m + 1 + 2q (j = 0), N(t) ≥ m + j + 2q (1 ≤ j ≤ k − 1). With x = θ(t)/π ∈ (m + j, m + j + 1) and
S = N − 1 − x this gives S(t) ≥ m + 2q − x (j = 0) and S(t) ≥ m + j − 1 + 2q − x (j ≥ 1). These are exactly Amberger's
inequalities (p. 4). His sentence "Z(t) changes sign in each interval … for all j ∈ [1, …, k − 1]" overstates Step 1
for the last interval, but the bound he uses for interval j only needs the j − 1 interior intervals before it, so
the overstatement is harmless.

**Step 3 (integrate against θ', substitute x = θ/π).** Since θ' > 0 for t > 7, dx = θ'(t) dt/π and
(1/π)∫_{g_m}^{g_{m+k}} S θ' dt ≥ ∫_m^{m+1}(m + 2q − x) dx + Σ_{j=1}^{k−1} ∫_{m+j}^{m+j+1}(m + j − 1 + 2q − x) dx
= (2q − 1/2) + (k − 1)(2q − 3/2) = 2kq − 3k/2 + 1 ≥ k/2 + 1 for q ≥ 1 (checked symbolically; the q = 1 value is
k/2 + 1, and the expression increases with q). Summing over the K blocks, Σk = p − n:
  ∫_{g_n}^{g_p} S(t) θ'(t) dt ≥ π(K + (p − n)/2) ≥ 3πK/2  (as p − n ≥ K).                                (L)
This lower bound is essentially tight for the hypotheses: a configuration with no zero in interval 0, exactly one in
each interior interval and two at the far right of interval k − 1 of every block satisfies Rosser's rule and attains
the Step 2 bounds up to the positions of the zeros within their intervals. So no stronger lower bound is available
from "K Rosser blocks" alone.

**Step 4 (upper bound by integration by parts).** Let T1 = g_n, T2 = g_p, F(u) = S1(u) − S1(T2), so F' = S a.e.,
F(T2) = 0, |F| ≤ M(T2) on [T1, T2]. Then
  ∫_{T1}^{T2} S θ' du = [F θ']_{T1}^{T2} − ∫_{T1}^{T2} F θ'' du = −F(T1) θ'(T1) − ∫_{T1}^{T2} F θ'' du,
and since θ' > 0 and θ'' > 0 on the range (θ'(t) = ½ log(t/2π) − 1/(48t²) − …, θ''(t) = 1/(2t) + …),
  |∫_{T1}^{T2} S θ' du| ≤ M(T2)[θ'(T1) + (θ'(T2) − θ'(T1))] = M(T2) θ'(T2) ≤ ½ log(g_p/2π) · M(g_p) + (tiny).   (U)
Writing g_p = 2πx this is ½ log x · M, which is Amberger's Lemma 3.1 (Lehman's Lemma 16 as he quotes it, including
the 1/4π in κ-units since dκ = dθ/2π). So Lemma 16 as quoted is right, and its constant is the natural one.

**Step 5 (combine).** If q ≥ 1, (L) and (U) give 3πK/2 ≤ ½ log(g_p/2π)·M(g_p), i.e.
  K ≤ (1/3π) · log(g_p/2π) · (a + b log g_p).
Hence K > (1/3π) log(g_p/2π)(a + b log g_p) forces q ≤ 0, N(g_n) ≤ n + 1; symmetrically N(g_p) ≥ p + 1. This is
Amberger's Theorem 2.3 with b = 0 (his c is my b), up to his explicit O(g_p^{−2}) term. Expanding,
(1/3π)[b log² g_p + (a − b log 2π) log g_p − a log 2π], which is **twice** the Brent–Lehman–Trudgian threshold
(b/6π) log² g_p + ((a − b log 2π)/6π) log g_p, apart from the harmless −a log 2π/3π.

**Where the factor enters.** Brent's (3.5) is K + ½(p − n) > 0.152 ln(g_p/2π) + 0.0091 ln²(g_p/2π). By (L) and (U)
the contradiction needs π(K + ½(p − n)) > ½ log(g_p/2π)·(A log g_p + B), i.e. K + ½(p − n) > (1/2π) log(g_p/2π)(A log g_p
+ B) = (1/2π)[A ln² x + (A ln 2π + B) ln x] with x = g_p/2π. With Lehman's (A, B) = (0.114, 1.70): the 1/2π version
has coefficients 0.3039 and 0.01814; the 1/4π version has 0.15195 and 0.009072, which are Brent's 0.152 and 0.0091
to the digits printed (COMPUTED; B = 1.70 rather than Brent's printed 1.71 fits better, and Trudgian also records
Lehman's a = 1.7). So Brent's (3.5), which he attributes to Lehman's Theorem 4, carries 1/4π where the argument
supports only 1/2π. The step (3.2) ⇒ (3.5) in Brent is fine (it is the p − n ≥ K step), and Theorem 3.1 (the S1
bound) is not at issue. Trudgian's Theorem 2.1 copies Brent's form and his Cor. 2.3 substitutes his Theorem 2.2 into
it, so both inherit the same 1/4π. Whether Lehman's own text has the slip in the lower bound of Theorem 4 (e.g. a
Gram interval has κ-length ½, not 1, since κ(g_j/2π) = j/2) or elsewhere is NOT ESTABLISHED, Lehman being unread.

### 1.4 Verdict on (1)

I agree with Amberger: the Gram-block form of Turing's method, as stated by Lehman (via Brent), Brent (Thm 3.2) and
Trudgian (Thm 2.1, Cor. 2.3), requires about twice as many Rosser blocks as those statements say, if it is to follow
from the S1 bound by the standard argument. Precisely:

- The 6π statements are **unproved as written**; they are not refuted. A refutation would need K Rosser blocks with
  N(g_n) ≥ n + 3 (or N(g_p) ≤ p − 1) and K between the two thresholds. Nothing of the kind is on record; Brent's
  15 failures to 75·10^6 zeros were each compensated by the adjacent block (p. 1365), and Rosser-rule failures with
  a compensating block several blocks away would be the place to look (not done here, not needed).
- Amberger's corrected Theorem 2.3 is correct by my derivation, given Lemma 16 (which I re-derived in Step 4).
- Amberger's wording about where the mistake sits ("Lehman's argument") is plausible but, with Lehman unread, I can
  only place it at the Lehman-Theorem-4 step as Brent uses it.

**Thresholds (COMPUTED, double precision, not load-bearing)** at g_p = H0 = 3 000 175 332 800 (log g_p = 28.7297,
log(g_p/2π) = 26.8918):

| rule | value | blocks |
|---|---|---|
| Trudgian 2011 Cor. 2.3 (as printed) | 5.719 | 6 |
| Brent 1979 (3.2) (Lehman's constants) | 7.333 | 8 |
| 2 × Trudgian Cor. 2.3 (the memo's "doubled") | 11.438 | 12 |
| corrected (1/3π) with Trudgian 2011 (2.067, 0.059) | 10.734 | 11 |
| corrected (1/3π) with Trudgian 2016 (1.698, 0.183, 0.049) | 10.615 | 11 |
| corrected (1/3π) with Lehman (1.70, 0.114) | 14.196 | 15 |
| Amberger Thm 2.3 with his (1.680, 0.186, 0.0314) | 9.150 | 10 |

At g_p = 2π·10^12 the corrected value with Trudgian 2011's constants is 11.157 (12 blocks) against Trudgian's
printed "only 6". Amberger's "9 blocks at ≤ 3.6·10^12" matches 9.15 < 9.48 (the value at 2π·10^12) only if his
Table 3 constants for that height are slightly better than the (1.680, 0.186, 0.0314) row; I did not re-derive his
Table 3.

---

## 2. Question 2: is Platt–Trudgian 2021 affected?

### 2.1 What PT21 says (CITED-READ, arXiv 2004.09765v1, 8 pp., read in full; sources/pt21.pdf)

- Theorem 1: "The Riemann hypothesis is true up to height 3 000 175 332 800. That is, the lowest 12 363 153 437 138
  non-trivial zeroes ρ have ℜρ = 1/2."
- §2, first paragraph: "We used the algorithm described in [21]. In common with all modern partial verifications of
  the Riemann hypothesis, the algorithm computes values of the completed zeta function on the half line and counts
  sign changes therein. Each sign change represents a zero of zeta on the half line. Using a variation of Turing's
  method (see [34, 35]), we can confirm that all the expected zeroes have been accounted for, so none lie off the half
  line and the Riemann hypothesis holds in the given range."
- [21] = D. J. Platt, "Isolating some non-trivial zeros of zeta", Math. Comp. 86 (2017) 2449–2467; [34] = Trudgian
  2011; [35] = Trudgian 2016 ("Improvements to Turing's Method II").
- §2 also: the code was rewritten to Arb; zeros were not isolated, only counted ("the default lattice sampling rate we
  used (about 0.01) was sufficient to isolate 999 997.5 out of every 1 000 000 zeroes"); 7.5 million core hours.
- The words "Gram", "Rosser", "block" and any K do not occur in the paper.

### 2.2 How the cited algorithm applies Turing's method (CITED-READ)

**Platt 2017, §4.1 "Turing's Method" (author's accepted manuscript via the Wayback Machine, sources/platt2017.pdf,
pp. 6–7 of the manuscript).** Quoting:

- "Providing a reference to confirm that all the non-trivial zeros have been accounted for was addressed in Turing's
  last publication [28] and subsequently corrected and improved by Lehman [15] and further improved by Trudgian [27].
  Specifically, we have the following two Theorems."
- Theorem 4.1: S(t) := (1/π) Im ∫_∞^{1/2} (ζ'/ζ)(σ + it) dσ (upper semi-continuous at zeros), and
  (4.2) N(t) = (1/π) Im log Γ((1/2 + it)/2) − t log π/(2π) + 1 + S(t). "Proof. See, for example, page 128 of Edwards."
- Theorem 4.2 (Trudgian): "For t2 > t1 > 168π … |∫_{t1}^{t2} S(t) dt| ≤ 2.067 + 0.059 log t2. Proof. This is Theorem
  2.2 of [27]."
- "To exploit these results, assume we have 168π < t1 < t2 < t3 and we have located some zeros in [t1, t3]. We use
  these zeros to estimate I_comp = ∫_{t1}^{t3} N(t) dt = N(t1)(t3 − t1) + ∫_{t1}^{t3} N(t) − N(t1) dt. Note that even
  though we do not know N(t1) a priori, we know it to be an integer and Theorem 4.2 will allow us to determine which
  one. We now compute I_max = 2.067 + 0.059 log t3 + ∫_{t1}^{t3} [(1/π) Im log Γ((1/2 + it)/2) − t log π/(2π) + 1] dt
  and compare it with I_comp. Suppose I_max − I_comp = Δ and Δ < t3 − t2, then we have accounted for all the zeros in
  [t1, t2]. If not, we look again with a finer lattice of values."
- §5: "Turing's method confirms that these are the only zeros in that range, so we have; Theorem 5.1. Let ρ be a
  non-trivial zero of the Riemann zeta function with |ℑρ| ≤ 3.0610046 × 10^10. Then ρ is simple and ℜρ = 1/2."

**Platt, "Numerical computations concerning the GRH", arXiv 1305.3087 §3 (CITED-READ, sources/platt_grh.pdf):** the
same construction for Dirichlet L-functions, "a variation on Turing's method from [19], extended by Rumely and
Trudgian", via Booker's Theorem 3.1 integrated over [t0, t0 + h] (his Theorem 3.2), with Rumely's and Trudgian's S1
constants (Theorem 3.3). Again no Gram blocks.

So the "variation of Turing's method" PT21 refers to is the integral (Booker/Platt) form: the S1 bound is used
directly on ∫N dt, and the Gram-block count K never appears.

### 2.3 Why the factor of 2 cannot enter this form (PROVED)

Let n_f(t) be the number of sign changes of the completed function found in (0, t] (so n_f(t) ≤ N(t) for every t; a
sign change is a zero), and suppose the candidate value at t1 is n_f(t1) =: M. Suppose, for contradiction, that a zero
was missed below t2, i.e. there is τ ≤ t2 with N(τ) ≥ n_f(τ) + 1. Then for every t ≥ τ, N(t) = N(τ) + #zeros in (τ, t]
≥ n_f(τ) + 1 + (n_f(t) − n_f(τ)) = n_f(t) + 1, because the sign changes found in (τ, t] are among those zeros. Hence
∫_{t1}^{t3} N(t) dt ≥ ∫_{t1}^{t3} n_f(t) dt + (t3 − τ) ≥ I_comp + (t3 − t2), where I_comp is Platt's integral built from
N(t1) = M and the found zeros (which is exactly ∫ n_f). But by (4.2) and Theorem 4.2, ∫_{t1}^{t3} N dt = ∫(θ/π + 1) dt +
(S1(t3) − S1(t1)) ≤ I_max. So I_max − I_comp ≥ t3 − t2, contradicting Δ < t3 − t2. Therefore no zero is missed below
t2, and N(t) = n_f(t) on [t1, t2] (in particular N(t1) = M). The S1 bound enters in its natural normalisation
(∫S dt ≤ a + b log t3, no κ, no Gram spacing), so there is no place for the 1/4π-versus-1/2π slip. The only
external input is Theorem 4.2 itself (Trudgian 2011 Thm 2.2), and if the 2016 constants were used, Trudgian 2016
Thm 1; Amberger disputes neither (he lists Trudgian's [Tru16] values next to his own on p. 15 as the comparison
baseline, with no objection, and improves them).

**Limitation of the argument above, and the lower side (added in v2 on bb's note N1).** The paragraph above uses
only the upper half of the two-sided bound |∫S| ≤ a + b log t3, and it fixes N(t1) from above only: it takes M to be a
certified count of all sign changes in (0, t1], so that M ≤ N(t1) is given (every certified sign change is a zero),
and then shows N(t1) ≤ M. In a computation cut into segments, N(t1) is not known that way at the start of a segment,
and Platt's remark "we know it to be an integer and Theorem 4.2 will allow us to determine which one" needs a lower
side too. That side comes from a backward window and the lower half of the same bound. **PROVED:** fix T > 168π and
h > 0 with T − h > 168π; for t ∈ [T − h, T] let Ñ'(t) be the number of zeros in (t, T], so N(t) = N(T) − Ñ'(t), and
let n'_f(t) ≤ Ñ'(t) be the number of certified sign changes in (t, T]. Integrating (4.2) over [T − h, T],
  N(T)·h − ∫_{T−h}^{T} Ñ'(t) dt = ∫_{T−h}^{T} (θ/π + 1) dt + (S1(T) − S1(T − h)) ≥ ∫_{T−h}^{T} (θ/π + 1) dt − (a + b log T),
so N(T) ≥ (1/h)[∫_{T−h}^{T} (θ/π + 1) dt − (a + b log T) + ∫_{T−h}^{T} n'_f(t) dt]: zeros found below T push N(T) up.
The forward window [T, T + h'] with the upper half gives, as in the paragraph above with t1 = T,
N(T) ≤ (1/h')[∫_T^{T+h'} (θ/π + 1) dt + (a + b log(T + h')) − ∫_T^{T+h'} n_f(t) dt]. When the bracket has width < 1
(the width is at most 2c/h + 2c'/h' with c = a + b log T, c' = a + b log(T + h'), so for instance h = h' > 4c suffices;
at T ≈ 3·10^12, c = 3.762 and 4c ≈ 15 in units of t, about 64 zeros), the integer N(T) is fixed, and the forward argument
then certifies the found zeros complete on [T, t2]. Both halves use the S1 bound in its natural normalisation, with
no Gram points and no block count, so the conclusion of this section (no place for the 1/4π-versus-1/2π slip) is
unchanged. Whether Platt's implementation fixes N(t1) by such a backward window or by chaining a serial count from
t = 0 across abutting segments is not stated in Platt 2017 or PT21 (NOT ESTABLISHED); either route is free of K.

### 2.4 Verdict on (2), and what is missing

- **PT21's count at H0 is not affected by the corrected (doubled) Gram-block requirement**, because PT21 does not use
  the Gram-block form of Turing's method at all; the quantity that is off by 2 is not one of its inputs. The
  statement "under the corrected requirement their count still holds" is therefore true in the strong sense that
  the requirement does not apply to their method, not in the weak sense that they happened to have enough blocks.
- This rests on the identification of PT21's method with Platt 2017 §4.1, which PT21 makes explicitly ("We used the
  algorithm described in [21]") and which the citation of [34, 35] (S1 bounds, no Gram-block content in [35])
  corroborates. PT21 itself does not restate the criterion.
- **Not in PT21 and not recoverable from it:** the actual values of t1, t2, t3 (or h) used near H0, the computed margins
  Δ, and whether the 2011 constants (2.067, 0.059) or the 2016 ones (1.698, 0.183, 0.049) were used. If one wanted to
  audit the Turing step of PT21 itself (as opposed to its exposure to the factor of 2), those are the missing data,
  and they would have to come from the authors' code or logs. Nothing in the present question needs them.
- **Platt 2017's own 3.06·10^10 verification** (Theorem 5.1) is likewise in the integral form and likewise unaffected.
- **Brent 1979** and every verification that used the Gram-block form with the 6π constant (Brent; van de Lune et al.,
  Wedeniwski, Gourdon as far as they followed Brent; FLINT's `acb_dirichlet_turing_method_bound`, see below) have a
  Turing step whose proof, as published, supports only the doubled K. Whether their actual block counts met the
  doubled requirement is not examined here (Brent's 4 blocks at n = 75·10^6, where his (3.2) gives 3.21, against a
  corrected 6.02 with Lehman's constants at g ≈ 3.26·10^7, would not; this is COMPUTED and noted only as an
  illustration, not pursued).

### 2.5 Side note: FLINT (CITED-READ, source files fetched from github.com/flintlib/flint main, 2026-10-19)

`src/acb_dirichlet/turing_method_bound.c` computes b1 = 0.0061 log² g_p + 0.08 log g_p (Brent (3.2)), b2 = 0.0031 log²
g_p + 0.11 log g_p (Trudgian Cor. 2.3) and returns ceil(min(b1, b2)); the docstring (doc/source/acb_dirichlet.rst
l. 685–690) says it is "an upper bound B for the minimum number of consecutive good Gram blocks sufficient to count
nontrivial zeros … using Turing's method [Tur1953] as updated by [Leh1970], [Bre1979], and [Tru2011]." It is called
from `isolate_hardy_z_zero.c` (l. 703 and 798), the machinery behind FLINT's Hardy-Z zero isolation and Gram-point
zero counting. So FLINT's Gram-block Turing step carries the 6π constant. This matters to bb only insofar as the CE-1
memo (§2.2, run `cal_low`) used FLINT's `zeta_nzeros` as an "independent" counter; I make no claim about that run.

---

## 3. Not established

- Lehman 1970 at source (Proc. London Math. Soc. (3) 20, 303–320; Wiley 403; no archive copy). Hence: the exact text
  of Lehman's Lemma 16 and Theorem 4, and the precise line where the factor is lost. Lemma 16 is known to me only as
  Amberger quotes it (and it agrees with my Step 4); Theorem 4 only through Brent's (3.5).
- Brent's Theorem 3.1 constant B: Brent prints 1.71, his (3.5) fits 1.70, Trudgian records 1.7. Immaterial here.
- The published (AMS) version of Platt 2017: I read the author's accepted manuscript from the Bristol repository via
  the Wayback Machine; the AMS and Bristol pages block this session. The journal version may differ in wording.
- PT21's actual Turing parameters (t1, t2, t3, Δ, which S1 constants). Not in the paper.
- Amberger's Theorem 2.1 (his improved S1 bound) and his Table 3: not checked; not needed for either question.
- Whether any historical Gram-block verification (Brent 1979 and successors) met the corrected requirement.
- Whether a counterexample to the 6π statements exists (a Rosser-rule failure compensated ≥ K_6π blocks away).
- Anything about the cloud session's production window (K used, blocks found): by instruction, left to bb. The only
  relevant number I supply is the corrected threshold at H0, 10.73 with Trudgian 2011's constants (COMPUTED).

## 4. Sources and reachability

| source | how read | label |
|---|---|---|
| Amberger, arXiv 2512.23064v3 | arXiv PDF, pdftotext, full text | CITED-READ |
| Brent 1979, Math. Comp. 33, 1361–1372 | Brent's site scan (rpb047.pdf), pp. 1361–1366 read as images | CITED-READ |
| Trudgian 2011, Math. Comp. 80, 2259–2279 | arXiv 0903.1885v3 (journal version not compared) | CITED-READ |
| Trudgian 2016, RMJM 46, 325–332 | arXiv 1406.3416v2 | CITED-READ |
| Platt–Trudgian 2021, Bull. LMS 53, 792–797 | arXiv 2004.09765v1, full text | CITED-READ |
| Platt 2017, Math. Comp. 86, 2449–2467 | Bristol AAM via web.archive.org, full text | CITED-READ |
| Platt 2013/2016 GRH, arXiv 1305.3087 | arXiv PDF, §3 | CITED-READ |
| FLINT turing_method_bound.c, isolate_hardy_z_zero.c, acb_dirichlet.rst | raw.githubusercontent.com, main | CITED-READ |
| Lehman 1970, Proc. LMS (3) 20, 303–320 | unreachable (Wiley 403; no archive) | CITED-SECOND via Brent, Amberger |
| Lehman 1966, Math. Comp. 20, 523–541 | not read; Amberger cites its Lemma 1 for the log ζ integral | not used |
| Booker 2006, Exper. Math. | not reached (Bristol page HTML stub); Platt's Thm 3.1 cites its §4 | not used |
