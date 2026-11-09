# REVIEW_PLAN_CN1: bb's review of CN-1 PLAN v1b (DRAFT) and KT-CN1 v1, 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False
(CN-1 is not RH work). Nothing leaves the team without the user's word. The user writes all correspondence to Tao. KT-CN1 is a DRAFT;
approving it is the user's decision.

**Versions reviewed.**
- PLAN.md v1b, md5 bdeb8002c8d952edeae32a61cc6703d6, read to EOF. It supersedes v1 (9ad331fb) and v1a (1d348974), as the lead asked.
  The v1 → v1b diff (§0a, P1–P5) was read in full. bb's copies: PLAN_as_received_9ad331fb.md (v1) and PLAN_v1b_as_received_bdeb8002.md (v1b).
- check/cs_threshold.py, md5 972edd87303f51f115ec88cc4b583c5b, read to EOF.
- OAI's challenge statement: [local path] replay tools]/ComparatorChallenges/DirichletSevenEighths.lean, read in full; [local path] replay tools]/REPLAY_REPORT.md
  :1–30.
- bb's own code, in [auditor's tree]/review_cn1/check/:
  - bb_cs_check.py: the prefactor test and Arb certification;
  - bb_witness.py: the finite part.
- Tao's 2026-10-20 post, read through a WebFetch summary, not verbatim. Before anything is said publicly, the user should read it at
  source.

## Verdict: the plan is SOUND, and the mathematics of §1 is CORRECT, with four fixes (M1–M4). KT-CN1 v1 is NOT READY: it needs K1–K4. Two §0a factual corrections (S1–S2) are binding before any of §0a's content goes into D3 or D4.

## (a) The mathematics of §1, checked step by step

- **Step 1 (h = 1 ⇒ ζ_K = ½ Z_Q): CORRECT for d > 4.**
  - The units are ±1, every ideal is (α) with exactly two generators, O_K = ℤ[ω], and N(x + yω) = Q(x, y). The discriminant of Q is −d
    in both cases.
  - In Lean this needs Mathlib's ring of integers of ℚ(√−m) made explicit. That is part of F0/F2's survey.
- **Step 2 (ζ_K = ζ·L(s, χ_{−d})): CORRECT** (standard). F2's route via r_Q(n) = 2Σ_{m|n} χ(m) under h = 1 is right.
- **Step 3 (Chowla–Selberg): the main terms are CORRECT; the check script's Bessel constant is WRONG by a factor of 2 (M1).**
  - bb re-derived the formula by Poisson summation in x, using ∫e^{−2πikx}(x² + c²)^{−s}dx = (2π^s/Γ(s))(|k|/c)^{s−1/2}K_{s−1/2}(2π|k|c),
    checked at s = 1. For ½Z_Q the Bessel prefactor is **2^{s+3/2}π^s/(Γ(s)d^{s/2−1/4})**. cs_threshold.py uses 2^{s+1/2}.
  - COMPUTED at s = 2 against 2000² lattice sums with Richardson extrapolation, for d = 7, 8, 11, 15 and 20:
    - 2^{s+3/2} agrees to about 1e-10;
    - 2^{s+1/2} is off by 1.5e-3, 7.6e-4, 1.2e-4, 1.5e-5 and 1.7e-6 respectively.
  - The script's own s = 2 sanity check, at d = 163, 67 and 164, could not see this. The Bessel term there is about 1e-11, below the
    R = 400 truncation error of about 1e-6.
  - **The threshold is unaffected**, since the Bessel term is about 1e-36 at d ≈ 655. But F3 must use the correct constant and must be
    tested where the Bessel term is visible, at small d.
  - Continuing to s = 7/8 by the identity theorem is right. Both sides are analytic on {Re s > 1/2} ∖ {1}, which is connected.
- **Step 4 (the threshold): CERTIFIED by bb with Arb** (python-flint, 200 bits):
  - ζ(7/4) = 1.962320099451…; ζ(3/4) = −3.441285386945…; ζ(7/8) = −7.431961329325… (< 0);
  - C = 2^{3/4}√π Γ(3/8)/Γ(7/8) = 6.484667883260…;
  - the main term M(d) = ζ(7/4) + C·d^{−3/8}ζ(3/4) has its zero at **d\* = 653.98763477…**;
  - M(651) < 0, M(652) = −0.0022412 < 0, M(655) = +0.0011379 > 0 and M(659) > 0, all as Arb balls with certified sign.

  So, with the Bessel term bounded: h = 1 and d > 4 imply d < d\* ≈ 653.988. Admissible discriminants are d ≡ 0, 3 (mod 4), so d ≤ 652.
  The largest fundamental such d is 651. This agrees with LemmaLab's "d ≤ 653" and Tao's "d < 655" (thread, via WebFetch).
  - **M4.** State D2 exactly as "d < d\* (certified), hence d ≤ 652". Do not state it only as an integer threshold, because 653 and 654
    are not admissible.
- **Step 5: CORRECT.** OAI's replayed statement (DirichletSevenEighths.lean) reads: for every q ≠ 0, every χ : DirichletCharacter ℂ q
  (imprimitive included), Re s > 7/8 and ¬(χ = 1 ∧ s = 1), Mathlib's LFunction χ s ≠ 0.
  - This covers χ_{−d} once it is a Mathlib DirichletCharacter of modulus d.
  - Then L(σ) > 0 on (7/8, ∞), by the Euler product for σ > 1 and the intermediate value theorem. Hence L(7/8) ≥ 0, while
    ζ_K(7/8) > 0 with ζ(7/8) < 0 forces L(7/8) < 0.
  - F0/F1 should check that Mathlib has the Kronecker symbol for composite moduli as a DirichletCharacter. If not, it is a small build.
- **Step 6 (finite part): CORRECT, with the representation bound stated per case (M2).**
  - Write Q = (x + by/2)² + (d/4)y².
    - For b = 1, y ≠ 0 gives Q ≥ (d+1)/4, with equality at |y| = 1.
    - For b = 0, y ≠ 0 gives only **Q ≥ d/4**, attained at Q(0, ±1) = d/4.
  - The plan's single bound "p < (d+1)/4" still works for split primes when b = 0. Then p ≤ d/4, and p = d/4 would divide d, so it would
    be ramified, not split. Say so explicitly.
  - **COMPUTED** (bb_witness.py): all 190 non-Heegner fundamental −d with 4 < d ≤ 652 have a split witness prime below the per-case
    bound. The 7 Heegner discriminants in that range have none, which is the consistency check. So F5's witness list is complete.
  - Robustness, if wanted: a ramified prime below the per-case bound is also a valid witness, by the same argument.
- **M3. Conventions.** F0's list {1, 2, 3, 7, 11, 19, 43, 67, 163} is of **squarefree radicands m**, but §1, D2 and the 652 bound use
  **d = |disc|**, with d ≡ 3 (mod 4) or d ≡ 0 (mod 4).
  - Write the map once: |disc ℚ(√−m)| = m if m ≡ 3 (mod 4), else 4m.
  - Note that the analytic argument assumes d > 4. The cases m = 1 and m = 3 (|disc| = 4 and 3; w = 4 and 6) are in the list and need
    the converse direction only.

## (b) KT-CN1 items 0–5: not sufficient. Add K1–K4

- **K1. Make item (3), "no Heegner, Baker or Stark input", checkable.**
  - Require a dependency audit of the final theorem's closure. It must contain no imported classification of class-number-one fields
    and no file that states one.
  - The non-Mathlib declarations used must be OAI's files and CN-1's own, listed.
  - Without this the item cannot be verified.
- **K2. Trust base.** P1 lists "the OAI 7/8 theorem" in the trust base. Since its Lean proof is inside the checked closure, it is not a
  trust item.
  - The trust base is: the statement (with the Mathlib definitions it uses, such as classNumber), the kernel(s), and the three axioms.
  - That OAI's manuscript is unrefereed bears on understanding, not soundness. Fix P1 and KT item (3) accordingly.
- **K3. bb's independent Comparator replay** of the final artefact, with both kernels, in bb's own environment. Item (4) as written
  covers only the mathematics and the numerics.
- **K4. The numerics must be about Mathlib's functions.**
  - The F4 enclosures must be proved for Mathlib's riemannZeta (at 7/4, 3/4 and 7/8) and Real.Gamma or Complex.Gamma (at 3/8 and 7/8), and
    the Bessel bound B(d) must be proved for the remainder that F3 actually defines. Enclosures of hand-written series are not enough.
  - The pinned environment (OAI v4.34.1 / Mathlib d13f23b) should also be named in the KT.
- **Caveat for D3.** Our Comparator runs are local and NOT sandboxed, since landrun is Linux-only and a shim was used (REPLAY_REPORT
  caveats). D3 must say so.

## (c) Is D1 already done? Not as of the post (read 2026-10-21, via WebFetch summary; verify at source)

- **No completed, kernel-checked Lean formalisation is reported.** LemmaLab's Lean was "reviewed with AI assistance (no sorry, no extra
  axioms, no native_decide) but not compiled".
- **Tao's terms.** Lean is welcome but not required. AI use is permitted "so long as it is disclosed". He asks contributors "to not
  prioritize speed above quality", and asks for due diligence "with an independent AI tool".
- **Others' numbers** (as summarised):
  - michaelmross: q < 10¹⁰, by Chowla–Selberg;
  - LemmaLab: d ≤ 653 (7/8) and d ≤ 1151 (11/12, uncertified);
  - Tao: d < 655 (7/8) and d < 1475 (11/12);
  - twinheterodox: q < 4000 and q < 2000;
  - Henric Larsson: d < 50,000.
- **The thread is live.** Re-check it immediately before anything is posted.

## §0a: binding factual corrections before D3/D4 (S1–S2), and notes

- **S1 (P3).** "Winding sample-only, #739/#740; arb_fakes, #741" mislabels #739. The record says:
  - **#740** made arb_dh winding rigorous; it had been node-sampled.
  - **#739** fixed the Báez-Duarte family, which "was NOT an RH criterion".
  - **#741** merged the guarded arb_fakes counter.
  - The DH inventory had also missed an off-line zero (5, not 4).

  Use these exact descriptions in anything for Tao.
- **S2 (P5).** "BG Lean on GitHub, Comparator-passed" needs the record's caveat: it passed locally on macOS on 2026-09-27, NOT
  sandboxed (shim), and not yet in CI, while the public BG status texts still say "to come". Either update the public texts first,
  which is the user's call, or state the caveat.
- **P5's confidentiality clause is right and binding.** Only the arc may be described; nothing about Pant's unpublished drafts; never
  concave.pdf. This is consistent with the record.
- **N1 (P4, credit).** The thread credits the Chowla–Selberg route to michaelmross and LemmaLab, with Tao giving d < 655, and the
  Rabinowitsch sieve to twinheterodox and michaelmross. The formula is Chowla–Selberg's, and step 6 is Rabinowitsch's. Credit all of
  them, after checking at source.
- **N2.** The plan's governance (§0, §4: nothing leaves the team, no pushes, md5s computed before quoting) is right.
  "Mathlib contributions only later, with Tao's blessing and the user's go" is consistent with the standing rule that Mathlib work stays
  internal.

## Record

- PLAN v1b bdeb8002: the plan is sound and the §1 mathematics is correct.
  - M1: the Bessel constant 2^{s+3/2} (the script's 2^{s+1/2} is wrong; threshold unaffected).
  - M2: the per-case representation bound.
  - M3: radicand versus |disc|.
  - M4: state the bound as d < d\* ≈ 653.988 (Arb-certified), hence d ≤ 652.
- The finite part is COMPUTED complete: 190 split witnesses.
- KT-CN1 v1 is NOT READY. K1 (dependency audit), K2 (trust base), K3 (bb Comparator replay) and K4 (numerics on Mathlib's functions,
  pinned environment) are needed.
- §0a needs S1–S2 before any use in D3 or D4.
- D1 is not yet done by anyone, per the post as summarised.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-21): PLAN v2 (ea2b90a8) delta-checked. All items are applied. KT-CN1 v2 is READY for the user's decision

- **The diff.** PLAN.md ea2b90a853225def2ba05e523007c53e. The pre-edit copy PLAN_pre_v2_bdeb8002.md is byte-identical to bb's v1b copy.
  The diff was read in full.
- **The fixed scripts.** cs_threshold.py 5d52cb3c and arb_threshold.py 1f3bfdc1, with pre-fix copies 972edd87 and c4c0082b kept.
  - cs_threshold.py:16 now uses 2^{s+3/2}.
  - bb ran arb_threshold.py from a scratch copy: ζ(3/4) < 0 and ζ(7/8) < 0; M(652) = −0.0022411806… < 0; M(655) = +0.0011379074… > 0,
    all certified; B(655) (n < 60) = 1.297e-35, so M(655) − B(655) > 0.
  - B(655) as computed is a truncated series. The tail and K-Bessel inequalities are labelled FROM MEMORY in step 4, to be replaced in
    Lean by F3's proved bound. Correct labelling.
- **M1–M4 RESOLVED.**
  - Step 3 carries the 2^{s+3/2} prefactor with the history of the error.
  - Step 6 has the per-case bound and bb's 190/7 count.
  - There is a Notation paragraph; F0 is in radicands; the m → d map is right ({4, 8, 3, 7, 11, 19, 43, 67, 163}).
  - D2 reads "d < d* = 653.98763… (certified), hence d ≤ 652; largest fundamental 651".
- **K1–K4 RESOLVED.** KT-CN1 v2 has:
  - the pin, with a change of pin being a KT amendment;
  - (3) the dependency audit, adding Goldfeld–Gross–Zagier to the excluded list;
  - (4) numerics about Mathlib's riemannZeta and Gamma and about F3's actual remainder;
  - (5) bb's two-kernel Comparator replay.
  - Items (0)–(2) and (6) are kept.
  - The trust base in P1 excludes the OAI theorem, and the unsandboxed caveat is in P1 and §3.
- **S1, S2 and N1 RESOLVED.** P3's PR attributions now match the record (#739 Báez-Duarte; #740 winding sample-only plus DH 4 → 5;
  #741 guarded arb_fakes). P5 carries the BG Comparator caveat. P4's credits are listed, to be checked at source.
- **Verdict.** CN-1 PLAN v2 is ACCURATE. KT-CN1 v2 is READY for the user's decision; approving it is the user's, not bb's.
  - Before any public text, the user should read Tao's thread at source. bb's reading was a WebFetch summary.
  - conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-10-21): KT-CN1 v2 IN FORCE (relayed). The PLAN change is checked

- **The approval.** The user approved KT-CN1 v2 at 14:04 on 2026-10-21, in the lead's session. That is relayed; bb did not see it typed.
- **The file.** PLAN.md 8476c7938f637363813939916f514109. The pre-approval copy PLAN_pre_inforce_ea2b90a8.md is byte-identical to bb's
  v2 copy. The diff is one hunk, the §3 heading recording the approval and citing REVIEW_PLAN_CN1 ec8e9c3e. Nothing else changed.
- **Next.** F0, the Lean statement, comes to bb before any proof work relies on it (KT item 0). bb will check:
  - faithfulness to the classical theorem, with radicand m;
  - the Mathlib definitions it uses (classNumber; the quadratic-field construction);
  - the Comparator challenge file.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 3 (2026-10-21): the KT-CN1 item (3) / K1 amendment (PLAN ace53af8) delta-checked. SOUND; one wording gap (W1) for the user

- **The decision.** The amendment is the user's decision, relayed by the lead; bb did not see it typed. This is an AI delta check
  of the text and the evidence. It is not the user's read-back.
- **The file.**
  - PLAN.md is ace53af8ce6675674f26aecd104bfdca. The pre-edit copy PLAN_pre_K1amend_8476c793.md is byte-identical to bb's
    in-force copy (8476c793).
  - The diff is one hunk, in item (3) (:141–145): "is OAI's (family 003), or belongs to a package that OAI's proof imports
    (PrimeNumberTheoremAnd, RellichKondrachov) at the pinned commit with OpenAI's published lean4341 patch, or is CN-1's own. The
    name scan covers those packages too", plus the amendment note.
  - Nothing else changed.
- **bb re-checked the evidence independently.**
  - **The closure** (F6/audit_closure.txt 6e62b599, 129,170 constants). By root package: Mathlib 92,527; OAI 26,740; Init 8,088;
    CN1 1,028; PrimeNumberTheoremAnd 375; Batteries 215; RellichKondrachov 191; Aesop 3; Std 2; Lean 1.
  - **The two packages' closure modules are purely analytic.** From PrimeNumberTheoremAnd: Wiener (260), Sobolev (92),
    SmoothExistence (18) and Fourier (5). From RellichKondrachov: the Sobolev/H¹ chain, L² compactness (Fréchet–Kolmogorov,
    Arzelà–Ascoli, smoothing, kernels) and Lp restriction. No number-field module is in the closure.
  - **The name scan found nothing.** bb scanned every closure constant outside Mathlib, CN1 and the core libraries for
    classNumber, ClassGroup, Heegner, Baker, Stark, Goldfeld, Gross, Zagier, class_number, IsPrincipalIdealRing, PrincipalIdeal,
    ImaginaryQuadratic and tenthDisc. There are no hits in either package.
    - The only hits are OAI-internal `instIsPrincipalIdealRingO` instances for specific orders (Eisenstein, Hecke and prime-row
      families) and `principalIdealHom`/`dualPrincipalIdeal`. These are PID facts about particular rings, not a class-number
      classification, and the "OAI's (family 003)" clause covers them.
    - Heegner, Baker, Stark and Gross–Zagier names occur only in CN-1's own code (3 constants: the nonHeegner witness list).
    - So **neither package can bring in a class-number input** through the closure.
  - **The patches are exactly OpenAI's**, which is equality, not just containment. [local path] is at HEAD adc7f124 with
    lean/patches pristine (24 entries: 23 patches and a README). OpenAI's lake-manifest pins PrimeNumberTheoremAnd at c39a7511 and
    rellich-kondrachov at 70f85d4c, and both package checkouts are at those commits.
    - **rellich-kondrachov:** the `git diff HEAD` patch-id equals the published patch's (3c68ae44), the changed-file sets are
      equal, and there are no untracked files.
    - **PrimeNumberTheoremAnd:** the patch-ids differ, but only because the patch adds 47 new files, which `git diff` doesn't
      show. The 47 untracked files equal the patch's 47 `/dev/null` entries, and the modified sets are equal.
    - Reverse-applying the patch in a scratch copy (rsync without .lake) leaves `git status` clean at c39a7511. So the local tree
      is exactly commit + patch.
    - Every one of the two packages' closure modules is among the files the patch touches.
- **The wording is SOUND.**
  - It names the two packages, pins them to the commit and the published patch, and extends the name scan.
  - It also matches how the closure arises: both packages enter only through OAI's 7/8 proof, which K2 requires to be in the checked
    closure.
- **W1 (wording gap, for the user's decision; the KT text should be literally satisfiable).** "Every non-Mathlib declaration is …
  OAI's, … those packages, … or CN-1's own" is not literally true. The closure also contains Lean core (Init 8,088, Std 2, Lean 1)
  and Mathlib's own dependencies (Batteries 215, Aesop 3). The pre-amendment text had the same gap. Suggested addition: "(Lean core
  — Init, Std, Lean — and Mathlib's dependencies Batteries and Aesop count with Mathlib.)"
- **W2 (optional precision).** "At the pinned commit" could name the commits: "as pinned by openai/math adc7f124's lake-manifest:
  PrimeNumberTheoremAnd c39a7511, rellich-kondrachov 70f85d4c".
- **A note on the patch's scope.** The PrimeNumberTheoremAnd lean4341 patch is more than a compatibility patch: it adds 47 new
  files of OpenAI content (Catalan/, Erdos970/, SiegelZeros/, …). None is in the closure, and the wording "OpenAI's published …
  patch" covers them anyway.
- **A stale record.** [local path] replay tools]/REPLAY_REPORT.md :10 says "OpenAI applies local patches to two dependency packages". There are 23.
  Its axiom-check argument still holds, since Comparator checks every exported constant's axioms. The report's owner should append
  a dated erratum rather than rewrite it.
- **For bb's KT item 5 replay.** As the lead asks, bb will apply the two patches itself, from [local path] onto
  fresh checkouts at the pinned commits, where feasible. bb will treat the other 21 patched packages the same way if they are in the
  closure. The audit above shows they are not.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

**Addendum 3, follow-up (2026-10-21).**
- **The edit.** PLAN.md is now 949f7980ccd259dcdd2bf168d25a0dc6. The pre-edit copy PLAN_pre_K1W_ace53af8.md is byte-identical to
  bb's ace53af8 copy. The diff is one hunk, and it is W1 and W2 in bb's wording: the commits pinned by adc7f124 (PNT+ c39a7511,
  rellich-kondrachov 70f85d4c), and "Lean core (Init, Std, Lean) and Mathlib's dependencies (Batteries, Aesop) count with Mathlib".
  It is accurate. K1 now reads as literally satisfiable by the closure bb audited.
- **Governance.** bb proposed W1 and W2 for the user's decision. The lead applied them first and is informing the user, with a veto.
  KT text is the user's, so bb records this edit as **pending the user's confirmation** (relayed). Until the user confirms, the
  ace53af8 text is the version the user decided.
- **The erratum.** The dated erratum was appended to [local path] replay tools]/REPLAY_REPORT.md (now 0b13ba37), with :10 untouched. It is
  accurate.
- AI review by bb, NOT an operator read-back.

**Addendum 3, follow-up 2 (2026-10-21).**
- The user CONFIRMED W1 and W2 ("Confirm both"). That is relayed by the lead; bb did not see it typed.
- PLAN.md is now 48e4e7d973cfeda7d2c3f11a88bbdda8. The pre-edit copy PLAN_pre_K1conf_949f7980.md is byte-identical to bb's 949f7980
  copy.
- The diff is the amendment annotation only. It records that W1 and W2 were applied before the user saw them, and then confirmed.
- **Item (3) of record:** the 949f7980 wording, user-confirmed. The pending status from follow-up 1 is closed.
- AI review by bb, NOT an operator read-back.
