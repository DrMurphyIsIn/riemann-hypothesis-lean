# REVIEW_KERNEL_ROUTE: bb's pre-publication review of the kernel-route package (class-number-3500/kernel-route/)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. Publication is the user's
decision.

**Object.** rec1/kernel_route/, MD5SUMS.txt **4564cec8** (59 entries). All 59 md5s were re-verified, and the
directory holds 60 files.

**What bb did.** Copies only (scratch directory kr/); no lake; Lean only as plain `lean` under leanlock, read-only; no team file
written except this one.
- Read README, DESIGN, FORMAT, lean/README and example/README to EOF.
- Checked every quoted Lean block and `file:line` citation mechanically against lean/.
- Compared lean/ with the built tree and with the 2026-10-25 originals.
- Checked the X_3500 instance with bb's own exact-rational code against entry 5's `lt_classNumber_of_bounds`.
- Re-ran copies of the generators (`--verify`), cover_check and its negative control, threshold_3500.py and cost_model.py.
- Ran pinned nanoda on the lead's N = 10 export and on bb's own tamper.

## Verdict: PASS on the mathematics, the labels and the example. Three corrections are needed before publication (C1–C3); the rest are nits

### 1. The labels match lean/ ✓

- **lean/ is the built tree.**
  - The 8 shipped files are byte-identical to rec1/kr_build (the N = 10 build).
  - Five (Mu, Soundness, Field, Check, Range) are byte-identical to the 2026-10-25 originals in ehc1/sieve/lean.
  - Defs, Lemmas and AsmCheck carry the "built md5s" of lean/README (09e32558 / bf589cfa / 0f54596c). With every comment and
    docstring stripped, their code is **identical** (108 / 669 / 97 code lines), so the comment-only claim is verified.
  - 2,389 lines in total ✓.
- **The quotes are verbatim.**
  - Every line of the 11 quoted Lean blocks in DESIGN (13 cited ranges) is found inside its cited line range (modulo list
    indentation, a trailing `:= by` and an added trailing comment).
  - In reverse, no statement line in a cited range is omitted. Only two proof lines are (`classical` at Field:118, an
    `obtain` at Lemmas:593).
  - 28 of the 30 `name (file:line)` citations are exact. Two are off by one: `dfsY` sits at Defs:78 (cited as the range 77–95,
    fine), and `R` at Lemmas:376 (cited 377).
- **PROVED / MEASURED / OPEN** are used correctly throughout, with the exceptions in C3.
  - The recorded axioms in kr_build/kr_check/axioms.out match example/README: asm_ok [propext]; asm_hB the three;
    covers_exceptionsOK_of_asmB [propext, Quot.sound]; lt_classNumber_of_blockOK and mu_le_classNumber the three.
  - bb added a read-only check of a block theorem (plain lean over kr_build's oleans): `blk_A_00000_ok` and `pats_ok` print
    exactly [propext, Classical.choice, Quot.sound]. So FORMAT §6's "must print exactly the three" is right for blocks.
- **Entry 6's numbers** (50,299,869 fields; F = 3,495,584,467, h = 3477) match class-number-3500/README.md ✓. "Ten
  published thresholds" follows entry 5's own wording ("ten explicit thresholds and three point values"; Thresholds.lean has
  14 theorems). |D| ≥ 2^40 ⇒ h ≥ 17,450 is the N = 17449 instance ✓.

### 2. X_3500 = 2.8·10^10 ✓ (exact rationals, bb's own code)

With q = 1673320053/10000, r = 13233/10^8, s = 12054553/(5·10^7), e = 493/10^7 and N = 3500, all five hypotheses of
`lt_classNumber_of_bounds` (two-sided-bounds/…/SevenEighths.lean:228–239) hold:
- q² = 27,999,999,997.7 ≤ X;
- (4/(πX))³ ≤ r⁸;
- the s⁶ bound;
- (2/q)⁷ ≤ e⁸;
- **hfin = 1.175585·10⁻³ > 0**.

This is a statement about rationals only; it is not yet a Lean theorem, as the README says.
- bb's run of threshold_3500.py reproduces threshold_3500.out byte-for-byte. Its sanity lines regenerate the published
  (q, r, s, e) of X_1000, X_2000, X_5000 and the 1.98·10^10 point exactly, as Thresholds.lean has them.
- **Nit:** the "smallest X on a 10^7 grid" is a bisection endpoint, 27,966,357,421, to 10^7 resolution and not a grid point.
  Say "2.797·10^10 (bisection to 10^7)".
- **Nit:** "the same margin as the published instances" should be "a comparable margin" (1.18e-3 against 1.11e-3, 7.4e-4 and
  6.2e-4 for N = 1000, 2000, 5000).

### 3. The example (N = 10) ✓ reproduced

- **Regenerate-and-diff.** From copies of gen/ and example/, the five `--verify` commands each print `REGENERATE-AND-DIFF
  PASS` (rc 0), and example/ is unchanged.
- **Coverage.** cover_check gives 25 PASS lines and `COVER CHECK PASS`. With family A's claim shortened to 54000 it gives 3
  FAIL lines and `COVER CHECK FAIL` (rc 1). The README's "4 FAIL lines" counts the final line.
  - **Nit:** the FAIL line reads "the last claim ends at 54000 = 54500". The message is the PASS-form sentence, so on failure
    it reads as an equality.
- **Second kernel.** Pinned nanoda (37cb87b7, fe6d48cf) on the lead's 286,905,301-byte export (md5 642d2702): rc 0, 17.2 s.
  bb's own tamper changed one middle digit of **blk_B1_00000's** E (a different family and block from the lead's A_00000);
  nanoda gives rc 101, `self.def_eq(u, v)` at tc.rs:981. The block theorems are therefore inside the checked closure.
- **Lean negative control.** The recorded neg.log fails at `B00000.lean:10:58: Tactic decide failed`. The file was restored
  (f912d8ed = shipped), and restore.log ends "Build completed successfully".

### 4. FORMAT's per-range certificate against the soundness lemmas ✓ (once the parametrised lemma exists)

The delivered artefacts supply every hypothesis of the cited lemmas:
- `blockOK b = true` is the block theorem.
- `PatsOK b.pats` comes from `Base.pats_ok` (the shared table).
- The residue and 4Y² < d (A), Y² < m0 (B) are checked inside `blockOK` (Defs:152–158). bb checked the FORMAT JSON example:
  m0 = 3,495,584,471 is the first m ≡ 3 (mod 4) above F, and Y = 29,561 = ⌊√((m0 − 1)/4)⌋.
- The coverage `hlo / hhi / hmod` comes from `coversB`.
- `b.Y < 2^64` comes from `Y² < X ≤ 2^128` (DESIGN §6 names this hypothesis).
- The exceptions are covered by `checkAt N` with `PrimesOK SP.P` inside the assembly.
- W is excluded from the statement.

The template of FORMAT §2 is what gen_blocks writes (checked on A_00000 and B1_00000).

### C1 (correct before publication): the wall-time paragraph of README §cost is not consistent with its own RAM assumption

- **The flaw.** The month figures assume "9–16 GB per process, so four to six Lean processes fit". That is the MEASURED RAM at
  Y ≤ 20,027 (the h ≤ 1000 range). Every block above F(3500) has Y ≥ 29,561. There the README's own linear extrapolation
  gives **20.7 GB at the bottom and 48.5 GB at the top** (L = 10^5).
- **bb's memory-weighted estimate** (own code, the same affine fits, blocks above F only):
  - one kernel pass needs about 82,000 GB-h at L = 10^5;
  - on 96 GB that is **≥ 1.2 months per pass and about 4.7 months for the four passes** (build, recompile, two replays, if
    replay RSS ≈ build RSS);
  - on 256 GB it is about 1.7 months for the four passes.
- **Shrinking L does not help much.** If RAM scales with L, the GB-hours, and so the memory-bound wall time, are
  L-invariant, and smaller L only adds CPU-h. So "2.5–3.5 months for 10,000 CPU-h" on 96 GB is too low, and the band's lower
  end ("one month") needs about 450 GB for the full audit.
- **The verdict "one to four months does not stand on 96 GB" holds, more strongly.** Restate the paragraph memory-weighted,
  labelled ESTIMATE:
  - the binding constraint is RAM, at about 82,000 GB-h per kernel pass above F under the linear extrapolation;
  - whether RAM is linear above Y = 20,027 is unmeasured, and it decides the band;
  - so is the affine time fit, which is extrapolated about 4× beyond the measured Y.
- **The 25,000 CPU-h central figure stands as stated** (band 10,000–45,000): bb reproduces 10,756 / 21,511 / 43,023 CPU-h
  for L = 10^5 / 5·10^4 / 2.5·10^4.
- **The cost model's scope (nit).** It sums every block from m = 3 (105,000 blocks), but the verdict is about the sieve above
  F. Above F it is **91,894 blocks and 10,184 CPU-h** (four passes, L = 10^5), about 5% less.
- **The sanity check.** Done on the real h ≤ 1000 range above F(1000), the model gives **5,165 blocks and 33 CPU-h,
  exactly** the recorded production figures. That is stronger than the "6,021 blocks, 36 against 33" quoted, which counts
  from m = 3. Use it.

### C2 (correct before publication): FORMAT §7's acceptance lacks the second-kernel vacuity guard

- **The gap.** Item 4 ("accepted by nanoda") does not require the export-size check and the planted-digit must-reject.
- **Why it matters.** The pinned nanoda prints nothing on success, and an empty or truncated export also exits 0. Memory
  reference_kernel_empty_export_vacuous records this, and example/README step 4 says so itself.
- **Fix.** Add to item 4: "with the export's byte size recorded, and nanoda re-run on a copy with one digit of one block's E
  changed, which must exit non-zero". Then the range's negative control covers both kernels, not only the Lean build.

### C3 (correct before publication): say plainly in README §2 that no range statement has been kernel-checked at any size

- **What exists.**
  - The N = 10 example proves `asmP Bs SP.P xs = true` and every `blockOK`. The lemma that turns these into the range
    statement (the parametrised `covers_exceptionsOK_of_asmB` plus item 8) is unbuilt.
  - For h ≤ 1000 that lemma exists, but `asmB` ran only at test scale (two blocks), not over a real range.
- **The problem.** README §2's "no range … has been kernel-checked end to end **at production size**", next to the
  2026-11-04 example build, can be read as saying a smaller range was. example/README and lean/README state the gap
  correctly.
- **Fix.** Add to README §2: "no range statement has yet been kernel-checked at any size: the example stops one unbuilt lemma
  short".
- **Effort figures disagree.** "How to take part" step 4 calls that lemma "a day's work", while DESIGN §6 says "hours of
  work … not days". Use one figure.

### Nits (no change to any claim)

- **FORMAT §1 table and §9 count from m = 3, not from F.** The table's "lanes in all" (7.0·10^9 / 1.75·10^9 / 1.75·10^9) and
  §9's "105,000 blocks" are for [3, X). For the target range [F + 1, X) they are 6.13·10^9 / 1.53·10^9 / 1.53·10^9 lanes and
  91,894 blocks.
- **FORMAT §6, native_decide.** It says `native_decide` "adds `Lean.ofReduceBool`". On v4.34.1 it adds
  `<decl>._native.native_decide.ax_…` (DHZ-1 CONTROLS finding 1; example/README step 3 has it right). The exact allow-list
  catches it either way.
- **DESIGN §8 against cost_model.out.** DESIGN §8 quotes SIEVE_SCOPE's first-design figures (3,800 and 85,000 CPU-h, at about
  0.43X radicands). cost_model.out's first-design lines give 3,245 and 74,346 (3X/8 lanes), and the README's 22,000 comes from
  the latter. Say which count is meant.
- **lean4export version.** FORMAT §6 names lean4export "3.1.0". Pin it by commit or md5 as the nanoda pin is.
- **Line citation.** `R` is at Lemmas:376, not 377.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): C1–C3 applied ✓, ready for the user's publish word

- **The manifest.** MD5SUMS.txt is now **e42bd3db** and all 59 entries were re-verified. Against the pre-edit manifest
  4564cec8, only README.md (→ 6c7c73a8) and FORMAT.md (→ 2d95042a) changed. bb diffed both against the lead's pre-edit
  copies (README 4b699f7d, FORMAT 8bacb2cf).
- **C1 ✓.** The wall-time paragraph is now memory-weighted and labelled ESTIMATE:
  - the 20.7–48.5 GB range; about 82,000 GB-h per pass;
  - ≥ 1.2 months per pass and about 4.7 months for the four passes on 96 GB; about 1.7 months on 256 GB; about 450 GB for
    a one-month audit (bb: 447 GB, 4.66 and 1.75 months);
  - L-invariance, and both unmeasured quantities named.
  The scope sentence (91,894 blocks / 10,184 CPU-h above F) and the sanity check (5,165 / 33 on the real h ≤ 1000 range)
  are in. The central figure and its band are unchanged.
- **C2 ✓.** FORMAT §7 item 4 now requires the export byte size, plus nanoda re-run on a planted-E-digit copy that must exit
  non-zero, and says why.
- **C3 ✓.** README §2: "no range statement has yet been kernel-checked at any size", with the example's one-lemma gap and the
  h ≤ 1000 test-scale assembly. "A day's work" became "hours of work for someone with the build", which matches DESIGN §6.
- **The file-only nits** (FORMAT §1/§9 counts from m = 3, the native_decide axiom name, DESIGN §8 against cost_model, the
  lean4export pin, R at :376) were not applied. None is a claim error.
- **Also checked.** dhz1/X4/run_controls.sh is now 5e95ee98: the base md5 is taken from $X4/proj (the honest build), and
  `bash -n` passes.
- **Manifest 9c80fc06 (later on 2026-11-05).** Two files changed after e42bd3db: example/README.md → a95c79c0 (internal names
  removed at lines 84 and 124), and cost/cost_model.py (a comment at :47 only, "SIEVE_SCOPE slices" → "its recorded slices
  (not shipped)"). bb's re-run reproduces cost_model.out byte-for-byte. bb's first note to the lead named only the README;
  this corrects it. The PASS stands for 9c80fc06.
