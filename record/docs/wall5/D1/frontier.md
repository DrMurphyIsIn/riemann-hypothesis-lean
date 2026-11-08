# WALL-5 / D1: the θ–β frontier for Beurling systems

2026-10-15. Track D1 of WALL-5. All AI work, not yet reviewed by bb. **conjecture1_proved = False. Nothing here is
progress on RH.** Wherever a statement would bear on ζ itself, it is about construction *methods* for fake objects,
never about ζ.

Labels follow the WALL-3 rules: PROVED, COMPUTED (script), ARB, CITED-READ, CITED-ABS, FROM MEMORY, CONJECTURED,
SPECULATIVE, HEURISTIC. "PROVED (sketch)" means every step is written below at the level a referee could check, but
not line by line. Arb certification of the few numbers that matter is requested in `T_REQUEST.md`. No verdict waits on
it.

## 0. The short version

The work went in four directions, and the result surprised me in two places.

**(a) N2 is right, and the lead's later "pointwise is stricter" correction is not.** For the twist
ζ_TW = ζ(s)/(ζ(s+1−ρ0)ζ(s+1−ρ̄0)), where ζ has no zeros right of η, the mean-square exponent is *exactly*
θ_ms = β0 − 1 + η. I prove both the upper bound and a matching Ω-bound (for γ0 outside a countable set). The
pointwise bound I can prove is θ_pw ≤ 1/(3 − 2(β0−1+η)). Its feasible β0-window is narrower, but it closes at
**exactly the same η = 3/4**. The reason is that at the edge θ → 1/2, and there pointwise and mean square coincide.
- In η, the constructive threshold is therefore 3/4 for both. What is strictly worse pointwise is the smallest
  reachable θ: 0.382 under RH, rising to 1/2 as η → 3/4.
- The project's 7/8 and Liu's 0.874957 give nothing with θ < 1/2. Vinogradov–Korobov gives nothing at all.
- I also tested the mechanism numerically, by twisting a base whose "η" I planted myself. The predicted pole term
  appears in N − Ax with fitted coefficient 1.00–1.13 against 0.00–0.09 in every control (§A.4).

**(b) The continuous construction is trivial, as the lead's N8 already found.** I confirm N8 independently, and N3's
"vertical growth is the obstruction" is refuted. For a single planted pair there is no vertical growth at all:
ζ_Π → 1 on every vertical line. The Volterra computation of N at β0 = 0.70 shows N − Ax − ζ_Π(0) shrinking to 1e−4
at x = 2·10^9.
- Broucke's (1+θ)/2 is a *density* line. It is not a limit on individual zeros, in the continuous world or anywhere.
- I add one strengthening: an **atomic** system with locally finite support and *real* weights does the same at θ = 0.
  So "discrete support" alone forbids nothing; what matters is how sparse the support is (§B.3).

**(c) GO for a method obstruction; existence is OPEN.** Prop D (§D.1) is a coefficient-energy inequality that makes
B's two heuristic barriers rigorous for every "controlled-ratio" construction:
- real weights on a support of exponent κ: β0 ≤ σ + κ/2;
- integer perturbations: β0 ≤ 2σ.

Integer controlled constructions therefore need θ > 1/3, and this is sharp in mean square: BDR's prime deletion (§D.4,
verified independently) attains β0 = 2σ under QRH(1 − α/2). Prop D is a method obstruction, not a non-existence theorem.
ζ itself escapes the corresponding x^{1/2} floor through its zero cloud, and the same escape route is open in
principle here.

**(d) Beurling-RH(θ) is OPEN for integer-multiplicity systems, conditional on the literature check of §G.** That check READ Neamah–Hilberdink, BDR, Broucke–Vindas and Broucke 2409.10051. Hilberdink JNT 2005 and the 2025 Correction to Hilberdink 2010 have since been READ (by bb and D1; verdict unchanged). The 2010 original (whose Thm 1 is restated in the Correction) and Diamond–Zhang ch. 17 are NOT READ. The Diamond–Zhang ch. 17 system would refute the conjecture if its β0 < 1/2 (KT36). It is FALSE for real-weight atomic systems (§B.3). For
real weights on an integer support, twists are *extremal among controlled constructions* (Prop D with κ = 1, attained
by TW in mean square under RH). Any counterexample must "un-vanish" a power proportion of the base's zeros (§D.3).

## A. The rigorous tradeoff for ζ_TW

### A.0 Set-up and inputs

ζ_TW(s) = ζ(s)·G(s)·C(s), where:
- G = 1/(ζ(s+1−ρ0)ζ(s+1−ρ̄0));
- C is B's finite small-prime correction, analytic and zero-free on Re s > β0 − 1 and bounded on Re s ≥ β0 − 1 + δ;
- E(x) = N(x) − Ax, and Ê(s) = ζ_TW(s)/s − A/(s−1) = ∫_1^∞ E(x)x^{−s−1}dx for Re s > 1.

The hypothesis is **QRH(η)**: ζ(w) ≠ 0 for Re w > η. Write σ1 := η + β0 − 1.

These are the vertical-growth inputs, each stated exactly once:
- **(V1) mean square of ζ, unconditional.** ∫_T^{2T}|ζ(σ+it)|²dt ≪ T^{max(1, 2−2σ)} log T, uniformly for σ in compacts
  of (0, 1). (Hardy–Littlewood for σ > 1/2; the functional equation for σ < 1/2. Titchmarsh ch. 7, FROM MEMORY.)
- **(V2) first moment, unconditional.** ∫_T^{2T}|ζ(σ+it)|dt ≪ T^{1+max(0, 1/2−σ)+ε}. This follows from the functional
  equation |ζ(σ+it)| ≍ |t|^{1/2−σ}|ζ(1−σ+it)| together with Cauchy–Schwarz and (V1) at 1−σ ≥ 1/2. PROVED (standard).
- **(V3) growth of 1/ζ under QRH(η).** |1/ζ(w)| ≪_δ |t|^ε on Re w ≥ η + δ. PROVED (standard sketch):
  - log ζ is analytic on Re w > η, and Re log ζ = log|ζ| ≤ A log t there.
  - Borel–Carathéodory on discs centred at 2+it gives |log ζ| ≪ log t on Re w ≥ η + δ/2.
  - Hadamard's three circles between Re w = η + δ/2 (where the bound is log t) and Re w = 1 + δ (where it is O(1))
    give log ζ = o(log t) on Re w ≥ η + δ.
  - Under RH this is Titchmarsh's (log t)^{2−2σ+ε} (FROM MEMORY).
- **(V3-VK) the classical, unconditional input.** In the VK region σ ≥ 1 − c(log t)^{−2/3}(log log t)^{−1/3}, one has
  1/ζ ≪ (log t)^{2/3}(log log t)^{1/3}. FROM MEMORY.
- **Convexity (for comparison only).** μ(σ) = (1−σ)/2 on [0, 1]. Used pointwise in place of (V2), it gives a worse
  bound (A.2).
- **Lindelöf is never needed.** B's (iii-c) invoked Lindelöf (from RH), but (V2) gives the same exponent
  unconditionally. Lindelöf would only replace a first-moment bound by a pointwise one with the same exponent.

### A.1 Mean square: θ_ms = max(σ1, 0), exactly (PROVED)

**Upper bound.**
- Under QRH(η), Ê is analytic on Re s > σ1. The poles of G are at ρ' − 1 + ρ0 and ρ' − 1 + ρ̄0, with Re ≤ σ1; C is
  regular there.
- On Re s = σ ∈ (max(σ1,0), 1), (V1) and (V3) give ∫_T^{2T}|Ê|² ≪ T^{max(1,2−2σ)−2+ε}, which is summable over dyadic
  T exactly when σ > 0.
- The bound is uniform for σ' ≥ σ, so Paley–Wiener/Plancherel gives ∫_1^∞|E|²x^{−2σ−1}dx < ∞, hence
  ∫_X^{2X}|E|² ≪ X^{1+2σ}.

**Lower bound.**
- If ∫|E|²x^{−2σ−1} < ∞, Cauchy–Schwarz makes Ê(s) = ∫E x^{−s−1} absolutely convergent on Re s > σ, so Ê is analytic
  there. Hence θ_ms ≥ sup Re of the genuine singularities of Ê.
- The candidate poles s* = ρ' + ρ0 − 1 have real parts approaching σ1 by the definition of η (as the sup).
- A pole is cancelled only if ζ(s*) = 0 (C has no zeros, and the other denominator factor only raises the order).
  So it is cancelled only if ρ' + ρ0 − 1 is itself a zero of ζ. For fixed β0 and ρ', that happens for at most
  countably many γ0, and there are countably many ρ'. So for γ0 outside a countable set the poles are genuine.
- θ_ms ≥ 0 holds trivially, because E jumps by a(n) ≍ 1.

So **θ_ms = max(β0 − 1 + η_true, 0)**, where η_true = sup Re of ζ's zeros. This is unconditional as an identity. What
needs a hypothesis is *proving* it is small.

The planted zero is unconditional. ζ_TW(ρ0) = 0 because G has a simple zero there: 1/ζ(w) vanishes at w = 1, and
ζ(1+2iγ0) ≠ 0 (PROVED). B labelled this "under RH", but RH is only needed for "simple, and the only off-line pair".

### A.2 Pointwise (PROVED; method: Perron with (V2))

Truncated Perron (a(n) ≪ n^ε), shifted to Re s = σ1 + δ:
- the vertical integral is ≪ x^{σ1}∫_1^T|ζ(σ1+it)|t^{ε−1}dt ≪ x^{σ1}T^{1/2−σ1+ε}, by (V2) and (V3);
- the horizontal segments are handled by choosing T in [T0, 2T0] where ζ is small on average, again by (V2);
- the truncation error is x^{1+ε}/T.

Balancing these gives:

  θ_pw ≤ 1/(3 − 2σ1)  if σ1 ≤ 1/2,   θ_pw ≤ σ1 + ε  if σ1 ≥ 1/2.

With σ1 = β0 − 1/2 (RH) this is B's 1/(4 − 2β0), now without Lindelöf. A smoothed Perron combined with the
monotonicity of N gives the same exponent. With convexity in place of (V2) one gets (1+σ1)/(3−σ1): 0.509 > 1/2 at
β0 = 0.85 (COMPUTED, `frontier.py`).

### A.3 The windows, and N2 (PROVED, elementary; COMPUTED check in `out/frontier.txt`)

"θ < 1/2 and a zero beyond (1+θ)/2" holds in the following windows.

**Mean square.** The window is η < β0 < 3/2 − η, which is non-empty iff η < 3/4. **N2 is CONFIRMED.**

**Pointwise.** The condition is (2β0 − 1)(5 − 2η − 2β0) > 1 with β0 < 3/2 − η, i.e.

  b_−(η) < β0 < 3/2 − η,   b_−(η) = (3 − η − √((1−η)(3−η)))/2,

which is non-empty iff η < √((1−η)(3−η)) ⇔ **η < 3/4**. The edge is the same: as β0 → 3/2 − η, σ1 → 1/2, θ_pw → 1/2,
and the line → 3/4.

So the lead's update ("the true constructive threshold is STRICTER") is **refuted in η**. It is right only about the
range of θ that can be reached:

| η | mean-square window | pointwise window | smallest θ_ms | smallest θ_pw |
|---|---|---|---|---|
| 1/2 (RH) | (0.5, 1) | (0.6910, 1) | → 0 | 0.3820 = (3−√5)/2 |
| 0.6 | (0.6, 0.9) | (0.7101, 0.9) | → 0.2 | 0.4202 |
| 0.7 | (0.7, 0.8) | (0.7347, 0.8) | → 0.4 | 0.4693 |
| 0.74 | (0.74, 0.76) | (0.7467, 0.76) | → 0.48 | 0.4934 |
| ≥ 3/4 | empty | empty | | |

The evaluations the PLAN asked for:
- **η = 7/8** (the project's replay; unrefereed, so conditional on it), **and η = 0.874957** (Liu; unrefereed
  preprint, conditional on it): both windows are empty.
  - TW still gives zeros beyond the line for β0 ∈ (η, 1), but with θ_ms = θ_pw ≤ β0 − 1 + η ∈ (0.75, 0.875).
  - That is θ > 1/2 territory, already occupied by DMV and by Broucke's Thm 6.3 (CITED-READ, 2409.10051 §6.1).
- **Classical VK** (FROM MEMORY): there is no fixed η < 1. With (V3-VK), Ê is analytic left of Re s = β0 by
  c(log t)^{−2/3−}, so N_TW = Ax + O(x^{β0}exp(−c(log x)^{3/5−})). The provable θ is β0, the line (1+β0)/2 exceeds β0,
  and **nothing** follows.
- **What survives unconditionally** is B's dichotomy, now sharpened (PROVED, given A.1 and A.2):
  - if η_true < 3/4, TW with β0 in the window works;
  - if η_true ≥ 3/4, then ζ itself (θ = 0) has a zero beyond 1/2. So does TW with any β0 < 3/2 − η_true, through ζ's
    own zeros, which TW inherits.
  - This is non-constructive and cannot be used as a calibration object.

**Is the 3/4 the same as F2's frontal target HT(3/4)? Structural in origin; not an equivalence.** HT(3/4) is
N(σ,T) ≪ T^ε for σ > 3/4 (wall2/F2/ladder.md, CITED-READ).
- In both places 3/4 = (1+θ*)/2 with θ* = 1/2, the square-root exponent:
  - here, 1/2 is the edge of the KT14 target class, chosen because random discretisation and Broucke's Thm 6.3 make
    θ ≥ 1/2 cheap;
  - in F2, it is the Halász–Montgomery off-diagonal N^{1/2} (FROM MEMORY, as F2 says).
- Logically, η < 3/4 (zero-free) ⇒ HT(3/4) trivially, but HT(3/4) does **not** imply TW-feasibility. TW's Ω-bound is
  triggered by a *single* zero beyond 3/4, while HT(3/4) allows T^ε of them.
- So D1's threshold is the zero-free strengthening of F2's density target. Building TW from HT(3/4) is a bug (KT32).

### A.4 COMPUTED test of the mechanism with a base whose η is known

The claim "θ_ms = β0 − 1 + η, driven by the base's zeros shifted by ρ0 − 1" can be tested directly. I twist a base Q
whose off-line zero I planted myself: Q = TW(ρ1), so η_Q = β1 (under RH for ζ, which here only places the background
poles). The object is

  ζ_P = Q(s)/(Q(s+1−ρ0)Q(s+1−ρ̄0)).

It has a closed form in ζ (`iterated.py` docstring). Its leading poles are four *explicit* simple poles at
ρ0^{(±)} + ρ1^{(±)} − 1, all on Re s = β0 + β1 − 1. The prediction for N − Ax is the sum of their residue terms, with
no fitted parameter.

The prime weights are ≥ 1 − 2r0 − 2r1 − 4r0r1 > 0 for p ≥ x1, and all coefficients come out positive.

Error hunt (`errhunt.py` → `out/errhunt.txt`):
- a∗μ = δ to 2e−16 for n ≤ 2·10^5;
- local coefficients agree with an mpmath series to 1e−15;
- the closed form agrees with the Euler product to 1.8e−8 (the tail size);
- the α1 = 0 case reproduces B's TW sieve to 2e−16.

Sieve to 10^9, exact residues, BLAS pinned to one thread, two lanes, swap stayed at 0 (`runall.sh`, `summary.py` →
`out/summary.txt`). The projection test (`projection.py` → `out/projection.txt`) fits E(n) on the prediction, with
weight n^{−2Re s1}, over n ≥ 2^20, 2^25 and 2^28. The fitted coefficient k should be 1 for ITW and 0 for every control,
since the controls carry the same prediction vector but no η-pole.

| object | β0, β1 | k (n ≥ 2^20 / 2^25 / 2^28) |
|---|---|---|
| ITW | 0.75, 0.70 | **1.014 / 1.003 / 1.088** |
| C1 (base ζ) | 0.75, — | 0.001 / −0.005 / 0.011 |
| C2 (random base phases), seeds 1 and 2 | 0.75, 0.70 | 0.020–0.083 |
| ITW | 0.80, 0.80 | **1.094 / 1.096 / 1.131** |
| C1, C2 ×2 | 0.80 | 0.044–0.087 |

**Reading.**
- The η-pole term is present, at its predicted amplitude, only when the base has the zero. That is the N2 mechanism,
  observed.
- **Honest flag 1.** At 10^9 the pole term is *not dominant* in configuration I. Its amplitude is 0.037x^{0.45},
  against a background of the ζ-zero poles at Re 0.25/0.20 plus the small-prime factor. Raw sup/RMS slopes therefore do
  *not* separate ITW (0.351) from C1 (0.333) or C2 (0.32–0.35); the residual after projection is still 1.6× the
  prediction's size.
- **Honest flag 2.** Configuration II has x1 = 2861 and is pre-asymptotic. Its C1 shows slope 0.55 against the
  theoretical 0.30, the same small-prime effect B saw at β0 = 0.95.
- So the evidence is the *projection*, not the exponents. Single-run slopes are not evidence, as bb's lesson says.
- M_P carries the zero in every planted run (slope 0.74–0.79) and not in C3, where both phases are random (0.514 and
  0.516; M/x^{0.75} = 0.003).

## B. The continuous construction (part b)

### B.1 Closed form, singularities and zeros (PROVED; COMPUTED independently in `continuous.py`)

dΠ = (1 − 2u^{β0−1}cos(γ0 log u))du/log u on [u0, ∞), with u0 ≥ 2^{1/(1−β0)} so that dΠ ≥ 0. Truncating at u0 is
the compact-support fix. With v0 = log u0:

  log ζ_Π(s) = E1((s−1)v0) − E1((s−ρ0)v0) − E1((s−ρ̄0)v0),
  ζ_Π'/ζ_Π(s) = −e^{−(s−1)v0}/(s−1) + e^{−(s−ρ0)v0}/(s−ρ0) + e^{−(s−ρ̄0)v0}/(s−ρ̄0).

The logarithmic derivative is meromorphic with simple poles only at 1, ρ0 and ρ̄0, with residues −1, +1, +1. So
**N1 holds**: s = 1 is the only singularity, and the planted pair are the only zeros, both simple.

Checks against `out/continuous.txt`:
- closed form vs direct quadrature: 2e−30 at s = 2+3i (1e−7 to 1e−9 near Re s = 1, which is quadrature error);
- formula vs numerical derivative: ≤ 2e−27;
- contour count on [0.3,3]×[1,300]: 1.000000.

This is the lead's N8, and it agrees with bb's in-session check, including A = 0.12201 at (0.85, 103).

### B.2 Achievable θ: no vertical growth; N = Ax + ζ_Π(0) + O_a(x^{−a}) (PROVED; COMPUTED)

E1(z) ~ e^{−z}/z for |arg z| < 3π/2. So on every vertical line ζ_Π(σ+it) − 1 ≪_σ |t|^{−1}, with constants
exp(O(u0^{1−σ})), which are astronomically large for σ ≪ 0 (bb's correction, adopted). Perron with the 1/s term
treated exactly gives **θ_ms = θ_pw = 0** in Broucke's sense, and in fact O(x^{−a}) for every a.

**N3 and N6 are refuted.** The (s−ρ0)(s−ρ̄0)/(s−1) growth is exactly cancelled by the Ein-part. There is nothing to
damp, and no "left compensating singularities" are needed.

COMPUTED (`continuous.py` C3/C4). The Volterra/Chebyshev equation log x dN = (log u dΠ)∗dN was solved on a log grid
with two Richardson levels; the extrapolation error is reported per point.
- **β0 = 0.70, u0 = 11.** N − Ax − ζ_Π(0) = 1.14, −0.16, 0.024, −0.0085, 0.0026 and −0.0001 at
  x = 121, 1.3e3, 1.6e5, 8.9e6, 2.1e8 and 2.4e9.
  - The untwisted control (no zero) behaves the same way.
  - M − [1/ζ_Π(0) + 2Re(x^{ρ0}/(ρ0ζ_Π'(ρ0)))] falls from 576 to 3.9, while the planted term itself has size 3.8e4
    (|·|/x^{β0} ≈ 0.01–0.035).
  - The control M0 has no x^{β0} term.
- **β0 = 0.85, u0 = 103 is pre-asymptotic at x ≤ 10^9.**
  - N − Ax is about ±10^3 in both the planted run and the control.
  - M is nowhere near its asymptotic constant 1/ζ_Π(0) ≈ −1.2·10^{13}.
  - Reported as it is: the constants exp(O(u0^{1+a})) are real.

### B.3 Strengthening: atomic real-weight systems (PROVED, sketch)

Partition [v0, ∞) (in v = log u) into cells I_j of length h(v_j) = exp(−e^{v_j}). Put one atom at e^{v_j} with weight
w_j = ∫_{I_j}dΠ > 0. Then ζ_A = ζ_Π·e^{H}, where

  H(s) = Σ_j ∫_{I_j}(e^{−sv_j} − e^{−sv})dΠ(v),

and each term is bounded by min(2, |s|h_j)·w_j·e^{−σv_j}(1+o(1)).

Two consequences:
- The series converges locally uniformly on C, so **H is entire**.
- For 0 ≤ σ < 1, |H(σ+it)| ≤ (2+o(1))(log|t|)^{1−σ}/((1−σ) log log|t|) = o(log|t|). The dominant cells are those with
  |t|h_j ≥ 2, i.e. v_j ≤ log log|t|.

So ζ_A has a simple pole at 1, zeros exactly ρ0 and ρ̄0, and growth |ζ_A| ≪ |t|^ε on Re s ≥ 0. Smoothed Perron plus
monotonicity of N_A gives N_A = Ax + O(x^ε) pointwise.

Hence **a locally finite atomic prime system with positive real weights, θ = 0, and a zero at any β0 < 1.** This is
not claimed new; the object is natural. Its support is super-exponentially dense: e^{e^V} atoms in [e^V, e^{V+1}].

This pins down what B's "discrete" must mean. It is not "atomic". It is **integer multiplicities, equivalently sparse
support**: integer weights force ≤ y/log y atoms in [y,2y] (§D.1).

**B.3a, answering bb's three questions in advance (PROVED, sketch).**

*Positivity of dN.*
- The prime measure dΠ_A = Σ_j w_j δ_{e^{v_j}} has w_j = ∫_{I_j}dΠ > 0, because the density of dΠ is ≥ 0 on [u0, ∞).
- dN_A = exp*(dΠ_A) = δ_1 + Σ_{m≥1}(dΠ_A)^{*m}/m!. Every term is a positive measure, since multiplicative convolutions
  of positive measures are positive. The series converges: for real σ > 1, ∫x^{−σ}dN_A = exp(∫x^{−σ}dΠ_A) < ∞, and
  Π_A(x) ≤ Π(x) + max_j w_j ≪ x/log x.
- So dN_A ≥ 0, and N_A is non-decreasing. The Möbius measure exp*(−dΠ_A) has total variation ≤ dN_A, which is (R)
  in measure form, as in N8.

*Honest Perron constants.* Work on Re s = δ ∈ (0, 1) with |t| ≥ 1. There are three factors.
- **ζ_Π.** As bb found for N8, ζ_Π − 1 ≪ 1/|t| only for |t| ≫ u0^{1−δ}. Below that height, |ζ_Π| ≤ exp(O(u0^{1−δ})).
- **e^{H}.** |H(δ+it)| ≤ C_0 + (2+o(1))(log|t|)^{1−δ}/((1−δ) log log|t|). The constant C_0 collects the finitely
  many cells with v_j < log log 2 and is O(1). So |e^{H}| ≤ e^{C_0}·|t|^{o(1)}.
  - The o(1) is effective but slowly decaying: for (log|t|)^{1−δ} ≤ ε log|t| one needs log|t| ≥ ε^{−1/δ}.
- **Combined.** |ζ_A(δ+it)| ≤ K(δ, ε)·|t|^{ε}, with K(δ, ε) = exp(O(u0^{1−δ}) + O_δ(1) + exp(O(ε^{−1/δ}))). These are
  huge but finite constants.

*Pointwise or mean square?* **Pointwise.** N_A is monotone, so I use the smoothed Perron average
N_h(x) = h^{−1}∫_x^{x+h}N_A.
- Shifting the contour to Re s = δ costs x^{δ}·K·(x/h)^{ε}·log x.
- Monotonicity gives |N_A(x) − Ax| ≤ |N_h(x) − A(x + h/2)| + Ah.
- Taking h = x^{δ} gives N_A(x) = Ax + O_{δ,ε}(x^{δ+ε}) for all x. Here δ is the contour abscissa, not a construction parameter: the system (u0, h) is fixed. So ONE system has F_θ pointwise for every θ > 0, i.e. θ = 0 as an infimum (not O(1))
  in the usual infimum sense, with the constants above.

One difference from N8: ζ_A gives only O(x^{δ}), not O(x^{−a}). The bound on e^{H} is polynomial only on Re s ≥ 0.
For σ < 0 it is exp((log t)^{1−σ}), which is super-polynomial, so the contour cannot be shifted left of 0.

### B.4 Broucke §6.1 (CITED-READ, 2409.10051 pp. 18–22, read in full)

- Broucke's extended system ζ_θ(s) = ζ((s−θ)/(1−θ)) has N_θ = (1−θ)x + O(x^θ) and ≍ T log T zeros *on* (1+θ)/2.
- Thm 6.3 discretises it for θ ≥ 1/2 only, by flooring the coefficients a_{p,m} and removing the excess Π_R.
- His claim is about **zero-density** estimates: "no zero density estimate beyond the critical line σ = (1+θ)/2 is
  possible". He does not claim that individual zeros stop there.

So (1+θ)/2 is exactly the continuous-world limit **for density**, in the lower-bound sense: ζ_θ shows that density
estimates cannot go further. For **individual zeros** the continuous world has *no* limit (B.1, B.2). Whether
Broucke's density theorem (Thm 1.2) applies to extended or atomic real-weight systems, I did not establish; his proof
uses discrete mean-value theorems.

**Damping.** For a single pair, no damping is needed (B.2). For *infinitely many* planted zeros, the growth is real:
each planted pair contributes |E1((s−ρj)L_j)| ≈ u_j^{β_j−σ}/(|t−γj| log u_j). HEURISTIC estimate: keeping ζ polynomial
on Re s = θ' allows u_j ≤ (log γ_j)^{1/(β_j−θ')}, and positivity then allows only (log T)^{(1−β)/(β−θ')} planted
zeros up to height T. Beating (1+θ)/2 *in density* would contradict Broucke's Thm 1.2 if that theorem covers the
system. The coverage question is OPEN to me.

## C. θ < 1/3 below B's integer twists (part c): method obstruction GO, existence OPEN

- **Real weights on ℕ, under RH.** TW reaches every θ_ms ∈ (0, 1/2) with a zero beyond its line (A.3). Pointwise,
  only θ_pw > 0.382 is proved. B's conjectured pointwise value is θ0 = β0 − 1/2 (iii-d); the square-root heuristic for
  Σ g(m)e(hx/m) supports it (HEURISTIC). So for real weights, "θ < 1/3" is a pointwise-method question.
- **Integer multiplicities.**
  - Prop D(int) (§D.1, PROVED) says: if ζ_P/ζ is zero-free (apart from ρ0, ρ̄0), pole-free and polynomially bounded
    on Re s > σ, then σ ≥ β0/2.
  - Every construction whose N-bound is proved through that ratio therefore has θ ≥ β0/2. With β0 > (1+θ)/2 this
    gives **θ > 1/3**.
  - The bound does not depend on how the integer rounding is done: random (TWI), deterministic (greedy), dependent
    (discrepancy) and Piatetski-Shapiro-type deletion sets are all covered. The MV lower bound sees only Σ|c|² ≥ Σ|c|.
  - TWI is consistent with this: R converges for Re s > β0/2 exactly. I expect a natural boundary there a.s.
    (Kahane-type theorem, FROM MEMORY; its application to non-symmetric thinning is CONJECTURED).
- **The x^{1/2} random-discretisation floor** (Broucke–Vindas 2102.08478, CITED-READ: Thm 1.2, Thm 3.1, Rem. 3.4) is
  the same proposition with a continuous reference (κ = 1, weights ≥ 1 ⇒ σ ≥ 1/2).
  - Discretising ζ_Π à la Broucke–Vindas gives, unconditionally and constructively (random), a discrete system with
    N = Ax + O(x^{1/2+ε}) and the zero ρ0 for any β0 ∈ (3/4, 1). That is beyond its line, but at θ = 1/2. (This is a
    direct application of their Thm 1.2, which I have not written out: CONJECTURED-routine.)
- **Hilberdink** (max(α, β) ≥ 1/2, two largest of α, β, γ equal; CITED-ABS / CITED-READ statement in BV §3) is *not*
  an obstruction here: α = γ = β0 > 1/2 satisfies it for any N-exponent.
- **Method vs non-existence.** Prop D needs the ratio to be controlled. ζ itself is the standing counterexample to the
  floor as a non-existence claim: relative to the Li-reference, ζ's ratio carries a zero cloud on Re = 1/2 that absorbs
  the integer energy, and θ_ζ = 0. An integer system with θ ≤ 1/3 and a beyond-line zero would need ζ_P/ζ_B to carry
  a divisor of density ≍ T log T at Re ≥ β0/2, relative to every integer base (D.3). I know no source of such clouds
  correlated with p^{iγ0} and integer coefficients: Hecke characters |N𝔭|^{iγ0} are shifts, not integers. **OPEN.**

## D. Beurling-RH(θ) (part d)

### D.1 Prop D: the coefficient-energy barrier (PROVED, sketch, written to referee level below)

**Definition: a controlled-ratio construction at abscissa σ.** This is a pair (P, B) of Beurling systems in the
measure sense with the following properties.
- **(H1) Support.** Both prime measures are atomic, carried by one set S ⊂ [2, ∞). For all large y:
  - #(S ∩ [y,2y)) ≤ y^{κ+o(1)};
  - consecutive points of S ∩ [y/2, 4y] are log-separated by ≥ y^{−A'}, for some A' < ∞.
  - Atom weights are bounded: |w_n|, |b_n| ≤ W. The example to keep in mind is S = the prime powers, with κ = 1 and
    A' = 1.
- **(H2) Coefficients.** log ζ_P − log ζ_B = Σ_{n∈S} c_n n^{−s} on Re s > 1, with c_n = w_n − b_n.
  - In the classical normalisation c_{p^k} = (w_{p,k} − b_{p,k})/k; boundedness is all that matters.
- **(H3) Continuation.** F := ζ_P/ζ_B continues meromorphically to Re s > σ.
- **(H4) Divisor.** In Re s > σ, F has no poles. Its only zeros are at ρ0 and ρ̄0 (any finite order m ≥ 1), with
  β0 > σ.
- **(H5) Growth.** For every δ > 0 there are C_δ, A_δ with |F(s)| ≤ C_δ(1+|t|)^{A_δ} on Re s ≥ σ + δ, |t| ≥ 1.
- **(H6) Integer case only.** c_p ∈ ℤ for every prime atom p ∈ S. sup_p|c_p| < ∞. β0 > 1/2.

**Conclusion.** Under (H1)–(H5), σ ≥ β0 − κ/2. Under (H1)–(H6), σ ≥ β0/2.

- *A precise statement of the barrier, not of θ.* The θ one can **prove** through F (Plancherel/Perron) is ≥ σ.
  Whether the true θ_2(P) ≥ σ is exactly the question of whether (H4)–(H5) can be pushed down to θ_2 (§G, N9).
- *Borel–Carathéodory detail for Step 1.* Apply it to F̃ = F·(s+c)^{2m}/((s−ρ0)(s−ρ̄0))^m, which is zero-free and
  polynomially bounded. The correction m log((s−ρ0)(s−ρ̄0)) − 2m log(s+c) + E1-terms is ≪ log|t|.

**Proof.**
1. *H is well behaved.* Let H := log F + E1((s−ρ0)L) + E1((s−ρ̄0)L) = ∫u^{−s}dμ, with
   μ = Σc_nδ_n + (u^{ρ0−1} + u^{ρ̄0−1})1_{u>u0}du/log u. H is analytic on Re s > σ, and by Borel–Carathéodory
   |H| ≪ log t on Re s ≥ σ + δ.
2. *Smoothed sums are small.* Take φ ≥ 1 on [1,2], smooth, with support in [1/2, 4], and let Φ be its Mellin transform.
   Then
   S(τ) = ∫φ(u/y)u^{−iτ}dμ = (1/2πi)∫Φ(w)y^w H(w+iτ)dw.
   Shifting to Re w = σ' gives |S(τ)| ≪ y^{σ'}log(2+|τ|).
3. *The continuous part is negligible.* Integration by parts makes it ≪_K y^{β0}|τ−γ0|^{−K}, which is negligible for
   τ ∈ [Y, 2Y] with Y = Cy^{A'}.
4. *Lower bound on the energy.* Montgomery–Vaughan (FROM MEMORY) gives
   ∫_Y^{2Y}|Σ c_nφ(n/y)n^{−iτ}|² ≥ (Y/2)Σ|c_nφ(n/y)|².
   Hence Σ_{n∈[y,2y)}|c_n|² ≪ y^{2σ'} log² y.
5. *Lower bound on the mass.* log F is singular at ρ0, so the abscissa of absolute convergence is ≥ β0. Hence
   Σ_{[y,2y)}|c_n| ≥ y^{β0−ε} along a sequence y → ∞.
6. *Conclude.* Cauchy–Schwarz with ≤ y^κ atoms gives β0 ≤ σ' + κ/2. In the integer case, prime powers contribute
   ≪ y^{1/2+ε} < y^{β0−ε}, and Σ|c_p|² ≥ Σ|c_p|, which gives β0 ≤ 2σ'. ∎

**Consistency checks (PROVED).**
- Applied to TW (B = ζ, σ = η + β0 − 1), Prop D returns η ≥ 1/2, i.e. "ζ has zeros reaching 1/2". That is true and
  known.
- With a continuous reference and integer weights it returns σ ≥ 1/2, the Hilberdink / random-discretisation floor.
- With κ = ∞ it says nothing, matching B.3.

**Equality.** TW under RH attains equality in the real κ = 1 case (σ = β0 − 1/2, which is θ_ms by A.1).

**Rigour status of β0 ≤ 2σ (integer) and β0 ≤ σ + κ/2 (real).** Both are **fully rigorous under (H1)–(H6)**, at the
level of a written sketch whose analytic steps are standard: Borel–Carathéodory, Mellin shift, integration by parts,
and Montgomery–Vaughan (FROM MEMORY).
- They do **not** need the correlated-Euler-product step that bb flagged (ζ and G share primes). The proof never
  separates |ζ_P|² into |ζ|²|G|². It works with the single Dirichlet series log F = Σ c_n n^{−s}, and the shared primes
  enter only through c_n = w_n − b_n.
- The whole difficulty bb identified is moved into the *hypotheses* (H4)–(H5), which must be verified for each
  construction:
  - TW under RH: verified, (H4)–(H5) on Re s > β0 − 1/2 by A.1/V3.
  - TWI: (H5) on Re s > β0/2 needs B's Lemma L, still unwritten. So for TWI the hypotheses are CONJECTURED.

**What the Lean file covers (KERNEL; wall3/T/lean/N9Lemmas.lean, mapping in wall5/T/N9_KERNEL.md; fidelity
confirmed by bb).**
- **Covered: the arithmetic of Steps 5–6 in summability form.**
  - N91b and amgm_core: real case, σ < β − 1/2.
  - N91c: integer case, 2σ ≤ β, using |e| ≤ |e|².
  - The `_contra` forms, i.e. "Σ|c_n|n^{−β'} = ∞ ⇒ Σ|c_n|²n^{−2σ''} = ∞".
  - With the index ν = prime powers, these give Prop D's last step in the real case with κ = 1.
- **Translation needed.** Prop D's Step 4 produces a *dyadic* bound Σ_{[y,2y)}|c_n|² ≪ y^{2σ'+ε}. That implies
  Σ|c_n|²n^{−2σ''} < ∞ for σ'' > σ'. That implication is elementary but **not** in the Lean file. The Lean
  contrapositive then contradicts Step 5's divergence.
  - The general κ (y^κ atoms) is **not** covered: the Lean statement uses injectivity into ℕ, i.e. support ⊆ ℕ. A real-number support with κ = 1, such as P^{1/β} atoms, is not covered either.
- **Not covered:**
  - Steps 1–4: the analytic part (Borel–Carathéodory, the Mellin shift, the continuous-part estimate,
    Montgomery–Vaughan);
  - Step 5's "singularity at ρ0 ⇒ abscissa of absolute convergence ≥ β0". lemma_a is pointwise non-vanishing only;
    holomorphy is not kernel-checked;
  - the prime-power bookkeeping in the integer case;
  - hypotheses (H3)–(H5) for any specific object.

### D.2 Verdicts on Beurling-RH(θ): β ≤ θ + 1/2

| class | status |
|---|---|
| positive measures (continuous) | **FALSE** at every θ ≥ 0 (N8; B.1 and B.2; PROVED) |
| atomic, locally finite, real weights | **FALSE** at θ = 0, any β0 < 1 (B.3; PROVED, sketch) |
| real weights on support ⊆ ℕ, controlled-ratio constructions | **TRUE as a method bound**: β0 ≤ σ + 1/2, attained by TW (Prop D, κ = 1). For general such systems: OPEN |
| integer multiplicities, controlled-ratio constructions | β0 ≤ 2σ (stronger than the twist line when β0 < 1). For general integer systems: **OPEN, conditional on §G's literature check** (Hilberdink 2005 and the 2025 Correction now READ, with verdict unchanged; the 2010 original and DZ ch. 17 NOT READ; the Diamond–Zhang object open, KT36). At θ = 0 this contains RH, so any "proof for all discrete systems" is a bug to hunt (KT34) |
| integer multiplicities, equality object for the row above | **BDR-deletion** (§D.4): β0 = α = 2σ, θ_ms ≤ α/2, θ_pw ≤ 1/(3−α), under QRH(1 − α/2). Replaces TWI (Lemma L GAP) |
| integer multiplicities, the weaker statement "zeros ≤ (1+θ)/2" (not Beurling-RH) | **FALSE under QRH(1 − α/2)** (QRH(0.6) suffices; RH suffices), via BDR-deletion with α ∈ (0.7192, 0.8) pointwise, or α ∈ (2/3, 4/5) in mean square. Recorded separately from Beurling-RH(θ), which BDR-deletion respects |

### D.3 Where a counterexample would have to live (HEURISTIC accounting, consistent with Prop D)

Extend Prop D's energy count to ratios with a divisor. If F has zeros or poles ρ_j, each contributes y^{β_j} to
S(τ) near τ ≈ γ_j. So the atom energy Y·Σ_{n~y}|c_n|² ≳ y^{2β0} (real case) must be carried by
N_F(≥ b, height ≈ y)·y^{2b}. With Jensen's N_F ≪ T log T, F's divisor must reach Re ≥ β0 − 1/2, with ≳ T^{2β0−2b}
points near height T.

- TW does exactly this, with poles of G on Re = β0 − 1/2 at density T log T (the check balances).
- A counterexample with θ < β0 − 1/2 can avoid it only through poles of F at the *base's* zeros. That means ζ_P fails
  to vanish at ≫ T^{2β0−1−ε} of ζ's zeros, i.e. it un-vanishes a power proportion of them, and must supply its own
  zero cloud.
- So "twists are extremal" has a structural reason: **within ratios that keep the base's zero cloud, the planted
  perturbation's energy forces the twist line.** A genuine counterexample must be a system with its own θ-mechanism
  that is not a controlled perturbation of a known one.
- The only known mechanisms for θ < 1/2 are ζ and ζ-perturbations: twists (TW), P^{1/β} additions (BDR, Neamah–Hilberdink), and random prime deletions (BDR §5; §D.4). Candidate searches ζ(s)/ζ(as+b), products of
  shifts, and Piatetski-Shapiro deletions all either violate positivity (a ≥ 2 forces weights 1/(aj) − p^{j(aβ0−1)}/j
  < 0 for β0 > 1/a), fall inside the controlled class, or inherit ζ's zeros.

### D.4 BDR-deletion: the integer-coefficient equality case (independent verification of bb's referee sketch)

**Source (CITED-READ, by me).** BDR = Broucke–Debruyne–Révész, arXiv 2309.01567 (Trans. AMS 378 (2025)), §5 pp. 18–22
in full, including (5.3)–(5.5), the derivation of log ζ_S after (5.5), Rem. 5.2 (dE ≡ 0, double primes, needs α < 4/5)
and Rem. 5.3. I did not read the reviewer's `bdr_deletion.py` before writing mine.

**The object.**
- Fix α ∈ (1/2, 4/5). Let F(x) = Σ_{p≤x} p^{α−1}, which is BDR's (5.3) with dE ≡ 0, as Rem. 5.2 allows.
- The Broucke–Vindas procedure (their Thm 1.2) works as follows: for each j, U_j ~ Uniform(j−1, j], independently, and
  P_j is the prime p with F(p−) < U_j ≤ F(p). This gives the multiset P_S. P_D is the set of primes hit twice.
- Each increment p^{α−1} is < 1, so it meets at most two unit intervals: multiplicities in P_S are ≤ 2, and
  m_S(p) = 2 ⇔ p ∈ P_D. (PROVED, deterministic.)
- BDR's Rem. 5.2 system is P ∪ P_D ∪ P^{1/β} \ P_S. **Drop the P^{1/β} part**, as the reviewer suggested.
  P' := P ∪ P_D \ P_S then has multiplicity 1 + [p ∈ P_D] − m_S(p) = 1 − [p ∈ supp P_S] at each p. So **P' is a subset
  of the rational primes** (multiplicities 0/1), its integers are the ordinary integers free of deleted primes, and
  ζ_{P'} = ζ·ζ_D/ζ_S = ζ(s)·∏_{p∈supp S}(1 − p^{−s}). (PROVED, algebraic.)

**Analytic input (CITED-READ, BDR; almost-sure statements of a published paper, NOT a Lemma-L-type GAP).**
- (5.5): |Σ_{p_j≤x} p_j^{−it} − ∫_1^x u^{−it}dF| ≪ x^{α/2}(1 + √(log(|t|+1)/log x)).
- Rem. 5.2: π_D ≪ x^{α/2}, needing α < 4/5.
- Hence, on Re s ≥ α/2 + ε: log ζ_S(s) = log ζ(s+1−α) + O_ε(√log|t|).

My check of that last step with dE ≡ 0 (PROVED, sketch):
- ∫u^{−s}dF = Σ_p p^{α−1−s} = log ζ(s+1−α) − Σ_{k≥2}Σ_p p^{−k(s+1−α)}/k. The double sum converges absolutely for
  Re s > α − 1/2, which is < α/2 because α < 1.
- Π_S − π_S consists of the prime powers of S (multiplicity ≤ 2), which converge absolutely for Re s > α/4.
- Partial summation of (5.5) against u^{−σ−1} converges for σ > α/2 and gives O(√log|t|).
- BDR's restriction α < 2/3 came only from dE, which is absent here.

**Verification of (H1)–(H6) relative to base ζ at σ = α/2 (PROVED, sketch; conditional on QRH(η) with
η ≤ 1 − α/2, and on BDR's a.s. statements).** Write F_rat := ζ_{P'}/ζ = ζ_D·e^{−R}/ζ(s+1−α), where
R := log ζ_S − log ζ(s+1−α).
- (H1) The support is the prime powers, κ = 1.
- (H2) c_p = −1 on supp S, and c_{p^k} = −1/k.
- (H3) Meromorphic on Re s > α/2:
  - ζ_D is analytic and zero-free there, since π_D ≪ x^{α/2};
  - e^{−R} is analytic and zero-free;
  - 1/ζ(s+1−α) has a simple zero at s = α (from ζ's pole) and poles at s = ρ' + α − 1.
- (H4) The poles lie at Re ρ' + α − 1 ≤ η + α − 1 ≤ α/2. So none is in Re s > α/2 **iff η ≤ 1 − α/2**. The only
  zero is s = α, simple and real.
- (H5) On Re s ≥ α/2 + δ:
  - Re(s+1−α) ≥ 1 − α/2 + δ ≥ η + δ, so 1/ζ ≪ t^ε by (V3);
  - e^{−R} ≪ exp(C√log t) ≪ t^ε;
  - ζ_D is bounded.
- (H6) c_p = −1 ∈ ℤ, and β0 = α > 1/2.

So **Prop D(int) is attained with equality**: σ = α/2 = β0/2.

**Exponents (PROVED, sketch, under the same conditions).**
- **Mean square:** θ_ms ≤ α/2, by A.1's Plancherel argument with |F_rat| ≪ t^ε and (V1).
  - The zero at α is beyond (1+θ_ms)/2 iff α > 2/3. So **Prop D(int)'s "θ > 1/3" is sharp in mean square**: θ_ms ↓ 1/3
    as α ↓ 2/3. This is a new equality case, parallel to TW for the real twist line.
- **Pointwise:** (V2)-Perron as in A.2 with σ1 = α/2 gives θ_pw ≤ 1/(3−α) + ε (the coefficients are 0/1). This
  beats BDR's hyperbola-method 2α/(α+2), which BDR Rem. 5.3(2) anticipated.
- **Beyond the line pointwise:**
  - α > (1+θ_pw)/2 ⇔ 2α² − 7α + 4 < 0 ⇔ α > (7−√17)/4 = 0.71922.
  - Together with α < 4/5 this gives θ_pw ∈ (0.4384, 0.4545].
- **Correction to the reviewer's "QRH(0.64) suffices".** The hypothesis needed is QRH(1 − α/2). That is 0.640 at
  α = 0.7192 but 0.600 at α = 0.8. So **QRH(0.6) suffices on the whole pointwise window**, while QRH(0.64) suffices
  only for α ≤ 0.72. RH suffices everywhere.
- **Beurling-RH(θ) is NOT refuted.**
  - The proved exponents satisfy α ≤ θ + 1/2: α/2 + 1/2 > α, and 1/(3−α) + 1/2 > α.
  - Refuting it would need a proof that the true θ < α − 1/2. Nothing suggests that: the numerics below sit at
    ≈ α/2 > α − 1/2.
- **Relation to TWI.** This is TWI at γ0 = 0 (B §3.2 already noted the correspondence). The unwritten Lemma L is
  replaced by BDR's published (5.5) and Rem. 5.2, and the selection is the Broucke–Vindas procedure (|π_S − F| ≤ 2)
  rather than Bernoulli thinning. A complex-pair (γ0 ≠ 0) version needs deletions *and* doublings, as in TWI, and its
  (5.5)-analogue is still unwritten.
- **Existence is almost-sure and non-explicit.** A seeded realization below is not certified to satisfy (5.5) with any
  particular constant.

**COMPUTED (`bdr_deletion_d1.py`, written independently; `bdr_summary.py` → `out/bdr_summary.txt`).**
- Setup: sieve to 10^9, 11 realizations, BLAS pinned, two lanes, swap 0.
- Exact residue: A = ∏_{supp S ≤ X}(1 − 1/p)·exp(−E1((1−α)log X)) (expected tail). Fits exclude the last 3 blocks
  because of the tail's random drift.
- Error hunt: a∗μ = δ exactly for random multiplicities in {0,1,2} with n ≤ 2·10^4, and a(n) agrees with brute force for
  n ≤ 3000. A first version had a bug in μ for deleted primes (μ not zeroed on their multiples), which showed as an
  M-slope of 0.86. It was found by the M-slope check, then fixed and re-run.
- Control (CTRL): the same sampler deletes S and adds an independent copy S′. That is a mean-zero perturbation with the
  same noise and no zero at α.

| object | α | seeds | RMS slope (2^16+) | sup\|N−Ax\|/x^{α/2} (blocks 24–26) | sup/x^{1/(3−α)}, max over 2^12–2^26 | \|N−Ax\| at 10^7 | M_P slope | M/x^α (last 3 blocks) |
|---|---|---|---|---|---|---|---|---|
| DEL | 0.75 | 1–4 | 0.32 / 0.31 / 0.26 / 0.47 | 0.10–0.33 | ≤ 0.21 | 21 / 29 / 8 / 99 | 0.749–0.751 | 0.31 / 0.51 / 0.50 / 0.16 (flat to 3 digits) |
| DEL | 0.78 | 1–3 | 0.37 / 0.34 / 0.32 | 0.11–0.14 | ≤ 0.14 | 44 / 41 / 16 | 0.780–0.781 | 0.25 / 0.37 / 0.41 (flat) |
| DEL | 0.60 | 1–2 | 0.22 / 0.23 | 0.23–0.28 | ≤ 0.14 | 4 / 7 | 0.600–0.601 | 0.74 / 1.10 (flat) |
| CTRL | 0.75 | 1–2 | 0.31 / 0.32 | 0.38–0.43 | ≤ 0.35 | 69 / 31 | 0.490 / 0.501 | 0.003 |

**Reading.**
- **The real zero at α is present in every planted run.** M_P/x^α is constant to three digits, a pure x^α term,
  and it is absent from both controls (M slope 0.49–0.50).
- **N shows no x^α (or x^α/log x) term.** sup|N−Ax|/x^{α/2} stays flat at 0.1–0.3 over 2^24–2^26. This is consistent
  with θ = α/2 and well inside the proved pointwise 1/(3−α), whose ratio decreases.
- **Single-seed slopes scatter by ±0.1** (0.26–0.47 at α = 0.75), as in B's TWI. Pooled, they are ≈ α/2, and the
  controls are indistinguishable in N. That is expected: both carry noise at level α/2. The planted zero is invisible
  to N, which is N1's point.
- **Agreement with the reviewer.** bb reported |N−Ax| ≤ 73 at 10^7 and RMS slopes 0.351 / 0.362 / 0.239 at
  α = 0.75 / 0.78 / 0.60. That is the same order as my values on different seeds; one of my seeds reaches 99.
- **Verdict on bb's sketch: CONFIRMED** (independent derivation and script), with one correction: the hypothesis is
  QRH(1 − α/2), not QRH(0.64) throughout.
- It replaces TWI (Lemma L GAP) as the integer-weight equality object, in mean square and in the beyond-line pointwise
  window α ∈ (0.7192, 0.8). Kill test: **KT37**.

## E. Kill tests (numbers as in the lead's renumbering note at the end of this file: KT31–KT35; KT36 proposed)

- **KT31 (TW feasibility).**
  - Any argument producing a constructive, unconditional TW-type object (ζ twisted by ζ-shifts, or smooth reweightings
    of it) with θ < 1/2 and a beyond-line zero, from a zero-free half-plane η ≥ 3/4, is wrong. This covers the project's
    7/8, Liu's 0.874957 and VK.
  - A.1 makes θ_ms = β0 − 1 + η_true an identity, with Ω for generic γ0.
  - This applies in both mean square and pointwise, for the (V2)-Perron method **or any method**: the true pointwise
    exponent satisfies θ_pw ≥ θ_ms, so its window lies inside the mean-square window, which is empty for η ≥ 3/4
    (A.3; for γ0 outside a countable set).
- **KT32 (zero-free vs density).** Any derivation of TW-feasibility from HT(3/4) is wrong, because a single zero
  beyond 3/4 kills TW's θ < 1/2. Conversely, any mechanism treating "D1's 3/4 = F2's 3/4" as an identity rather than
  as zero-free ⇒ density is wrong.
- **KT33 (support sparsity).** Any mechanism deriving "zeros ≤ (1+θ)/2" or "β ≤ θ + 1/2" from EP + positivity + F_θ
  (+(R)) without using integer multiplicities, or equivalently the support-sparsity exponent, is refuted by N8/ζ_Π
  (continuous) and by ζ_A (atomic, real weights, θ = 0 as an infimum, any β0 < 1).
  - **BDR-deletion caveat.** The "zeros ≤ (1+θ)/2" form is refuted even WITH integer multiplicities and support ⊆ ℙ,
    by BDR-deletion (§D.4, KT37), conditional on QRH(η) with η < 1 − α/2. Only the β ≤ θ + 1/2 form needs
    sparsity or integrality to survive.
- **KT34 (energy floor).**
  - Any claimed construction whose N-bound is proved through a controlled ratio F = ζ_P/ζ_B on Re s > σ, yet reaches
    β0 > σ + κ/2 (real weights) or β0 > 2σ (integer), contains an error (Prop D).
  - Any claimed proof of Beurling-RH(θ) for all integer systems is wrong if either (i) its argument also applies to
    ζ_A (§B.3; real weights, θ = 0, any β0 < 1), or (ii) at θ = 0 it does not reduce to a proof of RH. Both are
    mechanical checks.
- **KT35 (η-mechanism calibration).** The ITW object (§A.4) is a calibration object with a *known* η. Any method that
  claims to read a Beurling system's base-zero abscissa from N must recover the planted η-pole. **Tolerance:** on
  n ≥ 2^25 up to 10^9 (`projection.py`), the projection coefficient must satisfy k ∈ [0.8, 1.2] for ITW and |k| ≤ 0.15
  for C1/C2. Observed: ITW 1.003 and 1.096; controls ≤ 0.051 at 2^25 (≤ 0.087 at 2^28).

- **KT36 (the Diamond–Zhang ch. 17 object).** The discrete [1, β0]-system with β0 ≤ 1/2 (BDR footnote 4) has zeros
  approaching Re s = 1.
  - Any proof of the discrete Beurling-RH(θ) must imply β0 ≥ 1/2 for it (β0 ≤ 1/2 is known, so equivalently = 1/2).
  - KT36 is valid for the integer-multiplicity class. It is NOT in Prop D(int)'s class: the support is distinct
    real g-primes, not ⊆ ℕ. Nothing reachable proves β0 < 1/2, so this stays an OPEN item.
  - Any claimed discrete counterexample should be compared against it first.
  - If someone shows β0 < 1/2, the discrete conjecture is refuted (§G).

- **KT37 (BDR-deletion calibration).** The object is P' = ℙ \ supp(P_S) (§D.4): integer coefficients, support ⊆ ℙ,
  multiplicities 0/1.
  - (i) Any claim that "integer coefficients / multiplicities (even support ⊆ ℙ) force zeros ≤ (1+θ)/2" is refuted by
    it, conditional on QRH(1 − α/2). QRH(0.6) suffices for every α ∈ (0.7192, 0.8), and RH suffices.
  - (ii) Any claimed integer controlled construction beating β0 = 2θ_ms must be checked against this equality case
    (Prop D(int), σ = α/2).
  - (iii) Numeric tolerance for any method claimed to detect the zero from data. On 10^9 sieves, the M_P slope (dyadic
    sup, 2^16+) must lie in [α − 0.02, α + 0.02] for DEL and in [0.45, 0.55] for CTRL. Any N-based detector must NOT
    separate DEL from CTRL beyond the seed scatter (RMS slopes 0.26–0.47 vs 0.31–0.32 at α = 0.75).
  - It does NOT refute Beurling-RH(θ): β ≤ θ + 1/2 holds for all proved exponents.

## F. What is not established

- A pointwise θ below 1/(3−2σ1) for TW. The conjectured value is θ0, but no proof.
- Whether Broucke's density theorem covers extended or atomic real-weight systems (B.4).
- That ζ_A is new; the Diamond–Zhang book was not accessible to me.
- The Broucke–Vindas discretisation of ζ_Π (C), written out.
- Kahane-type natural boundaries for TWI.
- Any statement about ζ. The windows in A.3 are statements about what can be *proved* for a fake under each hypothesis.

## G. Answers to the lead's later messages (N2 correction, N6/N7, N8, N9, the three versions)

**The three versions of Beurling-RH(θ) (gate0.md), labelled.**
- The measure version (pointwise F_θ) and its mean-square variant are **struck**. N8/ζ_Π gives θ = 0 with any β0 < 1
  (§B; independently confirmed). My ζ_A (§B.3) strikes them inside the atomic, locally finite, real-weight class as
  well.
- So TW is extremal for nothing that survives. Prop D shows TW is extremal *among controlled reweightings with
  κ = 1*. That is a method statement about the mean-square variant restricted to that class, and it is no longer a
  live conjecture.
- The **discrete version** (integer multiplicities) is what remains. Everything in §C and the integer half of §D.1
  targets it. None of my objects is a counterexample to it.

**N2 correction (pointwise threshold).** I did what was asked, and the answer is not the expected one. The pointwise
Perron bound with explicit inputs (V2)+(V3) gives θ_pw ≤ 1/(3−2σ1). Its constructive window closes at **η = 3/4
too** (§A.3; closed form plus grid check). It is not stricter in η. η < 3/4 is necessary in mean square (A.1, exact).
For the (V2)-Perron method it is also sufficient pointwise. A pointwise method better than (V2), e.g. proving B's
θ0 = β0 − 1/2, could only widen the window, never move the η-edge, since θ_pw ≥ θ_ms. What is stricter pointwise is
the smallest reachable θ: 0.382 at RH. I keep the 3/4 ↔ HT(3/4) link as a structural observation only. The one
mechanism-level fact is the implication η < 3/4 ⇒ HT(3/4), and its converse fails (§A.3).

**η > β0.** Then ζ's zeros in (β0, η] are extra off-line zeros of TW, beyond its line, as noted in A.3's dichotomy.
"Single off-line pair" stays conditional on RH (A.1 note).

**N6, compensating left singularities: moot.** For a single pair there is no vertical growth to compensate (B.2).
bb's constraint, that there are no zeros or poles in Re s > 1 apart from 1, is satisfied by ζ_Π automatically.

**N7.** Recorded as asked. "All Beurling zeros ≤ (1+θ)/2" is false: through B's dichotomy (conditional on B's Perron
bound, judged SOUND by bb), and now also constructively for measures through N8 and ζ_A. Consistent with Broucke §6,
which never claims it (B.4).

**N9.**
- **Lemma N9.1 is correct.** It is steps 5–6 of my Prop D proof.
- **The step "V = ∞ ⇒ θ_2 ≥ σ"** is rigorised by Prop D (§D.1) *under one hypothesis*: G = ζ_P/ζ is zero-free (apart
  from ρ0, ρ̄0), pole-free and polynomially bounded on Re s > σ.
  - Under that hypothesis, σ ≥ β0 − 1/2 (real weights) and σ ≥ β0/2 (integer weights), PROVED.
  - The proof works with log ζ_P − log ζ = Σ c_n n^{−s} directly, as bb asked: it uses smoothed sums of the atoms plus
    Montgomery–Vaughan, with no |ζ|²|G|² independence step and no Gaussian/Bohr heuristic.
  - It needs only power growth along a subsequence (bb's repaired form), not divergence of V alone.
- **The obstruction to removing the hypothesis is exact (qualitatively; under RH, base ζ).** If θ_2(P) < σ, then ζ_P is analytic in Re s > θ_2, and
  G = ζ_P/ζ is meromorphic there. Under RH, G is polynomially bounded away from ζ's zeros by the FE and
  Phragmén–Lindelöf. So the hypothesis can fail in only two ways:
  - (i) ζ_P has zeros other than ρ0, ρ̄0 in Re s > θ_2; or
  - (ii) ζ_P fails to vanish at some of ζ's zeros there, so G has poles.
  D.3's energy count suggests a counterexample needs ≫ T^{2β0−1−ε} such points (real case). That count is HEURISTIC; only the qualitative (i)/(ii) dichotomy is PROVED, and only under RH with base ζ. The finite-order input for Phragmén–Lindelöf is the standard 1/ζ ≪ exp(C log² t) on good horizontal lines (FROM MEMORY); that step is not written out here. bb's finite-order gap is
  exactly the polynomial-growth clause of the hypothesis. bb's E V(σ) for TWI agrees with Prop D(int): threshold β0/2.

**Literature check: is any discrete system with N-exponent < 1/2 known that is not derived from ζ or L-functions?**
- **Per-paper record.** "READ" means I read the stated parts myself in this session.
  "Non-ζ discrete θ < 1/2?" asks whether the paper contains a discrete system with N-exponent < 1/2 not derived from
  ζ or L-functions.

| paper | read? | non-ζ discrete θ < 1/2? |
|---|---|---|
| Hilberdink, "Well-behaved Beurling primes and integers", JNT 112 (2005) 332–344 | **READ** by bb (user-supplied PDF; notes [auditor's tree]/refs/HILBERDINK2005_NOTES.md), and the Thm 1 proof pp. 336–340 by D1. Thm 1: max(α, β) ≥ 1/2 for discrete systems (real g-primes, integer multiplicities, free positions; no spacing hypothesis). Cor 2(b): N = ρx + O(x^β) with β < 1/2 ⇒ ψ − x = Ω(x^{η′}) and INFINITELY many zeros in η′ < Re s < 1, for every η′ ∈ (β, 1/2). Remark C: if β < α and finitely many zeros lie in σ > η′, then η′ ≥ 1/2. Footnote 4: continuous systems escape trivially (N = ψ = x − 1), and Montgomery's belief that DMV methods give [α, β]-systems for α, β ≥ 1/2 | **None.** §4: no discrete [α, β]-system with max < 1 was known unconditionally in 2005. Cor 2(b) is a lower-bound / existence result with no UPPER bound on zero real parts, so discrete Beurling-RH(θ) stays OPEN. It is consistent with TW, BDR-deletion and BZ (ψ-errors x^{β0}, β0 > 1/2). Footnote 4 is prior art for the continuous triviality; N8's planted zeros go beyond it. Its spacing-free mean-value trick needs non-negative coefficients and does not transfer to Prop D (position_twist.md, Q-A addendum) |
| Hilberdink, "Ω-results for Beurling's zeta function and lower bounds for the generalised Dirichlet divisor problem", JNT 130 (2010) 707–715 | **NOT READ** (original). Its Thm 1 is restated (and corrected) in the 2025 Correction, which IS read (next row). max(θ, sup Re ρ) ≥ 1/2 is via Révész Rem. 7 | An Ω/lower-bound paper by its title and the cited statement; **no construction known to me**. Second-hand |
| Neamah–Hilberdink 1901.06866 | **READ**: §1, Thm 1, the examples (a)–(c), "Open problems" | **None.** (a) N = ℕ (ζ). (b) p_n = R^{−1}(n), α = 0, with β = γ ∈ [1/2, 1]: non-ζ, but β ≥ 1/2. (c) P ⊔ P^{1/β}, ζ(s)ζ(s/β): N-exponent β can be < 1/2, but it is ζ-derived and conditional on RH. Their open problems ask for unconditional versions |
| BDR = Broucke–Debruyne–Révész 2309.01567 (Trans. AMS 378 (2025) 477–501) | **READ**: §1 (incl. footnote 4), §5 in full (incl. Rem. 5.2 and 5.3) | **No non-ζ example, but more than "ζ-derived" (GAP fixed, §D.4).** §5 is a **random deletion of rational primes**: P_S ⊂ ℙ is chosen by the Broucke–Vindas procedure with dF = u^{α−1}dπ(u), so π_S ~ Li(x^α). Their (5.5) gives log ζ_S = log ζ(s+1−α) + O(√log t) on Re s ≥ α/2+ε, so 1/ζ_S has a real zero at α > 1/2. Their Thm 1.3 system P ∪ P^{1/β} \ P_S has N-exponent β < 1/2 under RH (with β ≥ 2α/(α+2), so the zero stays left of (1+β)/2). Thm 1.1 (unconditional) has β ≥ 1/2. **Footnote 4:** the Diamond–Zhang ch. 17 [1, β0]-system has β0 ≤ 1/2, "most likely" = 1/2. This is the one potential non-ζ object (below) |
| Broucke–Vindas 2102.08478 | **READ**: §1, Thm 1.2, §3 (Thm 3.1, Rem. 3.4) | None: [0, 1/2, 1/2], θ = 1/2 with Ω(x^{1/2−ε}) |
| Broucke 2409.10051 | **READ**: §1, §6 | None: Thm 6.3 has θ ≥ 1/2 |
| Broucke–Debruyne–Vindas 2004.11501 (Adv. Math. 370 (2020); a DIFFERENT paper from BDR) | Abstract and §1 read by B, **not re-read by me** | None: regular primes, wild N |
| Correction to Hilberdink JNT 130 (2010), JNT 269 (2025) 460–464, doi 10.1016/j.jnt.2024.09.010 | **READ** by bb (notes appended to [auditor's tree]/refs/HILBERDINK2005_NOTES.md); Thm 1/1+ checked by D1 against the PDF. **Thm 1+** (discrete systems, N = ρx + O(x^β), β < 1/2): ν_P(σ) ≥ 1/2 − σ on (β, 1/2), i.e. ∫_0^T\|ζ_P(σ+it)\|²dt is not O(T^{2−2σ−ε}). That is an FE-sized mean square left of 1/2 with NO FE assumed, and it survives intact. The "furthermore" part is weakened: o(T^{2−2σ}/(log T)²) can hold for at most one σ. Thm 4+: o(T^{2−2σ}/(log T)^{2σ}) at some σ ⇒ ∫\|ζ_P(1/2+it)\|² = Ω(T log T). The 2010 Cor 2 "further" case is withdrawn; Cor 3 stands | **None** (lower-bound results only). It sharpens D-arith gap (a) (position_twist.md Q-C) |
| Zhang 2007; the Diamond–Zhang book (2016), ch. 17 | **NOT READ** (not accessible). Via BDR §1 and footnote 4 | Zhang: θ = 1/2. Ch. 17: the β0 ≤ 1/2 object below |

- **Conclusion, conditional on this check.** In what I read, no non-ζ discrete system with θ < 1/2 is known. The
  only candidate is the Diamond–Zhang ch. 17 object, if its β0 < 1/2. The two Hilberdink papers were not accessible,
  so this conclusion carries their CITED-ABS status.
- **One object to flag (CITED-READ, BDR p. 3, footnote 4).** Diamond–Zhang ch. 17 (built on DMV and Zhang) gives a
  discrete **[1, β0]-system with β0 ≤ 1/2**, and BDR say "most likely β0 equals 1/2, but in principle it is still
  possible that β0 could be smaller."
  - Since α = 1 > β0, Hilberdink–Lapidus Case A (CITED-READ by B's helper) puts zeros arbitrarily close to Re s = 1.
  - So **if β0 < 1/2, that known object is already a counterexample to the discrete Beurling-RH(β0)**. It would be a
    non-ζ-derived discrete system with θ < 1/2.
  - For this object, the discrete conjecture is therefore *equivalent* to "β0 = 1/2 exactly". The object is a random
    discretisation, and the Prop D-type floor (continuous reference, integer weights) says any *controlled*
    discretisation has σ ≥ 1/2. That supports β0 = 1/2 but does not prove it. CONJECTURED: β0 = 1/2, with Ω(x^{1/2−ε})
    a.s., as Broucke–Vindas prove for their object (Thm 3.1 (3.6)).
  - This gives a new kill test, **KT36**: a claimed proof of the discrete Beurling-RH(θ) must in particular prove
    β0 = 1/2 for the Diamond–Zhang ch. 17 system. A claimed counterexample should first be checked against it.

## Review applied (bb), 2026-10-15

Review: [auditor's tree]/review_wall5_D1/REVIEW_wall5_D1_2026-10-15.md (AI review by bb; core SOUND).
Pre-change copy: out/frontier_pre_bbreview.md.

1. **Citation.** BDR is now named Broucke–Debruyne–Révész 2309.01567 (Trans. AMS 378 (2025)), as distinct from
   Broucke–Debruyne–Vindas 2004.11501 (Adv. Math. 2020).
   - Footnote 4 is quoted verbatim. Its object has distinct real g-primes of multiplicity 1: integer multiplicities,
     support not ⊆ ℕ.
   - Nothing reachable proves β0 < 1/2. KT36 stays OPEN and now reads "must imply β0 ≥ 1/2", valid for the
     integer-multiplicity class but not for Prop D(int)'s class.
2. **B.3a.** Now says "θ = 0 as an infimum (not O(1))" and "δ is the contour abscissa"; ONE fixed system.
3. **§G.**
   - The "≫ T^{2β0−1−ε}" count is labelled HEURISTIC.
   - The exact obstruction is marked "qualitative; under RH, base ζ", with the PL finite-order input named.
   - The garbled renumbering note is replaced by a pointer to the final one.
4. **Lean mapping.** "κ ≤ 1" now reads "support ⊆ ℕ" (real supports with κ = 1 are not covered).
5. **Kill tests.**
   - KT31: "for the (V2)-Perron *or any* method", since the iff holds for the true exponent.
   - KT33: BDR-deletion caveat added.
   - KT34: the second bullet now states two checkable conditions (does not apply to ζ_A; reduces to RH at θ = 0).
   - KT35: tolerance k ∈ [0.8, 1.2] (ITW) and |k| ≤ 0.15 (C1/C2) on n ≥ 2^25. Observed: 1.003/1.096 and ≤ 0.051.
   - KT36: "β0 ≥ 1/2".
6. **Literature GAP.**
   - BDR §5 is now described accurately as a random deletion of rational primes producing a real zero at α (§G table,
     §D.3, §D.4).
   - Added as NOT READ: the 2024 Correction to Hilberdink 2010 (doi 10.1016/j.jnt.2024.09.010).
   - Hilberdink 2005 is relabelled "open archive (fetch failed)" instead of "paywalled".
   - §D.3's "only known mechanism" now lists twists, P^{1/β} additions and random prime deletions.
7. **New task: BDR-deletion.** Verified independently: my own derivation from BDR §5 (read in full) and my own script
   (`bdr_deletion_d1.py`, written without reading the reviewer's), with 11 realizations at 10^9.
   - CONFIRMED: Prop D(int) is attained with equality; θ_ms ≤ α/2; θ_pw ≤ 1/(3−α); beyond-line for α ∈ (0.7192, 0.8).
   - One correction: the hypothesis is QRH(1 − α/2). QRH(0.64) suffices only for α ≤ 0.72; QRH(0.6) suffices for the
     whole window.
   - New §D.4, new D.2 rows, new KT37. It replaces TWI in the integer-weight row.
8. **Not done (outside D1's reach).** Read Hilberdink 2005 (open archive; needs a browser), the 2024 Correction, and
   Diamond–Zhang ch. 17. bb's recommendation (b) on the PL finite-order step for §G's obstruction is noted there but
   not written out.

- **(N10, 2026-10-15)** Support rigidity, the position twist and D-arith are in `position_twist.md`, which has its own "Review applied (bb), N10 round" log.

- **(Hilberdink 2005 round, 2026-10-15)** The §G row is updated to READ (by bb and D1), and the verdict "discrete Beurling-RH(θ) OPEN" is unchanged. The Hilberdink trick and Theorem A assessment are in position_twist.md (Q-A addendum).

- **(Hilberdink 2025 Correction round, 2026-10-15)** The Correction is READ (bb; Thm 1+ checked by D1), and the §G rows are updated. The verdict "discrete Beurling-RH(θ) OPEN" is unchanged. Thm 1+ is cited in D-arith gap (a) (position_twist.md).

## Files

All under wall5/D1/:
- `frontier.py` → `out/frontier.txt`: the windows, b_−(η), the 3/4 grid check, convexity vs (V2).
- `continuous.py` → `out/continuous.txt`, `out/continuous.json`: closed form, log-derivative, contour count, vertical
  behaviour, and the Volterra N/M with control.
- `iterated.py`, `runall.sh` → `out/itw_*X1e+09.json`, `out/lane*.log`; `summary.py` → `out/summary.txt`;
  `projection.py` → `out/projection.txt`: the η-mechanism test.
- `errhunt.py` → `out/errhunt.txt`.
- `bdr_deletion_d1.py`, `bdr_summary.py` → `out/bdrdel_*X1e+09.json`, `out/bdr_lane*.log`, `out/bdr_summary.txt`: BDR-deletion (§D.4).
- `T_REQUEST.md`: Arb requests R1 and R2. wall3-T-telperion has been notified by SendMessage.
- Read but not modified: B's `twist.py` (sieve imported), Broucke 2409.10051 (wall2/H/refs), Broucke–Vindas 2102.08478
  (wall2/H/refs), Hilberdink–Lapidus (wall3/B/refs), F2's ladder.md, and the lead's N8 script.

- (lead, 2026-10-15) An intermediate renumbering note stood here. It was garbled by a second, accidental shift (D1's script ran on an already renumbered file) and is superseded by the final note below. Pre-change copy: out/frontier_pre_ktrenumber.md.
- (lead, 2026-10-15, final) D1 kill tests are KT31 TW feasibility, KT32 zero-free vs density, KT33 support sparsity, KT34 Prop D energy floor, KT35 η-calibration (ITW), KT36 Diamond–Zhang ch.17 object. (An earlier double shift is corrected; pre-change copy out/frontier_pre_ktfix2.md.) KT37+ belong to WALL-6.
