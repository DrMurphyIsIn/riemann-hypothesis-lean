# QC-1 / Q4: the density coincidence and the Davenport–Heilbronn product step

2026-10-17. Track Q4 of QC-1 (lead: session e4). One agent, same session. All AI work. **Revision 2** after bb's review
(`[auditor's tree]/review_qc1/REVIEW_Q4.md`, md5 6b0a43e7; AI review, NOT an operator read-back); pre-edit copy
`out/density_product_pre_rev2.md` (md5 0895bc45). Changes are listed in the last section. Scored against KT-QC1 v2
(`qc1/PLAN.md` Addendum 1, :128–222).
**conjecture1_proved = False. Nothing here is progress on RH.**

Labels: PROVED (argument given here, elementary); COMPUTED (`q4_checks.py` → `out/q4_checks.txt`, float, not rigorous);
CITED-READ (read today in the file named); CITED-SECOND; FROM MEMORY; CONJECTURED.

Read for this memo: `qc1/PLAN.md` (now 222 lines, md5 28c7bbf1, including Addendum 1 = KT-QC1 v2), `CORE.md`
(v2026-10-15.11), `ff1/gates/gate0.md`, `wall6/Q1/dictionary.md` (all 712 lines), Kurasov–Sarnak arXiv 2004.05678
§§1–3 (`wall6/Q1/refs/2004.05678.txt`, CITED-READ below by equation number), `ly1/gates/gate0.md`,
`ly1/A/map.md` (:8–12, :205–232), `ly1/B/torus.md` (the lines cited), `wall5/D2/archimedean.md` :360–400,
`wall2/H/README.md` §1 (the DH and EP5 definitions), `wall3/B/beurling3.md` :227 (TW's ρ0), `qc1/Q3/theory.md`
:6–7, :26, :45 only (Lemma 1 cross-reference), and bb's REVIEW_Q4.md in full.

---

## 0. The short version

1. **Zero count of a Kurasov–Sarnak model (PROVED, Prop 1).** For a self-dual stable pair (P = Q) on T^n with frequencies
   ξ_p = log p and functional-equation exponent ℓ, the on-line zero count is
   N_P(T) = (ξ·ℓ) T/2π + S_P(T) + c_0, with |S_P(T)| < M (M = number of monomials of P) and c_0 a constant. For a general
   pair the fluctuation term is (S_F + S_G)/2; with no FE only |N − λ_max T/2π| < M + O(1) is proved (rev 2, B1).
   Here ξ·ℓ = log n_top, where n_top = ∏ p^{ℓ_p} is the integer attached to the top monomial. There is no T log T
   term and no −T/2π term: the model's "θ-function" is linear, θ_P(T) = (ξ·ℓ)T/2.
2. **The functional equation forces a box, not the simplex (PROVED, Prop 2).** KS's FE (3) requires supp P ⊆ [0, ℓ] with
   both corners present, i.e. every supported integer n divides n_top ≤ x. The design's polytope P_{x,y} (all y-smooth
   n ≤ x) admits NO KS pair for x ≥ 3, y ≥ 3 (3·2^{⌊log_2 x⌋} must divide n_top ≤ x, but exceeds x). So "a Lee–Yang
   polynomial with Newton polytope P_{x,y}" can at most be one-sidedly D-stable (zero-free in Re s > 0, the Euler-product
   half-plane); nothing then puts its zeros on a line, and KS Theorem 1 does not apply. The toric Riemann–Roch polytope
   (simplex, Ψ(x, y) lattice points) and the Lee–Yang/FE polytope (box, τ(n_top) lattice points) are different polytopes.
3. **The density coincidence, made precise (PROVED + COMPUTED, §3).** The lead's heuristic is right in form on the box
   D(n_top) (read on P_{x,y}'s multidegree it is off by a factor about π(y): v2's D2, Q3's C3) and off by 2π and by the
   Stirling term: the model's density log n_top/2π equals ζ's local density (1/2π) log(T/2π) iff
   n_top = T/2π, while the integrated count (T/2π) log(T/2πe) is matched iff n_top = T/(2πe). The two differ by the
   surplus T/2π zeros, which is the "−1" of Stirling, i.e. the Γ-factor. No fixed scale matches both; a scale-dependent
   family x(T) ≍ T/2π is forced, with y(T) free (n_top must merely be y-smooth; y = c log x is admissible).
4. **Lower terms and S(T) (§3.3–3.4).** The −T/2π and 7/8 are archimedean (Stirling); a finite-frequency object cannot
   carry them, because it has no positive-degree Γ-FE (WALL-5 D2 Cor. N5-M.1, CITED-READ, and Theorem A, CORE.md :55).
   In the family they are matched only by hand, through the choice of x(T). The S(T)-scale is OUT OF REACH inside the
   KS-pair family (rev 2, B3): S_P(T) = (1/π) Im log P(z(T)) has the form of Selberg's Dirichlet-polynomial
   approximation to S(T), but a box model at height T contains only the primes dividing n_top ≈ T/2π, and
   Σ_{p | n_top} 1/p ≤ log log log T + O(1) (PROVED, Lemma 3), against Selberg's variance (1/2π²) log log T for S(T)
   (FROM MEMORY). This is v2's QL4 risk, realised for every KS-pair model; y = c log x only lowers the prime content.
   Also |S_P| < M at fixed scale while S(T) is unbounded, and the T/2π mismatch dominates by a factor T/log T.
5. **What the family does to the quasicrystal property (§3.5, PROVED given KS and dictionary §1.3).** Each KS-pair (box)
   scale is a positive Fourier quasicrystal (KS Thm 1). The family's spectral atom at 0 has mass log n_top(x) → ∞; the
   limit of the measures, if it is μ_ζ at all, is not crystalline, not FQ, not u.d. (dictionary §1.3 :185–203). The
   divergent atom at frequency 0 is the degree-0 shadow of the archimedean density log(t/2π). So the quasicrystal
   property is a property of each scale and is lost in exactly the limit where ζ lives. Items 3–5 add nothing to
   WALL-6's verdict; they sharpen it.
6. **The product step (§4, PROVED, witnesses COMPUTED).** The first step of any Lee–Yang argument on the model that uses
   "product" is **LY1: the Bohr lift factors, Φ(z) = ∏_p f_p(z_p)**, which holds iff a(n) is multiplicative (this is
   KT-QC1 v2's product property, PLAN :149–151).
   - DH: false. Witness a(2)a(3) = −κ² = −0.0807… ≠ a(6) = 1. DH's lift is c∏(1 − χ(p)z_p)^{−1} + c̄∏(1 − χ̄(p)z_p)^{−1},
     c = (1 − iκ)/2, χ the odd character mod 5 with χ(2) = i. The next product step, **LY3 (products of D-stable factors
     are D-stable)**, does not apply to a sum, and its conclusion fails there: at y = 3 the numerator
     N_3 = 1 + κz_2 − κz_3 + z_2z_3 vanishes at (w, −w), w = κ − √(1+κ²) = −0.7555 ∈ D, while each summand is zero-free
     on D².
   - QC-e pair: L(s, χ) and L(s, χ̄) with DH's own χ (odd, χ(2) = i): LY1 true (χ completely multiplicative), LY2 and LY3
     true, local roots on |z| = 1, and (lift of 1/L(χ), lift of 1/L(χ̄)) is a KS pair. Same for the real even (·/5) as a
     second control. On the torus they behave exactly as ζ (QC-e, letter met).
   - EP5: LY1 false. Witness ã(2)ã(3) = 0 ≠ ã(6) = 2 (ã = a/2 = r_Q/2 for m² + 5n²; bb COMPUTED a(1, 2, 3, 6) = 2, 0, 0, 4
     from the harness).
   - G = ζ·Z_fake(3^{−s}): LY1 TRUE (G is an Euler product). G fails at **LY2 (each local factor is pole-free in the
     open disc)** with witness z_3 = 1/3: that is the pole row Re s = 1 and a(3^k) ≍ 3^k, i.e. the single-pole and
     Ramanujan axioms together, as the calibration rule demands.
   - EPQ2: a(1) = 0, so the normalised lift is undefined (counts only together with G, which is run). TW: multiplicative
     (LY1 true), local factors pole-free in D (LY2 true), local roots at |z| = p^{0.15} ≠ 1 and no FE: undefined at LY5,
     which counts for an FE-less fake. Hybrid control (ζ's archimedean coordinate, the fake's coefficients): LY1–LY3 never
     look at the archimedean coordinate, so the output equals the fake's own; this is v2's non-vacuity complaint in one
     line (§4.3).
7. **Is the product step where Lee–Yang comes from? No (§4.4, PROVED).** For a product model the stable-pair property
   is factor-wise and trivial, and its zeros are the union of the lattices 2πk/log p: a generalized Dirac comb, the
   poles of the Euler factors on Re s = 0. Rescaled to the critical line, the Euler factor 1 − p^{−1/2}z is D-stable but
   has no KS partner (the FE (3) would need |η| = p^{1/2} ≠ 1): the Euler product is Lee–Yang only on the line Re s = 0,
   where it has no content about Re s = 1/2. The zeros of a primes-only truncation Σ_{n≤x, y-smooth} n^{−s} come from the
   cancellation between the product and its truncation tail, i.e. from the step that DESTROYS the product structure. The
   product step separates DH from L(χ) and carries no RH content; the Lee–Yang property, if a truncation had it, would
   come from irreducible (non-product) structure, exactly as KS's lasso example (Theorem 2(ii): dim_Q Λ = ∞ needs P not a
   product).

**Consequence for KT-QC1 v2 (my part; rev 2, B4).** Q4 is an analysis track and proposes no mechanism to PASS.
- QC-d: the letter is met (named step LY1 = v2's product property; witnesses for DH and EP5; G fails at LY2 = single
  pole + Ramanujan; EPQ2 undefined; TW undefined at the FE step; QC-e pair with DH's χ). The non-vacuity and same-regime
  clauses are NOT met, and §4.3–4.4 say why: LY1–LY3 carry only the Euler-product half-plane (Re s > 1; Re s > 0 in KS
  normalisation), no later step uses them to put zeros on the line, and the hybrid control returns the fake's own output.
- QC-b: refuted for v2 reading (i) (multivariate Lee–Yang / KS pair) on the simplex P_{x,y}, by Prop 2. Reading (ii)
  (real-rootedness on the whole line, equivalently slice-torus zero-freeness, ACV Cor. 3.3) and reading (iii) are NOT
  addressed here; bb's QL2 bears on (ii) but is unrefereed and is not cited as proved.
- QC-c: no fixed scale matches (§3.2); the family x(T) ≍ T/2π is fitted, which v2's QC-a counts as in-sample; the S(T)
  scale is out of reach for KS-pair models (Lemma 3). The box product models of §4.4 item 1 are KS pairs built from
  primes only, so they pass QC-a and QC-b(i) on paper; what they fail is QC-c (zeros in arithmetic progressions; a fixed
  scale cannot match) and QC-0.
- Stop rule (v2 QK9, clause 2: no candidate passes QC-0, QC-a, QC-b and QC-c on paper): this memo's evidence bears on it
  as just stated; it does not by itself fire the clause, and the firing is left to the gate.

---

## 1. Setting and normalisation

### 1.1 Kurasov–Sarnak (CITED-READ, 2004.05678 §2)

- P, Q polynomials on C^n with P(0) = Q(0) = 1, both D-stable (no zero with every |z_j| < 1), with the FE
  Q(z) = η z^ℓ P^ι(z), P^ι(z) = P(1/z), ℓ ∈ N^n, |η| = 1 forced by comparing coefficients (eq. (3)). Complex coefficients
  are allowed.
- b_j > 1, ξ_j = log b_j; F(s) = P(b^{−s}), G(s) = Q(b^{−s}); F(−s) = η^{−1} e^{(ξ·ℓ)s} G(s) (eqs (14)–(15)).
- Stability of P puts the zeros of F in Re s ≤ 0; stability of Q puts them in Re s ≥ 0; so all zeros of F lie on
  Re s = 0 (p. 4, after (15)).
- Summation formula (27)/(29): for μ_P = Σ_{F(iγ)=0} δ_γ,
  μ̂_P = (ξ·ℓ) δ_0 − Σ_k (ξ·k) c_P(k) δ_{ξ·k} − Σ_k (ξ·k) c_Q(k) δ_{−ξ·k},
  with c_P(k) the Taylor coefficients of log P. Theorem 1: μ_P is a positive crystalline measure, a Fourier quasicrystal,
  almost periodic. Theorem 3 (stated, proof in their [14]): Λ = (finite union of arithmetic progressions) ⊔ N with N
  infinite-dimensional over Q if non-empty; dim_Q S = dim_Q{ξ_j}.

### 1.2 The Bohr lift and the critical line (PROVED, bookkeeping)

For a Dirichlet series Σ a(n) n^{−s} with support in the y-smooth integers, the Bohr lift is the formal series
Φ(z) = Σ a(n) z^{k(n)}, k(n) the exponent vector, z_p ↔ p^{−s}. To make KS's line Re s = 0 the critical line, put
P̃(z) := Φ(p^{−1/2} z_p) = Σ a(n) n^{−1/2} z^{k(n)}, so that P̃(p^{−it}) = Σ a(n) n^{−1/2−it}. In this normalisation:
|z_p| < 1 for all p ⇔ Re s > 1/2 (the polydisc is the right half of the strip); the Kronecker line t ↦ (p^{−it})_p lies
on the unit torus. All statements below are about P̃ unless the KS normalisation (line Re s = 0, |z_p| = p^{−σ}) is
named. ζ's unrescaled lift ∏(1 − z_p)^{−1} has |z_p| < 1 ⇔ Re s > 0 in the KS normalisation; this shift of 1/2 is the
whole content of §4.4.

---

## 2. The zero count of a model

### 2.1 Proposition 1 (PROVED, elementary; the exponential-polynomial count attributed to Pólya/Langer FROM MEMORY)

Let F(s) = Σ_{m=0}^{M−1} a_m e^{−λ_m s} with 0 = λ_0 < λ_1 < … < λ_{M−1} =: λ_max, a_0 = 1, a_{M−1} ≠ 0, real a_m
(complex a_m: drop "real" and the c_0 statement weakens to |c_0| ≤ M). Let N_F(T) be the number of zeros with
0 < Im s ≤ T in the whole plane, counted with multiplicity. Then

> (a) In general, |N_F(T) − (λ_max/2π) T| < M + O(1).
> (b) If (P, Q) is a KS stable pair, F = P(b^{−s}), G = Q(b^{−s}), all zeros lie on Re s = 0, λ_max = ξ·ℓ, and
> N_F(T) = (ξ·ℓ/2π) T + (S_F(T) + S_G(T))/2 + c_0 + o(1), where S_F(T) := (1/π) arg F(iT), the argument continued along
> the horizontal line from σ = +∞ (where arg = 0), likewise S_G, |S_F|, |S_G| < M, and c_0 is a constant depending only
> on F.
> (c) In the self-dual case P = Q this is N_F(T) = (ξ·ℓ/2π) T + S_F(T) + c_0 + o(1).

(Rev 2, B1: the first version boxed (c) for every pair; the proof gives (c) only for P = Q, (b) for a general pair, and
(a) without an FE. §0 item 1 and §3 use only the main term and the bound, so nothing downstream changes.)

*Proof.* (i) The zeros lie in a vertical strip: for σ ≥ σ_2, |F − 1| ≤ Σ_{m≥1}|a_m|e^{−λ_m σ} < 1; for σ ≤ −σ_1,
|F − a_{M−1}e^{−λ_max s}| < |a_{M−1}|e^{−λ_max σ}. (ii) Argument principle on R = [−σ_1, σ_2] × [0, T], counter-clockwise:
right side Δarg → 0; left side F = a_{M−1}e^{−λ_max s}(1 + O(e^{−δσ_1})), so arg = const − λ_max t + o(1), and going down
from T to 0 gives Δ = λ_max T + o(1); bottom side (t = 0): F is real there, so Δ ∈ πZ, bounded by π·(number of sign changes
of the real exponential sum F(σ) on the segment) ≤ π(M − 1): this is c_0·2π; top side (t = T, σ from σ_2 to −σ_1):
Δ_top = arg F(−σ_1 + iT) − arg F(σ_2 + iT), continuous in σ. (iii) The bound on the top. Re F(σ + iT) =
Σ a_m cos(λ_m T) e^{−λ_m σ} is a real exponential sum in σ with M terms and distinct exponents; by the exponential form of
Descartes' rule (a real exponential sum with M terms has at most M − 1 real zeros; PROVED by induction: divide by
e^{−λ_0σ}, differentiate, Rolle) it has at most M − 1 zeros on any σ-interval. Between consecutive zeros of Re F the
value F stays in an open half-plane, so arg varies by less than π. Hence |arg F(σ + iT) − arg F(σ_2 + iT)| < Mπ for every
σ ≥ 0, in particular |S_F(T)| < M. (iv) Without the FE one bounds the half σ ≤ 0 of the top in the same way (another
< Mπ) and gets (a): |N_F − λ_max T/2π| < M + O(1). With the KS FE, F(−σ + iT) = η^{−1} e^{(ξ·ℓ)(σ−iT)} G(σ − iT) =
η^{−1} e^{(ξ·ℓ)σ} e^{−i(ξ·ℓ)T} conj G(σ + iT) (real coefficients), so the increment of arg F(−σ + iT) over σ: 0 → σ_1
equals minus the increment of arg G(σ + iT) over the same range, i.e. +πS_G(T). Thus Δ_top = π(S_F(T) + S_G(T)) + o(1),
and 2πN_F(T) = (ξ·ℓ)T + π(S_F + S_G) + 2πc_0 + o(1), which is (b); for G = F it is (c). ∎

*Remarks.* (a) The model's "Riemann–Siegel θ" is θ_P(T) = (ξ·ℓ)T/2, linear; N_P = θ_P/π + S_P + c_0 is the exact shape
of N = θ/π + 1 + S for ζ. (b) The real function Z_P(t) := η^{−1/2} e^{i(ξ·ℓ)t/2} F(it) is the model's Hardy function in
the self-dual real-coefficient case (PROVED, one line from (15)); its sign changes are the simple zeros. (c) S_P(T) =
(1/π) Im log P̃ at the torus point z(T) = (p^{−iT}), with log P̃ the branch holomorphic on the open polydisc (D-stability)
continued to the boundary; its Fourier coefficients c_P(k) are bounded (KS (35)). This is the model's analogue of
S(T) = (1/π) arg ζ(1/2 + iT) with −(1/π) Σ Λ(n) sin(T log n)/(√n log n) as the formal expansion.

**COMPUTED (q4_checks §1a).** KS's lasso polynomial P = 1 − z_1/3 + z_2²/3 − z_1z_2², b = (2, 3), ξ·ℓ = log 2 + 2 log 3 =
2.890372; self-dual with η = −1 (z_1z_2²P(1/z) = −P). Argument-principle counts in [−12, 12] × (0, T]:
N_P(T) − (ξ·ℓ)T/2π = −0.200, −1.001, −0.002, −0.003, −0.008, −0.017, −1.034 at T = 20, 50, 100, 200, 500, 1000, 2000 (the
−1's are a zero within the grid step of T). The thin box |Re s| < 0.05 and the wide box agree (230 = 230 at T = 500): all
zeros on the line. N_P − (ξ·ℓ)T/2π − S_P(T) = −0.5000 at four unrelated heights: c_0 = −1/2 here (the zero at s = 0 lies
on the contour). Prop 1(c) holds as stated. bb re-ran the script with identical output.

### 2.2 Proposition 2 (PROVED, elementary): the FE forces a box; the simplex admits no KS pair

(a) If (P, Q) is a KS stable pair with FE exponent ℓ, then supp P ⊆ [0, ℓ] := {0 ≤ m ≤ ℓ coordinatewise}, and
0, ℓ ∈ supp P with a_P(ℓ) = η^{−1}. *Proof.* Q = η Σ_m a_P(m) z^{ℓ−m} is a polynomial, so ℓ − m ≥ 0 for every m ∈ supp P;
Q(0) = 1 is the coefficient of z^ℓ in P times η. ∎

(b) In the integer dictionary (monomial z^{k(n)} ↔ n), (a) says: every supported n divides n_top := ∏ p^{ℓ_p}, and
n_top ∈ supp. The box's lattice points are the divisors of n_top: τ(n_top) of them. So for a model at scale x
(n_top ≤ x) the density is log n_top/2π ≤ log x/2π, with equality iff n_top = x.

(c) **The design's polytope P_{x,y} = {k ≥ 0 : Σ k_p log p ≤ log x} carries no KS pair when x ≥ 3 and y ≥ 3.** *Proof.*
A polynomial supported on all lattice points of P_{x,y} (all y-smooth n ≤ x) would need every supported n to divide
n_top ≤ x. With a := ⌊log_2 x⌋, both 2^a and 3 are supported, so 3·2^a | n_top, and 3·2^a > 3x/2 > x. ∎
(Rev 2, W1: the first version's "x ≥ 6" came from the cruder bound lcm > x²/6.) More generally, within the simplex a
KS-admissible support must lie in a divisor box D(n_top), n_top ≤ x, with both corners present (necessity only; the
support is symmetric under n ↦ n_top/n in the self-dual case); the simplex contains every such box
(m ≤ ℓ ⇒ m·ξ ≤ ℓ·ξ ≤ log x) but is itself none of them.

**COMPUTED (q4_checks §2).** lcm{y-smooth n ≤ x} = 12, 12, 1.296e5, 8.0e10, 5.36e33 for (x, y) = (6, 3), (7, 3),
(100, 5), (1000, 7), (10⁶, 13); all > x (bb re-derived the four small ones by hand).

*Consequence (rev 2, B4).* Under KT-QC1 v2's QC-b, reading (i) (multivariate Lee–Yang / KS pair on the prime torus) is
refuted for the simplex polytope: no KS pair exists there, so KS Theorem 1 is unavailable and D-stability of P̃ alone
gives only zero-freeness on Re s > 1/2 (the polydisc), nothing about Re s < 1/2. Zeros of a one-sidedly stable
truncation can and do lie left of the line (the partial sums ζ_x have them; §3.2 and Montgomery, FROM MEMORY). Reading
(ii), real-rootedness of the restriction on the whole line (equivalently no zeros on any slice torus, ACV Cor. 3.3), is
weaker than a KS pair and is NOT addressed by Prop 2; nor is reading (iii) (a window). The genus count of the plan's
table row 3 (interior points of P_{x,y}) and the FE (box D(n_top)) live on different polytopes; the design conflates
them. Q3's Lemma 1(b)–(c) (`qc1/Q3/theory.md` :6–7, :26, :45) reaches the same box statement by an independent route
(CITED-READ in the lines named; the rest of Q3's memo was not read here). (Q2 may want this: τ(n_top) ≤
exp((log 2 + o(1)) log x/log log x) is of the same order as the plan's genus e^{Θ(log x/log log x)}, FROM MEMORY for the
maximal order of τ; I draw no conclusion from the coincidence.)

---

## 3. The density coincidence

### 3.1 ζ's count (classical, FROM MEMORY for the constants)

N(T) = (T/2π) log(T/2πe) + 7/8 + S(T) + O(1/T), S(T) = (1/π) arg ζ(1/2 + iT) = O(log T) (Backlund); under RH
S(T) = O(log T/log log T); Selberg's CLT: S(T)/√((1/2π²) log log T) is asymptotically standard normal, so S is unbounded
(FROM MEMORY). The local density is dN/dT = (1/2π) log(T/2π) + O(1/T) plus S'.

### 3.2 Matching the main term (PROVED from Prop 1 + §3.1; COMPUTED illustration)

A model at scale x with top integer n_top has constant density log n_top/2π (Prop 1). Therefore:
- **Local density at height T matches iff n_top = T/2π.** The lead's "T ≈ x" is x = T/2π.
- **Integrated count at height T matches iff** (log n_top) T/2π = (T/2π) log(T/2πe) + 7/8 + S(T), i.e.
  log n_top = log(T/2πe) + (2π/T)(7/8 + S(T)); so n_top = T/(2πe) up to a factor 1 + O(log T/T).
- **The two choices differ by the factor e.** A model matched to the local density at T has (T/2π) log(T/2π) zeros
  below T: a surplus of exactly T/2π over ζ (minus 7/8 + S). This surplus is Stirling's −1 in log Γ, i.e. the
  archimedean factor, which the model lacks (Prop 1: no −T/2π term).

**COMPUTED (q4_checks §1d).** T = 100, 10³, 10⁴, 10⁵: N(T) = 29, 649, 10142, 138069; (T/2π) log(T/2π) = 44.0, 806.9,
11733.6, 153983.2; (T/2π) log(T/2πe) = 28.1, 647.7, 10142.1, 138067.7; surplus T/2π = 15.9, 159.2, 1591.5, 15915.5.

**COMPUTED (q4_checks §1c), the partial sum ζ_x(s) = Σ_{n≤x} n^{−s}, x = 30, as the simplest primes-only model.** Total
zeros in [−60, 4] × (0, T] = 28, 54, 108, 216 at T = 50, 100, 200, 400 against (log 30/2π)T = 27.1, 54.1, 108.3, 216.5:
Prop 1(a) exactly (λ_max = log 30). Zeros with 0.4 < σ < 0.6: 8, 27, 71, 97, against N(T) = 10, 29, 79, 202. Zeros with
σ < 0.4: 15, 22, 31, 84; with σ > 0.6: 5, 5, 6, 35. Reading: while T < 2πx (here 188), the near-line zeros track ζ's and
the surplus (log x/2π)T − N(T) sits mostly LEFT of the line; past T ≈ 2πx the polynomial stops approximating ζ
(Titchmarsh Thm 4.11's range |t| < 2πx/C, FROM MEMORY) and the near-line count falls behind. The scale must grow with
T, x(T) ≍ T/2π, exactly as §3.2 says. (bb did not independently check these band counts; the script re-run matched.)

### 3.3 x(T), y(T), and what the family is

- x(T) = T/2π (local density) or T/(2πe) (integrated count); n_top(T) = the model's top integer, ≈ x(T).
- y(T): Prop 2 only requires n_top to be y-smooth and ≤ x; y = c log x is admissible (take n_top the largest y-smooth
  integer ≤ x; its existence is trivial for y ≥ 2). The plan's y ≈ log x is a choice, not a consequence of the count:
  the count sees only log n_top, never y or the number of variables. The genus window is Q2's business.
- The family {M_{x(T)}} is not a single Dirichlet polynomial, not a single KS measure, and has no FE; "its zero count"
  means: the zeros of M_{x(t)} near height t, for each t. Nothing in KS applies to the family as a whole.
- Under KT-QC1 v2's QC-a, x(T) chosen to match the count is a fitted parameter (in-sample); the Γ-terms must be derived
  from archimedean data, not fitted. This memo derives nothing of the kind; it only records what the fit would be.

### 3.4 Lower terms and the S(T) scale

- **−T/2π and 7/8 are unreachable at any fixed scale (PROVED given D2).** They come from the Γ-factor's Stirling
  expansion. A finite exponential polynomial has no Γ-FE of positive degree: WALL-5 D2 Corollary N5-M.1
  (`wall5/D2/archimedean.md` :388–393, CITED-READ: every finite Euler product with rational local factors, and more
  generally every finite-rank F with rational f, has d = 0) and Theorem A (CORE.md :55). Prop 1 says the same from the
  count side: the model's θ_P is linear. In the family they are "matched" only by solving for x(T) as in §3.2, which
  is fitting, not derivation.
- **S(T) (rev 2, B3: the first version said "formally reachable by the family"; that is retracted).** The model's
  S_P(T) = (1/π) Im log P̃(z(T)) (Prop 1, remark (c)) has the same form as Selberg's approximation
  S(T) ≈ −(1/π) Σ_{n≤X} Λ(n) sin(T log n)/(√n log n) (FROM MEMORY for the lemma and its error term). But in a KS-pair
  model the only primes present are those dividing n_top (Prop 2), and n_top ≈ T/2π (§3.2). Then:

  **Lemma 3 (PROVED, elementary).** For every integer n ≥ 2, Σ_{p | n} 1/p ≤ log log log n + O(1); hence for n_top ≤ T,
  Σ_{p | n_top} 1/p ≤ log log log T + O(1). *Proof.* Let n have k distinct prime factors. Replacing any prime factor by a
  smaller prime not already present increases Σ 1/p, so the sum is at most Σ_{i ≤ k} 1/p_i over the first k primes,
  which is log log p_k + O(1) (Mertens; classical). And n ≥ p_1⋯p_k = e^{θ(p_k)} ≥ e^{c p_k} for an absolute c > 0
  (Chebyshev; classical), so p_k ≤ C log n and log log p_k ≤ log log log n + O(1). ∎

  Against this, S(T) has variance (1/2π²) log log T (Selberg's CLT, FROM MEMORY), and the part of S(T) that the torus
  coordinates of the primes dividing n_top can carry has variance at most of order Σ_{p | n_top} 1/p (bb's sketch,
  REVIEW_Q4 B3; not a theorem here). So the S(T) scale is out of reach for every KS-pair model, however x(T) is chosen,
  and y = c log x only lowers the prime content. This is KT-QC1 v2's QL4 risk (PLAN :175–176), realised structurally for
  reading (i); it agrees with Q3's Lemma 1 (lcm(supp) | Q_FE) per bb. Models outside the box (not KS pairs) are not
  covered by this lemma, but for them Prop 2's route to the line is closed. Two further facts: at fixed scale |S_P| < M
  (Prop 1) while S(T) is unbounded (§3.1); and the T/2π mismatch of §3.2 dominates S(T) by a factor T/log T.

### 3.5 What the scale-dependent family does to the quasicrystal property (PROVED given KS Thm 1 and dictionary §1.3)

- At each scale of a KS-pair (box) model, μ_{P_x} is a positive FQ with μ̂ = (log n_top) δ_0 − Σ_k (ξ·k) c_P(k)
  (δ_{ξ·k} + δ_{−ξ·k}) (KS (29), self-dual case), where c_P(k) are the Taylor coefficients of log P. The spectrum is
  {0} ∪ {±ξ·k : c_P(k) ≠ 0 or c_Q(k) ≠ 0} ⊆ {0} ∪ {±log n : n | n_top^∞}; it is infinite in general (for P = 1 − z,
  c(k) = −1/k for every k). (Rev 2, B2: the first version wrongly called it finite; nothing below used that.)
- Along the family, the atom at 0 has mass log n_top(x) → ∞. The limit measure of the μ̂'s does not exist as a
  distribution unless the divergent δ_0 mass is renormalised. ζ's μ̂_ζ (dictionary Prop 1, :139–157) has instead a
  continuous archimedean part A_ζ(x) plus the pole term 2cosh(x/2) and atoms −Λ(n)n^{−1/2} at ±log n. The divergent
  mass at frequency 0 is the degree-0 shadow of the archimedean density Ω(t) = log(t/2π) + …: a constant density
  log n_top that must grow with the height can only be represented, in one measure, by a density that grows with t,
  which is no longer an atom at 0.
- The limit (if QC-c holds, so that the zeros converge to ζ's) is μ_ζ, which is not crystalline, not FQ, has no u.d.
  support or spectrum (dictionary §1.3 :185–203, Kurasov–Sarnak p. 1 CITED-READ there). So the quasicrystal property is
  a property of each finite scale and is lost in the limit where ζ lives. This is WALL-6's verdict ((0)-class
  properties, dictionary §4.1 rows 1–5, :415–419) seen from the model side; it adds no new obstruction.
- KS Theorem 3(i)/(ii) (CITED-READ as stated): each μ_{P_x} has Λ = (finite union of progressions) ⊔ N and multiplicities
  from a finite set of positive integers. One-variable factors of P_x contribute full progressions (§4.4 item 1,
  PROVED); more generally any factor that is a polynomial in a single monomial z^m does (FROM MEMORY; KS Thm 3 states
  the structure, not its source). For ζ-like behaviour the progression part must be empty (ζ's zeros meet no full
  arithmetic progression under the usual expectations; LI is CONJECTURED, FROM MEMORY). So the family must consist of
  polynomials with no one-variable factors: the opposite of the product structure.

---

## 4. The product step

### 4.1 A Lee–Yang argument on the model, step by step

For an object F(s) = Σ a(n) n^{−s} with a(1) = 1 (normalise if a(1) ≠ 0; undefined if a(1) = 0), define the lift
Φ(z) = Σ a(n) z^{k(n)} and the rescaled lift P̃ as in §1.2. A Lee–Yang argument that uses the Euler product has these
steps.

- **LY0 (definition).** Φ as a formal power series on the torus; convergent on a polydisc of radii p^{−σ_a}.
- **LY1 (factorisation).** Φ(z) = ∏_p f_p(z_p) with f_p(z) = Σ_k a(p^k) z^k. **This is the first step that uses
  "product".** Lemma: it holds iff a is multiplicative (a(mn) = a(m)a(n) for (m, n) = 1). PROVED: compare coefficients
  of z^{k(n)} on both sides. This is KT-QC1 v2's product property ("the archimedean-free part of M is multiplicative";
  PLAN :149–151).
- **LY2 (local stability).** For each p, f_p is pole-free (its reciprocal 1/f_p, when polynomial, is D-stable) on the
  open disc |z| < 1, i.e. a(p^k) ≪ (1 + ε)^k; and, for the self-dual version, the roots of 1/f_p lie on |z| = 1.
- **LY3 (closure).** A product of D-stable factors is D-stable (trivial: a product vanishes iff a factor does). This is
  the second product step. Conclusion for the full product: Φ is zero-free on the polydisc. LY3 is a true statement
  about products; on a non-product lift it does not apply (W3).
- **LY4 (truncation to scale x).** Replace Φ by its polynomial part supported in P_{x,y} (or any truncation). Stability
  is NOT preserved by truncation in general; this is where Montgomery's zeros of ζ_N with σ > 1 appear (FROM MEMORY;
  LY-1 A/map.md :231 cites Gonek–Ledoan Thm 1 for it).
- **LY5 (pair/FE).** Exhibit Q with Q = η z^ℓ P^ι and Q D-stable; conclude zeros on the line (KS). Needs the box (Prop 2).

The product is used at LY1 and LY3 and nowhere else. For ζ itself LY1–LY3 are true and say: ∏_p (1 − p^{−s})^{−1} is
zero-free where it converges, Re s > 1 (in the KS normalisation Re s > 0 for the unrescaled lift). That is the entire
content of the product steps.

### 4.2 Witnesses (PROVED by inspection; COMPUTED in q4_checks §3, §3b, §3c)

**DH** (definition `wall2/H/README.md` §1, CITED-READ): a(n) periodic mod 5 with a(1, 2, 3, 4, 5) = (1, κ, −κ, −1, 0),
κ = (√(10 − 2√5) − 2)/(√5 − 1) = 0.284079…; equivalently a(n) = 2 Re[c χ(n)], c = (1 − iκ)/2, χ the character mod 5 with
χ(2) = i, which is odd (χ(−1) = χ(4) = −1) (COMPUTED: the identity checks to 1e−15 for n = 1..4). So DH = c L(s, χ) +
c̄ L(s, χ̄).
- **LY1 is FALSE.** Witness: a(2)a(3) = −κ² = −0.080700… but a(6) = a(1) = 1. (Not the witness "a(5) = 0", which L(χ)
  shares.) The lift is the SUM of two products, c∏(1 − χ(p)z_p)^{−1} + c̄∏(1 − χ̄(p)z_p)^{−1}, each of which passes LY1–LY3
  on its own.
- **LY3's conclusion fails for the sum (LY3 itself does not apply, W3).** Clearing denominators at y = 3 (primes 2, 3),
  the zeros of the truncated DH lift in D² are the zeros of N_3(z_2, z_3) = c(1 − χ̄(2)z_2)(1 − χ̄(3)z_3) +
  c̄(1 − χ(2)z_2)(1 − χ(3)z_3) = 1 + κz_2 − κz_3 + z_2z_3 (bb: = (c + c̄)(1 + z_2z_3) + i(c − c̄)(z_2 − z_3)). On the
  diagonal z_2 = −z_3 = w this is 1 + 2κw − w², with root w = κ − √(1 + κ²) = −0.755489 ∈ D. COMPUTED:
  |N_3(w, −w)| = 1.1e−16, |DH_3(w, −w)| = 2.8e−17 while |c L_3(χ)(w, −w)| = 0.331 (each summand non-zero). The witness
  shows a sum of two zero-free products vanishing in D², with all premises true. It is a torus point, not a
  Dirichlet-series zero: |z_2| = |z_3| is off every Kronecker line (which needs |z_p| = p^{−σ}); DH's actual zeros in
  σ > 1 (Davenport–Heilbronn 1936, FROM MEMORY; dictionary :620 marks it the same) are the full-product version of
  the same failure. LY-1 B already recorded that "DH's two-product combination has zeros on the slice tori" and that
  one Euler product is zero-free on the torus in σ > 1/2 (`ly1/B/torus.md` :234, :248, COMPUTED there); the explicit
  polynomial witness and the naming of the step are what is added here.
- In general, N_y(z) = Σ_{S ⊆ {p ≤ y}} μ(n_S) ã(n_S) z_S with ã(n) = a(n)|_{κ→−κ}: the numerator of the truncated DH is
  itself a sum of two products, c/L_y(χ̄) + c̄/L_y(χ), with coefficients of both signs; nothing forces its roots to the
  boundary.

**QC-e pair, L(s, χ) and L(s, χ̄) with DH's own χ (odd, χ(2) = i; rev 2).** χ is completely multiplicative and unimodular
off 5 (COMPUTED check to 30, PROVED trivially). LY1 true for both; f_p = (1 − χ(p)z)^{−1}, 1/f_p with its root at
z = χ̄(p) on the circle (or no root, p = 5): LY2 true in the self-dual form; LY3 true. The truncated numerators
P = ∏_{p≤y}(1 − χ(p)z_p) and Q = ∏(1 − χ̄(p)z_p) form a KS pair: z^ℓ P^ι = ∏(z_p − χ(p)) = ∏(−χ(p))·Q, so Q = η z^ℓ P^ι
with η = ∏(−χ̄(p)), |η| = 1, both D-stable, ℓ = (1, …, 1), not self-dual (Q is the conjugate lift), so Prop 1(b) applies.
Zeros at s = i(arg χ̄(p) + 2πk)/log p on Re s = 0 — the same structure as ζ's ∏(1 − z_p) (roots at z_p = 1). As a pair
test: LY1 is true for L(s, χ) and L(s, χ̄), false for DH, with the same Γ factor Γ_R(s + 1) and conductor 5 on all three
(dictionary :357). QC-e's letter is met. **Second control, the real even χ_5 = (·/5):** completely multiplicative (COMPUTED
to 30), self-dual pair with roots at z = ±1; identical conclusions. On the torus the model cannot tell ζ from L(χ) or
L(χ_5) (LY-1's twist invariance, `ly1/gates/gate0.md` :18–20, PROVED there), and that is what QC-e wants; by the same
invariance M is committed to the same output for every unimodular completely multiplicative twist with the same Γ, real
χ_D included (v2 QC-e, Siegel routing: not run here, nothing in this memo is a mechanism).

**EP5** (`wall2/H/README.md` §1: EP5 = ζL(χ_{−20}) + L(χ_{−4})L(χ_5) = Σ' (m² + 5n²)^{−s}, a(1) = 2): normalise ã = a/2 =
r_Q(n)/2. Then ã(2) = ã(3) = 0 (m² + 5n² ∈ {2, 3} has no solutions) and ã(6) = 2 ((m, n) = (±1, ±1)). **LY1 is FALSE**,
witness n = 2, 3. The lift is again a sum of two products (two degree-2 Euler products). The harness coefficient check
could not run in this venv (no scipy): PROVED by inspection here; bb ran the harness with scipy and COMPUTED
a(1, 2, 3, 6) = 2, 0, 0, 4 (REVIEW_Q4 "Method"). CORE :40 names EP5's broken axiom "no Euler product": the step is LY1,
as for DH.

**EPQ2** (`wall2/H/README.md` §1: ζL(χ_{−20}) − L(χ_{−4})L(χ_5), a(1) = 0, a(2) = 2): a(1) = 0, so the normalised lift of
§4.1 is undefined (v2: "counts only together with the G control", which is run below). Unnormalised, Φ = 2z_2(1 + …), a
sum of two products with a common factor removed; LY1 fails for the same reason as EP5 (the coefficients are a
difference of two multiplicative functions). Recorded as: undefined at LY0's normalisation; witness-level failure of LY1
if normalised by a(2) instead (ã(3)ã(5) vs ã(15): not computed; marked NOT RUN beyond the definedness statement).

**G = ζ(s)·Z_fake(3^{−s})** (dictionary §4.2 :457–462, Z_fake = P(T)/((1 − T)(1 − 3T)), P = 1 − 2T + 9T² − 6T³ + 9T⁴):
G IS an Euler product with local factor at 3 equal to P(z)/((1 − z)²(1 − 3z)) and ζ's factors elsewhere; its
coefficients are multiplicative (dictionary :482). **LY1 is TRUE.** **LY2 is FALSE at p = 3**, witness z_3 = 1/3 ∈ D:
f_3 has a pole there, i.e. G has the pole row s = 1 + 2πik/log 3 (dictionary :494, ARB-checked there) and a(3^k) ≍ 3^k.
In torus terms "f_p pole-free on |z| < 1" is exactly "a(p^k) has radius of convergence ≥ 1", which is Ramanujan at p,
and "no pole of F at Re s = 1 other than s = 1", which is the single-pole axiom; the one step carries both, matching
CORE :40–41 ("G: single pole + Ramanujan"). Separately, the local numerator P is not D-stable: COMPUTED roots of P have
|z| = 0.382488, 0.871486, giving G's zero rows at Re s = 0.874792, 0.125208 (dictionary :483). So for G the product model
is defined, LY1 passes, and the failure is local at one prime — a graft, exactly as Lemma G1 (dictionary :513–543)
describes. G's product model passes nothing about the line either: see §4.4.

**TW** (rev 2; dictionary :302–306, `wall3/B/beurling3.md` :227: TW = ζ(s)/(ζ(s + 1 − ρ0) ζ(s + 1 − ρ̄0)), ρ0 = 0.85 +
14.134725i; TW_fix replaces the local factors at p < 101.6 by ζ's). How it is built on the torus: a_TW = 1 ∗ (μ(n)n^{ρ0−1})
∗ (μ(n)n^{ρ̄0−1}) is a Dirichlet convolution of multiplicative functions, hence multiplicative: **LY1 TRUE.** Local
factor f_p(z) = (1 − p^{ρ0−1}z)(1 − p^{ρ̄0−1}z)/(1 − z): its only pole is at z = 1 on the boundary, so **LY2 (pole-free)
TRUE**; but the local roots sit at |z| = p^{1−β0} = p^{0.15} (COMPUTED: 1.1096, 1.1791, 1.3390 for p = 2, 3, 7), not on
the circle, so the self-dual clause of LY2 fails and no KS partner exists; TW has no FE at all (dictionary :358, ARB
there), so **LY5 is undefined**. Per v2, being undefined at the FE step counts for an FE-less fake. TW_fix: the same,
since changing finitely many local factors to ζ's keeps multiplicativity. The real, non-integral weights
Λ(n)(1 − n^{ρ0−1} − n^{ρ̄0−1}) are visible on the torus only as non-unimodular local roots.

**Hybrid control** (v2: ζ's archimedean coordinate with the fake's coefficients). LY1–LY3 are statements about the
archimedean-free lift Φ alone; the archimedean coordinate (the χ(s) or Γ phase, LY-1's "one more torus coordinate")
never enters them. So the hybrid control's output at LY1–LY3 is identical to the fake's own: DH's coefficients fail LY1
under ζ's Γ_R(s/2) exactly as under their own Γ_R((s+1)/2). Recorded as RUN, trivially, with this outcome. It is the
one-line form of the non-vacuity failure in §4.3: a step that cannot see the archimedean data cannot be the step at
which the line is reached.

### 4.3 QC-d and QC-e, as this track can state them (against KT-QC1 v2)

- QC-d's letter is satisfiable: built from DH's (or EP5's) coefficients the model is DEFINED (the lift exists) and
  the first false step is LY1, with the witnesses above; EPQ2 is undefined at the normalisation; TW is defined,
  multiplicative, and undefined at the FE step; for G the model is defined and fails at LY2 (single pole + Ramanujan).
  QC-e holds for L(χ), L(χ̄) and L(χ_5). The calibration rule's "named step" exists.
- v2's non-vacuity clause ("M names the property, shows a later step uses it, and shows that data with the property but
  a non-Lee–Yang M_x cannot occur in the stated regime") is NOT met by anything in this memo, and §4.4 says it cannot be
  met through LY1–LY3: they prove only that an Euler product is zero-free where it converges. The same-regime clause is
  not met either: LY1–LY3 hold for ζ at every scale, while QC-c can hold only in a window at x ≍ T/2π (§3.2), where LY4
  has already destroyed the product (§4.4 item 3). This is LY-1 Thm C's situation (twist-invariant, RH-blind), which v2
  :154 says QC-d must not be passed through.
- The failure of LY1 for DH is the statement that DH has no Euler product, restated on the torus; nothing in it points
  at the critical line.

### 4.4 Where the zeros of a primes-only model come from (PROVED, elementary)

1. **A product model's Lee–Yang property is trivial and its zeros are a Dirac comb.** If P = ∏_p f_p(z_p) with each
   f_p a self-dual D-stable one-variable polynomial (roots on |z| = 1), then (P, Q = ∏ Q_p) is a KS pair with
   ℓ_p = deg f_p, and the zeros of F(s) = P(p^{−s}) are the union over p of the lattices {(θ_{p,j} + 2πk)/log p}. The
   density is Σ_p ℓ_p log p/2π, as the lead's heuristic says, but every zero lies in a full arithmetic progression:
   KS Theorem 3(i) with N = ∅. COMPUTED (§1b): ∏_{p≤7}(1 − p^{−s}) has 253 zeros on (0, 300], against θ(7)T/2π = 255.3,
   all of the form 2πk/log p (bb: 33 + 52 + 76 + 92). These are the poles of the Euler factors on Re s = 0. Nothing about
   interaction between primes, which is the whole content of RH, is visible. These box product models are KS pairs built
   from primes only, so on paper they pass v2's QC-a and QC-b(i); they fail QC-c (a fixed scale cannot match, §3.2, and
   their zeros lie in progressions) and QC-0.
2. **The Euler factor on the critical line has no KS partner.** Rescaled to the critical line (§1.2), the factor of 1/ζ
   is f(z) = 1 − p^{−1/2}z, D-stable with root at √p > 1. KS's FE (3) would need Q = η z f^ι(z) = η(z − p^{−1/2}) with
   Q(0) = 1, i.e. η = −p^{1/2}, |η| ≠ 1: the FE condition already fails (rev 2, W10); and the would-be partner
   1 − p^{1/2}z has its root p^{−1/2} ∈ D in any case (COMPUTED §4 for p = 2, 3, 5, trivially). F(s) = 1 − p^{−1/2−s}
   vanishes on Re s = −1/2. So the Euler product is Lee–Yang only in the KS normalisation, on the line Re s = 0 where the
   factors have their poles; shifted to Re s = 1/2 it is one-sidedly stable (Re s > 1 zero-free) and nothing more. This
   is the torus form of "ζ ≠ 0 for Re s > 1; the strip is open" (v2's D5 says the same).
3. **The truncation is not a product, and its zeros are cancellation zeros.** On Re s > 0 (where the tail converges),
   Σ_{n≤x, y-smooth} n^{−s} = ∏_{p≤y}(1 − p^{−s})^{−1} − Σ_{n>x, y-smooth} n^{−s}. The product has no zeros; the
   truncation's zeros are where the tail equals the product. The Newton polytope of the truncation is the simplex
   P_{x,y}, which is not a product of intervals; by Prop 2 it carries no KS FE. So at the only step where zeros appear
   (LY4), the product structure is already gone, and the Lee–Yang machinery (LY5) is unavailable for the design's
   polytope.
4. **Non-trivial KS zeros come from irreducible polynomials.** KS's own example (Theorem 2(ii), CITED-READ): the lasso
   P is not a product, and that is why dim_Q Λ = ∞ and no arithmetic progression meets Λ infinitely often. A family of
   models whose zeros are to look like ζ's must have NO one-variable factors (§3.5); the "product step" is then not
   merely unused but excluded.

**Answer to the brief's question.** The product step is not where the Lee–Yang property comes from. For products it
is trivial and yields the Euler-factor pole comb on Re s = 0; for the truncations that have zeros at all it is false by
construction (the truncation is not a product). The Lee–Yang property, if some truncation had it, would come from the
irreducible, prime-mixing structure of the truncated polynomial together with a box-type FE (Prop 2), and the only
object in the design that supplies a positive-degree FE is the archimedean factor, which no finite-frequency model
carries (D2 Cor. N5-M.1). LY-1's conclusion (`ly1/gates/gate0.md` :41–47: the Dyson/Lee–Yang machinery is
translation-invariant on the torus and cannot see the archimedean position) is reproduced here from the counting side.

---

## 5. What this track adds beyond LY-1 and WALL-6 (QC-f, my part)

LY-1 proved (A/map.md :10 item 3 and §9 Thm B, :224–231, PROVED and elementary there) that torus-wide Hermite–Biehler
fails for ζ's truncations from N = 3, proved twist invariance (gate :18–20), and recorded that DH's two-product model
has slice-torus zeros (B :234–248, COMPUTED). WALL-6 Q1 (dictionary §1.3 :185–203, §4.1 :413–432, KT43 :574–603) showed
ζ's zero measure is not crystalline/FQ and that every quasicrystal property is (0), (i) or (ii). New here, all
elementary: (a) Prop 1, the exact zero count of a KS model with the bounded S_P and the linear θ_P, making the density
coincidence a two-parameter fit (n_top = T/2π vs T/2πe) rather than a coincidence; (b) Prop 2, the FE-forces-a-box
lemma, which shows the design's simplex polytope admits no KS pair, so the RR polytope and the Lee–Yang polytope are
different objects (Q3's Lemma 1 reaches it independently; bb's QL1/QL2 is a third route, unrefereed); (c) Lemma 3, the
prime-content bound Σ_{p|n_top} 1/p ≤ log log log T + O(1), which closes the S(T) scale for KS-pair models; (d) the
step-by-step location of "product" (LY1, LY3) with explicit polynomial witnesses for DH (y = 3) and EP5, LY2 for G,
LY5-undefined for TW, and the observation that the product steps carry only the Euler-product half-plane and are blind
to the archimedean coordinate (hybrid control). None of this is an obstruction to RH; it is a structural account of why
the design, as posed, cannot deliver QC-b(i) on P_{x,y} and why QC-d's named step is RH-blind. v2's KT39/40/43 runs
fall on mechanism memos (Q3), not on this analysis track.

---

## 6. Not established; labels to watch

- Prop 1's attribution to Pólya/Langer is FROM MEMORY; the proof given is self-contained. Prop 1(c) is proved for
  self-dual pairs only; (b) for general pairs; (a) without an FE.
- Titchmarsh Thm 4.11 (range |t| < 2πx/C of the one-sum approximation) and Montgomery's σ > 1 zeros of ζ_N: FROM MEMORY.
- Selberg's CLT, the Dirichlet-polynomial approximation to S(T), and Mertens/Chebyshev in Lemma 3: FROM MEMORY /
  classical; the variance comparison in §3.4 is bb's sketch, not a theorem here.
- DH's zeros in σ > 1: FROM MEMORY (as in dictionary :620); the y = 3 witness is a torus point, not a Dirichlet zero.
- EP5's witness is PROVED by inspection here and COMPUTED by bb from the harness; the harness did not run in this venv.
- EPQ2 beyond the definedness statement: NOT RUN. KT-FF1 item 6 (Siegel routing) for the twist class: NOT RUN (no
  mechanism here to run it on).
- Reading (ii) and (iii) of v2's QC-b: NOT ADDRESSED.
- The maximal order of τ(n), the single-monomial source of progressions, and the LI conjecture: FROM MEMORY, remarks only.
- All counts in `out/q4_checks.txt` are float argument-principle counts, not certified.
- Nothing about ζ's zeros. Nothing here is progress on RH.

## 7. Reproduce

```sh
cd qc1/Q4
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
[scratch directory] q4_checks.py
# ~10 s, one process; numpy + mpmath only; output out/q4_checks.txt (rev 2 adds §3b, §3c and the eta line in §4)
```

No Lean, no git, no pushes. No file outside qc1/Q4/ was modified; inherited files were only read.

## Review applied (bb, 2026-10-17): revision 2

Source: `[auditor's tree]/review_qc1/REVIEW_Q4.md` (md5 6b0a43e7; AI review by bb alone, NOT an operator read-back).
Pre-edit copy: `out/density_product_pre_rev2.md` (md5 0895bc45, the version bb reviewed). Script `q4_checks.py` was
extended (sections 3b, 3c; the η line in section 4); its earlier sections are unchanged and bb's re-run matched them.

Binding items.
- **B1.** Prop 1 restated as (a) no FE: bound only; (b) general pair: (S_F + S_G)/2; (c) self-dual: S_F. Step (iv) now
  derives (b). §0 item 1 scoped accordingly.
- **B2.** §3.5: the spectrum is {0} ∪ {±ξ·k : c_P(k) or c_Q(k) ≠ 0}, infinite in general; "finite" removed.
- **B3.** "S(T) formally reachable" retracted (§0 item 4, §3.4). Lemma 3 added: Σ_{p|n} 1/p ≤ log log log n + O(1)
  (PROVED), stated against Selberg's variance (FROM MEMORY) as v2's QL4 risk; y = c log x noted as lowering the prime
  content; agreement with Q3's Lemma 1 recorded per bb.
- **B4.** "QC-b refuted structurally" scoped to v2 reading (i); readings (ii), (iii) marked not addressed; QL2 cited as
  bb's unrefereed claim. The stop-rule sentence replaced by a statement against v2 QK9 that leaves the firing to the
  gate, noting that §4.4 item 1's box product models pass QC-a and QC-b(i) on paper and fail QC-c and QC-0.

v2 run gaps: EPQ2 (undefined at normalisation; rest NOT RUN), TW (built on the torus, LY1–LY2 true, LY5 undefined), the
hybrid control (identical to the fake's own output at LY1–LY3), and the QC-e pair with DH's odd χ, χ(2) = i, with (·/5)
kept as a second control: all added to §0 item 6, §4.2, §4.3 and §6.

Wording. W1 (Prop 2(c) for x ≥ 3), W2 (necessity only; symmetry in the self-dual case), W3 (LY3 does not apply to a sum;
its conclusion fails), W4 (single-monomial factors; FROM MEMORY), W5 ("right in form on the box"; π(y) factor on the
multidegree), W6 (LY-1 A's Thm B is PROVED), W7 (FQ for KS-pair models only), W8 (decomposition on Re s > 0), W9 ((·/5)
kept as second control), W10 (η = −p^{1/2}, the FE fails before stability): all applied.
