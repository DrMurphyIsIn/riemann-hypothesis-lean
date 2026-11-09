# GATE_RK4 (lead, FINAL rev 1, 2026-11-07, bb PASS REVIEW_GATE_RK4 ce54c7b4 → 3323537d; after bb REVIEW_GATE_RK4 ce54c7b4 G-1..G-3 + nits; pre-edit copy GATE_RK4_f623174d.md. Rev 0 775da56c → f623174d changed only the V4 row's memo reference, edited in place without a copy, which is disclosed here): round RK-4, Phases I and II, against KT-RK4

ERRATA (record corrections only, no verdict change): 2026-11-07, two stale V4 status cells updated to bb's V4(a2) PASS (row :38, and §3); pre-edit copies GATE_RK4_9c989bce.md and GATE_RK4_166abfb4.md.

KT-RK4 is PLAN.md §4 (ac2dc7ae), IN FORCE, with the Phase II additions in PLAN_II.md §3 and §5 (72579e68; bb PASS). It was put in
force under the user's standing approval of 2026-11-06, as an internal step. Phase II was opened at the user's request to dig deeper and
try variations, and V4 on the user's further approval. The PREREG log is PREREG_LOG.md.

Nothing here is progress on RH. conjecture1_proved = False. Gate default: NO. This draft goes to bb before anything enters the record.

## 0. The one-paragraph reading

**What was tried.**
- Phase I: multi-height window laws, i.e. de la Vallée Poussin's 3 + 4cos θ + cos 2θ ≥ 0 applied across heights 0, T, 2T, ….
- Phase II: three variations aimed at the single obstacle Phase I isolated, the cluster case (companion zeros near the target):
  - V1, a cluster law;
  - V2, Turán power sums;
  - V3, exponential-sum growth input;
  - V4, a union check.

**Outcome.** Every track closed NO (bb G-3).
- The CAPS are PROVED: M-S, N1, V2-A, and V3's frame-(A) inertness.
- The BARRIERS are per detector, or scoped: M-C (per tested detector, Arb), V2-B (ν/n ∈ (0, 2π), X ≲ 1.5–2.8 log T), and V3's
  72/72 (per detector).
- The JOINT barriers are OPEN: V1's ∀P search and V4.
- Every conditional statement is dominated by the classical consequences of its own hypothesis (KT 6c: M-D, V1's law), or is
  restricted with no reach (N §6, bb Ruling 2; implied only for σ > 25/32) (bb G-2). The lead's v1 premise was wrong: the binding ceiling witness is aligned at +1 and lies
inside the joint phase class (bb K-1). A code error (I_s, sinh for cosh) was found by bb mid-round. It was fixed, put under a
quadrature regression test, and every affected certificate was re-run. No verdict changed.

## 1. Verdict per track

| Track | Record document (md5) | bb review | Verdict |
|---|---|---|---|
| M0, Phase I (FULL) | M/MEMO.md rev 4 16b8de49 | REVIEW_RK4_PHASE_I b836c2b8 (Parts 1–3), plus the M3-1 delta in REVIEW_RK4_V1_PREREG aaddadf4 V-7 | NO; early stop (a) in both frames |
| N, Phase I (one memo) | N/MEMO.md rev 2 848f5de4 | REVIEW_RK4_PHASE_I | NO; early stop (a); §6 conditional and restricted |
| V1, cluster law | M/V1/MEMO.md e8534e33 + STOP_NOTE.md d00227ca (SKETCH + COMPUTED; closed forms: test_v1_closed_forms.py 0eec94af, FAILS 0, lead re-run; void outputs in V1/out_void_sinh/, MOVED_LIST 36b29e3e) | REVIEW_RK4_V1_PREREG 0f56b340 (V-1..V-8; V-8 nit, not load-bearing and not actioned: check (1) re-types v1_opt2.phihat2; OPEN 3 may cite V-7's Γ-weighted route) | Pre-registered STOP; NOT a candidate (6c); the ∀P barrier is OPEN |
| V2, Turán | N/V2/MEMO.md rev 1b 82c0e4cc | REVIEW_RK4_V2 cdbe056e; REVIEW_RK4_V2_PREREG b36d852d | NO; early stop (a); the STOP is not a candidate |
| V3, growth vs VK | V3/MEMO.md rev 2 19a57274 | REVIEW_RK4_V3 1e818009; REVIEW_RK4_V3_PREREG 2f239721 | LOSES to VK by the whole region; no STOP |
| V4, union | (a1): bb's PROVED line (PLAN_II §5.1). (a2): N/V4/MEMO.md rev 1 80eaa746 (pre-edit 995b1561; PREREG 2193bca7; quadrature test re-run FAILS 0) | REVIEW_GATE_RK4 ce54c7b4 (V4(a2) rev 1 PASS, COMPUTED, OPEN) | OPEN: no joint barrier exhibited, no ∀Z∃d proof, NOT a candidate |
| Code integrity | m0_lib.py 0e6b808f → da786b9f; test_m0_lib_quadrature.py 025703a1 (58 OK) | REVIEW_RK4_ISFIX 2fd254db | Fixed; every affected certificate re-run |

### M0, Phase I
- **M-S, the deciding test (PROVED, Arb).** Frame (A) gains nothing on the full class S_L(κ). L^P_ceil ≤ L_ceil at log-height
  ℓ + c_P, with c_P ≤ 2.90 (dlVP), so the gap is O(1/log T). bb's K-1 sketch now holds as a theorem.
- **M-N.** On the sign-changing cone, a pole law certifies further, by up to log(A_1/a_0) (certified 0.22–0.47 for dlVP), for a positive combination of heights only.
  The S_L(κ) ceiling does not move. Values after the I_s fix are in §12a.
- **Prop M-C, the unconditional obstruction (Arb, rev 4).** At a firing target (η = 0.49), one same-displacement companion at
  u = 0.1695 takes F from +2374.606 to −30937.140.
- **Frame (B).** The classical region is re-derived, Landau's R = 34.82 for dlVP. It is pole-carried and DMV-capped (bb K-5).
- **The pole (frame (A)).** It never supplies the positivity; that comes from Γ_ℝ at heights jT.
- **H-D.** Under (Iso), the width ≍ ½log(a_1/a_0)/log log T. It is classically implied (bb Ruling 1), so it is not a finding.

### N, Phase I
- **N1:** height-averaged forms are blind to β.
- **N2:** the C_T pairing is redundant.
- **N3:** A′-isolated zeros are counted at T^{3/2−σ}, which beats H0's E_T and is weaker than Ingham at every σ.
- **P4:** there is no count of all zeros.
- **§6:** T^{2(1−σ)} for the A′ class. It is CONDITIONAL on A′, restricted, and unaudited at long L, with no reach (bb Ruling 2).

### V1, the cluster law
- **The clustering law.** The (Iso_k)-conditional Dirichlet law needs k_D ≤ 6 companions, against the explicit local count
  n(r) ≤ r(2 log T − 1) + 4 (Bellotti 2405.12545 L2.1) of 12–3300. So k_D/n ≤ 0.17 on 3e12…1e10000, and there is NO unconditional
  consequence.
- **The 6c comparator.** It is classically dominated: ζ̃′/ζ̃ ≪ (k+1) log log t after excision, so 1 − β₀ ≫ 1/((k+1) log log γ₀),
  which dominates the window's 4^{−k}/L.
  - This is SKETCH, FROM MEMORY.
  - Locality (SKETCH, FROM MEMORY): bb V-7 gives U ≍ log log t via the Γ-weighted explicit formula. The (log t)^{o(1)} three-circles route is
    insufficient (M0).
- **The barrier (COMPUTED float, fixed code).**
  - On the dlVP subclass: k = 1 for ε ≥ 0.009, and k = 2 at ε = 0.0065.
  - Against all 4 P: none found with k ≤ 2. That is a failed search, so OPEN (bb W-1).

### V2, Turán
- **R1 is a no-go.** Turán bounds the prime term from below, which is the wrong direction.
- **V2-A.** Companion-robust Turán detection needs L ≥ 0.15–0.28·log T (rev 1 corrected the direction), not the window scale
  log log T.
- **V2-B.** Andersson's vertical progression (thesis Prop. 2, read at source) is ADMISSIBLE for n ≤ 0.29–0.56·A·log T. It caps
  the guaranteed signal at ≈ e^{−Cn}|z₀|^ν, for ν/n ∈ (0, 2π) and X ≲ 1.5–2.8 log T. The whole zero side is covered on μ = 3
  everywhere, but for small μ only at large T (D-3).
  - D1's certified long-window designs (L = 63–484 log T) are NOT capped: they would need 114–11557 companions against an admissible
    3–533.
  - Long-window detection without certification at that L is the classical density method, so there is no exclusion. Turán plus
    growth is also a classical route (bb).
- **D2.** A trivial count.
- **Controls.** C-T, C-DH and C-ζ at 1e4 PASS. C-ζ at 1e6 was NOT COMPLETED.

### V4, the union
- **(a1).** V1's dlVP-subclass barrier (k = 1–2) does not cap (R2). Turán's guaranteed signal with k + 1 near terms is not
  exponentially small (bb, PROVED line).
- **(a2), COMPUTED float.** V2-B's admissible progression (n = n_adm = 0–45, equal η, A ∈ {0.1, 0.3}) does NOT cap 𝒟: sup_𝒟 F > 0
  in every completed cell, T ∈ {3e12, 1e20, 1e100} × ε ∈ {1, 2, 4}·ε_adm. The firing detector is mostly EFS8 at large L.
  - The equal-η companions mostly ADD to the firing.
  - N's prediction (P = 0.75) was HIT.
  - One cell (1e100, ε = 0.00156, A = 0.3) was killed at the budget. Cells with n_adm = 0 are target-only.
- **Reading.** Each detector family has its own barrier configuration, and neither configuration caps the other family. A joint
  configuration is neither exhibited nor excluded: other A values and superpositions were not searched. Any ∀Z∃d proof would
  inherit the far-field hypothesis, which 6c dominates. So this is OPEN, and it bears on method scope only.

### V3, growth against VK
- **Frame (B), Ford growth.** VK by the standard route, c_∞ = 0.0138 B^{−2/3}, which is ≈ 4× weaker than Ford.
- **Frame (A): growth gives nothing (PROVED), in three places.**
  - The prime side: growth helps only for log N > 6.70 (log T)^{2/3}, and the windows reach at most 0.33 of that.
  - The on-line zeros: their cost is already the true zero mass.
  - The companions: one admissible companion cancels each M-D optimum, 72 of 72 (CERTIFIED, per detector). The VK region is 40–4000×
    narrower than the detector band.
- **Long windows.** The need is k ≤ 6 band zeros, against a growth supply of ≥ 102.
- **The mechanism.** Frame (A)'s companion kernel is indefinite at height 1/L. Frame (B)'s cot kernel drops every zero to the left,
  at a cost of Φ(T) ≍ (log T)^{2/3}(log log T)^{1/3}.

## 2. What the round established (proposed record entries; method-relative; each with its stated scope)

1. **Multi-height positivity is capped at the single-height ceiling in the window frame**, for class-uniform laws (frame (A)):
   L^P_ceil = L_ceil + O(1/log T). The only gain is on the sign-changing cone, by up to log(A_1/a_0), for a positive combination of
   heights 0…JT and nothing at any single height.
   - No law in class 𝒟 yields an exclusion, because each detection needs cluster control that no source read supplies (bb G-1).
   - One admissible companion cancels each TESTED detector (per detector; Prop M-C, Arb; V3 72/72).
   - A single configuration cancelling all of 𝒟 is OPEN.
2. **The cluster case is the window frame's obstruction, and none of the three standard escape routes clears it.** Each has its own
   scope:
   - a cluster law: (Iso_k)-conditional and classically dominated;
   - Turán power sums: companion-robust only at L ≳ 0.15 log T, and capped by an admissible progression for X ≲ 1.5–2.8 log T;
   - exponential-sum growth: inert in frame (A), and VK only in frame (B).
3. **In frame (B)**, positivity alone gives the classical region, DMV-capped. Growth input gives VK by the standard route. The window
   frame adds nothing to either.
4. **A process entry.** A closed-form slip (I_s sinh for cosh) passed the agent's checks and bb's Phase I review. The quadrature
   regression rule (rk4/RULES.md 2fd49512) is now binding.

## 3. Proposed gate verdict

NO under KT-RK4. There is no exclusion and no surviving candidate.
- The STOPs were all pre-registered (V1 §4; V2 rev 1), and each was ruled NOT a candidate (6c; bb).
- All tracks are bb-CONFIRMED, V4 (a2) included (REVIEW_GATE_RK4 ce54c7b4: "V4(a2): PASS").

## 4. Decisions (internal, under the standing approval; public steps flagged)

- **Hold or close.** The lead proposes holding RK-4 open with RK-2 and RK-3, consistent with the user's hold on the RK line. The user
  decides.
- **CORE / KT number.** None while held open. By round order this would be KT87.
- **Next work.** No automatic next round (stop rule). OPEN items:
  - the ∀P barrier for 𝒟;
  - (R2) ranges with ν/n ≥ 2π (power-sum sharpness);
  - V4: a joint configuration for 𝒟 ∪ (R2) (other A values, superpositions);
  - C-ζ at 1e6.
  None of these is expected to bear on RH.
- **Public.** None. Nothing leaves the team.
