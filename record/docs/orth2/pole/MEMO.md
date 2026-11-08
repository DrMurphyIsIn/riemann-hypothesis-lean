# MEMO — ORTH-2 track "pole" (FULL): ζ's pole as the sign's anchor. Verdict NO (bb CONFIRMED, REVIEW_ORTH2_POLE 680ac511). P1, P2 and P3(H) close by early stop (a); P4 FAILS T-P1 but stays OPEN: is K^{(1/2)}_θ ≥ 0 for some θ ≥ 1?

Revision 2, after bb P-1..P-3 and nits. Pre-edit copy: MEMO_97e3f204.md.

Date 2026-11-05. AI work; reviewed by bb: NO CONFIRMED, REVIEW_ORTH2_POLE 66e66604 (status updated by the lead). Nothing here is progress on RH; conjecture1_proved = False.
Binding: RULES.md; PLAN.md v1.1 (KT-ORTH2 IN FORCE, PLAN 8922611a; items 0–8 + 4′/6′/6″, bb O-2); PREREG_LEAD.md; PREREG_LEAD_AMEND.md (19:05:47).
**PREREG.md md5 2e5fead0, mtime 19:16:36**, sent to the lead at 19:16. First computation: scan.py 19:30:46; C5 scan 19:30:57.
The amendment's file mtime is earlier than my PREREG, but I first read it at about 19:50 (§8 says how each of its points is met).

## 0. Verdicts

| test | sub-class | verdict | decided by |
|---|---|---|---|
| h1 | — | **TRUE, PROVED** for every θ > 0 (Prop 1). | — |
| h2 | — | **TRUE, PROVED**, in a sharpened form: the conservation Theorem S (§4). | — |
| T-P1 | P1: pole dropped | **FAIL at (b).** (a) PASS PROVED; (b) FAIL PROVED (Prop B: the kernel is positive for every Λ ≥ 0 system, BDR-deletion included); (c) PASS: DH has λ_DH(3) < 0, CERTIFIED. | Prop B, Lemma L |
| T-P1 | P2: pole kept as a correction | **FAIL at (b).** The corrected kernel is K_θ itself, which is signed (Thm C). The positive part is P1, which is blind. At log level the finite-rank pole term makes the form Weil's R by definition (early stop (b)). | Thm C, Prop B |
| T-P1 | P3(H): pole removed | **FAIL at (a), PROVED** (Thm C). | Thm C |
| T-P1 | P4: pole relocated to β < 1 | **FAIL.** (b) PASS PROVED: positivity ⇒ ζ ≠ 0 on Re s > β; at β = 1/2 that is RH (Prop P4). (a) NOT established; C5 gave **Outcome B** (below). (a) is not derivable factor-wise (termwise) from λ ≥ 0 and the positivity of the completion (Thm S). It is FALSE for small θ, PROVED (Lemma S, post-PREREG; silent for θ ≥ 1). (c) FAIL: DH's P4 kernel is also positive on the computed window, so DH can fail only through its off-line zero. **NOT closed: stays OPEN** per PREREG's Outcome-B clause. | Prop P4, Thm S, Lemma S, C5 |
| T-P2 | the finite list (§3) | **Every member has a sign-changing coefficient measure, PROVED** (Thm C). First negatives CERTIFIED. **No pole removal in P3(H) (H0–H2) keeps non-negative coefficients.** | Thm C |

**Closure status (bb P-1).**
- P1, P2 and P3(H) CLOSE by early stop (a), each on a registered prediction: P1 by Prop B; P3(H) by Theorem C; P2 by Theorem C + Prop B.
- P4 FAILS T-P1 ((a) not established, (c) fails) but is NOT closed. It stays OPEN, per the PREREG's own Outcome-B clause, as a non-derived RH-sufficient positivity. The open question is: **is K^{(1/2)}_θ ≥ 0 for some θ ≥ 1?**
- Lemma S (post-PREREG) shows P4 is false for small θ. It says nothing for θ ≥ 1.

**bb's reading of P4 (REVIEW_ORTH2_POLE 680ac511), recorded.**
- (b) holds, and it is not an RH restatement: the kernel is not R by definition (not KT1).
- Its hypothesis is an RH-strength POSITED positivity: NIP-1 bin (B)-type, the same family as Suzuki's (ω, ν) criterion. It is a (Derived sign lost) (iii) zero-detector. Item 2 fails.
- Whether RH implies the positivity is unknown. Under RH the exponent is not of Bernstein type.
- (b) holds verbatim for DH, so DH's P4 kernel MUST turn negative somewhere (DH has off-line zeros). Its window positivity on (0, 9) is consistent with the heuristic detection scale x ≈ 2·10². The mechanism separates ζ from DH only through the zeros, never at an axiom.

**Pre-registered deciding computation C5** (θ = 2, β = 1/2): **Outcome B.**
- The float scan of K^{(1/2)}_2 on (0, 4] is positive everywhere: minimum 0.39, at x = 0.01 (COMPUTED).
- Per PREREG, P4(θ=2) stays OPEN as an RH-sufficient positivity that is not derived (no proof is known, and none is factor-wise, Thm S). I make no claim either way.
- My registered guess was Outcome A at about 0.6, so the guess was wrong.

## 1. Notation (PREREG §0)

- s = 1/2 − iz. For a symbol G(s), its kernel is the measure μ on [0, ∞) with ∫ e^{−sx} dμ = G, and K(x) := e^{−x/2} · (density of μ).
- Γ_θ(s) := π^θ exp(−θψ(s/2+1)). Suzuki's symbol is exp(−2θξ′/ξ) = Γ_θ(s) · exp(−2θ/(s−1)) · exp(−2θζ′/ζ).
  - CITED-READ: 1907.07302v2 p. 3 (γ(s), (1.10)–(1.13)) and p. 7 (the display before (3.13)).
- λ_θ(n) are the coefficients of exp(−2θζ′/ζ). They satisfy λ_θ ≥ 0 (EXOTIC #1, one line).

## 2. Lemmas on positive measures (PROVED)

**Prop 1 (h1). For every θ > 0, Γ_θ is the Laplace transform of a positive measure.** Hence the Γ-part kernel g^Γ_θ is ≥ 0.

Proof:
- DLMF 5.7.6 (CITED-READ, dlmf.nist.gov/5.7) gives ψ(w+1) − ψ(1) = Σ_{k≥1} w/(k(k+w)).
- Each factor of exp(−θ(ψ(w+1) − ψ(1))) can be written e^{−θ/k} exp(θ/(k+w)).
- Expanding exp(θ/(k+w)) = Σ_m θ^m (k+w)^{−m}/m!, and using (k+w)^{−m} = ∫ t^{m−1}e^{−kt}e^{−wt}dt/(m−1)! with Tonelli, each factor is E e^{−wX_k}.
  - Here the law of X_k is e^{−θ/k}(δ_0 + √(θ/t) I_1(2√(θt)) e^{−kt} dt), a probability measure.
- Take X_k independent and S = Σ X_k. Then E S = Σ θ/k² < ∞.
- By monotone convergence, E e^{−wS} = Π_k E e^{−wX_k} for Re w ≥ 0.
- With w = s/2 and ψ(1) = −γ: Γ_θ(s) = π^θ e^{θγ} E e^{−sS/2}. ∎

The same proof with ψ((s+1)/2) − ψ(1/2) (shift k → k + 1/2) gives DH's Γ-part ≥ 0. The lead's amendment cites this as a standard fact; the proof above is self-contained.

**Lemma L (Landau's point).** Let μ ≥ 0 have Laplace transform G with abscissa σ_c > −∞. Then G has no analytic continuation to any disc around σ_c.
- Proof: suppose G extends to D(σ_c, r). Put σ₁ = σ_c + r/3; G is analytic on D(σ₁, 2r/3).
- The Taylor coefficients at σ₁ are G^{(k)}(σ₁) = ∫ (−x)^k e^{−σ₁x} dμ.
- For 0 < δ < 2r/3, Tonelli (all terms ≥ 0) gives Σ_k G^{(k)}(σ₁)(−δ)^k/k! = ∫ e^{−(σ₁−δ)x} dμ < ∞.
- With δ = r/2 this converges at σ_c − r/6, contradicting the definition of σ_c. ∎
- Also, trivially, |G(σ+it)| ≤ G(σ) for σ > σ_c.

**Lemma R (ratio).** Let μ ≥ 0 with G convergent on Re s > σ₀. Then G cannot equal exp(−a/(s−σ₀)) H(s) there with a > 0 and H continuous, nonzero at σ₀.
- Proof: |G(σ₀+ε+iε)|/G(σ₀+ε) = e^{a/ε − a/(2ε)} |H(σ₀+ε+iε)|/H(σ₀+ε) → ∞. This contradicts |G(σ+it)| ≤ G(σ). ∎

**Corollary (Landau point = a real pole).** Suppose μ ≥ 0 has symbol exp(−cF′/F)·B, with c > 0, B analytic and zero-free on Re s > σ_B, and σ_c > σ_B.
- G is analytic on Re s > σ_c. Exponentials of poles are essential singularities (Casorati–Weierstrass), so F has no zero and no pole there.
- σ_c is a real singularity (L). It is not a zero of F (R, with a = c·mult), so it is a POLE of F.
- For F = ζ that pole is s = 1, so positivity carries no zero content.
- (This is the statement the lead wants recorded jointly with tensor. tensor was not reachable by message; the lead may consolidate.)

## 3. The theorems

**Theorem W (W-2 for every θ).** For every θ > 0, Suzuki's archimedean kernel g_θ (symbol Γ_θ · exp(−2θ/(s−1))) is NOT a positive measure. The Γ-part alone is positive (Prop 1).
- Proof: the measure of Γ_θ is ≥ 0 and Γ_θ is analytic on Re s > −2 and real there, so by L its abscissa is ≤ −2.
- The measure of exp(−2θ/(s−1)) is e^x(δ_0 − √(2θ/x)J_1(2√(2θx))dx), absolutely convergent on Re s > 1 since |J_1| ≤ 1. (Suzuki (3.12) and the line after it, CITED-READ p. 7.)
- If g_θ ≥ 0 then σ_c ≤ 1. Since s = 1 is an essential singularity, σ_c = 1.
- R (a = 2θ, H = Γ_θ) then gives a contradiction. ∎
- θ = 2 is B1's certificate. C2 certifies θ = 3/2 and θ = 3 (§5).
- The same argument applies to the P4 completion part g^{(β)} (symbol Γ_θ e^{−2θ/(s−1)} e^{2θ/(s−β)}), for every β < 1 and every θ > 0.

**Theorem C (T-P2; the class P3(H) of PREREG §0, fixed before this proof).** Hypotheses on D:
- (H0) the measure exists, with Laplace transform absolutely convergent on Re s > 1;
- (H1) Dζ is holomorphic and zero-free at every real point of (−2, ∞);
- (H2) D′/D is bounded on some line Re s = σ′ ∈ (−2, 0).

Statement: for every such D and every c > 0, neither exp(−c(Dζ)′/(Dζ)) nor Γ_{c/2} · exp(−c(Dζ)′/(Dζ)) is the Laplace transform of a positive measure.

Proof:
- Suppose it were. By L and (H1), and with Γ_θ analytic and zero-free on Re s > −2 and S discrete, σ_c ≤ −2.
- Hence |G(σ′+it)| ≤ G(σ′) < ∞.
- From ξ(s) = ξ(1−s) (Suzuki p. 1, CITED-READ):
  ζ′/ζ(s) = −ζ′/ζ(1−s) + log π − ½ψ(s/2) − ½ψ((1−s)/2).
  - At Re s = σ′, ζ′/ζ(1−s) is bounded, and DLMF 5.11.2 (CITED-READ) gives Re ψ(w) = ln|w| + O(1/|w|).
  - So Re ζ′/ζ(σ′+it) = −log(|t|/2π) + O(1).
- With (H2): |exp(−c(Dζ)′/(Dζ))| ≍ (|t|/2π)^c. With the Γ-part: ≍ |t|^{c−c/2} = |t|^{θ}. Either way the bound fails as |t| → ∞. ∎
- Short proof for D = s − 1: ξ has zeros but no real zeros, so σ_c = −∞, so exp(−2θξ′/ξ) would be entire. Contradiction.
- **Corollary: Suzuki's K_θ is sign-changing for EVERY θ > 1** (as a measure, for every θ > 0). Before this it was certified only at θ = 2.

**The finite T-P2 list** (amendment) and the first negative of each. All four are in P3(H): (H0)–(H2) are checked in PREREG §0 and above.

| # | F | first negative | value | label |
|---|---|---|---|---|
| 1 | (s−1)ζ | log-level measure Λ(n)δ_{log n} − eˣdx (i.e. ψ − x) is signed. Exp-level density on (0, log 2) is −eˣ√(2θ/x)J_1(2√(2θx)), negative on (0, x_1) with x_1 = j_{1,1}²/(8θ). At θ = 2: x_1 ∈ (0.91680, 0.92160) > log 2, so negative on all of (0, log 2), from 0⁺ (→ −2θ). | −3.5935634 at x = 1/10 | CERTIFIED; J_1 > 0 on [0.01, 3.83] by 44 Arb balls (certify_closed2). The first check (certify_closed, uniform balls of width 0.01) returned `false`: inconclusive at that subdivision, not a sign of J_1 ≤ 0. J_1(3.83) > 0 > J_1(3.84). |
| 2 | η = (1 − 2^{1−s})ζ | a(2) = −2θ log 2 (a(1) = 1) | −2.7725887 at θ = 2. Γ-completed η kernel K_η(1) ∈ [−6.57158, −6.57022] | CERTIFIED |
| 3 | (1 − 3^{1−s})ζ | a(2) = 2θ log 2 > 0; a(3) = 2θ(log 3 − 3 log 3) = −4θ log 3 | first negative at n = 3 | PROVED (exact) |
| 4 | P4 bare, F = (s−1)ζ/(s−β), β = 1/2 | density 2θ(β − 1)x + O(x²) | −0.2152401 at x = 1/10, θ = 2 (leading term −0.2) | CERTIFIED |

Which choice keeps non-negative coefficients: NONE in P3(H). Only the un-removed pole (P1, the control) does.

**Prop B (P1 is blind).**
- (a) For every θ > 0, K^{P1}_θ = Σ λ_θ(n) n^{−1/2} g^Γ_θ(x − log n) ≥ 0, by Prop 1 and λ ≥ 0.
- The proof uses only Λ_P ≥ 0. So K^{P1} ≥ 0 holds for every generalised-prime system with Λ_P ≥ 0 and Σ Λ_P n^{−σ} < ∞ (σ > 1).
- In particular it holds for **BDR-deletion** (KT37):
  - ζ_{P′} = ζ · Π_{p∈S}(1 − p^{−s}), Λ ≥ 0;
  - a real zero at s = α ∈ (1/2, 4/5), under QRH(1 − α/2) and BDR's a.s. statements (CITED-RECORD wall5/D1/frontier.md:461–500).
- So P1-positivity is IMPLIED by the P* clause "Λ ≥ 0" (CORE core paragraph). It holds on an RH-false Euler product, and its Landau point is the pole at 1 (Corollary).
- Hence any zero statement derivable from it, with any further hypotheses, is derivable from Λ ≥ 0 with the same further hypotheses. The sign contributes nothing beyond P*, so **(b) FAILS**.
- This is exactly "Perron sees only the leading real singularity", made precise by Lemma L.

**Prop P4 ((b) PROVED).** Let K^{(β)}_θ be the kernel of exp(−2θξ′/ξ + 2θ/(s−β)), i.e. F_β = ξ/(s−β), with β < 1 and θ > 0. If K^{(β)}_θ ≥ 0, then ζ(s) ≠ 0 for Re s > β.
- Proof: G is holomorphic off {ρ} ∪ {β}, and its only real singularity is β (ξ(σ) > 0 on ℝ).
- σ_c < β is impossible (β is an essential singularity, with H(β) = exp(−2θξ′/ξ(β)) ≠ 0). So by L, σ_c = β.
- G is analytic on Re s > β, so there is no ρ there. ∎
- For β < 1/2 this is impossible: zeros come in pairs ρ, 1 − ρ̄, and ξ has zeros (entire of order 1, not of the form e^{as+b}). So K^{(β)}_θ is signed for every β < 1/2.

**Lemma S (small θ; PROVED; found after PREREG, so it closes nothing by 6″, but it is a theorem).** For every β < 1 there is θ₀ > 0 such that K^{(β)}_θ is NOT ≥ 0 for 0 < θ < θ₀.

Proof:
- (log G)′ = −L[ν] with ν = 2θ·y·m(dy), where m = [1/(e^{2y}−1) + e^{βy} − e^{y}]dy + Σ Λ(n) δ_{log n}.
  - This uses ψ′(w+1) = ∫ t e^{−wt}/(e^t − 1) dt, from DLMF 5.7.6, and 1/(s−b)² = L[y e^{by}].
- Hence xμ_θ = ν * μ_θ.
- Take I compact, avoiding {log n}, with m < 0 on I.
  - For β = 1/2, I = [0.6, 0.69] works: m < 0 there, CERTIFIED by 90 Arb balls; m(0.69) = −0.24558.
  - For β < β* = log(5/3)/log 2 = 0.736966, I sits just below log 2. For larger β < 1 it sits just below log q′ for a large prime power q′, since q′ − q′^β → ∞.
- Fix σ > 1. Multiplying xμ_θ = ν * μ_θ by e^{−σx} gives e^{−σx}(ν * μ_θ) = (e^{−σy}ν) * (e^{−σz}μ_θ). (Weighting corrected per bb P-3; revision 1 compared an unweighted integral with weighted measures.)
- If μ_θ ≥ 0 then 0 ≤ ∫_I x e^{−σx} dμ_θ(x) = 2θ ∫ φ_σ(z) e^{−σz} dμ_θ(z), with φ_σ(z) := ∫_{(I−z)∩(0,∞)} y e^{−σy} m(dy).
  - φ_σ is bounded: |φ_σ| ≤ ∫_{(0, max I]} y e^{−σy} |m|(dy) < ∞, because y/(e^{2y}−1) is bounded near 0.
  - φ_σ is continuous at z = 0: for small z, I − z still avoids every log n.
  - φ_σ(0) = ∫_I y e^{−σy} m(y) dy < 0, since m < 0 on I.
- Divide by 2θ·G_θ(σ). The right side becomes ∫ φ_σ dP_θ, with P_θ := e^{−σz}μ_θ/G_θ(σ) a probability measure on [0, ∞).
- P_θ → δ_0 as θ → 0: for s > 0 and ε > 0, P_θ(z > ε) ≤ (1 − G_θ(σ+s)/G_θ(σ))/(1 − e^{−sε}), and G_θ = G_1^θ with G_1 > 0 on (1, ∞), so the ratio → 1.
- Hence ∫ φ_σ dP_θ → φ_σ(0) < 0, while the left side is ≥ 0. Contradiction for small θ. ∎
- Equivalent reading: positivity for ALL θ would require m ≥ 0, i.e. a positive log-measure. That is false, because of the density e^{βy} − e^{y} ("ψ(x) − x").

**Theorem S (conservation of sign: h2, sharpened).** In class P, write the symbol as A · B.
- A = exp(−c(log Dζ)′) is the Dirichlet side.
- B = Γ_θ · Π_j exp(a_j/(s − b_j)) is the completion side.

Suppose the total symbol is analytic at s = 1, the only way its Landau point can lie below 1, i.e. carry zero content. Then at least one of A, B is signed, namely the side that carries or cancels the pole:
- If the pole stays in A (D analytic and nonzero at 1): A ≥ 0, but B must contain exp(−2θ/(s−1)) · (analytic, nonzero). So B is signed (Theorem W / Lemma R).
- If D removes the pole (H1): A is signed (Theorem C), and B can be ≥ 0. Any B with all a_j > 0 is ≥ 0, by Prop 1 and the Bessel-I measure of exp(a/(s−b)), a > 0.

So a positive total kernel with zero content can only come from cancellation between a positive and a signed factor, never factor-wise (termwise) from λ ≥ 0. Theorem S does NOT show that no argument from prime data could prove positivity (bb P-2).

DH has the same signature: A_DH is signed (λ_DH(3) = −4κ log 3 < 0, CERTIFIED) and B_DH ≥ 0 (Prop 1, shifted). So the sign-loss location cannot separate ζ (with its pole removed) from DH at any named step.

## 4. P2 detail

- K_θ = K^{P1}_θ + ΔK with ΔK = Σ λ_θ(n) n^{−1/2}(g_θ − g^Γ_θ)(x − log n), and g_θ − g^Γ_θ = −g^Γ_θ * [eˣ√(2θ/x)J_1(2√(2θx))] (up to e^{−x/2} normalisations).
- Load-bearing (PROVED): whatever the rank of ΔK[t], the sum is K_θ, which is signed (Thm C). The positive part K^{P1} is blind (Prop B).
- Not load-bearing (FROM MEMORY): a finite-rank Hankel operator on [−t, t] has an exponential-polynomial kernel. eˣ · (an entire function of order 1/2 that is not a polynomial) is not one, so ΔK is not finite rank.
- At log level the pole is a rank-one term of the explicit formula, and "positive kernel minus pole term" there is Weil's R by definition: early stop (b), KT1.
- Suzuki's det(1 ± K[t]) route is state-type, on record in NIP-1 bin (A) (KT80).

## 5. Certificates and computations

All CERTIFIED values are Arb balls (python-flint 0.9.0, prec 80/100, c = 3/2), through b1's bb-verified pipeline generalised in certify.py. Tail bound: (1/π)π^θ 2^θ E_U M e^{cx} U^{1−θ}/(θ − 1), with M = Π_{a_j>0} exp(a_j(c − b_j)/U²).

| id | object | x | enclosure | sign |
|---|---|---|---|---|
| C1 | g^Γ, θ = 3/2 | 1/2, 1, 2 | [5.8013, 5.8752]; [3.6532, 3.7751]; [0.8093, 1.1406] | + |
| C1 | g^Γ, θ = 2 | 1/2, 1, 2 | [9.19582, 9.19623]; [8.33936, 8.34004]; [3.18435, 3.18621] | + |
| C1 | g^Γ, θ = 3 | 1/2, 1, 2 | 14.494959…, 26.555954…, 21.041591… (radius < 1e−6) | + |
| C2 | g_θ, θ = 3/2 | 28/25 | [−4.67821, −4.54079] | − |
| C2 | g_θ, θ = 3 | 59/50 | [−9.547765, −9.547763] | − |
| — | g_3 (wrong pick, see note) | 2 | g_3(2) ∈ [10.50623, 10.50624] | + |
| C4 | Γ-completed η kernel, θ = 2 | 1 | [−6.571577, −6.570223] | − |
| C5 | K^{(1/2)}_2 (illustration, not a decision) | 1, 7/10 | [15.57931, 15.58067]; [7.01492, 7.01593] | + |
| R | g^{(1/2)}, θ = 2 | 2 | [−24.92807, −24.92621] | − |
| C6 | \|exp(−4((s−1)ζ)′/((s−1)ζ))\| / (t/2π)⁴ at s = −1 + it | t = 10, 100, 1000 | 0.713, 0.590, 1.013 | growth matches Thm C's \|t\|^c |
| zoo | DH: κ = 0.284079…, λ_DH(2) = 0.787634, λ_DH(3) = −1.248371 (θ = 2) | — | — | λ(3) < 0 |
| zoo | EP5 (m² + 5n²), exact rational log-coefficients | — | first negative c(36) = −2 | — |
| zoo | EP5 λ, n ≤ 2000 | — | λ ≥ 0 for every θ ∈ {1/2, 1, 3/2, 2}; first negative at θ = 1/10 (n = 36, −0.81106) and θ = 1/4 (n = 1764, −5.512) | see §6 |

Note on g_3: the first C2 job used x = 2 without checking the scan. The scan-negative set for θ = 3 is (0.62, 1.70) ∪ (3.36, 4]. I re-picked x = 59/50 and recorded the positive result at x = 2 as found.

Validation: the float scanner (scan.py, parabolic contour) reproduces b1/bb's balls to 6 digits. For example g_2(3/5) = −1.416699 ∈ [−1.416928, −1.416470], and g^Γ_2(1) = 8.339699.

COMPUTED scans (non-deciding except C5):
- **C5**: K^{(1/2)}_2 > 0 on (0, 4], minimum 0.389 at 0.01.
- Extended: K^{(1/2)}_θ > 0 on (0, 9) for θ = 1, 2, 3 (n ≤ 8103), and for θ = 2, β = 3/4. Over x ≥ 2 the ratio K / max(1, |Suzuki K_θ|) is ≥ 1.58, 18.8, 96.5 for θ = 1, 2, 3.
- Over the same window Suzuki's K_θ is negative at 82 of 200 grid points (θ = 2).
- θ-dependence at β = 1/2: negative for θ ∈ {0.1, 0.25, 0.5} (from x ≈ 0.62–1.03), positive for θ ≥ 1, as Lemma S predicts.
- **DH's P4 kernel** (record definition, calzoo.py:10–11): positive on (0, 9) for θ = 1, 2, 3, even though λ_DH(3) < 0.

Cost: about 0.15 CPU-h of the 8 CPU-h budget (Arb run 115 s wall × 4 workers; scans a few CPU-min). Peak disk use under 10 MB; free disk 41 GB.

Files (md5, first 8): PREREG.md 2e5fead0; scan.py 8f1a673f; scan_ext.py 3fa36f4c; scan_dh.py dc9cc621; certify.py af56f538; certify_c2b.py 94210751; certify_closed.py f35edcd5; certify_closed2.py 9403b0c6; certify_out.json 1b34107d; certify_c2b_out.json b0ad6a12; certify_closed_out.json 79855800; certify_closed2_out.json 4bc64f50; certify_run.log ede593d1; scan_ext.log 55c96726; scan_dh9.log 0187e671; scan_C5.npy 90750342.

## 6. Calibration (closure rule (i)–(v) + bb O-2)

| object | P1 (positive, blind) | P4 (positivity ⇒ QRH(β)) |
|---|---|---|
| DH | Fails at λ ≥ 0 (no Euler product), named, n = 3, CERTIFIED. Moot: P1 implies nothing. | Window (0, 9) positive (COMPUTED). By Prop P4 it must turn negative somewhere, but only through its off-line zero (record: β₀ − 1/2 ≈ 0.31 at γ ≈ 85.7). The named Euler-product step does not fail on any computed window. **(i) FAILS.** |
| EP5 | λ ≥ 0 for n ≤ 2000 at θ ≥ 1/2 (CERTIFIED). At θ = 2, P1 does not see EP5's missing Euler product on that range. It fails at λ only at small θ. | Fails only through its off-line zeros (Prop P4 argument). |
| BDR-deletion (O-2) | Positive (Prop B) on an RH-false Euler product: the sharpest witness of (b)'s failure. | Its real zero α > 1/2 gives the factor exp(−2θ/(s−α)), so the kernel is signed by Lemma R. It fails through the zero, not at an axiom. |
| W (Weng, positive control) | Undefined (no Dirichlet series; F6). | Not computed. Prop P4 gives no failure, since W is RH-true. |
| W_T | Undefined (F6). | W_0.5 has the off-line pair 0.1473 + 9.9905i and 0.8527 + 9.9905i (the FE s ↔ 1 − s pairs them). Wherever the kernel is defined, it fails through the zero, not at DOM. **(iv) FAILS.** |
| G | Not run (definition not loaded this session). | Not run. |
| ζ_K | Λ_K ≥ 0, so positive, and trivially consistent with the verified zeros. | Not run. |
| (v) | No Weng lift used. | — |

HEURISTIC, not load-bearing: an off-line zero ρ₀ enters K^{(1/2)} with relative size about e^{(β₀−1/2)x − 2√(2θx)} γ₀^{−θ}. Detection therefore needs x ≳ θ log γ₀/(β₀ − 1/2), i.e. primes up to e^x. For DH at θ = 2 that is x ≈ 2·10². For region B (Reach) it is far beyond any window. This is a zero-detector at an index scale, CORE (Derived sign lost) (iii)'s type.

## 7. Scoring against KT-ORTH2 (P1 and P4, the two candidates with a positive kernel)

- **0. Statement.** ✓ for both (§1–§3).
- **1. Labels.** ✓. CITED-READ: Suzuki 1907.07302v2 pp. 1–10; DLMF 5.7.6 and 5.11.2. CITED-RECORD: KT37 / frontier.md, calzoo.py, CORE. One FROM MEMORY item, not load-bearing (§4).
- **2. K1.** P1 ✓ (the positivity is a theorem). P4 ✗ (bb: an RH-strength POSITED positivity, NIP-1 bin (B)-type, the same family as Suzuki's (ω, ν) criterion): its positivity is not a theorem, cannot be derived factor-wise from λ ≥ 0 (Thm S), and is false at small θ (Lemma S).
- **3. ζ content.** ✗ for both: these are measure-positivities of kernels, not Weil's form R. P1 carries no zero content (Corollary). P4's content is only through Landau.
- **4. Orthogonality.**
  - N1: outside it. Entrywise positivity means φ(f) ≥ 0 for f ≥ 0, not φ(f * f̃) ≥ 0 on a window. Suzuki's det-route, which is state-type, is not used.
  - Mirror: not applicable (no arithmetic surface or Green's function).
  - Lemma H/H′: not applicable (no Hecke composition).
  - Lemma W: not applicable to P1/P4. P2's finite-rank pole term is R by definition (KT1).
  - (Precision): applies to P4. Positivity on [0, X] implies nothing, Landau needs every x, and there is no inductive step.
  - (Reach): applies (exchange rate in §6).
  - (Phase), AH: not applicable (no phases, no statistics).
  - KT73: the same gap as its (iii) clause.
- **4′. (Derived sign lost).**
  - (i): out of scope. No prime-indexed Lorentzian form is used. P1's Λ-blindness (Prop B) is the measure analogue.
  - (ii): **PROVED unavoidable in class P.**
    - The archimedean factor never destroys the sign (Prop 1, every θ).
    - The pole factor always does (Thm W, Lemma R, every θ and every relocation β < 1).
    - Removing the pole moves the loss into the coefficients (Thm C).
    - Every factorization with zero content has one signed factor (Thm S).
  - So no member of P avoids (ii) with zero content. P1 avoids it only by dropping the pole, and is blind. P4 would avoid it only by a cancellation that no factor-wise argument supplies.
- **5. Calibration.** FAIL (§6: (i) fails on DH for P4; P1 is undefined on W and W_T).
- **6. PREREG.** md5 2e5fead0 at 19:16:36, before the first computation (19:30:46). Outcome reported as registered: C5 = Outcome B. My registered guess (A, about 0.6) was wrong.
- **6′. Failable by success.**
  - (a) T-P1 is the lead's test; a successful source would pass all three clauses.
  - (b) Named controls: P1 fails T-P1 at (b); the (ω, ν)-family passes (b) and fails (a); P3 fails (a). For T-P2 the un-removed pole is the control: λ ≥ 0, which fails the "sign-changing" claim.
- **6″.** mtime and md5 as above. Lemma S, Theorem W and Theorem S were found after PREREG. They are theorems, but as class closures only Theorem C (P3(H), registered) and Prop B / Prop P4 (registered predictions) count.
- **7. No collapse.** P1, P3 and P4 are not R. P2's log-level version collapses (KT1).
- **8. bb.** Pending; nothing leaves the team.

**Gate: NO** (bb CONFIRMED, REVIEW_ORTH2_POLE 680ac511). P1, P2 and P3(H) close by early stop (a). P4 fails T-P1 and stays OPEN: is K^{(1/2)}_θ ≥ 0 for some θ ≥ 1? It is an RH-strength posited positivity (NIP-1 bin (B)-type, an (iii) zero-detector), so item 2 fails.

## 8. Points of the lead amendment (PREREG_LEAD_AMEND.md, first read at about 19:50)

- h1: proved (Prop 1).
- BDR-deletion: in PREREG §3, used in Prop B and §6.
- Finite T-P2 list: the four named choices in §3. Theorem C covers all of P3(H) as registered.
- (s−1)ζ measure test: done (row 1 of the §3 table).
- 6′(b) control: named in PREREG §2.
- md5 sent before the first deciding run.
- Joint Landau record: Corollary of §2 (tensor unreachable by message).

## 9. What stays OPEN

1. **Is K^{(1/2)}_θ ≥ 0 for all x, for some θ ≥ 1?** By Prop P4 that would give RH.
   - It is not derivable factor-wise (Thm S) and fails at small θ (Lemma S, post-PREREG, closes nothing by 6″; says nothing for θ ≥ 1). Windows up to x = 9 are positive for both ζ and DH (COMPUTED).
   - Whether RH implies it is unknown to me.
   - In any case it cannot be a derived sign source: on DH it is just as window-positive, and it fails only through the zero.
2. The P2 finite-rank claim (FROM MEMORY, not load-bearing).
3. EP5: λ ≥ 0 at θ ≥ 1/2 beyond n = 2000; G not run.
4. g_θ < 0 before log 2 is certified only at θ = 2 (B1). Theorem W gives "somewhere" for every θ.
5. bb's check of Lemma L/R, Theorems W, C, S, Prop B, Prop P4, Lemma S.

Proposed record entries: CORE_DELTA_PROPOSAL.md (this directory).
