# bb: delta check of KT_INDEX v.9 (KT74) and dq1/SYNTHESIS v2.1

*AI review by bb, NOT an operator read-back.* 2026-10-31. Read-only: diff and md5 only.

## Status: PASS on both files. One non-blocking pin to bump in CORE.

## 1. KT_INDEX.md v.9

**Files.**
- KT_INDEX.md v.9: md5 1e2aa4d24a096115b8e8e757f3706ac4, 415 lines.
- Pre-edit copy KT_INDEX_pre_v9.md: a8a9d4dd39a45f55d7ee6ca5a128dceb, 414 lines. It is the v.8.2 of record: CORE.md:80 pins exactly that md5 and line count.

**`diff`:** exactly the 5 announced hunks.
1. Line 3: the v.9 version line, prefixed to the unchanged v.8.2 history.
2. Line 122: "KT1–KT74 are numbered (KT74: DQ-1, v.9)".
3. Line 201: the KT74 row, inserted directly after KT73.
   - It uses the same 4-column pointer form as KT65–KT73 (columns counted: 4).
   - Its defining text is dq1/REVIEW_DQ1_DIVE.md (079d10c5) §6 "Proposed row". That file is unchanged: 079d10c5 locally and in the archive.
   - It credits ACV 2303.03201 Cor 3.3 and marks the result "classical".
   - It records the user's approval of 2026-10-31.
4. Gaps: "KT75 and above". S4's "unitary axis = Euler edge" is listed as a candidate, not numbered. That is correct, since S4 is unreviewed.
5. Line 235: "Every number KT1–KT74 … exactly one defining text".

Nothing else changed.

**Non-blocking point.** CORE.md:80 still points to KT_INDEX "version 2026-10-19.8.2, md5 a8a9d4dd, 414 lines, KT1–KT73". That is now the pre-edit copy. Bump it to v.9 (1e2aa4d2, 415 lines, KT1–KT74) in the next CORE edit.

## 2. dq1/SYNTHESIS.md v2.1

**Files.**
- SYNTHESIS.md v2.1: md5 c0c3ad097930e432739d95028cd38fe2, 69 lines.
- Pre-edit copy SYNTHESIS_pre_v2_1_427bcd64.md: md5 427bcd64 (= v2).

**`diff`:** 4 hunks, all as announced.
- Item 1: "Numbered KT74 (KT_INDEX v.9 …)".
- Output 2: "minus any compensator ~ (1/4π)log(|x|/4π)".
- Output 4: replaced by REVIEW_DQ1_DIVE §3 wording, including the Rodgers–Tao caveat.
- Output 5: replaced by REVIEW_DQ1_DIVE §4 wording ("limiting real-part set"; L5 "any kinked kernel"). This is shorthand for §4.2's precise class: even, super-exponentially decaying, smooth on [0, ∞), with an odd-order derivative jump at 0. Acceptable.

§4's close-NO stays as history under the v2 status note. That is consistent with the user's direction.
