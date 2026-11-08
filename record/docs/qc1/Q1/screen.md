# QC-1 / Q1: the Lee-Yang screen (stage 0) for primes-only truncations of zeta

2026-10-17. Track Q1 of QC-1 (lead: session e4). AI work by one agent, same-session, **unreviewed**.
**conjecture1_proved = False. Nothing here is progress on RH.** The verdict is a negative, and the stop rule fires.

Labels: PROVED (argument given here, elementary); COMPUTED (script named, double precision); CERTIFIED (python-flint /
Arb ball arithmetic, `q1_arb.py`); CITED-READ (read in the file named); CITED-SECOND; FROM MEMORY; CONJECTURED.

Scripts (all under `qc1/Q1/`, single-threaded, BLAS pinned): `q1_screen.py` (truncations, zero counting),
`q1_arb.py` (certificates), `q1_run.py OBJ` (the grid, `out/screen_OBJ.json|log`), `q1_qcc.py` (QC-c, `out/qcc.json`).
Inherited code used read-only: `wall2/H/harness.py` (EP5 coefficients only).

---

## 0. The short version

**The stop rule fires: no primes-only truncation on the design's simplex P_{x,y} passes the stage-0 Lee–Yang screen, and the
models that do pass it (box-shaped, or the RS-type sum at x < T/2π) are not ζ.** Six objects × four scales × five truncations,
with the whole zero strip boxed to Bohr's edges (KT-QC1 v2 QK9 protocol); 67 % of the counts and all "no zero on the line"
statements CERTIFIED (Arb).

1. **Naive, smoothed, mollified (T1–T3): 0 zeros on σ = 1/2, CERTIFIED in all 24 ζ windows and all 72 control windows**;
   every one of the (H/2π) log x zeros per window is off-axis, mostly left of 1/2 and none right of 3/4 (Lemma 1, §1.3). This
   is a theorem (§1.5, bb's QL2 re-proved: the support S_{x,y} is not a divisor box), so the screen is a reproduction, as QK9
   says. Witnesses: ζ T1 zeros at −1.874 + 1018.43i (x = 10³), 0.513 + 10 0xx i (10⁴), all CERTIFIED winding 1.
2. **Riemann–Siegel-type with the θ(t) phase (T4, and T5 on the mollified sum): real-rooted NEAR the line in every ζ window
   (at y = ⌊log x⌋ no off-axis zero with |σ − 1/2| < 1.4 at any scale; at y = ⌊2 log x⌋ the nearest off-axis zeros sit at
   |σ − 1/2| = 1.08–1.34, §2.1), but not on the whole line at T = x**: (H/2π) log(x/Q) far mirror pairs at |σ − 1/2| ≳ 1.1–1.5
   (e.g. 1.9575 + 1004.149i, CERTIFIED), present whenever x > Q = T/2π, absent for x < Q. In the x < Q regime
   (Gonek–Montgomery's, and Q3's lcm-admissible edge T = 2π·lcm = 1.47·10⁹) **T4 is real-rooted on its whole strip, CERTIFIED on
   every window tried** (§5.4) — and sits 0.18–0.23 mean spacings from ζ's zeros, with maxima 0.41–0.76 nearest-neighbour and
   0.42–0.76 in order (Eq2 matching, §5.4), against 0.22–0.26 / 0.65–0.83 for Gram points and 0.01–0.07 for the RS main sum where
   its count is complete (§3, §5.4). QC-b (iii) passes there; QC-c's letter (in-order error < 1/2) is met on one of the four short windows (0.416, AFE x = 398) and missed on the other three (0.560 at x = 1000, T = 10⁶, where the nearest-neighbour 0.414 was an artefact; 0.758 at the lcm edge; 0.589 at AFE x = 3989).
3. **QC-c (it is ζ): the letter is met on short windows by a thin margin; no scale family passes on every window tested;
   accuracy is at Gram-plus-a-few-primes level.** With zeros matched in order (Eq2, PLAN.md Addendum 3; bb's inorder.py,
   reproduced by `q1_inorder.py`, §3), the maxima at T = x are 0.375, 2.28, 0.447, 0.488, 0.497, 0.493, 0.506 at y = ⌊log x⌋,
   0.387, 2.33, 2.40, 0.457, 0.380, 0.465, 0.438 at y = ⌊2 log x⌋ and 0.478, 3.23, 0.418, 2.27, 0.431, 0.407, 0.419 at
   y = ⌊3 log x⌋: each family passes 5 of the 7 windows, every family fails at x = 10⁴ (one to four surplus zeros), and the
   passes are by margins under 0.13 spacing. The mean error worsens with x (0.106 → 0.152 from 10³ to 10⁶ at y = ⌊log x⌋), as
   QL4 predicts; the RS main sum reaches 0.05–0.13 where its count is complete (it misses 2–6 zeros in three windows); the
   primes ≤ y explain 36–45 % of Var S(t) (GHK-type measurement, §3); the Gram control fails as it should (0.655–1.034 in order).
4. **Q4's box models (B1 palindromic KS pair, B4 RS phase on the box) pass QC-b for ζ at every scale, CERTIFIED** (76–117 real
   zeros, 0 off), with ζ's density by construction (W = log M = log(T/2π)), **and are no closer to ζ's zeros than the Gram
   control** (nearest-neighbour: B1 0.19–0.36 mean, 0.52–0.98 max; B4 0.15–0.19 mean, 0.47–0.87 max; in order: B1 0.52–1.53, 0 of 8 windows under 1/2; B4 0.40–0.64, 2 of 8,
   §5.3). B1's real-rootedness is a positive-coefficient effect: it breaks for χ₅odd (6 off at 10⁴), DH (4–8 off) and EP5
   (10–42 off), so it separates ζ from its own twist, the opposite of QC-e (§5.3).
5. **QC-d/QC-e in the only sense a screen can test**: the characters mod 5 (real even, and DH's own odd χ(2) = i) behave exactly
   as ζ (twist-blind, as LY-1 Cor. D requires); DH (6, 2, 2 near-line off-axis at 10⁴–10⁶) and EP5 (14–48, degree 2) do not,
   nor does DH under ζ's χ. The mechanism is Lemma 1's lower bound for a *single* Euler product, which is LY-1 A's Theorem C
   ("single Euler product vs not"), a property of the untruncated product, not a step of a Lee–Yang argument on the simplex,
   whose lift does not factorise even for ζ. **The density coincidence is empty**: every FE-symmetric model (Gram included)
   has ζ's density; the primes only move the zeros (§4).

Nothing here constrains any zero of ζ. QC-f: what the screen adds beyond LY-1 (gate :16–29) and WALL-6 Q1 (§1.4 dictionary)
is only the y-smooth-support versions of their findings and the box/simplex split (§1.5, §5.3); no new mechanism.

---

## 1. The objects, exactly

### 1.1 Torus, line, and what "real-rooted" means here

The Bohr lift sends a Dirichlet polynomial D(s) = Σ_{n∈S} c_n n^{−s} (S a finite set of y-smooth integers, 1 ∈ S) to
the polynomial P(z) = Σ_{n∈S} c_n n^{−1/2} z^{α(n)} on T^{π(y)}, α(n) the exponent vector, z_p = p^{−(s−1/2)}. On the
Kronecker line s = 1/2 + it this is f(t) = P(e^{−itℓ}), ℓ = (log p)_{p≤y}, Q-linearly independent. For complex t,
|z_p| = p^{−(σ−1/2)}, so (PROVED, one line)

> a zero of f at t with Im t ≠ 0 ⇔ a zero of D(s) with σ ≠ 1/2; Im t < 0 ⇔ σ > 1/2 ⇔ z ∈ D^n (open polydisc);
> Im t > 0 ⇔ σ < 1/2 ⇔ z ∈ E^n (all |z_p| > 1).

"Real-rooted" = every zero of f is real = every zero of D lies on σ = 1/2. The Lee–Yang property in the sense of
Alon–Cohen–Vinzant (CITED-READ, arXiv 2303.03201 §1: no zeros in Ω^n for both Ω = D and Ω = {|z| > 1}; equivalently p
and p† both Schur stable) is strictly stronger than real-rootedness along one line, and it is the property Kurasov–Sarnak
use (CITED-READ, 2004.05678 §2: a *stable pair* P, Q with Q = η z^ℓ P^ι, both D-stable, P(0) = Q(0) = 1; their Theorem 1
gives a positive Fourier quasicrystal supported on the zeros, which lie on the imaginary axis). Two consequences read
from the sources and used below:

- **ACV Lemma 2.4** (p(0) ≠ 0): p is Lee–Yang iff R^n_− ∪ R^n_+ ⊂ A(p)^c, A(p) the amoeba. A single zero of D with
  σ ≠ 1/2 is a point of the amoeba on the ray ±tℓ ⊂ R^n_∓, so **every off-line zero of D is a witness against both
  real-rootedness and the Lee–Yang property** (PROVED from the one-line fact above plus the definition).
- **ACV Corollary 3.3** (ℓ rationally independent): if f is real-rooted then {tℓ : t ≠ 0} misses the amoeba, i.e. P has
  no zero on any slice torus |z_p| = p^{−η}, η ≠ 0. The converse is Kronecker + Hurwitz (ACV Lemma 3.2 / Levin). So
  "real-rooted" ⇔ "no slice-torus zero off η = 0"; this is the criterion I test (by locating actual zeros of D, which is
  the sharper direction), and it is the criterion LY-1 B tested for the full truncations (`ly1/B/torus.md` §1).

The archimedean data enter only in T4/T5 through χ(s) (the functional-equation factor; its phase on the line is
e^{−2iθ(t)}), never as a torus coordinate with a fixed frequency: θ′(t) = ½ log(t/2π) chirps (LY-1 A §0 step 3).

### 1.2 The four truncations (plus two controls), written down

Fix the scale x, the smoothness y = ⌊log x⌋ (also y = ⌊2 log x⌋, ⌊3 log x⌋ where stated), S = S_{x,y} = {n ≤ x : P⁺(n) ≤ y}
(the lattice points of the lead's polytope P_{x,y}), and an object L with coefficients a(n), a(1) = 1, functional
equation L(s) = χ(s) L(1−s). All truncations are built from the a(n) on S (primes), from χ (archimedean), and from
nothing else: no zero of ζ, no zero list, no hybrid-formula factor enters (QC-a).

| | definition | lift / Newton polytope |
|---|---|---|
| **T1 naive y-smooth** | D₁(s) = Σ_{n∈S} a(n) n^{−s} | P₁(z) = Σ_{n∈S} a(n) n^{−1/2} z^{α(n)}; Newt = P_{x,y} ∩ Z^{π(y)} hull |
| **T2 smoothed** | D₂(s) = Σ_{n∈S} a(n) (1 − log n/log x)² n^{−s} (Riesz weight of order 2, vanishing at the cut) | same support minus n = x if x ∈ S |
| **T3 mollified** | D₃(s) = Σ_{k∈S} c₃(k) k^{−s}, c₃(k) = Σ_{m∣k, m≤z} b(m)(1 − log m/log z) a(k/m), b = coefficients of 1/L, z = ⌊√x⌋ (for ζ: b = μ; Levinson–Conrey shape) | same support (fewer non-zero terms) |
| **T4 Riemann–Siegel-type** | Z₄(t) = 2 Re[e^{iθ(t)} D₁(1/2 + it)], θ(t) := −½ arg χ(1/2+it) continuous; equivalently G₄(s) = D₁(s) + χ(s) D₁(1−s) with G₄(1/2+it) = e^{−iθ(t)} Z₄(t); G₄(1−s) = χ(1−s) G₄(s) so the zero set is symmetric under s ↦ 1−s and conjugation; Z₄ is real on the real t-axis (Hardy-Z-shaped) | Laurent polynomial P₁(z) + u·P₁(1/z) in (z, u), u the archimedean phase; the "degree" in u is one and its frequency log(t/2π) chirps |
| **T5 RS-type on the mollified sum** | G₅(s) = D₃(s) + χ(s) D₃(1−s) | as T4 with P₃ |
| **T6 Euler box (control)** | E(s) = Π_{p≤y} Σ_{j=0}^{k_p} a(p^j) p^{−js}, k_p = ⌊log x/log p⌋ (the literal "product of one-variable factors" of the design) | Newt = the box Π[0, k_p] ⊃ P_{x,y}; P₆(z) = Π_p (one-variable polynomial in z_p) |

χ(s) used: ζ: π^{s−1/2} Γ((1−s)/2)/Γ(s/2); L(s, χ₅): (5/π)^{1/2−s} Γ((1−s)/2)/Γ(s/2); DH: (5/π)^{1/2−s} Γ((2−s)/2)/Γ((s+1)/2)
(Γ_R(s+1), q = 5, root number 1, as in the harness and LY-1 B `common.py`); EP5 (degree 2): (√20/2π)^{1−2s} Γ(1−s)/Γ(s).
Coefficients: ζ: 1; χ₅ = (n|5); DH: periodic (0, 1, κ, −κ, −1) mod 5, κ = (√(10−2√5) − 2)/(√5 − 1); EP5: r_{m²+5n²}(n)/2
(harness, read-only). Because the support is y-smooth, DH's and EP5's truncations are *not* restrictions of their
Euler products (they have none); they are the same lattice-point sums with the fakes' a(n).

**Sizes (COMPUTED).** |S_{x,⌊log x⌋}| = 86, 338, 1197, 4106 at x = 10³, 10⁴, 10⁵, 10⁶ (y = 6, 9, 11, 13; primes ≤ 5, 7,
11, 13). With y = ⌊2 log x⌋: 242, 945, 4298, 11654.

### 1.3 What a y-smooth truncation approximates (PROVED, elementary; the structural point)

For fixed y and σ > 0, D₁(s) → ζ_{P_y}(s) := Π_{p≤y} (1 − p^{−s})^{−1} as x → ∞, uniformly in t (absolute convergence
of the smooth-number sum; the tail Σ_{n>x, P⁺(n)≤y} n^{−σ} is independent of t). ζ_{P_y} is zero-free, with
|ζ_{P_y}(σ+it)| ≥ Π_{p≤y}(1 + p^{−σ})^{−1} uniformly in t. Hence:

> **Lemma 1.** If Σ_{n>x, P⁺(n)≤y} n^{−σ₀} < Π_{p≤y}(1 + p^{−σ₀})^{−1}, then D₁ has no zero with σ ≥ σ₀, at any height.

So a primes-only truncation at scale x with y ≪ x models the *Euler-product factor* P_X of Gonek–Hughes–Keating's
hybrid formula (X = y), which has no zeros; ζ's zeros live in the zero factor Z_X, which is built from the zeros
(inadmissible, QC-a). The truncation's zeros are therefore artefacts of the cut at n ≤ x, and they lie where the tail
competes with the main part, not on σ = 1/2. COMPUTED (tail summed exactly to 10¹³, remainder bounded by
Ψ(t, y) ≤ Π_p(1 + log t/log p) blockwise): Lemma 1 applies at σ₀ = 1 for every (x, y) of the grid, y = ⌊log x⌋ and
⌊2 log x⌋ (tail + remainder ≤ 0.21 against Π_{p≤y}(1 + 1/p)^{−1} ≥ 0.27), at σ₀ = 3/4 for y = ⌊log x⌋ (tail ≤ 0.30
against ≥ 0.20), and fails at σ₀ = 1/2 (tail ≈ 3–5 against 0.11–0.26). So **D₁ has no zero with σ ≥ 3/4 at any
height** for the design's y = ⌊log x⌋ (PROVED, with the computed tails as input), and §2 finds its zeros left of 1/2.

### 1.5 Why T1–T3 cannot be real-rooted at all (PROVED; bb's QL2 restated, with an independent proof)

bb's review of KT-QC1 (`[auditor's tree]/review_qc1/REVIEW_KTQC1.md` :60–80, QL2, bb's own and unrefereed) states: a
Dirichlet polynomial D(s) = Σ_{n∈S} c_n n^{−s} (S finite, |S| ≥ 2, all c_n ≠ 0) with all zeros on one vertical line
Re s = σ₀ has S = N/S with N = max S · min S and c_n n^{−σ₀} = C·conj(c_{N/n})(N/n)^{−σ₀}, |C| = 1. Independent proof
(same shape): f(t) := D(σ₀ + it) and f*(t) := conj f(conj t) are exponential polynomials of exponential type with the
same (real) zeros, so f/f* is entire, zero-free, of order ≤ 1, hence e^{αt+β}; |f| = |f*| on R forces α, β ∈ iR; comparing
the two finite exponential sums term by term (the frequencies log n are distinct) gives the support symmetry n ↦ N/n and
the coefficient relation. ∎ Consequences for the smooth support S_{x,y} with x ≥ 3, y ≥ 3: S contains 1, 3 and the
largest power 2^a ≤ x, so N/3 and N/2^a would both lie in S ⊂ [1, x], forcing N ≥ 3·2^a > x ≥ N. **So no Dirichlet
polynomial with non-zero coefficients on all of S_{x,y} has all its zeros on any one vertical line, let alone σ = 1/2.**
This covers T1 and T2 (all weights non-zero) outright. T3's support is {k ∈ S : c₃(k) ≠ 0}; it contains 1, 3 (c₃(3) = log 3/
log z ≠ 0) and 2^a (c₃(2^a) = c₃-weight of the top power of 2, non-zero in every case of the grid, COMPUTED), so the same
argument applies. For ζ's own weights c_n ≡ 1 the relation |c_N| = N^{σ₀}|c_1| even forces σ₀ = 0. **The screen of §2 is
therefore a reproduction for T1–T3, as KT-QC1 v2 QK9 says, not the decisive evidence; the decisive numerics are T4/T5**,
whose built-in symmetry G(1−s) = χ(1−s)G(s) makes QL2 vacuous.

### 1.4 T6: the product is a comb (PROVED, trivial)

P₆ = Π_p q_p(z_p) is reducible; its zero set is the union of the coordinate hypersurfaces {z_p = root of q_p}. On the
line, E(s) = Π_p q_p(p^{−s}), so its zeros are the periodic rows s = −log w/log p + 2πik/log p over the roots w of q_p:
for ζ, q_p(w) = Σ_{j≤k_p} w^j = (1 − w^{k_p+1})/(1 − w), roots on |w| = 1, **all zeros on σ = 0, none on σ = 1/2** (so f
has no real zero at all: zero real-rooted, zero Lee–Yang in the z_p = p^{−(s−1/2)} normalisation, where the roots sit at
|z_p| = √p). Re-weighting to σ = 0 (c_n = 1 instead of n^{−1/2}) makes P₆ a genuine Lee–Yang polynomial (all roots on
the unit circles) whose line restriction is real-rooted, with zero density (Σ_p k_p log p)/2π = log(lcm-type M)/2π, but
its zero set is a finite union of arithmetic progressions t ∈ (2π/((k_p+1) log p))Z — the degree-0 Dirac combs of
WALL-6 Q1 §3.3 (`wall6/Q1/dictionary.md` :392–398), and nothing like ζ's zeros. **The Euler product, kept as
a product, gives a Lee–Yang object whose quasicrystal is trivial; truncating the sum (hyperbolic cross) destroys the
product.** This is the dichotomy behind QC-d (§5).

---

## 2. Real-rootedness and stability of ζ's truncations (COMPUTED; counts and witnesses CERTIFIED)

Method (`q1_screen.py`). For each truncation, in the rectangle R = [σ_a, σ_b] × [x, x + H] (σ-box [−3, 2] for T1–T3,
[−3, 4] for T4/T5, symmetric about 1/2; H = 100, 100, 60, 40): (i) the zero count by the argument principle
(adaptive, double precision); (ii) all zeros by Newton from grid local minima of |f|, required to match (i); (iii) the
split on-axis (|σ − 1/2| < 10⁻⁶; for T4/T5 cross-checked against the sign changes of the real Z) / off-axis; (iv) a
wide-box count on [−12, 2] (resp. [−12, 13]) to see how many zeros the narrow box misses. Certificates (`q1_arb.py`,
Arb at 160 bits): the rectangle winding number for T1 and T4; "no zero on the critical-line segment" for T1–T3 (ball
enclosures of D on sub-segments, all excluding 0); and a winding-1 disc of radius 10⁻⁴ around the three most and least
off-axis witnesses. Every "none on the axis" below is CERTIFIED; every "count" for T1/T4 is CERTIFIED.

Method (`q1_run2.py`, KT-QC1 v2 QK9 protocol). For each truncation and window [x, x+H] (H = 100, 100, 60, 40 at
x = 10³…10⁶): (i) **the whole zero strip, out to Bohr's edges** σ_B^± (the roots of Σ_{n≥2}|c_n|n^{−σ} = |c_1| and of
Σ_{n<n_max}|c_n|n^{−σ} = |c_max| n_max^{−σ}; for G the union with its mirror 1 − [σ_B^−, σ_B^+]), margin 1, and the zero count
there by the argument principle on overflow-free rescalings (`f_scaled_left/right`: x^s D, and for G either x^s G or G/χ(s)
on the left and x^{1−s}G/(εχ) or G on the right, according to which term dominates; a rescaling by a zero-free analytic
factor does not change the count), compared with the expected (b − a)W/2π of §4; (ii) the **near box** [−3, 2] (D) or
[−1, 2] (G): count by the argument principle, zeros by Newton from grid minima (complete at x ≤ 10⁴, incomplete at
x ≥ 10⁵: 58–94 of 102–110 found; the counts are what is reported, the Newton lists only supply witnesses and σ-ranges);
(iii) the on-axis count: for D by the CERTIFIED "no zero on the segment σ = 1/2" (Arb ball enclosures of D on sub-segments,
all excluding 0), for G by the sign changes of the real Z(t) = 2 Re(ε^{−1/2}e^{iθ(t)}D(1/2+it)) (step 0.01 + bisection;
CERTIFIED by Arb sign evaluation at the midpoints between consecutive sign-change zeros, `q1_certify_sc.py` where the run's
own node list was incomplete); (iv) Arb winding numbers of the near box (CERTIFIED where marked; where the contour passed
too close to a zero the certificate is "?" and the float count stands) and winding-1 discs of radius 10⁻⁴ around the most
and least off-axis witnesses. Bohr's left edge is far out (−24 at x = 10³ to −1450 at 10⁶ for T1; −16 338 for T3 at 10⁵),
so the far parts of the strip hold the zeros where the top few smooth integers compete; they are off-axis by construction.

### 2.1 ζ, y = ⌊log x⌋ (COMPUTED; CERTIFIED items marked)

| T | x (y) | terms | full-strip count / (b−a)W/2π | on σ = 1/2 | off-axis | σ-range of off-axis zeros found | certificates |
|---|---|---|---|---|---|---|---|
| T1 | 10³ (6) | 86 | 109 / 109.9 | **0** | 109 | [−1.874, 0.497] | no zero on line CERT; near-box 109 CERT; 3/3 witnesses CERT |
| T1 | 10⁴ (9) | 338 | 146 / 146.6 | **0** | 146 | [−0.866, 0.513] | line CERT; witnesses 3/3 |
| T1 | 10⁵ (11) | 1197 | 110 / 109.9 | **0** | 110 | [−0.216, 0.348] (76 found) | line CERT; near-box 110 CERT |
| T1 | 10⁶ (13) | 4106 | 89 / 88.0 | **0** | 89 | [−0.073, 0.277] (18 found) | line CERT; witnesses 3/3 |
| T2 | 10³ | 85 | 109 / 109.5 | **0** | 109 | [−2.721, −0.045] | line CERT; witnesses 3/3 |
| T2 | 10⁴ | 337 | 147 / 146.3 | **0** | 147 | [−2.202, 0.068] | line CERT; witnesses 3/3 |
| T2 | 10⁵ | 1196 | 110 / 109.9 | **0** | 110 | [−1.692, −0.001] (58 found) | line CERT |
| T2 | 10⁶ | 4105 | 86 / 87.9 | **0** | 86 | [−0.250, −0.070] (11 found) | line CERT |
| T3 | 10³ | 44 | 110 / 109.5 | **0** | 110 | [−2.717, 0.077] | line CERT; near-box 105 CERT; witnesses 3/3 |
| T3 | 10⁴ | 269 | 147 / 146.3 | **0** | 147 | [−2.166, 0.126] | line CERT; near-box 146 CERT; witnesses 3/3 |
| T3 | 10⁵ | 1014 | 110 / 109.9 | **0** | 110 | [−0.408, 0.149] (94 found) | line CERT; near-box 107 CERT; witnesses 3/3 |
| T3 | 10⁶ | 3140 | 88 / 87.9 | **0** | 88 | [−0.102, 0.135] (14 found) | line CERT; near-box 87 CERT; witnesses 3/3 |
| T4 | 10³ | 86 | 137 / 139.2 (left 16, centre 105, right 16) | 81 (sign changes, CERT) | 56 | ±1.458 from 1/2 and beyond: −0.958, 1.958, …; **none with \|σ − 1/2\| < 1.4** | sign changes CERT; witnesses 3/3 |
| T4 | 10⁴ | 338 | 175 / 175.8 (22, 131, 22) | 119 (CERT) | 56 | −0.998, 1.998 and beyond; **none near the line** | sign changes CERT; witnesses 3/3 |
| T4 | 10⁵ | 1197 | 128 / 127.5 (18, 92, 18) | 92 (float sign changes; COMPUTED) | 36 | all outside [−1, 2]: \|σ − 1/2\| ≥ 1.5; near box 92 = 92 real | near-box 92 CERT; sign-change certificate incomplete (68 of 92 nodes certified): COMPUTED |
| T4 | 10⁶ | 4106 | 101 / 99.7 (13, 75, 13) | 76 (float sign changes; COMPUTED) | 25 | all outside [−1, 2]; near box 75 against 76 real (±1) | COMPUTED only (Arb near-box contour hit a zero) |
| T5 | 10³ | 44 | 137 / 138.7 (28, 81, 28) | 81 (CERT) | 56 | all outside [−1, 2]: \|σ − 1/2\| > 1.5 | near-box 81 CERT = sign changes: **0 off-axis in [−1, 2], CERT** |
| T5 | 10⁴ | 269 | 173 / 175.5 (28, 117, 28) | 117 (CERT) | 56 | all outside [−1, 2] | **0 off-axis in [−1, 2], CERT** |
| T5 | 10⁵ | 1014 | 128 / 127.5 (18, 92, 18) | 92 (COMPUTED) | 36 | all outside [−1, 2]; near box 92 = 92 real | near-box 92 CERT; sign changes COMPUTED |
| T5 | 10⁶ | 3140 | 100 / 99.7 (12, 76, 12) | 76 (COMPUTED) | 24 | all outside [−1, 2]; near box 76 = 76 real | near-box 76 CERT; sign changes COMPUTED |

**Sensitivity run y = ⌊2 log x⌋ (`screen2_zeta_y2.json`; PARTIAL, still running at submission: 10⁶ T4 and T5 missing).**
Same labels as above. x = 10³ (y = 13, 242 terms): T1 110 / 109.9, 0 on the line CERT; T2 109 / 109.8, 0 CERT; T3 110 / 109.8,
0 CERT; T4 139 / 139.2, 81 real CERT, 58 off-axis all at |σ − 1/2| ≥ 1.49 (witnesses 2/3 CERT); T5 137 / 139.0, 81 real CERT,
near box 83 CERT, so **2 off-axis in [−1, 2] CERT, at −0.576 / 1.576** (still far from the line). x = 10⁴ (y = 18, 945 terms): T1
147 / 146.6, 0 on the line CERT; T2 147 / 146.6, 0 CERT; T3 147 / 146.6, 0 CERT; T4 176 / 175.8, 120 real CERT, 56 off-axis all at
|σ − 1/2| ≥ 1.49 (witnesses 3/3 CERT); T5 173 / 175.8, 117 real CERT, near box 119 CERT: 2 off-axis in [−1, 2] CERT at −0.720 / 1.720.
x = 10⁵ (y = 23, 4298 terms): T1 110 / 109.9, 0 CERT; T2 110 / 109.9, 0 CERT; T3 110 / 109.9, 0 CERT; T4 128 / 127.5, near box 94
CERT, 92 real (COMPUTED), **2 off-axis in [−1, 2] at −0.838 / 1.838** (witnesses 3/3 CERT); T5 128 / 127.5, near box 92 CERT, 92 real
(COMPUTED), 0 off-axis in [−1, 2]. x = 10⁶ (y = 27, 11 654 terms): T1 87 / 88.0, 0 on the line CERT; T2 86 / 88.0, 0 CERT; T3 88 /
88.0, 0 CERT; **T4, T5 not finished** (to be appended as a dated addendum). The missing rows do not affect the decisive reading:
doubling y moves the few off-axis zeros inside [−1, 2] from |σ − 1/2| ≈ 1.5 to ≈ 1.2–1.3, still nowhere near the line, and
the whole-line verdict (far mirror pairs present whenever x > Q) is already fixed by the full-strip counts, which are complete.

Readings for ζ.
1. **T1, T2, T3 have no zero on the critical line at all** (CERTIFIED in every window), as §1.5 requires; all ~(H/2π) log x of
   their zeros are off-axis. The zeros found near the line sit *left* of 1/2 (median σ ≈ 0.1–0.2 for T1, ≈ −0.4 for T2, ≈ −0.05
   for T3), none right of σ = 3/4 (§1.3, Lemma 1), and the bulk of the strip's zeros sit far left where the top smooth integers
   compete. So the naive, smoothed and mollified y-smooth truncations are neither real-rooted nor Lee–Yang (every off-axis zero
   is an amoeba point on the line's ray, §1.1), and they are not even "mostly on the line": they are 100 % off it.
2. **T4 and T5 (archimedean phase) are real-rooted NEAR the line and fail only through the far mirror pairs.** At y = ⌊log x⌋
   every off-axis zero found for ζ's T4/T5 at x ≤ 10⁵ has |σ − 1/2| ≥ 1.4, and in the box [−1, 2] T5 has none at all (CERTIFIED
   at 10³, 10⁴); at y = ⌊2 log x⌋ the nearest off-axis zeros are at |σ − 1/2| = 1.08 (T5, 10³), 1.22 (T5, 10⁴) and 1.34 (T4, 10⁵),
   CERTIFIED witnesses, still far from the line but closer as y grows. The far
   pairs are exactly the (H/2π)·log(x/Q) zeros of §4 that exist because x > Q = T/2π under rule A; they are where χ(s)D̄(1−s)
   overtakes D(s), i.e. the truncation's top terms seen through the functional equation. **They are a feature of the choice
   T = x, not of the primes**: see §5.4 for x < Q, where they disappear.
3. **Gonek–Montgomery's mechanism is visible**: ζ's y-smooth D₁ has no zero right of 3/4 (Lemma 1), so the GM condition
   |D(s)| = |χ||D(1−s)| cannot be met with small |χ| near the line, and no near-line off-axis zeros appear; the controls with
   two Euler products (DH, EP5) do produce them (§5). This is LY-1's "single Euler product vs not", twist-blind (χ₅ and the odd
   χ behave exactly as ζ, §5).

---

## 3. QC-c: are the real zeros ζ's? (COMPUTED; `q1_qcc.py`, `out/qcc.json`)

Only T4 (and T5, B1, B4) have real zeros to compare. Reference zeros of ζ: Odlyzko's table (first 100 000 zeros, 9 decimals,
`[auditor's tree]/weighted_genus/zeros1.txt`) for T ≤ 74 920, else an mpmath `siegelz` sign-change scan (step 0.05) + bisection,
anchored in absolute index by `zetazero`; the two routes agree on the window at 5·10⁴ (214 zeros each, same first index 63 520,
max difference 2.7·10⁻⁹). Window counts agree with (θ(T₁) − θ(T₀))/π to within 1. Metrics: for each model zero the distance to
the nearest ζ zero in units of the local mean spacing 2π/log(T/2π) (mean and max). This is a nearest-neighbour distance, not
a matching; it is a lower bound for any matching and it hides surplus or missing zeros (two model zeros can share one ζ zero).
**QC-c's "matched-zero error" is, by erratum Eq2 (PLAN.md Addendum 3), the error with zeros matched IN ORDER**: the n-th model
zero to the n-th ζ zero, best fixed integer offset, partners allowed up to a margin (4 units of t here) outside the window; both
directions (model → ζ, ζ → model) are taken and the larger reported. bb computed it first (`[auditor's tree]/review_qc1/inorder.py`,
`inorder_mp.py`, REVIEW_Q1.md b5685c2b); `q1_inorder.py` (`out/inorder.json`) is my independent re-implementation of the same
definition, and reproduces bb's values to three decimals on all 35 entries of the seven QC-c windows (Gram, RS main sum, T4 at c = 1, 2, 3; identical to three decimals, no differences). The in-order table is below the nearest-neighbour
one. Controls: **Gram** (zeros of cos θ(t): the archimedean phase alone, D ≡ 1, right density, must
FAIL) and the **RS main sum** ceiling (all n ≤ √(t/2π), error O(t^{−1/4})). Rule A (the lead's) is T₀ = x; rule B (declared before
measurement as the density-exact rule, see §4) is T₀ = 2πx.

| rule, x | T₀, H | ζ zeros | Gram: nn mean / max | RS ceiling: mean / max | T4, y = ⌊log x⌋: mean / max | y = ⌊2 log x⌋ | y = ⌊3 log x⌋ |
|---|---|---|---|---|---|---|---|
| A, 10³ | 10³, 200 | 164 | 0.213 / 0.655 | 0.034 / 0.131 | 0.106 / 0.375 (y=6, 86 terms) | 0.079 / 0.382 | 0.088 / 0.371 |
| A, 10⁴ | 10⁴, 200 | 236 | 0.242 / 0.757 | 0.028 / 0.091 | 0.129 / **0.516** (y=9, 338) | 0.106 / 0.357 | 0.098 / 0.422 |
| A, 5·10⁴ | 5·10⁴, 150 | 214 | 0.252 / 0.793 | 0.014 / 0.051 | 0.150 / **0.597** (y=10, 566) | 0.120 / 0.499 | 0.105 / 0.418 |
| A, 10⁵ | 10⁵, 100 | 154 | 0.251 / 0.812 | 0.014 / 0.067 | 0.145 / 0.488 (y=11, 1197) | 0.121 / 0.457 | 0.125 / **0.649** |
| A, 10⁶ | 10⁶, 60 | 114 | 0.261 / 0.830 | 0.012 / 0.069 | 0.152 / 0.497 (y=13, 4106) | 0.129 / 0.380 | 0.124 / 0.431 |
| B, 10⁴ | 62 832, 150 | 220 | 0.254 / 0.998 | 0.022 / 0.122 | 0.143 / 0.493 (y=9) | 0.113 / 0.465 | 0.106 / 0.407 |
| B, 10⁵ | 628 319, 60 | 110 | 0.275 / 1.107 | 0.009 / 0.046 | 0.162 / **0.506** (y=11) | 0.139 / 0.438 | 0.136 / 0.419 |

Readings.
- **The Gram control fails the half-spacing threshold in every window** (max 0.66–1.0), as QC-c requires of a negative control.
- **In-order matched error (Eq2), maxima in mean spacings; model / ζ counts where they differ** (bb's inorder.py and
  inorder_mp.py; reproduced by `q1_inorder.py` on all 35 entries of the seven QC-c windows (Gram, RS main sum, T4 at c = 1, 2, 3; identical to three decimals, no differences)):

  | window | Gram | RS main sum | T4, y = ⌊log x⌋ | y = ⌊2 log x⌋ | y = ⌊3 log x⌋ |
  |---|---|---|---|---|---|
  | A 10³ | 0.655 | 0.131 | 0.375 | 0.387 | 0.478 |
  | A 10⁴ | 0.757 | 4.13 (230/236) | **2.28** (237/236) | **2.33** (238/236) | **3.23** (240/236) |
  | A 5·10⁴ | 0.839 | 3.22 (210/214) | 0.447 | **2.40** (216/214) | 0.418 |
  | A 10⁵ | 0.812 | 0.067 | 0.488 | 0.457 | **2.27** (156/154) |
  | A 10⁶ | 0.830 | 0.069 | 0.497 | 0.380 | 0.431 |
  | B 10⁴ | 1.034 | 2.32 (218/220) | 0.493 | 0.465 | 0.407 |
  | B 10⁵ | 0.855 | 0.046 | 0.506 | 0.438 | 0.419 |

- **The primes-only RS-type model sits between Gram and the RS ceiling, and drifts toward Gram as x grows**: at y = ⌊log x⌋ the
  mean error rises 0.106 → 0.152 spacings from x = 10³ to 10⁶, and the in-order maximum straddles the 1/2 threshold (0.375,
  0.447, 0.488, 0.497, 0.493 under; 0.506 just over; 2.28 at x = 10⁴, where the model has one surplus zero). The
  nearest-neighbour 0.597 at 5·10⁴ was an edge artefact (0.447 in order), and the nearest-neighbour "all 7 windows under 1/2" at
  y = ⌊2 log x⌋ was an artefact of the opposite kind: in order the c = 2 family has 2.33 and 2.40 at 10⁴ and 5·10⁴ (two surplus
  zeros each), c = 3 has 3.23 and 2.27. So **each T4 family passes QC-c's letter (in-order error < 1/2) on 5 of the 7 windows, every
  family fails at x = 10⁴, the passes are by margins under 0.13 spacing, and no scale family passes on every window tested; the
  accuracy is Gram-plus-a-few-primes**: the RS main sum, where its sign-change scan finds all the zeros (10³, 10⁵, 10⁶, B 10⁵),
  gives 0.05–0.13; in the three windows where it misses 2–6 zeros its in-order error is 2.3–4.1, so "ceiling 0.01–0.07" holds
  only where the counts agree (the ζ reference itself is sound; the misses are the scan's). The trend with x is the wrong way, as
  bb's QL4 risk predicts (the part of S(t) from primes > y is invisible to the model).
- **GHK-type measurement (measurement only, QC-a).** With S(t) = N(t) − θ(t)/π − 1 computed from the ζ zero list and
  S_y(t) = (1/π) arg D₁(1/2+it) (continuous branch), the primes ≤ y explain 36–39 % of Var S at y = ⌊log x⌋ (correlation 0.60–0.62;
  Var S = 0.156–0.193), 43–45 % at y = ⌊2–3 log x⌋ when D₁ is zero-free near the line (x = 10⁶; rule B). Where D₁ has a zero close
  to the line (x = 10³–10⁵ with y ≥ 2 log x) the continuous argument jumps by ≈ π and Var S_y is 2–160: the model's own count
  function is then off by ≥ 1 there, which is the QL4 mechanism seen directly. The remaining 55–64 % of Var S is the zero factor's
  (Σ_{p≤y} 1/p ≈ 1.2–1.5 against log log T ≈ 2.6, Mertens vs Selberg, FROM MEMORY as orders of magnitude; the measured fractions
  are the COMPUTED statement).
- **Pointwise count discrepancy, a diagnostic only (Eq2, PLAN.md Addendum 3).** N(t) − N_M(t) on the window (anchored at T₀)
  is integer-valued; |ΔN| ≤ 1 is exactly interleaving within one local gap, weaker than the half-spacing error (the Gram control
  meets it in 6 of 7 windows while failing QC-c in all 7), so it decides nothing. For the record, at y = ⌊log x⌋ max |ΔN| =
  1, 2, 1, 1, 1, 1, 1 over the seven windows (A 10³, 10⁴, 5·10⁴, 10⁵, 10⁶, B 10⁴, B 10⁵); at y = ⌊2 log x⌋ it reaches 3 (A 10⁴,
  5·10⁴) and at y = ⌊3 log x⌋ 5 (A 10⁴), the surplus zeros again. The fraction of the window with |ΔN| = 1, 10–15 % at y = ⌊log x⌋,
  is just the mean displacement 0.106–0.152 spacings seen again (a zero displaced by δ spacings makes |ΔN| = 1 on a δ-fraction of
  its cell); the Gram control gives 22–27 %, its mean displacement.

---

## 4. The density coincidence (COMPUTED + PROVED)

**What the count of a Dirichlet polynomial is.** For D(s) = Σ_{n∈S} c_n n^{−s} (c at both ends non-zero) the number of zeros
with T < t < T + H in the whole strip is (H/2π)·W + O(1), W = log(n_max/n_min), the width of the Newton polytope in the line
direction (argument principle: on the far right D ≈ c_min n_min^{−s}, on the far left D ≈ c_max n_max^{−s}; the horizontal
sides contribute O(1); PROVED, elementary). For the simplex support S_{x,y}, W = log x. For the RS-type G = D + χ D̄(1−s) the
same argument gives (H/2π)·(W + log(x/Q)) when x > Q := q^{1/d} T/2π (D dominates at the far left and χD̄(1−s) at the far
right) and (H/2π)·d·log Q = N_L(T+H) − N_L(T) + O(1) when x < Q (then D → 1 at the far right and χ D̄ → χ at the far left, and
the count is the L-function's own). COMPUTED check (`screen2_*.json`, every object and scale): the full-strip counts agree with
these formulas to within 1 in every run (e.g. ζ: T1 109/109.9, 146/146.6, 110/109.9; T4 137/139.2, 175/175.8; EP5 T4 at 10⁵:
71 against N'·H = 71.1). This is also bb's QK9 protocol item (c).

**The lead's coincidence, made precise.** ζ's density at height T is N′(T) = (1/2π) log(T/2π). The simplex model's density is
(1/2π) log x. They agree iff x = T/2π, i.e. **rule B**, not T = x (rule A, which overshoots by log(2π)/2π ≈ 0.29 zeros per unit
t: ratio 1.36 at x = 10³, 1.15 at 10⁶). bb's D2 (PLAN Addendum 1) is right that a Kurasov–Sarnak polynomial *on the box*
containing P_{x,y} has width Σ_p k_p log p = log lcm(S_{x,y}) ≈ π(y)·log x, so the box models of §5.3 can match ζ's density
only with M = n_top ≈ T/2π (then W = log M = log(T/2π) exactly), which is how B1 is built. **But the density match is empty of
content**: the Gram control (D ≡ 1 under the archimedean phase) has it exactly, the T6 product comb has it with log M in place
of log(T/2π), and a fixed polynomial has a constant density whereas N′(T) grows; the T log T term can only come from n_top
growing with T (the lead's own remark), which is a different polynomial at every height — the scale filtration, not one
Lee–Yang object. The real zeros of every FE-symmetric model (T4, T5, B1, B4) have ζ's density automatically, because the sign
changes of 2 Re(e^{iθ(t)} D) are driven by θ′(t)/π = N′(t) whenever arg D has mean motion 0 (D(s) → c_1 ≠ 0 dominates on the
line in the mean); the primes then only *move* zeros by the phase arg D (§3), they do not create the density.

**T6 (the product).** For every (x, y) of the grid the local polynomials Σ_{j≤k_p} w^j have all roots on |w| = 1, zero
abscissae σ = 0 exactly (`screen2_*.json`, kind T6, COMPUTED to 10⁻⁶; PROVED in §1.4). Under the σ = 1/2 normalisation the
product has no real zero in t at all; renormalised to σ = 0 it is real-rooted with the arithmetic-progression zero set of §1.4.

---

## 5. QC-d and QC-e numerically: DH, EP5, the characters mod 5, the hybrid control (COMPUTED; CERTIFIED where marked)

Same protocol as §2, with each object's own χ, conductor and root number (`screen2_{chi5,chi5odd,DH,EP5,DH_zetaFE}.json`).
χ₅odd is the odd character mod 5 with χ(2) = i (DH's character; root number ε = 0.85065 + 0.52573i from the Gauss sum, FE
checked against mpmath to 10⁻²⁵, `q1_screen.py`); DH_zetaFE is KT-QC1 v2's hybrid control, DH's coefficients under ζ's χ.

### 5.1 T1–T3 (no archimedean phase): identical verdict for every object

Every object, every scale, every one of T1–T3: **0 zeros on σ = 1/2 (CERTIFIED), full-strip count = (b−a)W/2π ± 1, all zeros
off-axis.** The only object-dependence is where the off-axis zeros sit: ζ and the characters have them in σ ∈ [−2.9, 0.5];
DH reaches σ = 0.646 (T1, 10⁴) and 0.568 (10⁵); EP5 reaches 0.763 (10³), 0.878 (10⁴) and 0.860 (T3, 10⁴). §1.5 decides all of
this by theorem (the support S_{x,y} is not a divisor box), independently of the coefficients, so **T1–T3 cannot separate ζ
from DH or EP5: they fail for all of them at the same step** (support ≠ box), which is not an Euler-product step.

### 5.2 T4/T5 (archimedean phase): the near-line off-axis zeros are where the controls separate

| object | x | full count / expected | real (sign changes) | off-axis total | **off-axis with \|σ − 1/2\| < 1** (σ-range) | far pairs |
|---|---|---|---|---|---|---|
| ζ | 10³ / 10⁴ / 10⁵ / 10⁶ | 137/139, 175/176, 128/128, 101/100 | 81, 119, 92, 76 | 56, 56, 36, 25 | **0, 0, 0, 0** (10³–10⁴ CERT via T5; 10⁵–10⁶ COMPUTED) | yes (x > Q) |
| χ₅ (real even) | 10³ / 10⁴ / 10⁵ / 10⁶ | 107/107, 149/149, 113/113, 89/88 | 107, 143, 109, 87 | 0, 6, 4, 2 | **0, 0, 0, 0** (CERT at 10³, 10⁴) | 0, 6, 4, 2 (x > Q = 5x/2π only by 2π/5) |
| χ₅odd (DH's character) | 10³ / 10⁴ / 10⁵ / 10⁶ | 107, 149, 111, 88 | 107, 143, 107, 86 | 0, 6, 4, 2 | **0, 0, 0, 0** (CERT at 10³, 10⁴) | as χ₅ |
| **DH** | 10³ / 10⁴ / 10⁵ / 10⁶ | 107, 149, 112, 88 | 107, 137, 106, 84 | 0, 12, 6, 4 | **0, 6 (σ ∈ [0.314, 0.686], CERT), 2 (σ = 0.463, 0.537), 2** | 0, 6, 4, 2 |
| **EP5** (degree 2) | 10³ / 10⁴ / 10⁵ / 10⁶ | 211/211, 282/282, 213/213, 171/171 (= N_EP5′·H) | 179, 234, 168 (float; 193 by scan), 157 | 32, 48, 20–45, 14 | **32 (σ ∈ [0.169, 0.831], CERT), 48 (σ ∈ [0.116, 0.884], CERT), 20, 14 (σ ∈ [0.455, 0.874]); T5: 20, 40, 35, 36** | none (χ dominates) |
| DH under ζ's χ (hybrid) | 10³ / 10⁴ / 10⁵ / 10⁶ | 138/139, 173/175, 128/128, 99/100 | 82, 113, 88, 75 | 56, 60, 40, 24 | **0, 0 (6 at −0.471/1.471), 4 (σ ∈ [0.394, 0.606]), 2** | yes, as ζ |

(Labels: 10³ and 10⁴ entries are CERTIFIED (Arb near-box winding = certified sign changes); 10⁵ and 10⁶ entries are COMPUTED,
the sign-change certificate there having been built from an incomplete Newton node list. EP5 at 10⁵: the near-box count 213 is
CERTIFIED, the real count differs between the Newton on-axis list (168) and the Z scan (193); the off-axis number is 20–45.)

Readings.
- **QC-e passes in the only sense available to a screen**: the two characters mod 5, real even and DH's own odd χ(2) = i,
  behave exactly like ζ — no off-axis zero within |σ − 1/2| < 1 in any window, far pairs only where x > Q, real-zero
  count = their own N(T) increment. Twist invariance is visible in the numbers (χ₅ and χ₅odd give the same counts).
- **QC-d, in the only sense available to a screen**: DH (6 and 2 near-line off-axis zeros at 10⁴, 10⁵, CERTIFIED at 10⁴) and
  EP5 (32 of 211 at 10³, CERTIFIED) are the only objects whose RS-type truncations have zeros off the line near it; the
  hybrid control (DH's coefficients under ζ's χ) has them too (4 at 10⁵). The GM mechanism explains it: for ζ and the
  characters, Lemma 1 (§1.3) keeps D₁ zero-free right of 3/4 — the smooth-number sum is a truncated *single* Euler product —
  so |D(s)| = |χ(s)||D̄(1−s)| has no solutions near the line once |χ| < 1; DH's and EP5's smooth sums are truncations of sums of
  two Euler products, which do vanish right of 1/2 (DH's T1 zeros reach σ = 0.65, EP5's 0.88), and each such zero seeds a
  GM-type off-line zero of G. **That is a numerical separation, not a named step**: KT-QC1 v2 QC-d requires the first step
  whose statement is false for DH with all premises true, using the property "the archimedean-free part is multiplicative" —
  and for the sum truncations that property is false for ζ's truncation too (its lift on the simplex does not factorise). The
  property that actually operates here is Lemma 1's lower bound |Π_{p≤y}(1−p^{−s})^{−1}| ≥ Π(1+p^{−σ})^{−1}, which is a
  property of the *untruncated* Euler product (true for ζ, χ₅, false for DH and EP5: witness DH's a(2)a(3) = −κ² ≠ a(6) = 1,
  EP5's a(2) = a(3) = 0 ≠ a(6)/2 = 2, so neither has a product at all). It is LY-1 A's Theorem C mechanism, twist-blind, and
  it says nothing about ζ's zeros: in LY-1's words, "single Euler product vs not".
### 5.3 Q4's box models (the lead's request; `q1_box.py`, `out/box.json`)

Q4's Prop 2 (density_product.md, version of record md5 bc450fee; the same conclusion as bb's QL2 and §1.5) forces a Kurasov–Sarnak
pair's support into a divisor box. Rules fixed before measurement: M = the largest y-smooth integer ≤ T₀/2π, y = ⌊c log(T₀/2π)⌋,
c ∈ {1, 2}; **B1** = the palindromic KS-type box sum B1(s) = Σ_{d|M, d<√M}[a(d)d^{−s} + ε conj(a(d)) M^{1/2−s} d^{s−1}] (+ the
√M term once), whose lift is P(z) + ε z^{α(M)} P̄(1/z), a KS-shaped pair with the *constant* archimedean frequency log M, and
whose real normalisation is Z = Re(ε^{−1/2} M^{it/2} B1(1/2+it)); **B4** = the RS-type sum G = D + εχD̄(1−s) on the same box
(D = Σ_{d|M} a(d) d^{−s}). Whole strips are small here (|σ − 1/2| ≤ 1–2) and were certified entire.

| T₀ (ζ zeros in window) | model | M (y, terms) | full count / N′H | real (CERT) | off-axis (CERT) | vs ζ: nn mean / max | twist / DH / EP5 |
|---|---|---|---|---|---|---|---|
| 10³ (81; Gram 0.22 / 0.66) | B1 | 150 (5, 12) | 80 / 80.7 | 80 | **0** | 0.292 / 0.886 | χ: 80 real, 0 off; DH: 80, 0 off; EP5: 81, 0 off |
| | B4 | 150 (5, 12) | 82 / 80.7 | 82 | **0** | 0.148 / 0.868 | all real for χ, DH, EP5 (their own counts 107, 107, 211) |
| 10⁴ (118; Gram 0.23 / 0.76) | B1 c=1 | 1575 (7, 18) | 117 / 117.3 | 117 | **0** | 0.201 / 0.623 | χ: 0 off; DH: 0 off; **EP5: 42 off** (σ up to 0.92) |
| | B1 c=2 | 1584 (14, 30) | 117 / 117.3 | 117 | **0** | 0.165 / 0.519 | **χ odd: 6 off; DH: 8 off; EP5: 30 off** |
| | B4 c=2 | 1584 (14, 30) | 117 / 117.3 | 117 | **0** | 0.161 / 0.470 | χ: 0; DH: 0; EP5: 32 off |
| 10⁵ (92; Gram 0.26 / 0.75) | B1 c=1 | 15876 (9, 45) | 92 / 92.4 | 92 | **0** | 0.191 / 0.659 | χ: 0 off; DH: 4 off; EP5: 10 off |
| | B1 c=2 | 15912 (19, 48) | 92 / 92.4 | 92 | **0** | 0.207 / 0.625 | χ: 0; DH: 6; EP5: 22 |
| | B4 c=1 / c=2 | 15876 / 15912 | 92 / 92.4 | 92 / 92 | **0 / 0** | 0.193 / 0.638; 0.190 / 0.523 | χ: 0; DH: 4 / 4; EP5: 20 / 24 |
| 10⁶ (76; Gram 0.26 / 0.83) | B1 c=1 | 158760 (11, 120) | 76 / 76.3 | 76 | **0** | 0.364 / 0.977 | χ: 0 off; DH: 0 off; EP5: 20 off |
| | B1 c=2 | 159120 (23, 120) | 76 / 76.3 | 76 | **0** | 0.204 / 0.692 | χ: 0; DH: 4; EP5: 16 |
| | B4 c=1 / c=2 | 158760 / 159120 | 75 / 76.3; 76 / 76.3 | 75 / 76 | **0 / 0** | 0.188 / 0.536; 0.181 / 0.571 | χ: 0; DH: 2 / 4; EP5: 18 / 18 |

Readings.
- **ζ's box models pass the Lee–Yang screen numerically**: in every window B1 and B4 built from ζ's coefficients are
  real-rooted in their whole strip (CERTIFIED: Arb winding = certified sign changes), with exactly ζ's density (W = log M =
  log(T₀/2π)). This is what Q4's Prop 2 and QL1 allow and the simplex forbids, so **the lead's point (b) is confirmed: box
  models pass QC-b where simplex models fail.**
- **And they are no closer to ζ's zeros than the negative control.** The table's maxima are nearest-neighbour (bb did not
  re-check them). B1's zeros sit 0.19–0.36 mean spacings from ζ's, nearest-neighbour maximum 0.52–0.98: the Gram control is
  0.22–0.26 / 0.66–0.83. At T₀ = 10⁶ (120 terms) B1 is *worse* than Gram (0.364 vs 0.257). B4 (the RS phase on the box) reaches
  0.15–0.19 mean, like the simplex T4, with nearest-neighbour maxima 0.47–0.87. **In order (Eq2; `q1_inorder.py`, ζ only):**
  B1 1.527 (10³, 80 model zeros against 81), 0.623 / 0.519 (10⁴, c = 1 / 2), 0.659 / 0.625 (10⁵), 0.823 / 0.692 (10⁶): 0 of 8 under 1/2; B4 0.403 (10³), 0.638 / 0.470 (10⁴), 0.638 / 0.523 (10⁵), 0.536 / 0.571 (10⁶): 2 of 8 under 1/2 (the 10³ value 0.403 replaces the nearest-neighbour 0.868, which an extra model zero had inflated); Gram in order 0.655, 0.757, 0.750, 0.830. The KS pair is real-rooted because it is palindromic with a constant archimedean frequency, not because
  it knows where ζ's zeros are.
- **The controls (QC-d/e) split the wrong way for the design.** The twist χ₅odd keeps B1 real-rooted at c = 1 but breaks it at
  c = 2, T₀ = 10⁴ (6 off-axis, CERTIFIED), DH breaks it at 10⁴ (c=2) and 10⁵, EP5 everywhere from 10⁴. So B1 **is** sensitive to
  the coefficient data (positivity of a(d) keeps ζ's P(z) + z^{α(M)}P(1/z) zero-free on the slice tori; sign changes in a(d) do
  not), and it is sensitive to the twist too: that is twist-dependence of the wrong kind (QC-e wants ζ and L(s, χ) to behave
  alike). A real-rootedness that ζ shares with the all-ones coefficients but not with χ₅odd is a statement about positive
  coefficients, not about L-functions.

### 5.4 The lcm-admissible and AFE regimes of the simplex truncation (Q3's Lemma 1; `q1_box.py`)

Q3's Lemma 1 (theory.md, version of record md5 72985910; stated to me by the lead) says the Lee–Yang / KS shape needs log lcm(supp)
≤ log(t/2π). For S_{1000,6}, lcm = 2⁹·3⁶·5⁴ = 233 280 000, so the edge of that regime is T₀ = 2π·lcm = 1.4657·10⁹; the AFE regime
is x = ⌊√(T₀/2π)⌋. ζ's reference zeros at T > 2·10⁶ are from the numpy Riemann–Siegel main sum (error O(t^{−1/4}); 3 points
checked against mpmath `siegelz` to 3·10⁻³ at 1.47·10⁹ and 6·10⁻³ at 10⁸), elsewhere as in §3. All rows are ζ, simplex support.

| window | model | terms | full-strip count / N′H | real (CERT) | off-axis | vs ζ: nn mean / max | note |
|---|---|---|---|---|---|---|---|
| lcm edge: T₀ = 1.4657·10⁹, H = 10 | T4, x = 10³, y = 6 | 86 | 31 / 30.7 | 31 (Arb winding 31 = certified sign changes 31) | **0** | 0.200 / 0.758 | real-rooted on the whole strip; fails half-spacing |
| same | T1 | 86 | 11 / (H/2π) log x = 11.0 | 0 (§1.5) | 11 | – | as always |
| GM regime x < Q: T₀ = 10⁶, H = 20 | T4, x = 10³, y = 6 | 86 | 37 / 38.1 | 37 (CERT) | **0** | 0.191 / **0.414** | passes half-spacing on this window |
| AFE: T₀ = 10⁶, x = 398, y = 5 | T4 | 60 | 37 / 38.1 | 37 (CERT) | **0** | 0.181 / **0.416** | passes on this window |
| AFE: T₀ = 10⁸, x = 3989, y = 8 | T4 | 244 | 52 / 52.8 | 52 (CERT) | **0** | 0.226 / 1.472 | 52 model zeros against 51 reference zeros: one unmatched zero; the reference is the RS main sum (not certified) |

Readings.
- **For x < Q the far mirror pairs vanish and the RS-type simplex truncation is real-rooted on its whole strip** (CERTIFIED in
  every window tried), with ζ's density (the full-strip count is N′(T)·H, §4). This is Gonek–Montgomery's theorem seen
  numerically (100 % of the zeros of F_N + χF_N(1−s) on the line for N ≤ T^{o(1)}; LY-1 A/map.md :176–186), on a y-smooth
  support. **So QC-b in reading (iii) (a window of the line) is passed by T4 in the regime x < Q, and in reading (ii) (the
  whole line) it holds at least on the windows tried; the lcm-admissible edge is one of them.** It is not a torus statement:
  by LY-1 Cor. D / Thm B the same holds for every twist, and §5.2 shows χ₅, χ₅odd behave identically.
- **In that regime the model does not approximate ζ.** The error is 0.18–0.23 spacings on average, with nearest-neighbour
  maxima 0.41–0.76 (the table; bb did not re-check these) and in-order maxima (Eq2; `q1_inorder.py`) 0.758, 0.560, 0.416, 0.589 (lcm edge; x = 1000 at T = 10⁶; AFE 398; AFE 3989; Gram in order there 0.845, 0.650, 0.650, 0.845) (Gram,
  the archimedean phase alone, gives 0.22–0.26 / 0.65–0.83 in §3): the primes p ≤ 5 or 7 move the Gram-like zeros a little toward
  ζ's, and no more. The half-spacing criterion in its in-order form is met on one of the four short windows (0.416, AFE x = 398) and missed on the other three (0.560 at x = 1000, T = 10⁶, where the nearest-neighbour 0.414 was an artefact; 0.758 at the lcm edge; 0.589 at AFE x = 3989); QL4's mechanism (the part of S(t)
  from primes > y) sets the floor at ≈ 0.15–0.2 spacings for
  y ≈ log x, and the lcm-admissible regime makes y even smaller relative to T (y = 6 at T = 1.5·10⁹). The two regimes of Q3's
  Lemma 1 — Lee–Yang shape (log lcm ≤ log(t/2π)) and approximation of ζ (N ≈ √(t/2π), where the RS ceiling of §3 reaches 0.01
  spacings) — are indeed disjoint here by a factor x^{π(y)}/√x in the admissible heights, and nothing in the screen bridges them.

- **G control (ζ·Z_fake(3^{−s}))** was not run: Q1 is numerical and G's data enter a y-smooth truncation only through its
  coefficients at powers of 3 (a(3^k) ≍ 3^k, Ramanujan broken); G's T4 would then have D₁ dominated by the 3-part and
  Lemma 1 fails at σ = 1 for it. Recorded as not run.

---

## 6. Verdict and the stop rule

Against KT-QC1 v2 (PLAN.md Addendum 1), for the candidate models M = {T1, …, T6, B1, B4} on the Kronecker line:

- **QC-0 (conclusion and reach).** No track-Q1 model states a theorem about ζ; the screen measures. Nothing PROVED about M_x → ζ:
  the measured convergence is to Gram-level accuracy (0.15–0.36 spacings) and does not improve with x. Not passed (nothing to pass).
- **QC-a (non-circular, not fitted).** Passed by construction: every M is defined from a(n) on S_{x,y} or Div(M) and from χ; no
  zero list enters any model; x(T), y(T), weights and mollifier were fixed by stated rules before the measurements (rule A: T = x,
  y = ⌊c log x⌋; rule B: T = 2πx; box rule: M = largest y-smooth ≤ T/2π); the GHK zero factor was used only to measure (§3).
- **QC-b (Lee–Yang, with a named reading).**
  - (i) multivariate Lee–Yang on the prime torus: FAILS for T1–T5 at every scale (every off-axis zero of D is a point of the
    amoeba on the ray, §1.1; T1–T3 by theorem §1.5), and for T6 in the σ = 1/2 normalisation. Holds for the box models in the
    one-variable-factor sense only for the product comb (§1.4), which is not ζ.
  - (ii) real-rootedness on the whole Kronecker line: FAILS for T1–T3 (theorem), FAILS for T4/T5 at T = x (far mirror pairs,
    CERTIFIED witnesses), holds on the windows tried for T4 at x < Q and for B1/B4 for ζ (CERTIFIED) — twist-invariant where it
    holds (χ₅, χ₅odd), as LY-1 Cor. D says, and in Thm C's regime (y ≤ 13 against log(t/2π) ≥ 7), where LY-1 records that the
    model does not approach ζ; QC-c below measures how far.
  - (iii) a window of the line: PASSES for T4 at x < Q and for the box models (CERTIFIED), with the caveat KT-QC1 v2 attaches
    (the quasicrystal half is dropped; the uniform-in-scale form is RH-equivalent).
- **QC-c (it is ζ, matched-zero error below half the spacing on the window; matching in order per Eq2, Addendum 3).** The
  letter is met on short windows by a thin margin, and no scale family passes on every window tested. In-order maxima (§3):
  T4 at y = ⌊log x⌋ 0.375–0.506 with 2.28 at x = 10⁴ (5 of 7 windows under 1/2); y = ⌊2 log x⌋ 0.380–0.465 with 2.33, 2.40 at
  10⁴, 5·10⁴ (5 of 7); y = ⌊3 log x⌋ 0.407–0.478 with 3.23, 2.27 at 10⁴, 10⁵ (5 of 7); every family fails at x = 10⁴ through
  surplus zeros. T4 at x < Q (in order): 0.758, 0.560, 0.416, 0.589 (1 of 4 under 1/2); box models (in order, ζ): B4 0.40–0.64 (2 of 8 under 1/2), B1 0.52–1.53 (0 of 8). The negative control
  fails as required (0.655–1.034 in order), so the test discriminates, but the accuracy is Gram-plus-a-few-primes: the best
  primes-only model (T4, y = ⌊3 log x⌋, T = 10⁶) reaches 0.124 mean / 0.431 max against the RS main sum's 0.012 / 0.069 where
  the RS count is complete, and the mean error worsens with x at fixed y/log x. |N − N_M| is a diagnostic only (Eq2): max 1–2 at
  y = ⌊log x⌋, up to 5 at y = ⌊3 log x⌋ (§3). QL4's trend (worse with x at log y = o(log T)) is seen directly (§3). **Verdict for
  QC-c: not passed as a family; passed by a thin margin (under 0.13 spacing) on 5 of 7 windows per family; nothing here
  converges to ζ.**
- **QC-d (product step, named, non-vacuous, same regime).** Not met. The property "the archimedean-free part is multiplicative"
  is false for every simplex truncation including ζ's (its lift does not factorise), and true only for T6, whose zeros are combs.
  The separation that the screen does show (DH, EP5 have near-line off-axis zeros; ζ and the characters do not) comes from
  Lemma 1, a bound on the untruncated single Euler product (false for DH: a(2)a(3) = −κ² ≠ a(6) = 1; for EP5: a(2) = a(3) = 0,
  a(6)/2 = 2), i.e. LY-1 A's Theorem C, in the regime where the model is Gram-like (QC-c at 0.18–0.23 mean spacings). G was
  not run (§5.2).
- **QC-e (pair test with DH's character).** Passed in the screen's sense for T4/T5 (χ₅odd behaves as ζ at every scale, DH does not,
  CERTIFIED at 10³–10⁴); failed by the box model B1, which separates ζ from χ₅odd at M = 1584 (6 off-axis for the twist, 0 for ζ).
- **QC-f.** Run here: KT43 (the models' real-rootedness, where it holds, is the restatement class (c)/(d): twist-invariant and
  held by the Gram control and the box comb); KT40 (the GM ζ₃ zero 0.762805 + 1020.288i is a T4-type off-line zero of the full
  support {1, 2, 3}, consistent with the y-smooth T4 findings: with support S_{1000,6} the near-line off-axis zeros are absent
  because Lemma 1 holds, with support {1, 2, 3} at that height the AFE condition N ≤ √Q holds and Thm B applies); KT39 not
  applicable (no real-support circularity is used). LY-1 gate :49–51: every positivity used here is translation-invariant on the
  torus; the only position-sensitive object is the archimedean phase θ(t), and it is what carries the density and the Gram-level
  match. Nothing added beyond LY-1 and WALL-6 except the y-smooth and box/simplex specifics.

**Stop rule (QK9), clause 1:** no primes-only truncation on the simplex passes the stage-0 screen (T1–T3 by theorem and
CERTIFIED reproduction; T4/T5 fail the whole-line reading at T = x by CERTIFIED far witnesses and pass only in the Gram-like
regime x < Q). **Clause 2:** it fires through QC-0 (no candidate states a conclusion for ζ or anything PROVED about M_x → ζ; the
measured accuracy is Gram-level and does not improve with x), and because no family passes QC-b(iii) and QC-c together on every
window tested (the QC-b passes — box models, T4 at x < Q — meet QC-c's letter on isolated short windows only, by margins under
0.1 spacing, and B1 never). **The stop rule fires on both clauses.** The calibration set (CORE.md :40–44) is not passed by anything
here, since no mechanism exists to run on it; the default verdict NO stands. This is a stage-0 negative; it says nothing about RH.

## 7. What is not established

- CERTIFIED means Arb ball enclosures at 160 bits in `q1_arb.py`, with the standard argument-principle certificate (each
  contour sub-segment's enclosure excludes 0). The certificates were checked in-session only; nobody has re-run them. Where the
  Arb contour passed too close to a zero the certificate is marked "?" / COMPUTED and the double-precision count stands.
- At x ≥ 10⁵ the Newton zero lists are incomplete (58–94 % of the counted zeros), so the σ-ranges there describe the zeros found,
  not all of them; the counts, the "no zero on the line" statements and the sign-change counts do not depend on Newton. The
  sign-change certificates at 10⁵–10⁶ were built from the incomplete Newton node list and give lower bounds only; those rows are
  COMPUTED. `q1_certify_sc.py` is the post-pass that would complete them; it was not run before submission.
- ζ's reference zeros above 2·10⁶ are from the numpy Riemann–Siegel main sum (error O(t^{−1/4})), cross-checked at three points
  only; the 10⁸ window has one unmatched zero (52 model zeros vs 51 reference), which may be a reference miss.
- Lemma 1 (§1.3) uses tails summed to 10¹³ plus a crude bound Ψ(t, y) ≤ Π_p(1 + log t/log p) on the remainder (COMPUTED inputs,
  elementary argument). The density formulas of §4 are elementary and checked numerically; not written out as proofs.
- §1.5's proof of QL2's statement is mine; bb's is unrefereed; neither has been read back by another session.
- The G control (ζ·Z_fake(3^{−s})), EPQ2, TW and the FE-less fakes were not run. KT38 was not run (no quasicrystal theorem is applied
  to ζ here). The real-rootedness of ζ's B1 for all M, and of T4 for all x < Q, is COMPUTED on windows, not PROVED (for T4 it is
  Gonek–Montgomery's theorem in the regime N ≤ T^{o(1)}, CITED-ABS via LY-1 A; the y-smooth version is not in the literature I read).
- Q3's Lemma 1 (theory.md 72985910) and Q4's Prop 2 (density_product.md bc450fee) are cited as stated to me by the lead
  (CITED-SECOND); I did not read theory.md or density_product.md.
- Two error measures appear: nearest-neighbour (the tables of §3, §5.3, §5.4; a lower bound for any matching, blind to surplus
  zeros) and in-order matched (Eq2, Addendum 3; the QC-c measure; §3's in-order table, §5.3, §5.4, §6). Where only one is given it
  is labelled. The in-order values for the QC-c windows are bb's, reproduced by `q1_inorder.py` on all 35 entries of the seven QC-c windows (Gram, RS main sum, T4 at c = 1, 2, 3; identical to three decimals, no differences); those for the
  box models and the x < Q windows are mine alone (ζ only; bb did not re-check them).
- The sensitivity run y = ⌊2 log x⌋ is PARTIAL (10⁶ T4/T5 missing); to be appended as a dated addendum with a pre-edit copy.
- Nothing about ζ's zeros. Nothing here is progress on RH.

## 8. Reproduce

```sh
cd qc1/Q1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for o in zeta chi5 chi5odd DH EP5 DH_zetaFE; do /usr/bin/python3 q1_run2.py $o > out/run2_$o.stdout; done  # 1-3 h each, one core
/usr/bin/python3 q1_run2.py zeta 2 > out/run2_zeta_y2.stdout      # sensitivity run (PARTIAL at submission)
/usr/bin/python3 q1_qcc.py > out/qcc.stdout                        # QC-c, ~15 min
/usr/bin/python3 q1_box.py > out/box.stdout                        # box models and regimes, ~1 h
/usr/bin/python3 q1_tables.py                                      # the tables of this memo from out/*.json
```
`q1_run.py` (v1, near-box only) and `out/attempt*/` are the superseded first passes, kept for the record.

## Revision 1 (2026-10-17, after bb's REVIEW_Q1.md 7d3a75c3, items Q1-B1–B3, relayed by the lead)

Pre-edit copy `out/screen_pre_rev1.md` (md5 f03f7774). Changes: §0 items 2–4 and §3 (QC-c restated: the max-error letter is met
on short windows by a thin margin, 4 of 7 windows at y = ⌊log x⌋, all 7 at y = ⌊2 log x⌋, B4 once, T4 at x < Q twice; no scale
family passes on every window tested; accuracy is Gram-plus-a-few-primes against the RS main-sum ceiling 0.01–0.07; every
"fails in every window" removed); §3 pointwise count restated against |ΔN| ≤ 1 (bb's own "below 1/2" parenthetical is being
corrected by erratum), with the 10–15 % identified as the mean displacement; §6 QC-c and the stop rule's clause 2 (now through
QC-0 and the absence of a family passing QC-b(iii) and QC-c on every window, not through "QC-c fails everywhere"); the
"|σ − 1/2| < 1.4" statements scoped to y = ⌊log x⌋, with the y = ⌊2 log x⌋ values 1.08–1.34 given (§0, §2.1); Q3 cited at
72985910 and Q4 at bc450fee (versions of record); "matched" error identified as nearest-neighbour, not bijective (§3, §5.4, §7).
Numbers and certificates unchanged. The zeta_y2 addendum is separate and still pending.

## Revision 2 (2026-10-18, after bb's delta check REVIEW_Q1.md b5685c2b, item Q1-B4 and W5–W7, relayed by the lead; erratum Eq2 =
PLAN.md Addendum 3)

Pre-edit copy `out/screen_pre_rev2.md` (md5 cdcd5a5a). Changes: QC-c's matched-zero error is now the IN-ORDER error of Eq2
(n-th model zero to n-th ζ zero, best fixed offset, margin 4 outside the window), computed by `q1_inorder.py` (`out/inorder.json`),
which reproduces bb's inorder.py / inorder_mp.py on all 35 entries of the seven QC-c windows to three decimals; §3 gets the
in-order table, and §0 item 3, §3's reading and §6's QC-c are restated on it: each T4 family passes 5 of 7 windows, every family
fails at x = 10⁴ through surplus zeros, "except the c = 2 family" is gone (its nearest-neighbour "all 7" was an artefact: 2.33 and
2.40 in order), the 0.597 at 5·10⁴ was an edge artefact (0.447 in order), so y = ⌊log x⌋ passes 5 of 7 (W7). In-order values
added for the box models (B4 2 of 8, B1 0 of 8) and the x < Q windows (1 of 4; the 0.414 at x = 1000, T = 10⁶ was an artefact,
0.560 in order), computed by me alone and labelled so; the nearest-neighbour tables are kept and labelled (§0, §5.3, §5.4, §6).
The RS main-sum "ceiling 0.01–0.07" is scoped to the windows where its scan finds every zero; where it misses 2–6 zeros its
in-order error is 2.3–4.1 (W6; §0, §3). |N − N_M| is presented as a diagnostic only (Eq2), scoped to y = ⌊log x⌋ (max 1, 2, 1, 1,
1, 1, 1), with 3 at c = 2 and 5 at c = 3 (W5; §3, §6). §3's "same or larger errors" and §7's nearest-neighbour note replaced by what
in-order matching gives. Eq2 (Addendum 3) cited wherever the "below 1/2" parenthetical or Eq1 appeared. Numbers of §2, §4, §5.1,
§5.2 and all certificates unchanged.
System python 3.9 with numpy 1.23, scipy 1.13, mpmath 1.3, python-flint 0.6.0. No Lean, no git, no file outside
`qc1/Q1/` written.

## Addendum (2026-10-18): the sensitivity run y = ⌊2 log x⌋ completed (`screen2_zeta_y2.json|log`, DONE 00:44)

Pre-edit copy `out/screen_pre_add_y2.md` (md5 8dd2d1d7, the recorded version). Nothing above this addendum is changed. Labels
as in §2.1. The rows §2.1's PARTIAL paragraph listed as missing were x = 10⁶, T4 and T5 (y = 27, primes ≤ 23; 11 654 and 9 659
terms; window [10⁶, 10⁶ + 40]).

| T | full-strip count / (b−a)W/2π (parts) | near box [−1, 2] | real zeros | off-axis | certificates |
|---|---|---|---|---|---|
| T4 | 98 / 99.7 (left 11, centre 76, right 11) | 76 (COMPUTED; Arb contour hit a zero, 154 409 evals) | 76 sign changes of Z (float scan; COMPUTED) | 22, all outside [−1, 2] (\|σ − 1/2\| ≥ 1.5); **0 inside [−1, 2]** (COMPUTED) | none of the three could be certified: the sign-change certificate was built from the Newton node list, which found 12 of the 76 real zeros, so its value 4 is a lower bound only |
| T5 | 100 / 99.7 (12, 76, 12) | **76 CERT** (Arb winding) | 76 sign changes of Z (float scan; COMPUTED) | 24, all outside [−1, 2]; **0 inside [−1, 2]** (COMPUTED) | near-box count CERT; the log's "sign changes of Z = 4, near-line off-axis (certified) = 72" is the same node-list artefact (11 of 76 real zeros in the Newton list): 4 is a certified LOWER bound on the real zeros, 72 is NOT a certified off-axis count; the float scan gives 76 real = 76 in the box |

The same artefact affects the main run's 10⁵–10⁶ T4/T5 rows and is why §2.1 labels them COMPUTED (§7, second bullet);
`q1_certify_sc.py` is the post-pass that would rebuild the node list from the Z scan, still not run.

**Do these rows change anything?** No. §2.1: at x = 10⁶ the y = ⌊2 log x⌋ truncations behave exactly as at y = ⌊log x⌋ — every
off-axis zero is a far mirror pair (|σ − 1/2| ≥ 1.5; the 11 + 11 and 12 + 12 outside the near box), none inside [−1, 2], the
full-strip counts match (H/2π)(W + log(x/Q)) = 99.7 to within 2, and the real count equals the near-box count. The scoped
statement "at y = ⌊2 log x⌋ the nearest off-axis zeros sit at |σ − 1/2| = 1.08–1.34" (§0, §2.1) stands, those values coming from
x ≤ 10⁵; at 10⁶ the nearest is ≥ 1.5. §6: QC-b readings (i), (ii) unchanged (whole-line real-rootedness still fails at T = x
through the far pairs; near-line real-rootedness holds); QC-c was not measured on this run (the QC-c comparison for y = ⌊2 log x⌋
at 10⁶ is already in §3, in order 0.380). The verdict and the stop rule are unchanged. The PARTIAL label in §2.1 is superseded
by this addendum; the y = ⌊2 log x⌋ run is now complete at all four scales.
