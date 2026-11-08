# DQ-1 wave 5, agent Z3: unconditional 9/32 for every conductor

Z3, 2026-11-01. AI work by Z3 alone. Not reviewed. No operator read-back. conjecture1_proved = False.
**Nothing here is progress on RH.** Every bound below is a bound on Λ_χ, the generalised de Bruijn–Newman constant of a real
primitive Dirichlet character. None is GRH. The method is ζ-blind (C2/Y3's S-floor machinery) and, where it uses zero
verification, it uses Platt's finite verification only.

Requirements: dq1/WAVE5.md (md5 e574af4a at the start of the session; 2ad590b4 on disk later, lines 1–111 unchanged
as shown to me), §3 Z3. Inputs read: WAVE4.md §1–2; Y3/memo.md 3779ce49 (to EOF); REVIEW_Y3 799a8fa8 and REVIEW_Y3_G1 (to EOF);
P5/memo.md §A, §A.9, §A.13; the published v2 paper §7 ([local path], lines 655–966, read-only);
Y3/scripts y3_sweep.py, y3_big.py, y3_big2.py, y3_bounds.py (to EOF).

Labels: **CITED-READ** (read at source this session, page given); **PROVED** (argument written here, unreviewed); **COMPUTED**
(float/mpmath, or a coarse-grid Arb value that is not a cover); **CERTIFIED (Arb)** (python-flint balls, outward rounding,
0 failures, complete cover, as-run code and md5 archived); **FROM MEMORY** (never load-bearing).

Scripts and outputs: `dq1/Z3/scripts/` (md5s in §9). Every job ran on one core, BLAS pinned to 1 thread, at most two
jobs at a time, longest job 7 min. **Compute total ≈ 1.6 CPU-h** (1.35 in completed ledgers, §9).

---

## 0. Outcome

| # | Target (WAVE5 §3 Z3) | Outcome |
|---|---|---|
| 1 | Λ_χ < 9/32 unconditionally for EVERY real primitive χ | **NOT REACHED; LOCATED EXACTLY.** The x-uniform S-floor route cannot do it below m ≈ 10⁷ (the wall is a floor-only wall, §2.1), and every published certificate that locates zeros (FGMPS's region (a)) is a moving barrier whose bound is pinned at Y(0)²/2 (§2.3, PROVED + numerics). What closes it is a Polymath-shaped barrier per character (§2.4, §5). **Theorem Z3-B** (§3.2a, PROVED) + the outer-floor cover (§3.2, §3.5, CERTIFIED) reduce "< 9/32 for every χ with 3 ≤ m ≤ 4·10⁵" to that barrier: **Λ_χ ≤ 0.27462 for every such χ whose barrier [X, X+1] × [y_b, 1] × [0, 0.28] is verified**, uniformly in m, with the same effective conductor m·X ≈ 2·10⁸ for all of them. This covers all 242 characters of FGMPS (106 of which they leave above 9/32) and 2.4·10⁵ more. The barrier is FGMPS's own kind of computation (their code is private, p.79). |
| 2 | push the unconditional wall below 10^{7.03} / 10^{7.34} | **DONE (Arb class), Theorem Z3-U (§4.4; bb REVIEW_Z3 e9cdbb52 CONFIRMS):** by the stepped ledgers, odd 9 500 000 ≤ m ≤ 10⁸ (from 10^{6.98}): Λ_χ ≤ 0.2807684; even 21 000 000 ≤ m ≤ 10⁸ (from 10^{7.32}): Λ_χ ≤ 0.2807632; m ≥ 10⁸ by C2 (≤ 0.2764282); all < 9/32. Six t-slabs at p = 2.6 with the q-dependent kernel term and per-slab floors (H-B Thm 9 with per-step p, §4.1). Against the published Remark U2 (15 848 932 / 36 307 806): −0.22 / −0.24 decades; now slightly BELOW the exact-floor one-step wall. **This changes the published record: reported to the lead, not published.** The slack that remains is floor_box's corner slack for t > 0 (0.1–0.2, §4.2, measured). |
| 3 | lower U1's 0.49330 | **LOCATED, not moved:** 0.4933 is within 8·10⁻⁴ of the floor-only limit (0.4926 with the exact floor and q-adapted p; §3.4, COMPUTED). Only zero location moves it: under (B), Theorem Z3-B gives 0.2746 at m = 3. |
| 4 | the four named attempts | multi-step contraction: DONE (item 2). FGMPS barrier × Y3 contraction: PROVED to gain nothing with their published data (§2.3); the right composition is Theorem Z3-B. H-B derivative kernel × Y3 floor: COMPUTED potential 0.248–0.257 on top of Z3-B at p ≈ 3–3.5 (§5.2); needs two certifiers (Z3-B3). FGMPS data + small-m floor: their Table 1/10 data (t₀, y₀, X) read at source; X ≈ 2h_m is what makes m·X ≈ 2·10⁸ uniform (§2.1); no composition with their pairs helps (§2.3). |
| 5 | calibration on FGMPS's χ above 9/32 | χ₋₁₁ (0.28605, their worst small one) and the 106 reference pairs above 9/32: under (B), 0.2740 for m = 11 (band [10, 12]) and ≤ 0.27462 for all; consistency: their region (a) IS hypothesis (B) with a different box (§2.3, §5.1). Siegel rule PASS (every bound ≥ 0.264; the t = 0 floor never sees zeros). |
| 6 | soundness checklist | R-ball: big2's v₀ ≥ 2500 guard and B3 constants are v₀-generic (§3.1); R-dir: floors used as lower bounds, 8/(p² − q_i) with q ≤ q_i, L_lo rounded down, T upper ends; R-tail: B3's three regions unchanged (larger v₀ only helps); R-split: band edges shared, t-seams overlap (asserted in z3_stepped_bound), x: G1 [x_min, 10⁴] ∪ LX [10⁴, ∞) or LX [4v₀, ∞) with 4v₀ ≤ x_min; R-asrun: md5s in §9; R-label: pilots and measurements are COMPUTED, only 0-failure covers are CERTIFIED. One soundness slip caught and quarantined: a depth-0 pass-1 "floor" of −10⁴ on 12 even bands made bogus one-step rows (k < 0); they were redone (`scripts/superseded/`). |

Compute: 1.35 CPU-h in completed ledgers + ≈ 0.25 CPU-h in pilots, measurements and aborted runs ≈ 1.6 CPU-h (cap 4), never
more than two workers, longest job 7 min.

**Trust classes (WAVE5 Amendment 1, F5).** Everything here built on Y3/P5/U1 machinery (the Gaussian-tilt identity, the G1/LX
certifiers with B1–B4, the transfer Planat Thm 2.1 + Prop 2.3 + H-B Thm 9 transposed to L(s, χ), the landing) **inherits
trust class T3: AI-written proofs reviewed by one AI reviewer**, with Arb certificates (T2) and unrefereed preprints (T4).
Two uses of FGMPS Thm 4.3 / Prop 4.18 carry BOTH labels — "stated at source for 3 ≤ m ≤ 4·10⁵" (CITED-READ) and "for every m:
our reading of their proof, checked only by the auditor (REVIEW_P5_A12)" — wherever they are load-bearing:
- **Theorem Z3-U (§4.4, m ≥ 9.5·10⁶ / 2.1·10⁷)** uses Lemma Z′ (Y3 p2z_small, 3 ≤ m ≤ 10⁸) for the compact attainment of the
  first contact; Lemma Z′ rests on FGMPS Thm 4.3 + Prop 4.18 beyond 4·10⁵. Both labels apply; so Z3-U is T3 + the reading.
- **Theorem Z3-B (§3.2a)** is stated for 3 ≤ m ≤ 4·10⁵ and uses FGMPS Thm 2.7 and Lemma 3.1 INSIDE their stated range (no
  reading needed); its Remark (iv) extension beyond 4·10⁵ would use Lemma Z′ and carries both labels. The outer-floor covers
  (§3.2, §3.5) are T2 on T3 inputs (the LX v-monotonicity A.9.2 parts (b)–(g) were read, not fully re-derived, by bb).

**Reassortment and new avenue:** Y3's blockers K2/K3 × Y2's far-field idea (the barrier is far-field control of the zero set);
Planat v2 §3–4 and Platt 1305.3087 read at source (§6).

---

## 1. Attack: the target and the sources

**Target (exact).** Remove OpenAI's 7/8 from Theorem Y3: Λ_χ < 9/32 for every real primitive χ with no zero-free half-plane.
At minimum, push the unconditional wall below 10^{7.03} / 10^{7.34} and lower U1's 0.49330.

**Sources read at source this session (page numbers are the PDF's).**
- **FGMPS 2610.27343**, CITED-READ:
  - p.5 (§1.2): Platt's height h_m = max(10⁸/m, 200 + A(m)·10⁷/m), A(m) = 7.5 (m even), 3.75 (m odd), for every primitive
    character of modulus m ≤ 4·10⁵; "in the conductor range covered by Platt, no real zero occurs";
  - p.6 (§1.4): the architecture: initial rectangle (Platt), moving barrier of width Δ_D, right tail at t₀;
  - p.10–11: Thm 2.6 (strip theorem, time-shifted: zero-free above y₀ at t₀ ⇒ zero-free above √(y₀² − 2(t − t₀)) at t > t₀,
    and Λ_L ≤ t₀ + y₀²/2); Thm 2.7 (3 ≤ m ≤ 4·10⁵, t > 0: all but finitely many zeros real and simple; finitely many multiple
    zeros), proved from their Thm 8.1 and Prop 3.2;
  - p.13: Lemma 3.1 (H_t(iy) > 0 for t ≥ 0, 3 ≤ m ≤ 4·10⁵, from Platt's Thms 10.1 and 10.2); Prop 3.2 (zero velocity with the
    r₀/z term; Hermite splitting (3.1)–(3.2));
  - pp.14–16: Lemma 3.3 and its proof. The barrier hypothesis (3) is X ≤ x ≤ X + Δ_D, √(y₀² + 2(t₀ − t)) ≤ y ≤ √(D² − 2t),
    0 ≤ t ≤ t₀; the inner first-contact argument uses the global strip y_k² ≤ D² − 2t₁ = Δ_D² + Y(t₁)² to make the paired
    contribution of a far zero non-negative; Cor 3.4; Remark 3.2 (condition (1) follows from Platt whenever X ≤ 2h_m);
  - p.53 (§6.1): the barrier search window X ∈ [2h_m − Δ_m, 2h_m], Δ_m = 100 + 4500/m, X ≥ 487.49 > 480 for all m ≤ 4·10⁵;
    §6.2: hypothesis (1) from Platt;
  - p.56 (§6.4): regions (a), (b), (c); p.63 (§6.8): region (a) is the moving barrier, verified on time cells;
  - p.73 (Remark 6.3, §6.10): one D = 1 certificate covers every smaller cap; Λ* = inf over admissible triples;
  - p.74 (Table 1): the six small-conductor pairs with X/10⁷ = 6.6666, 4.9999, 3.9999, 2.8571, 2.4999, 2.4999, M_a = 3989
    throughout the barrier; p.78 (§7.6): χ₋₁₁, X = 18 181 753.57…, (t₀, y₀) = (7/25, 11/100), λ = 0.28605, region (a) with 248
    time nodes × 1321 spatial cells, margin 0.0947; p.78–79 (§7.7, Table 8): 242 characters, 106 reference pairs above 9/32 at
    D = 1, max λ_pair = 0.29782;
  - p.79: **"The source code, exact input parameters and detailed verification records are retained in a private repository and
    can be made available to referees during peer review."**
  - p.86 (Remark 8.2): t₀ should scale like C/log(2h_m).
- **Hakimoglu-Brown 2610.12803**, CITED-READ:
  - p.1: Thm 1 (Λ ≤ 0.13963 for ζ given 7/8), X = 60 000 083 951.5 (Polymath's barrier location), b = 1/25;
  - p.9: the kernel inequality q′ ≤ −2 − (4q/p)S + 8q/(p² − q) for p² ≥ 5q at a simple highest zero, "Lemma 2 places a contact
    zero outside the finite region, so symmetry permits x > X"; Prop 4 (S(x, 4, t) > 21/4 for x ≥ X, 0 ≤ t ≤ 1/5); the
    derivation of (18) with the perturbed barrier Q_ε, compact attainment via Polymath's Thm 1.5(i);
  - p.10, Remark 5: "neither formula may be extrapolated to σ = 1 to claim an unconditional improvement", because of the time
    restriction t ≤ 1/5;
  - p.11–12: Z, J, ψ decreasing; Prop 7 (triangle) and Prop 8 (Euler-product) floors with the heat-weight gain u = σ_p + 5.57t₋;
  - p.12–13: **Thm 9** (stepped comparison): M(0) ≤ q₀, 0 = t₀ < … < t_n ≤ 1/5, fixed p > 0, S(x, p, t) ≥ C_i for x ≥ X and
    t ∈ [t_i, t_{i+1}], p² ≥ 5q_i, k_i = 4C_i/p − 8/(p² − q_i) > 0, e^{k_i d_i}(2 + k_i q_{i+1}) ≥ 2 + k_i q_i ⇒ M(t_n) ≤ q_n and
    Λ ≤ t_n + q_n/2. Its proof is per step: "Given M(t_i) ≤ q_i … at a highest simple zero with q > b, Lemma 2 places the zero at
    |x| > X";
  - pp.13–17: Lemma 10 (kernel inequality with (λ, μ) and Φ(D, r) ≥ 0), Prop 11 (C*, G*), **Thm 12** (derivative-kernel
    stepped theorem; k_i = 4(λ_iC_i/p − μ_iG_i − 2λ_i/(B − q_i) − 2μ_i(B + q_i)/(B − q_i)²)), Table 3 (λ ∈ [1.718, 1.920],
    μ ∈ [0.868, 1.345]); p.22: the Bernstein certificate of Φ_i ≥ 0.
- **Planat 2609.37164 (v2)**, CITED-READ:
  - pp.3–5: Thm 2.1 ((y²)′ ≤ −2 − 4y²G_τ for a simple zero of maximal height; the identity (4) uses only 0 ≤ v ≤ y), Cor 2.2,
    **Prop 2.3** (η ≥ √5 y ⇒ G ≥ L_η/η − 2/(η² − y²); the proof is term by term over external pairs with r = v/y ∈ [0, 1], so it
    needs every other zero at height ≤ y, i.e. the zero of GLOBAL maximal height);
  - pp.9–13: **Prop 3.3** (hybrid height-envelope separation: a zero-free unit-width barrier on [0, τ_ext] plus real zeros in
    0 ≤ Re z ≤ X at τ = 0 ⇒ no zero with 0 ≤ Re z ≤ X has |Im z| ≥ y_b on that interval; proof via the paired contribution (26)
    4y(b² − y² − (x − a)²)/(…) ≤ 0 when |x − a| ≥ 1 and b ≤ 1); Thm 4.1 (a lower barrier); **Prop 4.2** (two-envelope
    comparison: left population at rate 2, right population with the collective gain); Cor 4.3.
- **Platt, arXiv 1305.3087** (journal: Math. Comp. 2016, where FGMPS cite Thms 10.1/10.2), CITED-READ: **Thm 7.1**: GRH holds for
  Dirichlet L-functions of primitive character and modulus q ≤ 400 000 to height t₀ = max(10⁸/q, 7.5·10⁷/q + 200) for even q and
  max(10⁸/q, 3.75·10⁷/q + 200) for odd q; **Thm 7.2**: L_χ(1/2) ≠ 0 for every primitive χ of modulus q ≤ 2 000 000. (p.14–15.)
- **The published v2 paper** (main.tex §7, CITED-READ): Theorems C2, Y3, U1 and Remark U2 as published; the Y3 constants and
  thresholds (0.27912; 0.4932941 / 0.4908346; 15 848 932 / 36 307 806); the statement that U1 is "the first bound below 1/2
  that is uniform in the conductor and uses no zero-free half-plane, no GRH and no numerical zero verification".
- **Inherited (Y3, P5; bb-reviewed; re-used unchanged):** the Gaussian-tilt identity, the LX machinery with v-monotonicity
  (P5 A.9.1–A.9.2) and its B1–B4 repairs (y3_big2.py aafeba32), the G1 certifier (y3_cert.py 5b375c5b), the landing formula
  (y3_bounds.py), Lemma Z′ for 3 ≤ m ≤ 10⁸ (p2z_small).

**Nothing FROM MEMORY is load-bearing.**

---

## 2. Where the unconditional route stands, and what each attempt can and cannot do

**2.1 The one-step wall is a floor-only wall (restating Y3 §2 with the sources).** From q₀ = 1 the landing time
t_min + k⁻¹log((2 + k(1 − 2t_min))/(2 + kb)) + b/2 is below 9/32 iff k ≥ 3.765 (Y3 f0_threshold; reproduced in §3.3 below:
k = 3.9162 gives 0.27701, k = 3.80 gives 0.28025). With an x-UNIFORM floor S ≥ L/4 + CF(p) the rate is k = L/p + 4CF/p −
8/(p² − 1), so L ≳ 15 is forced: that is Y3's K3. At m = 3 the x-uniform floor is essentially exact (Y3 §5: truth 0.415 vs
certified 0.39 at p = 20) and gives k ≈ 0.06: that is U1's 0.4933, and §3.4 shows that no floor-only variant (q-adapted p,
t-dependence) moves it by more than 10⁻³. **The x-uniform floor is small at small m because inf_x S is taken at x ≈ 0, where
H_t has no zeros nearby** (the first zero of L(s, χ₋₃) is at height 8.04, i.e. x = 16): the floor at x = 0 is a statement about
a region that, for small m, contains no zero at all. The truth at the highest zero's location is far larger: for any zero at
|x| ≥ X the Euler-product floor is ¼log(m|x|/4π) − O(1) (§3.1), and with X at Platt's height, m·X ≈ 2·10⁸ for EVERY m ≤ 4·10⁵,
so the effective L is 16.6 regardless of m. The obstruction is therefore not the floor but **the location of the highest
zero**: nothing in the x-uniform route knows that the non-real zeros of H_t are far out.

**2.2 What locates the zeros: a barrier (CITED-READ).** Platt (Thm 7.1) gives, at t = 0, that every zero with |x| ≤ 2h_m is
real. To keep the non-real zeros out of |x| ≤ X for t > 0 one needs a zero-free vertical strip, verified in (x, y, t): this
is Polymath's barrier for ζ (used by H-B through his Lemma 2, "a contact zero outside the finite region"), FGMPS's region (a)
for L(s, χ), and Planat's unit-width barrier in Prop 3.3. The S-floor route and the barrier route are not competitors: H-B's
Theorem 9 is precisely "barrier + floor at x ≥ X", and Planat's Prop 4.2 is the two-population form of the same argument.
Theorem Z3-B (§3) is that composition written out for L(s, χ) with Y3's certifiers supplying the floor.

**2.3 Why FGMPS's published certificates cannot be composed with the floor (PROVED; checked numerically).** FGMPS verify
region (a) = [X, X + Δ_D] × [Y(t), U_D(t)] × [0, t₀] with Y(t) = √(y₀² + 2(t₀ − t)), Δ_D = √(D² − y₀² − 2t₀) (Lemma 3.3 (3),
p.15). Their inner argument gives, for 0 ≤ t ≤ t₀, no zero in {|x| ≤ X, y ≥ Y(t)}; it needs the far zeros to satisfy
y_k² ≤ Δ_D² + Y(t)², which the strip supplies. Suppose we add the outer contraction: M_out(t)² ≤ Q(t) with Q′ = −2 − kQ from
Q(0) = 1 (k ≈ 4 from §3). The global maximum at time t is then ≤ max(Q(t), Y(t)²), and the outer zero is the global highest
(so that Planat's Prop 2.3 applies to it) only while Q(t) ≥ Y(t)². On the whole of [0, t₀] this holds for χ₋₃ (Q(0.26) = 0.0405
against Y(0.26)² = y₀² = 0.0182), so the composition gives Λ ≤ t₀ + Q(t₀)/2 = 0.2803, WORSE than their 0.2697: their region
(b) at t₀ already does better than our outer contraction at that time. Conversely, lowering t₀ along the inclusion line
y₀′² + 2t₀′ = y₀² + 2t₀ (Remark 6.3, §7.2: a verified region (a) covers any pair with a higher bottom edge) leaves λ_pair =
(y₀² + 2t₀)/2 unchanged. So **with FGMPS's data the bound is Y(0)²/2, fixed by the lowest height their barrier was verified
to, and no outer improvement can move it.** The composition needs a barrier verified lower and wider; their code is private
(p.79). This closes Y3's §6.1 (B) as stated there: it is sound, and its gain is zero without a re-verification.

**2.4 What a composition needs instead: a Polymath-shaped barrier.** Planat's Prop 3.3 uses a unit-width barrier
[X, X + 1] × [y_b, 1] × [0, τ_ext]: then the far-zero paired contribution is ≤ 0 by |x − a| ≥ 1 ≥ b² (no reference to the
strip's time shift), the inner population stays below the CONSTANT y_b, and the inner boundary no longer rises with t₀. With
that barrier the outer contraction lands at T with Q(T) = y_b², and Λ ≤ T + y_b²/2. That is Theorem Z3-B.

---

## 3. Theorem Z3-B: barrier × Platt × Y3 outer floor (PROVED; the floor CERTIFIED; the barrier is the hypothesis)

### 3.1 The outer floor (new certificate; the LX machinery at a large v₀)

Y3's LX certifier `y3_big2.big2(Rb, taub, v0, a)` certifies S_χ(x, p, t) − L/4 ≥ value for every x ≥ 4v₀ (P5 A.9.2:
every piece of the bound is monotone in v = x/4 for v ≥ v₀ ≥ 2500, so the value at v₀ is a floor for all larger v). Its floor
is ½(ρ_lo − Z(Re c₁)) − K/2 with ρ_lo = max(½ψ(ũ), ½(log v₀ − γ − 1/(2v₀))) (DLMF 5.7.6), so at large v₀ it is
¼log(x/4) − γ/4 − ½(−ζ′/ζ)(σ′ + …) − K/2: **the ¼log(m|x|/4π) gain is already in the certifier**; Y3 and P5 ran it only at
v₀ = 2500 because their floors had to be uniform in x. The B3 domain guard needs v₀ ≥ 2500 and its constants (0.5002, the
s₁ ≥ 2500 Gaussian domination, the IIa restart (v₀ − R)/2 + 1/log v₀) are written for general v₀ ≥ 2500 (Y3 §4.3; bb REVIEW_Y3
§3): they only get easier as v₀ grows. The (R, τ) parametrisation and R-cover are y3_sweep's (R = σ′ + τ²L/2, four-corner
hull, contiguous τ-slabs). I copied the LX loop of y3_sweep.py into `z3_outer_sweep.py` with v₀ as a parameter and no G1 part.

**Pilot (`pilot_outer.py` → `pilot_outer_p25.out`, COMPUTED per box, 0.011 s per box):** at p = 5/2 on the band
3 ≤ m ≤ 400, S − L/4 ≥ 1.37 (v₀ = 2500, small t) rising to 2.87 (10⁶), 3.44 (10⁷), 3.67 (2.5·10⁷) at small t, and higher at
larger t (3.65 at 10⁷, t ≈ 0.26). Against ¼log(4v₀) = 4.38 at 10⁷ the slack is ≈ 0.9: ½Z(1.75) = 0.50 (the Euler-product
worst case at σ′ = 1.75) + γ/4 = 0.14 + K/2 ≈ 0.2 + the coarse R-box. The parity dependence vanishes at large v₀ (the ψ(ũ)
branch of ρ_lo is never the maximum).

**The cover (`z3_outer_bands.py` → `outer_p25_*.DONE`, CERTIFIED (Arb), §3.2 table).** Bands [m_lo, m_hi] from 3 to 4·10⁵
with ratio ≈ 1.25 (53 bands × 2 parities); on each band v₀ = ⌊X_min/4⌋ with X_min = 2h(m_hi) − Δ(m_lo), h(m) = max(10⁸/m,
200 + 3.75·10⁷/m) (Platt's odd-modulus height, the smaller of the two, so valid whatever the parity of the modulus), Δ(m) =
100 + 4500/m (FGMPS (6.1)–(6.2)); t ∈ [10⁻⁴, 0.28]; p = 5/2; pass 1 measures the worst box value at depth 0, pass 2 certifies
CF = ⌊10³·worst⌋/10³ − 10⁻³ with bisection. Then, in Arb with the exact CF float, C = L_lo/4 + CF, k = 4C/p − 8/(p² − 1),
T = t_min + k⁻¹log((2 + k(1 − 2t_min))/(2 + kb)), b = 10⁻⁴.

### 3.2 The outer-floor cover of record (CERTIFIED (Arb); `outer_p25_table.json`, 103 rows, 52 bands; one-step landing)

Columns: band; x_min = ⌊X_min(band)⌋ (the smallest barrier location Platt allows on the band); x_lx = 4v₀ (where LX takes over;
below it, G1 boxes); for each parity: CF (the certified S − L/4 ≥ CF for |x| ≥ x_min, t ∈ [10⁻⁴, 0.28], p = 5/2), boxes, k,
Λ ≤ T + b/2 (Arb upper end). The even bands marked FAILS are the ones whose one-step composed landing is not below 9/32; they
are re-certified time-stepped in §3.5. Every row: 0 failed boxes, T ≤ 0.28 asserted, p² ≥ 5 asserted, CF the exact float.

| band | x_min | x_lx | CF odd | boxes | k | Λ ≤ (odd) | CF even | boxes | k | Λ ≤ (even) |
|---|---|---|---|---|---|---|---|---|---|---|
| [3, 4] | 49998400 | 49998400 | 3.467 | 201 | 4.005 | 0.27459 | — | — | — | — |
| [4, 5] | 39998772 | 39998772 | 3.411 | 201 | 4.030 | 0.27390 | 3.412 | 201 | 4.121 | 0.27149 |
| [5, 6] | 33332332 | 33332332 | 3.365 | 201 | 4.046 | 0.27348 | 3.365 | 201 | 4.046 | 0.27348 |
| [6, 8] | 24999148 | 24999148 | 3.293 | 201 | 4.004 | 0.27462 | 3.293 | 201 | 4.004 | 0.27462 |
| [8, 10] | 19999336 | 19999336 | 3.238 | 201 | 4.031 | 0.27389 | 3.238 | 201 | 4.031 | 0.27389 |
| [10, 12] | 16666116 | 16666116 | 3.192 | 201 | 4.047 | 0.27347 | 3.192 | 201 | 4.047 | 0.27347 |
| [12, 15] | 13332856 | 13332856 | 3.136 | 201 | 4.030 | 0.27392 | 3.136 | 201 | 4.030 | 0.27392 |
| [15, 19] | 10525912 | 10525912 | 3.077 | 201 | 4.025 | 0.27406 | 3.077 | 201 | 4.025 | 0.27406 |
| [19, 24] | 8332996 | 8332996 | 3.019 | 201 | 4.027 | 0.27401 | 3.019 | 201 | 4.027 | 0.27401 |
| [24, 30] | 6666376 | 6666376 | 2.963 | 201 | 4.030 | 0.27390 | 2.963 | 201 | 4.030 | 0.27390 |
| [30, 38] | 5262904 | 5262904 | 2.904 | 201 | 4.025 | 0.27404 | 2.904 | 201 | 4.025 | 0.27404 |
| [38, 48] | 4166448 | 4166448 | 2.845 | 201 | 4.025 | 0.27404 | 2.845 | 201 | 4.025 | 0.27404 |
| [48, 60] | 3333136 | 3333136 | 2.790 | 201 | 4.031 | 0.27389 | 2.790 | 201 | 4.031 | 0.27389 |
| [60, 75] | 2666488 | 2666488 | 2.734 | 201 | 4.030 | 0.27390 | 2.734 | 201 | 4.030 | 0.27390 |
| [75, 94] | 2127496 | 2127496 | 2.677 | 201 | 4.029 | 0.27395 | 2.677 | 201 | 4.029 | 0.27395 |
| [94, 118] | 1694764 | 1694764 | 2.621 | 201 | 4.029 | 0.27393 | 2.621 | 201 | 4.029 | 0.27393 |
| [118, 148] | 1351212 | 1351212 | 2.564 | 201 | 4.029 | 0.27394 | 2.564 | 201 | 4.029 | 0.27394 |
| [148, 185] | 1080948 | 1080948 | 2.508 | 201 | 4.030 | 0.27391 | 2.508 | 201 | 4.030 | 0.27391 |
| [185, 232] | 861944 | 861944 | 2.452 | 201 | 4.030 | 0.27392 | 2.452 | 201 | 4.030 | 0.27392 |
| [232, 290] | 689532 | 689532 | 2.396 | 201 | 4.031 | 0.27390 | 2.396 | 201 | 4.031 | 0.27390 |
| [290, 363] | 550848 | 550848 | 2.340 | 201 | 4.030 | 0.27391 | 2.340 | 201 | 4.030 | 0.27391 |
| [363, 400] | 499884 | 499884 | 2.315 | 201 | 4.080 | 0.27258 | 2.315 | 201 | 4.080 | 0.27258 |
| [400, 500] | 399888 | 399888 | 2.260 | 201 | 4.031 | 0.27389 | 2.260 | 201 | 4.031 | 0.27389 |
| [500, 630] | 317348 | 317348 | 2.202 | 201 | 4.027 | 0.27398 | 2.202 | 201 | 4.027 | 0.27398 |
| [630, 800] | 249892 | 249892 | 2.142 | 201 | 4.024 | 0.27408 | 2.142 | 201 | 4.024 | 0.27408 |
| [800, 1000] | 199892 | 199892 | 2.086 | 201 | 4.030 | 0.27392 | 2.086 | 201 | 4.030 | 0.27392 |
| [1000, 1300] | 153740 | 153740 | 2.021 | 201 | 4.015 | 0.27432 | 2.021 | 201 | 4.015 | 0.27432 |
| [1300, 1600] | 124896 | 124896 | 1.969 | 201 | 4.037 | 0.27373 | 1.969 | 201 | 4.037 | 0.27373 |
| [1600, 2000] | 99896 | 99896 | 1.913 | 201 | 4.030 | 0.27391 | 1.913 | 201 | 4.030 | 0.27391 |
| [2000, 2500] | 79896 | 79896 | 1.857 | 201 | 4.030 | 0.27392 | 1.857 | 201 | 4.030 | 0.27392 |
| [2500, 3200] | 62396 | 62396 | 1.795 | 201 | 4.020 | 0.27418 | 1.795 | 201 | 4.020 | 0.27418 |
| [3200, 4000] | 49896 | 49896 | 1.739 | 201 | 4.029 | 0.27394 | 1.739 | 201 | 4.029 | 0.27394 |
| [4000, 5000] | 39896 | 39896 | 1.683 | 201 | 4.029 | 0.27395 | 1.683 | 201 | 4.029 | 0.27395 |
| [5000, 6300] | 31644 | 31644 | 1.625 | 201 | 4.025 | 0.27404 | 1.625 | 201 | 4.025 | 0.27404 |
| [6300, 8000] | 24896 | 24896 | 1.565 | 201 | 4.022 | 0.27414 | 1.565 | 201 | 4.022 | 0.27414 |
| [8000, 10000] | 19896 | 19896 | 1.509 | 201 | 4.028 | 0.27398 | 1.509 | 201 | 4.028 | 0.27398 |
| [10000, 13000] | 15284 | 15284 | 1.443 | 201 | 4.011 | 0.27442 | 1.443 | 201 | 4.011 | 0.27442 |
| [13000, 16000] | 12396 | 12396 | 1.391 | 201 | 4.033 | 0.27383 | 1.391 | 201 | 4.033 | 0.27383 |
| [16000, 20000] | 9899 | 10000 | 1.337 | 402 | 4.030 | 0.27392 | 1.337 | 402 | 4.030 | 0.27392 |
| [20000, 25000] | 7899 | 10000 | 1.338 | 656 | 4.121 | 0.27151 | 1.338 | 1152 | 4.121 | 0.27151 |
| [25000, 32000] | 6149 | 10000 | 1.317 | 704 | 4.176 | 0.27006 | 1.317 | 1304 | 4.176 | 0.27006 |
| [32000, 40000] | 4899 | 10000 | 1.221 | 794 | 4.121 | 0.27149 | 0.896 | 1492 | 3.601 | 0.28603 (FAILS) |
| [40000, 50000] | 3899 | 10000 | 1.136 | 942 | 4.075 | 0.27272 | 1.134 | 1680 | 4.071 | 0.27281 |
| [50000, 63000] | 3074 | 10000 | 1.135 | 1030 | 4.161 | 0.27044 | 1.135 | 1748 | 4.162 | 0.27043 |
| [63000, 80000] | 2399 | 10000 | 1.039 | 1134 | 4.100 | 0.27204 | 1.008 | 1952 | 4.051 | 0.27334 |
| [80000, 100000] | 1899 | 10000 | 0.961 | 1157 | 4.072 | 0.27280 | 0.961 | 1974 | 4.072 | 0.27280 |
| [100000, 130000] | 1438 | 10000 | 0.889 | 1230 | 4.046 | 0.27349 | 0.693 | 2214 | 3.732 | 0.28219 (FAILS) |
| [130000, 160000] | 1149 | 10000 | 0.835 | 1264 | 4.064 | 0.27300 | 0.558 | 2241 | 3.621 | 0.28544 (FAILS) |
| [160000, 200000] | 899 | 10000 | 0.798 | 1289 | 4.088 | 0.27239 | 0.570 | 2338 | 3.723 | 0.28244 (FAILS) |
| [200000, 250000] | 699 | 10000 | 0.759 | 1428 | 4.115 | 0.27166 | 0.437 | 2421 | 3.600 | 0.28607 (FAILS) |
| [250000, 320000] | 534 | 10000 | 0.636 | 1428 | 4.008 | 0.27452 | 0.343 | 2418 | 3.539 | 0.28791 (FAILS) |
| [320000, 400000] | 487 | 10000 | 0.615 | 1629 | 4.073 | 0.27277 | 0.322 | 2617 | 3.604 | 0.28595 (FAILS) |

(Rows above are transcribed from `outer_p25_table.json` by `memo_table_onestep.md`; the even columns for bands with x_min <
10⁴ and m ≥ 32000 are NOT tight: the pass-1 floor there is a depth-0 box value at a model target, so those CF are conservative,
which is why the even [32000, 40000] row is an outlier; the time-stepped re-certification of §3.5 measures the floor at fixed
resolution first.) **All 52 odd rows and the 45 even rows with m ≤ 32000 or 40000 ≤ m ≤ 100000 give Λ_χ ≤ 0.27462**;
the maximum over them is the band [6, 8] (CF 3.293, k = 4.0038). Total: 57 195 boxes, 924 s (plus two aborted earlier runs).

### 3.2a The theorem

> **Theorem Z3-B (composed; conditional on a barrier certificate).** Let χ be a real primitive Dirichlet character of
> conductor 3 ≤ m ≤ 4·10⁵ and parity a, L = log(m/π), and let h_m be Platt's height (Thm 7.1). Let X ≥ 480 with
> X + 1 ≤ 2h_m, let p ≥ √5, 0 < y_b < 1, and let t_min = b = 10⁻⁴ (or any 0 < t_min ≤ y_b²/2, b = y_b²).
> Suppose:
> - **(B) [barrier]** H_t(x + iy) ≠ 0 for X ≤ x ≤ X + 1, y_b ≤ y ≤ 1, 0 ≤ t ≤ T;
> - **(F) [outer floor]** S_χ(x, p, t) ≥ C for all |x| ≥ X + 1 and t ∈ [t_min, T];
> - **(K)** k := 4C/p − 8/(p² − 1) > 0 and T ≥ T_land := t_min + k⁻¹log((2 + k(1 − 2t_min))/(2 + ky_b²)).
>
> Then every zero of H_t is real for t ≥ T_land + y_b²/2, i.e. **Λ_χ ≤ T_land + y_b²/2.**
>
> (F) is supplied, for |x| ≥ x_min(band) ≤ X, by the §3.2 cover (one step) or the §3.5 cover (four time slabs, H-B Thm 9 as in
> §4.1): with p = 5/2 and the band's CF, every band of both parities gives **Λ_χ ≤ 0.27462** (the maximum over the 103 one-step
> rows that pass is the band [6, 8]; the seven even bands re-certified in §3.5 are ≤ 0.26919), i.e. below 9/32 by ≥ 0.0066,
> for every (B)-certified character with 3 ≤ m ≤ 4·10⁵, uniformly in m. With X ≥ x_min(band) + 1 ≤ 2h_m and T = 0.28 ≥ T_land.

**Proof (PROVED; it is Planat's Prop 3.3 + H-B's Thm 9 (one step) transposed, with FGMPS's Prop 3.2, Lemma 3.1, Thm 2.6, Thm 2.7
as the dynamics inputs).**

*Step 0 (Platt).* By Platt Thm 7.1, every zero of H_0 = ξ_L((1 + iz)/2) with |x| ≤ 2h_m is real (a zero x + iy of H_0 is a zero
s = (1 − y)/2 + ix/2 of ξ_L with |Im s| = |x|/2 ≤ h_m, hence Re s = 1/2, hence y = 0). By FGMPS Lemma 3.1 (Platt Thms 7.1, 7.2),
H_t(iy) > 0 for all t ≥ 0, y ∈ ℝ: no zero on iℝ, in particular r₀(t) = 0 in Prop 3.2. By FGMPS Thm 2.6 (t₀ = 0, y₀ = 1, the trivial
strip), every zero of H_t has |y| ≤ √(1 − 2t) for 0 ≤ t ≤ 1/2. By Thm 2.7, for t > 0 the non-real zeros are finitely many.

*Step 1 (inner envelope: no zero in Ω = {|x| ≤ X, y ≥ y_b} for 0 ≤ t ≤ T).* Zeros of H_t move continuously in t, counted with
multiplicity (H_t is entire in z and real-analytic in t; Hurwitz). Let t₁ = inf{t ∈ [0, T] : H_t has a zero in Ω}; suppose
t₁ ≤ T. At t = 0 there is no zero in Ω (Step 0 and X ≤ 2h_m), so by continuity t₁ > 0 and at t₁ some zero z₁ = x₁ + iy₁ lies
on ∂Ω, with no zero in the interior of Ω at t₁ (a zero in the interior at t₁ would be in Ω slightly before t₁). The pieces of
∂Ω: (i) |x₁| = X, y₁ ≥ y_b: excluded by (B) and the symmetry x → −x (FGMPS Lemma 2.5); (ii) y₁ = 1: excluded by the strip
y ≤ √(1 − 2t₁) < 1; (iii) y₁ = y_b, |x₁| < X. In case (iii), x₁ ≠ 0 by Step 0. If z₁ is a multiple zero of order q ≥ 2, Prop
3.2(ii) gives for t < t₁ close to t₁ simple zeros at z₁ + i√(2(t₁ − t))λ_j + O(t₁ − t), and λ_q > 0 puts one of them at height
y_b + c√(t₁ − t) with |x| < X for t close to t₁: a zero in Ω before t₁, contradiction. So z₁ is simple, and Prop 3.2(i) gives a
smooth branch z(t) with z(t₁) = z₁; for t < t₁ close to t₁ it is not in Ω and has |x(t)| < X, hence y(t) < y_b, hence
ẏ(t₁) ≥ 0. But by Prop 3.2(i), −ẏ(t₁)/2 = Σ′_k (y_b − y_k)/((x₁ − x_k)² + (y_b − y_k)²) (r₀ = 0), where: the conjugate
x₁ − iy_b contributes 1/(2y_b) > 0; the mirror −x₁ − iy_b contributes 2y_b/(4x₁² + 4y_b²) > 0; a real zero contributes
y_b/(d² + y_b²) > 0; a pair a ± ib with b ≤ y_b contributes (y_b − b)/(d² + (y_b − b)²) + (y_b + b)/(d² + (y_b + b)²) ≥ 0;
and a pair a ± ib with b > y_b has, at t₁, |a| > X (no zero in the interior of Ω or on |x| = X with y ≥ y_b) and, by (B),
|a| ≥ X + 1, so d = |x₁ − a| > 1, and its contribution is (Planat (26), re-derived: the pair's two terms sum to
2y_b(d² + y_b² − b²)/((d² + (y_b − b)²)(d² + (y_b + b)²))) ≥ 0 because b ≤ 1 ≤ d². Hence −ẏ(t₁)/2 ≥ 1/(2y_b) > 0,
contradicting ẏ(t₁) ≥ 0. So no such t₁ exists: **for 0 ≤ t ≤ T every zero with |x| ≤ X has |y| < y_b.** (Zeros in
X < |x| < X + 1 with y ≥ y_b are excluded by (B) directly.)

*Step 2 (outer contraction).* Let M(t) = max{Im ρ : H_t(ρ) = 0} (attained for t > 0: finitely many non-real zeros). Put
q₁ = 1 − 2t_min ≥ M(t_min)² (Step 0) and, for ε > 0, Q_ε the solution of Q′ = −2 − kQ + ε, Q_ε(t_min) = q₁ + ε, run while
Q_ε ≥ y_b². Claim: M(t)² ≤ Q_ε(t) on [t_min, T_ε], where T_ε is the time Q_ε reaches y_b² (≤ T_land ≤ T for small ε, by
continuity in ε). At t_min it holds strictly. Let t₂ be the first contact time M(t₂)² = Q_ε(t₂) ≥ y_b²; the highest zero
z₂ = x₂ + iy₂ at t₂ has y₂ ≥ y_b, so by Step 1 and (B), |x₂| ≥ X + 1, and (F) gives S_χ(x₂, p, t₂) ≥ C. If z₂ is multiple,
Prop 3.2(ii) gives at earlier times a zero higher by c√(t₂ − t) while Q_ε changes by O(t₂ − t): contact before t₂,
contradiction (H-B p.10). If z₂ is simple it has global maximal height, so Planat Thm 2.1 and Prop 2.3 apply with η = p ≥
√5 ≥ √5·y₂: (y²)′ ≤ −2 − 4y²(S(x₂, p, t₂)/p − 2/(p² − y₂²)) ≤ −2 − q(4C/p − 8/(p² − 1)) = −2 − kq at q = q(t₂) = Q_ε(t₂),
using q ≤ 1. Then q′ ≤ −2 − kq < Q_ε′, so q < Q_ε just before t₂ and q > Q_ε is impossible just after... more precisely the
branch satisfies q(t) − Q_ε(t) > 0 for some t > t₂ arbitrarily close (first-contact from below) while its derivative at t₂ is
< 0: contradiction. (This is H-B's argument verbatim, pp.9–10 and 12–13; compact attainment is Thm 2.7 here, in place of his
Lemma 2 / Polymath Thm 1.5(i).) Letting ε ↓ 0, M(T_land)² ≤ y_b².

*Step 3.* FGMPS Thm 2.6 with (t₀, y₀) = (T_land, y_b): Λ_χ ≤ T_land + y_b²/2. ∎

**Remarks.** (i) The floor is used only at |x| ≥ X + 1 and only for the global highest zero; the x-uniform G1 floor is not
needed at all. (ii) (F) may be time-stepped (H-B Thm 9, several steps; its proof is per step, so p may even change per step:
see §4): the §3.1 pilot shows the outer floor rising from 3.41 (t ≤ 0.02) to 3.65 (t ≈ 0.26) at v₀ = 10⁷, which the
one-step statement does not use. (iii) y_b: the landing is nearly indifferent (§3.3: 0.27701 / 0.27705 / 0.27775 for
y_b² = 10⁻⁴ / 0.01 / 0.04 at k = 3.916), so y_b ≈ 0.2 (Polymath's and H-B's choice, b = 1/25) can be taken to make (B) cheaper.
(iv) For m > 4·10⁵ the same theorem holds with Platt replaced by a per-character verification of GRH to height (X + 1)/2 and
FGMPS Thm 2.7 by Lemma Z′ (Y3 p2z_small, certified for 3 ≤ m ≤ 10⁸) for the attainment; see §5.

### 3.3 Numbers (COMPUTED, `pilot_landing.py` → `pilot_landing.out`; CERTIFIED values in the §3.2 table)

| p | C | k | y_b² = 10⁻⁴ | 0.01 | 0.04 |
|---|---|---|---|---|---|
| 2.5 | 3.40 | 3.916 | 0.27701 | 0.27705 | 0.27775 |
| 2.5 | 3.45 | 3.996 | 0.27482 | 0.27487 | 0.27558 |
| 2.5 | 3.50 | 4.076 | 0.27268 | 0.27273 | 0.27346 |
| 3.0 | 3.80 | 4.067 | 0.27293 | 0.27298 | 0.27371 |

Stepped outer floor (pilot values at v₀ = 10⁷, p = 5/2, four slabs, q-dependent 8/(p² − q)): 0.27346. So the composed
bound sits at **0.273–0.275 for every m ≤ 4·10⁵**, against FGMPS's 0.2978 uniform and their best per-character 0.26–0.286; it
is below 9/32 by 0.007 for all 242 characters with m ≤ 400, including the 106 whose FGMPS reference pair is above 9/32 and
the 93 the D = 3/4 search leaves at the strip bound.

### 3.5 The even bands with x_min < 10⁴, time-stepped (CERTIFIED (Arb); `z3_outer_stepped.py` → `ostep_p25_m*_a0_s{1..4}.DONE`,
bounds `ostep_p25_m*_a0_bound.json`)

For the seven even bands whose one-step row fails (§3.2), four contiguous t-slabs [10⁻⁴, 0.08], [0.08, 0.16], [0.16, 0.22],
[0.22, 0.30], each a full z3_outer_sweep (G1 on [x_min, 10⁴] with bisection + LX at v₀ = 2500) at p = 5/2, 0 failures; the
landing by `z3_stepped_bound.py` (H-B Thm 9, q-dependent kernel term, §4.1) at the band's m_lo. The first band's floors were
MEASURED first (measurement mode of z3_outer_sweep: every G1 box bisected to x-width 5 %, τ-ratio 1.02, R-width 0.05, minimum
recorded; 1.288 at t ≤ 0.08 against the one-step row's 0.896, which was a depth-0 artefact) and certified at ⌊10³·min⌋/10³ −
10⁻³; the other six used the model floor ¼log(x_min/4) − 0.5 + (0, 0.04, 0.10, 0.18)_slab − 0.02 directly as the target
(the model matches the measured band to 0.01), with some slabs inherited from an earlier pass-1 run (3-decimal CF): every
ledger is a 0-failure sweep at its own CF, so each is a certificate whatever its target came from.

| band (even) | x_min | CF₁ | CF₂ | CF₃ | CF₄ | boxes | Λ ≤ | margin |
|---|---|---|---|---|---|---|---|---|
| [32000, 40000] | 4899 | 1.288 | 1.359 | 1.465 | 1.537 | 2515 | **0.26435** | 0.0169 |
| [100000, 130000] | 1438 | 0.9512 | 0.9912 | 1.0512 | 1.1312 | 2338 | 0.26738 | 0.0139 |
| [130000, 160000] | 1149 | 0.846 | 0.896 | 1.003 | 0.623 | 2289 | 0.26919 | 0.0121 |
| [160000, 200000] | 899 | 0.789 | 0.8737 | 0.9337 | 1.0137 | 2515 | 0.26820 | 0.0130 |
| [200000, 250000] | 699 | 0.7708 | 0.8108 | 0.8708 | 0.9508 | 2573 | 0.26766 | 0.0136 |
| [250000, 320000] | 534 | 0.7035 | 0.7435 | 0.8035 | 0.8835 | ≈2700 | 0.26812 | 0.0131 |
| [320000, 400000] | 487 | 0.6668 | 0.7068 | 0.7668 | 0.8468 | ≈2700 | 0.26658 | 0.0147 |

(CF₄ of [130000, 160000] is an inherited conservative slab; its landing still occurs in slab 3.) The stepped values are
0.007–0.010 better than the one-step rows because the floor rises with t and the kernel term uses q_i. **With §3.2 and this
table, every band 3 ≤ m ≤ 4·10⁵ and both parities is certified: the maximum of the certified bounds over all bands is 0.27462
(the one-step band [6, 8]).**

### 3.4 U1's structural limit (COMPUTED; `pilot_landing.out` §(3))

With the exact t = 0 floor F(m, p, a) = ¼L + ¼ψ((σ′+a)/2) + ½ζ′/ζ(σ′) (P5 A.3, PROVED) and p re-optimised at every q
(k(q) = max_p [4F/p − 8/(p² − q)], p² ≥ 5q): m = 3: one-step k(1) = 0.0609, T = 0.49249; q-adapted ∫dq/(2 + k(q)q) = 0.49259
(+b/2: 0.49264). m = 5 (even): 0.49004 / 0.49013. The certified U1 values 0.4932941 / 0.4908346 are within 8·10⁻⁴ and 7·10⁻⁴
of these. The t-dependence of the floor at p = 20 is flat (Y3 s_direct: 0.4147–0.4152 over t ∈ [10⁻⁴, 0.49]). **So no
floor-only variant lowers U1 by more than 10⁻³; lowering it needs zero location, i.e. (B).** Under (B), Theorem Z3-B gives
0.275 at m = 3.

---

## 4. The uniform (character-blind) wall: a stepped certificate (K3), and the exact location of the slack

**4.1 Per-step p is allowed (PROVED, trivial).** H-B's Theorem 9 fixes one p for all steps, but its proof is an induction whose
step i uses only M(t_i) ≤ q_i, the floor on [t_i, t_{i+1}] at the probe height used there, and p² ≥ 5q_i. So a different p_i per
step is admissible; the gate e^{k_i d_i}(2 + k_i q_{i+1}) ≥ 2 + k_i q_i is unchanged. Likewise the q-dependent term: at step i
the kernel inequality holds with 8q/(p_i² − q) ≤ 8q/(p_i² − q_i) because q ≤ q_i there (strip theorem from t_i). Y3's one-step
certificate used 8/(p² − 1) throughout; stepping replaces it by 8/(p² − q_i), which alone is worth +0.24 in k at p = 5/2 by the
end.

**4.2 Measurement (COMPUTED lower bounds on a fixed grid; `z3_slab_measure.py` → `slab_p24_a1_m5e6.json`, odd, p = 2.4,
band [5·10⁶, 10⁸], 136 τ-slabs of ratio 1.03, x-boxes of width 0.25 for 0 ≤ x ≤ 16 and LX at v₀ = 2500; 22 945 box
evaluations, 289 s).** The binding region is always x ∈ [0, 0.25] at the band's lower L. The certified corner floor is −0.571
at t = 10⁻⁴ (the exact F − L/4 at p = 2.4 is ¼ψ(1.35) + ½ζ′/ζ(1.7) ≈ −0.57: the certifier is tight at t ≈ 0), then it FALLS to
−0.623 by t ≈ 0.05 and only passes −0.57 again at t ≈ 0.12, reaching −0.245 at t = 0.29. The truth (P5 A.4: inf_x S
non-decreasing in t; the tilt centre R = σ′ + tL/4 moves right, so ½ζ′/ζ(R) shrinks) rises from −0.57 to about −0.05 at
t = 0.3. **So the slack of the G1 certifier at the corner is 0 at t = 0, ≈ 0.1 at t = 0.05, ≈ 0.2 for t ∈ [0.1, 0.3].** This
is where the remaining decades are: P5 A.9.4 already names two untested improvements of floor_box in the corner (version 2,
second order; frontier ordering).

**4.3 Design (COMPUTED; `z3_stepped_design.py`).** With the measured per-slab floors as C_i, q-dependent 8/(p² − q_i) and
p = 2.4 fixed: at m_lo = 5·10⁶ the one-step landing is 0.2976, the stepped one 0.2898; the 9/32 threshold moves from
L = 15.56 (10^{7.255}; Y3's certified one-step at p = 5/2 is 10^{7.2}) to **L = 14.98 (10^{7.003})** with the 136 fine slabs,
or 10^{7.07} with 6 merged slabs. Without the q-dependence: 10^{7.147}. With 0.02 extra slack: 10^{7.04} / 10^{7.11}. The
model of §3.3's pilot (floor rising with t immediately) predicted 10^{6.6}; the measured certifier floor does not rise until
t ≈ 0.12, which is why the real gain is 0.15–0.2 decades, not 0.5. (See §4.4 for what was certified.)

**4.4 Certified stepped bands (CERTIFIED (Arb); `run_stepped_a1_v2.sh`, `run_stepped_a0_v2.sh` → `st26v2_a{1,0}_s{1..6}.DONE`;
the landing in Arb by `z3_stepped_bound.py` → `stepped_bound_a1_m9500000.json` 30ab0bf0, `stepped_bound_a0_m21000000.json`
d2e85994).** p = 2.6 for both parities (the p = 2.6 measurement beat p = 2.4 by 0.1 decades: odd thresholds 10^{7.00} vs
10^{6.90} with fine slabs). Six contiguous t-slabs, each a full y3_sweep (G1 0 ≤ x ≤ 10⁴ with bisection, plus LX at v₀ = 2500),
every ledger complete with 0 failures; the certified t-ranges are [2τ₀², 2τ₁²] and overlap at the seams (R-split: asserted
in z3_stepped_bound). A first iteration (CF_i = measured floor − 0.003; `st26_a1_s*`, `st26_a0_s*`) gave odd m ≥ 10⁷:
0.2803957 and even m ≥ 2.2·10⁷: 0.2804552; the second iteration re-swept with CF_i = (first iteration's certified worst) − 0.004
on wider bands. The certificate of record:

| parity | band swept | slab | t ∈ | CF_i | certified worst (G1 / LX) | boxes | k_i (at the slab's q_i) |
|---|---|---|---|---|---|---|---|
| odd | [8.5·10⁶, 10⁸] | 1 | [10⁻⁴, 0.03] | −0.4812 | −0.4812 / 1.392 | 2376 + 145 | 3.610 (q = 0.9998) |
| | | 2 | [0.03, 0.08] | −0.4768 | −0.4766 / 1.429 | 464 + 25 | 3.654 (0.841) |
| | | 3 | [0.08, 0.14] | −0.4296 | −0.4293 / 1.519 | 314 + 15 | 3.778 (0.609) |
| | | 4 | [0.14, 0.20] | −0.3536 | −0.3508 / 1.606 | 231 + 10 | 3.942 (0.378) |
| | | 5 | [0.20, 0.25] | −0.2753 | −0.2728 / 1.667 | 147 + 6 | 4.098 (0.192) |
| | | 6 | [0.25, 0.30] | −0.2162 | −0.2147 / 1.702 | 130 + 5 | 4.212 (0.066) |
| even | [1.8·10⁷, 10⁸] | 1 | [10⁻⁴, 0.03] | −0.6719 | −0.6719 / 1.393 | 2449 + 145 | 3.622 |
| | | 2 | [0.03, 0.08] | −0.6693 | −0.6691 / 1.433 | 590 + 25 | 3.663 |
| | | 3 | [0.08, 0.14] | −0.6279 | −0.6194 / 1.526 | 579 + 15 | 3.778 |
| | | 4 | [0.14, 0.20] | −0.5514 | −0.5428 / 1.614 | 498 + 10 | 3.943 |
| | | 5 | [0.20, 0.25] | −0.5079 | −0.4989 / 1.675 | 370 + 6 | 4.045 |
| | | 6 | [0.25, 0.30] | −0.4059 | −0.4052 / 1.709 | 383 + 5 | 4.225 |

(k_i listed for the stated m_lo; each ledger certifies its floor for every m in the SWEPT band [m_lo(band), 10⁸] — the sweeps
cover L ∈ [log(m_lo/π)↓, log(10⁸/π)↑] and nothing beyond 10⁸ — and the landing is evaluated in Arb at the m_lo of the
statement, with L = log(m_lo/π) as a ball and the ledgers' exact CF floats; it is monotone in L, so the value at m_lo bounds the
whole range [m_lo, 10⁸]. Conductors m ≥ 10⁸ are covered by C2 (published v2, ≤ 0.2764282), not by these ledgers.)

> **Theorem Z3-U (unconditional; Arb class; AI-written; bb REVIEW_Z3 e9cdbb52 CONFIRMS, with fix R1 applied here).** For every
> real primitive χ: **odd χ with 9 500 000 ≤ m ≤ 10⁸: Λ_χ ≤ 0.2807684 < 9/32** by the stepped ledgers (margin 4.8·10⁻⁴; the same
> ledgers give < 9/32 from m ≥ 9 300 000 with margin 2.5·10⁻⁴ and fail at 9 000 000); **even χ with 21 000 000 ≤ m ≤ 10⁸:
> Λ_χ ≤ 0.2807632 < 9/32** by the stepped ledgers (margin 4.9·10⁻⁴; from 20 300 000 with margin 1.2·10⁻⁴; fails at 20 000 000);
> **and m ≥ 10⁸ (either parity): Λ_χ ≤ 0.2764282 < 9/32 by C2.** Hence Λ_χ < 9/32 for odd m ≥ 9 500 000 and even
> m ≥ 21 000 000. The stepped landing is in the last slab (t ∈ [0.25, 0.30]) in both cases: T = 0.28072 / 0.28071, plus
> b/2 = 5·10⁻⁵.

Against the published Remark U2 (odd 15 848 932, even 36 307 806; one step at p = 5/2): the thresholds move by 0.22 and 0.24
decades, to 10^{6.98} and 10^{7.32}. Against the exact-floor one-step limit (10^{7.03} / 10^{7.34}, Y3 §2): the stepped route
is now slightly BELOW the one-step wall for both parities, with the certifier's corner slack (§4.2) still in it. This changes
the published record's Remark U2 and is reported to the lead, not published (§0). Compute: 12 + 12 slab sweeps, 4.4 CPU-min.
Checks: p² = 6.76 ≥ 5q_i and k_i > 0 asserted per slab; CF_i are the floats the sweeps compared against; L_lo of each ledger
≤ the statement's L (asserted); t-seams overlap (asserted); m-edges rounded outward in y3_sweep.

---

## 5. Every conductor: the exact shape of what is missing (located; next attempts named and costed)

Put together, after this session the unconditional picture for Λ_χ < 9/32 is:

| conductor range | status | what closes it |
|---|---|---|
| m ≥ 10⁸ | C2 (published v2) | — |
| 1.585·10⁷ ≤ m (odd), 3.631·10⁷ ≤ m (even) | U2 (published v2); §4 lowers these a little (reported to the lead, §0) | — |
| 3 ≤ m ≤ 4·10⁵ | **Theorem Z3-B gives ≤ 0.27462 for every character whose barrier (B) is verified; the outer floor (F) is CERTIFIED here for all of them at once (§3.2 one-step, §3.5 stepped for seven even bands)** | per-character barrier (B): [X, X+1] × [y_b, 1] × [0, 0.28] with X ∈ [2h_m − Δ_m, 2h_m − 1], y_b ≈ 0.2; the FGMPS region-(a) verifier does exactly this kind of check (their meshes: 248 × 1321 cells, M = 3989 terms, 256-bit Arb, per character) |
| 4·10⁵ < m < the wall | Theorem Z3-B's proof goes through with (i) a per-character GRH verification to height (X+1)/2, X ≈ 9.2·10⁷/m (≤ 230 here), and (ii) Lemma Z′ (Y3 p2z_small, 3 ≤ m ≤ 10⁸) in place of Thm 2.7 for attainment | (i) is ~300 zeros per character; (B) at x ≈ 10²–10⁴ needs an H_t evaluator for a specific χ in the critical strip (the theta-integral form has √(m/π)·few terms and x/2π oscillations: cheap per point, but new code, with rigorous quadrature) |

**Counts (COMPUTED, `fund_count`):** real primitive characters with m ≤ 400: 242 (120 even, 122 odd); m ≤ 4·10⁵: ≈ 2.43·10⁵;
below the present wall: ≈ 4.8·10⁶ odd (m < 1.585·10⁷) + 1.1·10⁷ even (m < 3.63·10⁷) ≈ 1.6·10⁷ characters.

**5.1 The barrier project, costed by FGMPS's own numbers (extrapolated, NOT measured).** Their region-(a) check for χ₋₁₁ used
248 time nodes × 1321 spatial cells with M = 3989-term sums and t-independent Taylor tables (E = 50); the box
[X, X+1] × [0.2, 1] × [0, 0.28] is about 1.5× wider, 1.7× taller and as long as theirs, so ≈ 2.5× one FGMPS region (a), and
needs NO region (b)/(c) (Theorem Z3-B replaces them by the floor). They ran 242 characters. **Request to make (the user's
call): ask the FGMPS authors to run region (a) on the Polymath-shaped box for their 242 characters; with the §3.2 floor every
one of them drops to ≤ 0.2747 < 9/32, including the 106 above 9/32 and the 93 at the strip bound.** For 400 < m ≤ 4·10⁵
(2.4·10⁵ characters, M = √(mX/4π) ≈ 2500–4000 terms each) the same code at ~0.1–1 CPU-h per character is 10⁴–10⁵ CPU-h: a
cluster project. Re-implementing their Thm 4.3 (pp.19–48) is a multi-session job; the alternative evaluator for m > 2·10⁴
(X < 10⁴) is the theta integral (FGMPS (1.2)–(1.3)) by rigorous quadrature, which P5/Y3's codes do not contain.

**5.2 The derivative kernel (H-B Thm 12) on top of Theorem Z3-B (COMPUTED potential; `pilot_derivkernel.py`).** With an
upper bound G on ∂_pS at x ≥ X (for the Euler-product part, ¼(L′/L)′(s′) is bounded by ¼ψ₂(σ′), ψ₂ = Σ Λ(n)log n·n^{−σ′}:
G ≈ 0.46 at p = 5/2, 0.27 at p = 3, 0.18 at p = 3.5) and (λ, μ) with H-B's Φ(D, r) ≥ 0 checked on a grid for A² = 1:
at p = 5/2 nothing (λ = 1, μ = 0 is optimal: G is too large near the ζ′/ζ pole); at p = 3: k 4.00 → 4.73, Λ ≤ 0.2565; at
p = 3.05: 4.02 → 4.81, 0.2549; at p = 3.5: 3.80 → 5.12, **0.2481**. So the derivative kernel is worth ≈ 0.02–0.027 on top of
Theorem Z3-B, which would put every m ≤ 4·10⁵ below FGMPS's best individual value (0.26 for χ₋₄). It needs (a) a certifier
for ∂_pS = −Re (H′_t/H_t)′ at x ≥ X (the LX machinery bounds Re(D′/D); ∂_p needs D″, a moderate extension of big2), (b)
Bernstein certificates of Φ ≥ 0 for A² = 1 and B = p² (H-B's are for A² ≤ 9/16, B = (61/20)²; Telperion `prove` or exact
rationals). One session.

**5.3 The uniform wall below 10⁷: what it needs.** §4.2 locates the slack in floor_box at the corner for t > 0 (0.1–0.2). The
next attempt is P5's A.9.4 "version 2 in the corner" and, better, a corner-specific floor: at x ≤ 0.25 the (R, τ, x) box is
tiny and the Gaussian-tilt average can be evaluated as an interval integral directly rather than through the generic bulk/tail
majorants. If the slack were 0.03 everywhere the stepped wall would be 10^{6.6} / 10^{6.86} (§3.3 pilot (2)), i.e. about
3.4·10⁶ characters would remain for the per-character route, against 1.6·10⁷ today.

---

## 6. Obstruction | workaround | outcome | next

| Obstruction | Workaround | Outcome | Next |
|---|---|---|---|
| O-Z1: the x-uniform floor is tiny at small m because inf_x S sits at x ≈ 0 where H_t has no zeros (§2.1) | use the floor only at the highest zero's location, which a barrier keeps at \|x\| ≥ X (H-B Lemma 2 / Planat Prop 3.3 architecture) | **Theorem Z3-B (PROVED) + the outer floor CERTIFIED for all 3 ≤ m ≤ 4·10⁵: Λ_χ ≤ 0.2747 per barrier-certified character** | the barrier certificates (§5.1) |
| O-Z2: FGMPS's published certificates are moving barriers with the bottom edge tied to their (t₀, y₀); composing with the floor gains nothing (§2.3, PROVED + numerics) | a Polymath-shaped (unit-width, constant-bottom) barrier | identified exactly; it is what Theorem Z3-B's (B) asks for | ask FGMPS (their code is private) or build the evaluator |
| O-Z3: the Euler-product slack ½Z(σ′) ≈ 0.5 at p = 5/2 and the −8/(p² − 1) term keep k ≈ 4.0 (margin 0.0066 below 9/32) | (a) time-stepped outer floor (3.41 → 3.65); (b) the derivative kernel at p ≈ 3–3.5 | (a) 0.2735 (COMPUTED); (b) 0.248–0.257 (COMPUTED potential) | (b): ∂_pS certifier + Bernstein Φ ≥ 0 (§5.2) |
| O-Z4 (= Y3 K3): the uniform wall 10^{7.03}/10^{7.34} | per-step p and q-dependent 8/(p² − q_i) (PROVED admissible), with measured per-slab floors | threshold 10^{7.255} → 10^{7.00} (COMPUTED design at p = 2.4, odd); certified bands in §4.4 | the corner slack of floor_box for t > 0 (§5.3) |
| O-Z5 (= Y3 K2 / U1): U1 = 0.4933 at m = 3 | q-adapted p; t-dependence | within 10⁻³ of the floor-only limit 0.4926 (COMPUTED) | only (B) moves it: 0.275 under Theorem Z3-B |
| O-Z6: FGMPS Thm 2.7 (finiteness, needed for attainment) is stated for m ≤ 4·10⁵ | Lemma Z′ (Y3 p2z_small, 3 ≤ m ≤ 10⁸) gives compactness for every m ≤ 10⁸ | Theorem Z3-B extends to m ≤ 10⁸ given (B) and a GRH check to height (X+1)/2 | per-character small-height verification (§5) |
| O-Z7: no evaluator of H_t(x + iy) for a specific χ in the strip (needed for (B) at any m) | theta-integral quadrature for X ≤ 10⁴ (m ≥ 2·10⁴); FGMPS Thm 4.3 for larger X | NOT BUILT (out of this session's envelope) | a session; pilot on χ₋₃ at X = 480 and on a conductor ~10⁶ at X ≈ 100 |

**Reassortment (WAVE5 §1):** Y3's K2/K3 blockers × Y2's "far-field control" idea (bb N-1: a compactly supported change is
visible at any band) appears here in a different guise: the barrier IS far-field control of the zero set, and it is what the
prime-side floor lacks. Also Y4's "sign source" is irrelevant here: the floor has a sign for every zero below height p, the
barrier supplies the location.

**NEW AVENUE (read at source):** Planat 2609.37164 v2 §3–§4 (the two-envelope comparison and the lower barrier, Prop 3.3,
Thm 4.1, Prop 4.2) and Platt 1305.3087 (the exact verification heights and L(1/2, χ) ≠ 0 to 2·10⁶). Neither was used by an
earlier wave (P5/Y3 read only Planat's §2).

---

## 7. NEW ASSETS and NEW BLOCKERS (for the ledger)

**NEW ASSETS**
- A1. Theorem Z3-B (PROVED): barrier (B) × Platt × outer floor ⇒ Λ_χ ≤ T_land + y_b²/2; Z3/memo.md §3.2.
- A2. The outer floor cover, CERTIFIED (Arb): S_χ(x, 5/2, t) − L/4 ≥ CF_band for every |x| ≥ x_min(band), t ∈ [10⁻⁴, 0.28],
  all 52 bands 3 ≤ m ≤ 4·10⁵, both parities (one step: Z3/scripts/outer_p25_table.json, z3_outer_sweep.py:1,
  z3_outer_bands.py:1; four time slabs for seven even bands: z3_outer_stepped.py:1, ostep_p25_*_bound.json). Gives
  Λ_χ ≤ 0.27462 per (B)-certified character (memo §3.2, §3.5).
- A2′. Theorem Z3-U (CERTIFIED (Arb)): unconditional Λ_χ < 9/32 for odd 9.5·10⁶ ≤ m ≤ 10⁸ and even 2.1·10⁷ ≤ m ≤ 10⁸ by the
  stepped ledgers, and for m ≥ 10⁸ by C2 (memo §4.4;
  st26v2_a{1,0}_s{1..6}.DONE; stepped_bound_a1_m9500000.json, stepped_bound_a0_m21000000.json). Changes the published
  Remark U2; for the lead.
- A3. Lemma (PROVED, §2.3): FGMPS's region-(a) data cannot improve their λ_pair by any outer contraction; the bound is Y(0)²/2.
- A4. Per-step p and q-dependent kernel term in H-B Thm 9 (PROVED, §4.1); the stepped-landing designer z3_stepped_design.py:1.
- A5. The slab-floor measurement tool z3_slab_measure.py:1 and the corner-slack profile of floor_box in t (§4.2).
- A6. Derivative-kernel potential on top of Z3-B: 0.248–0.257 (COMPUTED, §5.2), with the exact two missing certifiers named.
- A7. The variant z3_outer_sweep.py with a G1 part for x_min < 10⁴ (bands m ≳ 2·10⁴).

**NEW BLOCKERS**
- Z3-B1. The barrier certificate (B) per character: [X, X+1] × [y_b, 1] × [0, 0.28], X ∈ [2h_m − Δ_m, 2h_m − 1]; no in-house
  evaluator of H_t in the strip (Z3/memo.md §5.1, §6 O-Z7). FGMPS's code is private (p.79).
- Z3-B2. floor_box's corner slack for t > 0 (0.1–0.2), which caps the stepped uniform wall near 10^{7.0} (§4.2, §5.3).
- Z3-B3. The two certifiers for the derivative kernel (∂_pS upper bound at x ≥ X; Φ ≥ 0 at A² = 1) (§5.2).

---

## 8. Lean statement layer (statements only; nothing built; for the lead)

Reuses C2's namespace (P5 §A.13.4: H, S, Lc, parity, IsRealChar) and Y3's landing/kY3 (Y3 §8).

```lean
import Mathlib

open Complex

noncomputable section

namespace Z3

/-- Platt's verification height (arXiv 1305.3087 Thm 7.1): the odd-modulus value, valid for both parities of the modulus -/
def hPlatt (m : ℕ) : ℝ := max (10 ^ 8 / (m : ℝ)) (200 + 375 * 10 ^ 5 / (m : ℝ))

/-- the barrier hypothesis (B) of Theorem Z3-B -/
def Barrier {m : ℕ} [NeZero m] (χ : DirichletCharacter ℂ m) (X yb T : ℝ) : Prop :=
  ∀ t x y : ℝ, 0 ≤ t → t ≤ T → X ≤ x → x ≤ X + 1 → yb ≤ y → y ≤ 1 → C2.H χ t ((x : ℂ) + (y : ℂ) * I) ≠ 0

/-- the outer-floor hypothesis (F) -/
def OuterFloor {m : ℕ} [NeZero m] (χ : DirichletCharacter ℂ m) (X p C tmin T : ℝ) : Prop :=
  ∀ t x : ℝ, tmin ≤ t → t ≤ T → X + 1 ≤ |x| → C ≤ C2.S χ x p t

/-- Platt's theorem as a hypothesis: zeros of H_0 with |x| ≤ 2 h_m are real (Thm 7.1), and H_t(iy) > 0 (FGMPS Lemma 3.1) -/
def PlattReal {m : ℕ} [NeZero m] (χ : DirichletCharacter ℂ m) : Prop :=
  (∀ z : ℂ, |z.re| ≤ 2 * hPlatt m → C2.H χ 0 z = 0 → z.im = 0) ∧ (∀ t y : ℝ, 0 ≤ t → 0 < (C2.H χ t ((y : ℂ) * I)).re)

/-- Theorem Z3-B (memo §3.2) -/
theorem Z3B {m : ℕ} [NeZero m] (χ : DirichletCharacter ℂ m) (hprim : χ.IsPrimitive) (hreal : C2.IsRealChar χ)
    (hm : 3 ≤ m ∧ m ≤ 400000) (hP : PlattReal χ) (X p C yb T : ℝ) (hX : 480 ≤ X ∧ X + 1 ≤ 2 * hPlatt m)
    (hp : Real.sqrt 5 ≤ p) (hyb : 0 < yb ∧ yb < 1) (hB : Barrier χ X yb T)
    (hF : OuterFloor χ X p C (1 / 10000) T)
    (hk : 0 < 4 * C / p - 8 / (p ^ 2 - 1))
    (hT : Y3.landing (1 / 10000) (1 - 2 / 10000) (yb ^ 2) (4 * C / p - 8 / (p ^ 2 - 1)) ≤ T) :
    ∀ t : ℝ, Y3.landing (1 / 10000) (1 - 2 / 10000) (yb ^ 2) (4 * C / p - 8 / (p ^ 2 - 1)) + yb ^ 2 / 2 ≤ t →
      ∀ z : ℂ, C2.H χ t z = 0 → z.im = 0 := by
  sorry

/-- the outer floor of record (Arb cover outer_p25_table.json), stated per band; example: the band [3, 4], odd -/
theorem outer_floor_m3_4_odd {m : ℕ} [NeZero m] (χ : DirichletCharacter ℂ m) (hprim : χ.IsPrimitive)
    (hreal : C2.IsRealChar χ) (hm : 3 ≤ m ∧ m ≤ 4) (hodd : C2.parity χ = 1) (t x : ℝ)
    (ht : 1 / 10000 ≤ t ∧ t ≤ 28 / 100) (hx : 49998400 ≤ |x|) :
    C2.Lc m / 4 + 3467 / 1000 ≤ C2.S χ x (5 / 2) t := by
  sorry

/-- pure real analysis: the composed landing is below 9/32 at the certified band constants (worst band [6, 8]: CF = 3.293,
    L_lo = log(6/π) rounded down) -/
theorem Z3B_landing_lt_9_32 :
    Y3.landing (1 / 10000) (1 - 2 / 10000) (1 / 10000)
      (4 * (Real.log (6 / Real.pi) / 4 + 3293 / 1000) / (5 / 2) - 8 / ((5 / 2) ^ 2 - 1)) + 1 / 20000 < 9 / 32 := by
  sorry

end Z3
```

Notes for the build: `Barrier`, `OuterFloor`, `PlattReal` are hypotheses, not axioms; the cited dynamics (FGMPS Prop 3.2, Thm
2.6, Thm 2.7, Lemma 3.1; Planat Thm 2.1, Prop 2.3) enter as in C2/Y3. The per-band floor theorems are Arb certificates (class
T2); `Z3B_landing_lt_9_32` is the natural first Lean target (interval arithmetic on log, exp). R-vac: every binder is over a
certified range (t ∈ [10⁻⁴, 0.28], |x| ≥ 4v₀ of the band, m in the band).

---

## 9. Files (Z3/scripts; md5 prefixes)

| script (md5) | output (md5) | content |
|---|---|---|
| y3_big.py aa232458, y3_big2.py aafeba32, y3_cert.py 5b375c5b, y3_sweep.py 129799ab, y3_bounds.py 628c43bd, p2z_small.py b3753b2f, f0_threshold.py 418fe562 | — | Y3's certifiers, copied unchanged (md5-identical to Y3/scripts) |
| z3_outer_sweep.py 921037db | — | the outer-floor sweep: LX at v₀ = ⌊x_min/4⌋ (x_min ≥ 10⁴) or G1 on [x_min, 10⁴] + LX at 2500; a measurement mode (§3.5) |
| z3_outer_bands.py f4e9b19f | outer_p25_table.json 3d4850ed; 103 band ledgers outer_p25_m{lo}_{hi}_a{a}.DONE/.json (+ _pass1); memo_table_onestep.md 821f0588 | the one-step cover of §3.2 (p = 5/2, t ∈ [10⁻⁴, 0.28], 52 bands × 2 parities, 57 195 boxes, 924 s); run logs outer_p25_bands_run1.log, _run3.log |
| z3_outer_stepped.py 02857ff7 (+ run_ostep_a0.sh 06eca76c, run_ostep_a0_model.sh c8c8cad2) | ostep_p25_m{lo}_{hi}_a0_s{1..4}.DONE and _bound.json: 97f1710f (100000), 7eb3afc2 (130000), f52cf10c (160000), 7204dc36 (200000), 6d280e43 (250000), fddf0be7 (32000), c697f653 (320000) | the time-stepped even bands of §3.5 |
| z3_stepped_bound.py 71b639ae | stepped_bound_a1_m9500000.json 30ab0bf0, stepped_bound_a0_m21000000.json d2e85994 | the Arb stepped landing (Theorem Z3-U, §4.4; also used by z3_outer_stepped) |
| run_stepped_a1.sh 55e1ec7f, run_stepped_a0.sh 7f3d2c10, run_stepped_a1_v2.sh de28eea2, run_stepped_a0_v2.sh 7ef6cd82 (drivers of y3_sweep.py) | st26_a1_s{1..6}.DONE (first iteration, m ≥ 10⁷; s1 2302ee6b), st26_a0_s{1..6}.DONE (m ≥ 2.2·10⁷; s1 1a5734ab); **st26v2_a1_s{1..6}.DONE 835c63d1 27257560 2394e2a1 ed41e80d bf33a10d e3f1abc6 (m ≥ 8.5·10⁶); st26v2_a0_s{1..6}.DONE 3e31d82a 97d75186 a28135e3 9200371a 6a31fe11 b5b48a59 (m ≥ 1.8·10⁷)** | the stepped uniform certificates (§4.4); the v2 ledgers are the record |
| z3_slab_measure.py b472b4f9 | slab_p24_a1_m5e6.json 4a1c9a78, slab_p24_a0_m1e7.json fb993041, slab_p26_a1_m5e6.json 9012b2dd, slab_p26_a0_m1e7.json c565dced (+ .DONE; slab_p24_a1_m5e6_coarse_superseded.json: first grid, large-x boxes too coarse) | per-slab floor measurements (§4.2, COMPUTED) |
| z3_stepped_design.py 25501836 | (console, §4.3) | stepped-landing designer (COMPUTED) |
| pilot_outer.py 2335a8d9 | pilot_outer_p25.out abac12ca | big2 at large v₀ (§3.1) |
| pilot_landing.py cf9369a4 | pilot_landing.out 41c3486d | composed landing, stepped model, U1 limit (§3.3, §3.4, COMPUTED) |
| pilot_derivkernel.py 71178d7a | pilot_derivkernel.out 87c63d85 | derivative-kernel potential (§5.2, COMPUTED; the first run had the sign of ψ₂ wrong and was discarded) |
| superseded/ | 12 even one-step bands with bogus depth-0 floors (k < 0), redone; ostep_pass1_flawed/: the first stepped runs of [32000, 40000] and [100000, 130000] (valid but weak) | records only |

Total compute: 1.35 CPU-h in completed ledgers (322 DONE files) + ≈ 0.25 CPU-h in pilots, measurements and aborted runs.
