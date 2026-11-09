# Entry 5 (two-sided bounds) into boundaries-of-class: release plan (lead, 2026-11-02)

The object is the counted-run tree: BoundaryV2.lean fc55db12, with 28 statements. KT AUDIT PASS 10-25, and bb's replay PASS.
Everything else built in the round stays out of entry 5 and is mentioned only as future work: h<=3/4/5/10 (built, not
counted), the sieve, and the Telperion emitters.

1. **Paper rev 3** (ehc1-paper-o, resumed 11-02). Rewrite to the v2 set, fill the PENDINGs, and make it public-clean.
   README_draft follows the paper. Then bb reviews it.
2. **Public Lean tree** (lead).
   - Copy the counted files and verify them against audit/COUNTED1_MD5S.txt (9f7c354f).
   - Scrub internal references in comments only. Seven files mention KT or cnf-o.
   - Comment-stripped equivalence check: every published module equals its counted module once comments are removed.
3. **Release build configuration.**
   - Use the git dependency openai/math @ adc7f124 with scripts/apply_oai_patches.sh, as tenth-discriminant v1.2.0
     hcn/formalization does.
   - Vendored CN1/HCN/HCNChallenges are verbatim v1.2.0. vendor_md5s is 76/76 OK.
   - Build in a FRESH directory with its own .lake. NEVER lake on [local path] replay tools] or any shared packagesDir.
4. **Comparator on the published tree** (both kernels), via leanlock. Rerun the published tamper and negative controls. bb
   replays.
5. **Repo layout:** `two-sided-bounds/` with README.md, paper/, formalization/, checks/ (closure, axioms,
   equivalence), and an AI disclosure. The top-level README table entry 5 links there.
6. **Telperion vendoring**: DONE 11-02 (boundaries-of-class d44226d, verbatim copy of DrMurphyIsIn/telperion @ 49f930b).

**Link to entry 6.** `classNumber_ge_of_two_pow_forty_le` (h >= 17450 for |disc| >= 2^40) is kernel-checked here, through
the 7/8 theorem. So in REC-1 Remark 2 the analytic step is formalized; cite entry 5 once it has a citation. The
thresholds `h <= 5000 => |disc| < 6.32e10` (and a new h <= 3500 instance, if wanted) would let a 7/8-route h <= 3500
need only a finite class-number computation below that bound, plus kernel-checked statements.
