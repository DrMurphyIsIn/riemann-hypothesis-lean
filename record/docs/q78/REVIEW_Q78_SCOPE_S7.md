# REVIEW_Q78_SCOPE_S7: section 7 of Q78_SCOPE (T-565 and Track Q), v1.4

*AI review by bb, NOT an operator read-back.* 2026-10-26.

**What was reviewed.** `q78/Q78_SCOPE.md` v1.4, md5 cccdc4217e15648072208c60b3475472, 674 lines. The pre-edit
copies are v1 86fc9125, v1.1 808e861f, v1.2 78021873 and v1.3 9047c307. It is a planning document only, under the execution
gate (Wed 2026-10-28 16:00 ET).
- **Scope of the changes.** bb diffed v1 → v1.1 → v1.3 → v1.4. Only the header note and section 7 changed. Sections 0-6 are
  byte-for-byte as in v1, so this review covers the header note and section 7. bb read sections 0-6 for context only.
- **What bb ran.** Short Arb checks only, in `[auditor's tree]/review_cn1/q78/`: `bb_t565_check.py` 7b967c8a, output
  c27a7394, using a pinned copy of `rcs_grh.py` bfcf5805. bb also read the cited lines of `paper.tex` (md5 992dd73f) and the
  leaderboard snapshot.

## Verdict

**Section 7 is SOUND as a proposal, after the fixes below.**
- The T-565 table is reproduced in full.
- The uniformity principle is right. Its wording needs four changes (U1-U4), and the proposed text is below.
- Track Q needs three things before any work: its own statement clause (0Q) in place of KT-Q78 (0); a real-zero control in
  place of the DH controls, since DH's zeros are not real; and a smaller budget, because the lead's S-Q1 source reading, which
  bb confirms, leaves it with no named method.
- Nothing here blocks the gate. None of it changes KT-Q78 for Tracks A-D.

## 1. What bb checked

- **The T-565 table: all 14 rows REPRODUCED** (Arb, 300 bits, `dM` from the pinned rcs_grh.py):

  | sigma0 | d_M (bb) |
  |---|---|
  | 7/8 | 653.98763 |
  | 0.8747729897 | 652.42601 |
  | 0.8746075 | 651.29229 |
  | 0.8698 | 619.99951 |
  | 0.8600403 | 564.99999 |
  | 0.8564073 | 546.99998 |
  | 0.849 | 513.76986 |
  | 0.8456250 | 499.99996 |
  | 5/6 | 455.90799 |
  | 0.8133678 | 399.99991 |
  | 3/4 | 295.41989 |
  | 0.7540374 | 300.00004 |
  | 2/3 | 233.41339 |
  | 1/2 + 1e-6 | 199.12077 |

  - sigma_565 = 0.8600403016 and sigma_547 = 0.8564073045.
  - The slope over [0.860, 0.862] is 5217 per unit sigma ("about 5.2e3" is right).
  - Two extra values for the integer step: sigma_564 = 0.8598447691 and sigma_563 = 0.8596485187.
- **The finite set (COMPUTED by bb, reduced-form count).**
  - There are 26 fundamental discriminants -d with 565 <= d <= 652, and none has h = 1.
  - Genus theory (odd h forces a prime discriminant) and the inertness of 2 and 3 (forced under h = 1, since 2 and 3 are
    below (d + 1)/4) leave prime q = 19 (mod 24). In [565, 652] these are **571, 619 and 643, with h = 5, 5 and 3**.
  - 564 is a fundamental discriminant.
- **The S-Q1 citations: VERIFIED at source** (paper.tex md5 992dd73f).
  - `:378-387` defines beta_* as the sup of Re rho over zeros of ALL primitive finite-order Hecke characters over F,
    complex zeros included.
  - `:1588-1590`: the disk lies in Re s > b + 2e > beta_*, "zero-free by the definition of beta_*".
  - `:5842-5844`: s moves to beta_* + 20e, and "the reciprocal stays in Re s > beta_*". The scope quotes beta_* + e, which
    is the value at `:6230`; both places say the same thing.
  - `:5855-5857`: "The numerator character of every retained row is nonprincipal, so its L-function is entire".
  - The lead's reading is accurate.
- **The leaderboard snapshot.** `refs/qrt_catalogue_2026-10-26.json` has md5 85076eb7, as_of 2026-10-26, and 32 records.
  The best six by exact theta:
  - ArviFoxy 349843/400000 = 0.8746075 (10-26);
  - Sil 0.8746935 (10-25);
  - ArviFoxy 0.8747289 (10-25);
  - Slayer and Lewko 0.874772906 (10-24 and 10-23);
  - Collet 0.8747729897 (10-22).

  All are "framework-verified", which matches the lead's message. None is replayed by us.
- **The v1.4 correction.** log 560/(2·559) = 0.0056601, so -0.00566 is indeed the ramified term alone. The correction is
  right to withdraw "tops out near 563".

## 2. The uniformity paragraph (the lead's question)

The principle is right. A per-conductor check must not count, because it measures arithmetic, not a method.

Below 653, under h = 1, the CS edge reduction needs a strip for the hypothetical field's own d. So without the rule, T-565
reduces to three class numbers: h(-571), h(-619) and h(-643) are not 1. That is why the rule is needed.

Four changes:
- **U1 (state the finite set exactly).** "Conductors in [565, 653]" should read d in [565, 652], because CN-1 proves
  d <= 652. Name the set: 26 fundamental discriminants, reduced by elementary conditions to 571, 619 and 643. This makes it
  plain why a finite check is empty as a measurement.
- **U2 (where D must sit).** As written, "for all d >= D with D stated" accepts any D, including D > 565. Then
  [d_M(sigma0), D) would need exactly the finite check the rule forbids. Require D <= ceil(d_M(sigma0)), or report
  D0 = max(D, d_M(sigma0)).
- **U3 (what "enumerate d" covers).** Spell out what is excluded:
  - class numbers;
  - per-d sign checks of L(sigma, chi_{-d});
  - cited per-d computations (Watkins-type real-zero searches; Platt-type verifications, FROM MEMORY).

  Also spell out what is allowed: a certificate over a real interval of conductors, q-free like CMP-2's bands (safeguard S1
  of 10-25), counts.
- **U4 (no h = 1 hypothesis in the strip).** Under h(-d) = 1 with d in [ceil(d_M(sigma0)), 653], the zero-location
  corollary in rcs_curve.py forces a real zero of L(s, chi_{-d}) in (sigma0, 1).
  - So "h(-d) = 1 implies no real zero in (sigma0, 1)" is, for each such d, EQUIVALENT to h(-d) != 1.
  - A strip assumed only under h = 1 is the cutoff restated, not a strip: a collapse, KT-Q78 (5).
  - The Track Q statement must be unconditional in d, as q78_quadratic_real already is. Say so explicitly.

**Proposed text** (replacing the uniformity bullet):

> **Uniformity.** Above 652, 7/8 already supplies the zero-free input (CN-1: d <= 652). So T-565 needs the strip only for
> d in [565, 652]. That range has 26 fundamental discriminants, and genus theory and the inertness of 2 and 3 under h = 1
> leave three: 571, 619 and 643 (h = 5, 5 and 3; bb COMPUTED). Checking them one by one is a finite search, equivalent to
> computing three class numbers, and **does not count**. This covers class numbers, sign checks of L(sigma, chi_{-d}), and
> citing per-d real-zero computations. For T-565 to measure a method, sigma0 must be one literal for which the strip is
> proved, unconditionally in d, for all d >= D with D <= ceil(d_M(sigma0)). Report D0 = max(D, d_M(sigma0)). The proof
> must use no property of an individual d. A certificate over a real interval of conductors (q-free, as CMP-2's bands)
> counts; a per-integer check does not. A strip assumed only under h(-d) = 1 is excluded. On [ceil(d_M(sigma0)), 653] it
> is equivalent to h(-d) != 1 (the zero-location corollary of rcs_curve.py), so it would restate the cutoff (KT-Q78 (5)).

**The integer step.** In terms of real D0, sigma0 < 0.8600403 gives D0 < 565, which beats the released cutoff. To exclude
a further fundamental discriminant (564), sigma0 < 0.8598448 is needed. A one-line note under the table would help.

## 3. The Track Q statement (F0)

As written, the shape is not on Mathlib's own objects. "fundamental discriminant -d" and chi_{-d} are not Mathlib
definitions. A hand-made definition in the statement is a trust surface, and it would need a mirror and a truth test. Use
instead:

    theorem q78_quadratic_real {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (hχ : χ ^ 2 = 1) (hχ1 : χ ≠ 1)
        {σ : ℝ} (hσ : (σ0 : ℝ) < σ) : DirichletCharacter.LFunction χ (σ : ℂ) ≠ 0

with sigma0 an explicit literal.
- **Real non-principal characters.** chi^2 = 1 with chi != 1 covers chi_{-d}. Imprimitive characters add nothing: their
  extra Euler factors 1 - chi*(p) p^{-s} vanish only on Re s = 0.
- **Odd characters.** The tenth-discriminant use needs only odd characters. Add `(hodd : χ (-1) = -1)` only if a method
  turns out to be parity-specific.
- **Drop h1 (sigma < 1).** Mathlib already covers Re s >= 1 for chi != 1 (`DirichletCharacter.LFunction_ne_zero_of_one_le_re`;
  check the name at the pin).
- **The bridge to CN-1.** CN-1 must already apply OpenAI's all-Dirichlet theorem to its own chi_{-d}, so the same bridge
  serves (FROM MEMORY; confirm in the CN-1 source).
- **Same-file comparisons.** Put kernel-checked sigma0 < 7/8 and sigma0 < the as-of record (now 349843/400000) in the same
  file, as KT-Q78 (0) asks.
- **A kernel-checked downstream "D0 < 565"** also needs CN-1's CS reduction re-instantiated at sigma0, with new proved
  enclosures of Gamma(sigma0 - 1/2)/Gamma(sigma0), zeta(2 sigma0) and zeta(2 sigma0 - 1). The table itself is Arb. The
  sentence "a second, independent route below 570" (line 603) should say which of the two it means.

## 4. How Track Q meets KT-Q78

- **K1 (statement clause).** KT-Q78 (0) prescribes q78_dirichlet and q78_zeta, which a Track Q result cannot meet. Line 603
  ("passes (0)-(9)") needs a clause **(0Q)**: for Track Q, the F0-reviewed q78_quadratic_real above replaces (0)'s
  statements. Everything else in (0) stays: the literal, same-file comparisons, and the gains over 7/8, B_L and the record.
- **K2 (controls; the main finding of this section).** The tampered-statement control in (3) and the kernel DH control in
  (4b) use DH's zeros 0.808517 + 85.699i and 0.89775 + 2442.530i. They are **not real**. They cannot refute "no REAL zero in
  (sigma0, 1)", so they calibrate nothing for Track Q.
  - **What to use instead.** Track Q needs an object with a REAL zero above sigma0. Q4's own family supplies one: the
    principal-form Epstein zeta functions. These have nonnegative coefficients, a functional equation and the CS expansion,
    and they fail exactly the Euler-product step, since Z_Q = 2 zeta_K iff h = 1.
  - **bb's certified examples** (Arb; the pinned M +/- B of rcs_edge, which bound Z_Q/2 for the principal form whatever h
    is; the bound uses DLMF's K_nu monotonicity, CITED):
    - x^2 + xy + 143 y^2 (d = 571, h = 5): Z_Q > 0 at 0.861099 and < 0 at 0.861299. A real zero in (0.86110, 0.86130),
      just above T-565's 0.8600403.
    - x^2 + xy + 251 y^2 (d = 1003, h = 4): a real zero in (0.90824, 0.90844), above 7/8. This one object controls every
      sigma0 < 0.908.
  - **The Lean side.** Two signs suffice, by the intermediate value theorem. HCN's CS formula for every positive definite
    form, with explicit remainder (FROM MEMORY), should make this a kernel-checkable sign change. It is a feasibility item
    for Track Q's F0, and it does not depend on DHZ-1.
- **K3 ((4a) for Track Q).** The named failure step is where the argument uses zeta_K = zeta · L(s, chi), or
  multiplicativity of the coefficients. Run the argument on the principal-form Z_Q for d = 571 and d = 1003, where that
  factorisation fails, and also on EP5 and EPQ2. An argument that goes through on Z_Q is killed (S-Q2).

## 5. Q1-Q4

- **Q1 (S-Q1).** bb agrees with the lead's preliminary finding. The high side moves the target's reciprocal into
  Re s > beta_* at every height, so a real-zero-only hypothesis cannot enter OpenAI's architecture. A family restriction to
  quadratic targets looks formal (the numerators need only entireness) and changes no exponent unless a constraint depends on
  the character's order. That point is for Track A to confirm. The section 5.2 consequence follows: Track Q has **no named
  method**.
- **Q2 (positivity).** Split it in two:
  - **(i) Positivity without the factorisation.** The question is already answered, COMPUTED. Principal-form Z_Q have
    nonnegative coefficients, continuation and a functional equation, and they have real zeros at sigma_d, which tends to 1
    as d grows (section 4's examples; rcs_curve's corollary). So positivity alone gives no fixed strip. This is a concrete
    obstruction and is stronger than "the parity barrier".
  - **(ii) Positivity with zeta_K = zeta · L** (Landau, Page, Deuring-Heilbronn). These give at most one exceptional zero, of
    shape 1 - c/log q: the exceptional-zero barrier itself. Keep parity and CORE (Phase) as context. Read any
    Siegel-zero/parity source at source before citing it.
- **Q3 (moments).** Conrey-Soundararajan's family is L(s, chi_{8d}) with d > 0 odd squarefree (FROM MEMORY), that is EVEN
  characters. The tenth-discriminant use needs ODD characters chi_{-d}. When Q3 reads the paper at source, record the
  family's parity, and whether the method transfers to odd characters, alongside the proportions-only obstruction.
- **Q4 (calibration).** The direction is now right: there is a real zero for k > 4 pi e^{-gamma}.
  - bb confirms the constant analytically. At s = 1/2, for k = sqrt(d)/2, Z_Q(1/2) = 2(gamma + log k - log 4 pi) up to the
    Bessel term, so M(1/2, d) = gamma + log k - log 4 pi. bb checked this in Arb against the pinned M: 0.0096472 at d = 203,
    -0.00030335 at d = 199 and 0.5267388 at d = 571. So the main term's sign changes exactly at k = 4 pi e^{-gamma} = 7.0555. The Bessel term is about e^{-2 pi k}, around 1e-19,
    and does not matter. That squares with the lead's mpmath grid.
  - The zero of the principal form sits at sigma_d with d_M(sigma_d) = d, up to the Bessel term (bb, section 4). The lead's
    0.8125 for d = 399 against sigma_399 of about 0.813 is consistent with this.
- **Budget (recommendation; the user's call).** Q1 is mostly done (the source finding), Q2(i) is answered, and Q3 is
  literature only. So Track Q, as specified, is a memo of obstructions. bb recommends:
  - budget it at **at most 1 agent-day** (S-Q3: 1 day, not 2);
  - unless a specific non-OpenAI method is named before the gate, in which case it gets its own F0 review.

## 6. Wording

- **Line 4.** "which would beat the determinant method" should read "which would beat the released cutoff q < 565". After
  the v1.4 correction, the determinant method itself may go lower.
- **Line 594.** "0.0147 below the as-of record" uses the 10-22 record. Against the 10-26 record 0.8746075, which the table
  now carries, the gap is 0.0146. Name the record and its as_of.
- **Line 616.** "Any sigma0 < 1 for this statement would be new" contradicts the next sentence: OpenAI's 7/8 already gives
  sigma0 = 7/8 for it. Say "any sigma0 below the as-of QRH record". Also, "(1 - beta) log q >= c (Siegel-type)" is not
  Siegel's theorem, which is ineffective (q^{-epsilon}). This is the explicit no-Siegel-zero shape (e.g. Banks, as in the
  CMP-1 survey). Say "no-Siegel-zero type".
- **Line 675.** "the strongest form of 'no Siegel zeros' yet" should read "the widest uniform real-zero-free strip for
  quadratic characters". The current wording could be read as stronger than QRH.
- **The v1.4 preamble.** Its framing outruns its evidence.
  - "So the determinant method is NOT at its limit" should read "is not shown to be at its limit". The +0.0019 at degree 32
    has no mode error and no section 8.1 check; the degree-32 conditioning is unchecked; and the eps scalings are proxies.
    The lead lists these caveats.
  - Lever (i) needs a signed mode error about ten orders of magnitude below X1-abs's 4e7 at degree 28 (4e7 against
    +0.0019).
    That is a research step, not a parameter.
  - CMP-3 is a separate proposal to the user, and bb has not reviewed it.

## 7. Not covered

- CMP-3: not yet written.
- The E-B pre-registration protocol: pending, and bb will review it when sent.
- Sections 0-6: unchanged since v1.
