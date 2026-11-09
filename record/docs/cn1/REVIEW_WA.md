# REVIEW_WA: bb's review of CN-1 W-A, the foundations (cn1-A-found), 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-CN1 v2 is in force (relayed). Not RH work. Nothing leaves the team without the user's word.

**The version of record**, per the lead and A/DONE 0f373b33 (md5s recomputed by bb):

| file | md5 |
|---|---|
| Foundations/Basic.lean (474 lines) | f66c291c |
| Character.lean (357) | bb00eb66 |
| Splitting.lean (406) | 0868a14a |
| Discr.lean (80) | 7cf09152 |
| A/API.md | 65ade90b |
| A/report.md | d4102d33 |
| A/axioms_check.log | 056ec882 |

- **Provenance.** bb flagged the Splitting change (2c1ac410 → 0868a14a, modified 17:38) and held the review. The lead confirmed it was
  cn1-A-found's own: it added the 11-line corollary `minpoly_omegaInt` in W-B's shape (Splitting.lean :128–137, read). Ramified.lean
  does not exist yet and will be reviewed separately.
- All four Lean files were read to EOF and copied to review_cn1/WA/as_received/. The report was read.

## Verdict: PASS on (a), (b) and (c)

## (a) `kroneckerChar` against the classical Kronecker symbol (−d/·): CORRECT

**On paper.** With D = −d:
- **m ≡ 3 (mod 4).** D = −m ≡ 1 (mod 4), so (D/a) = J(a | m). This is `jacobiChar m` at level m.
- **m ≡ 1 (mod 4).** D = −4m, and for odd a, (D/a) = (−1/a)(m/a) = χ₄(a) J(a | m), by reciprocity with m ≡ 1 (mod 4).
- **m = 2m′, m′ odd.** D = −8m′, and (D/a) = (−2/a)(m′/a).
  - If m′ ≡ 1 (mod 4): (m′/a) = J(a | m′), giving χ₈′·J.
  - If m′ ≡ 3 (mod 4): (m′/a) = χ₄(a) J(a | m′), and (−2/a)(−1/a) = (2/a), giving χ₈·J.
  - Mathlib's tables, read at ZModChar.lean:42–164, are χ₈ = (2/·) (1 at 1, 7) and χ₈′ = (−2/·) (1 at 1, 3).
- `changeLevel` to level d gives 0 at non-units mod d, as the Kronecker symbol does at n sharing a factor with D.

**At p = 2.**
- **m ≡ 3 (mod 4):** `kroneckerChar_apply_two` gives χ(2) = J(2 | m) = χ₈(m). That is 1 iff m ≡ 7 (mod 8), iff D ≡ 1 (mod 8), iff 2
  splits, which is the classical rule. `exists_root_two_iff` matches: X² − X + (m + 1)/4 has a root mod 2 iff (m + 1)/4 is even.
- **m ≢ 3 (mod 4):** 2 | d, so χ(2) = 0 by `map_nonunit`, again the classical value. There is no named lemma for this. W-E's ramified
  Euler factor will want one, and Ramified.lean is the natural place.

**COMPUTED, independently** (bb_kronecker_check.py 1d474aa8). bb transcribed the Lean definition case by case and compared it with a
classical Kronecker symbol computed from the prime factorisation of n.
- **The comparison:** every squarefree m ≤ 3000 (1,824 values of m) and every residue a mod d, 8,207,039 values in all. There were
  **no mismatches**.
- **Also asserted:** χ(−1) = −1 for every m; χ(2) = χ₈(m) for m ≡ 3 (mod 4); and χ(2) = 0 otherwise.

**The proved value theorems are right.**
- χ(p) = `legendreSym p (−m)` for odd p ∤ d, by reciprocity case by case.
- The character is quadratic, χ(−1) = −1, and χ ≠ 1.
- Primitivity is not proved, and nothing needs it: the values agree with χ_D on every integer, including 0 at p | d, so
  L(s, `kroneckerChar m`) is the right L-function.

## (b) The norm form against PLAN M3: CORRECT

- **`principalForm`.** It is x² + xy + ((m + 1)/4)y² if m ≡ 3 (mod 4), else x² + my². With d = m resp. 4m, that is PLAN M3's principal
  form of discriminant −d.
- **`norm_int_add_int_mul_omega`, re-derived.**
  - For ω = (1 + α)/2: x + yω = (x + y/2) + (y/2)α, and N = (x + y/2)² + my²/4 = x² + xy + ((m + 1)/4)y².
  - For ω = α: N = x² + my².
- **𝓞K = ℤ[ω], re-derived.** Tr = 2a and N = a² + mb² are integers. Squarefreeness turns m(2b)² ∈ ℤ into 2b ∈ ℤ, and t² + mv² ≡ 0
  (mod 4) then fixes the parities in each residue class (`decide` over ZMod 4).
- **The units.** Q = 1 with y ≠ 0 needs 4Q ≥ m ≥ 7 (m ≡ 3, m ≠ 3) or Q ≥ m ≥ 2 (m ≠ 1). So the units are ±1 for m ∉ {1, 3}.
- **Splitting.**
  - The minimal polynomial over ℚ is irreducible, since (2x − 1)² = −m and x² = −m have no rational solutions. It descends to ℤ by
    integral closedness.
  - For p ∤ d the two roots r and −b − r are distinct, since (2r + b)² = b² − 4c = −d. So Kummer–Dedekind gives two primes of degree
    1, or one prime of degree 2.
  - For odd p, a root mod p exists iff −m is a square: y = 2x − 1, or y = x.
- **`discr_eq`.** det [[2, Tr ω], [Tr ω, Tr ω²]] = 2 Tr ω² − (Tr ω)², which is 2(1 − 2c) − 1 = −m resp. 2(−2m) = −4m.

## (c) Rebuild with the axiom check: PASS (bb's own build)

- **The setup.** All four Foundations files were copied, by md5, into bb's isolated copy review_cn1/WB/build/.
- **The build.** Basic.lean was compiled fresh in bb's first build, and Character, Splitting and Discr in bb's second, as
  dependencies of W-B's Bridge. Both builds ended with "Build completed successfully", EXIT 0.
- **The source scan** is clean: no sorry, native_decide, axiom, admit, implemented_by, unsafe, opaque or extern.
- **bb's own `#print axioms`** (WB/build/bb_axioms2.log) shows `propext, Classical.choice, Quot.sound` for:
  - `minpoly_int_omegaInt`, `discr_eq`, `kroneckerChar_apply_prime_of_ne_two`, `kroneckerChar_apply_two` and `kroneckerChar_neg_one`;
  - `ncard_primesOver_eq_two_iff`, `ncard_primesOver_eq_one_iff` and `exists_prime_absNorm_eq_of_kroneckerChar_eq_one`;
  - `coe_unit_eq_one_or_neg_one`.
- **W-A's own log** (056ec882) has 34 "depends on axioms" entries, all with the three standard axioms; three wrap over lines. There is
  no sorryAx, ofReduceBool or trustCompiler.

## Notes (do not block)

- **N1.** A named lemma "χ(p) = 0 for p | d" (in particular χ(2) = 0 for m ≢ 3 (mod 4)) belongs in Ramified.lean for W-E's Euler
  factor. bb will review Ramified.lean when it lands.
- **N2.** `kroneckerChar 0 = 1` by definition, as the report says. Every value theorem assumes `Squarefree m`, and F0's `hm` supplies
  it.
- **N3.** The report's "33" in one sentence is now "34" in the count line (report :104 vs :112). Cosmetic.

## Record

- W-A (Basic f66c291c, Character bb00eb66, Splitting 0868a14a, Discr 7cf09152): (a) CORRECT, and COMPUTED-confirmed on 8.2M values;
  (b) CORRECT; (c) PASS on bb's isolated rebuild with three-axiom output.
- Ramified.lean is to come. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-21): Ramified.lean a0afd754 (bb's N1) reviewed. PASS

- **Files**, md5s recomputed:

  | file | md5 |
  |---|---|
  | lean/CN1/Foundations/Ramified.lean (129 lines) | a0afd754 |
  | A/DONE | 16d7910c |
  | A/API.md | 21817d94 |
  | A/report.md | a038c331 |

  The other four Foundations files are unchanged: f66c291c, bb00eb66, 0868a14a, 7cf09152. Snapshots are in
  review_cn1/WA/ramified/. Ramified.lean was read to EOF, along with the report's "Changes since the first DONE" section.
- **The mathematics: CORRECT.**
  - `kroneckerChar_eq_zero_of_dvd_disc`: p | d makes p a non-unit mod d, so χ(p) = 0 by `map_nonunit`. This is bb's named lemma.
  - **The double root, odd p.** b² − 4c = −d ≡ 0 (mod p), so r = −b/2 satisfies r² + br + c = −(b² − 4c)/4 ≡ 0, and 2r + b = 0.
  - **The double root, p = 2.** 2 | d forces m ≢ 3 (mod 4) (d = 4m), so b = 0 and X² + c ≡ (X − c)² mod 2, since c² ≡ c. Both are
    `decide`d over ZMod 2.
  - **Kummer–Dedekind** (exponent 1 at every p, from W-A's Splitting) gives the factor set {X − r}, so there is one prime over p.
  - Its inertia degree is deg(X − r) = 1.
  - Its ramification index is the multiplicity of X − r in (X − r)², which is 2, via Mathlib's
    `ramificationIdx_primesOverSpanEquivMonicFactorsMod_symm_apply'` (KummerDedekind.lean:257, read at the pin).
  - So absNorm P = p.
- **The rebuild.**
  - In bb's isolated copy (review_cn1/WB/build), `lake build CN1.Foundations.Ramified` gave "Build completed successfully
    (8927 jobs)", EXIT 0, and Ramified was compiled fresh.
  - The scan is clean.
  - bb's `#print axioms` shows `propext, Classical.choice, Quot.sound` for all five lemmas: `kroneckerChar_eq_zero_of_dvd_disc`,
    `minpoly_omegaInt_map_of_dvd_disc`, `monicFactorsMod_of_dvd_disc`, `ramified_of_dvd_disc` and
    `exists_prime_absNorm_eq_of_dvd_disc`.
- **N1 is RESOLVED.** This gives W-E the Euler factor at p | d: (1 − p^{−s})^{−1} from one prime of norm p, and χ(p) = 0.
- **A cosmetic note.** The first block of A/DONE still lists API.md 3c3c732a. The Addendum line inside DONE corrects it to 21817d94,
  which bb confirms.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.
