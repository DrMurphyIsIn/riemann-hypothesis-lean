# REVIEW_GATE_RK3: bb's check of rk3/GATE_RK3.md (DRAFT ca047c50)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified):
- GATE_RK3.md **ca047c50** (92 lines; read to EOF).
- The final memos: H aaec161f, S 56bca47c, DH a1eb458f, F 33cfbdd6.
  - S 56bca47c differs from rev 3 156092d7 only in its status line :3 (the lead's edit, disclosed). That closes S's N-5.
- bb's reviews: H0 5686710c, S 6fdf94db, DH d5c30a3d, F now **80e10172** (delta PASS, no open items).

## Verdict: the gate verdict NO is FIT. §2, and three summary lines in §1, say MORE than the memos. Fix G-1..G-5 before the gate is final

### Required

- **G-1 (§2.1, "the realisable patterns reach only about conductor-log").** No memo proves a limit on realisability.
  - What the memos show is that the CONSTRUCTIVE guarantees reach only that far:
    - CRT reaches p ≲ log|D| (RK-2);
    - Dirichlet, through GS Lemma 6.1, reaches p ≲ log T·log log T at heights ≤ T² (H0 Theorem R).
  - H0 §4 says explicitly that realisability "neither proves the ceiling is attained by ζ nor excludes it".
  - **Rewrite:** "the patterns provably realisable (CRT; Dirichlet) reach only ≈ log(conductor) (times log log for ζ); beyond that,
    realisability is open". The "log log" factor for ζ should not be dropped.
- **G-2 (§2.1, "passing the ceiling needs control of the Euler-product pattern on primes up to about (conductor-log)²").** This is
  Corollary O′ / O′_T: a NECESSARY condition for WINDOW-CERTIFICATION laws, method-relative. It is neither a reduction nor
  sufficient: the L_det race is separate. That is bb S-2 on SYNTHESIS, which SYNTHESIS 38476ba6 carries.
  - Add "for a window-certification law (necessary, method-relative)". For RK-2, also add "for D with no small prime factor".
  - "Confirmed by a second, **independent** family": H0 transplants the RK-2 machinery to a second family. The family is
    independent; the method is not. Write "a second family".
- **G-3 (§2.2, "Window methods are definitively capped for the Λ ≥ 0-majorant detector family").** Three qualifiers are missing.
  - B0 is CERTIFIED on **ℓ ∈ [11.55, 2995)** only. It is COMPUTED (Ritz) on [7.6, 11.55), and only a trend beyond 2995 (S OPEN 2–3).
  - B0 caps **class-uniform** certification laws (the route to a D-uniform statement) against 𝒟_0 detection. Per-field certified
    windows can pass the class ceiling: A1's records sit 0.46–0.72 beyond it (S §1, "A1 records", :167). B0 says nothing against per-D computations.
  - The open family is wider than "non-majorant (counting) detectors". S OPEN 1 also lists zero-density / large-sieve input and
    non-window-local class information.
  - **Rewrite:** "Class-uniform window laws cannot overlap any Λ ≥ 0-majorant (𝒟_0) detector on ℓ ∈ [11.55, 2995) (CERTIFIED;
    COMPUTED on [7.6, 11.55)). This survives DH input (DH-2). Open: non-majorant detectors (counting, density, large sieve),
    non-window-local class information, and ℓ outside the certified range."
- **G-4 (§1 H0 lines).**
  - (a) "c ∈ [0.014, 0.28] **(bb: ×1.47 on 0.014)**" is a cross-contamination. The ×1.47 factor is bb's DH Lemma R nit
    (0.014 → 0.015) and has nothing to do with H0's c_cert. Delete the parenthesis.
  - (b) "D-2 FAIL: no unconditional cancellation **exists** at polylog length" turns "none found in the sources read" (H0 §4:
    "open as far as the sources read go") into a mathematical non-existence claim. Write "none in the sources read".
  - (c) "nothing on record derives": H0 says "not derived here". "Not derived (D-2)" is enough.
- **G-5 (§1 DH, "Explicit Landau–Page. Via LZZ 2602.03626").** This misattributes the source.
  - DH-6's explicit Landau–Page is PROVED from McCurley's region (BGTZ (1.2)), effective, for every Q ≥ 4.
  - LZZ (unrefereed, not reproduced) supplies only the verified range: no exceptional zero for |D| ≤ 10¹⁰.
  - Write it that way.

### Minor

- **§1 F row.** Update the review to "8d327b71 → 80e10172 (delta PASS, no open items)", and drop the header's "Row F waits on bb's
  delta".
- **§4 RK-2 C.** bb's delta said "no open items for the release candidate". The absolute-path nit is to be fixed BEFORE a public
  release; it is not done yet. Write "after the path fix (pending)".
- **Governance.** bb cannot verify the user's standing approval, which was relayed by a peer. bb treats it as covering only
  internal steps. The gate is consistent with that: it holds RK-3 open, makes no CORE edit, assigns no KT, and flags the public
  step. Publishing the package still needs the user's own word.

### Checked ✓

- **The four-track table.** Every md5 matches the files. The review chains are right. The verdicts match the memos:
  - H0: NO, early stop (a);
  - S: NO, a barrier for 𝒟_0;
  - DH: Landau–Page strength;
  - F: the control PASSES, ζ gate NO.
- **The S, DH and F summaries** match the memos, apart from G-5:
  - S-A1 is about the bottom of the pole-free form only;
  - κ_* is 1.27–1.31;
  - B0 is independent of extremality;
  - the BGTZ width is ≤ 0.05, vacuous for q ≤ 3.4·10⁶;
  - D″ fires only at L ≥ 66, with the HSW caveat;
  - F's input is the whole tower plus rationality, with counterfeit (c).
- **The disclosed PREREG exceptions** (H0's AMEND, S's AMEND and its unreported rev 2, DH's runs 1–2) are the ones on record.
- **§3 NO and §4** (hold open, no CORE edit or KT number while held, internal next items, the public step flagged) are consistent
  with the user's RK-2 hold.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): GATE_RK3 rev 2 35fb4c99 (pre-edit copy GATE_RK3_ca047c50.md verified); PASS, with two one-line nits

- **G-1 ✓.** "The constructive guarantees reach only about conductor-log (CRT; Dirichlet via G–S 6.1, with the extra log log for ζ).
  No memo proves non-realisability."
- **G-2 ✓.** "NECESSARY for window-certification laws only"; "a second family, not an independent one"; §2 header
  "method-relative".
- **G-3 ✓.** CERTIFIED only on [11.55, 2995); class-uniform laws, not per-field computations; survives DH-2. The open family now
  includes density / large-sieve and non-local class detectors.
- **G-4 (a), (b) ✓.** The ×1.47 is gone, and "found in the sources read".
- **G-5 ✓.** Landau–Page comes from McCurley via BGTZ (1.2); LZZ only for the |D| ≤ 10¹⁰ range.
- **Minor ✓.** The F row shows 80e10172, and the path fix is marked pending.
- **Two nits still open:**
  - **G-4(c), unapplied.** :36 still says "nothing on record derives". H0 says "not derived here". Write "not derived (D-2)".
  - **§4, last sentence.** "The standing approval the user relayed covers internal steps only (bb)" assigns a scope to the user's
    approval. That scope is bb's own treatment, since bb cannot verify an approval relayed by a peer. Write: "bb treats the user's
    standing approval, as relayed by the lead, as covering internal steps only; publishing needs the user's own word."
- **Otherwise** the diff is confined to the listed edits, and §2 now says no more than the memos.
- **Final: PASS after the two one-line nits.** No re-check is needed if they are applied as worded.

AI review by bb, NOT an operator read-back.
