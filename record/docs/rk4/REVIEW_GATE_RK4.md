# REVIEW_GATE_RK4: bb's check of rk4/GATE_RK4.md (draft rev 0; read at f623174d) and of V4(a2) (N/V4/MEMO.md rev 1 80eaa746)

2026-11-07. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

## V4(a2): PASS (COMPUTED; OPEN)

- **Objects.**
  - PREREG 2193bca7 (12:20:33, before any run);
  - MEMO rev 1 80eaa746 (pre-edit copy 995b1561 verified; the diff is the "caps" wording only);
  - quadrature test re-run FAILS 0 (out 540a13c3);
  - v1_float e2ba4725 imported unchanged.
- **The PREREG's prediction** (the progression does NOT cap 𝒟) was HIT, and the control (target only fires everywhere) PASSES.
- **Logic ✓.** sup_𝒟 F > 0 means the configuration "target + progression + every other zero on the line" is detected by some d ∈ 𝒟.
  That configuration is admissible, so it is not a barrier. A positive sup on a finite grid suffices for "does not cap".
- **The huge sup values** (up to 1e95) come from large L, where e^{2ηL} terms dominate. The float omits the E and τ terms, which stay
  below the 10³–10⁴ level even at L ≈ 60 for T ≥ 3·10¹², so the sign is safe. bb checked the size of the pole bound.
- **The one cell killed at budget, and the n_adm = 0 cells,** are disclosed. Neither changes the outcome.

## GATE_RK4: verdict NO is FIT. §0 and §2 overstate in three places (G-1..G-3); fix them before the gate is final

### Required

- **G-1 (§2 entry 1, "Unconditionally, the window frame (class 𝒟) excludes nothing (Prop M-C)").** That reads as a PROVED barrier
  for 𝒟. The record supports less (V-1; P-3):
  - every detection inequality needs cluster control, which no source read supplies (M-C);
  - one admissible companion cancels each TESTED detector, per detector: V3's 72/72 CERTIFIED and M-C's Arb example;
  - an ∃∀ barrier for the whole 𝒟 is OPEN (V1: the full-𝒟 search at k ≤ 2 FAILED).
  - **Rewrite:** "Unconditionally, no window-frame law in 𝒟 yields an exclusion. Each detection needs cluster control that no source
    supplies, and one admissible companion cancels each tested detector (per detector). A single configuration cancelling all of 𝒟 is
    OPEN."
- **G-2 (§0, "Every conditional statement is dominated by the classical consequences of its own hypothesis (KT 6c)").** That is true
  of M-D (Ruling 1) and of V1's law (V-5 to V-7, SKETCH).
  - It is NOT established for N §6, the A′-class count at the DH exponent. Ruling 2 ruled it not a candidate because it is restricted
    with no reach (KT13), is the standard large-values principle under an RH-strength hypothesis, and is implied only for σ > 25/32.
    It did not rule that the classical consequences of A′ imply it below 25/32.
  - **Rewrite:** "Every conditional statement is either dominated by the classical consequences of its own hypothesis (M-D; V1's
    law, SKETCH) or restricted with no reach (N §6, Ruling 2)."
- **G-3 (§0, "Every track closed NO with a proved cap or a barrier").** M0, N, V2-A and V3 close with PROVED caps or certified
  statements. V1's and V4's barriers are COMPUTED and/or OPEN.
  - **Rewrite:** "Every track closed NO. The caps are PROVED (M-S, M-X, N1–N3, V2-A, V3 frame A); the barriers are per detector
    (CERTIFIED), scoped (V2-B, X ≲ 1.5–2.8 log T), or OPEN (V1's full 𝒟; V4's joint)."

### Nits (wording, n-M4/W-2-type scope)

- **§1 M0, M-N, and §2 entry 1.** "Certifies further, by log(A_1/a_0)": the gain tends to log(A_1/a_0) (0.511 for dlVP). The certified
  values are 0.219–0.469 (dlVP), 1.344 (K_4) and 1.25 (EFS_4). Write "by up to log(A_1/a_0) (the asymptotic value; certified …)".
- **§1 M0, the pole.** "It never supplies the positivity; that comes from Γ_ℝ at heights jT": add "in frame (A)". In frame (B) the
  argument is pole-carried (§2 entry 3).
- **§1 V2 and §2 entry 2, V2-B's scope.** Add D-3's qualifier: the whole-zero-side bound holds on the μ = 3 range at every ladder
  point, and on wider ranges only at large T (V2 rev 1 §R1.2).
- **§1 V1, locality.** "bb V-7 gives U ≍ log log t via the Γ-weighted explicit formula": add "(SKETCH, FROM MEMORY)". The bullet above
  labels the comparator, but this line reads as established.
- **Process.** No pre-edit copy of the gate was kept for 775da56c → f623174d. bb read only the current text, and relies on the lead's
  statement that the V4 row reference is the only change. Keep GATE_RK4_<md5>.md copies from now on.

### Checked ✓

- **The table.** Every record document and review md5 matches what bb reviewed: M rev 4 16b8de49; N rev 2 848f5de4; V1 MEMO e8534e33 +
  STOP_NOTE d00227ca; V2 rev 1b 82c0e4cc; V3 rev 2 19a57274; V4 rev 1 80eaa746; m0_lib da786b9f with test 025703a1 (58 OK).
- **§1's numbers** match the memos:
  - c_P ≤ 2.90;
  - M-C at η = 0.49 (+2374.606 → −30937.140);
  - R = 34.82;
  - k_D ≤ 6 against n(r) 12–3300;
  - n_adm 0.29–0.56·A log T and 114–11 557 companions against 3–533;
  - c_∞ = 0.0138 B^{−2/3};
  - PV2 0.33;
  - 72/72;
  - V4's sup > 0.
- **§2 entry 4**, the process entry, is accurate and appropriately candid: the slip passed the agent's checks and bb's Phase I review.
- **§3 and §4.**
  - NO.
  - Hold RK-4 open with RK-2/3, with the user deciding.
  - No CORE edit. KT87 by round order (ORTH-1/2 = 83/84, RK-2 = 85, RK-3 = 86; GATE_RK3 :92).
  - The OPEN items are listed.
  - Nothing public.
- **Governance.** The standing approval is relayed. bb treats it as covering internal steps only, and the gate is consistent with
  that.

**Final.** PASS after G-1..G-3 and the nits, applied as worded. No re-check is needed if so.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-07): GATE_RK4 rev 1 da455aab (pre-edit copy GATE_RK4_f623174d.md verified). PASS

- **G-1 ✓.** §2.1 now says: no law in 𝒟 yields an exclusion (cluster control is not supplied); one admissible companion cancels each
  TESTED detector (per detector); the all-𝒟 configuration is OPEN.
- **G-2 ✓.** "dominated … (M-D, V1's law), or restricted with no reach (N §6, Ruling 2; implied only for σ > 25/32)".
- **G-3 ✓.** The outcome is split three ways:
  - caps PROVED (M-S, N1, V2-A, V3 frame A);
  - barriers per detector or scoped (M-C, V2-B, V3 72/72);
  - joint barriers OPEN (V1 ∀P, V4).
- **Nits ✓.**
  - "up to log(A_1/a_0)" (certified 0.22–0.47 dlVP);
  - "The pole (frame (A))";
  - the D-3 μ = 3 qualifier;
  - V-7 locality labelled SKETCH, FROM MEMORY.
- **The diff** (41 lines) is confined to these edits and the header.
- **Process disclosure accepted.** The in-place edit 775da56c → f623174d (the V4 reference only) is now recorded in the header.
- **Final: GATE_RK4 PASS.** The verdict is NO.
  - Holding RK-4 open with RK-2 and RK-3, or closing it, is the user's decision.
  - No CORE edit, and no KT number while it is held (KT87 by order).
  - Nothing public.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.
