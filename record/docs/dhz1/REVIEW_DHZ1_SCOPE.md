# REVIEW_DHZ1_SCOPE: bb's review of the DHZ-1 scope (v1, 2026-10-23) and KT-DHZ1 v1

2026-11-02. **AI review by bb, NOT an operator read-back.** I read the scope to EOF (918 lines). I hand-checked the class
statement, the target statements and the boxes. I checked the pins against what has changed since 10-23: memory notes, the dhz1
scope worktree, and the standalone Telperion repo (read-only). No Lean or lake was run, and no team file other than this one was
written.

**Object.** dhz1/DHZ1_SCOPE.md **486d551a434d3bc0fef5d2396285185e** (v1; v0 is b3474a9f).

## Verdict
- **(a) The statements are SOUND.** ζ is admitted and there is no vacuity. One witness subtlety goes to the F0 review.
- **(b) The estimate is plausible, but its range is optimistic.** R2 (the Gauss sums) could double. Keep K-1 at 10 days.
- **(c) KT-DHZ1 v1 is FIT to put to the user, after four updates (U1–U4 below).** Three come from pin and governance changes
  since 10-23, and one from a stale status line.
- **(d) The pins have changed.** See U1–U3.

## (a) Statements

**ZetaLikeNoEP admits ζ.** Hand-checked field by field.
- **coeff: watch the witness at n = 0.** `Nat.divisors 0 = ∅`, so `∀ n, b n ≤ 2 * n.divisors.card` forces **b 0 = 0**. The
  witness for ζ must be b = (0 at 0, 1 elsewhere), not `fun _ => 1`. LSeries ignores n = 0, so G = ζ on Re s > 1 still holds.
  The same applies to F/2 (b = a/2, with a(0) = 0). This goes to the F0 review.
- **holo and pole ✓.** For ζ: c = 1 (`riemannZeta_residue_one`). For F/2: c = L(1, χ₋₂₀)/2 ≠ 0.
- **fe ✓.**
  - **ζ (e = 0, Q = 1).** Γℝ(s)ζ(s) = completedRiemannZeta(s) for s ∉ ℤ; the guard avoids both Mathlib's junk Γℝ zeros at the
    poles and s = 0, 1. Then `completedRiemannZeta_one_sub` gives it ✓.
  - **F/2 (e = 1, Q = √20).** Both products carry Γℝ(s)Γℝ(s + 1): χ₋₂₀ and χ₋₄ are odd, χ₅ is even, and ζ is even. The
    conductors multiply to 20 either way. The root numbers are all 1 (by hand: 2i/(i·2), √5/√5 and 2i√5/(i√20)) ✓.
- **barrier ✓.** It is `¬ ∀ G, ZetaLikeNoEP G → …` with witness F/2, and Re ρ ∈ (0.9328, 0.9331) ⊂ (0, 1) ✓. Non-vacuity holds by
  `zetaLikeNoEP_zeta` ✓. F_no_euler_product: coefficient uniqueness plus b(2)b(3) = 0 ≠ 2 = b(6) ✓.
- **The target statements ✓.**
  - The F_offline_zero box contains ρ = 0.93297 + 15.66825i. The certificate box [0.93286, 0.93306] × [15.66815, 15.66835] lies
    strictly inside it ✓.
  - The DH box contains 0.89775 + 2442.53029i, and the certificate box lies inside it ✓.
  - Φ = ![0, 1, κ, −κ, −1] on ZMod 5 (= Fin 5) matches c = [1, κ, −κ, −1, 0] for n ≡ 1, 2, 3, 4, 0. ΣΦ = 0 gives entireness ✓.
  - κ is the standard Davenport–Heilbronn constant ✓.
- **Track A's coefficient proof** handles the non-multiplicative sum a = k + g correctly. Local |g| ≤ k and g ≡ k (mod 2) at
  prime powers lift through the multiplicativity of k and g separately ✓.

## (b) Estimate and route

The route is the right one: contraction plus the Hurwitz EM through `ZMod.LFunction`, which makes every base an integer. The
reasons:
- It avoids Rouché and winding, so the arb_dh pitfall cannot recur.
- It gives uniqueness.
- The Chowla-Selberg cost analysis (1/Γ ≈ 8.6e9) is convincing.

The about 14.5 agent-days, range 12–17.5, is plausible, given the existing 9,022-line EM island, but optimistic at its low end:
- **R1 (Hurwitz EM continuation).** The analytic-parameter tail integral for (x + a)^{−s}, followed by the identity theorem, was
  the hard part for ζ. 3–5 days is fair, and K-1 at 10 days is the right cap.
- **R2 (root numbers).** g(χ₋₂₀) for χ₋₂₀ = changeLevel χ₋₄ · changeLevel χ₅ needs either a CRT multiplicativity of Gauss sums
  (I am not sure Mathlib has it) or a direct ZMod 20 evaluation with exact 20th roots of unity. That could take 2× the 1.5–2.5
  days. The FE-CITED fallback is correctly a user decision, not a kill.
- **Kernel time** for EP5 is negligible (about 180 terms). For DH target 2 it is genuinely unmeasured (about 8,000 terms per
  point, q = 88): P0-c and K-5 are right.

## (c)/(d) KT-DHZ1 v1: fit after four updates (pins and governance changed since 10-23)

**U1: the toolchain floor (since 10-27).** Lean kernel soundness fixes landed in v4.33.1. v4.32.0 is almost certainly affected
(reference_lean_kernel_soundness_v4331). Telperion's standalone floor is v4.34.1.
- §3.3's "Equivalent alternative: build inside Arda's island at v4.32.0" is **no longer equivalent**. Drop it.
- Pin **v4.34.1 / d13f23b only** (the scope's main recommendation ✓).
- Record that P0-b's port is the vendored EM island's first check by a *fixed* Lean kernel. It was proved in Arda CI at v4.32.0;
  h11000 got a nanoda second kernel on 10-28.

**U2: never run lake on the shared packagesDir (since 10-24).** §3.3 says "share [local path] replay tools]'s package directory, as HCN does".
Since the 10-24 incident (feedback_never_lake_on_shared_packagesdir), **no lake command of any kind** may run in a project whose
packagesDir is [local path] replay tools]/.lake/packages. Build with plain `lean` and an explicit LEAN_PATH (boclean.sh). Add this to KT (8)
beside "never `lake update`".

**U3: pin the second kernel and the Comparator.** KT (1) says "Comparator … with nanoda on" but pins neither.
- Name the Comparator: [local path] tools], leanprover/comparator at tag v4.34.0 with lean-toolchain bumped to v4.34.1 (no v4.34.1 tag
  exists).
- Pin **nanoda at 37cb87b7**, the Telperion NANODA_REV. Not HEAD, since there were upstream nanoda soundness fixes on 10-21..24.
- Require the sandboxed shim with `--cap-drop ALL` (reference_bwrap_root_cap_drop).

**U4: status and vendoring source.**
- The "Round status: PLANS ONLY until 2026-10-28 16:00 ET" line is stale. Restate it: the user selected DHZ-1 on 11-02, and a
  build needs the user's approval of KT-DHZ1.
- The 18 EM files live in Arda (telperion/examples/zeta_reflection/lean). They are not in the standalone Telperion repo
  (checked: absent at f90d983). So keep the vendoring pinned to Arda af4fde89 with md5s, or re-verify a later Arda main
  explicitly. This worktree's origin/main is still af4fde89 (last fetched 10-22).
- Optionally adopt Telperion's VENDORED.json convention for the 18-file copy.

**Otherwise the KT is well built:**
- F0 statement review first;
- closure-walk axiom audit (1a) and a wrap-safe guard (1b);
- controls (2a)–(2j), including the two-zeros-in-one-disc control and bb's near-edge configuration;
- non-vacuity tied to the same F (3);
- numerics as theorems about Mathlib's objects (4);
- the scoped barrier with its "does not refute" list (5);
- bb's independent replay (6), framing (7), governance (8);
- kill conditions K-1 to K-5.

The PROBED pre-instruction disclosure is honest and correctly non-load-bearing (it is re-run as P0-a and P0-b).

No RH-facing claim: DHZ-1 is a kernel-checked classical fact about a non-ζ function. conjecture1_proved = False. AI review by
bb, NOT an operator read-back.
