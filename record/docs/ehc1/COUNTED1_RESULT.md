# EHC-1 counted run 1: RESULT (lead, 2026-10-25)

**KT AUDIT PASS.** This is the counted run under KT-EHC1 v2 rev 5. The KT was put IN FORCE by the user's approval
("Approve the counted run", 2026-10-25), after bb's PASS (REVIEW_EHC1_V2 Add.8 1a721c82 and Add.9 c8fb3cde).

- **Command, exactly as pinned:** `run_kt.sh 7aeb5c3272939560aadb75bc846fb44f specs_ch3 bb696ba486aedf1660286798cf519b2a
  ehc1/lean 560fbda356eba90d77d10931292ab47a counted1 ehc1/lean/BoundariesOfClassChallenges/BoundaryV2.lean
  fc55db128ee8596029634ec52e9dea15`
- **Run time:** 2026-10-25 06:54:42 to 08:33:10 EDT, starting with 46 GB free.
- **Steps:**
  - INPUTS VERIFIED (counted mode: ROOTS = the challenge's 28 theorems; 76 vendored sources checked);
  - GATE PASS;
  - EXT CHECK PASS (112 oleans);
  - G3 112/112 byte-identical;
  - INSTANCES ok;
  - **COMPARATOR PASS**, with nanoda and the Lean kernel both accepting ("Your solution is okay!");
  - 28/28 roots ok with POSTCHECK PASS;
  - OLEANS UNCHANGED;
  - **KT AUDIT PASS**.
- **Identical to dry3c:** 0 differences across 29 results (closure, edges, module sets, axioms, third-party modules,
  ok).
- **md5s:** counted1/run_kt.log `6889a2ae7d9e8176a959e904a391dcc5`; the per-file list is audit/COUNTED1_MD5S.txt
  `9f7c354f16b61151ced793a62d631ddd` (69 files).
- **Next:** bb's item-6 replay from its own verified copies. Nothing is published or pushed, and the public repo
  boundaries-of-class is not created. Those need the user's word.

**What is proved, with these checks** (the 28 statements of BoundariesOfClassChallenges/BoundaryV2.lean, fc55db12),
for imaginary quadratic K = ℚ(√−m):
- **the two-sided bounds:** h ≥ (1/3)√d/log d for d ≥ 2981, and h ≥ d^{7/16}/17 for d ≥ 1000; h ≤ (1/π)√d(log d +
  7/6), and the half-log and log-log forms;
- **the class number formula:** L(1, χ) = πh/√d, the general form with w(K), and the unique (∃!) factorisation
  character;
- **Pólya–Vinogradov,** with primitivity;
- **the cutoffs:** |disc K| ≤ max(2981, (A(log A + log 2 log A))²) and the starred form;
- **the explicit thresholds:** h ≤ 1, 2, 3, 4, 5, 10, 100, 1000, 2000 and 5000 imply |disc K| < 660, 2210, 4740, 8310,
  13000, 54500, 8.62·10^6, 1.605·10^9, 7.8·10^9 and 6.32·10^10;
- **the three lower thresholds:** h ≥ 1101, 3007 and 17450 at |disc K| ≥ 2·10^9, 1.98·10^10 and 2^40.

All are kernel-checked by both kernels, with axioms {propext, Classical.choice, Quot.sound} only. They use OpenAI's
7/8 zero-free region (openai/math, not refereed) at real points only, through exactly one edge.
