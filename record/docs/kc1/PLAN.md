# KC-1: a kernel-checked proof of the analytic cutoff q < 548, conditional on stated explicit prime bounds (v1.3; **KT-KC1 v1.1 IN FORCE**: the user approved v1 ("Kill test approved") and the v1.1 amendments ("Approve v1.1"), 2026-10-26, after bb's review c9d23e3f; the user chose to PROVE Mertens' E in Lean, so there is no P7 hypothesis)

Author: the lead, 2026-10-26. Status: a PROPOSAL. Nothing is built until bb has reviewed this plan and the user has approved
KT-KC1. Agents are available after Wed 2026-10-28 16:00 ET. Lean only through `ARDA_LEAN_SLOTS=1 leanlock`, with
`df -g /` checked first, and never `lake update`.

## 0. Target and honest frame

**The user's decision (2026-10-26).** Asked "Which kernel-checked statement should we aim for?", the user answered "Conditional on
prime bounds (Recommended)":
- kernel-check the whole determinant argument and every band;
- take the published explicit prime bounds as explicit, named hypotheses IN the Lean statement;
- audit the closure to show that no finite classification above 548 is used.

**Why conditional.**
- The bounds the cutoff needs rest on large computations: BKLNW 2021 sums primes to 7e11, and Büthe 2018 uses the zeros to height
  1e11. Neither can be redone in Lean's kernel.
- Even RS 1962 rests on Lehmer's 25,000 zeros and on computed prime tables.
- In PrimeNumberTheoremAnd (pin c39a7511), the explicit theta, psi and Mertens bounds rest on trusted-numerics `sorry`s.
- So no unconditional kernel check exists today, at 548 or even at 565 (CMP-2 K feasibility, REVIEW_CMP2_R0_LOG entry 18).

**Why a closure audit is essential.** Our first entry already proves the full class number one theorem in Lean. A bare theorem
"h = 1 => |D| < 548" would therefore be trivially provable from it. The KC-1 theorem is meaningful only with a closure deny-list
showing that the proof of the range [548, 652] goes through the determinant bands, NOT through any finite classification, any
class-number enumeration, or CN-1's finite modules. The same discipline was used for the determinant route
("no L-series constants in the closure").

**What it would be.** Kernel-checked, conditional on stated published explicit prime bounds (BKLNW 2021, arXiv v2; Büthe 2018,
arXiv v2), with the 7/8 theorem entering only through CN-1's kernel-checked d <= 652.

**What it would not be.** It would be no proof of the prime bounds themselves, and no human check of the argument.

## 1. The statement (F0; for bb's review BEFORE any proof work, then the user's read-back)

- **The hypotheses.** A Lean structure `ExplicitPrimeBounds`: a conjunction of Props on Mathlib's `Chebyshev.theta`, each with its
  source and page in a docstring, transcribed from the double-transcribed S2 data (cmp3/S2/transcription_reader1.json, matched by
  bb's reader 2). Only the bounds the certificates use are included:
  - (P1) theta(x) <= (1 + 193379/10^13) x for all x >= 0. BKLNW Cor 2.1, bumped.
  - (P2) the BKLNW Table 13 rows used, each as "theta x - x > -D_k x/(log x)^k for x in [a, b)", bumped, EXCLUDING the
    erratum D_4[1e8, 1e9).
  - (P3) x - theta x <= 195/100 sqrt x for 1427 <= x <= 10^19. Büthe (1.6), from 1427 (the printed 1423 fails).
  - (P4) the BKLNW Table 14 (k = 0) rows used, bumped.
  - (P5) |theta x - x| < M2 x/(log x)^2 for x > 10^19, with M2 = 37980/10^9. BKLNW Table 15, bumped. [v1.1: the factor x was
    missing from this text (the Lean draft was right); strict > as in the source.]
  - [v1.1] (P6) theta x < x for 1 <= x <= 10^19 (Büthe (1.7)). The Mertens partial summation uses it (bb M1).
  - [v1.1] (P7) Mertens' constant E: the limit exists and lies in RS 1962 (2.11)'s value, with a one-unit outward margin (bb M2).
    The gap is about 1:1 sensitive to E. **The user's decision (2026-10-26): PROVE E in Lean** (workstream L9), so there is no P7
    hypothesis. The fallback to a cited P7 needs a re-F0 and the user's read-back.
  - [v1.1] FULL tables are kept (113 Table 13 entries, 33 Table 14 rows). Trimming would change the statement and need a re-F0.
  - Each hypothesis is a plain inequality on the reals, not an axiom: it appears as a hypothesis of the main theorem.
- **The theorem.** `theorem kc1_cutoff (H : ExplicitPrimeBounds) {m : ℕ} (hm : Squarefree m) (h1 : classNumber (Q(sqrt -m)) = 1) :
  disc < 548`. It is stated in the same vocabulary as the CN-1 challenge file, reusing its definitions verbatim. The exact form is
  fixed at F0.
- **Tampered statements and load-bearing controls:** see F0/F0_NOTES.md finding 2 (lead correction, 2026-10-26). "Cutoff 547" is a
  TRUE statement (proof-side control only), and "1.94" was the wrong direction. The load-bearing control is RS-strength bounds
  making [548,550] fail.
- **Vacuity rule (F0 finding 1):** every hypothesis instance must be checked TRUE at its endpoints and degenerate points, under
  Lean's semantics.

## 2. Assets to reuse (in tenth-discriminant, all kernel-checked)

- **Determinant route (determinant/formalization, ELEM, about 7.1k lines):**
  - Green's derivative matrix;
  - `pow_dvd_minor`: divisibility at inert primes, via G = z^p - w only;
  - the unitriangular row change;
  - `nonvanishing`: van Dijk's argument;
  - an auxiliary-prime count with a split bound (in the regime q^4 < R);
  - a simple size bound;
  - Mertens-type prime modules on Chebyshev.theta.
- **First entry and HCN:**
  - CN-1: Epstein and Chowla-Selberg with an explicit remainder; numerics (EM zeta, Bohr-Mollerup Gamma); the analytic d <= 652.
  - HCN (about 21.9k lines with vendored CN-1): a general Chowla-Selberg for every positive definite form, with a remainder.
- **Infrastructure:** the Telperion emitters (scaled_interval_eval, rational certificates) and the LeanCert-style interval methods.

## 3. Workstreams (proposed; agents after the gate)

| id | what | reuses |
|---|---|---|
| L0 | F0 statement and hypotheses; deny-list design; tampered statements. bb review, then the user's read-back. | CN-1 statement file |
| L1 | **Arithmetic core.** Extend ELEM's divisibility to the higher Frobenius factors H1 = z^{p^2} - z and H2 = w^{p^2} - w, with the loss count (V1)-(V3). Add the factorial feedback: falling factorials at split primes, k! in the columns, the smoothed T. | ELEM Divisibility, Count |
| L2 | **Size bound.** The entry inequality with psi (both regimes), lattice-cell integration, B, K(j) with a certified rational bracket for K(1/9) (monotone Riemann sums), and G_s. | ELEM Size, Leibniz |
| L3 | **Auxiliary-prime sieve.** The Bonferroni test G(x) > 0 at both ends, with the A, B, C terms, using hypotheses P1-P4 for theta. | ELEM Count/AuxPrime, Lattice |
| L4 | **Assembly per row and envelope.** T(R) >= alpha log R - beta/4 log q - K, the transfer to scales, and the 8-stage envelope L(x) as an inductive statement with per-band rational data. | -- |
| L5 | **Outer comparison.** Under h = 1, zeta_K = zeta(2s) + A_q(s); the split-prime Dirichlet series; the kernel-average identity (Laplace transforms of a positive kernel); the upper bound H_q from the CS main term at s = 1 + d + je; the Poisson modes with the K-Bessel bound (X1-abs); the ramified term; the S2c Mertens bound by partial summation from P1-P5. | CN-1/HCN CS, Epstein, Bessel bound, numerics |
| L6 | **Band uniformity.** The section 8.1 Taylor-model certificates on cells, and H-monotonicity, as rational interval certificates. | Telperion emitters |
| L7 | **Band certificates.** All nine bands [548, 652] re-certified under ONE hypothesis set (the modern profile). The released [565, 652] bands are re-run under the modern profile, so the RS hypotheses are not needed. Emitted as Lean data plus kernel-checked inequalities. | cmp3/S2 code |
| L8 | **Assembly and audit.** [548, 652] from L7, plus CN-1's analytic d <= 652, plus a closure audit with the deny-list (no CN1/HCN Finite modules, no class-number enumeration, no native_decide); Comparator with both kernels; tampered statements. | CN-1/ELEM audit scripts |
| L9 | **[v1.2] Mertens' constant E in Lean** (the user's decision). Prove a TRUE enclosure of E, e.g. RS 1962 (2.11) p. 65's -1.332582275733221 +/- 1e-15, or a tighter one from the series (bb and the lead both computed E = -1.33258227573322088176582877607...; the earlier [..088, ..086]e-17 ball EXCLUDES it by 1.77e-18 and must not be used), as the pilot's precision budget requires, from E = -gamma - sum_p sum_{k>=2} log p/p^k: exact primes to about 1e5, a certified tail via P1/P2, and gamma to about 1e-9 (a new lemma if Mathlib's bounds on eulerMascheroniConstant are too weak). Priced in the pilot. | Mathlib eulerMascheroniConstant, ELEM Primes |
| R | bb's independent replay (its own build, Comparator, controls); then the user's read-back; release only on the user's word. | -- |

## 4. Kill test KT-KC1 v1 (PROPOSED)

A KC-1 claim counts only if every item holds:
- **0. Statement.** It is F0-reviewed by bb before any proof work, and read back by the user. The hypotheses are transcribed from
  the double-transcribed S2 JSON, with a program diff against it recorded. [v1.1] Every hypothesis instance is checked TRUE at its
  endpoints and degenerate points under Lean's semantics (bb's bb_f0_truth.py found all of P1, P2 (47/47 to 1e9), P3 and P4 TRUE).
- **1. Axioms.** Only propext, Classical.choice and Quot.sound, checked by a closure walk cross-checked against collectAxioms. No
  sorry, no native_decide, no new axiom. No module re-declares a target name (the #print axioms cache footgun).
- **2. [v1.1] STRUCTURAL audit (A1-A4, bb).** A name deny-list alone is NOT enough: the theorem is finitely decidable on
  [548, 652] given d <= 652 (only 571, 619 and 643 survive the congruence conditions), and a fresh finite proof could be written
  inside KC-1. So:
  - **A1.** `KC1.bands` is FIELD-FREE, in a real q: for all q in [548, 652] there is frozen data D with Admissible D q and
    Contradiction D q. Its closure has no NumberField, classNumber or discr constant (mechanical check).
  - **A2.** `KC1.bridge` is UNBOUNDED: for all K with h = 1, Admissible D |discr K| implies not Contradiction D |discr K|, with no
    upper bound on |discr K| among its hypotheses. Its closure is deny-listed: CN1.Finite.*, classNumber_eq_one_iff*,
    disc_le_652*, Assembly.Positivity, OAI Nonvanishing and SiegelZeros, ELEM's main theorem and sieve, and HCN's finite and
    classification modules.
  - **A3.** The proof term of cutoff_548 is mechanically `assemble bands bridge disc_le_652`. disc_le_652 is restated in a KC-1
    module that imports only CN1 Numerics.Glue, Epstein.Bridge and Assembly.Positivity, so the import graph itself is Finite-free
    (bb: CN-1's Core.lean imports CN1.Finite.Bridge, so it is not used directly).
  - **A4.** Negative controls of the audit must be REJECTED: a bridge' using the classification; a finite-check cutoff'
    (fails A3); a bands' with a NumberField constant (fails A1).
- **3. Comparator.** Both kernels (nanoda and Lean) accept the true statement. The tampered statements are REJECTED, or fail to
  elaborate, as F0 specifies.
- **4. [v1.1] The hypotheses are COLLECTIVELY load-bearing.** Replacing them by RS-1962-strength bounds must make the [548, 550]
  certificate fail (P0 showed this numerically). The prime inputs are saturated, so a single small weakening need not break it.
- **5. Numerical fidelity.** Every Lean band certificate's gap agrees with CMP-3's FREEZE v1 (or a re-run under the modern profile
  for the released range) to the certificate's stated precision.
- **6. Independent replay.** bb builds in its own clone and sandbox, runs Comparator, the audit and the controls, and replays one
  band certificate from its own emitted data. [v1.1] L7 re-freezes all nine bands under one profile, so bb's numerical S5 covers
  all nine.
- **7. Governance.** Nothing public without the user's word. The label is "kernel-checked, conditional on the stated published
  prime bounds".

**Stop rules:**
- K1: F0 is not agreed. No work starts.
- K2 [v1.1], the pilot (bb), on the BINDING band [548, 550] (margin 1.33e-3 against X1 1.56e-3), not the easiest:
  - first a precision budget in Python Arb: bisect the precision until the frozen certificate fails, and record S = sum |c_j| F_j
    (bb's estimate: 165-200 bits);
  - then time four units in the kernel: U1, the final inequality at Q0; U2, the worst section 8.1 cell; U3, one sieve row;
    U4, one envelope stage;
  - apply K2 to the extrapolated per-band total U1 + 8 U2 + 35 U3 + 8 U4 (over 24 h or 64 GB: re-scope);
  - also price the positive-kernel QUADRATURE form, which avoids the 1e45 cancellation (it agrees to 2e-15 in CMP-2);
  - inventory the transcendental constants, mapping each to a CN-1/HCN enclosure or a new lemma.
- K3: the closure audit cannot exclude the finite classification, i.e. the statement collapses. Stop and redesign.
- K4: budget. 30 agent-days without the L1-L5 core closing; stop and report.

## 4b. v1.3 (the user's decision, 2026-10-27): SPLIT into KC-1a and KC-1b, with a verifier architecture

See schedule/WEDNESDAY_PLAN.md, decision 3.
- KC-1a = L1-L4 plus L9 (the arithmetic core, field-free). It is releasable only with its own F0 and the user's read-back.
- KC-1b = L5-L8 (outer analysis, band certificates, audit, cutoff_548).
- The K2 pilot now also produces the CONSTANT INVENTORY, and tests the verifier-theorem design (bands as data checked by kernel
  computation).

## 5. Effort and order (rough)

- L0: lead plus bb, about 1 day, before the gate (planning).
- The pilot first: L7 for one band plus L6 for one cell, to price the kernel numerics (K2).
- Then L1-L5 in parallel, with L8 last.
- Rough total: 20-30 agent-days, which is substantial. The largest risks are L5 (the outer analysis) and L7 (kernel numerics at
  this precision; the kernel coefficients cancel at about 1e45).

## 6. Decisions for the user (after bb's review)

1. Approve KT-KC1 v1.
2. Priority against Q78-1, and against a release of q < 548 (v1.4.0): before, after, or in parallel. Recommendation: release
   v1.4.0 labelled NOT kernel-checked as soon as the paper is ready, with KC-1 following as a later version. KC-1 is weeks of work.
