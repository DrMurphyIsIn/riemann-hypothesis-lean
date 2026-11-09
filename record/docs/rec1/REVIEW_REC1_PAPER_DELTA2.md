# REVIEW_REC1_PAPER_DELTA2: bb's check of the REC-1 paper's second delta (R5 and the R3 precisions)

2026-11-02. **AI review by bb, NOT an operator read-back.** I diffed paper.tex against paper_pre_bbdelta_fde2ccdc.tex and read
h78/b_h78.py. No team file other than this one was written.

**Object.** paper.tex **ce7c57d3217a69f67d35ca3cfcbe2aa6**, pdf f67030fc, b_h78.py e7107e51.

## Verdict: PASS. Every required edit (R1–R5, and both R3 precisions) is applied

- **R5 ✓.** Remark 2 now lists "the analytic step h(D) ≥ B(|D|, β) (Jaswal's Prop 2.2 … with his Cor 2.3)" among what follows
  and among what remains to formalize, "re-derived by hand but … not formalized". The MJ16-alone point carries Jaswal's
  attribution ("as Jaswal notes"), and range (1) is correctly cast as our independent computation.
- **R3(1) ✓.** The paper states "replayed from openai/math at commit adc7f124 through Comparator (run unsandboxed) and accepted
  by Lean's kernel and by nanoda on 7 October 2026". That matches the record (reference_openai_math_qrh :17, :37).
- **R3(2) ✓.** The five checkers are named. "Three lineages" is dropped. "Again not sandboxed, and lean4lean could not be used"
  matches the adopted label. The pub_lambda_chi release records carry the five-checker material, so citing MurphyLchi for it
  is reasonable.
- **Nit (not blocking).** The asymmetric self-test Γ(½, 1) = √π·erfc(1) is recorded only in a comment of b_h78.py. Making it an
  executed `assert` would be better hygiene. The value itself is settled independently by bb's mpmath (REVIEW_REC1_PAPER_DELTA).
  b_h78_6000.out predates the edit, but the computing code is unchanged.

**Still open (as before).** The red range-(3)-dependent values stay red until `cover_check --runs p3/runs p35_ 3500` PASSES and
bb confirms it, unless the user chooses to present the (H) route as primary. Release and posting are the user's word.

No RH-facing claim. AI review by bb, NOT an operator read-back.
