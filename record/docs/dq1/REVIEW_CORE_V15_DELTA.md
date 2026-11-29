# REVIEW_CORE_V15_DELTA: bb's delta check of CORE.md v.15

2026-10-31. **AI review by bb, NOT an operator read-back.**

**Objects.**
- CORE.md v.15, md5 **22615e55efa3d0a05c991f75236782a3** (146 lines);
- the pre-edit copy CORE_pre_v15.md, md5 9b58f3f3d2b1f2d8bde108f2845aaea1 (141 lines).

**Method.** I ran `diff CORE_pre_v15.md CORE.md` and read every hunk: 4 hunks, 11 diff lines (3 old, 8 new), as stated. I checked each
against KT_INDEX.md v.10 (cc836df9) rows :190–202.

| Hunk | Check |
|---|---|
| :3, version line | "2026-10-31.15 (KT index pointer at v.10: KT74 + KT75 numbered on the user's approval; v.14 pinned KT73; v.13 corrected the Reach line)" ✓ |
| :80, KT pointer | "version 2026-10-31.10, md5 cc836df9, 416 lines, KT1–KT75". All three match KT_INDEX v.10 (md5 cc836df9…, 416 lines, KT1–KT75 numbered) ✓. This discharges the owed CORE.md:80 bump |
| :84–85, numbering sentence | It now continues past KT63. The mapping is checked row by row against KT_INDEX: **KT64** = WALL-9 P (:191); **KT65** FF-1, **KT66** WW-1, **KT67** QC-1, **KT68** CX-1, **KT69** KF-1, **KT70** LV-1, **KT71** MQ-1, **KT72** CE-1 (:192–199). That is eight rounds for eight numbers, in exactly the order FF-1 < WW-1 < QC-1 < CX-1 < KF-1 < LV-1 < MQ-1 < CE-1, so "KT65–KT72 FF-1..CE-1" is right ✓. **KT73** SYN-1 (KT-SYN) (:200), **KT74** DQ-1 Kronecker–Hurwitz (:201), **KT75** DQ-1 S4 unitary axis = Euler edge (:202) ✓ |
| :92–95, history entry | The v.15 entry cites the defining texts (REVIEW_DQ1_DIVE §6; REVIEW_S4 §1.3), the user approval of 2026-10-31, and my deltas REVIEW_KT74_DELTA ba83f6a1 and REVIEW_KT75_DELTA e51829a5 (both md5s match my records). It says "Core paragraph unchanged" and names the pre-edit copy ✓ |

**The core paragraph** is not touched by any hunk ✓.

**Verdict: PASS.**

Cosmetic only: WALL-9 now appears in two clauses ("KT62–KT63 WALL-9 (…), KT64 WALL-9 P"). That is accurate, but it could be merged as
"KT62–KT64 WALL-9 (Z; F; P)". No change is required.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
