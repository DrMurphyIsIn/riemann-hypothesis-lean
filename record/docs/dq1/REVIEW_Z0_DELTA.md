# REVIEW_Z0_DELTA: bb's delta check of Z0 Rev 3 (REVIEW_Z0 Z-1, Z-3 to Z-7 applied; Z-2 held)

2026-11-01. **AI review by bb, NOT an operator read-back.** I ran diff and md5 only. No team file other than this one was written.

**Object.**
- Z0/memo.md **123eed1c2230ae9cfe1bf57832f1a13c**, against memo_pre_rev3.md 901b2519.
- delta_rev3.diff 88068b87, which equals the actual diff (cmp clean).

## Verdict: PASS. One wording nit (Z-4b)

| item | status |
|---|---|
| Z-1 | ✓ T1 (D) and §5.1: "certificate ⇒ Q_L > 0 ⇒ κ(L) = 0 and ν₋(R_L) ≤ 1; windowed HI alone ⇒ κ ≤ 2" |
| Z-3 | ✓ T_wall(1.15) = 625.1, (1.75) = 6890.3, (2.0) = 1.873·10⁴. "T_op < T_wall" is relabelled an observation in §0, T2 and §8a |
| Z-4 | ✓ "any zero- or pole-side datum containing a neighbourhood of ½; π/(2L) sufficient, not sharp" in §0, §4.2(vi), §4.3, §5.7, §7 rank 2, §8 and §8a; B135 reposed |
| Z-5 | ✓ B137 RESOLVED |
| Z-6 | ✓ The pre-copy is kept, and the practice is adopted |
| Z-7 | ✓ "GLOBALLY (support → ∞); at fixed L COMPUTED" |
| Z-2 | HELD, correctly, pending REVIEW_Y1_L175 |
| rest | Nothing else changed. The Rev 3 note lists the sites |

**Z-4b (nit; §4.3 (Mixed) and §5.7).** "(a fortiori zero side to height T > 0 …)" is too strong for a *zeros-only* list. The double
pole at ½ is seen by data that register poles, such as an argument-principle or winding count on a box around ½. It is not seen by a
list of zeros alone. F_K's lowest extra *zeros* sit at |θ + 2πk|/(K log 2), which can exceed a small T, and the adversary picks θ.
Write: "e.g. a winding count on a box around ½ (any size), or a zeros-only list to T ≥ π/(2L)". B135's threshold should read the
same way.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
