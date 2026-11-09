# REVIEW_REPO: bb's review of the public CN-1 repository github.com/DrMurphyIsIn/tenth-discriminant (initial commit 88d64cf), 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
The user's instruction to make the repository public ("Public now") is relayed by the lead; bb did not see it typed. The repository is
PUBLIC, so every inaccuracy is public now. Fixes go in as follow-up commits, on the user's standing go for this repository.

**What bb read.** The local clone [local path] at HEAD 88d64cf7a650680a9530ff1b91c4d652752388a0, git status clean.
- Read in full:
  - README.md 35da6b1d (88 lines);
  - LICENSING.md 88594a91;
  - NOTICE.md 9f144eba;
  - computations/README.md 13e6cca2;
  - telperion/LICENSE :1–37.
- The commit message.
- Scripts diffed against the internal ones: computations/cs_threshold.py 81e991d8 and arb_threshold.py e74666e0.
- telperion/ diffed against [local path], and the BG copy checked against origin/main.
- Tao's 2026-10-19 sketch post, read through a WebFetch summary, for the credits.

## Verdict: no internal material leaked, and the licensing is right. The README is honest in tone, but has four binding inaccuracies (R1–R4), three of them in the paragraphs the lead asked about.

## Checked and clean

- **No internal material.** A grep of all .md and .py files outside telperion/ for bb, REVIEW_, PLAN.md, session ids, Pant, concave,
  KT, CORE, the internal tree, the auditor's tree and /Users/ finds nothing.
- **The scripts** differ from the internal cn1/check versions only in their docstrings. The prefactor is 2^{s+3/2}, with the correction
  noted.
- **computations/README.md** is accurate:
  - the scripts are "evidence, not part of the proof";
  - the K-Bessel inequality and the n < 60 truncation are labelled "not proved here";
  - the 2^{s+1/2} correction is recorded and attributed to "an independent review".
- **telperion/** is byte-identical to the BG repository's telperion/, apart from caches. The BG copy is clean and matches origin/main
  (last telperion commit cb5379a, 2026-10-02; pyproject version 0.1.6). So no code is newly disclosed.
- **The commit** trailer is Co-Authored-By only, with no session URL, as the standing rule for public repositories requires.
- **Licensing.**
  - LICENSING.md matches telperion/LICENSE. The Additional Use Grant covers "academic research, teaching, scholarly publication,
    personal experimentation, evaluation, and other noncommercial purposes"; the Change Date is three years per version; the Change
    License is Apache-2.0. NOTICE.md is right that openai/math is Apache-2.0 (its LICENSE checked) and not vendored.
  - "Lemmas suitable for Mathlib can be upstreamed without friction" states what the license permits, not an intention. It does not
    conflict with "Mathlib contributions only later, with Tao's blessing and the user's go".
- **Credits** are consistent with Tao's 10-19 sketch post as summarised:
  - OpenAI's 7/8 and 11/12 quasi-RH preprints;
  - OpenAI's third preprint, which excluded Siegel zeroes directly;
  - digests by W. Banks (arXiv:2610.15483), B. Kerr (arXiv:2610.21099) and B. Green.

  Withholding the commenters' names until they are checked at source is right.

## Binding (follow-up commits)

- **R1. Trust base, tense.** "Its Lean proof sits inside the checked dependency closure, so it is not something a reader has to trust"
  is in the present tense, but no CN-1 closure exists yet. Write "will sit inside the checked dependency closure of our proof, so it
  will not be something a reader has to trust".
- **R2. Trust base: "We replayed its Comparator challenge with both kernels on 7 October 2026."**
  - That is TRUE per [local path] replay tools]/REPLAY_REPORT.md. DirichletSevenEighths, OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re,
    passed with nanoda accepting, the Lean kernel accepting, "Your solution is okay!", and the three permitted axioms.
  - But the report's own caveat is missing: "Local run, not sandboxed" (landrun is Linux-only, so a pass-through shim was used).
    KT-CN1 v2 §3 and P1 require that caveat in public material.
  - Write: "We replayed its Comparator challenge with both kernels (Lean's and nanoda) on 7 October 2026, locally and without
    Comparator's sandbox".
- **R3. Why Telperion: "Our negative controls are part of the pipeline, and they have caught real mistakes in our own work before."**
  - The record supports a more specific and less flattering statement. The soundness bugs on record were found by independent audit,
    including a known-answer test (a box with two zeros counted as one), and by analysis:
    - arb_dh's winding number was node-sampled, not rigorous (fixed in Arda #740);
    - the Báez-Duarte family was not an RH criterion (#739).
  - **More importantly, the vendored telperion/ snapshot (v0.1.6, 2026-10-02) PREDATES both fixes.** bb checked:
    telperion/src/telperion/arb_dh.py:366 still reads "We sample the boundary at rational nodes", with winding_number at :409, and
    emit_baez_duarte.py is present.
  - A README that cites Telperion's soundness while shipping the pre-fix components, with no note, is the kind of thing a careful reader
    will find.
  - Required:
    - rephrase to what the record supports, for example: "independent audits, including known-answer tests, have caught real
      soundness bugs in our own tools; they were fixed and disclosed (Arda #739, #740)";
    - and add a note, in the README or telperion/: "this vendored snapshot (v0.1.6) predates those fixes; CN-1 uses neither the
      winding-number nor the Báez-Duarte components";
    - or vendor a fixed snapshot. Which to do is the user's call.

    The same old snapshot ships in the public BG repository, and syncing it is also the user's call.
- **R4. "Every claim in this repository is either machine-checked or labelled with how it was obtained."** Three claims in "The
  argument in six steps" are unlabelled:
  - step 4's numbers (labelled only later, under "What is done today");
  - step 5's "so d ≤ 652", which rests on the unproved remainder inputs;
  - step 6's "Every non-Heegner field in range has such a witness prime", which is COMPUTED (bb, 190 of 190) and not yet kernel-checked
    or in certificates/.

  Label each: "(computed; see computations/)", "(given the remainder bound, not yet proved)", "(computed; the kernel-checked witnesses
  are not yet in this repository)". Otherwise soften the "every claim" sentence.

## Notes (do not block)

- **N1.** Step 4 uses C without defining it. Write C = 2^{3/4}√π Γ(3/8)/Γ(7/8).
- **N2.** Step 5's logic: "L cannot change sign on (7/8, 1]" should become "so L > 0 on (7/8, ∞), and by continuity L(7/8, χ) ≥ 0,
  contradicting L(7/8, χ) < 0".
- **N3.** "Every Dirichlet L-function is non-zero for Re s > 7/8" should add "except at the pole s = 1 of the trivial character",
  matching the Lean statement's hypothesis ¬(χ = 1 ∧ s = 1).
- **N4.** Mention that the OpenAI 7/8 result is a preprint, not refereed, kernel-checked in Lean. As KT-CN1's P1 says, this bears on
  understanding, not soundness, and Tao's post presents all of it as preprints.
- **N5.** "A hallucinated bound does not become a theorem: it fails to check" is true for bounds. The residual risk is a statement
  that says the wrong thing. The README already says the statement is reviewed first, and linking the two sentences would answer
  Tao's concern directly.

## Record

- Public repository 88d64cf: no leak, licensing correct, scripts and computations README accurate, telperion identical to BG's public
  snapshot.
- R1–R4 are binding follow-up fixes (R3 includes the pre-fix snapshot note); N1–N5 are notes.
- Nothing about Pant or BG internals is in the repository.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-21): follow-up commit fef85b7 (README e4a3f611) delta-checked. R1–R4 and N1–N5 are applied. PASS, with one note

- **The commit.** HEAD equals origin/main at fef85b71c9577a791210c1faada2ddaa663eab2d. The diff against 88d64cf touches README.md only
  (+27/−13). The trailer is Co-Authored-By only, with no session URL. README.md md5 is e4a3f6113ec93b2fd216ab71c58e3fde. The diff was
  read in full.
- **R1 RESOLVED.** "Once our formalization exists, that proof will sit inside its checked dependency closure".
- **R2 RESOLVED.** "...with both kernels (Lean's and nanoda) on 7 October 2026, locally and without Comparator's sandbox".
- **R3 RESOLVED.**
  - Bugs are now credited to "independent audits, including known-answer tests … (Arda #739, #740)".
  - The residual wrong-statement risk is stated (N5).
  - The note on the vendored copy is accurate: arb_dh "samples the boundary rather than certifying it", emit_baez_duarte is present,
    and the project uses neither.
- **R4 RESOLVED.** Steps 4, 5 and 6 carry status labels, and the AI-use sentence is now an aim, pointing to those labels.
- **N1–N4 applied.**
  - C ≈ 6.4847 is defined (bb's Arb value is 6.484667…).
  - Step 5 has the continuity step.
  - The pole exception appears twice.
  - The 7/8 result is called an "unrefereed preprint, with a Lean proof".
- **Note (does not block).** "A newer snapshot will replace it" is a public commitment, while the decision whether to re-vendor (here
  and in the BG repository) is going to the user. If the user decides otherwise, soften it to "is planned to".
- **Verdict.** The public README at fef85b7 is ACCURATE against the record. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-10-21): commits 7235448 and 3e046e6 (HEAD 3e046e6 = origin/main) checked. Item (0) is NOT reopened. ACCURATE after P1

- **What bb read.**
  - The clone was fetched; HEAD equals origin/main at 3e046e6ef8758f5004088107ce1b661bb9fa17b4. Both commit messages and full diffs
    were read. Both trailers are Co-Authored-By only, with no session URL.
  - Files, md5s computed by bb:

    | file | md5 | read |
    |---|---|---|
    | formalization/CN1Challenges/ClassNumberOne.lean | c162eee6 | |
    | formalization/comparator/ClassNumberOne.json | e6ac5014 | |
    | formalization/README.md | 794c2e4c | in full |
    | README.md | fc604f9c | the changed hunk, and the AI-use and trust-base sections |

    Snapshots are in review_cn1/repo_3e046e6/.
- **Item (0) is not reopened.**
  - `diff` against the reviewed F0/Challenge.lean 409e6f85 shows exactly two changed lines, :14 and :20. Both are in the module
    docstring `/-! … -/`: "(PLAN §1)" became "(see the README)", and "Not RH work. conjecture1_proved = False." was removed.
  - The theorem, its own docstring and everything from :23 to EOF are byte-identical.
  - A module docstring is not part of the theorem's type or its ConstantInfo, which is what Comparator compares. So REVIEW_F0
    (399323fb) applies unchanged to c162eee6.
  - The Comparator config is byte-identical to F0's e6ac5014.
- **No internal material.** A grep of every tracked file outside telperion/ for bb, REVIEW_, PLAN, session ids, Pant, concave, KT,
  CORE, the internal tree, the auditor's tree, /Users/, conjecture1 and sorryAx finds nothing. Removing "conjecture1_proved" from the public docstring
  is right.
- **Accurate.**
  - The top README's status line ("the statement is written and reviewed … the proof is not") is accurate.
  - formalization/README's statement block matches the file.
  - "It uses only Mathlib definitions" is accurate.
  - The Comparator paragraph is accurate: the challenge module, `CN1.Main` "not yet written", both kernels, and the three axioms.
  - The Squarefree tamper is right: ℚ(i) contains 2i with (2i)² = −4, h(ℚ(i)) = 1, and 4 ∉ the set.
  - "An independent AI review session" is explained by the AI-use section ("several separate sessions: one does the work and another
    independently reviews it").

**Binding (follow-up commit, on the user's standing go for this repository).**
- **P1. The kernel-checked lemma is cited but not in the repository.** formalization/README :18–19 says the review included "a
  kernel-checked lemma that the hypotheses are satisfiable for every squarefree m". That is true (bb_nonvacuity.lean 883f1b84), but
  a reader cannot check it. The repository's own aim (AI-use: "every claim here is either machine-checked or labelled with how it
  was obtained") calls for a label, as R4 did for the witness primes.
  - Either add "(not yet in this repository)", or include the lemma, which is the user's call.
  - Commit 7235448's message says "(checked in the kernel)" too. It is public history and should not be rewritten; the README label
    is enough.

**Notes (do not block).**
- **N1. The pin is stated, but nothing in the repository builds it.** formalization/ has no lean-toolchain, lakefile or manifest. The
  Mathlib revision appears only as the short hash "d13f23b" in the docstring, and "pinned … to the Mathlib revision used by
  openai/math" names no commit.
  - Suggest giving the full hash d13f23b723b8a846827a245b89c10fc7d3f11612 in formalization/README, and saying the project files
    arrive with the proof (or adding lean-toolchain now).
- **N2.** "Every imaginary quadratic field ℚ(√−m) satisfies the hypotheses, and the hypotheses force K ≅ ℚ(√−m)" is standard
  mathematics, not kernel-checked. bb's lemmas cover satisfiability for the ℚ[X]/(X²+m) model, and that the hypotheses force K to be
  imaginary, not the isomorphism. To match the labelling aim, add "(standard)", or keep the claim as it is with the lemma sentence
  labelled per P1.
- **Verdict.** HEAD 3e046e6 is ACCURATE once P1 is applied. Item (0) stands for c162eee6. Including bb's lemma, credited, is the
  user's call. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

**Addendum 2, follow-up (2026-10-21).** HEAD is 8cb9db06ec0201299255642e0abeab58ff3c44e7, equal to origin/main.
- The diff against 3e046e6 touches formalization/README.md only (now bfd19168896ebbda48ec5471ac4e4a23). Its three hunks are exactly
  P1 ("(not yet in this repository)"), N1 (the full Mathlib hash, and "project files … will arrive with the proof") and N2
  ("(standard facts)").
- The trailer is Co-Authored-By only, and history is not rewritten.
- P1, N1 and N2 are RESOLVED. The public text at 8cb9db0 is ACCURATE. AI review by bb, NOT an operator read-back.
