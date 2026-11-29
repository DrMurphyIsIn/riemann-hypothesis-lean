# V0d: a mathematical read of the two components of zeta-density-39-over-17-lean (ee2a8a32) that go beyond the literature

Track V0d of round LV-1 (lead: [session id]). Written 2026-10-18 by the V0d agent (an AI; this is
AI work, not an operator read-back). Unreviewed until bb records it. conjecture1_proved = False; nothing here is
progress on RH (a zero-density bound is a count o(T) of possible zeros, never N(sigma, T) = 0, CORE's (W)).
Governance (PLAN.md Addendum 1 section D): no contact with the external author, nothing public, every statement is
about the artefact at commit ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0 and never about its author; the repository is
AGPL-3.0-only for new material, so I quote only short excerpts with file:line and copied no code outside
lv1/V0/. Source read at lv1/V0/build/repo/lean/ (read-only; nothing built or run from it).

Context read first: lv1/V0/build/verify.md (e67f9e9b, V0b: the development is kernel-checked, Lean kernel +
nanoda via Comparator, standard axioms, Mathlib's riemannZeta; its sections 7.1-7.2 locate the two inputs),
lv1/L0/baseline.md (dd260879), lv1/L1/largevalues.md (cb4d6a98).

Labels. PROVED = derived in this memo (the exact arithmetic is in exponents.py a6dab2ca, output exponents.out
8b782219, all 34 checks pass). CITED-READ = read at the stated path and line in the repository or in a V0/L0/L1 memo.
FROM MEMORY = a classical fact I did not re-read today; marked as such and nothing load-bearing rests on it alone.
KERNEL = the Lean kernel has accepted the statement (V0b section 5-6); I did not re-run Lean.

## 0. Outcome in one paragraph

Component 1 (MathCollab.Density.zeta_density_bound, the density hypothesis for every sigma > 3/4) is NOT obtained by
squeezing the classical Weyl-bound route; the detector/mollifier layer is classical and the Weyl exponent only decides
the mollifier length (T^{1/8}) and the margin eta_0 < 1/48. The whole weight sits on one coefficient-agnostic
large-value theorem, MathCollab.Density.large_values (LargeValues.lean:78-86): for V >= N^{3/4+kappa} and
T^{1/3} <= N <= T, |W| <= C T^eps (N^2/V^2 + N^3 sqrt(T)/V^4), i.e. LV(sigma, tau) <= max(2 - 2 sigma, 3 - 4 sigma + tau/2)
on 1 <= tau <= 3 for sigma > 3/4. That is strictly beyond Guth-Maynard and Bourgain (at sigma = 13/17, tau = 3/2 it gives
47/68 against Bourgain's 14/17 and the density-hypothesis threshold 48/68; PROVED). Its proof is a Halasz-Montgomery
duality with a dyadic amplifier whose off-diagonal kernel energy is not bounded pointwise (the classical loss) but
reflected by the B-process into dual dyadic Dirichlet polynomials over local windows, fed back through the same
large-value hypothesis on every subset of W, and closed by a finite bootstrap that absorbs because N b^2 = N^3 d(T)^2/V^4
is small, which is exactly where sigma > 3/4 enters. I checked the Lean statement of every object in that chain
(dirichletPhase, detectingPolynomial, oneSeparated, the quantifier order, the scales) and found no mismatch with the
conventional reading; I also found no counterexample (the bound is weaker than Montgomery's conjecture everywhere and
coincides with the mean value theorem at tau = 1 and with the fourth-moment bound at tau = 2). So my verdict is
"valid as stated, the new idea is the reflection bootstrap", with the honest caveat that this makes the repository
contain a kernel-checked large-value theorem that would be a major result, and that the proof as written uses
|a_n| <= 1 only through one Cauchy-Schwarz step that has an l^2 analogue (section 1.6, a flag for bb). Component 2
(GuthMaynard.Improvement.middle_range_large_values) is a continuous-density version of Guth-Maynard's cubic-trace method
with two changes: the fourth moment is truncated ABOVE at the level U = N^{5/7} T^{1/14} where Huxley's bound takes
over, and the operator carries a free amplifier of length L = N^{1/7} T^{5/7} >= N, which turns GM's S_3-type term
T^2 |W|^{3/2} into (N/L) T^2 |W|^{3/2}; the five terms of the resulting cubic inequality balance exactly at the
repository's L, U, P = N^{18/7} T^{6/7} and the range [6/5, 5/3] is exactly {L >= N} and {N^7 T^3 <= P^3} (PROVED).
At tau = 6/5 the amplifier is trivial and the bound is GM's. I verified the statement and the exponent system, and
identified the new idea; I could not verify the analytic core (39,127 lines in the closure, 14,517 of them the
vendored affine Proposition 9.1) by hand, so component 2 is "could not fully determine; statement faithful; new idea
identified; kernel-checked". A structural fact for both: component 2's "classical Huxley" input is itself proved from
component 1's theorem (ClassicalLargeValues.lean:115), and the 3/(2 sigma) branch also calls it
(Stronger/ShortZeroCount.lean:34), so every over-strong statement in the repository traces to the one theorem of
section 1.

## 1. Component 1: MathCollab.Density.zeta_density_bound

### 1.1 What the kernel accepts, and what it means (CITED-READ, KERNEL)

DensityTheorem.lean:16-21:

    theorem zeta_density_bound {σ ε : ℝ} (hσ : 3/4 < σ) (hε : 0 < ε) :
        ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T → (zetaDensityCount σ T : ℝ) ≤ C*T^(2*(1-σ)+ε)

proved as `zeta_density_bound_of_weyl` (DensityConclusion.lean:37-42) applied to `actual_zeta_weyl_input`
(WeylInput.lean:13-15, the WeylPort theorem |zeta(1/2+it)| <= C (1+|t|)^{1/6+eta_0}) with eta_0 = 1/96. The count is
V0b's section 7 (Mathlib riemannZeta, zeros in 0 < Re < 1 with sigma <= Re rho, |Im rho| <= T, weighted by analytic
order); C depends on sigma and eps. Quantifiers and definitions were re-read by me and agree with V0b.

Reduction (DensityConclusion.lean:43-57, DensityDyadicSummation.lean:15-103): sigma >= 1 gives an empty count; for
3/4 < sigma < 1 the slab count on ordinates [T, 2T] is bounded eventually (DensitySlabBound.lean:16-21), extended to
all T >= 1 by a finite-range constant, summed dyadically with a geometric constant, and doubled by the conjugation
symmetry (ZetaConjugation.lean, `zetaDensityCount_le_twice_positive`). Nothing here loses an epsilon beyond the stated
12 eta accounting (DensityExponentAccounting.lean:99-110). This layer is routine and I have no remark on it.

### 1.2 The classical route, for comparison

FROM MEMORY unless marked: Ingham's convexity theorem says that |zeta(1/2+it)| << t^c gives A(sigma) <= 2(1+2c)
uniformly; with the Weyl exponent c = 1/6 that is A <= 8/3, which is weaker than Ingham's 3/(2 - sigma) everywhere,
and with c = 0 (Lindelof) it is the density hypothesis, with A <= 0 for sigma > 3/4 by Halasz-Turan (TTY Theorem 46,
CITED-READ via L0 section 2.2). The density hypothesis is known unconditionally only for sigma >= 25/32 (Bourgain
2000; Table 2 row 9/(8(2 sigma - 1)), CITED-READ via L0 2.3) and Huxley's method gives it for sigma >= 5/6 (TTY Theorem 48,
CITED-READ via L0). So a Weyl-strength pointwise bound has never been the input that gives the density hypothesis
anywhere below 25/32. The repository's proof does not change that logic: the Weyl bound plays no role in the
large-value step. It is used only to make the detector cheap (section 1.3(a)).

### 1.3 Reconstruction of the proof, step by step

(a) Zero detection (classical). Parameters X = 2 T^{1/8} and Y = T (DetectorParameters.lean:16-18, `firstDetectorX`,
`firstDetectorY`). The detector is the Mellin-smoothed mollified polynomial sum_n a_n e^{-n/Y} n^{-rho} with
a_n = sum_{d | n, d <= X} mu(d) (MollifierCoefficients.lean, `zetaMollifier`, CITED-READ via L0 section 5 and 8.4),
contour-shifted to Re s = 1/2 (DetectorContour.lean, RectangleResidue.lean, GammaStrip.lean). The half-line integral
is bounded by |M_X(1/2+it)| <= 2 X^{1/2} times the Weyl bound, so its size is
sqrt(X) Y^{1/2-beta} T^{1/6+eta_0} <= sqrt(2) T^{-1/48+eta_0} for beta >= 3/4 (DetectorParameters.lean:21-23,
`first_detector_error_scale`, exact), which tends to 0 iff eta_0 < 1/48 (:41-42). PROVED: 1/16 + 1/6 = 11/48 and
1/2 - 3/4 + 11/48 = -1/48; the detection in fact works for every beta > 35/48 + eta_0, so 3/4 is not where the
detector binds. Outcome (FixedDetectorCover.lean:86-97, `fixedDetector_cover_of_zeta_bound`): for T large, every zero
with Re rho >= sigma >= 3/4 and T <= |Im rho| <= 2T has a dyadic block N in (T^{1/8}, T log^2 T) and a Taylor component
j with |D_{N,j}(Im rho)| >= N^sigma/(40 log T). This is the standard "some dyadic piece is >= 1/log T" conclusion.

(b) Raising to powers (classical). PoweredDetectorFamily.lean:14-24 and :61-69: each detected block is raised to the
power k = detectorPower T N so that the scale L = 2^j N^k lies in [sqrt(T), 32 T log^2 T] (`poweredDetectorFamily_scales`,
:37-57), the coefficients of D^k are normalised by a divisor bound to be 1-bounded
(`normalizedPoweredCoefficient`, DetectorNormalization.lean:74), and the detected value becomes
V_L = L^sigma T^{-2 eta} (:68). The family is fixed before any zero (it depends on T only). Nothing new.

(c) Counting (classical). IndexedZeroLargeValues.lean:19-31 `zetaSlab_large_values_cover_indexed`: given at most B
zeros (with multiplicity) per unit ordinate bin (`zeta_local_multiplicity_bound`, LocalZeroCount.lean: B = C log(2T)
from Jensen), a set R of representatives with 1-separated ordinates and count <= 2 B |R| exists
(`zetaSlab_separated_representatives`, ZeroSeparation.lean), and every representative is detected by some member of
the family, so |R| <= sum over the family of the large-value bound at (L, V_L). Fine.

(d) The large-value theorem, which carries everything. LargeValues.lean:78-86, quoted in full because it is the
object of this read:

    theorem large_values {κ ε : ℝ} (hκ : 0 < κ) (hε : 0 < ε) :
        ∃ C : ℝ, 0 < C ∧ ∀ (T V : ℝ) (N : ℕ) (a : ℕ → ℂ) (W : Finset ℝ),
          2 ≤ T → 0 < N → 0 < V → T^(1/3 : ℝ) ≤ (N : ℝ) → (N : ℝ) ≤ T →
          (N : ℝ)^(3/4+κ) ≤ V →
          (∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1) →
          (∃ t₀ : ℝ, ∀ t ∈ W, t₀ ≤ t ∧ t ≤ t₀+T) →
          (∀ t ∈ W, ∀ u ∈ W, t ≠ u → 1 ≤ |t-u|) →
          (∀ t ∈ W, V ≤ ‖detectingPolynomial N a t‖) →
          (W.card : ℝ) ≤ C*T^ε*((N : ℝ)^2/V^2+(N : ℝ)^3*Real.sqrt T/V^4)

with `detectingPolynomial N a t = ∑ n ∈ Finset.Ioc N (2*N), a n * dirichletPhase ((n : ℝ)/N) t`
(LargeValueDefinitions.lean:16-17) and `dirichletPhase x v = Complex.exp (Complex.I * ((v * Real.log x : ℝ) : ℂ))`
(ReflectionDefinitions.lean:14-15), i.e. D(t) = sum_{N < n <= 2N} a_n (n/N)^{it}, whose norm is |sum a_n n^{it}|.
Fidelity check (CITED-READ): the coefficient bound is on exactly the summation range; W is any finite set of reals,
1-separated, inside an interval of length T; V is any positive real with N^{3/4+kappa} <= V; N is a natural number in
[T^{1/3}, T]; C depends on kappa and eps only. In TTY's normalisation (T = N^tau, V = N^sigma) this is

    LV(sigma, tau) <= max(2 - 2 sigma, 3 - 4 sigma + tau/2)    for sigma > 3/4, 1 <= tau <= 3.    (R)

Where it is applied (DensitySlabBound.lean:25-53 with DensityExponentAccounting.lean:42-88): scales L in
[sqrt(T), 32 T log^2 T], V_L = L^sigma T^{-2 eta}; the term L^2/V_L^2 <= T^{2-2 sigma + 4 eta} log, and the term
L^3 sqrt(T)/V_L^4 = L^{3-4 sigma} T^{1/2 + 8 eta} is largest at the smallest scale L = sqrt(T) because 3 - 4 sigma < 0,
where it equals T^{(3-4 sigma)/2 + 1/2} = T^{2 - 2 sigma} (PROVED; the docstring at :40-41 says exactly this). Summing the
O(log^2 T) scales gives N(sigma, T) << T^{2-2 sigma + 12 eta}. So the density hypothesis for sigma > 3/4 is (R) at the
single point tau = 2 plus monotonicity; nothing else is used.

(e) The proof of (R). Notation: b := N d(T)/V^2 (`bootstrapScalar`, LargeValueDefinitions.lean:33-34; d(T) is the
maximal divisor count up to 32(T+1), :30-31), P_M(v) := sum_{M <= q < 2M} (q/M)^{iv} (`dyadicPolynomial`,
ReflectionDefinitions.lean:38-39), E_M(U) := sum_{t,u in U} |P_M(t-u)|^2 (`completePairEnergy`, :41-42),
K_L(v) := sum_n w(n/L) (n/L)^{iv} with w a fixed smooth cutoff supported in [1/2, 5] and equal to 1 on [1, 4]
(ComparisonCutoff.lean:16-18), h_L(v) := K_L(v) - L int w(x) x^{iv} dx (`hKernel`, :34-36, the Poisson-centred kernel),
and Q(L, U) := sum_{t,u in U} |h_L(t-u)|^2 (`kernelEnergy`, LargeValueDefinitions.lean:19-20).

  Step A (diagonal, ComparisonAlgebra.lean:27-28). By the Gram identity
  E_M(U) = sum_{q,r in [M,2M)} |sum_{t in U} (q/r)^{it}|^2 (:16-20), the diagonal q = r gives E_M(U) >= M |U|^2.

  Step B (comparison, Comparison.lean:170-176 `uniform_comparison`). For U subset of W with |D| >= V on U and
  N M <= 8(T+1):

      E_M(U) <= C_w b N M^2 |U| + b^2 Q(N M, U).

  How (CITED-READ, :15-52 and ComparisonAlgebra.lean:60-84): write each Gram entry as sum_t g(t) = sum_t g(t) D(t)/D(t)
  = sum_n a_n sum_t (n/N)^{it} g(t)/D(t) and apply Cauchy-Schwarz in the N coefficients
  (`detecting_insertion_bound`); the products (n/N)^{it} (q/M)^{it} = (nq/(NM))^{it} are grouped by m = nq with
  multiplicity <= d(T) and extended to the smooth cutoff w(m/(NM)) (ProductGrouping.lean, `product_grouping_cutoff`);
  expanding the square in m and summing over r produces exactly
  N d(T) sum_{t,u} K_{NM}(t-u) conj(P_M(t-u)) / (D(t) conj D(u)) (`comparisonExtension_identity`); the divisor
  |D(t) D(u)| >= V^2 turns N d(T)/V^2 into b; the continuous part L int w x^{iv} of K_{NM} decays like (1+|t-u|)^{-2}
  (ComparisonCutoff.lean:46-47) and gives the near-diagonal term b (NM) M C |U| = C b N M^2 |U| using 1-separation
  (Packing.lean, `separated_decay_pairs`); the centred part h_{NM} is handled by 2xy <= x^2 + y^2 as
  b |h| |P_M| <= (b^2/2)|h|^2 + (1/2)|P_M|^2, and the (1/2) E_M(U) is moved to the left (:129-168, :199-202). This is
  the Halasz-Montgomery duality with the amplifier P_M; nothing beyond Cauchy-Schwarz.

  Step C (bootstrap, UniformThreshold.lean:99-104 `uniform_absorbed_kernel`). For T >= T_0(kappa, w), for every
  nonempty U subset of W and every N <= L <= 8(T+1):

      N b^2 <= 1   and   Q(L, U) <= B_0 b |U| (L^2 + N diam(U)),

  with diam(U) = 1 + (max U - min U) (`localDiameter`) and B_0 = B_0(w). How:
  (C1, reflection) Q(L, U) is split into the diagonal (h_L(0) = O(L^{1-A}), ReflectionDefinitions.lean:200-204) and
  dyadic shells H <= |t-u| < 2H (BootstrapShells.lean, `kernelEnergy_le_dyadic_shells`). For v in [H, 2H),
  h_L(v) = L sum_{m != 0} int w(x) e^{i(v log x - 2 pi m L x)} dx by Poisson summation; modes outside the band
  m in [H/(20 pi L), 4H/(pi L)] (`inReflectionBand`, :48-49) decay like (H + |m| L)^{-A} (:84-93, :123-164); for the
  in-band modes the cutoff is written by Mellin inversion on Re s = 1 (MellinKernel.lean:14, `mellinLine`), and after
  the substitution z = m L x the mode integral is (1/2 pi) int W(r) (mL)^{i(r-v)} refKernel(H, v, r) dr with
  refKernel(H, v, r) = int_{H/(40 pi)}^{20 H/pi} z^{-1} e^{i((v-r) log z - 2 pi z)} dz (:207-208, :218-222), bounded by
  |refKernel|^2 <= 2000/H uniformly in r by a van der Corput second-derivative estimate with no sign condition on the
  frequency (:243-249, AllFrequency.lean:19-20). This is the B-process: the length-L kernel at distance v ~ H becomes
  L H^{-1/2} times a dual Dirichlet polynomial sum_{m in band} (mL)^{-iv} of length ~ H/L, the Mellin frequency r
  entering only as the unimodular coefficient (mL)^{ir} (BandEnergy.lean:14-15 `bandPhaseSum`, DyadicBlocks.lean:155-159
  `blockCoefficient`, `blockPolynomial`). FROM MEMORY: this is the classical reflection of
  sum_{n ~ L} n^{iv} into sum_{m ~ v/L} m^{-iv}; nothing unusual yet.
  (C2, coefficient domination over complete local pairs) The shell pairs are enlarged to all ordered pairs of the
  local windows U_j = U cap [jH, (j+3)H) (ReflectionDefinitions.lean:53-54, LocalCover.lean `close_pairs_le_local_pairs`;
  each point lies in exactly three windows, `sum_card_localSet`), the band is cut into <= 10 dyadic blocks
  (DyadicBlocks.lean:103-105), and the key observation CompletePairs.lean:38-41 is used: for a COMPLETE set of ordered
  pairs, sum_{t,u in U_j} |sum_q c_q (q/M')^{i(t-u)}|^2 = sum_{q,q'} c_q conj(c_{q'}) |sum_t (q/q')^{it}|^2 is a form
  with nonnegative Gram entries, so unimodular-or-zero coefficients are dominated by all-ones coefficients:
  <= E_{M'}(U_j). Hence (Reflection.lean:94-99, ReflectionAssembly.lean:160-163):

      shell(L, H, U) <= R_w (L^2/H) sum_{M' in blocks(L,H)} sum_j E_{M'}(U_j) + O(|U|^2 L^{2-2A}).

  This is where the argument departs from Halasz-Montgomery-Huxley, which at this point bounds the kernel pointwise
  by |t-u|^{1/2} (FROM MEMORY). Here the kernel energy over the shell is a sum of pair energies of DUAL dyadic
  polynomials of length M' ~ H/L on local windows, with the prefactor L^2/H.
  (C3, feed back) Each E_{M'}(U_j) is bounded by Step B (valid for U_j subset of W, with N M' <= 8(T+1) since
  M' L <= 4H/pi <= 4T/pi, ReflectionApplication.lean:24-40) by C b N M'^2 |U_j| + b^2 Q(N M', U_j), and Q(N M', U_j) by
  the finite supremum B := sup over nonempty U subset of W and L in [N, 8(T+1)] of Q(L, U)/(b |U| (L^2 + N diam U))
  (BootstrapSupremum.lean:51-57 `bootstrapBound`; finite because the family of subsets is finite and the kernel is
  bounded, :16-49, :64-87). Since (L^2/H) M'^2 <= 16 H and diam(U_j) <= 4H (BootstrapShell.lean:59-69, :20-57):

      shell(L, H, U) <= C' b N H |U| + C' B b^3 |U| (N^2 H + N L^2) + E T^{-100}       (BootstrapShell.lean:118-124).

  (C4, sum the shells and absorb) Summing H dyadic up to diam(U) (sum H <= 2 diam, number of shells <= log_2(2T)):
  Q(L, U) <= 2C' b N diam |U| + C' B b^3 |U| (2 N^2 diam + N L^2 log(2T)/log 2) + E T^{-90}
  (BootstrapAbsorption.lean:15-22). Dividing by b |U| (L^2 + N diam) and taking the sup over the family:
  B <= C_0 + C_1 N b^2 log(2T) B (:81-84 `bootstrap_absorption_inequality`; the two inner bounds are
  N^2 diam <= N (L^2 + N diam) and N L^2 log <= log N (L^2 + N diam), :107-113). When C_1 N b^2 log(2T) <= 1/2 this gives
  B <= 2 C_0 (:134-144). And N b^2 = N^3 d(T)^2/V^4 <= d(T)^2 N^{-4 kappa} <= C T^{-kappa} by the hypothesis
  V >= N^{3/4+kappa}, N >= T^{1/3} and d(T) <= C T^{kappa/6} (UniformThreshold.lean:15-62, DivisorGrowth.lean:103), so
  the threshold T_0 depends on kappa and w only (:76-96). THIS is the only place where sigma > 3/4 is used in the
  large-value theorem, and it is used exactly as "N^3/V^4 -> 0".

  Assembly (LargeValuesOptimization.lean:14-47, :50-94, :97-128). Steps A, B, C at the top level with U = W,
  diam(W) <= T + 1: M r^2 <= E_M(W) <= C b N M^2 r + b^2 B b r (N^2 M^2 + N (T+1)), hence
  r <= (C + B) b N M + B b^3 N (T+1)/M (using b^2 N <= 1). The integer M = ceil(b sqrt(T)) balances the two terms
  (`optimal_integer_scale`, :50-59) and gives r <= C'' (b N + b^2 N sqrt(T)) = C'' (N^2 d/V^2 + N^3 d^2 sqrt(T)/V^4); the
  divisor factors are <= T^eps (LargeValues.lean:14-75) and T < T_0 is absorbed into the constant (:59-73). That is (R).

(f) Where 3/4 comes from, in one line each. In the detector: beta > 35/48 + eta_0 would do (PROVED), so 3/4 is slack
there. In the large-value theorem: the bootstrap absorbs iff N b^2 = N^3 d^2/V^4 is small, i.e. V > N^{3/4} d^{1/2};
this is the real threshold. The 1/48 in the Weyl hypothesis is 1/4 - 1/6 - 1/16 (mollifier T^{1/8}, Y = T).

(g) Exponent arithmetic (PROVED, exponents.out). (R) at sigma = 3/4 equals the mean value theorem (1/2) at tau = 1 and
the fourth-moment bound 4 - 4 sigma (1) at tau = 2, and interpolates them with slope 1/2 in tau; the known bounds
between (MVT slope 1, Huxley 4 + tau - 6 sigma, GM tau + 12/5 - 4 sigma, Lemma 33 closure 2 + tau - 4 sigma) are all
worse there: at (3/4, 3/2) they give 1, 1, 9/10, 1 against (R)'s 3/4. At sigma = 13/17: (R) gives 47/68, the
density-hypothesis requirement 3 - 3 sigma is 48/68, and the best known (Bourgain, L1 l.148 from the ANTEDB polytopes)
is 14/17 = 56/68. (R) is not uniformly stronger than the literature: at sigma = 7/8, tau = 13/8 it gives 5/16 while
Jutila k = 2 gives Montgomery's 1/4. (R) is never below max(2 - 2 sigma, min(2 - 2 sigma, tau)), so no known extremal
example (TTY Lemma 29, GM footnote 1; CITED-READ via L1 section 0) contradicts it: it is weaker than Montgomery's
conjecture everywhere.

### 1.4 The step where it improves on the classical route, and why it is valid (if it is)

The classical Halasz-Montgomery-Huxley argument (FROM MEMORY) is Steps A-B with M = 1 and no amplifier, followed by a
POINTWISE bound |K_N(t-u)| << |t-u|^{1/2} (van der Corput) on the off-diagonal kernel, which yields
r V^2 << N^2 + N r T^{1/2} and then Huxley's subdivision. The repository never bounds the kernel pointwise. It bounds
the l^2 energy of the centred kernel over pairs of W, and does so recursively: the energy at length L and distance H is,
by the B-process, (L^2/H) times pair energies of dual polynomials of length H/L on windows of length 3H; those pair
energies are again controlled by the large-value hypothesis |D| >= V on the window (Step B), which brings in the
kernel energy at the longer length N H/L on the window, and so on. The recursion closes because each round costs a
factor N b^2 = N^3 d^2/V^4 < 1. Two devices make the recursion legal: the Mellin frequency of the reflected kernel is
absorbed as a unimodular coefficient and removed by coefficient domination, which requires COMPLETE pair sets (hence
the local windows and the factor 3), and the self-reference is organised as a finite supremum over all nonempty
subsets of W and all lengths, so that the "absorption" is a genuine inequality B <= C_0 + (1/2) B for a finite number
B, not a circular argument. I checked each of these steps against the Lean statements (section 1.3(e)) and the
bookkeeping closes as described; the kernel has checked the proofs.

Where the method loses relative to Montgomery's conjecture (and why it does not prove it): the enlargement of shell
pairs to complete local pairs adds the t = u diagonal of the dual pair energy, M'^2 |U_j| per window, which after the
(L^2/H) prefactor is ~ H |U| per shell and ~ N diam(U) |U| b after Step B; this is the "N diam U" term in Step C, and
at the top level it is the b^3 N T/M term that forces M ~ b sqrt(T) and the answer b^2 N sqrt(T) instead of b N. So
the argument knows exactly how far it falls short of Montgomery: by the factor b sqrt(T) = N d sqrt(T)/V^2.

Consistency checks (PROVED): (i) feeding (R) into TTY's Corollary 43 (CITED-READ via L0 2.2) with tau_0 = 3/2 (so (33)
is vacuous) requires max(2 - 2 sigma, 3 - 4 sigma + tau/2) <= (2 - 2 sigma) tau on [1, 3/2], which holds for all
sigma > 3/4 because the second branch is tight exactly at tau = (3 - 4 sigma)/(3/2 - 2 sigma) = 2; so A(sigma) <= 2 for
sigma > 3/4 follows from (R) by the published machinery without any Weyl input at all. The repository's own detection
route is just an alternative. (ii) Feeding (R) and Heath-Brown's twelfth moment (TTY (25), LV_zeta <= 2 tau - 12(sigma - 1/2),
CITED-READ via L0) into Corollary 43 with tau_0 = 2 sigma gives A(sigma) <= 3/(2 sigma) for sigma >= 3/4, which is exactly
the repository's `Stronger.stronger_density_bound_native` branch, and that branch indeed calls `large_values`
(Stronger/ShortZeroCount.lean:34, CITED-READ). So the two over-strong lemmas that V0b flagged are one theorem seen
twice.

### 1.5 What I looked for and did not find

Statement mismatches: none. Checked (CITED-READ): dirichletPhase is exp(i v log x) with the real logarithm;
detectingPolynomial sums over exactly Ioc N (2N); the coefficient bound covers that range; oneSeparated is
1-separation of distinct points; the location hypothesis is an interval of length T; T^{1/3} <= N <= T and
N^{3/4+kappa} <= V are real-power inequalities on a natural N; the conclusion is a real inequality on Finset.card with
Real.sqrt and Real.rpow; C is chosen before T, V, N, a, W; no instance or implicit argument beyond kappa, eps. In the
density application: the family scales satisfy sqrt(T) <= L and 2L <= 32 T log^2 T, V_L = L^sigma T^{-2 eta} >= L^{3/4+kappa}
because sigma - 4 eta >= 3/4 + kappa and L >= sqrt(T) (DetectorAdmissibility.lean:50-79), the ambient height is
H = 32 T log^2 T with H^{1/3} <= sqrt(T) eventually (:13-32), and the representatives are 1-separated and detected.
Vacuity: the hypotheses are satisfiable (a_n = 1, W a single point near 0 has |D| = N >= V) and the conclusion is
nontrivial (N^3 sqrt(T)/V^4 <= N^{-4 kappa} sqrt(T) << T).

Counterexamples to (R): none known to me. (R) is weaker than Montgomery's conjecture, and the only published lower
bound (TTY Lemma 29, CITED-READ via L1) is min(2 - 2 sigma, tau). I tried the single-block and multi-block
concentrations in the l^2-normalised setting (section 1.6) and they do not enter the range tau >= 1, sigma > 3/4.

### 1.6 One flag for bb: the proof is essentially an l^2 argument

The hypothesis |a_n| <= 1 is consumed at exactly one place in the large-value proof: `norm_sum_mul_sq_le`
(ComparisonAlgebra.lean:46-57, |sum a_n f_n|^2 <= |S| sum |f_n|^2), which has the l^2 analogue
|sum a_n f_n|^2 <= (sum |a_n|^2)(sum |f_n|^2) with the same conclusion when sum |a_n|^2 <= N; the other use
(`detectingPolynomial_norm_le`, LargeValueDefinitions.lean:55-64, giving V <= N) also survives. The divisor grouping,
reflection and bootstrap never look at a. So, as far as I can see, the same proof gives (R) for coefficients with
sum_{N<n<=2N} |a_n|^2 <= N. Guth-Maynard stress that their method needs l^infinity (Remark after Lemma 11.4, CITED-READ via
L0 1.4), and Montgomery's original l^2 conjecture is false (Bourgain 1991, CITED-SECOND via L0 1.3). I checked the
obvious l^2 counterexample family (a single block of length K at amplitude sqrt(N/K), large values |D| ~ sqrt(NK) on
~ N^2/K^3 points up to height ~ N^2/K^2; with V = N^sigma this is tau = 4 - 4 sigma, which is < 1 for sigma > 3/4, so
outside (R)'s range, and at sigma = 3/4, tau = 1 it gives N^{1/2} = (R)); multi-block variants with amplitude boosts do
not reach tau >= 1 either (FROM MEMORY computations, exact in exponents only). So I have no contradiction, but the
l^2 nature of the argument is the thing a referee would examine first, and if Bourgain's 1991 example lives in
sigma > 3/4, 1 <= tau <= 3, then MY READING of the proof is wrong somewhere (the Lean theorem would stand regardless,
since it is l^infinity). bb or the lead should check Bourgain's construction against (R) in the l^2 form.

### 1.7 Verdict, component 1

Valid as a kernel-checked theorem whose statement means what it says (sections 1.1, 1.3(d), 1.5); the new idea is the
reflection bootstrap of section 1.3(e)/1.4: the Halasz-Montgomery off-diagonal kernel is never bounded pointwise but
its energy over pairs of W is reflected into dual dyadic polynomials and fed back through the large-value hypothesis on
subsets of W, closed by a finite supremum that absorbs because N^3 d^2/V^4 < 1, which is where sigma > 3/4 enters.
The Weyl bound is a detector convenience, not the source of the gain. The result would be a major new large-value
theorem (section 1.3(g)); I could not refute it and I could not find a weaker reading of it. Not established by me:
the truth of the mathematics beyond the kernel's certificate, and the l^2 question of 1.6.

## 2. Component 2: GuthMaynard.Improvement.middle_range_large_values

### 2.1 Statement and fidelity (CITED-READ, KERNEL)

Target.lean:17-30 `CandidateMiddleRangeEstimate`, proved by MiddleLargeValues.lean:14 (axioms standard, V0b 5.1):
for every eps > 0 there is C such that for all real N >= 2, N^{6/5} <= T <= N^{5/3}, V > 0, 1-bounded a on
(floor N, floor 2N], W 1-separated in [t_0, t_0 + T] with V <= |boundedPolynomial N a t| on W,
|W| <= C N^eps (N^2/V^2 + N^{18/7} T^{6/7}/V^4), where
`boundedPolynomial N a t = ∑ n ∈ Finset.Ioc ⌊N⌋₊ ⌊2 * N⌋₊, a n * Complex.exp (((t * Real.log ((n : ℝ) / N) : ℝ) : ℂ) * Complex.I)`
(:10-12). Same reading as component 1's polynomial with a real N; agrees with L0 8.2 and V0b 7.1. In exponent form
LV(sigma, tau) <= max(2 - 2 sigma, 18/7 + 6 tau/7 - 4 sigma) on 6/5 <= tau <= 5/3, all sigma.

### 2.2 Reconstruction of the proof

Split at U := middleThreshold N T = N^{5/7} T^{1/14} (MiddleRangeScales.lean:11), with
L := middleLength = N^{1/7} T^{5/7} (:10) and P := middleMoment = N^{18/7} T^{6/7} (:12). The identities
N L U^2 = P, N^4 T^2/L = P^{3/2}, N^5 L T = P^2, T N^4/U^4 = N L, T N^4/U^6 = P/U^4 are exact (PROVED, exponents.out;
the repository proves them in MiddleRangeIdentities.lean).

High branch V >= U (MiddleLargeValueBranches.lean `middle_large_values_high`): the classical Huxley bound
N^2/V^2 + T N^4/V^6, and T N^4/V^6 <= P/V^4 iff V >= U (`middle_high_threshold_budget`). The Huxley bound is
`classical_large_values` (ClassicalLargeValues.lean:107-114), whose proof (:115, :120-134) uses the separated second
moment (mean value theorem) for V <= 16 N^{3/4 + eps/8}, where T N/V^2 <= T N^4/V^6, and
MathCollab.Density.large_values of section 1 above it, where N^3 sqrt(T)/V^4 <= T N^4/V^6 iff V^2 <= N sqrt(T).
So the "classical" input of component 2 is proved from component 1's theorem, not from Huxley's argument
(CITED-READ). U >= N^{3/4} iff tau >= 1/2 (PROVED), so the high branch is always inside (R)'s range.

Low branch 1 <= V <= U (MiddleLowLargeValues.lean:41-82). Define the truncated density
mu(t) := beta(t/T) |D(t)|^2 1_{|D(t)| <= U} and the removed density beta |D|^2 1_{|D| > U}
(SourceTailConditional.lean:11-14; beta = `fixedTimeCutoff` is comparisonCutoff(s + 2), equal to 1 on [-T, 2T] and
supported in [-2T, 3T], FixedCutoffs.lean:47 and TruncatedSourceAttachment.lean:42-53). Let M := int mu^2, the fourth
moment of D truncated ABOVE at U, and H := int (removed density). Two inputs:
  (i) `middle_fourth_moment` (MiddleFourthMoment.lean:14-20): M <= C N^eps P.
  (ii) `quartic_extraction` (QuarticExtraction.lean:15-27): |W| <= C ((R+1) N^eps (N^2/U^2 + T N^4/U^6) + M/V^4) for
       any radius R with C N^4/R^q <= V^4/2 (a Schwartz reproducing kernel of decay q, SourceQuarticKernel.lean,
       SourceReproducingKernel.lean; the "bad cells" where |D| > U are counted by the classical bound at level U,
       QuarticBadCells.lean, the rest by the truncated moment).
Then N^2/U^2 + T N^4/U^6 <= 2 P/U^4 <= 2 P/V^4 (:14-39, exact scalar algebra; needs L >= N) and the two together give
|W| <= C N^eps P/V^4. V < 1 is trivial (MiddleLargeValues.lean:30-45).

The analytic core is (i). It is the cubic inequality `middle_source_moment_raw` (MiddleMomentRaw.lean:13-24),
obtained from `fixed_truncated_source_moment_raw` (TruncatedSourceMomentRaw.lean:14-27) at the length 5L:

    M^3 <= S N^delta [ (N L U^2)^3
                      + (N^4/L) C (5T)^eps ( 25 T^2 M^{3/2} + 5 T L D (N^2 + H) M + 3060 D N^3 L T^3 log^2(2N) )
                      + 5 N^5 L T M ],

which `normalized_moment_power_absorption` (MomentScalarClosure.lean:43) turns into M <= C' N^eps P once the five
terms are compared with P^3, P^{3/2} M^{3/2}, P^2 M (MiddleFourthMoment.lean:21-94). The inequality itself is the
product of two theorems:
  (S) the spectral step `source_spectral_scale` (SpectralScaleBudget.lean), from `source_spectral_raw` and
      `actual_spectral_mass_bound` (SpectralMassAssembly.lean): for any nonnegative mu <= min(|D|^2, B) supported in an
      interval of length T,
      M^3 <= C N^delta [ (N L B)^3 + (N^4/L) |Cubic(mu, h_L)| + N^5 L T M ],
      where Cubic(mu, K) := int K(t_1-t_2) K(t_2-t_3) K(t_3-t_1) d(mu dt)^3 (CubicKernel.lean:12-13, CubicTimeMeasure.lean:13)
      and h_L is the centred kernel sum_{d in [L/2, 5L]} w(d/L)^2 (d/L)^{is} - L int w^2 x^{is} (CenteredPoisson.lean:14-16
      with LogModulated.lean:11-12), the same Poisson-centred object as component 1's hKernel with cutoff w^2. The
      operator behind it is an amplified Dirichlet operator: columns indexed by q in [L/N, 2L/N]
      (`amplifierColumns`, AmplifierArithmetic.lean:17), each column the polynomial D(t) q^{it} re-expanded on the
      frequencies d = q n (`amplifierMatrix`, :21-22), every column having L^2(mu)-mass exactly M
      (AmplifierSynthesis.lean:94-97 docstring), so the top singular value squared is >= M/(divisor bound times N); the
      operator G G* on L^2(mu) is the discrete kernel operator of length L, split as continuous + centred
      (`operatorContinuous`, `operatorDiscrete`), the continuous part has norm <~ L B (this is the (N L B)^3 term, GM's
      Lemma 4.2 removal of the zero mode), the mixed trace tr(C H^2) is bounded by C N^eps L^2 N T M
      (`operator_source_mixed`, OperatorSourceMixed.lean), and tr(H^3) is the cubic. The factor N^4/L is
      (N+1)^3 times 2N/L (SourceSpectralRaw.lean statement); I did not verify the 2N/L by hand.
  (C) the cubic step `centered_restricted_cubic` (CenteredRestrictedCubic.lean): for T^{4/5} <= L <= T and any level
      Lambda >= 0,
      |Cubic(mu, h_L)| <= C T^eps [ T^2 M^{3/2} + T L Lambda M + T L (int mu) (int_{|mu^hat| > Lambda} |mu^hat|^2) ],
      with Lambda := D (N^2 + H), for which `boundedPolynomial_source_tail` (SourceDirichletTail.lean) bounds the
      Fourier mass of mu above Lambda by C N^2 T log(2N), and int mu <= 612 T N log(2N) (`fixed_truncated_source_mass`).
      FROM MEMORY as interpretation: the Fourier transform of beta |D|^2 is concentrated at the frequencies
      log(n/n'); its large values, above ~ N^2, sit at log(p/q) with p, q <~ T/N (ratios with small numerator and
      denominator, the structure GM find after Proposition 9.1), and their total mass is ~ T N^2 log, dominated by
      the spike at frequency 0 (mass (TN)^2/T). The truncation at U is what makes this a statement about mu rather
      than about W, at the price of the removed mass H, which `fixed_source_removed_mass` (RemovedMassBound.lean:93)
      bounds by K N^theta (N^2 + T N^4/U^4) = K N^theta (N^2 + N L) using the classical bound at levels >= U. The
      affine input is GM's Proposition 9.1 in the vendored McColm formalization
      (AffineSource/LargeValuesAffineIteration.lean:9855 `gmAffine_proposition9_1_native`, Foundation.lean:2 provenance
      line), used through `mixed_height_affine` / `unequal_height_affine` (MixedHeightTheorem.lean:19,
      UnequalHeightTheorem.lean:51) in the unequal-scale form
      J <= C T^eps (R^2 K^4 (int f)^2 + R K^3 int f^2) for scales M_1, M_3 <= R, M_2 <= K <= R.

The five-term balance (PROVED, exponents.out): with the repository's L, U, P the five terms of the cubic inequality
compare with P^3 as follows. (N L U^2)^3 = P^3 by the definition of U given L. (N^4 T^2/L) M^{3/2} <= P^{3/2} M^{3/2}
iff L >= N^{1/7} T^{5/7}, with equality at the repository's L: this is the balance that fixes L. The removed-mass term
N^4 T (N^2 + H) M with H <~ N^2 + N L: the N^6 T part is <= P^2 iff tau >= 6/5, and the N^8 T^2/U^4 part is <= P^2 iff
U >= N^{5/7} T^{1/14}, with equality: this fixes U. N^7 T^3 <= P^3 iff tau <= 5/3: this is the upper end of the range.
N^5 L T = P^2 exactly. And L >= N iff tau >= 6/5: the lower end. So every exponent in the theorem is forced by this
system, and the range [6/5, 5/3] is exactly where the system is consistent.

### 2.3 Comparison with Guth-Maynard sections 9-12

GM's assembly (12.1) (CITED-READ via L0 1.4) is the discrete version of the same cubic inequality: |W|^3 V^6 <~ N^3
(N^3 |W| + S_1 + S_2 + S_3) with S_3 <~ T^2 |W|^{3/2} + T N |W|^{1/2} E(W)^{1/2}, and their remark (CITED-READ via L0 1.5)
is that in the critical case S_1, S_2 and the energy bound are best possible, so any improvement must come from S_3.
Putting M = |W| V^4 into the repository's inequality, the term (N^4 T^2/L) M^{3/2} is N^3 T^2 |W|^{3/2} V^6 times N/L,
i.e. GM's S_3 leading term T^2 |W|^{3/2} multiplied by N/L. That is the gain, and it is bought by (a) the amplifier of
length L/N in the operator, which costs the new term N^5 L T M (the mixed trace) and the divisor factors, and (b) the
continuous density mu in place of the point set W, so that the "energy" input is the Fourier tail of mu rather than
E(W). At T = N^{6/5}: L = N^{1/7 + 6/7} = N (no amplifier), U = N^{4/5}, P = N^{18/5} (PROVED), and the bound is GM's
Theorem 1.1 term N^{18/5}/V^4. For tau > 6/5 the amplifier length L/N = N^{-6/7} T^{5/7} grows and the bound grows with
slope 6/7 in tau instead of the slope 1 of Huxley subdivision (18/7 + 6 tau/7 = 12/5 + tau at tau = 6/5, smaller
above; PROVED). L0 8.4 had already observed that the claim improves GM's (12.1) piece 2 - 4 sigma + 4 tau/3 by
(10 tau - 12)/21 and that this is an S_3 improvement; the reading above says how: by an amplifier parameter that GM
do not have (in their discrete formulation the amplifier would destroy the uniform lower bound |D| >= V; in the
density formulation every amplified column has the same L^2(mu)-mass, which is what the spectral step uses).

I note also that for sigma > 3/4 component 1's theorem is stronger than component 2's bound throughout the middle
range (N^3 sqrt(T) <= N^{18/7} T^{6/7} iff tau >= 6/5, PROVED), so the new content of component 2 is for sigma <= 3/4,
exactly where it is used (9/13, 5/7], and the density conversion 18/(7 sigma + 3) via Corollary 43 with
tau_0 = (3 + 7 sigma)/6 is V0b 7.1's computation (re-checked: 39/17 at 9/13, 9/4 at 5/7, and 48/13 - 3 = 9/13).

### 2.4 What I could not determine

The analytic core is 212 modules and 39,127 lines in the import closure of MiddleLargeValues (computed with a script
over the `import` lines; 14,517 of these are the four AffineSource files vendored from smccolm/Lean at 6e2d10c6, MIT-0,
and 826 of the MathCollab.Density lines are component 1's reflection/comparison machinery reused: Reflection,
Comparison, BootstrapAbsorption, LargeValues are in the closure). I read the statements of the spine
(sections 2.2) and the definitions they rest on, and I verified the exponent system and the statement fidelity. I did
not verify by hand: the spectral step's factor 2N/L and its treatment of tr(C^3), tr(C^2 H), the mixed-trace bound,
the cubic step's T^{4/5} <= L hypothesis and its three terms, the Fourier-tail theorem, or the unequal-scale affine
theorem. Two module docstrings disclaim their own content ("These are NOT a formalization of the affine lemma or
cubic trace theorem", Gate.lean:6-8; "This file does NOT prove the Poisson truncation, divisor bound, or published
affine theorem", UniformReduction.lean:6-8); both are scalar helper files whose names overstate nothing, and the actual
affine theorem is the AffineSource one; this is a wording oddity, not a gap. The kernel accepts the whole chain
(V0b 5.1).

### 2.5 Verdict, component 2

Could not fully determine by hand. Statement faithful; exponent system and range endpoints fully explained
(PROVED); new idea identified: GM's cubic trace on the truncated density mu = beta |D|^2 1_{|D| <= U} with an amplifier of
length L/N, which multiplies GM's S_3 leading term by N/L, balanced at L = N^{1/7} T^{5/7}, U = N^{5/7} T^{1/14}, and
coinciding with GM at tau = 6/5; the "classical" high branch and the removed-mass bound rest on component 1's
theorem, so component 2 is not independent of it. No gap found; the core is kernel-checked and unread by me in detail.

## 3. The two verdicts in ten lines

1. Component 1: VALID AS STATED (kernel-checked; statement means what it says). New idea: the Halasz-Montgomery
   off-diagonal kernel energy is reflected (B-process, Mellin frequency absorbed by coefficient domination over complete
   local pairs) into dual dyadic pair energies, fed back through the large-value hypothesis on all subsets of W, and
   closed by a finite supremum that absorbs iff N^3 d^2/V^4 < 1, i.e. sigma > 3/4 (LargeValues.lean:78, Comparison.lean:170,
   UniformThreshold.lean:99, BootstrapAbsorption.lean:81, Reflection.lean:94, CompletePairs.lean:38).
2. Component 1 implies LV(sigma, tau) <= max(2 - 2 sigma, 3 - 4 sigma + tau/2) on 1 <= tau <= 3, sigma > 3/4: equals MVT at
   tau = 1, the fourth moment at tau = 2, 3/4 against GM's 9/10 at (3/4, 3/2), 47/68 against Bourgain's 14/17 at
   (13/17, 3/2); never below Montgomery's shape (PROVED). The Weyl bound only sets the detector (X = 2T^{1/8}, Y = T,
   eta_0 < 1/48 = 1/4 - 1/6 - 1/16); Corollary 43 with tau_0 = 3/2 reproduces A <= 2 and with the twelfth moment
   A <= 3/(2 sigma) from the same theorem, which the Stronger branch indeed calls (PROVED, CITED-READ).
3. Flag: the proof uses |a_n| <= 1 only in ComparisonAlgebra.lean:46 and would give the l^2 version; check against
   Bourgain 1991 (section 1.6). No counterexample found by me in range.
4. Component 2: COULD NOT FULLY DETERMINE (statement faithful, exponent system PROVED, analytic core 39k lines
   kernel-checked and not hand-verified). New idea: truncated density + amplifier length L in GM's cubic trace,
   S_3 term times N/L, balanced at L = N^{1/7} T^{5/7}, U = N^{5/7} T^{1/14}; equals GM at tau = 6/5.
5. Dependency: component 2's high branch and removed-mass bound use component 1's theorem
   (ClassicalLargeValues.lean:115); so does the 3/(2 sigma) branch (Stronger/ShortZeroCount.lean:34). One theorem.

## 4. What is not established

- The truth of either component beyond the kernel's certificate; I audited statements and reconstructed arguments,
  I did not re-prove the analysis. For component 2 I did not read the proofs of the spectral, cubic, Fourier-tail or
  affine theorems.
- Whether Bourgain's 1991 counterexample to Montgomery's l^2 conjecture reaches the range of (R); if it does, my
  reading of where l^infinity is used (section 1.6) is wrong, not the Lean theorem.
- WeylPort (the Weyl bound, 11k lines) was not read; V0b checked its axioms.
- The classical facts marked FROM MEMORY (Ingham's 2(1+2c), the Halasz-Montgomery kernel bound, the B-process, the
  shape of Bourgain's example) were not re-read today; none of the verdicts rests on them.
- Nothing here is progress on RH. conjecture1_proved = False.

## 5. Files

Repository copy lv1/V0/build/repo at ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0 (read-only). md5 (first 8 hex)
of the files quoted: LargeValues 89c454ea, LargeValueDefinitions 5d236960, ReflectionDefinitions 65320df9,
Comparison 45f2f97d, UniformThreshold 8b3fb19c, BootstrapAbsorption a3625425, ReflectionAssembly cf5f7a96,
MellinKernel 3337c76e, CompletePairs 391416c1, ComparisonAlgebra 4c5fdb23, DensitySlabBound fca5d1e3,
DensityConclusion e6d36a11, DensityTheorem e34d0564, DensityExponentAccounting 44d9bae9, DetectorParameters f45637e2,
IndexedZeroLargeValues 1403644f, Improvement/MiddleLargeValues c98a8f07, Target ff774109, MiddleRangeScales 93903fe0,
MiddleLowLargeValues 1ef5e381, MiddleFourthMoment c7b78ff1, MiddleMomentRaw e8448e58, TruncatedSourceMomentRaw 31c7c825,
TruncatedSourceCubic a088c38b, SpectralScaleBudget c753e31f, CenteredRestrictedCubic bd42e603, SourceDirichletTail
c6c9b3da, ClassicalLargeValues 8b9ccff4, SourceTailConditional e0c1526a, QuarticExtraction 6d18b3b6.
This directory: exponents.py a6dab2ca (exact Fractions, 34 checks), exponents.out 8b782219 (all pass).
