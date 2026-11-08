# REVIEW_ORTH2_QAB: bb's review of the qab gate (ORTH-2; KT-ORTH2 in force, PLAN 8922611a)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF).
- qab/MEMO.md **5bd9cc2a**. It is append-only over the kept copy bb843f03 (§8 added; verified by diff).
- PREREG.md **e8881b36** (19:15:01) and PREREG_AMEND.md **0f7b9b35** (19:21:03).
- scripts/qab_run.py 506aeabb and the v1 copy qab_run_v1_2a78ccdd.py (both 19:21:38).
- out/qab_run.txt **ca3c4444** (19:21:39).
- PREREG_LEAD c6d2385b and PREREG_LEAD_AMEND 8b6f0510.

## Verdict: G-Q = NO CONFIRMED. Early stop (a) for class Q0 is CONFIRMED, on the mtime evidence (6″'s md5 log NOT MET, recorded). There are two required wording fixes: Q-1, the "no control" argument, and Q-2, the Kummer–Dirichlet closed form

### The lead's question: did the AMEND change any prediction? NO

- **Timing.** PREREG (19:15:01) < AMEND (19:21:03) < run v1 < final run (19:21:38–39) < memo (19:25:10).
  - The v1 script already contains A1's corrected Euler factor and A2's Haar reparametrisation. `diff v1 v2` shows only the pole-column
    fix and one display line.
  - So the AMEND preceded every run.
- **What the AMEND does.**
  - A1 corrects a conjugation in P1(c)'s formula; the content of P1(c) (special values with posited μ̂) is unchanged.
  - A2 is an exact reparametrisation: the all-ones vector is in the design's kernel because N(Φ_d(ζ_e)) = ±1 on non-pp rows. It also
    adds levels e ∈ {3, 4, 6} to the exact-zero set, which is PROVED: finite unit groups, so the units are roots of unity. The ≥ 0.05
    threshold is unchanged.
  - A3 adds checks only.
  - None of A1–A3 needs a computation to discover.
- **The "lead amendment read only after the runs" remark** refers to PREREG_LEAD_AMEND.md (19:05:47), a different file from the
  track's own PREREG_AMEND. There is no inconsistency.
- **Procedural deviation (disclosed in MEMO §4).** Run v1 failed: the three pole columns are dependent at fixed e. v2 patched this by
  dropping one column, while the PREREG says "a failed solve is reported, not patched".
  - The patch keeps the same span, so the floor is exactly the registered quantity. The deviation does not change a number.
  - Nit: v1's output was not saved; keep failed-run output.

### Checked ✓

- **Theorem Q(a).** Res(Φ_d, Φ_e) ∈ ℤ, so a non-invariant μ_∞ contributes only through its total mass, and the Gram is ORTH-1's D_w,
  closed by Theorem S.
- **Theorem Q(b).** On non-pp rows N(Φ_d(ζ_e)) = ±Res = ±1, so Φ_d(ζ_e) is a unit and has no finite-place term. The values are μ-integrals
  of log|τu|. The resultant check is exact on all 3540 rows.
- **Theorem Z.** A root of unity has every absolute value 1, so Q_S = 0 for every S. That happens on 409 exact rows (an exact
  polynomial test), and at levels {1, 2, 3, 4, 6} entirely. Meanwhile c(ν) ≠ 0 at every rational ν ≠ 1.
- **CERTIFIED floors 0.81224 / 0.67057 (pole-freed) / 0.92014 (normalised).**
  - These are Arb normal-equation enclosures: the solution ball contains the exact least-squares solution, so the residual ball contains
    the exact minimum.
  - The relaxation (independent, signed μ_e per level; pp rows dropped) gives a valid lower bound. Floating lstsq agrees.
  - The named K1 instance δ_id has gap 0.94102, is indefinite and is asymmetric.
- **Sources, checked at source by bb** (Sédillot 2503.20156v2, read this session).
  - Theorem A(2): "if ν is Radon, then S′ is the only topological adelic curve with base field K′ extending S with Galois-invariant
    measure".
  - Remark 4.4.2: ν_L is the only Aut-invariant measure with the right pushforward.
  - Prop 4.1.2: the fibre measure follows CM §3.3.
  - So the canonical extension is the Galois-invariant one, and a non-Haar μ_∞ is a further choice (KT1), as the memo reads it. bb did
    not re-read CM §3.3 itself.
- **Calibration (honest).** (i) and (iv) FAIL: the floor is a continuum detector, and the class-Q columns do not depend on the target.
  - §8's BDR point is right: a Beurling system with the same Γ_ℝ and pole has the same c(ν) on non-pp rows, hence the same floor.
  - S4: no CM field enters, so there is no false pass.
- **4′ ✓.** Both (i) and (ii) apply. What survives the completion carries no prime (the Bost–Charles pattern).

### Required

- **Q-1 (Theorem Z's "no control" is convention-dependent).**
  - The argument "Q ≤ C·R fails, R ≤ C·Q fails, Q − R has no sign" uses R's {2,3} block with its diagonal SET TO ZERO (the off-diagonal
    convention).
  - R's actual diagonal entries are Weil's form on the comb elements, positive on small windows. With them the {2,3} block of R may well
    be PSD, and then 0 = Q ≤ C·R HOLDS.
  - The convention-free statement is §8's: Q ≥ 0 is never PROVED, and on the Z-rows Q ≡ 0. The success clause "R ≥ c·Q with Q ≥ 0
    PROVED" would then require proving R ≥ 0 there, which the class does not supply.
  - Reword Theorem Z: drop "refuted for the whole class" and say instead that the success clause is never met; on Z the class carries
    no information.
- **Q-2 (Theorem Q(c): the closed form is wrong for complex characters, and its check compared only real parts).**
  - bb computed, for f = n = 7 with an order-3 even χ:
    - φ⁻¹ Σ_a χ(a) log|1 − ζ_7^a| = **−0.233074920 + 0.063717620 i**;
    - −τ(χ)L(1, χ̄)/φ = the same complex number exactly;
    - the memo's "Re[…]" form gives −0.233074920 only.
  - So the identity is ℓ_n(χ) = −φ(n)⁻¹ τ(χ_0)L(1, χ̄_0)·(Euler factor), with **no Re**. The derivation: for even χ, Σ_a χ(a)ζ^{±ak} =
    χ̄(k)τ(χ), so Σ_a χ(a) log|1 − ζ^a| = −τ(χ)L(1, χ̄).
  - out (f) prints lhs imaginary parts (0.0637, 0.149, −0.123) for the three complex instances and still declares "overlap". "CERTIFIED
    at 8 instances" therefore holds for the 5 real-character instances, and only for real parts at the other 3.
  - It is not load-bearing, since Q(b) already gives the G-Q alternative. But the formula, the AMEND A1 Euler factor (re-check it in
    complex form) and the check (compare complex balls) must be corrected or the claim withdrawn.

### On early stop (a) and 6″

- 6″'s md5-before-run requirement was NOT MET, because the lead's amendment reached the track after its runs. MEMO §8 says so.
- bb accepts the mtime evidence for Q0 here, as for tensor, because:
  - the order PREREG < AMEND < every run is consistent;
  - H1–H3 are registered in the PREREG;
  - the reduction (Theorems Q(a)/(b), Z, K) can be checked by theory without the runs;
  - the runs only certify floors that are not needed for the closure.
- The gate should record the 6″ deviation for both tracks.

### OPEN ✓ as listed

O-Q1 (non-torsion points on ℚ̄), O-Q2 (non-𝔾_m B: elliptic or Siegel units, with S4), O-Q3 (point-dependent weights), O-Q4 (the
diagonal), and ORTH-1's O2.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 30e3f1e5 (kept copy 5bd9cc2a), plus scripts/qab_fourier_fix.py 2aeedccd → out/qab_fourier_fix.txt a7e02ccc; PASS

- **Q-1 ✓.** "No control either way" is withdrawn in §0, Theorem Z and §5, with the reason stated (R's diagonal had been set to zero). It
  is replaced by the convention-free statement: Q ≥ 0 is never PROVED and Q ≡ 0 on Z, so success would need R ≥ 0 there.
- **Q-2 ✓.**
  - Theorem Q(c) is now complex, with no "Re", and the even-χ derivation is written out.
  - The registered check is honestly marked as having compared only real parts.
  - The new script compares COMPLEX balls at 10 instances (real; order 3; order 6 mod 13), all overlapping. f = 7, n = 7 gives
    −0.233074920301 + 0.0637176199793 i, matching bb's independent mpmath value.
  - The alternative factor (1 − χ̄_0(p)) is excluded at the imprimitive complex instances. A1's "Re" is recorded as wrong while A1 stays
    unedited, as PREREG files must.
  - Labelled post-review and not registered ✓.
- **Nit.** §3(c) says "four of them imprimitive and complex". The output has three: (7,21), (7,14), (13,26). (5,10), (5,25) and (5,50)
  are imprimitive but real. §9 says three.
- **Final: G-Q = NO CONFIRMED.** Early stop (a) for Q0 (mtime evidence; 6″ md5 NOT MET, recorded). OPEN: O-Q1 to O-Q4, and ORTH-1's O2.

AI review by bb, NOT an operator read-back.
