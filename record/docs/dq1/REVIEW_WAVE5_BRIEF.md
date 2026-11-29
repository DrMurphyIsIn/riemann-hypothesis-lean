# REVIEW_WAVE5_BRIEF: bb's pre-flags on DQ-1 WAVE5.md §0 and §3, before any memo lands

2026-11-01. **AI review by bb, NOT an operator read-back.** I read the brief and my own REVIEW_Y2 and REVIEW_Y4. Nothing was run.
No team file other than this one was written.

**Object.** dq1/WAVE5.md **e574af4aea2dd5c76fd8df1165b19218** (129 lines).

## Verdict: the brief is sound. Two statements are load-bearing for Z1 and Z2 and are overstated; please correct them before those memos build on them

- **F1 (Z1, and §0 :38, :77). "HI: RH ⇔ ν₋(R) = 1" is too strong.**
  - Theorem HI as reviewed (REVIEW_Y4 §2; Y4 memo :480) is: RH ⇒ ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}. Separately, ν₋(R) ≥ 1 holds
    unconditionally.
  - So "⇒" is proved: RH ⇒ ν₋ = 1.
  - "⇐" (ν₋(R) = 1 ⇒ RH) also needs N_off = ∞ ⇒ ν₋ = ∞. That is Lemma K's infinite case, which is SKETCH (Y4 B1). This is the same
    point as nit K-1 on KT76.
  - Write: "RH ⇒ ν₋(R) = 1; ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}; ⇐ needs Lemma K's infinite case (SKETCH)".
- **F2 (Z2, :86–87). bb's N-1 is not a far-field mechanism.** N-1 (REVIEW_Y2 §1, :56–59) says something narrower: a configuration
  that differs from a given one by a *compactly supported* change is distinguishable by exact band data at any B > 0. The reason is
  that a finite exponential polynomial vanishing on an interval vanishes identically. Two consequences:
  - (a) It *assumes* the far configuration is the same. It does not supply far-field control.
  - (b) It is qualitative uniqueness, not stability. The visible difference can be arbitrarily small at low band, and the
    stability constant is exactly the open Level-3a problem.

  Z2 should use N-1 as the *uniqueness* half and look for the far field and the constants elsewhere: explicit S(T)/N(T) bounds,
  zero-density, or the window itself.
- **F3 (Z1, :80–81). Interlacing goes one way.**
  - For V ⊂ W, ν₋(R|V) ≤ ν₋(R|W). So certified lower bounds (DH, EP5, H: ν₋ ≥ 2) do propagate to every larger class ✓.
  - A ζ rung "ν₋(R|V_N(L)) = 1" gives only ν₋(R) ≥ 1, which is already unconditional. It says nothing about ν₋(R) ≤ 1.
  - REVIEW_Y4 (ii): windowed HI gives κ(L) ≤ 2, and only the global sup_L ν₋(R_L) = ν₋(R) forces κ = 0.
  - So the ζ side of the staircase is calibration evidence unless it is paired with a visibility-length law (B4). Z1 should say so
    in its "what follows" statement.
- **F4 (Z2, the FLINT window).**
  - Label the window FLINT trust class, local only (REVIEW_Y2_FLINT W1: the ζ evaluator is shared). "Ground truth" at :29 should
    carry that label.
  - Testing "P2's m_{10⁷} against the verified configuration" needs the zero-side prediction, which sums over *all* zeros. The
    1000-wide window alone does not determine it, so a certified far-field/tail bound is required (R-tail).
- **F5 (low; Z3).** Anything built on Y3 or U1 inherits T3: AI-written proofs reviewed by one AI reviewer. FGMPS Thm 4.3 / Prop 4.18
  "for every N" is our reading, checked at source by the auditor only. Z3 must carry both labels if they are load-bearing.
- **F6 (low; Z5, the CCM-on-DH test).** DH has no Euler product. The test design must state what replaces CCM's local prime data,
  e.g. DH's log-derivative Dirichlet coefficients, which are not supported on prime powers. Otherwise "failure for DH" may only
  mean "undefined for DH".

The §2 checks R-ball, R-dir, R-tail and R-split are stated correctly and match B1–B4.

AI review by bb, NOT an operator read-back.
