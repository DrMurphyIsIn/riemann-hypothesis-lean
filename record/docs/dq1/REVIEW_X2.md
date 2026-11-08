# REVIEW_X2: bb's review of combination-wave agent X2 (M2 twist tolerance; M9, G3 against CX-1's nodes)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, nothing was built,
and no X2 script was run. No team file other than this one was written.

**Object.** dq1/X2/memo.md, md5 **cb2bd2cd752649a63449b32109a11576** (766 lines, read to EOF). Items: the lead's
review request 6. Theorem C is the urgent item.

**Sources read at source this session (alphaXiv).** Raghunathan 2005.11381 v2, pp. 1–19: the definitions (P1)–(P4) and the classes
on pp. 2–3; Lemma 3.1 and its proof on pp. 7–8; Thm 4.3 on pp. 9–11; Thm 5.1 with its full proof on pp. 12–15; §§6–7, including
p. 18. I did not re-read Soundararajan math/0306300; X2's quotation of it is used as X2's.

**Records read.**
- cx1/X1b/lattice.md (04279fc6) :86–101, the property definitions E, N, I, U, Γ, S, R, and :360–372, the node table.
- P1/memo.md §10.2 and §10.4 (via REVIEW_P1 and directly).
- X2/out/m2_liouville.txt (1e8dc93a) and m2_cert_chi5.txt (e3ae9272).
- X2/scripts/m2_cert.py `ball_verdict` (:123–128).

---

## 0. Verdict

| Item | Verdict |
|---|---|
| **Theorem C** (degree 1: Euler product + Λ ≥ 0 + Γ-FE + finitely many poles ⇒ F = ζ) | **HOLDS.** It is a correct deduction from Raghunathan Thm 5.1(1)+(2). I re-derived every step. **Required fix R1**: withdraw "no finite-order assumption" |
| **Does it close P1's strong-form GAP?** | **YES**, in P1's own setting (A₁(1), Λ ≥ 0, finite order, which P1 assumed), for every q, including multi-prime S at σ\* ∈ {0, ½}. The degree-2 G3₂ GAP is untouched |
| θ\*: psd brackets, ball upper bounds, √(λ_eλ_o)/\|d\|, Lemmas T1/T2 | **PASS.** The certificate logic is sound. T1 and T2 are re-derived, and their numbers match. The formula is a COMPUTED two-state approximation inside a PROVED sandwich |
| Convexity of K_L | **PASS** (trivial: an affine family in a convex cone). Note N1 on "first exit at θ = π" |
| KT74 quantified (L = 0.3634; Liouville PD at 0.3594 on the class) | **PASS.** Corollary K's logic is right, and the NOT_PD verdict is a full-ball negative pivot |
| ζ-pin calibration (χ₅ 0.49 rad; DH the whole circle) | **PASS with labels.** The χ₅ bracket is certified on the class (and gives a full-class upper bound). DH's whole circle is COMPUTED (float), not certified |
| CX-1 node collapses and the {S} correction | **PASS.** {S}, {R}, {I, S} and {I, R} go to (1) in degree 1. X1b's degree-1 {S} entry was incomplete, as X2 says |

**No RH-facing claim. Nothing left the team.** Theorem C, as X2 itself says, is vacuous as a mechanism: the class is {ζ}, and it
adds no zero information.

---

## 1. Theorem C (HOLDS; R1)

**What Raghunathan proves** (at source, p. 12). Thm 5.1, for F ∈ A₁#(1), i.e. (P1)–(P3), degree 1, abscissa ν ≤ 1:
- **(1)** For some A ∈ ℝ and q ∈ ℕ, a_n n^{−iA} is periodic mod q, and F = Σ_χ P_χ(s)L(s + iA, χ\*) with P_χ ∈ A₀#.
- **(2)** If F ∈ A₁(1), meaning that it also satisfies (P4) (an Euler product with |b_{p^k}| ≤ Cp^{kθ} for *some* θ > 0, not
  θ < ½), then F_p = (1 − χ_p p^{−s+iA})^{−1} for p ∤ q, with the same A and q.
- Full classification (F = L(s + iA, χ)) needs F ∈ G, i.e. θ < ½ and (P3′). Theorem C does not need that, because Λ ≥ 0 does the
  rest.

**Steps, checked.** I derived step 3 on my own before reading X2's; I chose the same u.
1. **Membership.**
   - Λ ≥ 0 gives b_{p^k} ≥ 0. Then coefficient-wise exp-domination gives Σ b_n n^{−σ} ≤ Σ a_n n^{−σ} < ∞ for σ > ν, hence (P4)
     with any θ > 1 ✓.
   - ν ∈ [½, 1] is a hypothesis ✓.
2. **The base is ζ.**
   - Λ_F(p) = χ_p p^{iA} log p ≥ 0 with |χ_p p^{iA}| = 1 forces χ_p p^{iA} = 1.
   - Then A·φ(q)·log p ∈ 2πℤ for every p ∤ q, which forces A = 0, since log p₁/log p₂ ∉ ℚ.
   - So χ_p = 1, and a(u) = 1 for (u, q) = 1 ✓.
3. **Bad factors.** Take p^e ∥ q, q′ = q/p^e, k > e and u = p^{k−e} + q′. Then (u, q) = 1 and p^e u = p^k + q.
   - Periodicity and multiplicativity give a(p^k) = a(p^k + q) = a(p^e)a(u) = a(p^e).
   - So H_p := (1 − T)F_p(T) is a polynomial of degree ≤ e ✓. This is the new input; P1 used only 5.1(2).
4. **Pringsheim.**
   - log F_p = Σ(1 − p_k)T^k/k has non-negative coefficients.
   - If ρ < 1, the rational F_p would be regular at ρ with F_p(ρ) ≥ 1, contradicting Pringsheim.
   - So every inverse root has |α| ≤ 1, and H's zero rows lie in Re s ≤ 0 ✓.
5. **The FE row argument.**
   - Γ's zeros and poles lie on finitely many horizontal lines, so infinitely many points of a zero row of ζH stay zeros of Φ.
   - Their mirrors lie in Re ≥ 1, where Q^sGζH ≠ 0 apart from finitely many points ✓.
   - Small point: ζ(1 + it) ≠ 0 is classical (Hadamard–de la Vallée Poussin), so the second-hand Vinogradov–Korobov citation is
     unnecessary.

**R1 (required): "no finite-order assumption" is not justified.** This affects §4.2 "What is new" and (ii), and §0 item 6.
- Raghunathan's (P1)–(P3) state no growth condition. But Lemma 3.1's contour shift (pp. 7–8: "move the line of integration from
  u = c to u = −1 + η") silently discards the horizontal segments, and that needs growth control of F in vertical strips.
- Raghunathan himself verifies "the boundedness of the L-functions in vertical strips [GS01]" when he checks that his examples
  "satisfy all the conditions of the theorem" (§7, p. 18).
- KP99's S# includes finite order explicitly.
- So Theorem C inherits an implicit finite-order (bounded-in-strips) hypothesis. State it.
- Nothing downstream changes:
  - P1 §10.2 assumed finite order;
  - CX-1's Γ includes "(s−1)^m F entire of finite order" (X1b :95–96).
- (FROM MEMORY, not load-bearing: Knopp's "abundance principle" says Hamburger-type uniqueness fails without a growth condition, so
  the hypothesis is not merely cosmetic.)

**Consequences for the record.**
- P1 §10.4, row "G3, the strong form F = ζ" should become **PROVED** in degree 1, for A₁(1), Λ ≥ 0 and finite order, via Theorem C.
- §10.2's σ\*-case analysis is then superseded in degree 1.
- The G3₂ (degree-2 graft) strong-form GAP is unaffected: Theorem C is degree 1 only.
- P1's owner should re-read before the table changes, as X2 says.
- The calibration table in §4.2 is consistent. For example, F₂ = ζ(1 + 2^{−s}) does have Λ ≥ 0 (Λ(2^k) = log 2·(1 + (−1)^{k+1}) ≥ 0)
  and fails exactly at the FE (H₂ = 1 + T, |α| = 1), as step 5 predicts.

**Lemma P (E-nodes) checks.**
- Multivariable Pringsheim along rays puts P ≠ 0 on the open unit polydisc, so the zeros lie in Re s ≤ 0.
- P is bounded below by its last term as Re s → −∞.
- The FE mirror argument then leaves finitely many zeros.
- Hadamard for order ≤ 1, with P(σ) → 1, gives P ≡ 1 ✓.
- The mixed-χ shape is correctly left OPEN.

## 2. θ\* and Lemmas T1/T2 (PASS)

**Identity (1.1).** W − Q_ζ(g₁) − Q_ζ(g₂) = −√2 log 2·Re((e^{iθ} − 1)f(log 2)). Arch and pole see only Re f = f₁₁ + f₂₂, and
Im f = f₂₁ − f₁₂ ✓. Only the k = 1 atom is present for 2L < log 4 ✓.

**Lemma T1.**
- |f(log 2)| ≤ ‖g‖², and |e^{iθ} − 1| = 2|sin(θ/2)| ✓.
- Number: 2·1.52e−7/(2√2 log 2) = 1.55e−7 ✓.

**Lemma T2.**
- X = −√2 log 2 sin θ·D and |c₁ᵀDc₂| = ½|f₁₂ − f₂₁| ≤ ‖g₁‖‖g₂‖. The Schur complement then gives β − ‖X‖²/α ✓.
- I matched the sign of X against m2_cert.py's matrix (`−√2·im·D`) ✓.
- Number: √(1.52e−7·3.04e−5)/(√2 log 2) = 2.20e−6 ✓.

**Two-state formula.**
- From §1.2's row (λ_e 1.5205e−7, λ_o 3.0420e−5, d 0.05840) I get √(λ_eλ_o)/d = **3.683e−5**, against the table's 3.68267e−5 ✓.
- Status: the PROVED part is the sandwich arcsin(√(λ_eλ_o)/(√2 log 2)) ≤ θ\* ≤ θ_2st. The upper bound is class-rigorous only if the
  2×2 compression is enclosed. "θ\* = √(λ_eλ_o)/|d| to 0.2%" is COMPUTED, as labelled.

**Certificates.**
- **Telperion psd.** M ⪯ M̃ + eI, so "psd(M̃ + eI) NOT PSD" (an exact negative pivot) means the true form is not PSD ✓. Also
  M ⪰ M̃ − eI.
  - Nit: that gives PSD, not PD. This is immaterial.
- **Ball verdict.** `ball_verdict` returns NOT_PD only if the arb pivot ball is entirely < 0 (`bool(last < 0)`), and otherwise
  UNDECIDED. So each NOT_PD is a genuine negative vector in the class, hence a **full-class** upper bound on θ\* ✓.
- **Labels.** The certified L are the IEEE doubles of 0.535 and 0.5493. The "log 3" rows are 2L = 1.0986 < log 3, which is honest and
  stated.
- **No full-class lower bound on θ\*.** Correctly stated (§8).

## 3. Convexity (PASS) and N1

K_L is an intersection of half-planes (one per test vector, affine in (Re c, Im c)), so it is closed and convex, and symmetric
under c → c̄ ✓.

**N1.** §3.1 says "by convexity of K_L and its symmetry, the circle first leaves K_L at θ = π". Convexity does not imply that: a convex
set containing log 2 and −log 2 need not contain the arcs between them. This is a COMPUTED fact (the 65-point grid in
m2_liouville.txt). Likewise, "Θ_L is an interval" is COMPUTED (one sign change), as §1.2 says. Corollary K needs neither.

## 4. KT74 quantified (PASS)

- **Corollary K.** 𝒫 is twist-invariant, so 𝒫(ζ_π) holds. The negative vector at θ = π, L = 0.3634 persists for every larger L,
  because the support nests. So 𝒫 ⇏ POS_L in ζ's frame for L ≥ 0.3634 ✓.
- **Records.** m2_liouville.txt (1e8dc93a) has `[ball] L=0.3594 N=64 theta=pi: PD (min pivot 0.0125)` and
  `L=0.3634 … NOT_PD (−0.0278)`, a full ball.
  - PD at 0.3594 is class-only, and the memo says so.
  - The float threshold is L₀ = 0.361406 at N = 96.
- As the memo notes, this is weaker than the lattice barrier 0.3467 for N and Γ, which ζ_θ also fails. It is the first *quantitative*
  barrier for torus-wide premises.

## 5. Calibration of the ζ pin (PASS with labels)

- **χ₅.** m2_cert_chi5.txt (e3ae9272):
  - L = 0.535, N = 64: PD at π + 0.49, NOT_PD at π + 0.497;
  - L = 0.5493: PD at π + 0.403, NOT_PD at π + 0.409.
  - So the class bracket is certified, and the NOT_PD ends are full-class upper bounds ✓.
- **Character values.** χ₅(2) = χ₋₃(2) = −1 and χ₋₇(2) = +1 are correct.
- **DH / Gdiv / H "whole circle".** COMPUTED (float, N = 96), with no certificate. The table's "—" says so; §0 item 5(b) should say
  "COMPUTED" next to "the whole circle".
- "About 10⁴ times sharper" is fine: the ratios run from 4·10³ at 1.07 to 10⁴ at log 3.

## 6. CX-1 node collapses (PASS)

- **X1b's definitions** (:88–101):
  - Γ is Selberg-type: Re μ ≥ 0, ω = 1, and "(s−1)^m F entire of finite order";
  - R is a(n) ≪ n^ε;
  - S is a single simple pole at 1.
- **{R} and {I, R}.** These keep S. With N, a_n ≥ 0, and Landau puts ν at the pole, ν = 1, so the nodes are in A₁(1) ⇒ Theorem C ⇒ ζ.
  X1b's {R} entry was "(1) CITED-SECOND only, not counted". Raghunathan Thm 5.1 is now CITED-READ (no a_n ≪ n^ε), so (1) counts.
- **{S} and {I, S}.** These keep R and Γ.
  - Soundararajan's axioms hold: Axiom 1 from U and R; Axioms 2–3 from Γ; Axiom 4 (ϑ < ½) from L6, since
    Λ_F(p^k)/log p ≤ k·a(p^k) ≪ p^{kε}, by exp-domination.
  - That gives F = L(s + iA, χ′), and N forces A = 0 and χ′ = 1 ✓.
  - X1b's degree-1 {S} entry, (4), is therefore corrected to (1).
- **S2's D(s) decomposition**, checked: a(n) = cos(2π/5) + i sin(2π/5)χ₅(n) for 5 ∤ n, and cos(2π/5) = (√5 − 1)/4 = 1/(1 + √5) = A ✓.

---

## 7. Not checked

- Raghunathan's proof of 5.1(1) beyond reading it (pp. 12–15), and KP99 Thm 8.1, which he cites for the passage to (5.1).
- Soundararajan at source. The X1a engine, beyond the ball-verdict function.
- X2's float scans, m2_law and the κ values, none of which I ran.
- The m2z_* zero-side files. They exist in X2/out but are not described in the memo; the lead may want to know what they are.
- Proposition Θ_∞, which is a sketch, as labelled.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
