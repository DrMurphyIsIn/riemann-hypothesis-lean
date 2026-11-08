# DQ-1 repair wave, P3: QC-1 (the toric smooth-number model and Kurasov–Sarnak pairs), a workaround attempt for every obstruction

2026-10-31. Agent P3 (dq1_P3). Brief: dq1/REPAIR_WAVE.md (md5 80372801cc2a0fe6f4f4da5dc986f142), followed as written.
AI work, unreviewed. **conjecture1_proved = False. Nothing here is progress on RH.** No gate has been passed.
**CLOSED 2026-10-31 for bb's review: §10 holds the final table, the two record-relevant claims, the consolidated Telperion layer
and the hand-off** (pre-close copy out/memo_pre_close_2ec32e24.md). The QC-1 V1 cell is closed, with §§2–8 as the written negative.
**Revised 2026-10-31 after bb's REVIEW_P3.md (md5 d24f063a; R1, R2 CONFIRMED):** R3 (Rankin thresholds), R4 (the Telperion `prove`
claim withdrawn), N1, N2, N3, the gate anchor and bb's B1-is-not-a-KS-pair note, all applied. Pre-edit copy
out/memo_pre_reviewP3_0e30c2b6.md.

The user's framework, verbatim: "Let's have a positive mindset. Do not fall prey to the limiting belief that RH cannot be proven just
because this is a notoriously hard problem to solve." and "if you find obstructions then the next step should always be to attempt a
creative way around the obstruction. Also we should utilize Telperion as much as possible where appropriate."

Labels: PROVED (argument written here) / CERTIFIED (Arb ball arithmetic: Telperion `arb_winding` segment-enclosure winding, or
python-flint balls) / COMPUTED (float64, scipy/numpy, not rigorous) / CITED-READ (read at source this session, page or section given)
/ FROM MEMORY (never load-bearing) / CONJECTURED. Files: everything is under dq1/P3/out/ (scripts and their JSON output).
Telperion: run only from [Telperion checkout] with PYTHONPATH=src. I used the `prove` verb (pure Python; it emits Lean text,
nothing was built; on closed rational inputs it emits only `0 ≤ const`, see §2.4 and REVIEW_P3 R4) and the `telperion.arb_winding` module (`rigorous_winding`, the WindingBoxZero backend), which has no CLI verb. No
Lean, no lake, no git, no island or mission writes. Nothing touched [Telperion checkout]. Compute: one core per job, BLAS pinned to 1, every
job under 1 minute except the D-stability probe (about 15 minutes).

Sources read this session: Kurasov–Sarnak 2004.05678 (pp. 1–13: the stable-pair definition p. 2, (14)–(15) and the b_j > 1 setting
p. 3–4, Theorem 1 p. 6, (27)/(29), Theorem 3 p. 13); Alon–Cohen–Vinzant 2303.03201 (all: Thm 1.1, Lemmas 2.1, 2.2, 2.4, 2.6, Cor 3.3);
Wan, math/9905216 (pp. 3–4, Definition 2.1 p. 8, Theorem 2.1 p. 9, (2.10) p. 12). Records read to EOF: qc1/gates/gate0.md;
Q1/screen.md; Q2/toric.md; Q3/theory.md; Q4/density_product.md; [auditor's tree]/review_qc1/REVIEW_GATE0.md; REVIEW_KTQC1.md :15–130
(QL1, QL2, QK1, QK2 with QL4); dq1/RESEARCH_DIVE_2.md (the (a)/(b)/(c) reason, F1–F12).

---

## 0. Summary

1. **The lcm obstruction (Lemma 1) depends on the coordinates. With one extra coordinate it disappears (PROVED, CERTIFIED).** In prime
   coordinates, a Kurasov–Sarnak (KS) pair needs lcm(supp) < t/2π. Adjoin the archimedean phase u as its own variable (the "u-lift"),
   and add one Diophantine coordinate with frequency 1/K. Then the frozen Hardy form D(s) + ηQ^{−it}D̄(1−s) is the line restriction of
   a KS stable pair whenever **max(supp) < Q** and the prime part A is D-stable (Theorem A′, §2.1).
   - The design's simplex is then allowed as the support of A. This removes Q4 Prop 2's box condition.
   - The approximate-functional-equation length N = √(t/2π) is allowed. This closes Lemma 1's exponential gap.
   - CERTIFIED instance: support = 3-smooth n ≤ 10⁴, lcm 5.4·10⁷, Q = 2·10⁴. All zeros are real on two windows (Arb winding 32 = 32
     certified sign changes). Lemma 1 calls this support not KS-shaped. The control Q = 4608 < max(supp) has 4 certified off-line zeros
     per window.
2. **What then remains is D-stability (PROVED in part).**
   - Truncated Euler products with prime content y ≤ (log N)^{2−ε} are D-stable once N is large (Lemma D, Rankin's trick). Explicitly:
     N ≥ 10^{31.4} for y = log N; N ≥ 10^{119.2} for y = (log N)^{1.25} (first passing points of a coarse grid; REVIEW_P3 R3). CERTIFIED small cases: primes {2,3} at N ≥ 10⁴; {2,3,5} at N = 10⁶ and
     10⁸; {2,3,5,7} at N = 10⁹.
   - So the Lee–Yang regime now reaches the AFE length, with prime content up to the (log t)² scale (LY-1 Thm C; GHK's splitting
     conjecture). It does not reach t^ε. The prime content is still ≤ log log log T + O(1), so Lemma 3's fluctuation deficit survives
     by a new route.
3. **Twist-invariance blocks every frozen model with a free archimedean frequency (Lemma C, PROVED).** If log Q is ℚ-independent of the
   log p, real-rootedness of the frozen Hardy model is invariant under every unimodular completely multiplicative twist. Such a model is
   torus-wide, which is reason (a). The only escape is to lock the archimedean frequency to the prime lattice (Q = M y-smooth), as Q1's
   box model B1 does.
4. **The B1 "positive-coefficient lever" was attempted and fails on the whole line (CERTIFIED).**
   - ζ's B1 at M = 150 (Q1's own T₀ = 10³ model) has an off-line zero pair at s = 1/2 ± 0.068669 + 774.968775i, certified by Arb winding
     1 in both boxes. Q1 tested only [1000, 1100].
   - A real-character criterion (Lemma B, PROVED) finds 24 such M among the
     4105 13-smooth M ≤ 10⁶.
   - B1's twist-sensitivity is just the phase of the locked u-coordinate. The good phases form an arc around η = 1, of half-width about
     π/6–π/3 (COMPUTED). ζ sits in the middle of the arc and χ₅odd's effective phase lies outside it.
   - Calibration: G, DH and EP5 all fail at phase 1 (COMPUTED).
   - It is Gram-level (QC-c: 0 of 8 windows in order, Q1), so it gives nothing on (c).
5. **Gate clause (2) is met to the letter by a moving smoothness (PROVED; reading CITED-READ).** Take y(x) = log x/log log x. The
   invariant a Weil-type bound counts for toric exponential sums is the Adolphson–Sperber degree n!V(Δ) (Wan, Thm 2.1). For
   Δ = Q_{x,y(x)} it is e^{(1+o(1)) log x/log log x}: unbounded and e^{o(log x)}, so it lies in FF-1's window (COMPUTED to x = 10^{10⁶}).
   But the bound it supports is in the field size q at a fixed polytope, about the full-torus average over (F_q^*)ⁿ. That is torus-wide
   (reason (a)) and coefficient-blind. No bridge from q to ψ(x) exists, so it FAILS item 0.
6. **Calibration.** The Theorem A′ mechanism meets the closure rule's per-fake letter: DH, EP5 and G fail at "A D-stable"; TW, BDR and
   PT2 are undefined at the FE step; N8 is undefined at the lift. This also repairs QC-1's TW wrong-axiom cell. But the conclusion is
   about the model, so the kill test still fails at QC-0 and QC-c.

**The single most promising open workaround** is §2.2's open question, made exact as Question D in §6. It asks whether there is a
D-stable Dirichlet polynomial of length N < t/2π whose Hardy form approximates ζ beyond Gram + primes ≤ (log T)². Its next step is a
cheap falsifier: the D-stability boundary y_max(N) for ζ's Euler truncations and for mollified sums.

---

## 1. Obstruction ledger (verbatim, file:line; G = qc1/gates/gate0.md)

| # | obstruction (verbatim) | where |
|---|---|---|
| O1 | "Kurasov–Sarnak shape needs log lcm(supp) ≤ log(t/2π), i.e. t/2π ≥ x^{π(y)}e^{−θ(y)} for the smooth support; approximating ζ at height t needs about √(t/2π) terms (AFE)." | G:87–88; Q3 theory.md:266–272 (Lemma 1), :303–305 |
| O2 | "A Kurasov–Sarnak functional equation forces the polynomial's support into a divisor box … So the design's simplex P_{x,y} … admits no Kurasov–Sarnak pair for x, y ≥ 3" | G:78–80; Q4 density_product.md:179–191 (Prop 2); QL1/QL2 REVIEW_KTQC1.md:42–80; Q1 screen.md:131–146 |
| O3 | "(a) If χ is adjoined as an independent variable u, every polynomial representative w^a u^b (P + u P^ι) has F(0) = 0; none is D-stable or KS-normalised." | Q3 theory.md:266–267 |
| O4 | "A Kurasov–Sarnak model's line count is log(n_top)·T/2π plus a bounded term … with no T log T term; matching ζ needs a family x(T) ≍ T/2π, which is in-sample under QC-a, and the Γ-factor terms are fitted, not derived" | G:90–93 |
| O5 | "Q4 Lemma 3: the prime content of any such model at height T is at most log log log T + O(1), against the log log T variance of S(T)" | G:93–95; Q4:267–279; QL4 REVIEW_KTQC1.md:118–126 |
| O6 | "But products of Euler factors are Lee–Yang only on Re s = 0, a truncation's zeros are cancellation zeros at the step that destroys the product, and the step holds only where the model does not resemble ζ: QC-d fails v2's same-regime clause." | G:97–99; Q4:426–449 |
| O7 | "Non-trivial KS zeros come from irreducible polynomials … the 'product step' is then not merely unused but excluded." | Q4:450–453, :297–302 |
| O8 | "The smooth-number polytope has an irrational fan: no toric variety, no Riemann–Roch; its lattice hull has toric Riemann–Roch but L_Q(m) ≠ Ψ(x^m, y), so degree is tied to scale" | G:101–102; Q2:266–289 |
| O9 | "the invariant a Weil-type bound counts, the middle Betti number, is about n!V(Q) = x^{c−o(1)} … the genus that fits the window is the wrong invariant." | G:105–106; Q2:46–57, :347–356 |
| O10 | "At c = 1 the count oscillates (via Littlewood, which uses the zeros); for c > 1 it vanishes. Item 5b FAILS at every c." | G:106–107; Q2:238–242 |
| O11 | "Borger gives commuting Frobenius lifts but no fixed set counting primes; on the Kronecker line ψ_p is t ↦ pt." | G:100–101; Q3:118–143, :215–228 (C4) |
| O12 | "Verdict on B: the transcription has no unknown." | Q3:325–327 |
| O13 | "but carry (H/2π) log(x/Q) far mirror pairs at T = x … and are real-rooted on the whole strip only for x < Q" | G:11–12, :112–113 |
| O14 | "the accuracy is Gram-plus-a-few-primes, not ζ-level … QC-c worsens with x at y = log x, as QL4 … predicts" | G:122–124; Q1:290–300 |
| O15 | "The controls χ₅ and χ₅odd behave exactly as ζ (twist-blind) … That separation comes from Lemma 1 … which is LY-1's Theorem C, not a named step of a Lee–Yang argument on the simplex." | G:124–126 |
| O16 | "The box model B1 separates ζ from its own twist χ₅odd … a positive-coefficient effect, the opposite of QC-e." | G:126–127; Q1:45, :428–433 |
| O17 | "the quasicrystal property is a property of each finite scale and is lost in the limit where ζ lives." | Q4:293–296 |
| O18 | "M3 … uses a(p^k) = a_p^k with \|a_p\| = 1, i.e. local degree 1 … — a d = 1 feature in KT53(a)'s list"; item 6 outcome (α) | Q3:357–361, :404 |
| O19 | "QC-0 … no candidate states a conclusion for ζ with anything PROVED about M_x → ζ"; "uniform-in-scale form is RH-equivalent (Bagchi)" | G:8–9; Q3:495–499 |
| O20 | TW: "First failing step is M3 (local-degree / Ramanujan-type), not the FE: **wrong axiom**" | Q3:483 |
| O21 | "**A fails its Lee–Yang step on a KS stable pair where the theorem holds.**" (the lasso, QK7) | Q3:511–517 |
| O22 | "Calibration set: NOT PASSED. No mechanism on record runs on the zoo; Q1 did not run G, EPQ2, TW or the FE-less fakes." | G:129 |
| V1 | **What would change the verdict (1):** "A model defined from primes and archimedean data only whose Lee–Yang property and resemblance to ζ hold in the same scale regime, with a stated, proved convergence M_x → ζ" | G:154–155 |
| V2 | **What would change the verdict (2):** "or a toric invariant that both fits FF-1's window and is the one a Weil-type bound counts." | G:155 |
| S1 | **Survivor / new on record:** "For y = c·log x with c < 1, the interior-point count grows like e^{(H(c)+o(1)) log x / log log x}: a count in FF-1's window, proved without the zeros" | G:103–105 |
| N1 | **Not verified:** "bb's QL1 and QL2 …; the Selberg-variance comparison in Q4 Lemma 3's reading; Khovanskii's genus formula details" | G:144–150 |

Priority order (brief §2): V1 (O1, O3, O13, O19) → V2 (O8, O9, O10, S1) → narrowly scoped (O2's box, O5, O16) → the PROVED obstructions,
attacked by changing their hypotheses (O6, O7, O11, O12, O17, O18, O20–O22).

---

## 2. V1, O1, O3: the same-regime model

### 2.1 Workaround W1: an independent archimedean variable plus one Diophantine coordinate

**(i) Exact statement.**
- Fix Q > 1, a finite S ⊂ ℕ with 1 ∈ S and N := max S, and coefficients a_n with a_1 = 1.
- Write A(z) = Σ_{n∈S} a_n n^{−1/2} z^{α(n)} in prime variables (α(n) is the exponent vector). Put A*(z) = z^ℓ Ā(1/z), where ℓ_p = D_p
  is the largest exponent of p in S and Ā has conjugated coefficients.
- The frozen Hardy model is f_η(t) = Σ a_n n^{−1/2−it} + η Q^{−it} Σ ā_n n^{−1/2+it}, with |η| = 1. It is ζ's RS-type form D(s) + χ(s)D̄(1−s)
  with χ frozen to ηQ^{−it} on a window. This is Q1's T4 frozen; at u = Q^{−it} it is the box models B4/B1.

**Lemma A (u-lift; PROVED).** P(z,u) := A(z) + η u A*(z), in n + 1 variables, together with its conjugate-coefficient partner, is a KS
stable pair (KS p. 2: D-stable, Q = η′z^ℓP^ι, P(0) = Q(0) = 1) with exponent (ℓ, 1), **if and only if A is D-stable.**
- *Proof.* KS's ι is z ↦ 1/z with no conjugation (KS p. 2, CITED-READ). The partner η̄(z,u)^{(ℓ,1)}P^ι equals Ā(z) + η̄u(Ā)*(z) (the
  conjugate-coefficient copy of P), with value 1 at 0. Conjugating coefficients preserves D-stability.
- (⇒) Set u = 0.
- (⇐) For |w_j| = 1, |A*(w)| = |A(w)|. For ρ < 1, A_ρ(z) := A(ρz) is zero-free near the closed polydisc, so φ_ρ = A_ρ*/A_ρ has |φ_ρ| = 1
  on Tⁿ. By the maximum principle on the distinguished boundary, |φ_ρ| ≤ 1 on Dⁿ. Let ρ → 1 (the coefficients converge) to get
  |A*/A| ≤ 1 on Dⁿ. Hence P = A(1 + ηuA*/A) ≠ 0 for |u| < 1. ∎
- On the line z_p = p^{−it}, u = b^{−it}, the restriction of P is f_η exactly when b·L = Q, where L = lcm(S) = ∏p^{D_p}. KS needs b > 1
  (KS p. 3: "b_1, …, b_n real numbers larger than 1"), so **in prime coordinates L < Q.** This is Lemma 1(b) with the divisibility
  "L | Q_FE" relaxed to the inequality "L < Q": an improvement in letter only.

**Theorem A′ (Diophantine coordinates; PROVED).** If A is D-stable and Q > N = max S, then f_η is the restriction to a positive line of
a KS stable pair in n + 2 variables. So f_η has only real zeros, and Σδ_γ is a positive Fourier quasicrystal (KS Thm 1, CITED-READ p. 6)
of density log Q/2π.
- *Proof.* Choose K ∈ ℕ and q_p = ⌊K log p⌋, so q·α(n) ≤ K log n. The exponent rows are:
  - the Diophantine row (q, c) with c = max_{n∈S} q·α(n);
  - (e_p, D_p) for each p;
  - (0, 1).
- The frequencies are ξ′ = (1/K, r_p = log p − q_p/K > 0, s), with s := log Q − c/K − Σ r_p D_p. Since c/K ≤ log N and Σ r_p D_p ≤ ΣD_p/K,
  we get s > 0 once K > ΣD_p/log(Q/N).
- Each monomial n of the Hardy form gets a nonnegative exponent vector bounded by the top corner (c, D, 1), which is attained by the
  reflected n = 1 term. Its frequency is log n, or log Q − log n for the reflected copy.
- In the new variables the polynomial is A′(w) + ηu′A′*(w) with A′(w) = A(w_1^{q_p} w_p). By Lemma A it is a KS pair iff A′ is D-stable.
  The map (w_1, w) ↦ (w_1^{q_p} w_p) sends D^{n+1} onto Dⁿ: take w_1 near 1 and w_p = z_p/w_1^{q_p}. So A′ is D-stable iff A is. ∎
- This is ACV's mechanism made explicit (ACV Lemma 2.2 / 2.6, CITED-READ: integer extreme rays of a cone, then q(z) = p(z^A)). New here
  are the explicit rows, the threshold max S < Q in place of lcm < Q, and the reduction of the KS condition to D-stability of A.

**(ii) Which of (a)/(b)/(c) it escapes.**
- (b): yes. A's D-stability uses the Euler product (Lemma D below). DH's A has a polydisc zero (Q3 W2, ρ = 0.9124; Q4 W3, w = −0.7555).
- (a): no (Lemma C, §2.3).
- (c): no. The conclusion is about the model.

**Fakes.**
- DH and EP5: fail at "A D-stable" (no Euler product).
- G: fails at "A D-stable" at p = 3 (local pole inside the disc; Q3 W5 roots 0.42–0.47).
- TW: D-stable (local roots at |z| = p^{1−β₀}·√p = p^{0.65} > 1, from Q4:398) and has no FE, so it is undefined at the frozen-χ step.
  That is the right axiom, which repairs O20.
- N8/ζ_A: undefined at the lift.
- BDR-deletion and PT2: D-stable, FE undefined.
- χ₅odd: identical to ζ (twist-blind).

**(iii) Attempt.**
- PROVED: Lemma A and Theorem A′ above.
- CERTIFIED (out/cert_ulift.py, cert_ulift.json; Telperion arb_winding at 160 bits, signs by Arb point evaluation):
  - A = Σ_{3-smooth n ≤ 10⁴} n^{−1/2}z^α (67 terms; max S = 9216; lcm = 2¹³3⁸ = 53,747,712). D-stable, CERTIFIED: tail 0.31738 < 0.37137
    (out/lemmaD.py).
  - Q = 20000 > max S but ≪ lcm. On [1000, 1020] and [5000, 5020], winding over [−14, 14] × window = 32 = certified sign changes = 32 on
    both windows: **all zeros real**. Lemma 1(b) calls this support not KS-shaped.
  - Control Q = 4608 < max S. Winding 30 and 31 against 26 and 27 sign changes: **4 certified off-line zeros per window** (far mirror pairs
    at |Re w| ≈ 6.6, as O13 predicts).
- **Outcome: WORKS for O1's lcm clause, O2's box clause and O3.** In the right coordinates the KS shape needs only max(supp) < t/2π, so the
  AFE length √(t/2π) is admissible. **New obstruction:** D-stability of A.

### 2.2 Level 2: D-stability vs ζ-resemblance

**Lemma D (PROVED, elementary).** Let 0 < a < 2, y = (log N)^a, and A_{N,y} = Σ_{n≤N, P⁺(n)≤y} n^{−1/2} z^{α(n)}. For N ≥ N₀(a), A_{N,y} is
zero-free on the closed polydisc.
- *Proof.*
  - Put Π = ∏_{p≤y}(1 − p^{−1/2}z_p)^{−1}. Then |Π| ≥ m(y) := ∏(1 + p^{−1/2})^{−1} = exp(−(2+o(1))√y/log y) on the closed polydisc.
  - |A − Π| ≤ tail := Σ_{n>N, P⁺≤y} n^{−1/2}.
  - Rankin's trick: tail ≤ N^{−κ}∏_{p≤y}(1 − p^{κ−1/2})^{−1}. Take 0 < κ < 1/a − 1/2. Then log tail ≤ −κ log N + O(y^{1/2+κ}/log y)
    = −κ log N(1 + o(1)), since a(1/2 + κ) < 1.
  - This is ≪ −2√y/log y because a/2 < 1. ∎ (Chebyshev-strength prime sums only; no zeros used.)
- Explicit thresholds (out/lemmaD_rankin.py, float). These are the first passing points of the grid log₁₀N = 10·1.1^j; the previous grid
  point fails. a = 1 gives N₀ ≤ 10^{31.4} (y = 72); a = 1.25 gives N₀ ≤ 10^{119.2}; a = 1.5 gives N₀ ≤ 10^{1420.5}.
  (Corrected per REVIEW_P3 R3: the earlier "10³¹, 10¹¹⁹, 10¹⁴²⁰" were rounded down. bb's Rankin optimum fails at exactly 10³¹.)
- CERTIFIED by exact tails (out/lemmaD.json): {2,3} at N = 10⁴, 10⁵, 10⁶; {2,3,5} at 10⁶ (0.2520 < 0.2566) and 10⁸; {2,3,5,7} at 10⁹.
- COMPUTED boundary at small N (out/dstab_boundary.py, a least-squares polydisc-zero search; a hit disproves, no hit is evidence only):
  - N = 10³: D-stable for y ≤ 3, a zero for y ≥ 5;
  - N = 10⁴: y ≤ 5 stable, zeros from y = 7;
  - N = 10⁵: y ≤ 7 stable, zeros from y = 11.
  - log N is 6.9, 9.2 and 11.5. The boundary sits near log N, rising slowly, as Lemma D predicts.

**Consequence.** Theorem A′ + Lemma D gives a primes-only family with three properties:
- it is KS / Lee–Yang (real-rooted, positive FQ) at the AFE length N = √(t/2π);
- its prime content runs up to (log t)^{2−ε};
- for N ≥ N₀ it is PROVED.

So the "exponential margin" of O1 shrinks to the (log t)² scale, the scale of LY-1 Thm C ((log t)²/16) and of GHK's Conjecture 2. That
is PARTIAL on V1's first half.

**What still fails.**
- The model is the Hermite–Biehler form of a truncated Euler product, i.e. GHK's P_X with X ≤ (log T)^{2−ε}. Its zeros are Gonek phase
  points (Q3 §3.3; Q1 measured 0.15–0.2 mean spacings at X ≈ log T).
- Prime content: Σ_{p≤(log T)^a} 1/p = log log log T + log a + O(1). This is O5's deficit again, now from D-stability instead of from
  the box.
- New obstruction (CONJECTURED, not proved): any D-stable A whose Hardy form tracks ζ's AFE has prime content ≲ (log T)².
  - Heuristic: D-stability is torus-wide. On the torus near σ = 1/2, A must stay within m(y) = e^{−2√y/log y} of a zero-free object to
    keep the Bohr minimum.
  - Partial sums D_N are not D-stable (Montgomery / Gonek–Ledoan Thm 1, cited by Q3:165–170; LY-1 Thm B).

**Level 3, attempted: replace torus-wide D-stability by a line-only condition.**
- The exact real-rootedness criterion for the u-lift with all phases follows from ACV Cor 3.3 (CITED-READ p. 7) and Kronecker in u
  (PROVED): f_η is real-rooted for every η iff b^{|δ|} > sup_{slice δ} |A*/A| for every δ ≠ 0. That is LY-1 Thm C's form, again torus-wide.
- A criterion that sees one phase only is possible only if the phase is not free. That is Lemma C, §2.3. **FAILS at (a).**

### 2.3 Lemma C: a free archimedean frequency forces twist-invariance (PROVED)

**Lemma C.** Let f_η be as in §2.1, with log Q ℚ-linearly independent of {log p : p | some n ∈ S}. Let χ be completely multiplicative
with |χ(p)| = 1, and let f_{χ,η′} be the twisted model (coefficients a_nχ(n) on the direct part, ā_nχ̄(n) on the reflected part, any
root-number phase η′). Then f_η is real-rooted iff f_{χ,η′} is.
- *Proof.*
  - Multiply by the monomial z^D, which does not vanish. Then f = P̃(exp(ix(log p, log Q))) with P̃ = z^D A + ηuA*.
  - The frequency vector has ℚ-independent entries. By ACV Cor 3.3, f is real-rooted iff P̃ has no zeros on the slice tori
    {|z_p| = p^{−δ}, |u| = Q^{−δ}}, δ ≠ 0.
  - Up to a nonvanishing monomial factor, the twisted model is the restriction of P̃ to a translated line (χ(p)p^{−it}, e^{iψ}Q^{−it}),
    with e^{iψ} fixed by η′/η and the phase χ(L) of z^D. A translation keeps every slice torus fixed, and an off-line zero x + iy of
    the translated line is a zero of P̃ on slice y. ∎
- Consequence: every frozen Hardy model with a free archimedean frequency is reason (a). This covers Q1's T4/T5 at fixed Q, B4, and
  Theorem A′.
- Since the true χ chirps, freezing is exact only on windows of width ≪ √T. Window statements escape (a), but their uniform-in-scale
  form is Bagchi's RH-equivalent (O19), which is reason (c).
- **Outcome: the route through V1 is blocked at (a), for a PROVED reason.** This sharpens O15: the twist-blindness is not an accident of
  the simplex; it is forced by the archimedean frequency being free.

### 2.4 Level 3, the one escape from Lemma C: lock the archimedean frequency (O16, the B1 lever)

- Q1's B1 fixes Q = M (y-smooth). The u-coordinate then becomes the monomial z^{α(M)} and the phase η is a fixed number. Lemma C does
  not apply. The model is F_η(z) = P(z) + η z^{α(M)} P(1/z), with P = Σ_{d|M, d<√M} d^{−1/2} z^{α(d)} for ζ.
- The twisted B1 for unimodular completely multiplicative χ with root number ε is the torus rotation of F_η with η = ε·χ̄(M) (PROVED by
  substitution). So **B1's twist-sensitivity is exactly the dependence on the locked phase**, and ζ always has η = 1.

**Attempt: is F_1 (ζ's B1) real-rooted on the whole line?** Whole line ⇔ no zero on any slice torus (ACV Cor 3.3).
- COMPUTED (out/b1_torus.py, 400 least-squares starts per M): slice zeros at M = 150 for 0 < δ ≤ 0.0732, at θ = (π, π, π). None found for
  1575, 1584, 15876, 15912, 158760, 159120, 12, 36, 72, 864.
- **Witness on the line, CERTIFIED** (out/b1_line_zero.py, then out/cert_b1.py with Telperion arb_winding, 128 and 256 bits):
  - w = s − 1/2 = +0.068669366 + 774.968775i: winding 1 in [0.06, 0.08] × [774.96, 774.98];
  - the mirror at −0.0687: winding 1;
  - window [770, 780]: 8 zeros in |Re w| < 1 against 6 in |Re w| < 0.01, so the 2 off-line zeros are counted;
  - window [1000, 1010]: 9 = 9 (Q1's window). mpmath refinement gives |E| = 1e−40.
  - Further off-line zeros near t = 3222.67, 4772.61, 5842.23, 6322.55, … (float).
  - **So Q1's T₀ = 10³ box model (M = 150) is not real-rooted on the whole line.** Its window real-rootedness was a window fact.
- **Lemma B (PROVED).** Suppose χ: {p | M} → {±1} is completely multiplicative with χ(M) = 1, and
  S_χ(M) := Σ_{d|M, d<√M} χ(d)d^{−1/2} (+ ½χ(√M)M^{−1/4} if M is a square) < 0. Then B1_ζ(M) has off-line zeros.
  - *Proof.* At θ_χ ∈ {0, π}ⁿ, F_1(θ_χ, δ) is real and continuous in δ. It equals 2S_χ < 0 at δ = 0⁺ (pairing d ↔ M/d) and tends to 1 as
    δ → ∞, so it has a real zero δ₀ > 0. Bohr–Rouché along the Kronecker line (ACV Lemma 3.2's almost-periodicity, CITED-READ p. 7)
    moves it to actual zeros near δ₀ + it_k. ∎
  - At M = 150 with χ = λ (Liouville): S = 1 − 2^{−1/2} − 3^{−1/2} − 5^{−1/2} + 6^{−1/2} + 10^{−1/2} = −0.0071945894… < −0.0071945 (REVIEW_P3 N1).
    Telperion's rational arithmetic evaluated five radical brackets and the bracketed sum. **Withdrawn (REVIEW_P3 R4):** "discharged by
    Telperion `prove`". The inputs were closed rational expressions, so the six emitted theorems (out/telperion_prove/M150_1..6.lean)
    are `0 ≤ c` for positive rational constants and say nothing about √k. The trust is Telperion's evaluator only. The inputs are
    recorded in out/telperion_prove/INPUTS.txt. The Lean target is L2, unbuilt (§10.3).
  - Census (out/b1_criterion.py): 24 of the 4105 13-smooth M ≤ 10⁶ violate the criterion (150, 210, 330, 390, 462, …). Under Q1's box rule
    only T₀ = 10³ (M = 150) is hit, up to T₀ = 10⁸.
- **Phase scan** (out/b1_phase.py): the slice-zero-free phases form an arc around η = 1. At M = 1584 the arc is φ ∈ (−π/6, π/6) with
  π/3 bad; at 1575 it is similar; at 15876 it is φ ∈ (−2π/3, 2π/3). χ₅odd's effective phase at 1584 is η = −ε (φ ≈ 1.18π): slice zeros,
  matching Q1's 6 off-axis zeros.
- **Fakes at phase 1** (out/b1_fakes.py):
  - G has slice zeros at 1575, 15876 and 2268 (δ up to 0.98: the Ramanujan growth a(3^k) = 1, 3, 17, 61, …);
  - DH and EP5 have them at 1584 and 15876;
  - real χ₅ (χ(M) = +1) has none;
  - Liouville-signed ζ has them iff λ(M) = −1.
  - So the positivity lever separates ζ from G, DH and EP5 at the right axioms, and from χ₅odd through the root number.
- (a): escaped, through the locked phase. (b): escaped (DH fails). (c): **not escaped.** B1 is Gram-level: in order 0.52–1.53 (0 of 8
  windows, Q1:426), and there is no M_x → ζ.
- **Outcome: PARTIAL as a phenomenon (an open, cheap conjecture: B1_ζ(M) is real-rooted iff Lemma B's criterion holds). FAILS as a route
  to (c).** Level 4 (attempted on paper): lock the true archimedean frequency instead. ζ's χ(1/2+it) has local frequency log(t/2π), which
  is lattice-locked (t/2π y-smooth) only at a discrete set of heights. Between them the phase is free and Lemma C applies. FAILS.

---

## 3. V2, O8–O10, S1: a toric invariant in FF-1's window that a Weil-type bound counts

**Workaround W2.** Let the smoothness move with the scale, y(x) = log x/log log x (c(x) = 1/log log x → 0). Then take the invariant a
Weil-type bound actually counts on a toric hypersurface or exponential sum, the Adolphson–Sperber degree n!V(Δ).

**Source (CITED-READ, Wan math/9905216, p. 3–4 and Thm 2.1 p. 9).** "Assume that f is non-degenerate … L*(f,t)^{(−1)^{n−1}} is known to
be a polynomial of degree n!V(f) by a theorem of Adolphson–Sperber". Here Δ(f) is the convex hull of the origin and the exponents
(p. 8), and nondegeneracy is Definition 2.1 (p. 8, faces not containing the origin). Deligne's weights are (1.3), p. 3. The sharp
q^{n/2} bound needs Denef–Loeser purity (Wan p. 4 cites it; FROM MEMORY, not load-bearing). Load-bearing is only "the reciprocal-root
count is n!V(Δ)".

**Attempt (PROVED + COMPUTED, out/moving_c.py).**
- For Δ = Q_{x,y(x)}, ∏_p ⌊L/log p⌋ ≤ n!V(Q) ≤ ∏_p L/log p (L = log x): the lower bound from the coordinate simplex inside Q, the upper
  from Q ⊆ P.
- log of the upper bound = π(y) log L − Σ_{p≤y} log log p = (1 + o(1)) L/log L, by π(y) ~ y/log y. For the window, Chebyshev-strength
  bounds suffice.
- So n!V(Q_{x,y(x)}) = e^{(1+o(1)) log x/log log x}: unbounded and e^{o(log x)}, which is FF-1's window. COMPUTED: log n!V/log x = 0.60
  (x = 10³) falling to 0.077 (x = 10^{10⁶}); ratio to log x/log log x falls 1.46 → 1.13.
- Under QK10 it is also in M's own Riemann–Roch: n!V(Q) = (D_Q)ⁿ, the leading coefficient of L_Q(m) (Q2 §5.2's Ehrhart RR on X_Q).
- **V2's letter is met. That is new relative to Q2, which fixed c ∈ {1/2, 1, 2}.**

**The new obstruction, and level 2.**
- The Weil-type bound attached to n!V is |Σ_{z∈(F_q^*)ⁿ} ψ(f(z))| ≤ n!V q^{n/2} (with Denef–Loeser) for f = Σ_{n∈S} z^{α(n)} mod q,
  nondegenerate. Nondegeneracy for this f was NOT checked.
  - (1) The bound runs in q at a fixed polytope. q is a genuine second scale (F11), but nothing ties q to the x of ψ(x).
  - (2) The sum is over the whole torus (F_q^*)ⁿ: a torus average, so twist-invariant (reason (a); the finite-field version of KT74).
  - (3) It depends only on the support (coefficient-blind, KT54 as for mechanism B, O12). DH, EP5 and G give the same bound.
- Level-2 attempt: the specialization z_p = (p mod q) gives f(z) = Σ_{n∈S} n mod q, a single torus point. A Weil bound says nothing about
  one point. FAILS.
- **Outcome: PARTIAL (V2's letter met; first time on record). FAILS item 0 and calibration (blind).**
- For O10 (c = 1 uses Littlewood): the moving c → 0 avoids c = 1 entirely, and S1's interior count at c(x) → 0 is e^{o(log x/log log x)}.
  But the right invariant is now n!V, so O10 is moot for W2.

---

## 4. The remaining obstructions, each with workaround, attempt and outcome

- **O2 (box) and QL2.** Dissolved by Theorem A′: the simplex is admissible as the support of A. QL2 (all zeros on one line ⇒ self-FE) is
  untouched, because the Hardy form has its FE built in. **WORKS** (§2.1).
- **O4 (density = conductor; Γ-terms fitted).**
  - In Theorem A′ the density is log Q/2π for every A (KS (27)). Q = t/2π is the archimedean datum, not fitted to zeros, so QC-a holds.
  - The −T/2π Stirling term is not carried by a frozen model (Q4 Prop 1).
  - Attempted level 2 on paper: chirped window models carry it automatically, since θ(t)'s quadratic term is the drift. They are then
    not exponential polynomials, so KS does not apply. **FAILS** (KS is intrinsically frozen; O17 is the same fact).
- **O5 (Lemma 3).**
  - Lemma 3's box proof no longer applies under Theorem A′. Its conclusion survives through Lemma D's (log T)² ceiling (§2.2).
  - Attempted level 2: a signed pair P₁/P₂ (zeros minus poles), each with large prime content and widths differing by log Q. FAILS: the
    zero set of P₁ alone has density log L₁/2π ≫ log Q/2π, so there are extra zeros (QC-c).
  - Attempted level 3: generators b_j not primes (KS allows any b_j > 1, CITED-READ p. 3). This is a Beurling system, i.e. PT2/BDR-type
    fakes, not ζ. **FAILS.** **Status: OPEN** only through Question D (§5).
- **O6/O7 (product step RH-blind; irreducible needed).**
  - Workaround: a step that sees the archimedean phase, which Q4's hybrid control lacked (Q4:404–409). §2.4's phase-1 positivity is such
    a step: it uses positive local data (CORE's P*: "non-negative integer local data") together with the locked phase.
  - It is irreducible (half-box P is not a product), and it separates G, DH and EP5.
  - **PARTIAL, then FAILS (c)** (M = 150 counterexample; Gram-level).
- **O11 (Frobenius/Borger).** The Adams operation ψ_p on the u-lift sends P(z,u) to P(z^p, u^p): the Theorem-A′ model at (S, Q) goes to
  the one at (pS, Q^p). That is a change of scale, not a symmetry, and its fixed set is μ_{p−1}^{n+1} ∩ X, a point count with no
  ψ(x)-type count (PROVED, one line). **FAILS** (C4 stands).
- **O12 (mechanism B has no unknown).** W2 supplies a genuine Weil bound with an unknown (the exponential sum), but about F_q, not ψ(x).
  **FAILS** at the bridge (§3).
- **O13 (far mirror pairs for x > Q).** Explained by Theorem A′: real-rootedness holds for max S < Q. The CERTIFIED control (Q = 4608 <
  9216) shows the far pairs exactly. **WORKS as an explanation.** No new reach: max S < Q is the GM regime, and the AFE needs only
  N = √Q < Q, so the AFE length is inside it.
- **O14 (Gram-plus-a-few-primes).** Same as §2.2: the prime content is capped at (log T)² by D-stability. **OPEN** (Question D).
- **O15 (twist-blind).** Explained and made general by Lemma C (PROVED). **FAILS** as a lever; the only exit is §2.4.
- **O17 (FQ lost in the limit).** The Theorem A′ family is an FQ at each Q. Its limit as Q → ∞ is not FQ (Q4 §3.5 unchanged). The
  window-Hurwitz alternative is (c) (Bagchi). **FAILS.**
- **O18 (d = 1 step, KT53(a)).** Theorem A′ needs only D-stability, not roots on |w| = √p. So ζ_K is admissible: its Euler truncations
  are D-stable by Lemma D's argument with τ-weights (sketch; the tail bound gains a log factor). **PARTIAL:** the mechanism is no
  longer d = 1-only, but it concludes nothing about ζ_K's zeros (consistent vacuously).
- **O19 (QC-0; M_x → ζ).** Not attempted beyond §2.3's remark. Any uniform-in-height statement for frozen windows is Bagchi-equivalent
  (reason (c)). **Not addressed.**
- **O20 (TW wrong axiom).** Repaired. Under Theorem A′, TW passes D-stability and fails only at the FE step (§2.1 (ii)). **WORKS.**
- **O21 (KS lasso: mechanism A fails where KS holds).** Theorem A′'s step is D-stability of the prime part plus Lemma A. On the lasso, P
  itself is D-stable (KS p. 9), and Lemma A applies with A = P and u absent. **WORKS:** the step does not fail on a true KS pair.
- **O22 (calibration).** Run in this memo for the two mechanisms with content:
  - Theorem A′: G, DH and EP5 fail at D-stability; TW, BDR and PT2 are undefined at FE; N8 is undefined. The letter is met. Substantively
    vacuous: the conclusion is about the model. COMPUTED for G at phase 1; DH and EP5 from Q3 W2 / Q4 W3.
  - B1 phase-1 lever: G, DH and EP5 fail (COMPUTED), and the twist fails through the root number.
  - **Not passed** under the closure rule: no kill test is passed.

---

## 5. Table

| obstruction | workaround | outcome | next step |
|---|---|---|---|
| V1/O1/O3 lcm < t/2π | u-lift + Diophantine row (Thm A′) | **WORKS** (PROVED; CERTIFIED instance + control) | bb referee of Lemma A / Thm A′ |
| O2 box (Prop 2, QL1) | same | **WORKS** (simplex admissible in A) | as above |
| new: D-stability | Lemma D, Euler truncations y ≤ (log N)^{2−ε} | **PARTIAL** (PROVED for N ≥ N₀; CERTIFIED small) | Question D |
| new: free phase ⇒ twist-invariant | Lemma C | **FAILS at (a)** (PROVED) | none inside frozen models |
| O16 B1 positivity | locked phase η = 1 | **PARTIAL** phenomenon; CERTIFIED counterexample M = 150; FAILS (c) | prove or refute "B1_ζ(M) real-rooted iff Lemma B holds" |
| V2/O9 genus wrong invariant | moving c(x) → 0, invariant n!V | **PARTIAL** (letter met, PROVED) | none: blind at (a) and item 0 |
| O8 degree tied to scale | Weil bound in q at fixed polytope | **FAILS** (no q ↔ x bridge) | — |
| O10 c = 1 Littlewood | avoid c = 1 (W2) | moot | — |
| O4 Γ-terms | density = log Q exactly | **PARTIAL** (main term derived; −T/2π not) | — |
| O5 Lemma 3 | signed pairs; Beurling generators | **FAILS**; survives via Lemma D | Question D |
| O6/O7 product step | phase-aware positivity step | **PARTIAL → FAILS (c)** | — |
| O11 Borger | ψ_p on the u-lift | **FAILS** (scale change) | — |
| O12 mech. B | W2's genuine Weil bound | **FAILS** at bridge | — |
| O13 far pairs | Thm A′ threshold | **WORKS** (explained, CERTIFIED) | — |
| O14 Gram-level | — | **OPEN** | Question D |
| O17 FQ limit | — | **FAILS** | — |
| O18 d = 1 | D-stability only | **PARTIAL** (ζ_K admissible) | write the τ-weighted Lemma D |
| O19 QC-0 | — | not addressed (c) | — |
| O20 TW wrong axiom | D-stability step | **WORKS** | — |
| O21 lasso | Lemma A step | **WORKS** | — |
| O22 calibration | run above | letter met for Thm A′; not passed | — |

---

## 6. The single most promising open workaround

**Question D (CONJECTURED-open).** For large T, is there a Dirichlet polynomial A with A(0) = 1 and max(supp) < T/2π that meets both
conditions below? Mollified or smoothed coefficients are allowed; zeros are not.
- (i) A is D-stable (zero-free in Re s > 1/2 for every unimodular twist, i.e. on the open polydisc).
- (ii) The Hardy model f(t) = A(1/2+it) + χ(1/2+it)Ā(1/2−it) matches ζ's zeros on [T, T+H] better than Gram + primes ≤ (log T)², in
  Eq2's in-order sense.

- By Theorem A′ and Lemma C, a "yes" gives a Lee–Yang / KS model in the AFE regime with ζ-resemblance beyond GHK's splitting scale.
  That is exactly V1 minus convergence.
- It cannot by itself escape (a). It would however falsify the (log T)² ceiling I CONJECTURED in §2.2, and it is the only cell where O5
  and O14 are still open.
- A "no", proved, would be a clean written negative: the D-stable class is GHK's P_X class.
- **Next concrete step** (a cheap falsifier, about 1 hour, 1 core):
  - Compute y_max(N), the largest prime content with ζ's Euler truncation still D-stable, for N = 10³…10⁸. Use the least-squares
    polydisc-zero search of out/dstab_boundary.py, with certified tails above the boundary.
  - Repeat with Levinson–Conrey mollified A (Q1's T3 weights) and with GHK's P_X coefficients b_X(n).
  - Then measure (ii) with q1_inorder.py at the largest D-stable y.
  - If y_max(N) grows faster than (log N)², the conjecture is falsified and the cell is live.

---

## 7. Telperion statement layer (for the lead; nothing built here; superseded by the consolidated layer in §10.3)

```lean
-- (L1) Lemma A, u-lift.  Astar m := conj (coeff (ℓ - m) A) for m ≤ ℓ.
theorem ulift_dstable {n : ℕ} (A : MvPolynomial (Fin n) ℂ) (ℓ : Fin n →₀ ℕ)
    (hℓ : ∀ m ∈ A.support, m ≤ ℓ) (η : ℂ) (hη : ‖η‖ = 1)
    (hA : ∀ z : Fin n → ℂ, (∀ j, ‖z j‖ < 1) → MvPolynomial.eval z A ≠ 0) :
    ∀ (z : Fin n → ℂ) (u : ℂ), (∀ j, ‖z j‖ < 1) → ‖u‖ < 1 →
      MvPolynomial.eval z A + η * u * MvPolynomial.eval z (Astar A ℓ) ≠ 0
-- (L2) Lemma B instance, M = 150. NOT discharged: see §10.3 (the M150_*.lean emissions are vacuous `0 ≤ c`; REVIEW_P3 R4).
theorem b1_150_liouville_neg :
    1 - 1/Real.sqrt 2 - 1/Real.sqrt 3 - 1/Real.sqrt 5 + 1/Real.sqrt 6 + 1/Real.sqrt 10 < 0
-- (L3) Lemma D instance (CERTIFIED in Arb, out/lemmaD.json):
theorem tail_23_1e4 :
    1/((1 - 1/Real.sqrt 2)*(1 - 1/Real.sqrt 3)) - ∑ n ∈ smooth23 10000, 1/Real.sqrt n
      < 1/((1 + 1/Real.sqrt 2)*(1 + 1/Real.sqrt 3))
-- (L4) Winding certificates (cert_b1.json, cert_ulift.json) are Arb trust class (WindingBoxZero backend), not kernel claims.
```

---

## 8. Question D: results (appended 2026-10-31 on the lead's go-ahead; pre-edit copy out/memo_pre_s8_feb4ac3b.md)

All jobs ran in under 30 minutes on 1 core each, with BLAS pinned to 1. Labels as in the header.

**Correction first.** The first run of out/dstab.py dropped the n^{−1/2} weights from the zero search, so it tested a different
polynomial. I found this when the Arb check gave winding 0. That run's outputs were deleted. Everything below is from the fixed script
(the weights are applied at the zero_search call), and every zero below is re-certified.

### 8.1 Job 1: the D-stability boundary of ζ's Euler truncation A_{N,y} (out/dstab.py euler; dstab_euler_*.json)

Columns:
- y_cert: largest prime y certified D-stable by Bohr dominance (Euler tail < m(y); the tails are exact sums);
- no-hit: largest y with no polydisc zero found in 60 least-squares starts (evidence only);
- y_zero: smallest y with a polydisc zero, **CERTIFIED** (out/cert_dzero.py, Telperion arb_winding at 200 and 320 bits).

The certificate fixes z_2..z_n at exact rationals inside the unit disc. The one-variable polynomial in z_1 then has winding 1 on a
10⁻⁴-box inside |z_1| < 1. That is a zero in the open polydisc, so A is not D-stable.

| N | log N | (log N)² | y_cert | no-hit | y_zero (CERTIFIED) | terms at y_zero |
|---|---|---|---|---|---|---|
| 10³ | 6.9 | 48 | 2 | 3 | **5** | 86 |
| 10⁴ | 9.2 | 85 | 3 | 5 | **7** | 338 |
| 10⁵ | 11.5 | 133 | 3 | 11 | **13** | — |
| 10⁶ | 13.8 | 191 | 5 | 11 | **13** | — |
| 10⁷ | 16.1 | 260 | 5 | 13 | **17** | — |
| 10⁸ | 18.4 | 339 | 7 | 19 (y = 13, 17 searches timed out: weaker evidence) | **23** | 63,768 |

**Reading.**
- The D-stability boundary for ζ's Euler truncations is y_max(N) ≈ log N on this whole range: y_zero/log N = 0.72, 0.76, 1.13, 0.94,
  1.06, 1.25. That is far below (log N)² (factor 15–30).
- It does not grow faster than (log N)². **The (log T)² ceiling holds on the range tested**, and on this range the real boundary is
  tighter still, about log N.
- The earlier probe (§2.2, out/dstab_boundary.py, which had the weights) agrees at 10³ and 10⁴. Its uncertified y = 11 hit at 10⁵ is
  superseded by the certified y = 13 here.
- Lemma D's asymptotic (log N)^{2−ε} is a lower bound valid only for N ≥ N₀ (N₀ ≤ 10^{31.4} for a = 1). It is not contradicted.

### 8.2 Job 2: mollified (Levinson–Conrey, Q1's T3 weights) and GHK P_X coefficients (dstab_molly_*.json, dstab_ghk_*.json)

| N | molly y_cert / no-hit / y_zero (CERT) | ghk no-hit / y_zero (CERT) | Euler y_zero |
|---|---|---|---|
| 10³ | 3 / 13 / **17** | 7 / **11** | 5 |
| 10⁴ | 5 / 19 / **23** | 7 / **11** | 7 |
| 10⁵ | 7 / 23 / **29** | 11 / **13** | 13 |
| 10⁶ | 7 / 19 (budget exhausted) / — | 19 / **23** | 13 |

- GHK's Bohr dominance never certifies. Its coefficients 1/k! at p² > X keep Σ|b(n)|n^{−1/2} above 1 already at y = 2.
- All 7 molly/ghk y_zero entries are CERTIFIED (cert_dzero_molly.json, cert_dzero_ghk.json, winding 1 at both precisions).
- **Reading.** Mollification pushes the boundary up by a factor of about 2–3 (y_zero ≈ 2.5 log N). GHK's smoothed Euler product gains
  little (≈ log N at 10⁵, 1.7 log N at 10⁶). Neither comes near (log N)².

### 8.3 Job 3: QC-c in order (Eq2) for the largest D-stable models (out/score_dstable.py, score_dstable.json)

The script imports q1_inorder.evaluate read-only, and Q1's files are untouched. Each model is the Theorem-A′ Hardy model
Z(t) = 2Re(e^{iθ(t)}A(1/2+it)) with the true chirped χ, and N < T/2π.

| window | Gram | RS main sum | Q1 T4 (x = T, y = log x) | Euler y_cert (**CERTIFIED** D-stable) | Euler largest no-hit (evidence only) | Euler y_zero (**CERTIFIED** not D-stable) | molly no-hit (evidence only) | ghk no-hit (evidence only) |
|---|---|---|---|---|---|---|---|---|
| T₀ = 10⁵, H = 100, N = 10⁴ | 0.812 | 0.067 | 0.488 | 0.506 (y = 3) | 0.493 (y = 5) | 0.554 (y = 7) | 0.718 (y = 19; 153/154 zeros) | 0.500 (y = 7) |
| T₀ = 10⁶, H = 60, N = 10⁵ | 0.830 | 0.069 | 0.497 | 0.670 (y = 3) | 0.511 (y = 11) | 0.500 (y = 13) | 0.714 (y = 23) | 0.513 (y = 11) |

**Reading.**
- (Labels per REVIEW_P3 N2.) The **certified** D-stable models (y_cert) score 0.506 and 0.670. The no-hit models, D-stable as evidence
  only, score 0.493–0.718. Q1's T4 scores 0.488/0.497 and the RS main sum 0.067/0.069. Neither group beats T4: Gram-plus-a-few-primes
  level, at or above Eq2's 1/2 threshold.
- The mollified models, which have the most primes, are the worst (0.71–0.72). The mollifier cancels the Euler factor, so the phase
  information goes with it.
- **No D-stable model beats Gram + primes ≤ (log T)².** Question D's falsifier did not fire. The ceiling stands (COMPUTED evidence; the
  general statement stays CONJECTURED).

### 8.4 The way around the ceiling: lock Q to the lattice (B1 manner) and combine with Theorem A′

**Construction (exact).**
- Drop D-stability, which is a torus-wide all-phase requirement (Lemma A). Keep the full AFE support, so A = D_N with all n ≤ N, ζ's
  coefficients and all primes ≤ N.
- Lock the archimedean frequency: Q := M, an integer whose prime factors are ≤ N, with N ≈ √M.
- Then log M lies in the ℚ-span of the log p, and Lemma C does not apply. The model is the Laurent polynomial
  F_η(z) = A(z) + η z^{α(M)} Ā(1/z) on the prime torus, with the single phase η.

**What Lemma C then permits: Lemma C′ (PROVED, same proof).**
- For unimodular completely multiplicative χ on the primes ≤ N with root-number phase η′, the twisted locked model is the torus rotation
  of ζ's locked model with phase η′χ̄(M).
- So the real-rootedness of the locked model depends on the twist only through the single number η′χ̄(M).
- All twists with the same η′χ̄(M) behave alike. That is a codimension-1 escape from (a), and no more.

**Faithfulness (PROVED from Stirling; COMPUTED).** Near t = 2πM, χ(1/2+it) = e^{iπ/4} M^{−it}(1 + O(1/M) + O((t−2πM)²/M)).
- Proof: 2θ(t) = t log(t/2π) − t − π/4 + O(1/t). At t = 2πM the constant phase is 2πM + π/4 ≡ π/4 (mod 2π), because M is an integer.
- mpmath: arg(χ(1/2+2πiM)M^{2πiM})/π = 0.24992, 0.24999, 0.249998, 0.25000 at M = 25, 169, 10³, 123456.
- So ζ has a **universal faithful locked phase η = e^{iπ/4}** at every height T_M = 2πM. That is a dense, positive-density set of heights
  (M √M-smooth: density ρ(2) = 1 − log 2, FROM MEMORY, not load-bearing).
- The locked AFE model there is the RS main sum frozen to second order: it is ζ-level on |t − T_M| ≪ √M.
- A twist χ with ε_χχ̄(M) = 1 has the same effective phase and behaves exactly like ζ. Every other twist is separated, through
  ε_χχ̄(M) alone.

**Attempt: is the faithful locked AFE model real-rooted on the whole line?** That is the strongest statement Lemma C′ leaves open.
Whole line ⇔ no zero of F_{e^{iπ/4}} on the slice tori (ACV Cor 3.3; the frequencies (log p)_{p≤N} are ℚ-independent).
- COMPUTED (out/locked_afe.py, 80 starts): slice zeros at **every** phase φ ∈ {0, π/4, …, 7π/4} for N = 5, 7, 11, 13 (M = 25, 49, 121,
  169), with δ up to 0.73. At the faithful phase π/4: 57, 73, 69, 71 hits.
- CERTIFIED (out/locked_line_zero.py, Telperion arb_winding at 160 and 320 bits): actual off-line zeros of the faithful locked model on
  its line.
  - N = 5, M = 25: w = 0.366928 + 2.529033i.
  - N = 13, M = 169: w = 0.476877 + 1.755717i.
  - Both have winding 1 in a 10⁻⁴-box with Re w > 0.
- These zeros lie far from the faithful window t ≈ 2πM, where the model is not ζ. But the whole-line property is what a KS/Lee–Yang
  statement would need, and it is false.
- What survives is only the window statement "the locked model at T_M is real-rooted on |t − T_M| ≪ √M". That is RH on that window to
  RS accuracy, a finite check (Turing-type), and its uniform-in-M form is Bagchi's RH-equivalent: reason (c).

**Outcome of the way-around: FAILS.**
- Locking buys exactly one phase direction (Lemma C′) and a universal faithful phase e^{iπ/4}, which is new and PROVED.
- But the torus-wide-at-fixed-phase property is false for the faithful locked AFE (CERTIFIED off-line zeros, N = 5 and 13).
- The window property is reason (c).
- D-stability, B1 positivity and locking have now all been tried. Every Lee–Yang/KS-shaped model of ζ on record is either twist-invariant
  ((a), Lemma C), Gram-level (8.3), or true only on windows ((c)).

### 8.5 Verdicts, and the next step

| item | outcome |
|---|---|
| Q-D job 1 (Euler boundary, N = 10³–10⁸) | done: y_max ≈ log N, 6/6 boundaries CERTIFIED; ceiling holds |
| Q-D job 2 (molly, GHK) | done: molly ≈ 2.5 log N, GHK ≈ log N–1.7 log N; 7/7 CERTIFIED; ceiling holds |
| Q-D job 3 (in-order QC-c) | done: D-stable models 0.49–0.67 (Gram-plus-a-few-primes); RS 0.07 |
| **Question D** | **FAILS** on the range tested (no D-stable model beats Gram + primes ≤ (log T)²); the general ceiling remains CONJECTURED |
| way-around (locked Q + Thm A′) | **FAILS** (whole line false, CERTIFIED; window = (c)); Lemma C′ and the universal phase e^{iπ/4}: PROVED, new |

**Next step (if the lead wants this cell kept open).**

I ran the cheap test at once (out/dominance_ratio.json). **Bohr dominance is NOT sharp.**
- At y_cert the ratio tail/m is 0.18–0.98.
- At the certified y_zero it is 11.6, 21.3, 79.7, 44.1, 56.6, 147.6 for N = 10³…10⁸.
- So D-stability survives far beyond the dominance criterion, by a factor that grows with N. My heuristic ceiling argument in §2.2
  used dominance, so it is only an upper heuristic. **The asymptotic ceiling is therefore genuinely open.**
- On 10³–10⁸ the boundary is y_max ≈ log N. That is below (log N)², but the margin over dominance is growing.

Concrete next step (under 30 minutes):
1. Find what actually produces the first polydisc zero. In the certificates most radii are > 0.97, so the zeros sit near the
   distinguished boundary, i.e. at σ slightly above 1/2 for a twist.
2. Test whether the boundary is governed by the large values of the twisted truncation at σ = 1/2, rather than by its sup.
3. Fit tail/m at y_zero against N.
- If that ratio grows like a power of N, y_max(N) may outgrow (log N)² asymptotically. Question D would then revive, though only as a
  twist-invariant ((a)) statement, by Lemma C.
- Otherwise, close QC-1's V1 cell with §2–§8 as the written negative.

## 9. What is not new

- The KS stable-pair construction and Theorem 1 (2004.05678).
- ACV's Theorem 1.1 and Lemmas 2.2/2.6: every real-rooted exponential polynomial is a Lee–Yang restriction after a monomial change of
  variables. Theorem A′'s coordinate change is an explicit instance of ACV's idea, which Q3 :292–296 already pointed to.
- Lemma A is the polydisc Schur–Cohn / Hermite–Biehler principle (FROM MEMORY: Borcea–Brändén-type).
- The real-rootedness criterion in §2.2 is LY-1 Theorem C's Hermite–Biehler form.
- Lemma D is Q1 Lemma 1's dominance argument at σ₀ = 1/2, made asymptotic by Rankin's trick (as in HT/de Bruijn).
- Lemma C is LY-1 Cor. D / KT40's twist invariance, extended to frozen Hardy models with a free archimedean frequency.
- Adolphson–Sperber and Denef–Loeser (via Wan).
- The phase-1 positivity of §2.4 is in the spirit of Eneström–Kakeya / Pólya positivity criteria (FROM MEMORY).

New on the record (unreviewed):
- Theorem A′'s threshold max(supp) < Q, with the CERTIFIED instance and control;
- Lemma C as stated;
- the CERTIFIED off-line zero of Q1's B1 at M = 150, and Lemma B with its census;
- the phase-arc picture of B1's twist-sensitivity;
- the moving-c reading of V2;
- the TW and lasso calibration repairs.

None of it is a lever on RH by itself.

---

## 10. Closure (for bb)

### 10.1 Final table: the whole memo

| obstruction | workaround | outcome | next |
|---|---|---|---|
| V1/O1 lcm(supp) < t/2π (Lemma 1); "exponential margin" | u-lift + one Diophantine coordinate (Lemma A, Thm A′) | **WORKS**: KS shape needs only max(supp) < Q; AFE length admissible (PROVED; CERTIFIED instance + control, §2.1) | bb: referee Lemma A / Thm A′ |
| O2 divisor box (Prop 2, QL1) | same | **WORKS**: simplex admissible as A's support | — |
| O3 χ adjoined ⇒ F(0) = 0 | same (reflect u against the n = 1 corner) | **WORKS** | — |
| new N1: D-stability of A | Lemma D (Rankin; Euler y ≤ (log N)^{2−ε}) | **PARTIAL**: PROVED for N ≥ N₀; boundary measured and CERTIFIED at y ≈ log N on 10³–10⁸ (§8.1) | hand-off H1 |
| new N2: free archimedean phase | Lemma C | **FAILS at (a)** (PROVED) | — |
| N2 escape: lock the phase | B1 positivity (η = 1) | **PARTIAL** phenomenon; whole line FALSE (CERTIFIED at M = 150, t = 774.97); Gram-level | — |
| N2 escape: lock the phase faithfully | locked AFE + Lemma C′ + universal phase e^{iπ/4} | **FAILS**: whole line false (CERTIFIED off-line zeros, N = 5, 13); window version = (c) | — |
| Question D (beat Gram + primes ≤ (log T)²) | D-stable Euler / mollified / GHK models | **FAILS** on the tested range: in-order 0.49–0.72 vs RS 0.07 (§8.3) | hand-off H1 |
| O5 Lemma 3 deficit | signed pairs; Beurling generators; Thm A′ | **FAILS**; survives via the D-stability boundary | H1 |
| O4 Γ-terms fitted | density = log Q exactly | **PARTIAL** (main term derived; −T/2π not) | — |
| O6/O7 product step RH-blind | phase-aware positivity step (§2.4) | **PARTIAL → FAILS (c)** | — |
| V2/O9 genus is the wrong invariant | moving c(x) → 0; Adolphson–Sperber degree n!V | **PARTIAL**: V2's letter met (PROVED); blind, torus-average (a), no q ↔ x bridge | — |
| O8 degree tied to scale | Weil bound in q at a fixed polytope | **FAILS** | — |
| O10 c = 1 uses Littlewood | avoid c = 1 | moot | — |
| O11 Borger / Frobenius | ψ_p on the u-lift | **FAILS** (a change of scale, not a symmetry) | — |
| O12 mechanism B has no unknown | §3's genuine Weil bound | **FAILS** at the bridge | — |
| O13 far mirror pairs | Thm A′ threshold | **WORKS** as an explanation (CERTIFIED control) | — |
| O14 Gram-plus-a-few-primes | D-stable models | **FAILS** on range (§8.3) | H1 |
| O15 twist-blind | Lemma C / C′ | explained; **FAILS** as a lever | — |
| O16 B1 positive-coefficient effect | Lemma B, phase arc | **PARTIAL**; CERTIFIED counterexample | open small conjecture (§2.4) |
| O17 FQ lost in the limit | — | **FAILS** | — |
| O18 d = 1 step (KT53(a)) | D-stability only | **PARTIAL** (ζ_K admissible; vacuous on its zeros) | — |
| O19 QC-0 / Bagchi | window Hurwitz | not addressed beyond (c) | — |
| O20 TW at the wrong axiom | D-stability step | **WORKS** (TW fails at the FE) | — |
| O21 lasso | Lemma A step | **WORKS** | — |
| O22 calibration | run (§4, §2.4, §8) | letter met for Thm A′; **NOT PASSED** (no kill test passed) | — |

**Cell verdict: QC-1 V1 CLOSED.** The written negative is §§2–8. Lee–Yang/KS-shaped models of ζ fall into three classes, and each is
blocked:
- free archimedean frequency: twist-invariant, reason (a) (Lemma C);
- lattice-locked frequency: one phase direction (Lemma C′), and whole-line real-rootedness is false (CERTIFIED);
- otherwise: true only on windows, reason (c).

Within the D-stable class, nothing tested beats Gram + primes ≤ (log T)².

### 10.2 Record-relevant claims, flagged for bb

**R1. The record's "disjoint, by an exponential margin" holds only in prime coordinates.** (CONFIRMED by bb, REVIEW_P3 §1.)
- The text, anchored by my own check of the files (gate0.md md5 1ec8ba30, Q3 theory.md as of record):
  - "disjoint, by an exponential margin" is at **qc1/Q3/theory.md:32–33**;
  - the gate's statement is item 2, **gate0.md:86–89** ("are disjoint (Q3 Lemma 1, PROVED)");
  - Lemma 1 itself is theory.md:266–272, with the consequence at :303–305.
  - Note for bb: REVIEW_P3 places the phrase at gate0.md:33. In the gate of record, line 33 is in the CORE quotation (the Siegel-zero
    sentence). The phrase is in Q3 at :33, so I take that to be the intended anchor.
- Lemma 1 is correct as stated: χ is replaced by a monomial in the prime variables.
- But a KS stable pair exists in suitable coordinates whenever max(supp) < t/2π and the prime part is D-stable (Theorem A′, §2.1,
  PROVED). This covers the AFE length √(t/2π).
- CERTIFIED instance (out/cert_ulift.json): support 3-smooth n ≤ 10⁴, lcm 53,747,712 ≫ Q = 20000; Arb winding 32 = certified sign
  changes 32 on [1000, 1020] and [5000, 5020]. Control Q = 4608: 4 certified off-line zeros per window.
- **What stays true (bb's sharpened reading, adopted).** The regimes remain disjoint, but the separator is D-stability, not the lcm.
  - The margin is still exponential, in **prime content** rather than in length: the certified D-stability boundary is y ≈ log N on
    10³–10⁸, while ζ's AFE needs every prime ≤ N.
  - Twist-invariance (Lemma C) blocks the whole frozen class.
  - The asymptotic ceiling is open (H1).
- Wording for the record (bb's): "disjoint; in prime coordinates by Lemma 1's lcm margin; in general coordinates by D-stability (prime
  content y ≈ log N measured, against N needed), with twist-invariance (Lemma C) blocking the frozen class".

**R2. Q1's B1 box model is not real-rooted on the whole line.**
- At M = 150 (Q1's T₀ = 10³ model, screen.md:405), it has the off-line pair s = 1/2 ± 0.068669366 + 774.968775i.
- CERTIFIED: Telperion arb_winding, winding 1 in [0.06, 0.08] × [774.96, 774.98] and in its mirror, at 128 and 256 bits. Window [770, 780]:
  8 zeros in |Re w| < 1 against 6 in |Re w| < 0.01 (out/cert_b1.json).
- Q1's window [1000, 1100] is unaffected. Q1 §6's "(ii) … holds on the windows tried … for B1/B4 for ζ (CERTIFIED)" stands as worded.
  Q1 §0 item 4 (screen.md:42), "box models … pass QC-b for ζ at every scale, CERTIFIED", holds on the windows tested only. The
  gate (gate0.md:12) reads them under QC-b(iii), a window, so its wording stands.
- Lemma B (PROVED) gives the general mechanism, with its census (24 of 4105 13-smooth M ≤ 10⁶).
- By Lemma A, B4 (the full box with the free phase) is a KS pair for every M ≤ Q and stays real-rooted. R2 concerns B1 only.
- **bb's extra point, for Q1's record** (REVIEW_P3 §2). screen.md:42 calls B1 a "palindromic KS pair". A KS stable pair is
  real-rooted on its whole line (KS Thm 1), and B1(150) is not. So **B1 is palindromic but not a KS stable pair in general.**
  B4 is a KS pair: by Lemma A, the box P = ∏_p Σ_{j≤e}(p^{−1/2}z_p)^j has its zeros at |z_p| = √p > 1.

Also for bb, minor:
- (i) §2.2's first D-stability probe has an uncertified y = 11 hit at N = 10⁵. It is superseded by the certified y = 13 (§8.1).
- (ii) The first run of out/dstab.py had a weight bug and was discarded (§8, Correction).

### 10.3 Consolidated Telperion statement layer (for the lead's Lean build; nothing was built here)

Kernel targets: finite or algebraic, ready to state. Mathlib names are indicative.

```lean
-- (L1) Lemma A (u-lift).  Astar A ℓ := Σ_{m ∈ A.support} conj (coeff m A) • X^(ℓ - m),  with ∀ m ∈ A.support, m ≤ ℓ.
theorem ulift_dstable {n : ℕ} (A : MvPolynomial (Fin n) ℂ) (ℓ : Fin n →₀ ℕ)
    (hℓ : ∀ m ∈ A.support, m ≤ ℓ) (η : ℂ) (hη : ‖η‖ = 1)
    (hA : ∀ z : Fin n → ℂ, (∀ j, ‖z j‖ < 1) → MvPolynomial.eval z A ≠ 0) :
    ∀ (z : Fin n → ℂ) (u : ℂ), (∀ j, ‖z j‖ < 1) → ‖u‖ < 1 →
      MvPolynomial.eval z A + η * u * MvPolynomial.eval z (Astar A ℓ) ≠ 0

-- (L1') Theorem A' support step: the Diophantine rows put every Hardy-form exponent in the box [0, top], AND the u-frequency
-- s = log Q − cmax/K − Σ_p r_p D_p is positive (REVIEW_P3 N3; this is where Q > max S enters).  Instance: S = 3-smooth n ≤ 10^4,
-- K = 64, q_p = ⌊64 log p⌋, r_p = log p − q_p/K, Q = 20000, ΣD_p = 13 + 8 = 21 < K·log(Q/9216) ≈ 49.6.
theorem thmA'_box_instance :
    (∀ n ∈ smooth23 10000, 0 ≤ qdot n ∧ qdot n ≤ cmax ∧ (∀ p ∈ ({2,3} : Finset ℕ), padicValNat p n ≤ D p)) ∧
    0 < Real.log 20000 - (cmax : ℝ) / 64 - ((Real.log 2 - (q 2 : ℝ) / 64) * D 2 + (Real.log 3 - (q 3 : ℝ) / 64) * D 3)

-- (L2) Lemma B instance, M = 150 (Liouville sign pattern).  REAL TARGET, UNBUILT.  The M150_1..6.lean emissions are VACUOUS
-- (`0 ≤ c`, positive rational constants, unused x; REVIEW_P3 R4); their inputs are in out/telperion_prove/INPUTS.txt.
-- Suggested proof: bracket each 1/√k (k = 2, 3, 5, 6, 10) with Real.lt_sqrt / Real.sqrt_lt' at the INPUTS.txt rationals,
-- then linarith.  S = −0.0071945894…
theorem b1_150_liouville_neg :
    1 - 1/Real.sqrt 2 - 1/Real.sqrt 3 - 1/Real.sqrt 5 + 1/Real.sqrt 6 + 1/Real.sqrt 10 < 0

-- (L3) Lemma D instance: Bohr dominance for zeta's {2,3}-Euler truncation at N = 10^4 (Arb-certified, out/lemmaD.json).
theorem tail_23_1e4 :
    1/((1 - 1/Real.sqrt 2)*(1 - 1/Real.sqrt 3)) - ∑ n ∈ smooth23 10000, 1/Real.sqrt n
      < 1/((1 + 1/Real.sqrt 2)*(1 + 1/Real.sqrt 3))

-- (L5) Lemma C' (locked twist identity), an algebraic identity of Laurent-polynomial evaluations, finite for given S, M:
--   F_{η'}^{χ}(z) = F_{η' * conj(χ(M))}^{1}(χ • z),   χ • z := (χ_p * z_p)_p,  |χ_p| = 1,
--   where F_η^{χ}(z) := Σ_{n∈S} χ(n) c_n z^{α(n)} + η Σ_{n∈S} conj(χ(n)) c_n z^{α(M) - α(n)}.
theorem lemmaC'_identity {S : Finset ℕ} {M : ℕ} (c : ℕ → ℝ) (χ : Primes → Circle) (η' : Circle) (z : Primes → ℂˣ) :
    Flocked S M c χ η' z = Flocked S M c 1 (η' * conj (χ.eval M)) (χ • z)

-- (L6) The universal locked phase (Stirling).  Statement with an explicit constant; NOT finite: it needs complex Stirling for
-- log Γ with an error bound.  Instances M = 25, 169, 10^3 are Arb-class (§8.4: arg/π = 0.24992, 0.24999, 0.249998).
theorem chi_locked_phase (M : ℕ) (hM : 1 ≤ M) :
    ‖Complex.arg (riemannChi (1/2 + 2 * π * M * I) * (M : ℂ) ^ (2 * π * M * I)) - π / 4‖ ≤ 1 / M
```

Arb trust class (WindingBoxZero backend; method "segment-enclosure (centred form)"; NOT kernel claims; each recheck at doubled
precision and doubled subdivision agreed):
- A1, out/cert_b1.json: B1_ζ(150) off-line pair (R2).
- A2, out/cert_ulift.json: Theorem A′ instance and control (R1).
- A3, out/cert_dzero_*.json: 13 polydisc zeros at the D-stability boundaries (6 Euler, 3 molly, 4 GHK).
- A4, out/locked_line_zero.json: faithful locked-AFE off-line zeros, N = 5, 13.

The (L1') constant names (qdot, cmax, D) are placeholders. The lead should instantiate them from out/cert_ulift.py's support when the
instance is built.

### 10.4 Hand-off H1 (future; lives inside reason (a))

**The asymptotic D-stability ceiling.**
- Question: for ζ's Euler truncation A_{N,y} (also mollified and GHK), is y_max(N) = (log N)^{2+o(1)}, or does it grow faster?
- Known:
  - Lemma D gives y_max ≥ (log N)^{2−ε} for N ≥ N₀ (PROVED).
  - On 10³–10⁸ the boundary is ≈ log N (CERTIFIED).
  - Bohr dominance is not sharp: tail/m at the boundary is 12–148 and grows with N (out/dominance_ratio.json). So the
    upper-heuristic (log N)² is unproved.
- Why it is only a hand-off:
  - D-stability is torus-wide. Any answer is twist-invariant (Lemma C), so even "faster than (log N)²" stays inside reason (a). It
    would revive Question D only as a statement about all twists at once.
  - The QC-c data (§8.3) give no sign that more prime content within D-stability approaches ζ (0.49–0.72 in order).
- First step for whoever takes it: explain the first polydisc zero. The certified radii are mostly > 0.97, so the zeros sit near the
  distinguished boundary. Test whether the boundary is set by the large values (not the sup) of the twisted truncation at σ = 1/2.
  Fit tail/m at y_zero against N.

conjecture1_proved = False. Nothing in this memo is progress on RH.
