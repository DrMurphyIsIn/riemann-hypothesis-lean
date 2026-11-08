# REVIEW_DHZ1_CLOSE: bb's close review and independent replay of DHZ-1 (EP5), KT-DHZ1 v2 item (6)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5 -q, re-taken at review time; all unchanged since the lead's request):

| file | md5 |
|---|---|
| DHZ1_SCOPE.md (KT-DHZ1 at §7) | c99850b4 |
| DHZ1_NOTES.md | ffeef867 |
| lean/FROZEN.md (36 modules) | be6054a1 |
| lean/F0_STATEMENTS.lean | ded2981d |
| lean/DHZ1_Main.lean | 99eca6bb |
| X4/REPLAY_X4.md | a995477d |
| X4/oleans_md5.txt | 0f722e2f |
| X4/run_x4.sh | 76618efe |
| X4/config.json | 452c1918 |
| X4/run_controls.sh | 1e9a15f5 |
| lean/X/CONTROLS.md | 0e4fa4e7 |

**What bb did.** Everything ran from copies in bb's scratch directory (dhz1rep/, dhz1x3/, dhz1num/).
- Lean ran only as plain `lean` v4.34.1 through `ARDA_LEAN_SLOTS=1 leanlock.sh`, with an explicit LEAN_PATH.
- The Mathlib d13f23b oleans were read-only from [local path] replay tools].
- No lake of any kind, no git, and `df -g /` was checked before each build (68 → 61 GB free).
- No team file other than this one was written.

## Verdict: PASS. KT-DHZ1 item (6) is complete and items (1)–(5) and (7) are met. The round is ready for the user's read-back (item (8)) and a KT number

There are no blocking findings. Four precision notes follow (F1–F4); none affects a theorem or a verdict.

## 1. bb's independent replay (KT (1), (6))

### 1.1 From-source rebuild

bb copied the 36 frozen sources and F0_STATEMENTS (each md5 equal to FROZEN.md) and compiled them in X/build_order.txt order
into an empty directory.
- **All 36 modules exit 0, in 205 s.** A module's olean is written only on success, and the directory started empty.
- **All 36 oleans are byte-identical** to lean/.lake/build_frozen (36/36), and all 37 match X4/oleans_md5.txt. The 37th line,
  for F0_STATEMENTS, carries an annotation in its file name.
- **The challenge olean** F0_STATEMENTS.olean is 24a28260 (identical), with exactly 22 `sorry` stubs.

### 1.2 Two-kernel Comparator from bb's copy

bb ran a copy of run_x4.sh; the only change is the log directory.
- **Pinned tools**, md5-checked by the script: comparator-nolake 2da1112f, lean4export b8b81a76, nanoda fe6d48cf (checkout HEAD
  37cb87b7), landrun shim e9a9f8e2.
- **Result: ACCEPT.** "nanoda kernel accepts the solution", "Lean default kernel accepts the solution", "Your solution is
  okay!", EXIT 0 (110 s, 6.2 GB RSS).

### 1.3 Standalone exports

From bb's tree:
- solution.ndjson: 448,875,286 B, 8,346,714 lines, md5 03b837b8;
- challenge.ndjson: 361,542,247 B, md5 b6e7777d.

Both are **byte-identical** to X4/exports, and neither is empty. Load-bearing names are present, e.g. `q_spec`,
`F_norm_le_on_ball` and `hurwitz_em_orderK_enclosure_ext`. A direct pinned-nanoda run on bb's export exits 0 (10.5 s).

### 1.4 bb's own must-reject controls

bb designed three new controls rather than reuse X4's. Each starts from bb's verified tree and plants the fault deeper than
X4's top-level controls; each was rebuilt downstream (Data → Zero → Barrier → Main).

| control | fault planted | olean changed? | Comparator |
|---|---|---|---|
| sorry_deep | `DHZ1Z.h0_spec` (in DHZ1Z_Data) proved by `sorry` | yes (ed2d1395) | REJECT: `Illegal axiom detected: 'sorryAx'` |
| skip_deep | `q := 1/10`, which makes `q_spec` FALSE (its left side is 0.18938). `q_spec` is proved from `DHZ1Z.bbCtlBogus : 2 = 3`, added with `debug.skipKernelTC` | yes (84dd7c5d) | REJECT: nanoda exit 101, and the Lean kernel rejects |
| tamper_def | the challenge's DEFINITION `z₀ := 168/179 + …`; the statements are untouched | yes | REJECT: `Const does not match between challenge and target 'DHZ1.z₀'` |

So the replay does the following:
- it re-checks the leaf certificate inequality deep in the tree;
- it gates sorry transitively;
- it compares definitions as well as statement types. X4's tamper changed a statement literal; bb's changed a definition body.

**bb's own error, recorded honestly.** bb's first skip_deep build did not take effect:
- The injected `run_cmd` followed a `/-- … -/` doc comment, which is a parse error, so no olean was written.
- The copied original olean stayed in place. bb's build line printed "exit 0" (see F1), and the Comparator ACCEPTED the
  unchanged tree.
- bb diagnosed this from the unchanged olean md5 (4ea09941 = original), moved the injection, and re-ran with rc captured and an
  olean-changed assertion. The result was REJECT, as above.

**The lesson:** a must-reject control must also assert that its olean changed.

## 2. Re-run of the X3 controls (2a)–(2i) and the audit controls (KT (2), (1a))

Copies of the generators, with the V/, data/ and arbecon/ mirrors, and of every control .lean file were compiled against
bb's verified oleans.

| control | honest generator (true rc) | forced emission | forced Lean build | matches CONTROLS.md |
|---|---|---|---|---|
| 2a ζ | REFUSED, rc 1 (q ≥ 1; maps-to fails) | byte-identical (adf86382) | fails at :26, :31 | ✓ |
| 2b ζL₂₀ | REFUSED, rc 1 (maps-to) | byte-identical (03f234b9) | fails at :31 | ✓ |
| 2c EPQ2 | REFUSED, rc 1 (Re c ≤ 0) | byte-identical (a5e15857) | fails at :22, :26, :31 | ✓ |
| 2d two zeros | positive file compiles; 5 theorems, standard axioms | n/a | Forced fails at :9 | ✓ |
| 2e F_ε | REFUSED, rc 1 (maps-to) | byte-identical (5a4a461a) | fails at :31 | ✓ |
| 2f χ₋₂₀(3) | gen_v1_2f: REFUSED, rc 1 (mpmath cross-check fails for L20, F) | n/a | :368 `(kernel) application type mismatch` | ✓ |
| 2g claim side | gen_z_2g: REFUSED, rc 1 | n/a | fails at :24, :35 | ✓ |
| 2h sorry / axiom / native_decide | n/a | n/a | 2h1 AUDIT FAIL [sorryAx]; 2h2 AUDIT FAIL [DHZ1V.remH6_sound]; 2h3 elaborator refuses (:353, chainOK noncomputable); 2h3b AUDIT FAIL [`…_native.native_decide.ax_1_1`] | ✓ |
| 2i pole guard | REFUSED, rc 1 (\|centre − 1\| = 0.01 ≤ R) | n/a | `pole_guard` compiles (standard axioms); Forced fails at :12 | ✓ |

The honest F run of gen_control.py is ACCEPTED, and every numeric literal it emits appears, in order, in DHZ1Z_Data.lean.

**The audit (1a), re-run by bb.**
- `#dhz1_audit` PASSES on all 7 targets. The closure sizes are identical to NOTES §6: 59,487 / 59,486 / 62,350 / 54,533 /
  60,067 / 58,034 / 56,480.
- `#dhz1_dupcheck`: each of the 22 names is declared in exactly one module.
- DHZ1X_AuditNeg: both commands FAIL, [sorryAx] and [hidden_axiom, propext].

**Code read of DHZ1X_AuditLib.**
- The walk covers type, value, constructors, recursor rules and `all`, to a fixed point.
- It requires exact equality with {propext, Classical.choice, Quot.sound}, and that exactness is what catches native_decide's
  auxiliary axiom (CONTROLS finding 1, confirmed by 2h3b).

**The guard (1b).** A copy of axiom_guard.py prints "GUARD PASS: 22 headers" on bb's own DHZ1_Main log. wrapped_ok is
rc 0; wrapped_sorry, wrapped_21 and wrapped_unclosed are rc 1.

## 3. Independent numerics (KT (3), (6)): own code, mpmath (60 digits) and Arb (python-flint, 256 bits)

bb wrote its own F, through Hurwitz ζ with its own character tables (χ₋₂₀ = +1 on {1, 3, 7, 9}, −1 on {11, 13, 17, 19}).
- **Sanity check:** F(3) = 2.0783968689 against a truncated Epstein sum over x² + 5y² of 2.0783968688 (truncation error about
  1e-4). This agrees with the CITED identification, as a check only.
- **ρ (mpmath):** 0.932969697485414104762827571862 + 15.668249531278472362394931520904i, with |ρ − z₀| = 8.813e-6.
- **ρ (Arb, Krawczyk on square boxes of half-width 1e-4 and 2e-5 about z₀):**
  - K(X) ⊂ int X and F′(X) ∌ 0, so there is exactly one simple zero in the box. The square box is valid because c·Q ⊂ int Q
    forces |c| < 1 (as in REVIEW_NIP1_T3).
  - The enclosure is Re 0.932970 ± 4.0e-7, Im 15.668250 ± 5.7e-7, inside the F0 box; |ρ − z₀| ≤ 8.92e-6 (certified).
- **V1 point balls (Arb):** |F(z₀) − c₀| ≤ 2.2237e-12 < η₀ = 1.3371e-9, and |F(z₁) − c₁| ≤ 2.2239e-12 < η₁ = 1.3372e-9.
  Both are **CONTAINED**, with about 600× slack.
- **D̃, c, q, h0 (exact rationals, bb's own arithmetic):**
  - Dt_mul holds exactly: D̃ = 3.81593255 − 0.36128330i. For comparison, mpmath gives F′(z₀) = 3.81597015 − 0.36109214i.
  - dc equals |Dre − cRe| + |Dim − cIm| exactly (4.9250e-5).
  - q_spec's left side is 0.189379 ≤ q = 0.1894. Its terms are dc/cRe 1.29e-5, (η₀ + η₁)/(h·cRe) 1.15e-5, K2·h/cRe 0.0718
    and K2·r/cRe 0.1176.
  - K2 = 2·Mb/(R − r)² = 4478000000/998001 exactly.
  - h0: (c0bound + η₀)/cRe = 9.274e-6 ≤ (1 − q)·r = 8.106e-5, slack **8.74×**.
  - The "3.11e-4" in the notes is (1 − q)·r·|c|. Lean uses cRe, and (1 − q)·r·cRe = 3.093e-4. The margin |F(z₀)| + η₀ =
    3.378e-5 is ✓.
- **V2 constants (bb's own recomputation of the majorants):**
  - Cb(5, 4, 16.8, 15.5) = 1.48152 ≤ 3/2.
  - Rb(5, 4, 16.8, 0.83) = 0.044928 ≤ 1/20, and 4^−9.83 = 1.2071e-6 ≤ 1.22e-6.
  - Bounds: ζ 2.488969 ≤ 2.4891; L₂₀ 3.928799 ≤ 3.9295; L₄ 2.759354 ≤ 2.7596; L₅ 4.566271 ≤ 4.5666.
  - Assembly: 22.3829 ≤ 22.39.
  - Ball facts: Re ≥ 0.8330 ≥ 0.83; Im ≥ 15.568 ≥ 15.5; |z| ≤ 15.80 ≤ 16.8; |z − 1| ≥ 15.568 ≥ 15.5.
- **The crude constants are valid upper bounds, with slack in the safe direction.**
  - The sampled true max of |F| on |z − z₀| = 1/10 is 0.4156, so Mb = 22.39 is 54× it.
  - The true |F″| is about 6.4, against K2 = 4487.
  - The true ‖1 − F′/c‖ near ρ is about 5e-5, against q = 0.1894.

## 4. Re-derivations (KT (6))

**The contraction lemma and its instance** (DHZ1Z_Contraction, DHZ1Z_Zero) ✓.
- g = z − F/c has ‖g′‖ = ‖1 − F′/c‖ ≤ q. Convexity gives q-Lipschitz, h0 gives maps-to, and Banach gives existence. Uniqueness
  comes from (1 − q)‖w − z‖ ≤ 0.
- The instance:
  - Cauchy on closedBall(z, R − r) ⊂ closedBall(z₀, R) gives ‖F″‖ ≤ 2Mb/(R − r)² = K2.
  - The mean-value step gives ‖F(z₁) − F(z₀) − F′(z₀)(ih)‖ ≤ K2·h², hence ‖F′(z₀) − D̃‖ ≤ (η₀ + η₁)/h + K2·h.
  - The Lipschitz bound of F′ gives ‖F′(z) − F′(z₀)‖ ≤ K2·r.
  - ‖c‖ ≥ cRe.
  - Together these give exactly q_spec's left side, and h0 follows from ‖c₀‖ ≤ |Re| + |Im| ✓.
- The disc lies in the box: 167/179 ± 1e-4 ⊂ (0.9328, 0.9331) and 15.66825104 ± 1e-4 ⊂ (15.668, 15.669) ✓.

**The Hurwitz EM remainder** (DHZ1G_HurwitzEM) ✓. With f(x) = (x + a)^(−s):
- ∫_N^∞ f = (N + a)^(1−s)/(s − 1).
- The boundary term is f(N)/2.
- −B_2k/(2k)!·f^(2k−1)(N) = +B_2k (s)_(2k−1) (N + a)^(−s−2k+1)/(2k)!, matching hFiniteM's i + 2 = 2k terms. The odd
  B_(i+2) vanish, and B₁ is the 1/2.
- The remainder is ≤ |B_2K|/(2K)!·‖(s)_2K‖·∫_N^∞ (x + a)^(−σ−2K) dx = …(N + a)^(−(σ+2K−1))/(σ + 2K − 1), using |B̃_2K| ≤
  |B_2K|. This is exactly H6.
- The tie is through `hasSum_hurwitzZeta_of_one_lt_re` and the identity theorem on the punctured half-plane Re s > 1 − 2K.
- The ZMod form uses a = j.val/q ∈ (0, 1) ✓.

**The crude bound M** (DHZ1V2_Ball / _Num) ✓.
- The class bound: q^(−σ)(n + j/q)^(−σ) = (qn + j)^(−σ) ≤ (qn + j)^(−σlo).
- The correction is (qN + j)^(−σlo)·Cb, with |(N + a)/(z − 1)| ≤ (N + 1)/d1 and (N + a)^(−i−1) ≤ N^(−i−1).
- The remainder is ≤ Rb, monotone in σ ≥ σlo, N ≥ 1, with q^(−σ) ≤ 1 dropped.
- The sum over coprime residues uses |χ| ≤ 1, and |F| ≤ |ζ||L₂₀| + |L₄||L₅| ✓.

## 5. Barrier wording (KT (5), (6))

**The verbatim claim is checked mechanically.** NOTES §5's "What it refutes … does not refute … DH (DHZ-1b) would narrow"
block (1,539 characters) is **byte-identical** to SCOPE §5 (c99850b4). The "Honest framing" paragraph is word-identical to
the scope's bullets.

**bb's N2 is honoured.** "Relative to the class's axioms, EP5 fails at, and only at, the Euler product." Finite order is
marked as not a class axiom (CITED for F).

The "refutes" list is logically right:
- an argument using only class premises would apply to F/2, against `barrier`;
- the stronger zero-free claims are refuted through F_offline_zero and zetaLikeNoEP_F, both proved;
- "that would exclude F/2's ρ" correctly limits the claim (a zero-free region above Re 0.94 is not refuted).

## 6. Findings (none blocking)

- **F1 (process): `$?` after a command substitution.**
  - In X4/run_controls.sh, `echo "build $(basename "$P")/$M exit $?"` always prints 0: the `$(basename …)` runs first and
    resets `$?`. The "exit=0" after "REFUSED" in X/controls/X3_honest_transcript.txt is likewise not the generator's code. bb
    re-ran every honest generator, and each refusal exits 1.
  - **No verdict is affected.** The X4 control oleans differ from proj (ctl_skip 193ae4c1, ctl_sorry 096b73cb, ctl_tamper F0
    e9e67f6e, each ≠ base), and each Comparator rejection names the intended fault.
  - The pattern is fail-safe only while the control module exists in the copied base. A failed build of a new module would
    give "REFUSED: no prebuilt olean", a reject for the wrong reason.
  - **Fix for future runs:** capture `rc=$?` first, and assert that the control olean's md5 ≠ the base's before running the
    Comparator. bb's own first control hit exactly this (§1.4).
- **F2 (barrier wording; the user's call, as a dated scope note).**
  - In "does not refute" (b), "By CORE's degree-1 theorem (Kaczorowski–Perelli, CITED-SECOND), the class then shrinks to {ζ}"
    needs one clause. K–P's degree-1 classification is for S#, which includes finite order (S2's growth clause), and
    ZetaLikeNoEP omits finite order (item (c)).
  - Suggested wording: "…by CORE's degree-1 theorem (Kaczorowski–Perelli, stated for S#, i.e. with finite order;
    CITED-SECOND), the class **with finite order added** shrinks to {ζ}…".
  - The conclusion of (b) is unchanged (EP5 has degree 2). Since the lists are verbatim from the approved scope, the amendment
    belongs in a dated scope note, not a silent edit.
- **F3 (KT (7), nit).**
  - All three framing sentences are carried by DHZ1_Main, F0_STATEMENTS and the NOTES. DHZ1Defs carries sentences 1 and 3.
    The 16 track modules (A/B/G/V/V2/Z/X) carry sentence 1 (conjecture1_proved = False; 9 of them also say "not ζ" or "not
    progress on RH") only.
  - NOTES §1's "which every artefact carries" should read "every top-level artefact", or accept as is.
- **F4 (citations, before any public text).**
  - Potter–Titchmarsh 1935 and Davenport–Heilbronn 1936 are FROM MEMORY in the scope. bb's recollection, also from memory, is
    that DH 1936 gives infinitely many zeros of class-number > 1 Epstein functions in σ > 1. That is consistent with sentence 2
    ("zeros off the critical line").
  - The strip zero at 0.933 is this round's numerics.
  - Check both sources before any public use. Nothing is public now.
- **Disclosed deviation (KT (1) U3), for the read-back.** macOS has no landrun/bwrap. The X4 runs and bb's replay were NOT
  sandboxed (pass-through shim, as for the Q78 CT re-runs). This is defence-in-depth only: the code is the team's own, and
  both kernels re-check the exported terms. The user should accept it at the read-back, or ask for a Linux `--cap-drop ALL`
  run.
- **Nit (file only).** `#dhz1_audit` walks 7 of the 22 targets. The other 15 are covered by the Comparator's axiom gate over
  the exported closure of all 22 and by the guard. Auditing all 22 would cost about a minute.

## 7. KT-DHZ1 v2 status (EP5 only; DH and 2j deferred by the user)

| item | status |
|---|---|
| (0) statements | PASS earlier (REVIEW_DHZ1_F0 9838c5d5). The Comparator confirms all 22 match, and bb's tamper_def shows definitions are compared too |
| (1) Comparator, both kernels; (1a) walk; (1b) guard | ✓ (bb's own replay, §1–2); sandbox deviation disclosed |
| (2) controls 2a–2i | ✓ (bb re-ran all from copies) + bb's three deep controls |
| (3) non-vacuity | ✓ zetaLikeNoEP_zeta proved; the Arb cross-check is now recorded (§3) |
| (4) numerics about the real objects | ✓ F_z0_ball etc. are about `DHZ1.F` (Mathlib); 2f shows the tie to Mathlib's χ; the EM remainder is proved (G) |
| (5) barrier | ✓ (§5; F2 is a wording precision) |
| (6) bb's independent work | ✓ this review |
| (7) framing | ✓ (F3 nit) |
| (8) governance | the user's read-back and the KT number; nothing pushed or public |

No RH-facing claim. AI review by bb, NOT an operator read-back.
