# REVIEW_BARRIER_MAP: bb's review of lane B2's internal barrier map

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Object.** laneB/b2/BARRIER_MAP.md **00640673** (612 lines, read to EOF). It is an internal document and must not leave the team.

## Verdict

**FIT as an internal map after three required edits (M-1 to M-3).**
- The pinned sources, the quoted CORE items and the per-round verdicts are faithful.
- Two things are wrong. Its own closing synthesis in §3 says more than the record and is contradicted by its own table. And today's B1
  results have made §2.5 and §5 stale.

### Checked ✓

- **All 24 pinned source md5s match the disk.** These are CORE 4e1e852a, KT_INDEX 9859ad51, GATE_ESC1 17d43f9f, NIP1 85fdb5e3,
  HAR-1 ×2, GATE_SQ1/SQ2/ORTH1, EXOTIC, AUDIT, SCOUT, SYNTHESIS, and the ten SQ-1/SQ-2 track memos plus he.
- **The CORE quotes are verbatim against v18.3**: (Precision) :73–75, (Phase) :99–100, (Reach) :101–103, AH, Deuring–Heilbronn and two
  scales :60–64.
- **KT4's L\* ≈ 1.713** matches KT_INDEX :132 and NIP1 :253.
- **Lemma H's arithmetic** checks: (log 2)/(3√8) = 0.0817.
- **The ORTH-1 rows** are reported as held open, scoped per class, and say nothing beyond GATE_ORTH1 a54decbd.
- **"What it does NOT cover"** is stated for every family, and the label discipline in §5 is right.

### §6, the inconsistencies the agent flagged

- **(1), (2) and (6) ✓.** These are stale scout or audit statements, and the later records govern.
- **(3) ✓, now resolved.** The designated witnesses are EXOTIC #2, EXOTIC #1 and DYSON #1 (batch review :113). CORE's "Sra C.11;
  next1104/cal" is DYSON #1's content. All three are bb-verified (synthesis/REVIEW_SYN2_WITNESSES a35bc2de). The "unaudited" /
  "bb-checked" collision goes away with the CORE delta.
- **(4) ✓, confirmed.** CORE :86–87 says "CITED", the gate and the memo say "CITED-pending". Delta D2 fixes it.
  - Add to §6: tower/MEMO.md :220 itself contains "general odd N CITED" inside a quoted gate string.
- **(5) ✓.** CORE's bound is true and weaker. SYNTHESIS's g_b = H0 + 4671.5 with H0 = 3 000 175 332 800, which is Platt–Trudgian's
  height, the same U_PT that Sra uses.
- **(7) is superseded by laneB/b1.** The sign change is now CERTIFIED inside (1/2, 3/5): g₂(1/2) > 0 and g₂(3/5) < 0.
- **Add (11).** DYSON #1's own errors are corrected by next1104/cal: DH's index is 44, not ≈ 30, and "k ≳ πγ/(4|δ|)" is the
  coefficient-family law, not the PF law. DYSON.md is not amended.

### Required edits

- **M-1: §2.5, the §3 EXOTIC #1/#2 rows, §5 items 1–2, and §1.3's last paragraph are stale after B1.**
  - EXOTIC #1 is now CERTIFIED (laneB/b1 494a75a1, bb-reproduced on a second contour and by Suzuki's §4 series).
  - EXOTIC #2 is bb-verified with W-1: "(1/d!)(Σ p^{−1/2}w_p)^d" holds only in Brändén–Huh's divided-power form; the Euler-product form is
    h_d(c_p w_p), Lorentzian for no weight; either way it is weight-blind.
  - GATE_ESC1 A1 is bb-verified at source, over Spec ℤ.
  - DYSON #1 is bb-verified (Sra, read at source).
  - **And W-2 changes the content of (ii).** §2.5 (ii) and the EXOTIC #1 row say "the archimedean part g_θ … turns negative". bb
    CERTIFIED that the Γ(s/2+1)-part alone is POSITIVE at 3/5, 13/20 and 1. The negativity comes from the factor exp(−2θ/(s−1)), the
    (s−1) in γ(s), i.e. ζ's pole. Suzuki's "archimedean part" includes s(s−1); Weil's local factor at ∞ does not.
  - If CORE v18.4 lands, mirror its (Derived sign lost) wording and drop "unaudited" from the §2.5 heading.
- **M-2: §3's closing paragraph ("Two things stand out … both are already in the record") is neither in the record nor accurate.**
  - "The only rows with a derived sign AND a prime side are the Arakelov rows … and in every one the archimedean term cancels the prime
    side or the prime side is the wrong object's." The map's own table contradicts this:
    - SQ-1 tower (Hodge-index sign forced, finite part forced) fails by Lemma H's Hecke–dilation mismatch, not by the mirror;
    - Suzuki's kernel (λ_θ ≥ 0 derived from the primes) loses its sign through the pole factor.
  - "The rows that keep a sign away from the mirror (Bost–Charles, Suzuki's kernel, Lorentzian forms, the defect) keep it by having no
    prime in it" is also contradicted:
    - Suzuki's kernel has primes and does NOT keep its sign;
    - the defect Gram is a re-weighted prime side with a posited sign;
    - the Lorentzian forms are prime-indexed and weight-blind.
  - The document says it "adds no theorem of its own". Delete the paragraph, or replace it with a pointer to SYNTHESIS note 2 / (Derived
    sign lost) as the record states it.
- **M-3: stale bb md5s.**
  - REVIEW_SQ1_RR is cited as 8f8100de; the final is **63e79a6c**.
  - SQ-2 cm is cited as (0e5c7192, 2e9d2e25); the final REVIEW_SQ2_CM is **da658e93**.
  - The other cited finals match: tower e3488198, growth 83e5544d, habiro d367cb55, telp 6a194b94, cal 4f779d54, ltower 7479b7de,
    lam ec545771, kun 1c99c026, metric b9390889, gates dab118bd / 5c9c04bd / c1d3d337, NIP1 ac87d68f, T3 48831a26, HAR-1 1aacce9e,
    ORTH-1 70e4b514 / e95098e2 / 627036ef.

### Nits

- **§3 heightpos row.** The label "PROVED (HP; 9/9 d²-scaling check)" should also cite the lead's P1/P2 checks (55/55, 257/257 exact)
  and bb's 46/46 coprime identity at every good prime.
- **The pin table's GATE_ESC1 status line** ("Thm A1 later bb-checked as quoted") should now read "verified at source".

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): BARRIER_MAP rev. 2 ecee6bf2, diffed against the kept copy 00640673; PASS

- **M-1 ✓.**
  - §2.5 is retitled and rescoped: a SYNTHESIS pattern through v18.3, ORTH-1 not counted.
  - (i) now carries W-1, (ii) carries W-2 (pole factor; Γ(s/2+1)-part positive, CERTIFIED), and (iii) names DYSON #1 as the designated
    witness, with EXOTIC #3–#5 as scout-level examples.
  - The labels are updated in §2.5, the §3 EXOTIC rows, §5 items 1–2 and §1.3's demand and refutation clause.
  - The pin table moves to CORE v18.4 066f9c35, with the line-shift note, and adds the B1 and SYN2 rows.
- **M-2 ✓.** §3's own-synthesis paragraph is replaced by a pointer to CORE v18.4 (Derived sign lost); the document now draws no
  conclusion of its own.
- **M-3 ✓.** RR is 63e79a6c (final); cm is da658e93 (final).
- **Nits ✓.** The heightpos label now carries 55/55, 257/257 and 46/46. The GATE_ESC1 status reads "verified at source".
- **§6 ✓.**
  - (3) and (4) are marked FIXED in v18.4; (4) keeps tower :220 as still open in the working file.
  - (5) says "still in v18.4"; (7) is SUPERSEDED by b1; (11) is added.
  - The agent's renumbering matches the content ✓.
- **Anchors spot-checked against CORE 066f9c35 ✓**: :104–127, :105, :108–110, :111–114, :115–120, :118–119, :120, :121–124, :125–127.
  SYN2's :44–62, :92–140 and :130–140 also check ✓.
- **Nit (no re-check needed).** §6 item 11 cites "cal/PREREG.md :76, :93" for "DH's first FAIL at r = 44, CERTIFIED". Those PREREG
  lines are the pre-run count and the predicted decisive cells. The CERTIFIED result is in cal/MEMO.md §3 (:140) and §3.1 (:160–170).
- **Final: FIT as an internal map.** It is internal only; nothing leaves the team.

AI review by bb, NOT an operator read-back.
