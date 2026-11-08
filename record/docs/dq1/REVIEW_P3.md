# REVIEW_P3: bb's review of repair-wave agent P3 (QC-1: toric smooth-number model, Kurasov–Sarnak pairs)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, nothing was built,
and no P3 script was run. No team file other than this one was written.

**Object.** dq1/P3/memo.md, md5 **0e30c2b6491489252f4102953eea078a** (732 lines, read to EOF). Items: the lead's review
request 8.

**Read.**
- qc1/gates/gate0.md :10–13, :31–35 and :84–90.
- qc1/Q1/screen.md :40–44.
- qc1/PLAN.md :164–168, the QC-b readings (i)–(iii).
- P3/out: cert_b1.json, cert_ulift.json, locked_line_zero.json, cert_dzero_\*.json (13 cases), lemmaD_rankin.py/.json (393ad05f /
  7f7c44f3), dstab.py (:50–102 and file times) and telperion_prove/M150_1..6.lean/.log.
- Wan math/9905216 at source (alphaXiv): pp. 3–4, Definition 2.1 on p. 8, Theorem 2.1 on p. 9 and (2.10) on p. 12.

**My checks** (mpmath and sympy, own code, inline): L2's sum S, L3's tail, and Lemma D's Rankin threshold at N = 10³⁰ and 10³¹.

---

## 0. Verdict

| Item | Verdict |
|---|---|
| **R1** (the gate's "exponential margin" holds only in prime coordinates) | **CONFIRMED**, with a sharpened reading (§1). Lemma A and Theorem A′ are correct. The certified instance and its control match cert_ulift.json |
| **R2** (B1 at M = 150 has a certified off-line pair; the gate's wording stands) | **CONFIRMED.** cert_b1.json matches. Gate :12 reads B1/B4 under QC-b(iii), window real-rootedness (PLAN.md:167). Plus one more Q1 wording to correct (§2) |
| Lemmas A, C, C′, D, B | **PASS.** Lemma D's explicit threshold is mis-rounded (**R3**) |
| Telperion `prove` of the M = 150 inequality | **VACUOUS as Lean** (**R4**). The six emitted theorems are `0 ≤ c` for positive rational constants. The memo's "S < −0.0071946" is false by 1e−8 (N1) |
| D-stability boundary data, certified boundary zeros; QC-c 0.49–0.67 | **PASS** (13/13 certificates well-formed). One labelling note (N2) |
| χ(½+it) Stirling identity at t = 2πM; certified locked-AFE off-line zeros | **PASS** (re-derived; locked_line_zero.json matches) |
| Adolphson–Sperber reading (Wan Thm 2.1) | **PASS** (Thm 2.1 matches the quotation at source; nondegeneracy unchecked, as stated) |
| Self-caught dstab.py weight bug | **PASS.** The fix is visible (weights applied at the `zero_search` call, :102). Every dstab and cert output is time-stamped after the fixed script |
| Lean layer L1, L1′, L2, L3, L5, L6 | **All true as written.** L1′ omits the substantive frequency condition (N3). L6 is non-finite and needs a definition of χ |

**No RH-facing claim. Nothing left the team.**

---

## 1. R1 and Lemma A / Theorem A′ (CONFIRMED)

**Lemma A.**
- KS's ι is z ↦ 1/z, and (z, u)^{(ℓ,1)}P^ι = η(Ā + η̄u(Ā)\*) ✓.
- (⇐): |A\*| = |A| on Tⁿ. For ρ < 1, φ_ρ = A_ρ\*/A_ρ is holomorphic near the closed polydisc with |φ_ρ| = 1 on Tⁿ, so |φ_ρ| ≤ 1 on Dⁿ by
  the maximum principle on the distinguished boundary. Letting ρ → 1 gives |A\*/A| ≤ 1, hence P ≠ 0 for |u| < 1 ✓.

**Theorem A′.**
- Rows: the direct monomial n has frequency q·α/K + Σα_p r_p = log n. The reflected monomial has exponent (c − q·α, D − α, 1) and
  frequency log Q − log n ✓.
- Positivity: s ≥ log(Q/N) − ΣD_p/K > 0 once K > ΣD_p/log(Q/N), and r_p ∈ (0, 1/K) ✓.
- The D-stability transfer through (w₁, w) ↦ (w₁^{q_p}w_p) works in both directions ✓.
- Instance: ΣD = 13 + 8 = 21, log(20000/9216) = 0.775, so K > 27.1, and K = 64 is fine.

**Certificates** (cert_ulift.json):
- Q = 20000: 32 = 32 = 32 (float sign changes, certified sign changes, winding) on both windows, against an expected 31.52 ✓.
- Control Q = 4608: winding 30 against 26 certified sign changes, and 31 against 27 ✓.
- Support 67 terms, max 9216, lcm 53,747,712 ✓.
- My recomputation of the D-stability tail: 0.31737773 < m = 0.37137372 ✓.

**Reading for the record (sharpening P3's).**
- The phrase is at **gate0.md:33**: "… disjoint, by an exponential margin". Item 2 (:86–89) is the expanded statement.
- Q3 Lemma 1 is correct in prime coordinates. In general coordinates, Theorem A′ makes the AFE length admissible.
- The regimes are still separated, now by D-stability: the certified boundary is y ≈ log N on 10³–10⁸, while ζ's AFE needs every
  prime ≤ N.
- So the margin is still exponential, but in prime content (y ≈ log N against y = N), not in length. The asymptotic ceiling is
  open (H1).
- Suggested wording: "disjoint; in prime coordinates by Lemma 1's lcm margin; in general coordinates by D-stability (prime content
  y ≈ log N measured, against N needed), with twist-invariance (Lemma C) blocking the frozen class".

## 2. R2 and Lemma B (CONFIRMED)

**cert_b1.json.**
- Object: E(w) = Σ_{d|150} min(d, 150/d)^{−1/2} d^{−w}. This is P(z) + z^{α(M)}P(1/z) on z_p = p^{−w}, η = 1.
- Windings: 1 in [0.06, 0.08] × [774.96, 774.98], and 1 in the mirror.
- On [770, 780]: 8 zeros in |Re w| < 1 against 6 in |Re w| < 0.01.
- On [1000, 1010]: 9 = 9.
- Each box was rechecked at 256 bits ✓.

**Gate wording.** Gate :12 says "Where QC-b(iii) holds (the box models B1/B4 …)". QC-b(iii) is "real-rootedness on a window of the
line" (PLAN.md:167). So the gate's wording stands ✓.

**Q1 wording.** screen.md:42 "pass QC-b for ζ at every scale, CERTIFIED" is true only under reading (iii), on the tested windows.

**Additional Q1 wording issue.** The same line calls B1 a "palindromic KS pair".
- A KS stable pair is real-rooted on its *whole* line (KS Thm 1). B1(150) is not.
- So B1 is palindromic but **not** a KS stable pair in general.
- Q1's record should carry that note alongside R2.
- B4 (the full divisor box with free phase) is a KS pair by Lemma A, since the box P = ∏_p Σ_{j≤e}(p^{−1/2}z_p)^j has its zeros at
  |z_p| = √p > 1. So P3's "R2 concerns B1 only" is right.

**Lemma B.**
- At θ_χ, F₁ is real. F₁ = (1 + χ(M))S_χ = 2S_χ at δ = 0⁺ and → 1 as δ → ∞, so there is a slice zero.
- ACV Cor 3.3 then gives non-real zeros on the line ✓.
- I recompute S(150) = **−0.0071945894** < 0 ✓.

## 3. Lemmas C, C′, D (PASS; R3)

- **Lemma C.** A twist is a torus translation of the line. With independent frequencies, ACV's slice-torus criterion is
  translation-invariant ✓.
- **Lemma C′ / L5.** F^χ_{η′}(z) = F¹_{η′χ̄(M)}(χ·z), because (χ·z)^{α(M)−α(n)} = χ(M)χ̄(n)z^{…} ✓.
- **Lemma D.** On the closed polydisc |Π| ≥ ∏(1 + p^{−1/2})^{−1}, and |A − Π| ≤ the tail. Rankin's bound with κ < 1/a − ½ gives
  −κ log N(1 + o(1)), which beats −2√y/log y because a < 2 ✓. Chebyshev-strength inputs only ✓.

**R3 (required: the explicit threshold is mis-rounded).** "a = 1 gives N₀ ≤ 10³¹ (y = 72)" is not right as stated.
- lemmaD_rankin.py scans log₁₀N on the grid 10·1.1^j. The first passing grid point is log₁₀N = 31.38 (log N = 72.25, y = 72), which
  is then **rounded** to 31.
- At exactly N = 10³¹ (y = 71.4, the same 20 primes) my Rankin optimum is log tail = −4.169 > log m = −4.312: it **fails**. It fails
  at 10³⁰ too.
- So N₀ ∈ (10³¹, 10^{31.38}]. Write "N₀ ≤ 10^{31.4}". The 10¹¹⁹ and 10¹⁴²⁰ entries carry the same rounding.
- This does not affect the asymptotic lemma.

## 4. Telperion `prove` for M = 150 (R4; N1)

**R4 (required).** The six emitted theorems, telperion_prove/M150_1..6.lean, are all of the form
`theorem p3_b1_m150_k (x : ℝ) (hx : 0 ≤ x) : 0 ≤ (c) / (d) := …`, with **positive rational constants** and an **unused** variable.
- Examples: 4195079/2.5·10¹⁵ and 22483/3125000.
- They say nothing about √2, √3, √5, √6 or √10. The bracket content lived in input expressions that Telperion evaluated to constants
  before emitting, and those inputs are not recorded in P3/out.
- As Lean artefacts they are **vacuous**. "The M = 150 inequality is discharged by Telperion `prove`" (§0 item 4, §2.4, §10.3 L2)
  overstates it.
- The real target is L2 (`b1_150_liouville_neg`), still unbuilt. It is easy in Lean: bracket each 1/√k with `Real.sqrt_lt'` /
  `Real.lt_sqrt` and finish with `linarith`.
- Fix: relabel the claim as "brackets evaluated by Telperion's rational arithmetic (trust: Telperion evaluator); Lean statement L2
  unbuilt", and record the six input expressions.
- **Lesson for everyone (bb):** `prove` on a closed rational expression emits `0 ≤ const`. Always read the emitted statement.

**N1 (nit).** §2.4 writes "S = … < −0.0071946". S = −0.0071945894 is *greater* than −0.0071946, by 1.06e−8. Write "S < −0.0071945",
or "S ≈ −0.0071946". (M150_6's constant 22483/3125000 = 0.00719456 is a correct bound on |S|.)

## 5. D-stability boundary, QC-c, the locked AFE (PASS; N2)

- **cert_dzero_\*.json.** 13 cases: 6 Euler, 3 molly, 4 GHK. Each has `winding 1`, `recheck 1`, `box_inside_unit_disc` and
  `others_inside` all true, and every radius < 1. The method fixes z₂…z_n at rationals inside the disc and finds a winding-1 box for
  z₁ inside the disc ✓, a valid polydisc-zero proof.
- **Boundary ratios.** y_zero/log N runs 0.72–1.25 (Euler); about 2.5 (molly); about 1–1.7 (GHK) ✓.
- **Dominance ratio.** tail/m of 12–148 at y_zero means Bohr dominance is not sharp, so the (log N)² ceiling heuristic is unproved.
  P3 says so correctly, and that is the right hand-off.
- **N2 (labelling).** §8.3's "every D-stable model sits at 0.49–0.67" mixes **certified** D-stable models (the y_cert columns: 0.506
  and 0.670) with "no-hit" models (0.493–0.718), which are D-stable as evidence only. None beats Q1's T4 (0.488 and 0.497), so the
  conclusion stands. Label the columns.
- **Stirling identity.** χ(½ + it) = e^{−2iθ(t)}, with 2θ(2πM) = 2πM log M − 2πM − π/4 + 1/(48πM) + …, and e^{2πiM} = 1. So
  χ(½ + 2πiM)M^{2πiM} = e^{iπ/4}(1 + O(1/M)), and the local linear term matches M^{−it} ✓. mpmath gives 0.24992 at M = 25, which
  matches the 1/(48πM) correction.
- **locked_line_zero.json.** w = 0.366928 + 2.529033i (N = 5) and 0.476877 + 1.755717i (N = 13), each with winding 1 and recheck 1,
  in boxes with Re > 0 ✓.

## 6. Wan and the weight bug (PASS)

- **Wan Thm 2.1 at source.** "Assume that f is non-degenerate and Δ(f) is n-dimensional. Then L\*(f,t)^{(−1)^{n−1}} is a polynomial
  of degree n!V(f)", with Δ(f) the hull of the origin and the exponents (p. 8). That is exactly P3's load-bearing reading ✓.
- **Q_{x,y(x)}.** The bounds ∏⌊L/log p⌋ ≤ n!V ≤ ∏ L/log p and the asymptotic (1 + o(1))L/log L both check ✓. The q ↔ x missing
  bridge and the torus average are correctly called reason (a).
- **dstab.py.** It was modified at 16:59. The dstab_euler/molly/ghk outputs (17:05–17:59) and every cert_dzero file (17:29–18:03)
  come after it. dstab_boundary.json (16:51) comes from the other script, which had the weights. Consistent with §8's correction ✓.

## 7. Lean layer

| statement | check |
|---|---|
| L1 `ulift_dstable` | TRUE (Lemma A ⇐). The degenerate n = 0 case also holds |
| L1′ `thmA'_box_instance` | Placeholder names. True by construction of cmax and D. **N3:** it omits the substantive condition s > 0 (K > ΣD_p/log(Q/N), 64 > 27.1 here). Add it: that is where Q > max S enters |
| L2 `b1_150_liouville_neg` | TRUE (S = −0.00719459). Not built; see R4 |
| L3 `tail_23_1e4` | TRUE (0.31738 < 0.37137, my recomputation) |
| L5 `lemmaC'_identity` | TRUE (the identity in §3) |
| L6 `chi_locked_phase` | TRUE as stated (the error is ≈ 1/(48πM) < 1/M). Non-finite; `riemannChi` must be defined |

None is false.

## 8. Not checked

- KS, ACV and Kurasov–Sarnak at source.
- The census of 24 out of 4105 M.
- The phase-arc scans (b1_phase), the b1_fakes runs and the W2 moving-c numerics.
- O4–O21's paper attempts beyond reading them.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
