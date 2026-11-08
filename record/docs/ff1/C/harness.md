# FF-1 / track C: the calibration harness for KT-FF1 (curves, and the Telperion fakes)

2026-10-17. Round FF-1 (lead: session e4), track C as written in `ff1/PLAN.md` (md5 0b7bd730 at opening). One
agent, one session. **Revision 3** after bb's review `[auditor's tree]/review_ff1/REVIEW_C.md` (md5 339ac578; AI review, NOT an
operator read-back; C1–C6 binding, all applied, section rev3 at the end). Pre-edit copies `out/*_pre_rev3.*`. **conjecture1_proved = False. Nothing here is progress on RH.** This memo builds and
documents the numbers that KT-FF1 items 1 and 2 are checked on; it proves nothing about ζ.

Labels: **EXACT** (integer or rational arithmetic, no rounding anywhere; stronger than Arb), **ARB** (python-flint ball
arithmetic or a cited Arb certificate; not a kernel check), **COMPUTED** (float64, script named), **DERIVED** (float64
evaluation of a finite sum whose omitted tails are bounded in the text), **PROVED** (argued here, elementary),
**CITED-READ** (I read the source in this session), **CITED-SECOND** (through a memo that read it), **FROM MEMORY**.

Scripts (python3 3.9, mpmath 1.3, python-flint 0.6.0, numpy, scipy, sympy; one process, BLAS pinned to one thread):

| file | does | time | writes |
|---|---|---|---|
| `curves.py` | item 1: point counts, zeta numerators, RH on the circle, Weil and BS bounds | 3 s | `out/curves.json`, `out/curves.txt` |
| `fakes.py` | item 2: ψ_F − r x for DH, EP5, TW_raw (and ζ as control; EPQ2 zero side only), sharp and smoothed, per side (both / upper / lower), first-failure tables | 12 s | `out/fakes.json`, `out/fakes.txt`, `out/grid_S_*.npy` (signed), `out/grid_D_*.npy`, `out/grid_log10x.npy` |
| `candidate.py` | runs a candidate's conclusions through both tables (section 1); `--side both|upper|lower`; `--selftest` = bb's C2 regression example | 10 s | stdout |

External inputs, all read-only: `wall2/H/harness.py` (Dirichlet coefficients of DH and EP5 and the complete zero
lists to T = 2000), `wall6/Q4/out/run_DH2000.txt` (the ARB band accounting of DH's zeros to 2000),
`external/berzai_dh/` (the DH census), `telperion/src/telperion/fakes_library.py`
(ingredient table and certified boxes), `wall6/Q1/dictionary.md` (the fakes dictionary),
`[auditor's tree]/q2_funcfield/carlitz.py` (read; the Carlitz curve code here is independent of it, see section 2.3).

---

## 0. The short version

**Curves (item 1).** Seven harness curves over F_2, F_3, F_5, F_7 of genus 0, 1, 1, 2, 2, 3, 9, 19: P^1, two elliptic
curves, the genus-2 curve G2F5 of the brief, and four Carlitz P-torsion curves X_P. For each: N_n for n up to 14–40 (EXACT),
the zeta numerator L(T) with its functional equation (EXACT), RH for L both EXACT (Sturm count on the real Weil polynomial)
and ARB (certified root balls), and Weil's |N_m − q^m − 1| ≤ 2g q^{m/2} and Bombieri–Stepanov's (2g+1) q^{m/2} on every
extension F_{q^m}, 156 (curve, extension) pairs, 62 of them in BS's regime q^m a square > (g+1)^4: all hold (EXACT)
(142 / 57 before the v2 addition of G2F3; the FF fake of section v2 is a separate negative control, not counted here).
**G2F5: N = 3, 31, 117, 619 confirmed**; L = 1 − 3T + 7T² − 15T³ + 25T⁴. The Carlitz curves are done by two independent
exact routes (character sums in Z[ζ_N] and Frobenius splitting counts) that agree, with the Riemann–Hurwitz genus equal
to deg L / 2.

**Fakes (item 2).** For DH (entire, r = 0), EP5 and EPQ2 (simple pole, r = 1) the transcribed BS conclusion
|ψ_F(x) − r x| ≤ (2 g(x) + 1)√x is false for every g = e^{o(log x)} (PROVED, Landau), and quantitatively, **by side**
(both: |ψ_F − r x| > B; upper: ψ_F − r x > B, the Stepanov side of v2 item 2; lower: ψ_F − r x < −B). "Sharp" is the first
integer x > 11 at which the sharp ψ_F violates the bound (COMPUTED, DH/EP5 to 1e6, TW to 1e7). "Proved by" is x_w·e^{0.17},
the only thing the window lemma proves: the sharp ψ_F violates the bound somewhere in [x_w e^{−0.17}, x_w e^{0.17}], x_w the
first grid point where the smoothed zero side exceeds the margin (DH: DERIVED; EP5: COMPUTED, its zero list is complete
only by a float argument principle). The smoothed first-failure points themselves are in `out/fakes.json` and are NOT upper
bounds on anything (C4).

| g(x) | DH sharp: both / upper / lower | DH proved by: both / upper / lower | EP5 sharp: both / upper / lower | EP5 proved by: both / upper / lower | TW sharp: both / upper / lower; sharp by (Büthe) |
|---|---|---|---|---|---|
| 0 (Spec Z-bar) | 179 / 1092 / 179 | 1.72e4 / 1.72e4 / 2.79e4 | 14 / 14 / 40 | 147 / 396 / 147 | 12 / 12 / 3241; 6.8e5 |
| 1 (one orbit C_p) | 93 916 / 141 048 / 93 916 | 1.31e7 / 2.28e7 / 1.31e7 | 126 / 756 / 126 | 151 / 899 / 151 | 73 / 73 / 18 989; 9.2e5 |
| 2 (G2F5) | 847 049 / none / 847 049 | 9.86e7 / 9.86e7 / 1.37e8 | 756 / 756 / 4536 | 1.40e3 / 1.40e3 / 5.47e3 | 6397 / 6397 / 46 943; 1.2e6 |
| log x | none / none / none | 2.92e11 / 2.92e11 / 3.77e11 | 16 121 / 63 504 / 16 121 | 1.14e5 / 1.14e5 / 2.28e5 | 5.04e6 / 5.04e6 / 6.24e6; 1.7e7 |
| log² x/(16π) (Schoenfeld) | none / none / none | 1.86e10 / 2.79e10 / 1.86e10 | 21 / 21 / 84 | 149 / 899 / 149 | 12 / 12 / 73 348; 2.0e6 |
| e^{√log x} | none / none / none | 1.03e15 / 1.08e15 / 1.03e15 | none | 2.38e6 / 6.34e6 / 2.38e6 | none; 1.4e9 |
| π(x) (union of orbits) | none ≤ 1e6 (nothing excluded beyond) | — | none ≤ 1e6 | — | none ≤ 1e7 |

EPQ2 (zero side only, unvalidated, COMPUTED): its zero at 2.0794 + 7.6289i (|ρ| = 7.9; dictionary §3.1 "a zero at σ ≈ 2.08";
max Re on the complete list 2.1416) makes |ψ_w − x e^{h²/2}| ≍ x^{2.08}/7.9, so every g in the table, on every side, fails
from the first grid point x = 100 (window valid to 1.7e24 with A = 3), and so does g = π(x), whose bound is only ≍ x^{3/2}/log x.

Growth exponents of max |ψ_F − r x|: ζ 0.497 (sharp, to 1e7) and 0.50 (smoothed, to 1e30, envelope ≤ 0.58√x); DH 0.72
(sharp, to 1e6; still rising), 0.74 then 0.83 (smoothed, 1e4–1e10 and 1e10–1e29, with the h = 0.01 Gaussian weights; the
census maximum σ = 0.89775 at t = 2442.53 is above T = 2000 and not in these sums, v2.3); EP5 0.86 (sharp) and 0.92–0.94
(smoothed; first off-line zero in the ARB box at 0.93297 + 15.668i); TW 0.87 (sharp; ρ0 = 0.85 + 14.1347i). The smoothed
explicit formula is validated prime-side against zero-side to 1.7e−7 absolute at x ≤ 5e5 (ζ: 5e−9); EPQ2 is not validated.

**Axiom each fake breaks (dictionary.md §3.1; CORE.md closure rule):** DH and EP5 break the **Euler product** (DH:
a(2)a(3) = −κ² ≠ a(6) = 1; EP5: a(1) = 2, not multiplicative) and keep the Γ-functional equation, continuation and growth;
TW_raw breaks the **functional equation and continuation** (ARB: TW(1 − ρ̄0) ≠ 0) and keeps a formal Euler product over the
primes. So a BS transcription M that fails on DH and EP5 at a step using only the functional equation, continuation or
growth is blind to the axiom that matters (KT54); its failing step must be one that uses the Euler product, i.e. that ζ's
prime measure is a positive integer comb on the arithmetic set and that ψ counts something.

**ζ cannot show the genus.** Büthe: |ψ(x) − x| ≤ 0.94√x for 11 < x ≤ 1e19 (CITED-SECOND via BS_TEMPLATE); here max
|ψ(x) − x|/√x = 0.852 on (11, 1e7] (COMPUTED). The genus-0 conclusion holds for ζ to 1e19 with room to spare, and the
smoothed envelope stays below 0.58√x on the whole grid to 1e30: no computation on ζ distinguishes any g(x) ≥ 0 from any
other, nor the fakes' failure mode from Littlewood's eventual Ω(√x log log log x). The harness separates ζ from the fakes
only through the fakes' off-line zeros, never through ζ's own numbers.

---

## 1. How another track runs a candidate through the harness

A candidate mechanism M supplies two conclusions, and `candidate.py` checks both against the stored data:

```sh
cd ff1/C
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
# Bombieri-Stepanov as written (regime q square > (g+1)^4) and the Schoenfeld genus window
python3 candidate.py --curve-bound "(2*g+1)*sqrt(q)" --curve-regime "is_square(q) and q > (g+1)**4" --genus "log(x)**2/(16*pi)"
# Weil's bound and a sub-exponential genus
python3 candidate.py --curve-bound "2*g*sqrt(q)" --genus "exp(sqrt(log(x)))"
# an arbitrary conclusion for psi
python3 candidate.py --curve-bound "2*g*sqrt(q)" --psi-bound "0.94*sqrt(x)"
```

- **Item 1 (curves).** `--curve-bound` is an expression in g and q bounding |N_1(X/F_q) − q − 1|; `--curve-regime` restricts
  the claim. The tool checks it against the EXACT a_m = N_m − q^m − 1 of all curves and extensions (`out/curves.json`,
  156 pairs, m ≤ 14 or ≤ 2g + 2) and reports PASS/FAIL with the failing rows, then the v2 negative control (next bullet).
  A mechanism that "reproduces Weil" must PASS
  with `2*g*sqrt(q)`; one that reproduces BS must PASS with `(2*g+1)*sqrt(q)` in BS's regime. (Test: `g*sqrt(q)` FAILS at
  E_F5, q = 5, |a_1| = 3 > 2.236.)
- **Item 2 (fakes).** `--genus g(x)` gives the conclusion |ψ_F(x) − r x| ≤ (2g(x) + 1)√x; `--psi-bound B(x)` gives an
  arbitrary conclusion; `--side both|upper|lower` picks |ψ_F − r x| > B, ψ_F − r x > B (the Stepanov side) or ψ_F − r x < −B.
  For DH, EP5, EPQ2 (zero side only), TW_raw and ζ (control) the tool reports the first x > 11 where the sharp ψ_F violates
  the conclusion (to 1e6 / 1e7), the first grid x where the smoothed ψ_w violates it (to 1e30), and the first grid x where
  the window lemma of §3.3 forces a sharp violation in [x e^{−0.17}, x e^{0.17}]. **Window-lemma hypothesis (C2):** the
  lemma needs the supremum of B over the window; the tool computes that supremum on a 41-point log sub-grid of each window,
  which is exact for non-decreasing B and a lower estimate otherwise; when B is not non-decreasing on the grid the tool says
  so and the "sharp-in-window" column is indicative, not proved. The TW bracket is gated the same way (the signal minus the
  Büthe remainder must exceed the supremum of B over the whole 1.56× bracket). `python3 candidate.py --selftest` runs bb's
  example g = max(0, 8(6 − log x)) on EP5: the old margin B(x e^{0.17}) claimed a false EP5 window at 296 (no sharp failure
  in [250, 351]); the supremum margin claims 439 → [370, 520], which contains the true first failure 401. The verdict line
  says whether the conclusion is FALSE for DH and EP5 (then M must break on them and the breaking step has to be named,
  using the Euler product in the Addendum 6 E1 sense) or NOT falsified in range (then by Landau the conclusion is not
  o(x^{β_max}) with β_max ≥ 0.8085 for DH and ≥ 1.011 for EP5, both ARB boxes, so it carries no RH-type information; or M
  proves something false: check by hand). The tool does not locate M's failing step; that is A's and B's job.
- **Negative control (v2 K3, C5).** For each `--curve-bound`, the tool checks the FF fake on its 18 computed BS-regime pairs
  (m = 6, 8, …, 40). If the bound fails on one of them the control is satisfied (BS and Weil: 17/18, all but m = 6). If it
  holds on all of them the tool reports **UNDECIDED**, not FAIL: a bound C√(q^m) with C ≥ |a_40|/3^20 = 6.6e6 holds on every
  computed pair and still fails on FF eventually (|α| = 2.6145 > √3); only a bound that holds on FF for all m provably does
  not use the curve, and a numerical test cannot supply the named step v2 asks for (bb N3).
- **Adding a curve.** `curves.py`: for a hyperelliptic y² = f(x) over F_p (p odd, f monic of odd degree) add a line to
  `main()` with the coefficient list and n_bf; for a Carlitz curve add (p, P, n_bf) to `carlitz_specs`. Everything else
  (L, FE, RH, bounds) is automatic. Adding a fake needs its Dirichlet coefficients and a complete zero list to some T in the
  `wall2/H` format.

---

## 2. Curves (KT-FF1 item 1)

### 2.1 Method (all EXACT)

- **Point counts.** F_{p^n} is built from a primitive polynomial (found by irreducibility + order test in python-flint
  `nmod_poly`), with exp/log tables; y² = f(x) is counted as q^n + 1 + Σ_x χ(f(x)), χ the quadratic character, one point at
  infinity (f monic of odd degree). Integers throughout.
- **Zeta numerator.** L(T) = Σ c_k T^k from N_1..N_g by Newton's identities (power sums s_n = q^n + 1 − N_n), c_{2g−k} =
  q^{g−k} c_k by the functional equation. The brute-force N_{g+1}, …, N_{n_bf} then test the FE half independently (every
  curve passes). N_n for larger n are derived from L.
- **RH on the circle.** The proof is EXACT: the real Weil polynomial h(y) = c_g + Σ_{i<g} c_i T_{g−i}(y), T_k(y) = X^k + (q/X)^k,
  has all its roots real in [−2√q, 2√q] iff H(w) = (−1)^g h(√w) h(−√w) has all its roots in [0, 4q]; Sturm count on each
  square-free factor with integer end-points (sympy `count_roots`). The ARB column is a consistency check only (bb N8):
  python-flint `fmpz_poly.complex_roots` gives certified balls for the roots 1/α_i of L and each |1/root|² ball contains q,
  which is consistent with |α| = √q but does not certify equality.
- **Bounds.** For every m ≤ m_max: a_m = N_m − q^m − 1 (exact), a_m² ≤ 4g² q^m (Weil), a_m² ≤ (2g+1)² q^m (two-sided BS)
  and the one-sided Stepanov upper bound a_m ≤ (2g+1) q^{m/2} (v2 item 1's form; bb N10; column `stepanov_upper_ok`), with
  the flag "q^m a square and q^m > (g+1)^4" (BS's hypothesis; Bombieri, Séminaire Bourbaki 430, CITED-SECOND via
  BS_TEMPLATE). All hold on every curve.

### 2.2 The curve table

| curve | q | g | L(T) | N_1..N_6 (EXACT) | RH (EXACT / ARB) | Weil, BS (142 pairs) | BS-regime m |
|---|---|---|---|---|---|---|---|
| P1_F5 | 5 | 0 | 1 | 6, 26, 126, 626, 3126, 15626 | — | hold, a_m = 0 | all even m |
| E_F5: y² = x³ + x + 1 | 5 | 1 | 1 + 3T + 5T² | 9, 27, 108, 675, 3069, 15552 | yes / yes | hold | 2, 4, …, 14 |
| E_F7: y² = x³ + x + 1 | 7 | 1 | 1 − 3T + 7T² | 5, 55, 380, 2475, 16775, 117040 | yes / yes | hold | 2, 4, …, 14 |
| **G2F5**: y² = x⁵ + x³ + 3x + 2 | 5 | 2 | 1 − 3T + 7T² − 15T³ + 25T⁴ | **3, 31, 117, 619**, 3318, 15991 | yes / yes | hold | 4, 6, …, 14 |
| G2F3: y² = x⁵ + x⁴ + x³ + x² + x (v2, pair of the FF fake) | 3 | 2 | 1 − 2T + 6T² − 6T³ + 9T⁴ | 2, 18, 38, 78, 242, 738 | yes / yes | hold | 6, 8, …, 14 |
| *FF fake (v2 negative control, not a curve)* | 3 | "2" | 1 − 2T + 9T² − 6T³ + 9T⁴ | 2, 24, 56, 36, 2, 702 | **no / no** (|α| = 2.6145) | **fail** at m = 8, 10, 12, 14 in regime | — |
| Carlitz X_P, P = T² + 1 | 3 | 2 | 1 − 2T² + 9T⁴ | 4, 6, 28, 110, 244, 822 | yes / yes | hold | 6, 8, …, 14 |
| Carlitz X_P, P = T³ + T + 1 | 2 | 3 | 1 + 4T + 9T² + 15T³ + 18T⁴ + 16T⁵ + 8T⁶ | 7, 7, 10, 7, 42, 52 | yes / yes | hold | 10, 12, 14 |
| Carlitz X_P, P = T² + 2 | 5 | 9 | 1 + 15T² + 16T³ + 162T⁴ + … + 1953125T¹⁸ | 6, 56, 174, 824, 2886, 14648 | yes / yes | hold | 6, 8, …, 20 |
| Carlitz X_P, P = T³ − T + 1 | 3 | 19 | 1 + 9T + 42T² + … + 1162261467T³⁸ | 13, 13, 94, 13, 403, 718 | yes / yes | hold | 12, 14, …, 40 |

Brute-force counts reach n = 7 (F_5), 6 (F_7), 8 (P^1, G2F3); Carlitz splitting counts reach n = 10, 14, 7, 10. For G2F5
the brute-force N_5 = 3318, N_6 = 15991, N_7 = 77997 agree with the FE-derived half of L (independent check). In BS's regime
the sharpest G2F5 instance is m = 4: |619 − 626| = 7 ≤ 4·25 = 100 (Weil) ≤ 5·25 = 125 (BS); the bound is loose there, as the
regime demands. The largest Weil ratios |a_m| / (2g q^{m/2}) over the computed m (bb N4, corrected): E_F5 0.980 (m = 4),
**E_F7 0.9998 (m = 13)**, G2F5 0.959 (m = 11), G2F3 0.996 (m = 10), Carlitz g = 2 0.992 (m = 10), Carlitz g = 3, 9, 19 0.57,
0.58, 0.62; none reaches 1, several come within 1 % of Weil's bound. Nine curves, 156 pairs, 62 in BS's regime. Full rows:
`out/curves.txt`, `out/curves.json` (`weil_bs`).

### 2.3 The Carlitz curves, two exact routes

X_P is the curve of the P-torsion field K_P = F_q(T)(λ), C_P(λ) = 0, of the Carlitz module C_T(X) = TX + X^q over
A = F_q[T], P monic irreducible of degree d, Gal(K_P/K) = (A/P)^* of order N = q^d − 1 (Hayes 1974, FROM MEMORY for the
attribution; the facts used are standard and re-derived below).

- **Genus (Riemann–Hurwitz, tame).** P is totally ramified (e = N, one place of degree d), ∞ has e = q − 1 and splits
  into N/(q−1) places of degree 1, everything else is unramified; so 2g − 2 = −2N + d(N − 1) + N(q − 2)/(q − 1), giving
  g = 2, 3, 9, 19 for the four curves. deg L = 2g in every case (the character-sum route below has degree
  #odd·(d−1) + #even_nontrivial·(d−2), which agrees).
- **Route (a), character sums (EXACT in Z[ζ_N]).** ζ_{X_P}(u) = (1 − qu)^{−1}(1 − u)^{−N/(q−1)} ∏_{χ ≠ 1} L(u, χ) with
  L(u, χ) = Σ_{n<d} u^n Σ_{a monic, deg a = n} χ(a) (the sums vanish for n ≥ d), hence L_X(u) =
  (1 − u)^{1 − N/(q−1)} ∏_{χ≠1} L(u, χ); the even characters (trivial on F_q^*, there are N/(q−1) − 1 nontrivial ones)
  supply exactly the (1 − u) factors. The product is formed in Z[x]/(x^N − 1), reduced modulo the N-th cyclotomic
  polynomial (python-flint `fmpz_poly.cyclotomic`), where every coefficient is a rational integer, and divided exactly by
  (1 − u)^{N/(q−1) − 1}.
- **Route (b), Frobenius splitting counts (EXACT).** N_n = Σ_{places w, deg w | n} deg w = N/(q−1) + d·[d | n] +
  N Σ_{Q ≠ P monic irreducible, deg Q · ord_P(Q) | n} deg Q, with ord_P(Q) the order of Q in (A/P)^* (from a discrete-log
  table). Enumerating the monic irreducibles of degree ≤ n_bf over F_q.
- **Agreement.** The two routes are fully independent only for g = 2 (P = T² + 1 over F_3) and g = 3 (P = T³ + T + 1 over
  F_2), where n_bf ≥ 2g and the L-polynomial computed from the splitting counts by Newton + FE equals the character-sum
  product coefficient by coefficient (bb N7). For the g = 9 and g = 19 curves L is the exact character product and the
  splitting counts N_1..N_7 and N_1..N_10 are 7 and 10 independent integer identities checked against it, not a second
  derivation of L. RH for all four L is EXACT and ARB.
- `carlitz.py` (e9, read) builds C_M(X) and the cyclotomic Ψ_M(X) symbolically; it was not needed here (the plane model
  Ψ_P(X) = 0 is not a smooth model, so its point counts are not those of X_P) and nothing was copied from it.

### 2.4 What item 1 asks beyond the harness

Item 1 wants M to *yield* Weil's or BS's bound through its own steps and to name the positivity step. The harness supplies
the targets (the exact a_m and the EXACT RH on the circle) and the objects on which A's explicit auxiliary function can be
checked (the point counts over F_{q^m} and the places above ∞ and P for the Carlitz curves); it cannot check the steps.

---

## 3. Fakes (KT-FF1 item 2)

### 3.1 Objects and definitions

−F'/F(s) = Σ Λ_F(n) n^{−s}; ψ_F(x) = Σ_{n ≤ x} Λ_F(n); r = residue of −F'/F at s = 1 (1 if F has a simple pole there, 0 if
F is entire there). The transcribed BS conclusion is |ψ_F(x) − r x| ≤ (2g(x) + 1)√x.

| object | definition | r | Λ_F computed as | source of the zero list to T = 2000 |
|---|---|---|---|---|
| ζ | — | 1 | sieve to 1e7 | wall2/H: 1517 on-line = N(2000) |
| DH | Σ c(n) n^{−s}, c = (1, κ, −κ, −1, 0) mod 5, κ = (√(10 − 2√5) − 2)/(√5 − 1) | 0 | Dirichlet inversion of c to 1e6 | wall2/H: 1861 on-line + 84 off-line pairs = 2029 = N(2000); **ARB band accounting (Q4 `run_DH2000.txt`: "exact accounting in every band: True")**; the 84 off-line boxes ARB (Q4 certs) |
| EP5 | ζ(s)L(s, χ_{−20}) + L(s, χ_{−4})L(s, χ_5) = Σ r_Q(n) n^{−s}, Q = m² + 5n², a(1) = 2 | 1 | Dirichlet inversion of r_Q to 1e6 | wall2/H: 2923 on-line + 532 off-line pairs = 3987 = N(2000) (float argument principle) |
| TW_raw | ζ(s)/(ζ(s + 1 − ρ0) ζ(s + 1 − ρ̄0)), ρ0 = 0.85 + 14.134725141734693 i | 1 | closed form Λ(n)(1 − 2n^{−0.15} cos(γ0 log n)) to 1e7 | not needed (section 3.5) |
| EPQ2 | ζ(s)L(s, χ_{−20}) − L(s, χ_{−4})L(s, χ_5) = Σ r_Q(n) n^{−s}, Q = 2m² + 2mn + 3n², **a(1) = 0**, a(2) = 2 | 1 | **not computed**: Λ_F lives on the semigroup log(m/2^j) (the Dirichlet inversion on ℕ needs a(1) ≠ 0); zero side only | wall2/H: 2667 on-line + 439 off-line pairs = 3545 = N(2000) (float argument principle) |

Spot checks (COMPUTED, mpmath 30 digits): |DH(0.808517182457 + 85.699348485378i)| = 6.9e−13, |EP5(0.932969697485 +
15.668249531278i)| = 2.4e−12, DH(0) = 0.65682, EP5(0) = −1, C_0 := −F'/F(0) = −0.651765 (DH), −1.334146 (EP5), −log 2π (ζ).

An incidental observation, as data: for the fakes max_{n ≤ 1e6} |Λ_F(n)| is 2098 (DH, at n = 904176) and 41476 (EP5, at
730296), against log n ≤ 13.8 for ζ. The Euler-product consequences in the Addendum 6 E1 sense are prime-power support,
Λ_F ≥ 0 and integrality; the witnesses against them on the prime side are Λ_DH(6) ≠ 0 (6 is not a prime power), Λ_DH(3) =
−κ log 3 < 0, and κ irrational. The *size* of Λ_F(n) is a different axiom (Ramanujan, which is G's and not an Euler-product
consequence), so the 2098 is recorded only as the prime-side face of the poles of −F'/F at β up to 0.8695 and 1.011 below
height 2000, not as a witness for item 2 (C1).

### 3.2 The general statement and the sharp scans (PROVED; COMPUTED)

**Lemma (Landau; dictionary.md Prop 2(a)).** If |ψ_F(x) − r x| ≤ C x^{1/2 + ε} for all large x, then −F'/F(s) − r/(s − 1) is
holomorphic on Re s > 1/2 + ε (partial summation), so F has no zero there. DH has a zero at 0.8085 + 85.70i and EP5 at
0.93297 + 15.668i (both ARB), so for them the conclusion fails for every g with (2g(x) + 1)√x ≤ x^{0.8085 − δ}, in
particular for every g = e^{o(log x)}. For TW the zero is ρ0 (ARB) at β0 = 0.85. **This is the whole mathematical
content; everything below is the quantitative version.**

Sharp scans (`fakes.py` part A; COMPUTED, float64; first failing x > 11, since the asymptotic bound is also violated at a few
x ≤ 11 for trivial reasons, 5 such x for ζ at g = 0): see the table in §0. Dyadic maxima of |ψ_F − r x|/√Y over
Y ∈ [2^k, 2^{k+1}): ζ stays in 0.68–0.96 to 2^23; DH climbs 1.7, 2.3, 2.3, 2.4, 2.8, 3.7, 3.7, 5.0 for k = 11..18; EP5
climbs 11.5 → 85 over the same k; TW climbs 11 → 52 over k = 15..22. Fitted exponents over the last six blocks: ζ 0.497,
DH 0.723, EP5 0.860, TW 0.869. DH's sharp exponent at 1e6 is still well below 0.8085 because the leading zero enters with
weight 2/|ρ| = 2/85.7 and the 1861 on-line zeros contribute O(√x) with a larger constant; the smoothed computation shows the
approach to 0.83 by 1e29. (The dictionary's §2.1 table, from n ≤ 2e5, had 0.66–0.68 for DH and 0.86 for EP5: consistent.)

### 3.3 The smoothed ψ_w and the window lemma

**Definition.** ψ_w(x) := E[ψ_F(x e^V)], V ~ N(0, h²), h = 0.01: a Gaussian average over a 1 % window in log x. On the prime
side ψ_w(x) = Σ_n Λ_F(n) Φ((log x − log n)/h), Φ the normal CDF. On the zero side, averaging the explicit formula
ψ_F(y) = r y − Σ_ρ y^ρ/ρ + C_0 + (trivial zeros) gives

  ψ_w(x) = r x e^{h²/2} − Σ_ρ (x^ρ/ρ) e^{h²ρ²/2} + C_0 + (artanh(1/x) for DH; −log(1 − 1/x) for EP5; −½ log(1 − x^{−2}) for ζ),

up to terms of size e^{−(log(x/2))²/(2h²)} from y < 2 (negligible for x ≥ 100) and O(h²/x) in the trivial-zero term. The
factor e^{h²ρ²/2} has modulus e^{h²(β² − γ²)/2}: Gaussian decay in the height, e^{−200} at γ = 2000. So the complete zero
lists to T = 2000 give the zero side up to the tail Σ_{γ > 2000} x^β e^{h²(β² − γ²)/2}/|ρ| ≤ x² e^{−200} Σ_{γ > 2000}
e^{−h²(γ² − 2000²)/2}/γ (DH and EP5 are zero-free on Re s ≥ 2: Σ_{n≥2} |a(n)/a(1)| n^{−2} = 0.267 and 0.255 < 1, COMPUTED
with proven tails, so β < 2; EPQ2 is zero-free on Re s ≥ 3, t_3 = 0.687 < 1, and the same bound holds with x³). With the
zero count N(T) ≪ T log T (Riemann–von Mangoldt for degree 1 and 2; FROM MEMORY, no constant, bb D4; the margin absorbs any
constant below 1e40) the tail is < 1e−80 **relative to √x only for x ≲ 1e5**; in absolute terms it is at most about 2e−29 at
x = 1e30 for DH/EP5 (bb W5), still far below the √x scale of the bounds being tested.

**Validation (COMPUTED).** Prime side (Λ_F to 1e6, Φ-weights) against zero side at x = 1e4, 2e4, 5e4, 1e5, 2e5, 5e5:
|difference| ≤ 4.9e−9 (DH), ≤ 1.7e−7 (EP5), ≤ 4.2e−9 (ζ at x ≤ 3e6). The explicit formula, the zero lists, the constants
C_0 and the trivial-zero terms are therefore all consistent to that level; a missing zero below 2000 with β ≥ 1/2 would show
up as an error of order √x·e^{−h²γ²/2}/|ρ| ≥ 1e−85·… only if γ ≈ 2000, and ≥ 0.1 if γ ≤ 300, so the check is sensitive to
completeness up to about γ = 500 and the ARB band accounting covers the rest for DH.

**Window lemma (PROVED, elementary; two-sided and one-sided).** Let B be a bound and B* := sup_{y ∈ [x e^{−ch}, x e^{ch}]} B(y)
(for B = (2g + 1)√y with g non-decreasing, B* = (2g(x e^{ch}) + 1)√x e^{ch/2}). Suppose |ψ_F(y) − r y| ≤ B(y) for all y in the
window. Then

  |ψ_w(x) − r x e^{h²/2}| ≤ B* + 2(C_A x^A + r x) e^{A²h²/2} Φ̄(c − Ah),

where |ψ_F(y)| ≤ C_A y^A for all y ≥ 1. The same holds one-sidedly: if ψ_F(y) − r y ≤ B(y) on the window then ψ_w(x) −
r x e^{h²/2} ≤ B* + tail, and if ψ_F(y) − r y ≥ −B(y) then ψ_w(x) − r x e^{h²/2} ≥ −B* − tail. *Proof.* Split the Gaussian
average at |V| = ch. Inside, apply the hypothesis (one- or two-sided) and the definition of B*. Outside, |ψ_F(x e^v) −
r x e^v| ≤ C_A x^A e^{Av} + r x e^v and E[e^{AV} 1_{V > ch}] = e^{A²h²/2} Φ̄(c − Ah), E[e^{AV} 1_{V < −ch}] ≤ the same;
likewise for e^V. Monotonicity of ψ_F is never used, so the lemma applies to the signed-weight fakes. ∎
*Hypothesis in the tool (C2).* `fakes.py` uses B* = B(x e^{ch}) because its g's are non-decreasing; `candidate.py` takes the
supremum of a user-supplied B on a 41-point sub-grid of the window, exact for non-decreasing B, a lower estimate otherwise
(then flagged). bb's example g = max(0, 8(6 − log x)) is the regression test (`--selftest`).
*The constant C_A (A = 2).* With t := Σ_{n≥2} |a(n)/a(1)| n^{−2} < 1, the Dirichlet coefficients b of 1/F satisfy Σ |b(n)| n^{−2}
≤ 1/(1 − t) (the series Σ_k (Σ_{n≥2} |a(n)/a(1)| n^{−s})^k majorises), so Σ |Λ_F(n)| n^{−2} ≤ (Σ_{n≥2} |a(n)/a(1)| log n ·
n^{−2})/(1 − t) =: C_A, and |ψ_F(y)| ≤ Σ_{n ≤ y} |Λ_F(n)| ≤ C_A y². The sums to 1e6 are computed and the tails bounded by
|a(n)| ≤ 1 (DH, periodic) and r_Q(n)/2 ≤ d(n) ≤ 2√n (EP5): C_A = 0.596 (DH), 0.797 (EP5). For ζ, Λ ≥ 0 gives C_A = Σ Λ(n)/n²
= −ζ'/ζ(2) = 0.5700 exactly (bb W6; the earlier tool default of 0 for ζ is corrected). For EPQ2 (a(1) = 0) the same
argument runs on F̃(s) = 2^s F(s)/2 = 1 + Σ_{n≥3} (a(n)/2)(n/2)^{−s} with frequencies log(n/2): t_A = 2^{A−1} F(A) − 1 is
1.417 at A = 2 (unusable) and 0.687 at A = 3, giving |ψ_EPQ2(y)| ≤ log 2 + 2²(−F'(3) − log 2·F(3))/(1 − t_3) y³, C_A = 1.930
with A = 3. With c = 17 the tail term is < 1e−4·√x for x ≤ 1e30 at A = 2 and for x ≤ 1.7e24 at A = 3 (beyond that the
window claim is withheld).
**Consequence.** If the zero-side value exceeds the right-hand side at x_w (on the chosen side), the sharp ψ_F violates the
conclusion somewhere in [x_w e^{−0.17}, x_w e^{0.17}]; so x_w·e^{0.17} is a PROVED upper bound on the first sharp failure, and
that is the "proved by" column of §0 (DH: DERIVED; EP5: COMPUTED, bb D2). The smoothed first-failure point itself (a
0.002-dex grid point, bb D3) is only a statement about ψ_w and bounds nothing about the sharp ψ_F (C4). The Gaussian factor
suppresses high zeros (0.69 at γ = 85.7, 0.056 at γ = 240.4, e^{−71} at γ = 1194, e^{−298} at γ = 2442.5), which is why the
sharp ψ_F typically fails much earlier than the window (DH: 847 049 sharp against the proved 9.86e7 at g = 2).

### 3.4 The fake tables, in detail

**DH** (r = 0; off-line zeros below 2000 with the largest x^β/|ρ|: the ARB boxes around 0.8085 + 85.70i and 0.8695 +
240.40i, the decimals being COMPUTED Newton values, bb D6; 84 pairs to 2000). Smoothed envelope max |ψ_w|/√x per decade:
1.06, 0.97, 1.78, 1.72, 2.89, 5.56, 10.0, 20.3, 40.8, 92, 190, 400, 813, 1.68e3, 3.5e3, 7.1e3, 1.5e4, 3.3e4, 7.4e4, 1.6e5,
3.4e5, 7.1e5, 1.6e6, 3.3e6, 7.2e6, 1.6e7, 3.7e7 for 1e2 … 1e28; the growth per decade settles at ×2.1–2.3 ≈ 10^{0.33}, i.e.
exponent 0.83 (fit 1e10–1e29: 0.828; the Gaussian-suppressed 0.8695 zero overtakes the 0.8085 one only near 1e25 in the
smoothed sum, near 2e7 in the sharp one). Per side (§0): on the upper (Stepanov) side the sharp g = 0 failure is at 1092,
not 179, and g = 2 does not fail on the upper side below 1e6 at all; the proved bounds on the upper side are 1.72e4, 2.28e7,
9.86e7, 2.92e11, 2.79e10, 1.08e15. The single-zero envelope of the 0.8695 + 240.40i zero (the one `fakes.py` selects as
leading at 1e10; bb D7) puts the g = 0 crossing at 1.06e9 and g = log x at 8.6e13; the actual sums fail far earlier because
the on-line zeros contribute O(√x) with constant up to ~3 and the 84 off-line pairs add coherently: the single-zero column
of `out/fakes.json` is for orientation only.

**EP5** (r = 1; first off-line zero in the ARB box at 0.93297 + 15.668i, |ρ| = 15.7, so the amplitude 2/15.7 = 0.13 is 11
times DH's; 532 off-line pairs to 2000 by the float argument principle, so all smoothed EP5 numbers are COMPUTED, not
DERIVED (bb D2); among them the ARB box at 1.01105 + 1193.95i, suppressed by e^{−71} in the smoothed sum). Decade
maxima of |ψ_w − x e^{h²/2}|/√x: 4.8, 9.0, 28.6, 67, 176, 498, 1.4e3, 3.9e3, 9.7e3, 2.8e4, 7.6e4, 1.9e5, 5.3e5, 1.7e6,
4.2e6, 1.1e7, 2.9e7, 8.5e7 for 1e2 … 1e19; exponent 0.92–0.94. The sharp ψ_EP5 already exceeds (2 log x + 1)√x at 16 121
(two-sided; on the upper side at 63 504) and must exceed (2e^{√log x} + 1)√x by 2.38e6 (proved; upper side by 6.34e6). In the sharp data to 1e6 the 1.011 zero contributes 2x^{1.011}/1194 ≈ 2000 at
x = 1e6 (COMPUTED from the term), already 2 × √x; beyond ~1e24 it dominates everything and ψ_EP5(x) − x grows faster than x.

**TW_raw** (r = 1). ψ_TW(x) − x = (ψ(x) − x) − 2 Re Σ_{n≤x} Λ(n) n^{ρ0−1}, and by partial summation (PROVED here)
Σ_{n≤x} Λ(n) n^{ρ0−1} = x^{ρ0}/ρ0 + (ρ0 − 1)/ρ0 + x^{ρ0−1}E(x) − (ρ0 − 1)∫_1^x E(t) t^{ρ0−2} dt with E = ψ − t. With Büthe's
|E(t)| ≤ 0.94√t on (11, 1e19] (CITED-SECOND) and max_{[1,11]} |E| = 3.168 (COMPUTED), the remainder is at most
R(x) = 0.94√x(1 + 2x^{−0.15}) + 2.0 + 28.27·(6.38 + 2.686 x^{0.35}), so |ψ_TW(x) − x| ≥ 0.1412 x^{0.85}|cos(γ0 log x −
arg ρ0)| − R(x) for x ≤ 1e19, and the oscillating term takes both signs with |cos| = 1 within any factor e^{2π/γ0} = 1.56 in
x. For non-decreasing B the envelope crossing 0.1412 x^{0.85} − R(x) = B(x) at x_e implies a sharp failure of either side by
1.56 x_e; for the six g: x_e = 4.4e5, 5.9e5, 7.8e5, 1.1e7, 1.3e6, 9.2e8, so failures by 6.8e5, 9.2e5, 1.2e6, 1.7e7, 2.0e6,
1.4e9 (CONDITIONAL on Büthe; direct scans to 1e7 confirm the first five: both/upper sides at 12, 73, 6397, 5.0e6, 12, lower
side at 3241, 18 989, 46 943, 6.2e6, 73 348). `candidate.py` gates the bracket by sup_{[x, 1.56x]} B and min of the signal
minus R, so it also holds for non-monotone B up to the sub-grid caveat.

**EPQ2** (r = 1; zero side only, C6). a(1) = 0, so −F'/F is a Dirichlet series in the frequencies log(m/2^j) (a semigroup in
log ℚ with an atom log 2 at λ = 0, dictionary §3.1) and the integer Dirichlet inversion does not apply; ψ_EPQ2 would have to
be summed over that semigroup. Not done here: only the zero side of the smoothed formula is evaluated (3545 zeros, complete by
the float argument principle; C_0 = −F'/F(0) = −1.81536; Γ(s) trivial zeros as EP5; |EPQ2(0.8624 + 41.767i)| = 1.2e−11 at the
fakes_library box), with no prime-side validation, so every EPQ2 number is COMPUTED and unvalidated. It is dominated by the
zero at 2.0794 + 7.6289i (|ρ| = 7.9; the list's largest real part is 2.1416), so ψ_EPQ2(x) − x ≍ x^{2.08}/7.9 and the
conclusion fails for every g, on every side, from the first grid point x = 100 on; the window lemma with A = 3 (C_A = 1.930)
is valid to 1.7e24. To add the prime side one would enumerate the semigroup {m/2^j ≤ x} and run the generalised Dirichlet
inversion on it, then validate as for DH/EP5.

**ζ (control).** Sharp: max |ψ(x) − x|/√x = 0.852 on (11, 1e7]; no failure for any g ≥ 0 at x > 11 (the five at
x ≤ 11 are 2 ≤ x ≤ 7 with g = 0). Smoothed: max |ψ_w − x e^{h²/2}|/√x = 0.58 over the whole grid 1e2–1e30; decade slope
0.500 and 0.506. (This uses ζ's zeros to 2000 only, which is legitimate for ψ_w because of the Gaussian factor; it is not a
statement about ψ(x) itself beyond 1e19.)

### 3.5 Which numbers are certified

- **ARB.** The completeness of the DH list to T = 2000 and the count of 84 off-line pairs (Q4's band-by-band accounting,
  N = 2029, "exact accounting in every band: True", `wall6/Q4/out/run_DH2000.txt`, certs
  `turing_deficit_DH_2000.json`; the certified objects are band and hole boxes, bb D6); the Spira zero box [0.799, 0.819] ×
  [85.689, 85.709] (fakes_library, offline_zero_boxes.cert.json); DH ≠ 0 on Re s ≥ 2 (Q4). An ARB box certifies a zero in
  the box; the decimals quoted for β (0.8085, 0.8695, 0.89775, 0.93297, 1.01105) are COMPUTED Newton values inside them;
  EP5's first off-line box [0.923, 0.943] × [15.658, 15.678] (fakes_library); EP5's zero at 1.01105 + 1193.9464i (wall3/E
  fe.md §3.2, "ARB-certified box"); TW's zero box at ρ0 and TW(1 − ρ̄0) ≠ 0 (fakes_library, bb); Berzai's census: 1148 +
  10 rows re-certified in `external/berzai_dh/certs/` (our run), his own windings are COMPUTED (sampled).
- **COMPUTED, not certified.** The *positions* of the on-line zeros (Newton, ~1e−13) and of EP5's and EPQ2's off-line
  zeros; EP5's and EPQ2's completeness to 2000 (float argument principle, 3987 = 2923 + 2·532 and 3545, `zeros_2000.log`);
  every ψ_F value; every first-failure x; **every smoothed EP5 and EPQ2 number** (bb D2); the EPQ2 zero side is also
  unvalidated. A wrong on-line position would change ψ_w by at most 2·√x·|δγ| log x/|ρ| ≈ 1e−11 √x: irrelevant.
- **DERIVED.** The smoothed DH table (finite sums over the ARB-complete list plus the tails bounded in §3.3).
- **PROVED.** Landau's lemma, the window lemma, the C_A bound, the TW partial summation, the Carlitz formulas of §2.3.
- **CITED.** Büthe 2018 (CITED-SECOND via BS_TEMPLATE); Bombieri's regime (CITED-SECOND); the Riemann–von Mangoldt count
  for DH and EP5 used only in the tail remark (FROM MEMORY, standard; the margin is 1e−80).
- **EXACT.** Everything in section 2.

### 3.6 The axiom each fake breaks, and what a failing step must look like

| fake | breaks (dictionary.md §3.1; fakes_library ingredients) | keeps | the BS step that must break on it |
|---|---|---|---|
| DH | **Euler product**: a(2)a(3) = −κ² ≠ a(6) = 1 (P); also integer coefficients (κ irrational), positivity (c(3) = −κ < 0), density | Γ_R(s+1) FE with d = 1, q = 5; entire; continuation; growth | any step that reads ψ_F as a count of points / effective divisors (non-negative integer weights log p on {k log p}) or that uses multiplicativity to build the auxiliary function from local data |
| EP5 | **Euler product**: a(1) = 2, not multiplicative (F); also density | Γ(s) FE with d = 2, q = 20; a(n) = r_Q(n) ∈ Z_{≥0}; simple pole | as DH; note EP5 *has* non-negative integer coefficients and a single pole, so a step using only those is not the one (the dictionary's G shows positivity + integrality + Γ-FE + a pole row do not force RH either) |
| EPQ2 | **Euler product**: a(1) = 0, a(2) = 2, not multiplicative; Λ_F on the semigroup log(m/2^j) | Γ(s) FE with d = 2, q = 20; a(n) = r_Q(n) ∈ Z_{≥0}; simple pole | as DH and EP5; in this harness only the zero side is available |
| TW_raw | **functional equation + continuation**: no Γ-FE (ARB) | formal Euler product over the primes with weights log p (1 − 2 Re p^{k(ρ0−1)}), real, not integral, negative at p = 23, 53 | a step using the FE (Riemann–Roch duality l(D) − l(K − D) = deg D + 1 − g is the FE on a curve) is allowed to break here, but if it breaks *only* here the mechanism is blind to the Euler product (KT54) |

CORE.md's closure rule requires the failing step to be named and to use exactly the axiom the fake breaks. For DH, EP5 and
EPQ2 that axiom is the Euler product in the Addendum 6 E1 sense (an Euler product over the actual primes with non-negative
integer local data, and its consequences prime-power support, Λ_F ≥ 0 and integrality; Ramanujan is G's separate axiom and
not a consequence), and the harness's prime-side witnesses are Λ_DH(6) ≠ 0, Λ_DH(3) < 0 and κ ∉ ℚ, EP5's a(1) = 2 and EPQ2's
a(1) = 0: the "points" that ψ_F would count are not supported on prime powers and have weights that are neither
non-negative nor integral.

---

## 4. ζ: why numerics cannot see the genus

Büthe's bound is the genus-0 conclusion (2·0 + 1)√x with constant 0.94 < 1, valid to 1e19. Littlewood's Ω(√x log log log x)
eventually breaks it, but log log log x < 1.4 below 1e19 and the unconditional first crossing is unknown. Any g(x) from 0 to
log² x/(16π) (Schoenfeld's conditional bound, ≈ 38 at 1e19) is consistent with every computed value of ψ(x) − x; the fakes
are separated from ζ in this harness only by their off-line zeros, whose x^β growth is visible from x ≈ 1e2 (EP5) and
x ≈ 1e4–1e5 (DH, smoothed) on. The BS_TEMPLATE conclusion stands: the genus window [Ω(log log log x), log² x/(16π)] cannot be
located numerically on ζ; a candidate g(x) is tested here only for its *failure* on the fakes, never for its truth on ζ.

## 5. What is not established

- No step of any BS transcription is checked here; only conclusions are compared with data (sections 1, 2.4).
- Completeness of EP5's and EPQ2's zero lists to 2000 is COMPUTED, not ARB (DH's is ARB). A missing EP5 zero with γ ≤ 500
  would have shown in the 1.7e−7 validation; one with γ > 500 cannot change the first-failure x by more than its Gaussian
  weight allows, but the statement "complete" for EP5 and EPQ2 rests on `zeros_2000.log`. EPQ2's prime side is not computed
  and its zero side is unvalidated (C6).
- The G control of v2 item 2 is not in the harness.
- The on-line zero positions are float; the DERIVED tables inherit this (harmless at the 1e−11 √x level).
- Büthe's theorem was not re-read here; the TW brackets are CONDITIONAL on it as cited in BS_TEMPLATE.
- DH's zeros in σ > 1 (classical, FROM MEMORY; dictionary §6) play no role: none lies below T = 2000 (max β there is 0.8695,
  COMPUTED on the complete list), and above 2000 the Gaussian kills them. For the sharp ψ_DH at x ≫ 1e6 they would only
  make the failure worse.
- The Carlitz attribution to Hayes is FROM MEMORY; the formulas are re-derived and cross-checked exactly.
- Nothing about ζ's zeros. conjecture1_proved = False.

## v2. Additions for KT-FF1 v2 (PLAN.md Addendum 5, user-approved 2026-10-17; review K3, K12)

Pre-edit copy of this memo: `out/harness_pre_ktv2.md` (md5 315a7bba). Scripts re-run after the edit; the checksums of each
version are in section rev3 below (bb N11).

**v2.1 Negative control for item 1: the FF fake (K3).** The object of dictionary.md :365 and :455–480,
Z_FF(T) = P(T)/((1 − T)(1 − 3T)) with P = 1 − 2T + 9T² − 6T³ + 9T⁴, q = 3, "g" = 2, is now a separate `controls` row in
`out/curves.json` and in `candidate.py`. Checked EXACT: it is rational; the FE c_{4−k} = 3^{2−k} c_k holds (−6 = 3·(−2),
9 = 9·1); the "point counts" N_m = 3^m + 1 − p_m are 2, 24, 56, 36, 2, 702, 3782, 8964, 12152, 32184, 191270, 734670,
1780274, 3652344 (m ≤ 14), matching Lemma G0; the place counts n_d from N_m = Σ_{d|m} d·n_d are all ≥ 0 (n_5 = 0 the only
zero, as bb found); the poles are at T = 1 and 1/3. It is NOT a curve: RH fails EXACT (Sturm) and ARB — the inverse roots
have |α|² = 6.83539… and 1.31668… (certified balls), so |α| = 2.6145 > √3 = 1.7321 for one pair. **bb's witnesses
confirmed exactly:** N_8 = 8964 > 6967 = 3⁸ + 1 + 5·81 and N_12 = 734670 > 535087 = 3¹² + 1 + 5·729, both inside BS's
regime (3^m square > 81). Row by row: a_m = N_m − 3^m − 1 = −2, 14, 28, −46, −242, −28, 1594, 2402, −7532, −26866, 14122,
203228, 185950, −1130626 for m = 1..14, now computed exactly to m = 40 (|a_40| = 6.6e6·3^20); Weil holds only at m = 1 and
m = 6 (|a_6| = 28 ≤ 4·27 = 108; bb N9), BS only at m = 1, 2, 6. In BS's regime (m = 6, 8, …, 40: 18 pairs) both bounds hold at
m = 6 and fail at all 17 others (first: BS 2402 > 5·81 = 405; Weil 2402 > 324). `candidate.py` prints, for any
`--curve-bound`, whether the bound FAILS on the FF fake inside the regime (as the control requires; BS and Weil both do,
17/18 pairs) or HOLDS on all 18 computed pairs, in which case it reports **UNDECIDED** (C5): a bound C√(q^m) with C ≥
|a_40|/3^20 = 6.6e6 holds on every computed pair and still fails on FF eventually since |α| = 2.6145 > √3, so finitely many
pairs cannot prove "does not use the curve"; only a bound holding on FF for all m does, and the named step v2 asks for is
not something a numerical test supplies (bb N3). Demo: `--curve-bound "(2*g+1)*q"` passes every genuine pair, holds on
all 18 control pairs, and is reported undecided. The FF row is labelled `role: NEGATIVE CONTROL` and is never counted among
the curve pairs (156 with G2F3; 62 in BS's regime).

**v2.2 Same-count pair for item 3 (K9).** The harness gains **G2F3**: y² = x⁵ + x⁴ + x³ + x² + x over F_3 (f = x·Φ₅(x),
squarefree), genus 2, N_n = 2, 18, 38, 78, 242, 738, 2102, 6366 (EXACT, brute force to n = 8), L = 1 − 2T + 6T² − 6T³ + 9T⁴,
RH EXACT and ARB, Weil and BS hold on all extensions. It is the partner of the FF fake: **N_1 = 2 for both**, and the two
L-polynomials agree in c_1 = −2, c_3 = −6, c_4 = 9, differing only in c_2 (6 against 9), i.e. in N_2 (18 against 24; Weil's
maximum for a genus-2 curve over F_3 is 9 + 1 + 4·3 = 22, so no curve can match FF's N_2). Among the 18 squarefree monic
quintics over F_3 with N_1 = 2 this is the closest to the fake. Track B's item-3 step must have a different truth value, or
definedness, on (G2F3, FF): the harness provides the counts; `out/curves.json` carries both rows with `same_count_pair`.

**v2.3 Two statements of record for item 2 (K12 and bb N4).**
- **DH's growth exponent is set by the census maximum, not by 0.8085.** The Berzai census to t = 20 000 (COMPUTED windings,
  re-certified ARB in `external/berzai_dh/certs/arb_all_above2000.jsonl`, row n = 82) has its largest real part at
  σ = 0.897750155, t = 2442.53029247 (box [3511/4000, 3671/4000] × [2442.50029, 2442.56029], winding 1, ARB; the decimals are
  the census's Newton values). So the sharp ψ_DH(x) carries a term of size 2x^{0.89775}/2442.5 (and possibly larger ones from
  zeros above 20 000, including the classical σ > 1 ones), and its growth exponent is at least 0.89775, not 0.8085. The
  0.8085 + 85.70i zero is the *first* off-line zero and the one that dominates at the scales the sharp scan reaches
  (x ≤ 1e6); the smoothed tables of §3.4 are computed from the complete list to T = 2000 only and do not see 2442.53 at all
  (Gaussian weight e^{−298}); their exponent 0.83 is the h = 0.01 envelope, below the true ≥ 0.89775. **What this implies and
  what it does not (C4):** the smoothed first-failure points are statements about ψ_w and bound nothing about the sharp ψ_DH;
  the only proved upper bounds on the first sharp failure are the x_w·e^{0.17} of the window lemma, namely (two-sided) 1.72e4,
  1.31e7, 9.86e7, 2.92e11, 1.86e10, 1.03e15 for g = 0, 1, 2, log x, log² x/(16π), e^{√log x}, and on the upper side 1.72e4,
  2.28e7, 9.86e7, 2.92e11, 2.79e10, 1.08e15 (§0). The earlier sentence "every first-failure x in §0 is therefore an upper
  bound" is withdrawn. The zero with the largest COMPUTED real part below 2000 is in the ARB box around 0.8695 + 240.40i.
- **A numerical failure on DH or EP5 is automatic and names no step.** Any conclusion of the form |ψ_F − r_F x| ≤ (2g(x)+1)√x
  with g = e^{o(log x)} is false for DH (r = 0) and EP5 (r = 1) by Landau's lemma and one certified off-line zero (§3.2); the
  tables of §0 only say *where*. KT-FF1 v2 item 2 asks for the FIRST step of M whose statement is false or whose
  construction is undefined on the fake, with its premises true, shown by a certified or COMPUTED witness or a PROVED/CITED
  argument, and using the Euler product in the Addendum 6 E1 sense (an Euler product over the actual primes with
  non-negative integer local data, and its consequences prime-power support, Λ_F ≥ 0 and integrality; **Ramanujan is not an
  Euler-product consequence**, it is G's axiom, and a DH or EP5 failure at a Ramanujan step does not satisfy item 2; C1); on a
  ψ-bound route DH must fail at the upper-bound (Stepanov) step, not at a Landau step, which is why the harness now reports
  the upper side separately (C3). The harness supplies witnesses for such steps — Λ_DH(3) = −κ log 3 < 0 against Λ_F ≥ 0;
  Λ_DH(6) ≠ 0 with 6 not a prime power against prime-power support; κ irrational against integrality; EP5's a(1) = 2 and
  EPQ2's a(1) = 0 against multiplicativity — but a failure of the conclusion is not one, and the size max_{n ≤ 1e6} |Λ_DH(n)|
  = 2098 is no longer offered as a witness. The quantity is ψ_F(y) − r_F·y with r_DH = 0, r_EP5 = r_EPQ2 = 1 (K12).

**Also noted.** The G control of v2 item 2 (G = ζ·Z_FF(3^{−s}), dictionary §4.2) is not in this harness; its ψ_G has a
periodic x·(function of log x) term from the pole row on Re s = 1 and needs its own treatment if a candidate reaches it.

## rev3. Revision after bb's REVIEW_C (339ac578), 2026-10-17

Pre-edit copies: `out/harness_pre_rev3.md` (6145983a), `out/fakes_pre_rev3.py` (d297acbf), `out/candidate_pre_rev3.py`
(bfcc38ba), `out/curves_pre_rev3.py` (6eb71a21), `out/fakes_pre_rev3.json`, `out/curves_pre_rev3.json`.

- **C1** (Addendum 6 E1): Ramanujan removed from every list of Euler-product consequences (§3.1, §3.6, v2.3); the 2098 witness
  withdrawn as such and kept as data.
- **C2**: `candidate.py` now uses the supremum of B over the window (41-point sub-grid; exact for non-decreasing B, flagged
  otherwise); the TW bracket is gated by sup B over the bracket and min of the signal; bb's example is `--selftest` (EP5:
  window 439 → [370, 520] containing the true first failure 401; the old margin's false window at 296 is gone). §1 and §3.3
  state the hypothesis.
- **C3**: one-sided lemma stated and proved with the two-sided one (§3.3); `fakes.py` stores the signed zero side
  (`out/grid_S_*.npy`) and scans sharp and smoothed per side; `candidate.py --side upper|lower|both`; §0 re-stated per side
  (DH g = 0: 179 two-sided, 1092 upper; EP5's 124/126/125 smoothed points were lower-side, upper side 334/759/759).
- **C4**: the claim that every §0 first-failure x is an upper bound on the sharp failure is withdrawn; the proved bounds
  x_w·e^{0.17} are listed per side (§0, v2.3), and the smoothed column is marked as bounding nothing.
- **C5**: FF control computed exactly to m = 40 (18 regime pairs); a bound holding on all of them is reported UNDECIDED, with
  the C ≥ 6.6e6 remark and bb N3.
- **C6**: EPQ2 added on the zero side only (3545 zeros; A = 3, C_A = 1.930; fails from x = 100 for every g, every side, because
  of its zero at Re s = 2.0794), with its a(1) = 0 normalisation issue and how the prime side would be added stated (§3.1,
  §3.4, §3.6, §5).
- Wording: W4 (window [1.23e4, 1.72e4], not its centre); W5/D4 (tail relative only to 1e5, 2e−29 absolute at 1e30; N(T)
  FROM MEMORY); W6 (ζ C_A = −ζ'/ζ(2) = 0.5700); D2 (EP5 COMPUTED); D3 (grid points); D6 (ARB boxes vs Newton decimals; band
  and hole boxes); D7 (envelope crossings belong to the 240.40 zero); D8 (π(x): nothing excluded beyond the range); N4
  (Weil ratios: E_F7 0.9998 at m = 13); N5 (E_F5 m = 2 in regime); N6 (9 curves, 156 pairs); N7 (two routes fully only for
  g = 2, 3); N8 (ARB root balls are a consistency check); N9 (Weil holds on FF at m = 1); N10 (one-sided Stepanov column);
  N11 (checksums).
- Checksums after this revision: see the lead's record (the memo cannot contain its own md5); the JSON files embed a
  generation timestamp, so their md5 changes on every re-run.

## 6. Reproduce

```sh
cd ff1/C
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 curves.py        # 3 s   -> out/curves.json, out/curves.txt
python3 fakes.py         # 12 s  -> out/fakes.json, out/fakes.txt, out/grid_S_*.npy, out/grid_D_*.npy
python3 candidate.py --curve-regime "is_square(q) and q > (g+1)**4"      # the BS run of section 1
python3 candidate.py --genus "0*x" --side upper                           # the Stepanov side
python3 candidate.py --selftest                                           # bb's C2 regression example
```

No Lean, no git, no file outside `ff1/C/` written. The wall2/H harness, the fakes library, the Q4 and Berzai data
were only read.
