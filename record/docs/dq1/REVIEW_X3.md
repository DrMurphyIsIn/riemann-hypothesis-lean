# REVIEW_X3: bb's review of combination-wave X3 (M3, the doubled Euler edge at a Heegner point; M4)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, nothing was built,
and no X3 script was run (I read them and their outputs). The checks below are bb's own scripts, run in the scratch directory and
listed in §9. No team file other than this one was written.

**Object.** dq1/X3/memo.md, md5 **d373fe0346b56a4b4a52e95cc547d63c** (569 lines, read to EOF). Items: the lead's review
request 10, items 1–7, plus the lead's Bessel-K question ("check X3's call: argument order, float inputs, or the build").

**Outputs inspected (md5, all match the memo's §11).**
- x3_dom2_cm.out 90a60132, x3_dom2_gen.out 9e89d616, x3_dom2_gen_partial_dt005.out 78d77512, x3_dominance_a.out 01508bba;
- x3_cert163.out 19aaa390, x3_cert163_bc.out 563db11e, x3_cert_ep5.out 6a484549;
- x3_h1scan.out 5741a99c, x3_family.out 0df9d9af, x3_prove_reduced.out ab1c56c2.

Scripts read: x3_dom2.py e6e71e9a, x3_cert163.py ded6bc0d, x3_cert163_bc.py a4fbdaa8, x3_cert_ep5.py 0b1b7859.

**Cross-file read for item 7.** KT_INDEX.md v.10 (cc836df9) KT17, KT46, KT53, KT60, KT74 and KT75 rows, and
wall2/X1/homogeneous.md (292c46f9) §3.3 and §6. I did not re-read BST 2110.09368 at source; §4 below makes the CT part
independent of it.

---

## 0. Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | CT + NC identity; dominance law T_dom = (0.74–0.99)·2πy | **PASS.** The identity is reproduced by bb's own code to ≤ 4.5e−30 (§1). The §2 table matches the outputs entry by entry. Nits N1 and N2. The scope against WALL-2 X1 §3.3 is missing (N6) |
| 2 | EP5's zero at 1.115·2πy; ℚ(√−19) calibration; fails F6; only ζ-specific input is h = 1 | **PASS.** The certificates match. "Same heights on every band" holds only for σ₀ ≤ 0.9 (N7). "First off-line zero" needs its region (N3) |
| 3 | Telperion on ζ_{ℚ(√−163)}: 0 off-line in the boxes; 38 = 38 | **PASS.** Script logic and outputs check. The certificate is a direct ζ_K certificate and does not use the mechanism (§3) |
| 4 | Stopping points: 163; CT real zero for y > 7.0555; σ_S → 1 | **PASS**, reproduced: 6079 discriminants, the h = 1 list, every σ_S, the band minima and 0.949. **Upgrade U1:** the CT threshold is elementary and exact, y* = 4πe^{−γ}. N5: σ_S ≤ σ_E explains the median |
| 5 | Lemma W; Maass RS window ⊆ [2, 3]; 7 candidates collapse | **Two required fixes.** **R1:** Corollary W1's local factor drops ζ(s)'s (1 − x)⁻¹, so b(p) is λ(p)², not λ(p)² − 1. The conclusion [2, 3] survives. **R2:** Lemma W's "only through a quadratic character" is over-stated. A truncated (quantitative) version holds and keeps X3's conclusion. The candidate table rests on formulas FROM MEMORY and is not checked by me |
| 6 | M4 closed: \|M_θ − M\| ≤ 1 turn vs EP5's unbounded deficit | **PASS.** The one-turn bound is re-derived. Units nit N4 |
| 7 | Heegner-edge KT: distinct from KT75, or fold? | **FOLD, into KT17(c), not KT75.** Do not number (§7) |
| — | Bessel-K: X3's call; "no sharp Arb Bessel-K" | **R3 (required text fix).** The argument order is right. At point inputs flint is sharp at ≥ 128–256 bits; X3 ran at 90. The "5·10¹⁷ at 600 bits" does not reproduce. Flint is useless with a ball order, so a segment certificate fails, but **way around A1** certifies the Rouché inequality with no Bessel function at all (§2) |
| — | Lean §8 (6 statements) and the Telperion emit | **All six TRUE as written.** Two of them formalise R1's slip and should be restated. no_offline_pairs assumes the sign-change step. The emitted theorem is non-vacuous but carries only the trivial core (§8) |

**No RH-facing claim. Nothing left the team.**

---

## 1. Identity and dominance law (PASS; N1, N2, N6)

**Identity (1), independent check** (`bb_x3_identity.py`, own mpmath code, dps 30).
- Λ_K = (√163/2π)^sΓ(s)ζ(s)L(s, χ₋₁₆₃) against CT_y + NC_z (Bessel sum), at s = 2, 0.7 + 10i, 0.55 + 30i and 0.52 + 36i:
  relative error 1.8e−31, 7.3e−31, 2.0e−30, 2.6e−30.
- EP5, via Z_{m²+5n²} = ζ_K + L(χ₋₄)L(χ₅) for K = ℚ(√−5), with w = 2 (an independent formula for EP5), against
  CT + NC at z = i√5: relative error ≤ 4.5e−30 at the same four points.
- At EP5's reported zero 0.9329696975 + 15.66824953i, |𝔈| = 3.0e−19 against |CT| = 1.1e−10. It is a zero to the input's 10 digits ✓.
- |NC|/|CT| at d = 163 is 1.7e−18, 1.9e−12, 0.0066 and 0.17 at those four points. Dominance near the top of the box has a
  margin of about 6× ✓.

The Dirichlet-series reading is exact: ξ₀(2s)y^s = (√d/2π)^sΓ(s)ζ(2s) at y = √d/2 ✓. The inert/split/ramified factors are right ✓.
The window bound is also right:
- a non-principal reduced form has 3a² ≤ d;
- b(n) counts primitive ideals of norm n, so b(a) ≥ 1;
- the principal form represents nothing in [2, (d − 3)/4] ✓.

**§2 table against the outputs.** All 15 rows match x3_dom2_cm.out, x3_dom2_gen.out and the dt = 0.05 partial file, to the
printed digits. That includes the off-line zeros and their ratios to 2πy. The range 0.74–0.99 for T_dom(0.55)/2πy is right
(y = 1.5 at the low end, y = 6 at the high end).
- **N1.** "Rises toward 1 as y grows" is not monotone at small y. ℚ(i) at y = 1 has 0.97, against 0.74–0.84 for y ∈ [1.12, 2.24].
  Say "for y ≥ 1.5", or name the exception.
- **N2.** At d = 163 the flint grid (dt = 0.1) gives T_dom(0.505) = T_dom(0.52) = 37.5. mpmath at dt = 0.05 gives T_dom(0.52) = 36.45
  (x3_dominance_a.out). T_dom(σ₀) is non-decreasing in σ₀, so the true T_dom(0.505) ≤ 36.45. The 37.5 in that column is an
  over-estimate, and T_dom(0.505) was not computed at dt = 0.05. Make the mpmath value primary. WALL-2 X1's stricter
  triangle-inequality certificate fails at 34.372 at σ = 0.51 (homogeneous.md §3.3), consistent with this.
- **L2 is right as stated.** "3–30%" is relative to each band's T_dom:
  - EP5: 15.668/15.2 = 1.03;
  - y = 3: 20.653/T_dom(0.7) = 20.1, giving 1.03;
  - y = 1.5: 12.201/T_dom(0.75) = 9.45, giving 1.29.

  "RH-false" for the three generic points is COMPUTED (Newton), not certified; label it so.
- **N6 (scope).** X3 does not cite WALL-2 X1 §3.3 ("Deuring's mechanism does separate, and is height-limited"). That section already
  has three things:
  - the certificate, its 2πy envelope, and "box(σ) ≈ 2πy − O(log 1/(σ − ½))";
  - the h = 1 cap (t < 34.37 at σ = 0.51);
  - the orbit cap as a GAP; and the withdrawal of "the first off-line zero sits just above 2π·Im z".

  The new parts in X3 are:
  - exact-NC dominance (not the triangle inequality), so the heights are higher;
  - 15 points, including non-CM ones;
  - the d = 163 zero certificate;
  - the EP5/ℚ(√−19) pair;
  - σ_S statistics for the orbit GAP;
  - Lemma W/W1 and M4.

  §9 should say so.

**Item 2 (PASS; N3, N7).**
- The calibration pair is right. Both are certified (§3), and below the dominance heights the fake and the field cannot be told
  apart. That is exactly the F6 failure; X0's (E) entry reads it the same way.
- **N3.** "EP5's first off-line zero" needs its region. The certified boxes cover Re ≥ 0.55 and the search covers Re ≥ 0.53, so
  the claim is "first with Re ≥ 0.55 (certified)". BST's newborn off-critical zeros live in ½ < Re < 0.53 (:153–155).
- **N7.** "The same dominance heights, to within 1.5 in t on every band" (:170–171) fails at σ₀ = 1.0, where ℚ(√−19) has 41.7 and EP5
  has 30.3. It holds for σ₀ ≤ 0.9 (differences 0.0–1.5), the bands that matter, since EP5's zero is at σ = 0.933. Restrict it.

## 2. Bessel-K: X3's call, and a way around (R3, A1)

**X3's call is correct.**
- In python-flint 0.6.0 (the python3 here: Xcode python, flint 0.6.0), `acb(z).bessel_k(n)` is K_n(z) (docstring).
  x3_dom2.py calls `acb(X).bessel_k(nu)`, so the argument order is right.
- The inputs X = 2πny (a Python float, exact as a double) and ν = s − ½ (an exact acb) are not the problem.

**What actually fails** (`bb_x3_bessel.py`, plus the inline precision tests recorded in §9):
- **(a) Point inputs, too few bits.** At ctx.prec = 90, which is x3_dom2.py's setting, flint returns valid but uninformative balls
  at X ≈ 63, Im ν ≈ 40. For example, K_{1+40i}(20π) = [±1.3e−24] with midpoint 0. From 128–256 bits the balls are sharp for every
  X ∈ {40.1, 63, 80.2, 120.3, 160.4} and Im ν ∈ {10, 20, 37.5, 60}. Exactly 256 bits are needed at X = 120.3, t = 60.
  - At 200 and 600 bits: K_{1+40i}(20π) = 1.30504e−34 + 1.05934e−34i, which agrees with mpmath at dps 50 to 25 digits.
  - The swapped call K_{20π}(1 + 40i) = −1.32355e6 + 1.38746e5i is also sharp from 90 bits on.
  - **The memo's "radius 5·10¹⁷ at 600 bits" does not reproduce in either argument order.** I cannot say which precision the
    INVALID run actually used. Its failure is the one the lead named: `.mid()` of a wide ball. The fixed `_K` (fall back to
    mpmath at dps 25) is sound for COMPUTED use.
- **(b) Ball orders.** With a segment ball in t, flint's K is useless. At d = 163, s = 0.52 + (36 ± r)i:
  - r = 10⁻⁶ gives |NC| ≤ 95;
  - r = 10⁻³ gives |NC| ≤ 10⁵;
  - the true value is 2.3e−25;
  - it is worse at 512 bits (10⁵²);
  - at s = 1.5 + 10i, |NC| ≤ 10³⁹ against |CT| ≥ 1.1e−5.

  So **a segment certificate through flint's Bessel-K fails, for a different reason than the memo gives.**

**R3 (required text fix)** at §2:125–129, §3:214–215, §7:453–455 and §10:538. Replace "flint's Bessel-K ... not sharp at large
argument / cannot certify" with three statements:
- at exact inputs it is sharp from about 128–256 bits, and the ball is always a valid enclosure;
- with a ball order its enclosures are uninformative;
- the 600-bit figure did not reproduce.

**Way around A1 (recommended; the cheapest certificate of the mechanism itself).** At h = 1, identity (1) gives NC_z = Λ_K − CT_y
exactly. So the Rouché boundary inequality |NC| < |CT| on ∂B is the inequality |Λ_K − CT_y| < |CT_y|, and it needs no Bessel
function:
- Λ_K comes from Arb ζ, Hurwitz ζ and Γ series enclosures on segments, the same machinery as the §3 runs (`from_series`);
- CT_y comes from ζ and Γ;
- the step is equivalent to certifying that Λ_K/CT_y maps each boundary segment into the disc D(1, 1).

On B = [0.52, 3/2] × [1/10, 36], with CT's certified count 0 (§3) and the shared pole s = 1 outside B, Rouché then gives ζ_K
zero-free in B **through the dominance inequality**. That turns §3's "the counts agree" into the certificate X3's §7 asks for.
- The margin at the top corner is about 6× (§1).
- EP5 works the same way, with 𝔈 from `arb_fakes`.
- Cross-check pointwise against the Bessel sum at 256 bits. For example, at s = 0.52 + 36i flint at 90–256 bits gives
  |NC|/|CT| = 0.170530 ± 2.5e−7, which matches bb's mpmath value 0.1705.
- It certifies the dominance fact, not the Bessel-decay explanation of it. Say that.
- The cost should be comparable to §3's 4000-segment boxes. It is the lead's call.

## 3. The Telperion certificates (PASS)

- **Script logic.**
  - `zK = ζ·Lser`, with Lser = 163^{−s} Σ χ(a) ζ(s, a/163) = L(s, χ₋₁₆₃) ✓.
  - The pole (1, 0) is declared and lies outside every box ✓.
  - CT's removable point s = ½ and its pole s = 1 are outside its boxes ✓.
  - The sign-change helper uses rational nodes. It requires the imaginary ball to contain 0 (a reality check) and a decided sign,
    and it counts undecided nodes separately: 0 here ✓.
  - x3_cert163.out crashed only after part B's winding count. The crash came from str/int arithmetic in the helper, and the
    certified lines before it are unaffected ✓.
- **Counts.**
  - Part A: 0, 0, 0, 0. Part B: 38 boxes, sign changes (38, 0). CT: 38, 0, 0 and (38, 0). EP5/ℚ(√−19): 0/0, 0/0, 0/0, 1/0, 3/0.
    All as stated ✓.
  - 38 = 5 (ζ: 14.13, 21.02, 25.01, 30.42, 32.94) + 33 (L(χ₋₁₆₃)). The Riemann–von Mangoldt main term for q = 163, T = 36 is
    (T/2π)log(qT/2πe) ≈ 33.4 ✓.
  - The coverage claim is right as worded: 0.505 ≤ σ ≤ 3/2 for 1 ≤ t ≤ 36, and 0.52 ≤ σ for 0.1 ≤ t ≤ 1.
- **Reading.** This is a direct winding and sign-change certificate on ζ_K. It nowhere uses |NC| < |CT|. The memo says so at :213–215
  and :232–234 ✓. A1 is what would certify the mechanism.

## 4. Stopping points (PASS, reproduced; U1, N5)

**Reproduced by bb's own scan** (`bb_x3_scan.py`, reduced forms enumerated directly, not X3's code):
- 6079 fundamental −d with d ≤ 20 000;
- h = 1 exactly {3, 4, 7, 8, 11, 19, 43, 67, 163}; the largest d with h = 2 is 427 and with h = 3 is 907;
- σ_S for all 13 rows of the §4.2 table: 0.00, 0.27, 0.47, 0.51, 0.55, 0.61, 0.96, 1.17, 1.13, 1.21, 1.33, 1.36 (X3: 1.37,
  rounding) and 2.11;
- the six band minima 0.270 (d = 883), 0.409, 0.480, 0.542, 0.591 and 0.665 (d = 17803), with medians 1.40–1.56;
- the least split or ramified prime: (d + 1)/4 at h = 1, and a maximum ratio to √(d/3) of 0.949 for h ≥ 2 ✓.

**U1 (upgrade: S0′ becomes PROVED, with an exact constant).** For CT_y the threshold is elementary.
- At w = 1, ξ₀(w) = 1/(w − 1) + ½(γ − log 4π) + O(w − 1), and ξ₀(w) = ξ₀(1 − w).
- The poles cancel, and **CT_y(½) = √y·log(y·e^γ/4π)**.
- As s → 1⁻, CT_y(s) → −∞ (from ξ₀(2s − 1)).
- So **for every y > y* := 4πe^{−γ} = 7.05550795544818…, CT_y has a real zero in (½, 1)** (IVT).
- bb checked the closed form against CT(½ + 10⁻¹²) to 12 digits at y = 6.38, y*, 7.2 and 10, and found the real zeros 0.5864 (y = 7.2)
  and 0.8134 (y = 10) (`bb_x3_algebra.py`).

This is BST's number to all 16 printed digits, and it explains their Conjecture 1.1 (1/∆*_c = 4πe^{−γ}). For the full
rectangular Epstein function, NC(½) = O(e^{−2πy}) ≈ 10⁻¹⁹ at y ≈ 7. So **S0′ is PROVED for CT, and BST's Remark 4.5 is the
full-function companion**, not the source.

The h = 1 consequence needs no Rouché sketch. Λ_K(½) = CT_y(½) + NC(½) > 0 once CT_y(½) > |NC(½)|, and Λ_K(s) → −∞ as s → 1⁻.
That gives a real zero in (½, 1), which must be L(s, χ₋d)'s since ζ < 0 there. It holds for d ≥ 200 up to the
exponentially small NC correction (Chowla–Selberg; the memo's framing is fine). Replace the "PROVED-sketch" at :262–263.

**N5 (the proxy).** "σ_c tracks 2 log h/log d" is only leading order for the extremal d. There is a rigorous upper bound: each
non-principal reduced form gives a distinct primitive ideal of norm a_A ≥ 2, and b(n) counts primitive ideals of norm n. So
S_σ ≤ ζ_K(σ)/ζ(2σ) − 1, hence **σ_S(d) ≤ σ_E(d)**, where ζ_K(σ_E)/ζ(2σ_E) = 2.
- bb's truncated Euler product (float, p < 2·10⁵, `bb_x3_median.py`) gives σ_E = 1.27–2.12 for the seven typical or large-h
  rows.
- σ_E is close to σ_S when the small norms dominate (d = 10007: 2.119 against 2.11).
- So the median 1.4–1.56 "beyond the Euler edge" is the small-norm Euler mass of ζ_K that the principal CT has to beat. Say so.

The Siegel/Duke asymptotic (σ_S → 1) is a correct heuristic. With Duke, S_σ ≈ (6L(1, χ)/π²)(d/3)^{(1−σ)/2}/(1 − σ), and Siegel
gives L(1, χ) ≫ d^{−ε}. It is labelled FROM MEMORY, as it should be.

## 5. Lemma W and Corollary W1 (R1, R2)

**R1 (required): Corollary W1's local factor omits ζ(s).**
- The memo (:357) writes (1 − x²)/((1 − α²x)(1 − x)(1 − α⁻²x)). That is the factor of L(s, sym²u)/ζ(2s).
- The ζ(s)L(s, sym²u)/ζ(2s) = Σλ(n)²n^{−s} factor is **(1 + x)/((1 − α²x)(1 − x)(1 − α⁻²x))**, which is Lemma W's own form.
- So **b(p) = λ(p)², not λ(p)² − 1** (sympy, `bb_x3_algebra.py`), and b(n) = λ(n)² ≥ 0 throughout.
- The conclusion survives: b(2) = 0 ⇔ λ(2) = 0 ⇔ α² = −1, and then b(4) = λ(4)² = 1 (sympy ✓). So **the window is ⊆ [2, 3]** ✓.
- The memo's "b(p²) = −1" comes from the slipped factor. Fix the formula and the two coefficients.

**R2 (required): Lemma W over-states.**
- Its first claim is TRUE: the local factor equals 1 exactly iff {α_i} = {−1, 0, …}.
- But an empty window [2, X] needs only c_p(k) = 0 for the prime powers p^k ≤ X (b is multiplicative, and that is necessary and
  sufficient). That is P_p(x) := ∏(1 − α_i x) ≡ 1 + x mod x^{K_p+1}, with K_p = ⌊log_p X⌋, i.e. e₁ = −1 and e₂ = … = e_{K_p} = 0.
- Since e_{m_p} ≠ 0 (m_p = deg L_p), **exactness is forced only at primes with p^{m_p} ≤ X**. At larger primes only λ_π(p) = −1
  and a few vanishing e_k are needed. sympy: for GL₂, c₂ = −αβ once c₁ = 0; for GL₃, c₃ = −e₃ once c₁ = c₂ = 0.
- So "exists only when L(s, π) contains a quadratic Dirichlet character inert at every prime ≤ X" is not implied. Local data at
  finitely many primes do not produce a global GL₁ factor.

**Correct form (bb).**
- An empty window [2, X] for ζ(s)L(s, π)/ζ(2s) with deg π = n forces L_p(s, π) = (1 + p^{−s})⁻¹ at every p ≤ X^{1/n}.
- For n ≥ 2 that makes π ramified at every such p, so N_π ≥ ∏_{p ≤ X^{1/n}} p, and **X ≤ (1 + o(1))(log N_π)^n**.
- Compare X ≈ (d + 1)/4 for n = 1 at h = 1.

This keeps X3's verdict in quantitative form: "long window ⇔ GL₁" becomes "a window polylogarithmic in the conductor unless
n = 1". The §7.1 escape clause (window > N^{1/2}·T) stays unsatisfiable, since (log N)^n ≪ N^{1/2}. Restate :350–353 and scope
:389–391 ("one condition" holds for GL₁ data, and up to (log N)^n for degree n).

**The candidate table (:364–372)** rests on formulas FROM MEMORY: the unfolding, the triple product and the Eisenstein product.
I did not check them. The linearity argument for u_j·E is reasoning, not proof. They are labelled.

## 6. M4 (PASS; N4)

- **The one-turn bound.** S4's φ_θ = φ·conj(H₋)/H₋ (S4/memo.md bed7b9c5 :825–828, :832–834) gives arg φ_θ − arg φ = −2 arg H₋, with
  arg H₋ ∈ [−π, 0] (Herglotz). So the difference lies in [0, 2π]: one turn, uniformly in T ✓.
- **Counts.** EP5's off-line counts 1, 2, 4, 4, 2 are the D20p column of S4's table (:869–874) ✓. Deficits 2, 4, 8, 8, 4 add to 26 ✓.
  They count only 0.55 < Re < 0.99, so 26 is a lower bound.
- **N4.** "Fails from the second band on" depends on the unit. If M counts zeros, one turn is 1 and band 1's deficit of 2 already
  exceeds it. State the unit. The closure needs only that the cumulative deficit is unbounded, which holds (≫ T off-line zeros,
  RECORD).
- **Ways around 1 and 2.** These are S4's results, correctly reported. The tangency reading is S4 :835–837 ✓.

## 7. Item 7: fold the Heegner-edge KT into KT17(c); do not number it

KT17 (WALL-2 X1, homogeneous.md §6), clause (c): *"The triangle-inequality cusp-dominance certificate holds only below
2π·(minimum height of the orbit), and its box shrinks as σ → 1/2. For single ζ-carrying points it is capped by class number one
(|D| ≤ 163; t < 34.37 at σ = 0.51); for orbits it is small in all computed cases (the general cap is a GAP)."*

X3's three parts against KT17(c):

| X3 part | Where it already sits | What X3 adds |
|---|---|---|
| (ii) height bounded by about π√d ≤ 40 | KT17(c) verbatim (2π·y with y = √d/2) | exact-NC heights (higher than the triangle certificate) |
| (i) its only ζ-specific step is h = 1 | KT17(c)'s "single ζ-carrying points ... class number one"; and KT75's escape clause failing "on EP5 at ψ-isotypy" | the EP5/ℚ(√−19) calibration pair, certified |
| (iii) families contract to Re s > 1 | KT17(c)'s recorded GAP ("the general cap is a GAP"); the Siegel link is KT53(b)/KT60 territory | evidence (σ_S statistics, the N5 bound, a Siegel/Duke heuristic), **not a proof**. The GAP stays open, now quantified |

KT75 is the positivity-ceiling test: Lax–Phillips reaches Re w ≥ 1. The Heegner edge is the cusp-dominance test, a different
mechanism, so folding into KT75 would mis-file it.

**Recommendation.** No new number. Add an annotation to the KT17 row, citing X3 §2–4 and this review (user-approved
KT_INDEX edits only; the user's call). In the KT75 row, cross-reference that the CM-period escape is height-bounded by KT17(c).
X3's §7.1 escape clause should cite corrected Lemma W (R2), and X3 §7.1 and §9 should cite KT17(c).

## 8. Lean §8 and the Telperion emit

| statement | check |
|---|---|
| dominance_ne_zero | TRUE: a + b = 0 ⇒ ‖b‖ = ‖a‖ |
| inert_factor_one | TRUE: 1 − x² = (1 − x)(1 + x) ≠ 0 |
| reduced_form_bound | TRUE: 4ac ≥ 4a² and b² ≤ a² |
| rs_no_empty_window | TRUE as written (x³ coefficient −α²α⁻² = −1). **It formalises R1's slip**, since it tests ∏ = 1 − x². Restate it with RHS 1 + x (TRUE for the same reason) |
| rs_second_coeff | TRUE as written ((α² + α⁻²)² = 1 ⇒ α⁴ + α⁻⁴ = −1). **It formalises the slipped b(p²).** Restate as (hα : α ≠ 0) (h : α + α⁻¹ = 0) : (α² + 1 + α⁻¹ ^ 2) ^ 2 = 1 (TRUE: α² = −1) |
| no_offline_pairs | TRUE, but trivial. It assumes the on-line count with multiplicity is S. The real step (certified sign changes ≤ on-line zeros of odd multiplicity ≤ the on-line count) is not formalised. Say so, or add it as a hypothesis |

**Telperion emit `x3reducedformbound`** (x3_prove_reduced.out): (a u v : ℝ), all ≥ 0, ⊢ 0 ≤ v + 4au.
- It is **not vacuous**: not the closed `0 ≤ c` shape of the P3 lesson.
- But it carries only the trivial core, over ℝ. The substitution d − 3a² = v + 4au (with c = a + u, a² = b² + v), which is the
  content, is not in it, and `hkey` is a no-op rewrite.
- So the memo's "Telperion `prove` discharged the polynomial step" (:114) should read "the positivity core".

## 9. bb's files (scratch directory .../scratch directory/x3/; md5)

| file | md5 |
|---|---|
| bb_x3_identity.py / .out | eec6ecd7aa27888bb10af48d7e3638ad / 13419619e8d32167b2eb430b7be7ea62 |
| bb_x3_scan.py / .out (final, DMAX 20011, counts at 20000) | 21a5b20c6a2ab5d34a8e1694ce5379dc / 9956ea9edbf7c057931ea3be51d6a735 |
| bb_x3_algebra.py / .out | 7e33ad0d43fe22a7941b6a6a6c209cd4 / 93ac8fc3f310752ac8bfaea6bd41a75b |
| bb_x3_median.py / .out | ad23d5e2156c84f276b230d465e36e37 / 339f8c88d26b32d315f0717044e6e2a5 |
| bb_x3_bessel.py / .out | 395e88d596d0e4b642589a0e6a64f0e5 / 2b24904e117fcc0da10f9cf5288dd2b0 |

The precision table in §2(a) (the minimal sharp precision per (X, t), and the swapped call) came from inline python runs in this
session. They are not saved as files. bb_x3_bessel.out reproduces the ball-order failure and the 90–256-bit point agreement.

**Not checked:**
- BST 2110.09368 at source;
- the §5 candidate formulas;
- x3_family*.py's measured σ_c (outputs read, not re-run);
- the generic points' off-line zeros beyond the outputs;
- S4's §10 derivation beyond the step re-derived in §6.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
