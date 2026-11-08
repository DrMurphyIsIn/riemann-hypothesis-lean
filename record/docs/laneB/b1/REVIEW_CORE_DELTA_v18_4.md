# REVIEW_CORE_DELTA_v18_4: bb's check of the CORE v18.4 delta

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Object.** laneB/b1/CORE_DELTA_v18_4.md **fe9feddb** (60 lines, read to EOF), against CORE.md v18.3 **4e1e852a** (:86–87,
:101–121 re-read).

## Verdict

**D1, D2 and D4 PASS. D3 PASS with two required precisions (P-1, P-2), so that it says no more than the witnesses support.** No
ORTH-1 text and no KT number ✓. The user's word is needed before any edit.

### D2 ✓
- The OLD string matches CORE :86–87 exactly.
- The NEW "N squarefree PROVED, general odd N CITED-pending" matches GATE_SQ1 :14 and tower :14, :138, :317.
- Housekeeping, not CORE: tower/MEMO.md :220 itself still reads "general odd N CITED" inside a quoted gate string. Add a dated note
  when the working files are amended.

### D4 ✓
- The note block (:108–121) is replaced by a one-line pointer.
- Every clause of the old block survives in D3 (scope, contrast, (i)–(iii), the "say which it avoids" rule, the refutation clause).
- SYNTHESIS note 1 (:104–105) is unchanged ✓.

### D1 ✓
The version line is a template, to be dated only on the user's approval.

### D3 against the witnesses (synthesis/REVIEW_SYN2_WITNESSES a35bc2de)

- **(i) ✓.** This is bb's W-1 wording.
  - Nit: "Lorentzian for no weight" needs "(d ≥ 2, at least two primes)". For a single prime h_d(y) = y^d is trivially Lorentzian.
- **(ii) ✓.** This is bb's W-2 wording.
  - The scope is right: θ = 2, and "there" means the certified points. A1 is "at source, over Spec ℤ" ✓.
  - Optional: Bost–Charles is a derived sign that SURVIVES but carries no prime. It sits under "destroyed by the completion" by the
    old note's convention. "(the sign that survives is archimedean in every term)" would say exactly what A1 shows.
- **(iii): P-2 (required).** "Every fake F fails exactly at PF_{d_F+1} (Thm C.11; next1104/cal, CERTIFIED)" says more than the
  sources:
  - Thm C.11 is a theorem about ζ's densities Θ and Λ, conditional on an off-line zero. It is not about fakes. cal applied its
    mechanism to the zoo.
  - cal's FAIL at d_F + 1 is CERTIFIED (a negative minor proves ∉ PF_{d_F+1}). But PASS at r ≤ d_F is "PASS[grid], not PF_k proved"
    (cal §3).
  - The zoo is five objects (DH, EP5, G, W_0.5, W_0.8), not "every fake".
  - Write: "on the calibration zoo (DH, EP5, G, W_{0.5}, W_{0.8}) the first failing order is d_F + 1 (FAIL CERTIFIED; PASS below it on
    the computed grid only; next1104/cal), as Thm C.11's mechanism predicts". The Cor C.12 / Thm 3.4 sentence is ✓.
- **The opening universal claim: P-1 (required).** "Every construction on record that DERIVES a sign for R … loses it in one of two
  ways" is a pattern the witnesses illustrate, not a theorem they prove.
  - The old block carried that status ("SYNTHESIS note 2 … outside the list; not an obstruction a gate located"). The promotion rule
    allows it onto the list, but the claim's epistemic status does not change.
  - Keep the label in the item, e.g. "(Derived sign lost) (SYNTHESIS pattern on the record, promoted v.18.4; not a theorem; three
    witnesses bb-verified …)".
  - State its range: "on record through v18.3; ORTH-1, held open, not counted". This matters because ORTH-1 heightpos has a derived
    sign (ĥ > 0) that is NOT lost. It is outside the scope only because it is not for R or for a ζ-indexed object. With the range
    stated, a reader does not have to work that out.
- **"Carries no sign beyond what verification already gives" ✓.** This is the right form after the PF witness. The EXOTIC #3–#5 items
  are labelled scout-level and unaudited ✓.
- **The refutation clause ✓.** "Not weight-blind in the sense of (i)" and "survives the completion (pole factor and archimedean
  factor)" match W-1 and W-2.

### Not in the delta ✓
- (Reach) is left loose on purpose. That is true, and SYNTHESIS :205 already records the sharper g_b.
- Stale working files are to be amended with dated notes: SCOUT T1a, AUDIT's HAR-1 line, DYSON's ≈30 → 44 and its coefficient-family
  law, and tower :220.

## Required before it goes to the user
1. **P-1:** keep the SYNTHESIS / not-a-theorem label on the universal claim and state its range.
2. **P-2:** scope (iii)'s fake-failure sentence to the five-object zoo, with PASS-below on the grid only, and C.11 as ζ's theorem.
3. **Nit:** the (i) "no weight" qualifier.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): rev. 2 9cefa5d1, diffed against the kept copy fe9feddb; PASS

- **P-1 ✓.** D3 now reads "a SYNTHESIS pattern, not a theorem, over the record through v.18.3 (ORTH-1 … not counted)". It also adds
  the scope sentence: signs derived for other forms, e.g. a non-torsion height, can survive, and fall outside because they are not
  signs for R.
- **P-2 ✓.** bb's zoo wording, verbatim.
- **Nit ✓.** "For d ≥ 2 and at least 2 primes".
- **Optional ✓.** BC's "the sign it keeps carries no prime".
- No other lines changed. **No objection.** D3 now says no more than the witnesses support. It is FIT for the user, whose word is
  needed for any CORE edit.

AI review by bb, NOT an operator read-back.

## Applied check (2026-11-05): CORE.md 066f9c35 against CORE_pre_v18_4.md 4e1e852a; PASS

- **Exactly D1–D4 of delta 9cefa5d1 were applied.**
  - D1: the version line.
  - D2: :86–87 now reads CITED-pending.
  - D3: the 24-line (Derived sign lost) block at :104–127 is byte-identical to the delta, checked programmatically.
  - D4: the note-2 block is replaced by its one-line pointer at :132.
- No other lines changed. KT_INDEX is unchanged.
- **Nit:** the version line cites REVIEW_CORE_DELTA_v18_4 **2097a6b0**, the first pass with P-1/P-2 still required. The PASS on rev. 2
  is in this file's later state (3cb67348 and after). Cite the final md5 at the next CORE bump.

AI review by bb, NOT an operator read-back.
