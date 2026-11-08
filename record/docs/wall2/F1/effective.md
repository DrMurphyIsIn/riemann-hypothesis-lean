# WALL-2 track F1: effective self-approximation, and where it fails

2026-10-14. Track F1 of WALL-2 (lead: session e4). AI work by one agent, same-session, unreviewed. Not progress on RH.
conjecture1_proved = False.

Labels: PROVED (argued here; standard; same-session, so unverified), COMPUTED (script path), CITED-READ (read in the
source text, file in `F1/refs/` or `wall1/B/refs/`), CITED-ABS (abstract or listing only), FROM MEMORY, CONJECTURED,
SPECULATIVE. Second-hand citations say whose text was read.

Inputs: `wall2/PLAN.md`, `wall1/B/amplification.md` (with its "Review applied" section), bb's review
`the auditor's tree/review_wall1_B/REVIEW_wall1_B_2026-10-14.md`. The corrections there are taken as given. In particular
nothing below uses the withdrawn "base point carries the pole" reading. Every point of the Kronecker orbit is equally
atypical, and the pole plays no role anywhere in this memo.

Harness `wall2/H/` had no README (so no "HARNESS READY") while this track ran. The DMV step (§4) is therefore argued
abstractly, from the published theorems, and not run numerically. §4 was revised after bb's review of track H
(DMV/(F)-strength correction).

## 0. Summary (revised after bb's review; see "Review applied" at the end)

1. **Would-suffice (§2; PROVED, elementary, probably folklore).** Suppose ζ(ρ0) = 0 with ρ0 = β0 + iγ0 and
   β0 > 1/2. Take a disc D = {|s − ρ0| ≤ r} with r < min(β0 − 1/2, 1 − β0) and no zero on ∂D, and put m = min_{∂D}|ζ|.
   The recurrence set is E(T) = {τ ∈ [0,T] : max_{∂D}|ζ(s+iτ) − ζ(s)| < m}.
   - Rouché plus counting gives meas E(T) ≤ Σ_ρ 2√(r² − (β−β0)²) ≤ 2r·N(β0 − r, T + γ0 + r).
   - So a zero forces its own recurrence measure to be at most T^{θ*(β0−r)+o(1)}, where θ*(σ) is the best density
     exponent (Selberg: θ* ≤ 1 − (σ−1/2)/4).
   - **Honest form of (W): one off-line zero would have to force ≥ T^{θ*+δ} off-line zeros near the same real part.**
     By Lemma 1 the recurrence measure *is* a zero count. So (W) is a zero-density *lower* bound conditional on one
     zero, which contradicts the upper bound.
   - (W) is weaker than SR per disc only. As a programme, "(W) for every admissible disc" ≡ SR ≡ RH. The power saving
     makes nothing easier.
2. **Deficit (§3).**
   - *Model level (PROVED, but trivial).* The vertical-shift limit law gives the ball around ζ|_{∂D} probability
     **exactly 0**, for every frozen set of primes and every truncation. It is not exp(−c·P^a). This follows from
     Lemma 1 + density + weak convergence (portmanteau) alone, with **no Euler product needed** (bb). For any object
     with a limit law: the law charges zero-carrying balls ⇔ density fails. Prop. A, the Euler-tail winding argument, is
     the same fact said prime by prime (WALL-1 B Lemma 1.3 / Obs. 1.5).
   - *Regularised (COMPUTED).* Push the zero to distance δ = e^{−L} outside D. The cost is then **≥** the lower-tail
     rate I_σ(L) ≍ L^{1/(1−σ)}(log L)^{σ/(1−σ)}. The ball also has to pay for the function's shape on ∂D. The probability
     e^{−I} decays faster than any power of δ. bb reproduced I_{0.75}(2) = 8.585 (ours 8.583).
   - *Finite T.* μ(B) = 0, so meas E(T)/T = μ_T(B) − μ(B) is a pure discrepancy. (W) needs it to be ≥ T^{θ*−1+δ}.
     The operative bound at this ball is the **upper** bound T^{θ*−1} from Lemma 1 + density. LLR's (log T)^{−c} does
     not apply here: its target must be non-vanishing. Lamzouri's range (probability T^{−c/log₂T}) is a *pointwise
     upper-tail* statement for log|ζ(σ+it)|, used here only as an analogy for how far the Euler model is known to
     hold. It is not a discrepancy bound.
3. **KT14 / DMV (§4).**
   - (a) Step (i) is analysis only. Steps (ii)–(iii) contribute exactly 0 for any object with density, DMV included.
     LLR's inputs (density + Ramanujan) hold for DMV only with θ-weak (F), i.e. in α > (1+θ)/2. For a hypothetical
     ζ-strength (F_0) fake they would hold on all of σ > 1/2.
   - (b) The escape at step (iv) is **established for DMV (θ > 1/2) only**. DMV's zeros near σ = 1 are off its natural
     line (1+θ)/2 and inside Broucke's density range, so Lemma 1 + Broucke Thm 1.2 make (W) false there.
   - (c) For ζ-strength (F) **no refuting object is known**, so KT19's DMV clause is conditional.
   - Since step (iv) *is* the RH-equivalent (W), "FE or integrality must enter at (iv)" reduces to "a proof must use
     what the fake lacks".
   - Gaps and softenings after review:
     - The χ-phase obstruction is a GAP: it belongs to the symmetric AFE, not to ζ. Hardy–Littlewood with x ≍ T has
       only linear phases.
     - The large-values conjecture gives only a DH-level cap, consistent with either recurrence or none.
     - The Selberg-zeta ⇒ integrality inference is dropped as confounded.
   - Track H's BZ (θ = 1/2; off-line zeros exactly {ρ, ρ̄}, β = 0.85, beyond its natural line (theory: yes; (F) at θ = 1/2 CONJECTURED; finite-range evidence seed-dependent)): a float scan confirms Lemma 1's
     prediction (§4.5).
4. **Verdict: NO**, with kill test **KT19** (support test, §5), scoped to objects with density o(T).
   - It kills no true theorem: Bagchi, Voronin/LLR, self-approximation for d ≠ 0 and the DH/EP5 ≫T zeros all survive.
   - Its escape clause (an explicit discrepancy lower bound at an uncharged ball) is equivalent to proving RH.
   - What remains is RH restated as a lower bound, not a handle.

## 1. Setup and sources

### 1.1 Bagchi's mechanism (recalled)

- (SR) and the proof SR ⇒ RH (Rouché at each recurrence time, then density) are as in `wall1/B` §1.1. That text was
  read there from Nakamura–Pańkowski arXiv:1203.1393 Thm A and Pańkowski arXiv:1503.06931 eq. (1); CITED-READ by
  WALL-1 B and re-read here from `wall1/B/refs/`.
- Bagchi's thesis (1981) and Acta Math. Hungar. 50 (1987) 227–240 are not read: FROM MEMORY. Bagchi, Math. Z. 181 (1982)
  is the joint-universality paper (title via Pańkowski's references).
- Steuding, *Value-Distribution of L-functions*, LNM 1877, Thm 8.3 (Bagchi's theorem) and Thm 8.4 (extension): the TOC
  was checked by bb; the chapter is not read by this track (second-hand, via bb's review).
- Matsumoto's survey arXiv:1407.4216, Thm 11 / Cor. 2 and Thm 20: second-hand, via bb's review.
- Garunkštis, arXiv:1006.1507 (self-approximation of Dirichlet L): Introduction CITED-READ (`wall1/B/refs`). It
  restates Bagchi for L(s,χ) and Bohr's almost-periodicity criterion for non-principal χ.

### 1.2 The random model

The Bagchi model: ζ(s+iU), U uniform on [T,2T], tends in law in H(D) to ζ(s,X) = ∏_p (1 − X_p p^{−s})^{−1}, with X_p
independent and uniform on the unit circle. The support is {non-vanishing} ∪ {0}. CITED-READ in Lamzouri–Lester–
Radziwiłł (`wall1/B/refs/radz_univ.txt`, §1).

### 1.3 Effective universality

- **LLR Thm 1.1 (CITED-READ).** For f non-vanishing on |z| ≤ (r+1/4)/2 and smooth compactly supported ω,
  (1/T)∫_T^{2T} ω(max_{|z|≤r}|ζ(3/4+it+z) − f(z)|) dt = E ω(max|ζ(3/4+z,X) − f(z)|) + O((log T)^{−(3/4−r)/11+o(1)}).
  - The authors write: "The only analytic ingredients that are needed are zero density estimates, and bounds on the
    coefficients of these L-functions (the so-called Ramanujan conjecture)."
  - They also write: "It seems very difficult to obtain a rate of convergence which is better than logarithmic."
  - Both quotations matter for §4.
  - **Scope (bb):** the hypothesis is *f non-vanishing*, and the constant depends on f. So Thm 1.1 says nothing at the
    ball around a target with a zero. The (log T)^{−c} rate is not an error bound for E(T).
- **Good** (1981) and **Garunkštis** (2003, Bonner Math. Schriften 360): explicit positive lower bounds, in terms of ε,
  for the density in Voronin's theorem. CITED-READ only as LLR's sentence about them; the papers are not read. Search
  listings say Garunkštis also bounds the first approximating τ (CITED-ABS).
- **Garunkštis–Laurinčikas–Matsumoto–J. & R. Steuding**, effective uniform approximation, via Voronin's *effective*
  multidimensional denseness theorem. CITED-READ as described in Endo, arXiv:2101.04638, Introduction
  (`F1/refs/2101.04638.txt`), who extends it to the Selberg class. All of these approximate **non-vanishing** targets.
- **Nakamura**, "Effective version of self-approximation for the Riemann zeta function", Math. Nachr. (2017): title
  only, CITED-ABS.
- **Laurinčikas**, *Limit Theorems for the Riemann Zeta-Function* (1996): FROM MEMORY.

None of these results approximates a target that has a zero, and none can, by §3.1.

### 1.4 Large deviations

Lamzouri, IMRN 2011, 5449–5503, as stated in Dong, arXiv:2110.03288, eq. (1.3) (`F1/refs/2110.03288.txt`; CITED-READ
second-hand: Dong's statement of Lamzouri's theorem). For fixed σ ∈ (1/2,1):

(1/T) meas{t ∈ [T,2T] : log|ζ(σ+it)| > τ} = exp(−a0·τ^{1/(1−σ)}(log τ)^{σ/(1−σ)}(1 + o(1))),

uniformly for 1 ≪ τ ≤ c(σ)(log T)^{1−σ}/log₂T. This is the *upper* tail. Its endpoint corresponds to probability
exp(−c′ log T/log₂T) = T^{−c′/log₂T} (PROVED, arithmetic: at τ_max we have τ^{1/(1−σ)} ≍ log T/(log₂T)^{1/(1−σ)} and
(log τ)^{σ/(1−σ)} ≍ (log₂T)^{σ/(1−σ)}).

### 1.5 Density exponents

- Selberg: N(σ,T) ≪ T^{1−(σ−1/2)/4} log T (as in PLAN).
- Ingham: N(σ,T) ≪ T^{3(1−σ)/(2−σ)} log⁵T. Huxley: T^{12(1−σ)/5+ε}. Guth–Maynard (2024): N(σ,T) ≪ T^{30(1−σ)/13+ε}. All
  FROM MEMORY.
- Carlson's A(σ) ≤ 4σ, Turán's near-1 bound and the Density Hypothesis are as stated in Pintz–Révész arXiv:2407.12746
  §1 (CITED-READ).
- Write θ*(σ) for the best known exponent: N(σ,T) ≪ T^{θ*(σ)+o(1)}, with θ*(σ) < 1 for σ > 1/2.

## 2. The would-suffice inequality

**Lemma 1 (Rouché counting; PROVED).** Let ζ(ρ0) = 0 with 1/2 < β0 < 1. Let 0 < r < min(β0 − 1/2, 1 − β0), with no
zero of ζ on ∂D, D = {|s−ρ0| ≤ r}, and put m = min_{∂D}|ζ| > 0. For 0 < ε ≤ m, let
E_ε(T) = {τ ∈ [0,T] : max_{s∈∂D}|ζ(s+iτ) − ζ(s)| < ε}. Then

  meas E_ε(T) ≤ 2r · #{ρ : β ≥ β0 − r, γ0 − r ≤ γ ≤ T + γ0 + r} ≤ 2r·N(β0 − r, T + γ0 + r).

*Proof.* For τ ∈ E_ε(T), Rouché on ∂D gives ζ(·+iτ) as many zeros in D° as ζ, so at least one: a zero ρ of ζ with
|ρ − ρ0 − iτ| < r. A fixed ρ lies in D + iτ only for τ in an interval of length 2√(r² − (β−β0)²) ≤ 2r. The union
bound needs no disjointness, so meas E ≤ Σ_ρ 2√(r² − (β−β0)²) ≤ 2r·#{relevant ρ}. (The sharpening is bb's.) ∎

**Corollary 1 (a zero forces sparse recurrence; PROVED given the cited density bounds).**
meas E_m(T) ≪_r T^{θ*(β0−r)+o(1)}. With Selberg, meas E_m(T) ≪ T^{1−(β0−r−1/2)/4} log T.

Define the recurrence exponent κ(ρ0, r) := limsup_{T→∞} log meas E_m(T) / log T. Then 0 ≤ κ ≤ θ*(β0 − r). The lower
bound holds because E_m(T) contains a neighbourhood of τ = 0.

**(W) The would-suffice statement.** *It would suffice to prove, for one hypothetical zero ρ0 and one admissible r,
that κ(ρ0, r) > θ*(β0 − r).* Explicitly, with Selberg: for some δ > 0 and a sequence T → ∞,

  meas{τ ≤ T : max_{|s−ρ0|=r}|ζ(s+iτ) − ζ(s)| < min_{|s−ρ0|=r}|ζ(s)|} ≥ T^{1−(β0−r−1/2)/4+δ}.

With Guth–Maynard the exponent 1 − (β0−r−1/2)/4 is replaced by 30(1 − β0 + r)/13 wherever that is smaller (FROM MEMORY
for the exponent).

Remarks (PROVED, elementary):
- Per disc, (W) is weaker than (SR) by a power of T. As a programme it is not weaker: "(W) for every admissible disc"
  ≡ SR ≡ RH (bb). Under RH, Bagchi gives κ = 1 > θ* for every zero-free disc, and Lemma 1 turns (W) into RH. So the
  power saving buys no reduction in difficulty.
- The transparent reading: **(W) says one off-line zero forces ≥ T^{θ*+δ} off-line zeros near Re s = β0**, since by
  Lemma 1 the recurrence measure is a zero count. It is a conditional zero-density lower bound.
- Corollary 1 is the contrapositive of Bagchi's SR ⇒ RH with the density exponent kept. It is elementary and probably
  folklore; its novelty is unverified.
- Narrow-strip counts N(σ1, σ2; T) do not lower the exponent, because the known bounds are half-plane bounds.
- (W) is a conditional statement about an object that, under RH, does not exist. It cannot be tested on ζ. It *can* be
  tested on the fakes:
  - EP5 satisfies (W) with κ = 1: it is strongly universal (wall1 B Lemma 1.4), and density fails for it.
  - DMV violates (W) at its zeros with β − r > (1+θ)/2 (inside its density range). It has only F_θ with θ > 1/2,
    so it does not calibrate ζ-strength (F) (§4).
- The ε in (W) is m, which is fixed by the hypothetical zero. Taking ε < m only shrinks E.

## 3. The deficit

### 3.1 Freezing small primes (effective Kronecker)

Put F_η(P,T) = {τ ≤ T : ‖τ log p/2π‖ < η for all p ≤ P}.

- *Density (PROVED).* By Weyl, meas F/T → (2η)^{π(P)}.
- *Effective form (PROVED, sketch).* Use Fejér/Beurling–Selberg minorants of the box with Fourier support |k_p| ≤ K.
  The error involves 1/|Σ k_p log p| over non-zero k. **Integrality** gives Σ k_p log p = log(a/b) with coprime
  a ≠ b ≤ P^{Kπ(P)}, so |log(a/b)| ≥ 1/max(a,b) ≥ P^{−Kπ(P)}. This is elementary; it needs no Baker.
- Hence meas F = T(2η)^{π(P)}(1 + o(1)) once log T ≫ K π(P) log P + π(P) log(1/η), with K ≍ π(P)/η.

On F the frozen part ∏_{p≤P}(1 − p^{−s−iτ})^{−1} is within relative error ≈ 2πη Σ_{p≤P} p^{−σ} of its value at τ = 0.

- *Budget for (W) (PROVED, elementary).* A constant relative accuracy needs η ≍ (log P)/P^{1−σ}. The density is then
  (2η)^{π(P)} = exp(−(1−σ)P(1+o(1))).
- To stay above T^{θ*−1+δ} we need P ≤ (1−θ*−δ) log T/(1−σ) · (1+o(1)).
- **So at height T only P ≍ log T primes can be frozen.** Effective Kronecker allows only a comparable P (log T ≫ P²/η
  in the crude form above). The larger primes, up to the T^{c} needed to represent ζ(s+iτ), stay "random".

### 3.2 Proposition A: the target tail is outside the support, for every P (PROVED)

Let Z_P(s) := ζ(s)∏_{p≤P}(1 − p^{−s}), the tail at the base point, defined by analytic continuation. The factors
1 − p^{−s} have no zeros in σ > 0, so Z_P has the zero ρ0 and the same zeros as ζ in D. Its winding number on ∂D is
n_D ≥ 1.

**Proposition A.** For every P, every Y ∈ (P, ∞) and every x ∈ T^{(P,Y]}, the finite tail
ζ_{(P,Y]}(s,x) = ∏_{P<p≤Y}(1 − x_p p^{−s})^{−1} is analytic and zero-free on σ > 0. So
sup_{∂D}|ζ_{(P,Y]}(·,x) − Z_P| ≥ m_P := min_{∂D}|Z_P| > 0.

For Y = ∞ the same holds almost surely:
- Σ_p X_p p^{−s} converges a.s. uniformly on compacts in σ > 1/2 (Kolmogorov / Rademacher–Menshov), so the tail is
  exp(analytic) and zero-free;
- with the small primes frozen near 1, the full model ∏_{p≤P}(1 − x_p p^{−s})^{−1} · ζ_{>P}(s,X) is also zero-free.

Hence, for ε < m_P,

  P( sup_{∂D}|ζ_{>P}(·,X) − Z_P| < ε ) = 0   for every P ≥ 0 and every freezing tolerance η.

*Proof.* If the sup were < m_P, Rouché would give the tail n_D ≥ 1 zeros in D. ∎

**Remark (bb; PROVED).** Prop. A needs no Euler product. Let U be the open sup-ball of radius ≤ m around ζ|_{∂D}.
- Portmanteau gives liminf_T μ_T(U) ≥ μ(U).
- Lemma 1 with N(σ,T) = o(T) gives μ_T(U) → 0.
- Hence μ(U) = 0.

Conversely, if a positive proportion of zeros lies in a strip, the law charges {f with a zero in D′} ∪ {0}. So, for any
object with a vertical-shift limit law, **the law charges zero-carrying balls ⇔ density fails**. Prop. A is that fact
said prime by prime. It is trivial given density, and carries no information beyond WALL-1 B Lemma 1.3 / Obs. 1.5.

Consequences:
- The lead's guess "the target tail sits at probability ≍ exp(−c P^a)" is **wrong in the right direction**. The
  probability is exactly 0, for every P. The obstruction is topological (winding), not a large deviation.
- This is wall1 B Lemma 1.3, refined prime by prime. **The zero at ρ0 is not attributable to any finite set of primes,
  nor to any tail.** In the product model it has nowhere to live.
- Freezing contributes (2η)^{π(P)} × 0.

**Contrast: sums of Euler products (COMPUTED, `F1/f1_ep5_frozen.py`, `F1/out/f1_ep5_frozen.txt`).** For EP5 the
model law EP5(s,X) = ζ(s,X)L(s,χ₋₂₀,X) + L(s,χ₋₄,X)L(s,χ₅,X) charges functions with zeros. The setup:
- seed zero ρ0 = 0.937666906700 + 29.983395235156i; circle r = 0.04 with 64 points;
- normalisation a(1) = 2, so ε0 = min|EP5| = 0.1277, twice WALL-1's 0.0638 under (A+B)/2;
- primes < 2·10⁴, exact Euler factors for p ≤ 97, a log-series with K = 3 beyond.

Results:

N = 2·10⁵ samples per row. Columns:
- q = P(Rouché hit), i.e. sup_∂D |EP5(·,X) − EP5| < ε0;
- w = P(the model has winding ≥ 1, i.e. a zero in D);
- (2η)^{π(P)}·q = P(A ∩ F) (see the tautology note below).

| frozen p ≤ P | η | π(P) | q | w | min sup/ε0 | (2η)^{π(P)}·q |
|---|---|---|---|---|---|---|
| none | – | 0 | 2.0e−4 ± 0.3e−4 | 0.0010 | 0.35 | – |
| 2 | 0 (exact) | 1 | 5.5e−4 | 0.0020 | 0.27 | – |
| 3 | 0 | 2 | 7.0e−3 | 0.019 | 0.18 | – |
| 5 | 0 | 3 | 1.20e−2 | 0.019 | 0.12 | – |
| 7 | 0 | 4 | 3.3e−2 | 0.045 | 0.06 | – |
| 13 | 0 | 6 | 3.3e−2 | 0.044 | 0.06 | – |
| 29 | 0 | 10 | 5.7e−2 | 0.087 | 0.03 | – |
| 5 | 0.05 | 3 | 8.5e−3 | 0.015 | 0.11 | 8.5e−6 |
| 13 | 0.05 | 6 | 3.1e−2 | 0.054 | 0.10 | 3.1e−8 |
| 29 | 0.05 | 10 | 2.8e−2 | 0.054 | 0.08 | 2.8e−12 |

For EP5, freezing 10 primes raises the conditional probability about 300-fold, to 6%. Much of EP5's zero is "carried
by the small primes", and the rest is a positive-probability tail event.

Reading:
- The unconditional model probability of a Rouché-certified recurrence is q = 2.0·10⁻⁴ ± 0.3·10⁻⁴. WALL-1 B measured
  about 2–3·10⁻⁴ for the τ-density of actual seeded recurrences of EP5 (16-point sup, τ ≤ 600). That is the same order:
  for a non-Euler object the recurrence near a zero is a *model* event, and the model predicts its frequency.
- Freezing small primes raises the conditional probability ×300 at P = 29. That is mildly interesting: EP5's zero is
  substantially carried by small primes.
- **The last column is a tautology** (bb): q = P(A) ≥ P(A ∩ F) = (2η)^{π(P)}·q(P,η) by total probability, for every
  object. It carries no content and is kept only for transparency.
- bb independently reproduced q = 2.05·10⁻⁴ ± 0.23·10⁻⁴ (exact factors to 10³, K = 5, 256-point recheck).
- WALL-1's 1.9·10⁻⁴ rests on only **4 distinct events** with a 16-point float sup, so "same order" (±50%) is all that
  can be claimed. The agreement is a theorem (portmanteau with a μ-null boundary), not a discovery.
- The model has a zero in D (winding ≥ 1) with probability w > 0.
- For any Euler product the corresponding q and w are identically 0 (Prop. A).

**Arb-certified recurrences of EP5 (ARB; `F1/f1_arb_rouche.py` → `out/f1_arb_rouche.txt`; cross-check
`F1/f1_tel_winding.py` → `out/f1_tel_winding.txt`).** These follow the pattern of Telperion's
`examples/bagchi_recurrence`, using acb.zeta / Hurwitz enclosures.

Unlike that example, they certify the **continuous** circle, not a grid:
- C is covered by 256 arcs, bisected adaptively.
- Each arc is enclosed in an acb box B_j.
- For each arc we certify upper|EP5(B_j + iτ) − EP5(B_j)| < lower|EP5(B_j)|. That is the pointwise Rouché hypothesis
  on the whole arc.
- The winding of EP5 on the base circle is certified to be 1: every arc image box excludes 0, so each arg increment is
  determined.

| τ (exact rational) | float 64-pt sup | ε0 (64 pt) | max_j upper\|ΔEP5\| | min_j lower\|EP5\| | all arcs certified | arcs |
|---|---|---|---|---|---|---|
| −14317/1000 | 0.1070 | 0.1277 | 0.1262 | 0.1165 | yes | 1136 |
| 70073/500 | 0.1073 | 0.1277 | 0.1231 | 0.1121 | yes | 1027 |
| 34027/100 | 0.0955 | 0.1277 | 0.1252 | 0.1103 | yes | 891 |
| 371419/1000 | 0.0887 | 0.1277 | 0.1189 | 0.1139 | yes | 948 |

**The global columns are irrelevant.** The global max_j upper|ΔEP5| exceeds the global min_j lower|EP5| in every row.
That does not mean a check failed. The Rouché test is the pointwise, arc-by-arc |f − g| < |f|, and every arc passes it.

**Trust:** ARB, reviewed by bb (SOUND).
- `f1_arb_rouche.py` depends on acb Hurwitz zeta (python-flint).
- The cross-check `f1_tel_winding.py` also depends on `telperion.arb_fakes` from the unpushed branch
  wall2/telperion-fakes.

**τ = −14317/1000 is not frequency evidence.** It maps ρ0 (t ≈ 29.98) onto EP5's own lowest zero
0.93297 + 15.66825i. It is a genuine Rouché instance, but it lands on another zero rather than being a near-coincidence
of configurations. Do not count it as recurrence-frequency evidence.

Conclusion (ARB): EP5 has a zero in each disc |s − ρ0 − iτ| < 0.04 for these four τ. These are WALL-1 B's four
seeded recurrences, now certified on the continuous circle. WALL-1 had a 16-point float sup plus a float argument
principle.

Independent cross-check with track T's `telperion.arb_fakes.rigorous_winding` on the enclosing squares
[Re ρ0 ± 0.04] × [Im ρ0 + τ ± 0.04]: winding 1 for τ = 0 and for all four τ (ARB, separate code).

This is a finite instance of steps (i)–(iii) *working* for a non-Euler fake. The analogous certificate for ζ cannot be
set up, since there is no seed. For any object with density, Prop. A says the model-level analogue is identically 0.

**This is the dichotomy behind the polygon**, correctly scoped as *density vs not* (bb), not Euler vs non-Euler. For non-Euler objects, zeros are events of the law, so they recur at
positive density, and density fails. For Euler products, zeros are not events of the law. Any recurrence is pure
finite-T model error, bounded above by density.

### 3.3 Regularised cost: pushing the zero just outside D (COMPUTED, `F1/f1_ldp.py`, `F1/out/f1_ldp.txt`)

To see how fast the probability dies at the support boundary, replace the target by one whose zero sits at distance
δ = e^{−L} outside ∂D. The model must then reach |ζ(s,X)| ≲ e^{−L} at a point of ∂D. So the cost is **at least** the lower-tail rate
(corrected after review: the ball also pays for the shape on all of ∂D, so I_σ(L) is only a lower bound)

  P(log|ζ(σ,X)| < −L) = exp(−I_σ(L)(1+o(1))),   I_σ(L) = sup_λ (λL − Λ_σ(λ)),
  Λ_σ(λ) = Σ_p log ₂F₁(−λ/2, −λ/2; 1; p^{−2σ})   (exact: E|1 − aX|^λ = ₂F₁(−λ/2,−λ/2;1;a²)).

The Chernoff bound P ≤ e^{−I(L)} is rigorous. The matching asymptotics follow the standard Granville–Soundararajan /
Lamzouri method; this is not written out here. bb's Monte Carlo (σ = 0.75, N = 2·10⁶): −log P = 2.86, 5.59, 10.80 at
L = 1, 1.5, 2, against I = 1.39, 3.80, 8.59. The bound is respected, with a sub-exponential prefactor.
Numerics use primes < 2·10⁶ exactly and the PNT integral beyond.

I_σ(L) (the exponent; P ≈ e^{−I}), from `out/f1_ldp.txt`. "ratio" = I/[L^{1/(1−σ)}(log L)^{σ/(1−σ)}].

| L | σ = 0.6: I | ratio | σ = 0.75: I | ratio | σ = 0.9: I | ratio |
|---|---|---|---|---|---|---|
| 1 | 0.69 | – | 1.39 | – | 2.49 | – |
| 2 | 3.15 | 0.96 | 8.58 | 1.61 | 31.2 | 0.82 |
| 3 | 8.28 | 0.46 | 34.0 | 0.32 | 542 | (0.004) |
| 4 | 17.2 | 0.33 | 110 | 0.16 | unreliable | |
| 6 | 51.5 | 0.24 | 757 | 0.10 | unreliable | |
| 8 | 116 | 0.21 | 3423 | 0.093 | unreliable | |
| 10 | 223 | 0.20 | 11507 | 0.094 | unreliable | |
| 12 | 382 | 0.195 | 31328 | 0.099 | unreliable | |

At σ = 0.9 the asymptotic regime is not reached by L = 3 (the ratio is still far from its limit). Only I itself is
used there.

- σ = 0.9, L ≥ 4: the optimiser hit the λ search cap, so those rows are **unreliable and not used**. The L* grid for
  σ = 0.9 stops at L = 3.
- For σ = 0.6 and 0.75, I_σ(L)/[L^{1/(1−σ)}(log L)^{σ/(1−σ)}] settles slowly to a constant. This is the same shape as Lamzouri's upper tail
  (§1.4). The lower tail of the model has the same shape because log ₂F₁(∓λ/2,∓λ/2;1;a²) ~ log I₀(λa) for both signs
  (bb). The earlier justification "X ↦ −X swaps the tails" was wrong, since X ↦ −X preserves the law; it is withdrawn.
- As δ → 0⁺ (L → ∞) the *probability* e^{−I} = δ^{I/L} decays faster than any power of δ, since I/L → ∞. The cost
  I itself is only polylog(1/δ). When the zero crosses ∂D it is +∞ (Prop. A).

**Where the would-suffice probability level falls.** The table gives L* with I_σ(L*) = c log T (probability T^{−c}),
next to the end of Lamzouri's range for ζ itself, L_max = (log T)^{1−σ}/log₂T. **Lamzouri's range is a pointwise
upper-tail statement** for log|ζ(σ+it)|, not a discrepancy bound for H(D)-valued balls. The comparison is an analogy
for how far the Euler model is known to describe ζ, not a theorem about E(T).

From `F1/f1_lstar.py` → `out/f1_lstar.txt`. I(L) is interpolated on a grid. L_max takes c(σ) = 1. Each entry is
L*/L_max.

| σ | c | T = 10⁶ | 10¹² | 10²⁴ | 10¹⁰⁰ |
|---|---|---|---|---|---|
| 0.6 | 0.05 | 1.01 | 1.22 | 1.56 | 2.13 |
| 0.6 | 0.25 | 1.94 | 2.48 | 2.98 | 3.86 |
| 0.75 | 0.05 | 1.06 | 1.47 | 1.98 | 3.08 |
| 0.75 | 0.25 | 2.00 | 2.71 | 3.43 | 4.79 |
| 0.9 | 0.05 | 1.22 | 1.91 | 2.81 | 5.07 |
| 0.9 | 0.25 | 2.28 | 3.33 | 4.51 | 7.04 |

(c is 1 − θ*, the power saving in the density bound, e.g. Selberg at σ = 0.6 gives c = 0.025, and c = 0.25 is a generous
case.)

Caveat: Lamzouri's range has an unspecified constant c(σ), set to 1 here. Only the *growth* of the ratio means
anything, not its value at a given T.

- Asymptotically (PROVED, from I_σ(L) ≍ L^{1/(1−σ)}(log L)^{σ/(1−σ)}): L*/L_max ≍ (log₂T)^{1−σ} → ∞.
- So for large T, the power-of-T probability level needed by (W) lies beyond the range in which ζ(σ+it) is *known* to
  follow its Euler model.
- The divergence is very slow, and at practical T the two are comparable. The rigorous form of the point is the
  probability statement in §1.4: the range ends at T^{−c/log₂T}, which is ≫ T^{−c′} for every fixed c′. This is consistent with §1.4: that range ends at
T^{−c/log₂T}. (The lower tail of ζ itself in this range needs small-value control, which goes through zeros; FROM
MEMORY, and not used.)

### 3.4 What the deficit is (structural vs bounds)

- At the level of the law (any P, any freezing, effective or not), **structural**: Prop. A is a theorem, and the gap is
  0 versus T^{θ*−1+δ}.
- At finite T, meas E(T)/T is the discrepancy of the Bagchi limit theorem at the ball B(ζ|_{∂D}, m), a ball the limit
  law does not charge. So:

  **(W) ⇔ the discrepancy of Bagchi's limit theorem at B(ζ|_{∂D}, m) is ≥ T^{θ*(β0−r)−1+δ} infinitely often.**
  (PROVED as a restatement: Lemma 1 plus Prop. A.)

- Every effective limit theorem bounds discrepancies from **above**. LLR's (log T)^{−c} needs a non-vanishing target,
  so **it does not apply at this ball** (bb). The operative bound here is Lemma 1 + density, T^{θ*−1}. The density theorem is an
  upper bound of exactly this discrepancy, T^{θ*−1}. RH is thus implied by a *lower* bound on a discrepancy that the
  density theorem bounds from above. The gap between the two is a matter of bounds. No known method produces lower
  bounds of this type for a set the law does not charge.

### 3.5 Where the zero lives: the Euler remainder (PROVED in outline; the mean values are FROM MEMORY)

Write ζ(s+iτ) = ζ_Y(s+iτ)(1 + Q_Y(s,τ)), where ζ_Y is the Euler product over p ≤ Y. Then ζ_Y has no zeros, and:

- *Winding.* τ ∈ E(T) forces 1 + Q_Y(·,τ) to have winding ≥ 1 on ∂D. So max_D |Q_Y(·,τ)| ≥ 1, and
  E(T) ⊂ {τ : max_D |Q_Y| ≥ 1}.
- *Upper bounds.* With a mollifier M_X = Σ_{n≤X} μ(n)n^{−s} in place of the finite product, the density proofs
  (Bohr–Landau, Carlson, Selberg; Titchmarsh Ch. IX; Montgomery LNM 227) are upper bounds for the measure of
  large values of ζM_X − 1, a Dirichlet polynomial supported on n > X. (FROM MEMORY.)
- *What (W) needs.* A **lower bound**: the single large value of the remainder at τ = 0 (where 1 + Q = 0 at ρ0)
  must recur, with the right shape on ∂D, ≥ T^{θ*+δ} times.

## 4. KT14: running the mechanism on DMV (corrected after the H review)

**Correction applied (lead, from bb's review of track H, `the auditor's tree/review_wall2_H/`; PLAN lines 27, 36–44).**
- DMV-type systems refute "Euler product + (R) + density" only with frequency regularity (F) at θ > 1/2. ζ has θ = 0.
- No Beurling system is known with ζ-strength (F), i.e. θ < 1/2, and an off-line zero beyond its natural line
  (1+θ)/2.
- The original BZ (β = 0.75), since revised by track H to β = 0.85, had θ = 1/2 and its zero *on* its own line.
- The earlier version of this section said "DMV escapes at step (iv) ... so FE or integrality must enter". As an
  unconditional statement that was overstated, and it is replaced below. The pre-correction memo is saved as
  `F1/out/effective_preDMVfix.md`.

### 4.1 What DMV is, with the correct qualifiers

DMV (Diamond–Montgomery–Vorhauer, Math. Ann. 334 (2006) 1–36). CITED-ABS via the Springer listing; Révész
arXiv:2012.09045 §1.2 read; the DMV facts below are second-hand via bb's reading of Broucke arXiv:2409.10051 §6.2.
- A Beurling system with N_B(x) = κx + O(x^θ), 1/2 < θ < 1, and an Euler product (Révész eq. (10)).
- No functional equation, no integrality.
- Infinitely many zeros on σ = 1 − a/log t. "None to the right of that curve" is not in Broucke §6.2 (bb), so it is
  CITED-ABS only.
- N(ζ_DMV; α, T) = Ω(T^{2λ(1−α)}) for α > θ.
- **Density o(T) only for α > (1+θ)/2** (Broucke Thm 1.2, as read by bb), and (1+θ)/2 > 3/4. Earlier wording that DMV
  "satisfies density" without this qualifier is withdrawn.
- Broucke's general bound B_B(η) ≤ 4/(1+2η−θ) is CITED-READ as stated in Pintz–Révész arXiv:2407.12746 eq. (14).
  Pintz–Révész use **integrality** plus Ramanujan for near-DH exponents (their Thm 1).

### 4.2 The four steps, run on DMV

Take an off-line DMV zero ρ_B with β_B − r > (1+θ)/2, so that Broucke's density range covers the Rouché disc. Such
zeros exist, since the zeros approach σ = 1.

| step | content | ingredients used | holds for DMV? |
|---|---|---|---|
| (i) Rouché counting (Lemma 1) | E(T) ⇒ zeros | analyticity only | yes, verbatim |
| (ii) freezing p ≤ P ≍ log T | Kronecker, effective | for ζ: integrality gives effective Kronecker (§3.1) | yes if the log p_B are Diophantine-generic (CONJECTURED for DMV's primes) |
| (iii) the product law | probability of the target 0 | density + limit law (Prop. A; no Euler product needed) | yes, in DMV's density range. LLR-type effective universality (inputs density + Ramanujan, CITED-READ) transfers only with θ-weak (F), i.e. in α > (1+θ)/2. For a ζ-strength fake it would hold on all of σ > 1/2 |
| (iv) model-error lower bound | discrepancy ≥ T^{θ*−1+δ} | unknown | **false** for this ρ_B (Lemma 1 + Broucke Thm 1.2: meas E_B(T) ≤ T^{θ_B(β_B−r)+o(1)}) |

### 4.3 What this does and does not show

- **Proved, unconditional, and independent of DMV.** Steps (ii)–(iii), and with them KT19 (§5), contribute exactly 0
  for *every* object with density o(T) and a limit law, whatever its (F) (Prop. A and the portmanteau remark). So the
  support test does not depend on the DMV correction at all.
- **(a)** Step (i) is analysis only. Steps (ii)–(iii) hold for DMV in its density range α > (1+θ)/2, which means
  θ-weak (F). They would hold verbatim, on all of σ > 1/2, for a hypothetical ζ-strength fake.
- **(b)** The escape at step (iv) is **established for DMV (θ > 1/2) only.** DMV's zeros lie on σ = 1 − a/log t, so
  they are off its natural line (1+θ)/2 and inside Broucke's density range. The θ-strength leg is genuine there
  (bb), unlike H's original BZ at β = 0.75.
- **What DMV refutes.** DMV shows that, for an Euler product with (R), F_θ (θ > 1/2) and density in α > (1+θ)/2, an
  off-line zero can coexist with sparse recurrence. So *a step (iv) that uses only Euler product + (R) + F_θ (θ > 1/2)
  + density cannot exist* (PROVED, given the cited DMV and Broucke facts).
- **What DMV does not refute.** A step (iv) that uses **ζ-strength (F)**, i.e. F_0: N(x) = Ax + O(x^ε) together with
  the matching prime-side condition, and so density for every σ > 1/2.
  - DMV does not have F_0.
  - Every DMV zero with β_B ≤ (1+θ)/2 lies outside its density range, where Lemma 1 gives nothing.
  - No known object refutes such a step. **A hypothetical step (iv) built on Euler + (R) + F_0 + density is not
    refuted by any known object** (the KT14 DMV leg is not established at ζ strength, as PLAN now says).
  - **(c)** For ζ-strength (F) no refuting object is known, so **KT19's DMV clause is conditional**.
  - To be precise about F1's mechanism: steps (i)–(iii) are refuted as an amplification route for every density
    object, by Prop. A, not by DMV. Only the unspecified step (iv) escapes DMV, and it escapes it *only because
    DMV's (F) is weak*.
- **What F_0 is known to give.** Through Broucke's density theorem, F_0 gives density for every σ > 1/2 (CITED-READ as
  stated by bb; Broucke Thm 1.3). Through Montgomery–Vaughan-type mean values it gives upper bounds on large values.
  - Neither is a lower bound. So F_0 strengthens θ* (it weakens what (W) needs) but supplies no recurrence.
  - That F_0 could supply the lower bound is SPECULATIVE. No mechanism for it is known.
- **Calibration by Selberg zeta functions (PLAN, bb F2 review). The inference below is a GAP and is DROPPED after
  review.** Selberg zeta functions have an Euler product over
  primitive geodesics, an FE and no integrality. For a surface with an exceptional eigenvalue there are finitely many
  off-line zeros; such surfaces exist (Randol 1974; FROM MEMORY).
  - Lemma 1 is pure analysis, so it applies: meas E(T) ≤ 2r·#{off-line zeros} = O(1). So (W) fails.
  - The earlier inference "so integrality is what step (iv) needs beyond FE" is **withdrawn**. Selberg zeta also
    differs from ζ in order (2), in frequency regularity (the prime-geodesic error is far from x^ε), in the sense of
    (R), and in having no Bagchi law. So the comparison is confounded (bb).

### 4.4 Where FE or integrality would have to enter, if a ζ-strength Beurling fake existed

Suppose there were a Beurling system with an Euler product, (R), F_0 (hence density for all σ > 1/2), and one off-line
zero. Then:
- Lemma 1 would make its recurrence near that zero ≤ T^{θ*+o(1)}, so (W) would fail;
- steps (i)–(iii) would hold verbatim.

The only ingredients ζ would have over it are the FE and integrality. So they would have to enter exactly at step
(iv), as a lower bound on large values of the non-Euler remainder Q_Y (§3.5) at probability scale T^{−c}. Its form
would be: "a zero of ζ at ρ0 forces ≥ T^{θ*+δ} shifts τ with ζM_X(s+iτ) − 1 winding around −1 on ∂D". Until such a
fake is known this is a heuristic localisation, not a kill (PLAN's corrected wording).

**Honest reduction (bb).** Step (iv) *is* the RH-equivalent statement (W). So "FE or integrality would have to enter
exactly at step (iv)" says no more than "a proof must use what the fake lacks". The four-step decomposition adds no
localisation beyond that. Steps (i)–(iii) are either analysis only or contribute exactly 0 for any density object.

What each ingredient offers at step (iv):

- **Integrality.**
  - Effective Kronecker (§3.1) helps at step (ii) only, and step (ii) contributes × 0.
  - Spacing (F) gives the Montgomery–Vaughan mean value; DMV has it too.
  - Genuinely integral tools (Poisson summation in n, exponent pairs, Huxley, Guth–Maynard; Pintz–Révész for integral
    Beurling systems) give better **upper** bounds on large values. They lower θ*, which weakens (W) but never proves
    it.
  - Montgomery's large-values conjecture (the strongest integrality input). Corrected after review: the earlier
    "predicts non-recurrence" was OVERSTATED.
    - The instance P(t) = Σ_{n≤N} n^{−1/2−it}, |P| ≥ ½√N, with only T^{o(1)} such points, is fine, but it concerns a
      *maximal-size* value.
    - The value relevant to a zero is |ζM_X − 1| ≥ 1 against an r.m.s. of about X^{1/2−σ}. There the conjecture gives
      only a Density-Hypothesis-level **cap**, T^{2(1−σ)+ε}, consistent with either recurrence or none.
  - So integrality in large-values form gives caps, not recurrence. **SPECULATIVE/CONJECTURED:** no statement "one
    large value forces T^{c} large values" is known for any class of Dirichlet polynomials. Guth–Maynard-type structure
    theorems go the other way (many large values ⇒ additive structure).
- **Functional equation.**
  - The approximate functional equation writes ζ(s+iτ) = Σ_{n≤x} n^{−s−iτ} + χ(s+iτ)Σ_{n≤y} n^{s+iτ−1} + small, with
    xy = (γ0+τ)/2π (FROM MEMORY).
  - The non-Euler part at height t is the dual sum. It is typically of size t^{−(σ−1/2)/2} (square-root heuristic), so
    a zero is a large value of it (CONJECTURED heuristic size).
  - (WITHDRAWN as an obstruction; GAP, bb.) The earlier claim was that the χ-phase θ(γ0+τ) − θ(γ0) is non-linear in
    τ, so Kronecker shifts do not transport the main/dual coincidence. That is an artefact of the *symmetric* AFE.
    - In σ > 1/2, Hardy–Littlewood gives ζ(s) = Σ_{n≤x} n^{−s} − x^{1−s}/(1−s) + O(x^{−σ}) for |t| ≤ 2πx/C
      (Titchmarsh Thm 4.11; FROM MEMORY, as cited by bb).
    - With one fixed x ≍ T at the base point and at all shifts, every phase is τ log n, which is linear. There is no
      dual sum and no χ.
    - So the obstruction belongs to a representation, not to ζ.
  - The FE also maps the zero to 1 − ρ̄0, where σ < 1/2 and no limit law exists. It gives no constraint at the level
    of the law.
  - Known uses of the FE in this regime (shortening polynomials to √T, Ingham/Selberg) again give upper bounds.
- **FE + Euler product jointly.** This is the only combination that DMV (no FE) and EP5/DH (no Euler product, and
  zeros already in the law) both lack. No known statement uses the two jointly at step (iv). SPECULATIVE: the place to
  look would be a "reflection recurrence", i.e. joint statistics of (main sum, dual sum) at the probability level
  T^{−c}. No candidate statement was found.

### 4.5 Check on track H's BZ (COMPUTED, float; `F1/f1_bz_scan.py` → `out/f1_bz_scan.txt`)

BZ is H's Beurling toy (seed 20261014, X = 1e6). Its properties:
- Euler product, coefficients of 1/ζ in {−1, 0, 1}, (F) at θ = 1/2 only;
- off-line zeros in σ > 1/2 exactly {ρ, ρ̄}, ρ = 0.85 + 14.134725i (PROVED in H's README);
- β = 0.85, beyond its natural line (theory: yes; (F) at θ = 1/2 CONJECTURED; finite-range evidence seed-dependent). At θ = 1/2 the line is (1+θ)/2 = 3/4. The recheck is closed (PLAN l.27): in theory the
  zero is a pole of 1/ζ_P and does not enter N, but the finite-range evidence is N − Ax ≈ x^0.7 to 1e6 (per bb).

Lemma 1 predicts that recurrence near ρ can occur only for τ with ρ or ρ̄ in D + iτ, i.e. |τ| < 2r or |τ + 2γ| < 2r.
That is O(1) measure, so (W) fails.

The scan: circle r = 0.04 with 64 points, m = min|BZ| = 0.1588, float winding 1; τ ∈ [−50, 400) in steps of 0.02
(22 500 shifts); a 16-point prefilter, then a 64-point recheck.
- **4 hits:** three at τ ∈ {−0.02, 0, 0.02} and one at τ = −28.26 ≈ −2γ = −28.27, where the shifted disc contains ρ̄.
- **No hit for τ ∈ (0.02, 400).** The smallest sup/m away from those windows is 0.92, at τ = −28.26 itself.

This is exactly Lemma 1's prediction for a finitely-many object. For BZ, freezing primes and the model (steps
ii–iii) contribute 0, and the actual recurrence set is O(1). It is a θ = 1/2 calibration only, not ζ-strength (F),
and it is a float scan, not Arb. Prop. A for BZ is the trivial winding argument (BZ's Euler tail is zero-free), so no
model Monte Carlo was run.

## 5. Verdict: NO (with a new kill test)

**KT19 (support test; rescoped after review).**

*Scope.* Take any amplification mechanism that produces recurrence near a hypothetical zero through a vertical-shift
limit law. That covers Bagchi/Voronin-type limit theorems, effective universality, and any freezing of finitely many
or log T many primes with a random tail.

*Claim.* For **every object with density N(σ,T) = o(T)** in the relevant strip, the law gives the zero-carrying ball
probability exactly 0 (Prop. A + portmanteau). So the mechanism yields nothing. It produces recurrence only for objects
whose law charges zero-carrying balls, i.e. those that fail density (EP5, DH). This scoping is more general and more
honest than "Euler products", and it does not depend on DMV.

*Escape clause.* A mechanism survives only if it contains an explicit lower bound for the discrepancy at an uncharged
ball (§3.4), equivalently a conditional zero-density lower bound (W). **That is equivalent to proving RH.** So KT19
really reads: *mechanisms whose only quantitative input at the target ball is a limit theorem with error terms are
dead.*

*What it kills.* It kills no true theorem:
- Bagchi's RH ⇔ SR: the ⇐ direction uses no law, and the ⇒ direction uses a ball that is charged under RH.
- Voronin/LLR: non-vanishing targets are out of scope.
- Self-approximation for d ≠ 0, ±1: this uses the pair law at a charged set. A uniform-in-d version as d → 0 would be
  killed, consistent with WALL-1 B.
- The DH/EP5 ≫T zeros: explicitly allowed.

*DMV clause.* A surviving mechanism must also show why its lower bound fails for DMV in its density range (KT14,
θ > 1/2 leg). For ζ-strength (F) this clause is **conditional**, since no such fake is known.

What this track establishes:
- the would-suffice statement (W), read honestly as "one off-line zero ⇒ ≥ T^{θ*+δ} off-line zeros". For every disc
  it is ≡ SR ≡ RH;
- a priori sparsity of recurrence at a zero (Corollary 1): elementary, and probably folklore;
- the exact-zero model deficit (Prop. A). This is trivial given density (portmanteau). Its regularised profile: the
  cost is ≥ I_σ(L) (COMPUTED; reproduced by bb);
- the scale picture: needed T^{θ*−1+δ}; the operative upper bound at the ball is T^{θ*−1} (Lemma 1 + density).
  Lamzouri's pointwise upper-tail range T^{−c/log₂T} is an analogy only, and LLR does not apply at this ball;
- the DMV escape at step (iv), established for θ > 1/2 only. A step (iv) using F_0 is refuted by no known object
  (§4.3). KT19's DMV clause is conditional;
- ARB: four EP5 Rouché recurrences on the continuous circle (§3.2).

What it does not establish: any lower bound of the needed type, or any way to make FE or integrality give one. OPEN
only in the sense that RH ⇐ (W) ⇔ a discrepancy lower bound. That restatement is not a new handle. Expected outcome
met: NO.

## 6. Scripts and outputs

### Trust classes

| result | class |
|---|---|
| Lemma 1, Corollary 1, (W), Prop. A, KT19 | PROVED (same-session; reviewed by bb: SOUND, Prop. A trivial, KT19 rescoped) |
| BZ Lemma 1 scan (§4.5) | COMPUTED (float) |
| EP5 model probabilities (q, w) | COMPUTED (float Monte Carlo) |
| I_σ(L) and L*/L_max | COMPUTED (float; the Chernoff bound is rigorous in principle, but the code is float) |
| four EP5 recurrences and base winding 1 | ARB, reviewed by bb (SOUND) |

Nothing here is KERNEL: no Lean was built.

### Telperion `hunt`/`probe`/`sonc`/`psd`

These certify finite polynomial or matrix inequalities. The would-suffice inequality (W) has **no finite instance for
ζ**: it is a statement about a hypothetical zero, and its finite shadow on a fake is the Rouché certificate above,
which is analytic (Arb), not polynomial. Prop. A and Lemma 1 are general theorems, not finite inequalities. So no
`hunt`/`probe` run was meaningful here. None was attempted, and none is claimed.

- `F1/f1_arb_rouche.py` → `F1/out/f1_arb_rouche.txt`: Arb continuous-circle Rouché certificates and base winding for
  EP5 (python-flint 0.9, T's venv).
- `F1/f1_tel_winding.py` → `F1/out/f1_tel_winding.txt`: cross-check via `telperion.arb_fakes.rigorous_winding`.
- `F1/f1_bz_scan.py` → `F1/out/f1_bz_scan.txt`: Lemma 1 check on H's BZ (float).

- `F1/f1_ldp.py` → `F1/out/f1_ldp.txt`: the I_σ(L) table (snapshot of the run log; that run's own L* step was
  stopped as too slow). The σ = 0.9 rows with L ≥ 4 are unreliable (λ* at the search cap).
- `F1/f1_lstar.py` → `F1/out/f1_lstar.txt`: the L* vs L_max table, by grid interpolation of I_σ.
- `F1/f1_ep5_frozen.py` → `F1/out/f1_ep5_frozen.txt`: EP5 frozen-prime model recurrence probabilities (N = 2·10⁵ per
  row).
- Both single-threaded (BLAS pinned to 1 thread); at most 2 processes; swap 0.
- `F1/refs/`: arXiv 2407.12746 (Pintz–Révész), 2012.09045 (Révész), 2101.04638 (Endo), 2110.03288 (Dong).

## Review applied (2026-10-14)

Review: `[auditor's tree]/review_wall2_F1/REVIEW_wall2_F1_2026-10-14.md` (AI review by session bb; not a human referee).
The verdict NO is endorsed. The memo before these edits is saved as `F1/out/effective_prereview_bb.md`; the earlier
pre-DMV-fix version is `F1/out/effective_preDMVfix.md`.

0. Kill test renumbered **KT15 → KT19** (KT15 is X3's definability / almost-periodicity test).
1. (W): the Rouché/union bound is SOUND; the factor is sharpened to 2√(r² − (β−β0)²).
   - Added that (W) for every disc ≡ SR ≡ RH, so the power saving buys nothing.
   - Restated (W) as "one off-line zero forces ≥ T^{θ*+δ} zeros".
   - Corollary 1 relabelled as elementary, probably folklore.
2. Prop. A: SOUND but trivial. Added the portmanteau argument: Lemma 1 + density + weak convergence, with no Euler
   product needed.
   - The polygon dichotomy is now scoped as density vs not.
   - "cost = I_σ(L)" → "cost ≥ I_σ(L)".
   - "faster than any power" now refers to the probability.
   - The X ↦ −X justification is withdrawn and replaced by bb's I₀ argument.
   - "PROVED, standard" for the LDP asymptotics → "standard method; not written out".
3. Citations: LLR Thm 1.1 needs a non-vanishing target, so it does not apply at this ball. The operative upper bound is
   T^{θ*−1}. Lamzouri's range is labelled a pointwise upper-tail statement, used only as an analogy.
4. EP5: added bb's reproduction (q = 2.05e−4 ± 0.23e−4), the 4-distinct-events caveat on WALL-1's 1.9e−4, and the
   note that the agreement is a theorem. The freezing column is marked as a total-probability tautology.
5. DMV/FE/integrality:
   - The θ-strength DMV leg is kept: DMV's zeros near σ = 1 are off its natural line.
   - The lead's points (a)–(c) were added to §0 and §4.3.
   - §4.4 now says it reduces to "a proof must use what the fake lacks".
   - The χ-phase obstruction is withdrawn as a GAP: Hardy–Littlewood has linear phases.
   - "LV predicts non-recurrence" → "LV gives a DH-level cap".
   - The Selberg-zeta ⇒ integrality inference is dropped.
6. KT19 rescoped to objects with density o(T). Its escape clause is stated to be RH-equivalent. Noted that it kills no
   true theorem.

Also added: §4.5, a float check of Lemma 1 on track H's BZ (harness READY), as the lead suggested.

Not changed: the verdict; Lemma 1; the EP5 Arb certificates; the computations in §3.

Auditor spot-check edits (lead, 2026-10-14):
- §4 correction note: "β = 0.75 on its own line" is marked as the original BZ, since revised by track H to β = 0.85.
- In §0 and §4.5, BZ at β = 0.85 is described as "β = 0.85 (beyond-line status under review)", pending bb's H
  referee: planting at 0.85 may degrade (F) to θ ≈ 0.7, which would move the line to 0.85. §4.5's scan result itself
  (recurrence only at τ ≈ 0 and τ ≈ −2γ) does not depend on this.
- BZ recheck closed (lead): every "β = 0.85 (beyond-line status under review)" is replaced by "β = 0.85, beyond its
  natural line (theory: yes; (F) at θ = 1/2 CONJECTURED; finite-range evidence seed-dependent)".
- Arb Rouché certificates reviewed by bb (SOUND), with three edits in §3.2:
  - The trust label now reads "ARB, reviewed by bb (SOUND)". `f1_arb_rouche.py` depends on acb Hurwitz zeta; the
    `f1_tel_winding.py` cross-check also depends on arb_fakes from the unpushed branch wall2/telperion-fakes.
  - Added a note that the global D_up > m_lo columns are irrelevant, since the pointwise arc-by-arc test passes on
    every arc.
  - Added a note that τ = −14317/1000 maps ρ0 onto EP5's lowest zero (15.668), so it is not recurrence-frequency
    evidence.
