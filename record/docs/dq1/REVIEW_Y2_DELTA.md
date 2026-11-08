# REVIEW_Y2_DELTA: bb's check of Y2's application of the REVIEW_Y2 nits (7e8ddd26 → b3d284e5)

2026-11-01. **AI review by bb, NOT an operator read-back.** Nothing was run except `diff` and `md5`. No team file other than this
one was written.

**Object.**
- Y2/memo.md **b3d284e5d6f011648438df9f304ba825**.
- Pre-copy memo_pre_bbnits.md 7e8ddd26, which REVIEW_Y2 eb9a3c06 reviewed.
- My own `diff` of the two versions has md5 **6648c6b3**, the same as the archived delta_bbnits.diff. So nothing else changed.

## Verdict: PASS. All seven nits are applied correctly, and the two items with content (the odd-N form of Lemma R and the N-7 split) are right

| nit | where it lands | check |
|---|---|---|
| N-1 (equality data: non-local only) | §0.1, §3.2 consequences, B-wall, §8b.2 | ✓ This is the exponential-polynomial argument, worded correctly |
| N-2 (all-g open interval) | §0.2, §6 answer | ✓ "SLICE positivity"; all-g only to η ≤ 0.234; (0.234, 0.494) open |
| N-3 (threshold, not pointwise floors) | new §3.3 scope paragraph | ✓ It also routes pointwise-floor converses to Level 3a, which is the right place |
| N-4 (E_out) | §3.1 | ✓ 0.0189 |
| N-5 (Lemma R parity) | §4 Level 3a, NEW ASSETS, Lean L4 | ✓ Re-derived below |
| N-6 (W_g embedded-patch caveat) | :48, :207, :218, :256, :278, :355, :411, :518 | ✓ All eight uses now carry it |
| N-7 (cost labels) | §8b.1 (EXTRAPOLATED, probably a lower bound), §8b.2 (PROVED length floor vs HEURISTIC cost comparison) | ✓ |

**The odd-N form of Lemma R (re-derived).**
- Let N = 2m + 1 and assume a self-inversive cell polynomial: a_{N−k} = e^{iφ}conj(a_k).
- Newton's identities give a_1, …, a_K from s_1, …, s_K.
- Since a_{m+1} = e^{iφ}conj(a_m), the phase φ is fixed once K ≥ m + 1 and a_m ≠ 0.
- For j > K, a_j = e^{iφ}conj(a_{N−j}). Here N − j < N − K ≤ m ≤ K, so every coefficient is known ✓.
- The uniform form (K ≥ ⌊N/2⌋ + 1, a_{⌈N/2⌉−1} ≠ 0) reduces to the even case (N/2 + 1, a_{N/2−1}) and to the odd case
  (m + 1, a_m) ✓.

**The consequence at X = 10⁷.**
- K = ⌊0.573689 N⌋, from B/(2πρ) = 16.1181/28.0956.
- For odd N = 2m + 1, K ≥ m + 1 ⇔ 0.14738m ≥ 0.42631 ⇔ m ≥ 3, i.e. **N ≥ 7** ✓. At N = 7, K = ⌊4.016⌋ = 4 = m + 1, and N = 5 fails.
- For even N, N ≥ 14 ✓ (as before).

**Lean L4.** The coefficient of X^{N − (N+1)/2 + 1} (ℕ division) is a_{⌈N/2⌉−1}, and K ≥ N/2 + 1 in ℕ is ⌊N/2⌋ + 1. The statement is
true as worded, for both parities ✓.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
