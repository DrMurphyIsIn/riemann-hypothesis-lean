# Combination wave, Phase B / X3: M3, the doubled Euler edge at a Heegner point (memo, rev 2.1, 2026-10-31)

Agent X3, for the lead. Same-session AI work. **Rev 2 applies bb's review REVIEW_X3.md (f9572d44)**: required fixes R1–R3,
upgrade U1, way around A1 (run), item 7 (fold into KT17(c)), and nits N1–N7. The rev-1 text is kept unchanged as
`memo_d373fe03.md`. bb's review is an AI review, not an operator read-back. conjecture1_proved = False, which is a status, not a
prediction. **Nothing here is progress on RH.** No gate has been run on any of it.

Brief: the lead's X3 message, read with dq1/COMBINATION_WAVE.md (1d8aeb85), X0/matrix.md (114581a5: §3 M3/M4, §5 AC4/AC5/AC8,
§6 ranks 4 and 9), S4/memo.md (a077780e, all of §1–9; then bed7b9c5 §10–11) and REPAIR_WAVE.md (80372801). All read to EOF.
For rev 2 I also read wall2/X1/homogeneous.md (292c46f9) §3.3 and §6 (:233–321, :370–385) and the KT17 row of KT_INDEX.md
(cc836df9, :144).

**Labels.** CITED-READ = read at source this session with the alphaXiv tools, page given. CITED-SECOND = read in a team memo
that cites the source (file:line given). RECORD = quoted from a team file with file:line. PROVED = an elementary argument
written here, unaudited. COMPUTED = mpmath or python-flint float, not certified. CERTIFIED = Arb winding / Arb sign / Arb
segment-enclosure certificate (python-flint trust class, not kernel). FROM MEMORY = never load-bearing.

**Rev 2.1** applies bb's delta nits N-a to N-d (REVIEW_X3_DELTA.md, 32773aa8; the delta PASSED). The rev-2 text is kept as
`memo_553d7109.md`.

**What rev 2 changed (short).**
- **A1 (new certificate).** At h = 1, NC = Λ_K − CT exactly, so the Rouché inequality |NC| < |CT| needs no Bessel function. It is
  now CERTIFIED on the boundary of [0.52, 3/2] × [1/10, 35.5] for ℚ(√−163), and on [0.6, 3/2] × [1, 11.9] for EP5. With CT's
  certified count 0, Rouché gives zero-freeness **through the mechanism** (§3.2).
- **U1.** S0′ is PROVED with the exact constant: CT_y(½) = √y·log(y e^γ/4π), so CT has a real zero in (½, 1) for every
  y > 4πe^{−γ} = 7.05550795544818… (§4.2). This is bb's argument; I re-checked it.
- **R1, R2.** Corollary W1's local factor is corrected (b(n) = λ(n)², window still ⊆ [2, 3]). Lemma W is restated in its true,
  quantitative form (§5).
- **R3.** The Bessel-K text is corrected (§2).
- **N2/N7 (dip-resolved).** New `x3_dom_fine.py` recomputes the dominance heights of the seven arithmetic points with no Bessel
  function at dt = 0.005. Several rev-1 grid values were over-estimates. EP5's T_dom(0.55) is 10.605, not 12.2, and ℚ(√−163)'s
  T_dom(0.52) is 35.825, not 36.45. The rev-1 "dominance box [0.52, 3/2] × [1/10, 36]" therefore crossed the dominance boundary
  near its top-left corner. The zero certificates of §3.1 are unaffected, because they never used dominance.
- **Item 7.** The proposed "Heegner-edge KT" is withdrawn as a new KT. It folds into KT17(c) (WALL-2 X1 §6), and §7.1 and §9 now
  cite KT17(c) and WALL-2 X1 §3.3. The user has since approved the KT17 annotation (KT_INDEX v.11.1).

---

## 0. Summary

1. **The dominance law, measured.** At any point z = x + iy the completed Eisenstein value splits as CT_y + NC_z, and wherever
   |NC| < |CT| it cannot vanish (Lemma D, PROVED). The mechanism is Deuring's, and WALL-2 X1 §3.3 already quantified it with
   the weaker triangle-inequality certificate (RECORD, homogeneous.md:233–321). New here: exact-NC dominance at 15 points.
   - For the seven arithmetic points (dip-resolved, dt = 0.005, no Bessel), the box {σ ≥ 0.55, 0.1 < t < T_dom} has
     T_dom/(2πy) = 0.755–0.959.
   - For the eight non-CM points (Bessel grid, dt = 0.1; upper estimates), it is 0.74–0.99. It rises toward 1 for y ≥ 1.5; ℚ(i)
     at y = 1 (0.96) is the exception. (COMPUTED.)
   - The upper envelope is the Bessel turning point t = 2πy.
2. **The prediction, scoped.** EP5's lowest zero with Re s ≥ 0.51 is 0.93297 + 15.66825i (Arb-certified as lowest in WALL-2 X1,
   RECORD :294–295; reproduced in my boxes for Re ≥ 0.55). It is at 1.115·2πy, and 3.7% above the dominance height of its band,
   T_dom(σ ≥ 0.9) = 15.105 (COMPUTED). WALL-2 X1 withdrew "the first off-line zero sits just above 2π·Im z" as a general claim
   (:303), and so do I: the y = 2 generic point's lowest zero found is at 3.4·2πy.
3. **The law is not ζ-specific.** ζ_{ℚ(√−19)} (y = 2.18) and EP5 (y = 2.24) have dominance heights within 1.35 of each other on
   every band σ₀ ≤ 0.9; at σ₀ = 1.0 they differ, 41.67 against 30.23. Below those heights neither has an off-line zero (CERTIFIED);
   just above, EP5 has one and ℚ(√−19) has none. So the mechanism fails F6, and its only ζ-specific input is h = 1.
4. **Telperion, two certificates of different kinds.**
   - (a) Direct (§3.1). ζ(s)L(s, χ_{−163}) has no zero in [0.505, 3/2] × [1, 36] ∪ [0.52, 3/2] × [1/10, 36], and all 38 zeros in
     [0.4, 0.6] × [1, 36] are simple and on the line. This uses no dominance.
   - (b) The mechanism itself, new in rev 2 through A1 (§3.2). |Λ_K − CT| < |CT| is CERTIFIED on the boundary of
     [0.52, 3/2] × [1/10, 35.5]. With CT's certified count 0, Rouché gives ζ_K zero-free there **because the constant term
     dominates**.
   - The same certificate passes for EP5 on [0.6, 3/2] × [1, 11.9]. As it must, the mechanism certifies the fake below its
     dominance height.
5. **The two-scale statement and where it stops.**
   - For h = 1 the second scale is y = √d/2, and T_dom < 2πy = π√d.
   - The h = 1 list ends at d = 163 (exhaustive scan to d ≤ 20 000; Heegner–Baker–Stark FROM MEMORY).
   - **PROVED (U1):** for y > 4πe^{−γ} = 7.0555 the constant term has a real zero in (½, 1). So any h = 1 discriminant with
     d ≥ 200 would give L(s, χ_{−d}) a real zero in (½, 1), up to the exponentially small NC correction.
   - Through the Heegner orbit sum (all h, the only isotypic piece containing ζ), principal-CT dominance needs
     S_σ(d) = Σ_{A≠1} a_A^{−σ} < 1. This is bounded above by the Euler mass ζ_K(σ)/ζ(2σ) − 1 (N5). The measured σ_c(d) follows
     the proxy.
   - The best σ_S per dyadic band rises from 0.27 to 0.665 (d ≤ 2·10⁴). By Siegel/Duke (FROM MEMORY, heuristic) it tends to 1,
     the Euler edge.
   - This is quantitative evidence for KT17(c)'s recorded GAP ("for orbits … the general cap is a GAP"), not a proof.
6. **Ways around, each to its collapse.**
   - Partial or weighted orbits lose ζ: that is EP5 itself (S4 §9.1).
   - A combination over many d is pointwise mollification, which works only on average.
   - Geodesic periods trade h for h·R (Brauer–Siegel, FROM MEMORY).
   - Unbounded-degree towers: left open (FROM MEMORY, not attempted).
7. **AC4/AC5 with a mechanism, corrected.**
   - The engine of M3 is an **empty window**: inert Euler factors of ζ_K(s)/ζ(2s) are exactly 1, so b(n) = 0 for 2 ≤ n ≤ 40 at
     d = 163 (PROVED).
   - **Lemma W (corrected, PROVED):** for deg π = n ≥ 2, an empty window [2, X] for ζ(s)L(s, π)/ζ(2s) forces π to be ramified
     at every p ≤ X^{1/n}, hence X ≤ (1 + o(1))(log N_π)^n. Long windows are GL₁ phenomena.
   - Maass Rankin–Selberg has b(n) = λ(n)² and window ⊆ [2, 3] (Corollary W1, PROVED).
   - Every linear cuspidal construction sees ζ as one scalar. The one non-scalar construction (bilinear, Motohashi-type)
     converts zero detection into moments.
   - **Scalar ζ, a long empty window and class number one are one condition for GL₁ data. In degree n the window is at most
     polylogarithmic in the conductor.**
8. **M4 is closed as a detector.** S4's identity (re-checked) gives |M_θ − M| ≤ 1 turn for every θ, i.e. at most one unit of zero
   count. EP5's certified Turing deficit is at least 2, 4, 8, 8, 4 on five height bands: at least 26 by height 100, and unbounded.
   That is KT46 in its most direct form (§6).

---

## 1. The objects, and the one identity everything rests on

**Normalisation (PROVED here; checked numerically to relative error ≤ 3.4·10⁻³⁰ at three points each, `x3_identity.py`).**
For z = x + iy in the upper half-plane put
- E*(z, s) = Σ′_{(m,n)} y^s / |mz + n|^{2s} (Re s > 1), and 𝔈(z, s) := π^{−s}Γ(s)E*(z, s)/2;
- ξ₀(w) := π^{−w/2}Γ(w/2)ζ(w) (poles at w = 0, 1; ξ₀(w) = ξ₀(1 − w)).

Then 𝔈(z, s) = **CT_y(s) + NC_z(s)** with
- CT_y(s) = ξ₀(2s) y^s + ξ₀(2s − 1) y^{1−s} (the constant term; depends on y only);
- NC_z(s) = 4√y Σ_{n≥1} n^{s−½} σ_{1−2s}(n) K_{s−½}(2πny) cos(2πnx) (the non-constant, Bessel part).

For a primitive form Q_A = (a, b, c) of discriminant −d, with z_A = (−b + i√d)/(2a) (so y_A = √d/(2a)), one has
Q_A(m, n) = (√d/2)|mz_A + n|²/Im z_A, hence (√d/2π)^s Γ(s) Z_{Q_A}(s) = 2𝔈(z_A, s). Summing over the class group (w = 2 units,
d > 4):

  **Λ_K(s) := (√d/2π)^s Γ(s) ζ(s) L(s, χ_{−d}) = Σ_A 𝔈(z_A, s).**  (1)

For h(−d) = 1 the sum has one term: Λ_K(s) = 𝔈(z_d, s) at the single Heegner point z_d = (−1 + i√d)/2 (d ≡ 3 mod 4), y = √d/2.
For EP5, 𝔈(i√5, s) = (√20/2π)^s Γ(s)·EP5(s)/2, EP5 = Σ′(m² + 5n²)^{−s} (one point of the two-point orbit of disc −20).

**Lemma D (dominance ⇒ zero-free; PROVED, one line).** If |NC_z(s)| < |CT_y(s)| then 𝔈(z, s) ≠ 0, since a zero forces |CT| = |NC|.

**Lemma D′ (Rouché on symmetric boxes; PROVED).** 𝔈(z, ½ + it) is real (𝔈(z, s̄) = conj 𝔈(z, s) and 𝔈(z, s) = 𝔈(z, 1 − s)), and
off-line zeros come in pairs {s, 1 − s̄}. If a box B symmetric about Re s = ½ has |NC| < |CT| on ∂B, then 𝔈 and CT have the same
number of zeros in B (Rouché); if that number equals the number of sign changes of 𝔈(z, ½ + it) inside B, every zero of 𝔈 in B is
simple and on the line.

**The doubled Euler edge (S4 Lemma E, re-derived in the form used here; PROVED).** With ξ(w) = ½w(w−1)ξ₀(w),
CT_y(s) = 0 ⇔ y^{2s−1} = [ξ(2−2s)/ξ(2s)]·s/(1−s). On Re s > ½, |ξ(2−2s)/ξ(2s)| < 1 (Lemma E with w = 2s, unconditional: it is the
Euler half-plane Re w > 1 of ζ(2s)), while y^{2σ−1} ≥ 1 for y ≥ 1. The factor |s/(1−s)| > 1 (it comes from the two poles of ξ₀)
is what lets CT acquire a REAL zero in (½, 1) once y is large. **U1 (PROVED; bb's argument, re-checked):** with
ξ₀(w) = 1/(w − 1) + ½(γ − log 4π) + O(w − 1) and ξ₀(w) = ξ₀(1 − w), the poles cancel at s = ½ and
**CT_y(½) = √y·log(y e^γ/4π)**, while CT_y(s) → −∞ as s → 1⁻ (from ξ₀(2s − 1)). So CT_y has a real zero in (½, 1) for every
y > y* := 4πe^{−γ} = 7.05550795544818… (IVT). I checked the closed form against CT(½ + 10⁻¹²) to 12 digits at y = √163/2, 7.2
and 10 (mpmath). This is Bétermin–Šamaj–Travěnec's threshold to all 16 printed digits ("a pair of real off-critical zeros also
for each ∆ > 1/∆*_c ≈ 7.055507955448192", arXiv 2110.09368, Remark 4.5, p. 23, CITED-READ). It explains their Conjecture 1.1
(1/∆*_c = 4πe^{−γ}, p. 3, CITED-READ) for the constant term; BST's statement is the full-function companion. For complex s the
zeros of CT lie on Re s = ½ ("a^s + c_s a^{1−s} = 0 only for s ∈ ½ + iℝ or [0, 1]", BG 2002.07929 p. 3, CITED-SECOND via
S4/memo.md:51). For y = √163/2 this is re-checked by an Arb certificate below (§3), not assumed.

**The Dirichlet-series reading of the same identity (PROVED, Euler factors).** For h(−d) = 1, Λ_K/CT_y = ζ_K(s)/ζ(2s) ×
(1 + [ξ₀(2s−1)/ξ₀(2s)]y^{1−2s})^{−1} exactly (the NC term is the difference Λ_K − CT_y), and the local factor of ζ_K(s)/ζ(2s) at p is
- inert p: (1 − p^{−2s})^{−1}(1 − p^{−2s}) = **1** exactly;
- split p: (1 + p^{−s})/(1 − p^{−s});  ramified p: 1 + p^{−s}.

So ζ_K(s)/ζ(2s) = Σ_n b(n) n^{−s} with b(1) = 1 and b(n) = 0 unless every prime of n splits or ramifies. For d = 163 every
p < 41 is inert (checked: χ_{−163}(p) = −1 for all 12 primes p ≤ 37, χ_{−163}(41) = +1), so **b(n) = 0 for 2 ≤ n ≤ 40: the
Heegner point is a mollifier of ζ with an empty window [2, 40]**, M(s) = L(s, χ_{−163})/ζ(2s), ζ(s)M(s) − 1 = Σ_{n≥41} b(n)n^{−s}.
The Fourier side (Bessel NC) is the continuation of "ζM − 1 is small" into the strip σ > ½, up to the height computed in §2.

**Window bound for h ≥ 2 (PROVED).** A non-principal reduced form (a, b, c), |b| ≤ a ≤ c, has d = 4ac − b² ≥ 3a², so a ≤ √(d/3);
its ideal has norm a, all of whose primes split or ramify, so b(a) ≥ 1. Hence for h(−d) ≥ 2 the empty window ends at
a₂ ≤ √(d/3), while for h = 1 it runs to (d + 1)/4 (the principal form x² + xy + ((1+d)/4)y² represents nothing in [2, (d−3)/4]).
Telperion `prove` emitted the **positivity core only**: 0 ≤ v + 4au for a, u, v ≥ 0 over ℝ (`x3_prove_reduced.out`, Lean text,
not built). It is non-vacuous but trivial. The substitution that carries the content (c = a + u, a² = b² + v, hence
d − 3a² = v + 4au) is not in the emitted theorem, and its `hkey` step is a no-op rewrite (bb, REVIEW_X3 §8).

---

## 2. Step 1: the dominance law, |NC_z| against |CT_y| on σ ∈ (½, 3/2], 0 < t ≤ 60 (COMPUTED)

Scripts:
- `x3_identity.py`: the identity check.
- `x3_dom_fine.py` → `x3_dom_fine.out` (**rev 2, primary for the seven arithmetic points**): R = |g| with g = 𝔈/CT − 1 computed
  from L-functions via identity (1), or via `arb_fakes` for EP5/EPQ2. No Bessel function. Step dt = 0.005 on t ∈ [0.1, 60].
  CT's near-line dips are only 0.02–0.05 wide (WALL-2 X1 :275–277, RECORD), so this resolves them. It agrees with the Bessel
  ratio to 15 digits at four test points.
- `x3_dom2.py` → `x3_dom2_cm.out`, `x3_dom2_gen.out` (flint + mpmath Bessel, dt = 0.1): rev 1, now used only for the eight
  non-CM points, where its values are **upper estimates** of T_dom (a coarse grid can miss narrow dips).
- `x3_dom2_gen_partial_dt005.out` (y = 1.5, dt = 0.05) and `x3_dominance_a.out` (mpmath, d = 163, dt = 0.05): rev 1, superseded
  for d = 163 by the fine run.

**Bessel-K in python-flint (R3; corrected text, following bb's check REVIEW_X3 §2).**
- The call `acb(X).bessel_k(nu)` is K_ν(X), so the argument order was right.
- At exact (point) inputs flint is sharp from about 128–256 bits, and its ball is always a valid enclosure.
- `x3_dom2.py` ran at ctx.prec = 90. There flint returns valid but **empty** balls at large X and Im ν: K_{1+40i}(20π) =
  [±1.3·10⁻²⁴], midpoint 0. That is what poisoned the first run, through `.mid()` of an uninformative ball. The first run is kept
  as `x3_dom2_*.INVALID_flint_bessel.out` and is **not used**. The fixed `_K` (accept a flint ball only at relative radius
  < 10⁻¹², else mpmath) is sound for COMPUTED use. I re-checked at 256 and 600 bits: K_{1+40i}(20π) = 1.305039…·10⁻³⁴ +
  1.059339…·10⁻³⁴i, sharp.
- **Withdrawn:** rev 1's "a ball of radius 5·10¹⁷ at 600 bits". It does not reproduce as a K-value (bb, and my re-check). It was
  the whole NC sum in a test that reused module-level 90-bit constants, not flint's K at a point.
- **What is true and matters:** with a **ball-valued order** (a segment in t), flint's K enclosures are uninformative. bb finds
  |NC| ≤ 95 for r = 10⁻⁶ at s = 0.52 + 36i, against a true 2.3·10⁻²⁵. So a segment certificate through Bessel-K fails. A1
  (§3.2) avoids Bessel-K entirely.

T_dom(σ₀) := the first height t ≥ 0.1 at which R = |NC|/|CT| ≥ 1 at some grid σ ≥ σ₀ (σ grid {0.505, 0.52, 0.55, 0.6, 0.65,
0.7, 0.75, 0.8, 0.9, 1.0, 1.2, 1.5}). These are float grid statements. Certified statements are in §3.

| point | h | y | 2πy | T_dom(0.505) | T_dom(0.55) | T_dom(0.55)/2πy | T_dom(0.8) | lowest zero with Re ≥ 0.51 (search region in note) |
|---|---|---|---|---|---|---|---|---|
| ℚ(i), z = i | 1 | 1 | 6.28 | 6.025 | 6.025 | 0.959 | 6.06 | none found |
| EPQ2 = 𝔈((−1+i√5)/2) (fake) | (2) | 1.118 | 7.02 | 5.805 | 5.805 | 0.826 | 5.845 | **2.07941 + 7.62887i** (1.086·2πy; Arb, RECORD WALL-2 X1 :294); lowest known with Re < 1: 0.862 + 41.767i (float, RECORD :295–296; my coarse search found only 0.83666 + 56.18315i) |
| generic 0.123 + 1.5i | — | 1.5 | 9.42 | ≤ 3.1 | ≤ 7.0 | ≤ 0.74 | ≤ 9.5 | 0.77284 + 12.20146i (1.30·2πy, Newton) |
| generic 0.123 + 2i | — | 2 | 12.57 | ≤ 10.0 | ≤ 10.0 | ≤ 0.80 | ≤ 14.5 | 0.74609 + 42.51335i (3.38·2πy, Newton) |
| ℚ(√−19) | 1 | 2.179 | 13.69 | 9.385 | 10.635 | 0.777 | 13.57 | none (CERTIFIED for Re ≥ 0.55 to t = 40) |
| **EP5 = 𝔈(i√5) (fake)** | (2) | 2.236 | 14.05 | 9.175 | 10.605 | 0.755 | 14.915 | **0.93297 + 15.66825i (1.115·2πy)** (Arb-lowest for Re ≥ 0.51, RECORD WALL-2 X1 :294) |
| generic 0.123 + 3i | — | 3 | 18.85 | ≤ 15.6 | ≤ 15.6 | ≤ 0.83 | ≤ 21.0 | 0.74661 + 20.65300i (1.10·2πy, Newton) |
| ℚ(√−43) | 1 | 3.279 | 20.60 | 15.255 | 18.57 | 0.901 | 41.42 | none found |
| generic 0.123 + 4i | — | 4 | 25.13 | ≤ 21.2 | ≤ 23.3 | ≤ 0.93 | > 60 | none found |
| ℚ(√−67) | 1 | 4.093 | 25.72 | 19.085 | 23.93 | 0.931 | 55.325 | none found |
| generic 0.123 + 5i | — | 5 | 31.42 | ≤ 27.8 | ≤ 29.5 | ≤ 0.94 | > 60 | none found |
| generic 0.123 + 6i | — | 6 | 37.70 | ≤ 33.4 | ≤ 37.3 | ≤ 0.99 | > 60 | none found |
| **ℚ(√−163)** | 1 | 6.384 | 40.11 | **32.925** (T_dom(0.52) = **35.825**) | 37.505 | 0.935 | > 60 | none found |
| generic 0.123 + 8i | — | 8 | 50.27 | ≤ 44.2 | ≤ 49.5 | ≤ 0.98 | > 60 | none found |
| generic 0.123 + 10i | — | 10 | 62.83 | > 60 | > 60 | > 0.95 | > 60 | none found |

**Notes.**
- "≤" marks rev-1 Bessel-grid values (dt = 0.1), which are upper estimates. Rev 1's arithmetic values from the same grid were
  over-estimates by up to 4.6: EP5's T_dom(0.55) was 12.2, now 10.605; d = 163's T_dom(0.505) was 37.5, now 32.925.
- Exact-NC dominance is weaker than WALL-2 X1's triangle-inequality certificate, so it holds at least as far. WALL-2 X1's
  certificate fails at σ = 0.51 for d = 163 first at 34.372, then at the dips 34.98 and 35.83 (RECORD :256). Exact dominance
  at σ ≥ 0.52 first fails at 35.825, which is the third of those dips.
  At EP5, σ = 0.55, WALL-2 X1 records 10.63 (bb r4, float, :264–269) against 10.605 here. Since the exact-NC failure set lies
  inside the triangle failure set, the triangle value there can be at most 10.605. The 0.025 difference is a dip-resolution
  difference between two float scans.
- **Search region (N3).** The "lowest zero" column for the generic points and the "none found" entries come from a coarse search:
  grid minima of |𝔈|/|CT| < 0.15 started at 0.55 ≤ Re s ≤ 0.95, Newton-polished, accepted for Re ≥ 0.53. That is not a
  certificate. It misses zeros with ½ < Re s < 0.53, which is where new off-critical zeros are born, from colliding critical
  "edge" zeros (BST 2110.09368 §4.1, p. 17, CITED-READ). It also misses zeros with Re s > 1 (it did miss EPQ2's at Re 2.08).
  "RH-false" for the three generic points rests on these Newton zeros: COMPUTED, not certified.

**Reading.**
- **(L1) The law.** Over the dip-resolved arithmetic points, T_dom(0.55)/2πy goes 0.78 (y = 2.18) → 0.90 (3.28) → 0.93 (4.09) →
  0.935 (6.38). The generic upper estimates follow the same trend.
  - It rises toward 1 for y ≥ 1.5 (N1). ℚ(i) at y = 1 (0.96) and EPQ2 at y = 1.12 (0.83) are the exceptions: there the window
    above the bulk is tiny and the box ends at the first CT-scale crossing for all σ at once.
  - The upper envelope is the turning point t = 2πy of the n = 1 term K_{s−½}(2πy). Below it, K decays like
    e^{−(√(x²−t²) − t·arccos(t/x))} relative to the Γ-factor of CT, with x = 2πy (uniform Debye asymptotics, FROM MEMORY).
  - Near the line the box shrinks like 2πy − O(log 1/(σ − ½)), because CT has zeros on Re s = ½ (WALL-2 X1 :275–280, RECORD).
    That is why T_dom(0.505) < T_dom(0.55).
  - For σ ≥ 0.7–0.8 and y ≥ 4, dominance continues past 2πy. That is the Dirichlet-series regime, R = |ζ_K/(ζ(2s)(1 + ·)) − 1|,
    which is small because the window is empty (§1).
- **(L2) The prediction (X0 matrix:320–321), scoped.**
  - EP5's lowest zero with Re ≥ 0.51 sits at σ = 0.933. The dominance height of the band σ ≥ 0.9 is 15.105, so the zero is
    3.7% above it and 11.5% above 2πy.
  - EPQ2's lowest zero with Re ≥ 0.51 (Re 2.08) is at 1.086·2πy, 20% above T_dom(1.5) = 6.335, its nearest band.
  - Two non-CM points: y = 3 has a zero 3% above T_dom(0.7) (≤ 20.1; zero at Re 0.747), and y = 1.5 has one 29% above T_dom(0.75)
    (≤ 9.45).
  - But y = 2's lowest zero found is at 3.4·2πy.
  - So **T_dom is a lower bound for every off-line zero in its box (Lemma D), and in four of the five RH-false cases the first
    off-line zero lies about 3–30% above its band's T_dom** (y = 3: 3%; EP5: 3.7%; EPQ2: 20%; y = 1.5: 29%). For the generic
    points T_dom is a grid upper estimate, so their percentages are lower bounds. It is not an estimate of where the first off-line zero is. WALL-2 X1 withdrew that general claim (:303);
    this table agrees.
- **(L3) Calibration: the law is not ζ-specific.**
  - ℚ(√−19) (h = 1) and EP5 (h = 2) have dominance heights within 1.35 of each other on every band σ₀ ≤ 0.9 (N7). At σ₀ = 1.0
    they differ (41.67 against 30.23), but EP5's zero is at σ = 0.933, inside the bands where they agree. ℚ(√−19) has no
    off-line zero and EP5 has one at 15.67 (both CERTIFIED, §3).
  - Generic non-CM points obey the same law.
  - So the mechanism needs only a cusp and the Fourier expansion. On a non-arithmetic surface (Hecke G₅, cusp width
    λ₅ = 2cos(π/5); FROM MEMORY) the same derivation would give T_dom ≲ 2πy/λ₅. Not computed: φ₅ has no closed form.
  - **The mechanism fails F6 at every lattice. Its only ζ-specific input is the identification Λ_K = 𝔈(z_d, ·) at h = 1.**
    This is X0's (E) entry (matrix:323) and WALL-2 X1's KT12 reading (:315–318), now with the certified pair.

---

## 3. Step 1, Telperion: zero counts, and a certificate of the mechanism itself (CERTIFIED, Arb trust class)

### 3.1 Direct zero certificates (rev 1, unchanged; they do not use dominance)

Scripts: `x3_cert163.py` → `x3_cert163.out` (part A and the part-B winding count; the run then crashed in my sign-change
helper on a str step, now fixed in the file), and `x3_cert163_bc.py` → `x3_cert163_bc.out` (part B sign changes and part C).
EP5 against ℚ(√−19): `x3_cert_ep5.py` → `x3_cert_ep5.out`.

Method:
- `telperion.arb_winding.rigorous_winding` (segment enclosure, |f − c| ≤ |c|/2 per segment, refusal on failure) at 128 bits,
  with the pole s = 1 declared.
- Sign changes: Arb balls of the real function Λ_K(½ + it) at the nodes t = 1 + k/50. Each must have a certain sign, and its
  imaginary ball must contain 0.

**K = ℚ(√−163), f = ζ(s)L(s, χ_{−163}) (its zeros in the strip are those of Λ_K).**

| box | certified zeros | segments |
|---|---|---|
| [0.52, 0.99] × [1, 36] | **0** | 4131 |
| [0.52, 3/2] × [1/10, 36] | **0** | 4220 |
| [0.505, 0.52] × [1, 36] | **0** | 6679 |
| [0.52, 0.99] × [−1/2, 1] (real segment, pole at 1 outside) | **0** | 1035 |
| [0.4, 0.6] × [1, 36] (straddles the line) | **38** | 5577 |
| sign changes of Λ_K(½ + it), t ∈ [1, 36], step 1/50 | **38** (0 undecided nodes) | — |

38 = 38: each certified sign change marks an odd number of on-line zeros, so at least 38 zeros lie on the line, and the box
holds 38 in all. Hence **every zero of ζ_{ℚ(√−163)} with 1 < t < 36 and 0.4 < σ < 0.6 is simple and on the line, and there is
none with 0.505 < σ < 3/2.** For ζ alone that is 5 zeros (14.13, 21.02, 25.01, 30.42, 32.94); the other 33 belong to
L(s, χ_{−163}). The Riemann–von Mangoldt main term for q = 163, T = 36 is ≈ 33.4 (bb).

These boxes were called "the dominance box" in rev 1. **That label was wrong** near the top-left corner: dip-resolved
dominance at σ = 0.52 first fails at t = 35.825 (§2). The zero counts are unaffected, because nothing in §3.1 uses dominance.

**The Rouché comparison function CT_y, y = √163/2.**

| box | certified zeros |
|---|---|
| [0.4, 0.6] × [1, 36] | **38** |
| [0.52, 3/2] × [1/10, 36] | **0** |
| [0.52, 0.99] × [−1/2, 1] (real segment) | **0** (y = 6.38 < 7.0555: no real zero, as U1 predicts) |
| sign changes of CT(½ + it), t ∈ [1, 36] | **38** |

**Calibration pair (`x3_cert_ep5.out`).** The two functions have nearly the same cusp height and the same dominance law on the
bands σ₀ ≤ 0.9 (§2):

| box | EP5 (h = 2, one CM point) | ζ_{ℚ(√−19)} (h = 1) |
|---|---|---|
| [0.55, 0.99] × [1, 12] (crosses EP5's dominance boundary at 10.605; zero count certified directly) | **0** | **0** |
| [0.8, 0.99] × [1, 15] (reaches 0.085 past EP5's T_dom(0.8) = 14.915; zero count certified directly) | **0** | **0** |
| [0.55, 0.99] × [1, 15] | **0** | **0** |
| [0.9, 0.97] × [15.6, 15.75] | **1** | **0** |
| [0.55, 0.99] × [1, 40] | **3** (S4's count, reproduced) | **0** |

Below the dominance heights the fake and the field cannot be told apart, which is Lemma D working as it must. Just above them,
EP5 goes off the line and ζ_{ℚ(√−19)} does not. The difference is the Euler product, which the dominance mechanism does not use.

### 3.2 Way around A1 (bb): the Rouché inequality itself, with no Bessel function (rev 2, new)

At h = 1, identity (1) gives NC_{z_d} = Λ_K − CT_y **exactly**. Put g(s) := Λ_K/CT_y − 1. Since ξ₀(2s)y^s = (√d/2π)^sΓ(s)ζ(2s),

  g(s) = ζ_K(s) / (ζ(2s)·(1 + R(s))) − 1,  R(s) = √π Γ(s−½) ζ(2s−1) y^{1−2s} / (Γ(s) ζ(2s)),

and |NC| < |CT| ⇔ |g| < 1. For EP5 (y = √5), g = EP5(s)/(2ζ(2s)(1 + R)) − 1.

Certificate (`x3_a1_rouche.py` defines g and the segment test; `x3_a1_edges.py` and `x3_a1_left.py` run it for d = 163 split
into jobs under 30 minutes; `x3_a1_rouche.py EP5` runs EP5):
- For each axis-aligned boundary segment (midpoint m, half-length r, an Arb ball B covering it), the centred form
  sup_seg |g| ≤ |g(m)|⁺ + r·sup_B|g′| is computed from one `acb_series` jet on B. It uses `telperion.arb_winding.from_series`
  and the same ζ, Hurwitz-ζ and Γ series as §3.1.
- A segment is accepted if this bound is < 1; otherwise it is bisected, and the run REFUSES past depth 40.
- A segment whose denominator ball contains 0 is bisected; flint raises an error there rather than return a wide ball.
- g agrees with the Bessel ratio |NC|/|CT| to 15 digits at three test points, including bb's s = 0.52 + 36i (0.1705302505).

| object | box B | boundary inequality \|NC\| < \|CT\| | max certified upper bound of \|g\| on ∂B | CT_y zero count in B |
|---|---|---|---|---|
| ζ_{ℚ(√−163)} | [0.52, 3/2] × [1/10, 35.5] | **CERTIFIED**, 44 875 segments (edges 0–2: 9 189 at 128 bits; left edge σ = 13/25: 35 686 at 96 bits, in six t-chunks tiling [1/10, 35.5]) | < 1 on every segment, checked exactly; smallest margin 1 − worst = **8.79·10⁻⁶** (left edge, t ∈ [30, 35.5]); per piece: left edge 8.25·10⁻⁴, 6.03·10⁻⁵, 2.48·10⁻³, 3.76·10⁻³, 6.33·10⁻⁴, 8.79·10⁻⁶ (t-chunks in order), edges 0/1/2: 2.36·10⁻³, 2.72·10⁻², 1.42·10⁻². These are margins of the certified centred-form bound, not of \|g\|, whose float max is ≈ 0.86 | **0** (sub-box of §3.1's certified [0.52, 3/2] × [1/10, 36]) |
| EP5 (fake) | [0.6, 3/2] × [1, 11.9] | **CERTIFIED**, 9438 segments | 0.998447 (margin 1 − worst = 1.55·10⁻³) | **0** (CERTIFIED here, 1429 segments) |

**Rouché.** Λ_K and CT_y are holomorphic on the closed box (the pole at s = 1 and CT's removable point s = ½ are outside), and
|Λ_K − CT_y| < |CT_y| on ∂B. So they have the same number of zeros in B, namely 0. So **ζ_{ℚ(√−163)} has no zero in [0.52, 3/2] × [1/10, 35.5], certified through the dominance inequality**, and EP5
has none in [0.6, 3/2] × [1, 11.9], certified the same way.

- **This certifies the mechanism, not just its conclusion.** The constant term dominates on the whole boundary, and that alone
  forces zero-freeness.
- **What it does not certify:** the Bessel-decay explanation of why it dominates (§2 L1), which stays FROM MEMORY.
- The EP5 line is the calibration. The mechanism certifies the fake's zero-freeness below its dominance height just as well.
  That is why the mechanism fails F6 by design: it never touches the Euler product.
- **Box choice.** The top edge 35.5 sits below the dip-resolved first failure at σ = 0.52 (35.825), and the left edge has
  max |g| ≈ 0.86 (float scan, dt = 0.005). A first attempt with top edge 36 was stopped by me, since the left edge crosses the
  failure at 35.825 and so cannot be certified. A one-job run of the 35.5 box then hit the 30-minute alarm with no output, so
  it was split by edge and, for the left edge, into six t-chunks. The left edge is the costly one: the Hurwitz-sum jets need
  half-lengths of about 10⁻³. EP5's box uses σ₀ = 0.6, because EP5's dominance fails at σ = 0.55, t ≈ 10.63
  (|g| = 1.145, float). A first EP5 attempt on [0.55, 3/2] × [1, 11.5] REFUSED at exactly that segment, which is the
  certificate behaving correctly.

**What all of §3 certifies and what it does not.** It certifies that M3's mechanism and its conclusion hold in these boxes: ζ has
no off-line zero below 35.5 there, **by constant-term dominance**. That has been known far higher since the 1930s (our own
kernel ladder reaches 11 000, X0 A24). The certificate's job is to pin the mechanism down, not to add a height.

---

## 4. Step 2: the two-scale statement, how it scales with d, and exactly where it stops

### 4.1 The statement (PROVED as an implication; its constant is COMPUTED)

**Two-scale proposition.** Let d be a discriminant with h(−d) = 1 and y = √d/2. On any rectangle B = [σ₀, 3/2] × [t₀, T] with
|NC_{z_d}| < |CT_y| on B, ζ(s) has no zero in B. On any rectangle symmetric about Re s = ½ with |NC| < |CT| on its boundary,
the zeros of ζ_K there are the zeros of CT, counted with multiplicity (Lemmas D, D′, with (1)). The second scale is y. The
dominance height is T_dom(y) = c(σ₀, y)·2πy with c < 1 near the line, and c rises toward 1 as y grows for y ≥ 1.5 (§2:
c(0.55, y) = 0.78–0.96 for the five h = 1 fields, 0.935 at d = 163; dip-resolved).

So, as a law: **the critical line of ζ_K is a contractive axis of the constant term up to height ≈ π√d, and at a class-number-one
point the Fourier remainder cannot move a zero off it below that height.** At d = 163 this reaches t ≈ 35.8 at σ = 0.52 and 37.5 at σ = 0.55. It is
certified **as a mechanism** on [0.52, 3/2] × [1/10, 35.5] in §3.2 (A1), and the zero-freeness is certified directly to t = 36 in
§3.1. This is KT17(c)'s "single ζ-carrying points … capped by class number one" (RECORD, KT_INDEX.md:144; WALL-2 X1 §6), with
exact-NC heights in place of the triangle certificate's.

### 4.2 How it scales with d: three regimes, and the exact stopping points

**(S0) Class number one ends at d = 163.** Exhaustive scan (`x3_h1scan.py` → `x3_h1scan.out`, exact integers): the fundamental
−d with h = 1 and d ≤ 20 000 are exactly {3, 4, 7, 8, 11, 19, 43, 67, 163} (COMPUTED). That there are none beyond 20 000 is
Heegner–Baker–Stark (FROM MEMORY, not load-bearing). The same scan checks, for every d ≤ 20 000 with h ≥ 2, that the least split
or ramified prime is ≤ √(d/3) (§1 window bound; max ratio 0.949). For h = 1 and d ≡ 3 mod 4, d ≥ 7, it is exactly (d + 1)/4.
**So in the class-number-one family, the contractive box has height at most about π√163 ≈ 40 and covers no larger fixed box.**

**(S0′) Even a hypothetical h = 1 field with d ≥ 200 would carry a real zero (PROVED, U1).** For y > y* = 4πe^{−γ} = 7.0555
(d > 4y*² ≈ 199.1), CT_y(½) = √y·log(y e^γ/4π) > 0 and CT_y(s) → −∞ as s → 1⁻ (§1). At h = 1, Λ_K(½) = CT_y(½) + NC(½), with
|NC(½)| = O(√y·e^{−2πy}) (≈ 10⁻¹⁹ at y ≈ 7, bb). So Λ_K(½) > 0 as soon as CT_y(½) beats it, and Λ_K(s) → −∞ as s → 1⁻. By IVT
Λ_K has a real zero in (½, 1). Since ζ < 0 on (½, 1), it is a zero of L(s, χ_{−d}). This holds for d ≥ 200, up to the
exponentially small NC correction at the threshold. It is Chowla–Selberg's classical phenomenon (FROM MEMORY), and the
rectangular-lattice companion is BST Remark 4.5 (CITED-READ).
The h = 1 list is therefore bounded by the mechanism itself, before any arithmetic: the second scale cannot run past
y ≈ 7.06 with the real axis included. That is the first exact stopping point.

**(S1) Way around, level 1: the Heegner orbit sum for every h** (the ψ = 1 isotypic piece, the only one containing ζ;
S4 §9.1). By (1), Λ_K = CT_{y₁} + [NC_{z₁} + Σ_{A≠1} 𝔈(z_A, ·)]. Principal-CT dominance fails once the non-principal points
weigh in. Their CT's are of relative size (y_A/y₁)^σ = a_A^{−σ}. This gives the proxy

  **S_σ(d) := Σ_{A ≠ 1} a_A^{−σ} < 1**,  threshold σ_S(d) where S_σ = 1  (computable from reduced forms alone).

**Upper bound for the proxy (N5, bb; PROVED).** Each non-principal reduced form gives a distinct primitive ideal of norm
a_A ≥ 2, and b(n) counts primitive ideals of norm n. So S_σ(d) ≤ Σ_{n≥2} b(n)n^{−σ} = ζ_K(σ)/ζ(2σ) − 1, hence σ_S(d) ≤ σ_E(d),
where ζ_K(σ_E)/ζ(2σ_E) = 2. bb's float values (REVIEW_X3 §4) are σ_E = 1.27–2.12 for the seven typical or large-h rows, and
σ_E ≈ σ_S where small norms dominate (d = 10007: 2.119 against 2.11).

Measured σ_c(d) is the least σ such that principal dominance holds on all of [σ, 3/2] × [1, 30], from the exact
ζ(s)L(s, χ_{−d}) (`x3_family.py` → `x3_family.out`; `x3_family_coarse.py` → `x3_family_coarse.out` for d ≥ 4003, at
t-step 0.5; COMPUTED):

| d | h | 2 log h/log d | σ_S(d) proxy | measured σ_c(d) (box t ≤ 30) |
|---|---|---|---|---|
| 19, 43, 67 | 1 | 0 | 0 | 1.0, 0.8, 0.8 (limited by the box: 2πy = 13.7–25.7 < 30) |
| **163** | 1 | 0 | 0 | **0.55** (the whole box) |
| 427 | 2 | 0.23 | 0 | 0.75 |
| 907 | 3 | 0.32 | 0.27 | 0.75 |
| 1555 | 4 | 0.38 | 0.47 | 0.8 |
| 2683 | 5 | 0.41 | 0.51 | 0.8 |
| 5923 | 7 | 0.45 | 0.55 | 0.7 |
| 10627 | 9 | 0.47 | 0.61 | 0.75 |
| 4003 | 13 | 0.62 | 0.96 | 1.0 |
| 8011 | 25 | 0.72 | 1.17 | 1.1 |
| 15739 | 27 | 0.68 | 1.13 | 1.1 |
| 20011 | 37 | 0.73 | 1.21 | 1.0 |
| 1019 | 13 | 0.74 | 1.33 | 1.5 |
| 39 | 4 | 0.76 | 1.37 | > 1.5 |
| 10007 | 77 | 0.94 | 2.11 | > 1.5 |

The rows 427 … 10627 are the largest d with h = 2, 3, 4, 5, 7, 9 (FROM MEMORY, Watkins' table; not load-bearing), i.e. the most favourable. The rows 1019 … 10007 are typical d.

**Over all 6 079 fundamental discriminants −d with d ≤ 20 000** (`x3_h1scan.out`), the BEST σ_S in each dyadic band rises
monotonically: 0.27 (d ∈ [512, 1024)), 0.41, 0.48, 0.54, 0.59, 0.665 (d ∈ [16 384, 20 000]). The median sits at 1.40–1.56,
beyond the Euler edge. That is, for a typical d the principal CT does not dominate even at Re s = 1. By N5, this median is the
small-norm Euler mass of ζ_K that the principal CT has to beat: a typical d has small split primes, so ζ_K(σ)/ζ(2σ) − 1 is of
order 1 well past σ = 1. bb reproduced all of these numbers with independent code (REVIEW_X3 §4).

**Reading.**
- The obstruction is the size of h(−d), equivalently the end of the empty window (§1).
- "σ_c tracks 2 log h/log d" is only leading order, and only for the extremal d (N5). For typical d the governing quantity is
  the small-norm Euler mass bounded above.
- Heuristically S_σ ≍ (6L(1, χ)/π²)(d/3)^{(1−σ)/2}/(1 − σ): Heegner points equidistribute (Duke, FROM MEMORY), and
  #{A : a_A ≤ X} ≈ 6hX/(π√d). That gives σ_S ≈ 2 log h/log d + O(1/log d) along the extremal d.
- Siegel's h(−d) ≫_ε d^{½−ε} (FROM MEMORY) then forces **σ_S(d) → 1 even along the most favourable d**. The data's
  monotone rise of the band minimum (0.27 → 0.665 over d ≤ 2·10⁴) is consistent with this; it does not prove it.
- **Stopping point (S1), as evidence, not proof:** in every infinite family the contractive region of the orbit sum appears to
  shrink to Re s > 1, ζ_K's own Euler half-plane. This is KT17(c)'s recorded GAP ("for orbits it is small in all computed
  cases (the general cap is a GAP)", RECORD KT_INDEX.md:144; WALL-2 X1 :309–311). It is now quantified (σ_S statistics, the N5
  bound, the Siegel/Duke heuristic), but the GAP stays open. The doubling w = 2s, which put the edge at Re s = ½, survives only at the nine points with an empty orbit.
  This is AC5, quantified: the "doubled Euler edge" is a property of h = 1.

**(S2) Way around, level 2: keep only the high Heegner points** (a partial or height-weighted orbit). The sum is no longer
ψ-isotypic, so it no longer factors through ζ. The single-point extreme is EP5, which has certified off-line zeros (§3; S4
§9.1). **Fails F6 at its own axiom**, isotypy, as S4 found. Intermediate weights interpolate between EP5 (no ζ) and the full
orbit (no dominance): ζ-specificity needs the full Hecke orbit, and the full orbit equidistributes. That is the trade-off, stated
exactly.

**(S3) Way around, level 3: use all d at once.** Every Λ_{K_d} carries the factor ζ(s) (S4 O2‴). As shown in §5, dominance for any
combination Σ c_d Λ_{K_d} is |ζ(s)M(s) − 1| < 1 for an explicit M: pointwise mollification. At a zero of ζ it is never
strict, whatever the c_d. Mollifiers are controlled only in mean (FROM MEMORY), which is the density face (X0 B33). **Collapses.**

**(S3′) Way around, level 3′: real-quadratic geodesic periods** (narrow h = 1 is expected infinitely often, unlike the imaginary
case). The obstruction moves from h to h·R ≍ √D·L(1, χ) (class number formula, FROM MEMORY): h = 1 forces a regulator of size
D^{½+o(1)}, so a geodesic of that length, which equidistributes, and no high excursion dominates. **Same Brauer–Siegel
obstruction.** Not computed.

**(S4) Lead left open (FROM MEMORY, not attempted, not load-bearing).** Brauer–Siegel, h·R = D^{½+o(1)}, can fail in towers of
unbounded degree (Tsfasman–Vlăduţ asymptotically good towers). The analogous CT/NC split there is the maximal-parabolic
constant term of a GL_n Epstein zeta. It contains a lower-rank Epstein zeta, not a single doubled ζ(2s) (FROM MEMORY), so it is
not even clear that a contractive edge exists. Recorded as the only untested escape; I would not rank it.

**So, in its strongest form:** as d → ∞ through class-number-one or isotypic families, the contractive region does **not**
cover any fixed box of ζ's strip ½ < σ < 1. At the last class-number-one point the mechanism is CERTIFIED on [0.52, 3/2] × [1/10, 35.5] (§3.2; COMPUTED dip-resolved
dominance reaches t = 35.825 at σ = 0.52), and ζ_K is CERTIFIED zero-free directly on [0.505, 3/2] × [1, 36] ∪
[0.52, 3/2] × [1/10, 36] (§3.1). Beyond that the class number pushes the region
back to the Euler edge σ = 1. Siegel's lower bound for h is precisely the obstruction.

---

## 5. AC4 and AC5: one attempt at a construction where ζ enters non-scalarly, and why each candidate collapses

AC4 (X0/matrix.md:556) says every relative or second-scale tool sees ζ as a scalar factor; AC5 (:557) says ζ lives in the
Eisenstein (Tate) part, whose positivity reaches only Re w = 1. §4 made both quantitative for the Heegner family: the scalar is
the ψ = 1 isotypic piece, and the class number pushes the contractive region back to Re s = 1. Here the brief asks for a
construction that is not of this kind, through the CUSPIDAL spectrum.

What M3 actually used is sharper than "a period of E": it used an **empty window**, Euler factors of ζ(s)·L(s, π)/ζ(2s) that are
exactly 1 at every small prime, so that the period is "1 + (tail beyond X)". That is the property to look for in a cuspidal object.

**Lemma W (where empty windows can exist; corrected in rev 2 after bb's R2; PROVED, Euler factors).** Let π be a unitary
automorphic representation of GL_n with local factor L_p(s, π) = P_p(p^{−s})^{−1}, where P_p is a polynomial of degree m_p ≤ n
with P_p(0) = 1 (m_p = n at unramified p). Put F(s) = ζ(s)L(s, π)/ζ(2s) = Σ b(n)n^{−s}. With x = p^{−s}, its local factor is
(1 − x²)/((1 − x)P_p(x)) = (1 + x)/P_p(x).
- **(i) Exactness.** The local factor is identically 1 iff P_p(x) = 1 + x, i.e. the nonzero Satake parameters are {−1}. TRUE as
  rev 1 stated.
- **(ii) An empty window needs much less.** b is multiplicative, so b(n) = 0 for all 2 ≤ n ≤ X iff, at every p ≤ X, the
  coefficients of (1 + x)/P_p(x) vanish in degrees 1, …, K_p := ⌊log_p X⌋. That is P_p ≡ 1 + x mod x^{K_p+1}.
  - If K_p ≥ m_p, this forces P_p = 1 + x exactly, because the coefficient of x^{m_p} in P_p is nonzero, while 1 + x has none
    for m_p ≥ 2.
  - So exactness is forced only at primes with p^{m_p} ≤ X. At larger p only the first K_p coefficients are pinned, e.g.
    λ_π(p) = −1. For GL₂, c₂ = −αβ once c₁ = 0; for GL₃, c₃ = −e₃ once c₁ = c₂ = 0 (bb, sympy).
- **(iii) The quantitative form (bb).** For deg π = n ≥ 2: at every p ≤ X^{1/n} the factor must be exactly 1 + x. That is
  impossible at an unramified p, where m_p = n ≥ 2, so **π is ramified at every prime p ≤ X^{1/n}**. Hence
  N_π ≥ ∏_{p ≤ X^{1/n}} p = e^{(1+o(1))X^{1/n}}, i.e. **X ≤ (1 + o(1))(log N_π)^n**.
- For n = 1, π = χ: the window [2, X] is empty iff χ(p) = −1 for all p ≤ X. For χ = χ_{−d} that means every p ≤ X inert, and
  §1's window bound then gives X < √(d/3) unless h = 1, where X = (d + 1)/4 − 1.
- **Withdrawn from rev 1:** "an empty window exists only when L(s, π) contains a quadratic Dirichlet character inert at every
  prime ≤ X". Local data at finitely many primes do not produce a global GL₁ factor. The correct statement is (iii):
  **long windows are GL₁, and in degree n ≥ 2 a window is at most polylogarithmic in the conductor.**

**Corollary W1 (Rankin–Selberg; corrected in rev 2 after bb's R1; PROVED).** For a Hecke–Maass cusp form u of SL₂(ℤ), the
Rankin–Selberg unfolding ⟨|u|², E(·, s)⟩ gives ζ(s)L(s, sym²u)/ζ(2s) = Σ λ(n)² n^{−s} (unfolding FROM MEMORY; the Dirichlet
series identity is classical). Its local factor is **(1 + x)/((1 − α²x)(1 − x)(1 − α^{−2}x))**: Lemma W's form with π = sym²u, whose local
polynomial is P_p = (1 − α²x)(1 − x)(1 − α^{−2}x). Rev 1 wrote (1 − x²)/(…), which drops ζ(s)'s factor (1 − x)^{−1}; that is
the factor of L(s, sym²u)/ζ(2s).
- **b(p) = λ(p)²**, not λ(p)² − 1, and b(n) = λ(n)² ≥ 0 for all n.
- b(2) = 0 ⇔ λ(2) = 0 ⇔ α² = −1. Then λ(4) = λ(2)² − 1 = −1, so b(4) = λ(4)² = 1. bb checked both in sympy, and I re-derived
  them by hand.
- So b(2) ≠ 0 or b(4) = 1: **the window of any Maass form is ⊆ [2, 3]**, against [2, 40] at d = 163. The conclusion is
  unchanged, and the rev-1 "b(p²) = −1" is withdrawn.
- RS puts ζ(s) on the unitary axis of E (as CM periods do), but as a scalar factor and with no window. AC4 holds verbatim for it.

**Candidates, attempted on paper (each to its collapse).** The formulas in the "how ζ enters" column are FROM MEMORY
(unfolding, triple product, Eisenstein products), and bb did not check them. The linearity argument for u_j·E is reasoning, not
a proof.

| candidate | how ζ enters | outcome | precise reason |
|---|---|---|---|
| CM / Heegner period of E (M3) | ζ(s)L(s, χ)/ζ(2s), scalar (ψ = 1 piece) | works to height ≈ 2πy at 9 points; family limit Re s > 1 (§4) | AC4 (scalar) + Siegel |
| real-quadratic geodesic period of E (Hecke) | ζ(s)L(s, χ_D)/ζ(2s), scalar (FROM MEMORY) | collapses | class number formula h·R ≍ √D·L(1, χ) (FROM MEMORY): narrow h = 1 forces a long geodesic, which equidistributes (Duke, FROM MEMORY), so no point of the cycle stays high: the same Siegel-type obstruction, with h·R in place of h |
| Rankin–Selberg ⟨\|u_j\|², E(·, s)⟩ | ζ(s)L(s, sym²u_j)/ζ(2s) = Σλ_j(n)²n^{−s}, scalar | collapses | Corollary W1: window ⊆ [2, 3]; and QUE (FROM MEMORY) sends ⟨\|u_j\|², E⟩ to ∫E = 0, so no dominant term exists |
| triple product ⟨u_i u_j, E(·, s)⟩ | Λ(s, u_i × u_j)/ξ(2s) (FROM MEMORY) | collapses | ζ only in the denominator: the Euler edge, AC5 |
| ⟨E(·, s₁)E(·, s₂), u_j⟩ | Λ(s₁+s₂−½, u_j)Λ(s₁−s₂+½, u_j)/(ξ(2s₁)ξ(2s₂)) (FROM MEMORY) | collapses | ζ only in denominators: AC5 |
| Heegner sum of u_j·E(·, s) (cusp form times Eisenstein at the CM point) | u_j(z_d)·Λ_K(s): linear in the one number E(z_d, s) | collapses | **linearity:** expanding u_j·E spectrally gives, for every j, a relation Σ_k L(s, u_j × u_k)P_d(u_k)/ζ(2s) + (on-line integral) = u_j(z_d)·c·ζ(s)L(s, χ_d). These infinitely many relations at an off-line ρ are all u_j(z_d) × (the one scalar equation E(z_d, ρ) = 0): no new information. Anything linear in E(·, s) at fixed s sees one scalar |
| bilinear: ⟨E_{s₁}E_{s₂}, E_{s₃}E_{s₄}⟩_reg, spectrally expanded (Motohashi / spectral reciprocity) | ζ enters non-scalarly: products of four shifted ζ's on one side, Σ_j \|L(·, u_j)L(·, u_j)\|² on the other (FROM MEMORY) | the one genuinely non-scalar candidate; **collapses to the density face** | the cuspidal side is a positive sum, so the identity yields lower bounds for a moment of ζ; a moment is an integral over t and is blind to isolated zeros, so it bounds N(σ, T) at best (LV-1's "density never gives N(σ, T) = 0", X0 B33). This is X4's M5 territory (Motohashi); not duplicated here |

**Way around, level 1 (attempted): keep the window, change the character.** By Lemma W(iii), a window longer than
(log N)^n needs n = 1, i.e. a quadratic χ inert at all p ≤ X. The genus/isotypic pieces L(χ_{d₁})L(χ_{d₂}) of S4 §9.1 can have windows too (local factor 1 iff χ_{d₁}(p) =
−χ_{d₂}(p)), but contain no ζ. Only χ trivial × χ_{−d} carries ζ, and inertness up to X forces h = 1 for X ≥ √(d/3) (§1 window
bound). So the window is at most √(d/3) unless h = 1: the window and the scalar are the same constraint.

**Way around, level 2 (attempted on paper): many d at once.** All Λ_{K_d} share the factor ζ(s) (S4 O2‴). Take a combination
F = Σ_d c_d Λ_{K_d}. Principal-CT dominance for F reads |ζ(s)A(s)/(ζ(2s)B(s)) − 1| < 1 with A = Σ c_d (Γ-factor) L(s, χ_{−d}),
B = Σ c_d CT_{y_d}/ξ₀(2s)-normalisation. That is **pointwise mollification**: find M = A/(ζ(2s)B) with |ζM − 1| < 1. At a zero of
ζ the left side is 1 for every choice of c_d, as it must be, and making |ζM − 1| < 1 uniformly on a region is exactly a
zero-free region. Mollifiers achieve |ζM − 1| small only on average over t (Levinson/Selberg, FROM MEMORY), which is the density
face again. **Collapse: the family-level version of M3 is the mollifier method, pointwise.** What M3 adds to the mollifier
method is a genuinely new kind of mollifier: L(s, χ_{−163})/ζ(2s), whose window is empty to 40 and whose remainder is controlled
in the strip by the Bessel decay up to height ≈ 2πy, not by mean values. There are nine such mollifiers.

**Verdict on AC4/AC5.** Every linear period of E sees ζ as a scalar (or as ζ(2s), the edge). The window property, which is the
engine of M3, is GL₁ when it is long (Lemma W(iii): degree n ≥ 2 gives at most (log N_π)^n), and for GL₁ data a window longer
than √(d/3) is equivalent to h = 1 (§1). The only non-scalar construction (bilinear, spectral) turns zero-detection into
moments. The two anti-combinations are confirmed, and now with a mechanism: **for GL₁ data, scalar ζ, a long empty window and
class number one are one condition; in degree n the window is at most polylogarithmic in the conductor.**

---

## 6. M4: the φ_θ winding against the Turing deficit (done last, once S4 fixed κ)

**Gate.** At my final check, S4/memo.md had moved to bed7b9c5. Its §10.1 fixes κ = 1, CITED-READ from BG Thms 25–27, pp. 40–41,
with the sign pinned by unimodularity (S4/memo.md:819–823). So M4 is unlocked. S4 also did most of what M4 would have computed:
the difference identity (§10.2) and band-wise resonance counts (§10.3). bb re-derived the one-turn bound (REVIEW_X3 §6). I do not repeat those. I add only the comparison that
M4 names, which is a two-line consequence.

**The comparison (PROVED from S4's identity, whose logic I re-checked; the inputs are RECORD + CERTIFIED).**
- S4 §10.1–10.2 (S4/memo.md:827–834): on the axis φ_θ = φ·conj(H₋)/H₋, with H₋ a Herglotz boundary value, Im H₋ ≤ 0. So
  arg φ_θ − arg φ = −2 arg H₋ ∈ [0, 2π] along the whole axis, and |M_θ(T) − M(T)| ≤ 1 turn for every T and every θ. I re-derived
  this step: a continuous argument of a curve confined to the closed lower half-plane varies by at most π, so twice it varies by
  at most 2π.
- WALL-6 Q4's identity (X0 A20, wall6:48–51, RECORD): the Turing deficit on a band equals 2 × #off-line pairs there.
- EP5 (θ = δ_{i√5}): the off-line zeros in 0.55 < Re < 0.99 per height window are 1, 2, 4, 4, 2 on [5, 20], [20, 40], …,
  [80, 100] (S4/memo.md:869–874, TELPERION-certified there; my own box [0.55, 0.99] × [1, 40] reproduces the 3 below height 40,
  §3). So the deficits are 2, 4, 8, 8, 4: a total of 26 by height 100, growing without bound (EP5 has ≫ T off-line zeros, S4/memo.md:433,
  RECORD).
- These counts cover only 0.55 < Re < 0.99, so 26 is a lower bound.
- **Units (N4).** M counts zeros (a turn of φ is one unit of count). So the one-turn bound is |M_θ − M| ≤ 1, and band 1's deficit
  of 2 already exceeds it. The closure needs only that the cumulative deficit is unbounded, which holds.
- **So the identity "M_θ − M = Turing deficit" fails on the first band already. The φ_θ winding cannot track the deficit, since
  it is bounded by one unit while the deficit is unbounded.** S4 §10.3 shows the same thing from the resonance side: the
  excess tracks non-isotypy, not off-line zeros.

**Way around, level 1.** Weight the winding: use ∫ w(τ) d arg φ_θ with a weight w that is large near the zeros of θE. The
increment −2 d arg H₋ is concentrated at the tangencies of arg H₋ to {0, −π}, which sit exactly at the on-line zeros
(S4/memo.md:835–837). Any weight therefore samples on-line zeros only. An off-line zero leaves H₋ smooth and non-zero on the
axis: S4 computed H(0.933 + 15.668i) = 0.146 − 0.342i (S4/memo.md:860). **Fails: the axis data are on-line data.**

**Way around, level 2.** Leave the axis: count zeros of the continued H in Re s < ½ (S4's level-2 repair, S4/memo.md:880–884). S4
derives, heuristically, that such counts tend to Riemann–von Mangoldt counts in a strip, which are location-blind. **Fails
(S4's finding).**

**Verdict on M4: closed as a detector.** Per band it would need the deficit; uniformly it is bounded. That is KT46 ("uniformity =
RH") in its most direct form: the observable is bounded by one turn, so it carries no zero-location information beyond O(1). The
calibration is cheap and certified, as X0 hoped (matrix:353–354). It falsifies the "second-order visibility" claim of S4 R2.2,
consistent with S4's own §10.3.

---

## 7. Table: step / outcome / evidence / next

| step | outcome | evidence | next |
|---|---|---|---|
| 0. CT + NC identity at CM points, Λ_K = Σ_A 𝔈(z_A) | **WORKS** (PROVED; numerically exact to 3·10⁻³⁰) | `x3_identity.py` | — |
| 1a. Dominance law \|NC\| vs \|CT\|, 15 points | **WORKS**: T_dom(0.55)/2πy = 0.755–0.959 at the arithmetic points (dip-resolved) and ≤ 0.74–0.99 at the generic ones; rises toward 1 for y ≥ 1.5 | §2 table, `x3_dom_fine.out`, `x3_dom2_*.out` | the Debye turning-point constant c(σ, y) in closed form, if wanted |
| 1b. Prediction: EP5's first off-line zero near T_dom | **HOLDS for EP5, scoped**: lowest with Re ≥ 0.51 at 1.115·2πy, 3.7% above its band's T_dom = 15.105. T_dom is a lower bound (Lemma D), first off-line zero about 3–30% above its band's T_dom in 4 of 5 RH-false cases (generic points: lower bounds); not a general law (WALL-2 X1 withdrew it too) | §2 (L2) | — |
| 1c. Calibration: is the law ζ-specific? | **NO** (by design): EP5 and ℚ(√−19) agree within 1.35 on every band σ₀ ≤ 0.9; generic non-CM points obey the law; a G₅ version holds on paper (not computed) | §2 (L3), §3 | — |
| 1d. Telperion, direct | **CERTIFIED**: 0 zeros in [0.505, 3/2] × [1, 36] and [0.52, 3/2] × [1/10, 36]; 38 = 38 on-line; CT matches 38/0 | `x3_cert163*.out` | lead: WindingBoxZero emitter if a kernel form is wanted |
| 1e. Telperion, the mechanism (A1, bb's way around) | **CERTIFIED**: \|Λ_K − CT\| < \|CT\| on ∂([0.52, 3/2] × [1/10, 35.5]) for ℚ(√−163) (44 875 segments) and on ∂([0.6, 3/2] × [1, 11.9]) for EP5 (9 438); with CT's certified count 0, Rouché ⇒ zero-free through the mechanism | §3.2, `x3_a1_edge012.out`, `x3_a1_left_{a,b}.out`, `x3_a1_rouche_ep5.out` | — |
| 2a. Two-scale law for h = 1 | **WORKS** below π√d (KT17(c)); certified as a mechanism at d = 163 to 35.5 | §4.1 | — |
| 2b. d → ∞, class number one | **STOPS** at d = 163 (scan to 20 000; HBS FROM MEMORY); CT has a real zero for y > 4πe^{−γ} (U1, PROVED), so h = 1 at d ≥ 200 would force a real zero of L(s, χ_{−d}) | §4.2 S0, S0′ | — |
| 2c. Way around 1: orbit sum, all h | **FAILS (evidence; KT17(c)'s GAP stays open)**: σ_S ≤ σ_E (N5); band-best σ_S rises 0.27 → 0.665 (d ≤ 2·10⁴), median 1.4–1.56; → 1 by Siegel/Duke heuristic (FROM MEMORY) | §4.2 S1, `x3_family*.out`, `x3_h1scan.out` | — |
| 2d. Way around 2: partial / weighted orbits | **FAILS** F6: EP5 is the extreme case (certified off-line zeros) | §4.2 S2, §3 | — |
| 2e. Way around 3: many d at once; geodesic periods | **COLLAPSES**: pointwise mollification (density face); h·R ≍ √D (same obstruction) | §4.2 S3, S3′ | — |
| 2f. Way around 4: unbounded-degree towers | **OPEN**, not attempted (FROM MEMORY lead; unclear that a contractive edge exists) | §4.2 S4 | only if someone can write the GL_n constant term with a doubled edge |
| 3a. AC4/AC5: a non-scalar cuspidal construction | **COLLAPSES** for all 7 candidates (formulas FROM MEMORY); Lemma W (corrected: X ≤ (1+o(1))(log N_π)^n for n ≥ 2) and Corollary W1 (corrected: b(n) = λ(n)², window ⊆ [2, 3]) PROVED | §5 | — |
| 3b. The one non-scalar candidate (bilinear, Motohashi) | **COLLAPSES** to moments (density face); X4's territory | §5 table | X4 / M5 |
| 4. M4: φ_θ winding vs Turing deficit | **CLOSED** as a detector: \|M_θ − M\| ≤ 1 (one turn = one unit of count; S4, re-checked by me and bb) against an unbounded certified EP5 deficit (≥ 26 by height 100) | §6 | — |

**Single most promising open item: none of M3's own continuations.** M3 is now a calibrated, certified statement of Deuring's
mechanism (KT17(c), with "scalar ζ = long empty window = class number one" for GL₁ data). Rev 1's suggested next step, a
certificate of the boundary inequality itself, is done (A1, §3.2). It needed no Bessel-K, which bb's way around made clear. What
remains open is KT17(c)'s orbit GAP (§4.2 S1). Closing it negatively would need a counting estimate showing that the summed Fourier (NC)
terms of a Heegner orbit beat the oscillating sum of its constant terms (WALL-2 X1 :309–311). That is low value for RH.

### 7.1 KT placement: fold into KT17(c); no new number (item 7, rev 2)

Rev 1 proposed a new "Heegner-edge KT". **That request is withdrawn.** Its content is already KT17(c) (WALL-2 X1,
homogeneous.md §6, :380–382; KT_INDEX.md:144, RECORD): "The triangle-inequality cusp-dominance certificate holds only below
2π·(minimum height of the orbit), and its box shrinks as σ → 1/2. For single ζ-carrying points it is capped by class number one
(|D| ≤ 163; t < 34.37 at σ = 0.51); for orbits it is small in all computed cases (the general cap is a GAP)."

What X3 adds to KT17(c) (bb's table, REVIEW_X3 §7):
- exact-NC dominance heights, which are higher than the triangle certificate's;
- the certified EP5/ℚ(√−19) pair, showing the only ζ-specific step is h = 1;
- the A1 certificate of the mechanism at d = 163;
- U1 (the exact real-zero threshold 4πe^{−γ});
- for the orbit GAP: evidence (σ_S statistics, the N5 bound, a Siegel/Duke heuristic), **not a proof**;
- the escape clause, in Lemma W(iii)'s corrected form: a window longer than (conductor)^{1/2}·T in a period that is not a GL₁
  scalar multiple of ζ. It is unsatisfiable for ζ(s)L(s, π)/ζ(2s), since (log N)^n ≪ N^{1/2}.

KT75 (the positivity ceiling, Lax–Phillips reaching Re w ≥ 1) is a different mechanism, so this is not a KT75 refinement; a
cross-reference from KT75 is bb's suggestion. **The KT17 annotation has been approved by the user and is in KT_INDEX v.11.1** (KT_INDEX.md:3 and the
KT17 row :144, RECORD, md5 5f218d29): X3 folded into (c), not numbered, with KT75 cross-referenced to KT17(c).

---

## 8. Telperion statement layer (for the lead; nothing built here, no lean or lake run)

What ran: Arb winding boxes through `telperion.arb_winding` (imported from `src`, pure Python +
python-flint; it has no CLI verb, so it was imported exactly as S4's `s4_winding*.py` do), and one `telperion.cli prove`
(`x3_prove_reduced.out`). No process named lean or lake was started (checked with pgrep after the `prove` run).

```lean
import Mathlib

namespace DQ1.X3

/-- Lemma D: dominance excludes a zero.  (CT + NC = 0 forces ‖CT‖ = ‖NC‖.) -/
theorem dominance_ne_zero (a b : ℂ) (h : ‖b‖ < ‖a‖) : a + b ≠ 0 := by sorry

/-- Inert Euler factor of ζ_K(s)/ζ(2s) is exactly one (x = p^{-s}, χ(p) = -1). -/
theorem inert_factor_one (x : ℂ) (h1 : 1 - x ≠ 0) (h2 : 1 + x ≠ 0) :
    (1 - x ^ 2) / ((1 - x) * (1 + x)) = 1 := by sorry

/-- Window bound: a reduced form (|b| ≤ a ≤ c) of discriminant -d has 3a² ≤ d.
    Telperion `prove` emitted only the positivity core 0 ≤ v + 4au over ℝ (x3_prove_reduced.out); the substitution
    c = a + u, a² = b² + v, which carries the content, is not in that emitted theorem. -/
theorem reduced_form_bound (a b c d : ℤ) (ha : 0 < a) (hb : |b| ≤ a) (hac : a ≤ c)
    (hd : d = 4 * a * c - b ^ 2) : 3 * a ^ 2 ≤ d := by sorry

/-- Lemma W(i)/(ii) core (rev 2): a polynomial of degree m ≥ 2 with nonzero top coefficient
    cannot agree with 1 + X in degrees 0..m (so exactness is forced wherever K_p ≥ m_p). -/
theorem window_exactness (P : Polynomial ℂ) (m : ℕ) (hm : 2 ≤ m) (hdeg : P.natDegree = m) (hP : P ≠ 0) :
    ¬ (∀ k ≤ m, P.coeff k = (1 + Polynomial.X : Polynomial ℂ).coeff k) := by sorry

/-- Corollary W1 (rev 2, after bb's R1): the Rankin–Selberg factor (1 + x)/((1 - α²x)(1 - x)(1 - α⁻²x)) is never
    identically 1: the cubic coefficient of the denominator is -1. -/
theorem rs_no_empty_window (α : ℂ) (hα : α ≠ 0) :
    ¬ (∀ x : ℂ, (1 - α ^ 2 * x) * (1 - x) * (1 - α⁻¹ ^ 2 * x) = 1 + x) := by sorry

/-- Corollary W1, second coefficient (rev 2): b(2) = λ(2)² = 0 means α + α⁻¹ = 0; then λ(4) = α² + 1 + α⁻² = -1,
    so b(4) = λ(4)² = 1. -/
theorem rs_second_coeff (α : ℂ) (hα : α ≠ 0) (h : α + α⁻¹ = 0) :
    (α ^ 2 + 1 + α⁻¹ ^ 2) ^ 2 = 1 := by sorry

/-- Lemma D′ bookkeeping (rev 2, N-fix): N zeros in the box = `on` on-line zeros (with multiplicity) + 2·off pairs;
    certified sign changes S give S ≤ on (each sign change is an odd number of on-line zeros, ≥ 1). If N = S then there
    are no off-line pairs and on = S. The sign-change step S ≤ on itself is NOT formalised here; it is the hypothesis hS.
    (Simplicity also needs the odd-multiplicity remark, likewise not formalised.) -/
theorem no_offline_pairs (N on off S : ℕ) (hN : N = on + 2 * off) (hS : S ≤ on) (hNS : N = S) :
    off = 0 ∧ on = S := by sorry

/-- A1's Rouché step (rev 2), pointwise form used on each boundary segment: |g| < 1 with g = Λ/CT - 1 is |Λ - CT| < |CT|. -/
theorem a1_pointwise (L C : ℂ) (hC : C ≠ 0) (h : ‖L / C - 1‖ < 1) : ‖L - C‖ < ‖C‖ := by sorry

end DQ1.X3
```

Arb-trust certificates produced here (python-flint, NOT Lean kernel): `x3_cert163.out` and `x3_cert163_bc.out` (ζ_{Q(√−163)} and
CT_{√163/2} boxes and sign changes), `x3_cert_ep5.out` (EP5 against ℚ(√−19)), and `x3_a1_edge012.out`, `x3_a1_left_a.out`,
`x3_a1_left_b.out` (d = 163) and `x3_a1_rouche_ep5.out` (EP5) (A1 boundary inequality and CT count; reruns printing the
margin 1 − worst: `*_margin.out`, §3.2). bb checked all six rev-1 statements as TRUE as written; rev 2
restates the two that encoded R1's slip, and makes no_offline_pairs carry its sign-change hypothesis explicitly. They are inputs to a leanlock build only through the existing
WindingBoxZero emitter, which is the lead's call.

---

## 9. What is not new

- **The mechanism is Deuring's** (1933: an off-line zero of ζ forces h(−d) ≥ 2 for large d) **and Heilbronn's**, run through
  the Chowla–Selberg Fourier expansion (all FROM MEMORY, framing only). X0 said so (matrix:317–318, :626, and M12 at :519–527,
  "dominated").
- **WALL-2 X1 §3.3 already has it, quantified, and KT17(c) records it** (homogeneous.md:233–321, :380–382; KT_INDEX.md:144;
  RECORD; N6). That includes:
  - the triangle-inequality certificate, its 2πy envelope, and box(σ) ≈ 2πy − O(log 1/(σ − ½));
  - the h = 1 cap (t < 34.37 at σ = 0.51);
  - the orbit cap as a GAP;
  - the Arb-lowest zeros of EP5 and EPQ2 with Re ≥ 0.51;
  - the withdrawal of "the first off-line zero sits just above 2π·Im z".

  I had not cited it in rev 1. **New in X3 relative to it:**
  - exact-NC dominance (higher heights), dip-resolved at seven arithmetic points;
  - fifteen points, including eight non-CM ones;
  - the d = 163 direct zero certificate and the A1 certificate of the mechanism;
  - the certified EP5/ℚ(√−19) pair;
  - U1's exact threshold, bb's;
  - σ_S statistics and the N5 bound for the orbit GAP;
  - Lemma W/W1;
  - M4.
- **Zeros of Epstein zeta functions and of the constant term:** Lagarias–Suzuki / Ki / Hejhal / Bombieri–Hejhal (FROM MEMORY,
  not read); Bétermin–Šamaj–Travěnec 2110.09368 (CITED-READ: off-critical zeros born from critical edge zeros; the real zeros
  for ∆ > 7.0555; equidistant critical zeros as ∆ → ∞). The CT-only approximation of their Remark 3.10 is our CT_y. U1 (bb) is
  the elementary proof of their threshold for the constant term.
- **"Inert Euler factors are 1", "ζ_K/ζ(2s) has an empty window for h = 1", Rabinowitsch:** classical. The "mollifier" reading
  (§1, §5) is framing.
- **The φ_θ identity and the resonance counts** are S4's (§10–11). §6 adds only the deficit comparison.
- **The factorisation tautology for the d-family** (ζ as a common scalar) is S4 O2‴. §4 S3 and §5 add the mollifier reading.
- **Rankin–Selberg = ζ(s)L(s, sym²)**, the triple-product and Eisenstein-product formulas, Motohashi: classical (FROM MEMORY).
  Lemma W and Corollary W1 are elementary. Their rev-2 forms are bb's corrections (R1, R2), re-checked by me.

## 10. Not established

- Every dominance number in §2 is a float grid statement. For the arithmetic points it is dip-resolved (dt = 0.005, no Bessel).
  The generic points' values come from the rev-1 dt = 0.1 Bessel grid and are upper estimates. Only §3's boxes and A1's
  boundaries are certified.
- The lowest-off-line-zero search is coarse (start points 0.55 ≤ Re ≤ 0.95, accepted for Re ≥ 0.53). "None found" is not a
  certificate, and "RH-false" for the generic points is COMPUTED (Newton).
- σ_S(d) is a proxy. It ignores the y^{1−s} terms, NC and the variation of |ζ(2s)|, and differs from the measured σ_c by up to
  about 0.5 (d = 907). Its upper bound σ_E is rigorous (N5); the asymptotic σ_S → 1 rests on Siegel and Duke (FROM MEMORY). The
  data are consistent with it and do not prove it; KT17(c)'s orbit GAP stays open.
- The Debye-asymptotics explanation of the 2πy envelope is FROM MEMORY. A1 certifies the dominance fact, not that explanation.
- The non-arithmetic (G₅) calibration is by derivation only (as in S4 §11.3).
- The §5 candidate formulas are FROM MEMORY (bb did not check them).
- `x3_cert163.out` came from the version of `x3_cert163.py` before the one-line sign-change fix. Its part-A boxes and part-B
  winding count are unaffected (that code path did not change), and parts B/C were rerun by `x3_cert163_bc.py`.
- `x3_a1_rouche.py` first crashed on flint's series-division error ("leading term in denominator is not nonzero") on wide
  initial segments. The fix (catch it and bisect) is in the file used for both recorded runs. The first T = 36 run for d = 163
  was stopped by me, and a one-job T = 35.5 run hit the 30-minute alarm (§3.2); neither left output, and both empty .out
  files were deleted. The recorded d = 163 certificate is the nine split jobs.

## 11. Files (all in dq1/X3/; md5)

| file | md5 |
|---|---|
| x3_identity.py | 9ee8a83cbbe690c38f70514d081590c7 |
| x3_dominance.py / x3_dominance_a.out (mpmath, d = 163) | 075571248177ebf040a6921b882948f5 / 01508bbab3848793eebc4ab0f427f373 |
| x3_dom2.py | e6e71e9a1658f2836af9b468f5e7dc7c |
| x3_dom2_cm.out / x3_dom2_gen.out | 90a601322feaea6bc0d6cedbc946880f / 9e89d616a18db8a2cb3d9fb277219f64 |
| x3_dom2_gen_partial_dt005.out (y = 1.5) | 78d77512c25b7f8a35e548dfba3e7f17 |
| x3_dom2_*.INVALID_flint_bessel.out | superseded, not used |
| x3_cert163.py / .out | ded6bc0d0dcc85011e947ea5bfe38f95 / 19aaa3907ebb8dd6754b376f08debb10 |
| x3_cert163_bc.py / .out | a4fbdaa89d4aa16fc4dd338f9fc7495e / 563db11ef6121dd8ae04243582a9023e |
| x3_cert_ep5.py / .out | 0b1b7859f77134623599603bbdb7ab87 / 6a48454974815b3eb8b469c6faeeacc3 |
| x3_family.py / .out | 65b5320bc9cc0e83eed566eab3f4a1d8 / 0df9d9af90a415756138e195abf6a9aa |
| x3_family_coarse.py / .out | 59a8930fee214ed90d40629dd0a561ba / 32a4d577c973986fdcdd335f05e57088 |
| x3_h1scan.py / .out | 355e9a06fab803e839a5a1ec882b5563 / 5741a99c1be9ba1187db75e9087e37b5 |
| x3_prove_reduced.out (Telperion `prove`) | ab1c56c2e442823d85674dfa90ae31f3 |
| **rev 2:** x3_dom_fine.py / .out (dip-resolved, no Bessel) | 92fec5911a611f99709bf7f7ba3028cc / e91e1e36ecbeeae6f8a367827ab7c0b7 |
| x3_a1_rouche.py (A1: g, segment test; EP5 run) | 7bcbb44cf49fc238d9adbbcb4df60357 (as run in rev 2; rev 2.1 changed only its print line, below) |
| x3_a1_rouche_ep5.out | db7d32f0e9e9f258989da1d9261a70d6 |
| x3_a1_edges.py / x3_a1_edge012.out (d = 163, edges 0–2; script md5 as run in rev 2) | 331a43f2f2955b1780bb322b7424b65c / 9cdb2aa82b00e94c38c85da2fe386dbc |
| x3_a1_left.py / x3_a1_left_a.out, x3_a1_left_b.out (d = 163, left edge; script md5 as run in rev 2) | 14dbde802101be4d9123e0892103506e / b43be6ab5fe88962080303b1107012c9, dca0ca3f3575d608a4d9b5d08825d52e |
| memo_d373fe03.md (rev 1, pre-edit copy) | d373fe0346b56a4b4a52e95cc547d63c |
| memo_553d7109.md (rev 2, pre-edit copy of rev 2.1) | 553d71099d703b9bebe75309f877e8af |
| **rev 2.1 (N-d):** x3_a1_left.py, x3_a1_edges.py, x3_a1_rouche.py now print 1 − worst | 6cf7cdc1dd8fcdf6afa569c130c7425b, 7093068b81a551900701cc5ce148f868, 7b7af3fd1ac501c42fdc237aa44a41aa |
| x3_a1_left_a_margin.out, x3_a1_left_b_margin.out, x3_a1_edge012_margin.out, x3_a1_rouche_ep5_margin.out (reruns; same segment counts as the rev-2 runs) | 8c55ebee1e0ee0c5b3a6438577145bad, 7fda00a83918d19346d7a28807999459, 0cafbd082e97574101dfbbae8d5640a7, 6d41606448ad06afd56883064829e305 |

Compute: every job on one core, with at most 2 concurrent, each under 30 minutes (perl alarm 1780 s). Nothing ran lean or lake.
No git. Nothing was written outside X3/.

conjecture1_proved = False. AI work; bb's review is an AI review, not an operator read-back.
