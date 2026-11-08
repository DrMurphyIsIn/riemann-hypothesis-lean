# REVIEW_SQ1_CLOSURE: bb's delta check of the SQ-1 closure edits (KT_INDEX v.15, CORE v18.2, GATE_SQ1 nit)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.
The user approved closing SQ-1 at NO, the CORE note and KT81 (relayed by the lead).

## Verdict: PASS on all three

### GATE_SQ1.md f8b35849 (diffed against GATE_SQ1_pre_nit.md = e6e7d399, which bb passed as REVIEW_GATE_SQ1 dab118bd)

- Only :34 changed: "the forced kernel" became "the trace-formula kernel". That is bb's optional nit ✓.

### KT_INDEX.md v.15 f6dc5e6b (423 lines; diffed against KT_INDEX_pre_v15.md = d9e5fefd = v.14.1, 422 lines)

- **The KT81 row (:209).**
  - It is a faithful summary of KT-SQ1 v2.1: (α), (β), (γ) with finite and archimedean parts fixed by the geometry; (W1)–(W4)
    or (W2′); items 0–8; closure rule (i)–(v).
  - ONE defining text: sq1/PLAN.md §3 (29e839d7).
  - Status: in force (b5103e7e plus the user's approval), and CLOSED NO (gate f8b35849, bb dab118bd).
  - It has the same 4-column shape as the KT74–KT80 rows ✓.
- **Numbering ✓.** "KT1–KT81 are numbered" (:123), with KT81: SQ-1, v.15. Gaps: "KT82 and above: none assigned". "Every number
  KT1–KT81 has exactly one defining text". The header is v.15, with the user's approval quoted and the pre-edit md5 and line
  count.
- **:185 ✓.** The deferred cosmetic fix (bb bc3c0265) is applied: "the Deuring–Heilbronn-direction obstruction it names" became
  "the obstruction it names". No other text changed.

### CORE.md v18.2 ab5b4e7c (diffed against CORE_pre_v18_2.md = b7b80ff2 = v18.1)

- **The SQ-1 sentence** is appended to (Sign source over Z) (:84–88).
  - It matches the wording bb passed in GATE_SQ1 §3 word for word, with "<md5>" filled as f8b35849 (= the current gate) plus
    KT81.
  - It keeps the tower scope "(Lemma H′; N squarefree, general odd N CITED)" and "not fixed by the geometry (K1)".
- **The core paragraph :1–37 is unchanged** except for the version line ✓.
- **The KT pointer** reads v.15, f6dc5e6b, 423 lines, KT1–KT81 (equal to the file), and the KT81 gloss is in the summary line ✓.
- **The history line** for v.18.2 is present ✓.
- **Anchors.** The insertion adds 4 lines after :84. Every bare CORE anchor in KT_INDEX (:3, :1–37, :8–12, :8, :31–37, :65,
  :52–53) lies above :84, so none shifts ✓.

### Optional nits (not required)

- A line-map note in the v.18.2 history ("v.18.2 adds 4 lines after :84; lines ≥ 85 are +4") would match v.18.1's practice.
- CORE_pre_v18_2.md and KT_INDEX_pre_v15.md are owned by root:staff; the rest of the team files are [owner]:staff.

No RH-facing claim. AI review by bb, NOT an operator read-back.
