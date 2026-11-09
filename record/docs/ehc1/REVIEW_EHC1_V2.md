# REVIEW_EHC1_V2: EHC-1 version 2 (BoundaryV2.lean, KT_EHC1_v2 rev 4, the audit tool, the routes, the numerics)

*AI review by bb, NOT an operator read-back.* Requested by the lead (Riemann researcher) on 2026-10-23; written at about
23:55 EDT. The lanes ran as bb workflow [workflow run]: statements, numerics, the lower-bound route with the K1/K8
controls, the CNF/PV routes, and KT rev 4 with the audit tool. An adversarial verifier then re-checked each lane's
medium-or-worse findings. bb confirmed the T1 mechanism in the Lean v4.34.1 toolchain source itself, at
Environment.lean:2330-2347. No lake or lean was run. Lane scripts and outputs are in bb's scratch directory, under
ehc1v2/{statements, numcal, lower, cnfpv, kt-audit}.

**Inputs.** bb computed each md5 with `md5 -q`; all match the lead's.

| file | md5 |
|---|---|
| BoundaryV2.lean | `9ceeb7b5def361180d46664ba47aa6b6` |
| BoundaryV2_compile.log | `617c5806` |
| statements_v1_to_v2.diff | `e4623af9` |
| statements_v2_rev1_to_rev2.diff | `d8b553b4` |
| KT_EHC1_v2.md (rev 4) | `2dd0f9be482b1c219a7cdd44ad4b13a9` |
| margin_table.out | `dc39063f` |
| calib_v2.out | `13a8003a` |
| SCOPE.md | `62306a4f` |
| LEAN_FACTS.md | `3eaa748d` |
| merge_cnf_pv_md5s.txt | `802d48da` |

The 15 merged CNF/PV modules match that list, and the 8 vendored CN-1 modules in their cone match v1.2.0.

## Verdict

1. **Statements v2: PASS.** BoundaryV2.lean `9ceeb7b5` is fit to freeze as the challenge, with lows only (S1 to S8,
   wording).
2. **Routes and margins: PASS.**
   - bb re-derived each route at paper level: the lower bound, the CNF, (L1), (U′), PV and primitivity. bb also
     recomputed exactly every Lean instance hypothesis of the 14 (T) instances and of the 18 Part A intervals of (L′).
   - No step fails.
   - The rows with margins below 3× the bracket loss are Lean-proved facts in dOf form. Not rounding them outward is
     acceptable.
3. **KT_EHC1_v2 rev 4: NOT READY.** It has eight medium findings, V1 to V8. In short:
   - the KT states the T1 mechanism backwards;
   - the audit specs cannot express several rev 4 rules;
   - the audit code that actually runs is not pinned;
   - two hostile-solution evasions are not gated;
   - three K1 controls are defeated by integrality, and one sits at a non-discriminant;
   - most of K8 is not built;
   - SCOPE does not describe the v2 routes.

   A rev 5 should come back to bb as a delta. Approving it, and starting the counted runs, are the lead's and the user's
   decisions.

## 1. Statements (28 theorems): PASS

**Mechanics.**
- The compile log shows exactly 28 `declaration uses sorry` warnings, at the 28 `theorem` lines (71 … 281), and nothing
  else.
- Both diffs reproduce byte for byte.
- S1 to S5 and P1 to P6 are copied verbatim from the cnf-o and pv-o drafts.
- After normalisation, the binders of all 24 field theorems are identical to CN-1's.

**Fidelity.** Each of the 28 statements says what its docstring says. In particular:
- **(L′)** is ((1/3)√d)/log d ≤ h for d ≥ 2981. **(P′)** is d^{7/16}/17 ≤ h for d ≥ 1000, with rpow on a base > 0.
- **(B′)** uses A = 6h = 2h/c1. **(B*)** is the min of the power branch and the (B′) branch.
- **The (T) theorems** carry no d hypothesis, so they cover m = 1 and 3.
- **The vocabulary is what the docstring says:**
  - `Units.torsionOrder` is ℕ at this pin and equals w; S2 holds at d = 3 (w = 6) and d = 4 (w = 4).
  - `dedekindZeta` is the LSeries of ideal counts, used only on Re s > 1.
  - `IsPrimitive` means conductor = level.
  - `LFunction` at level q is the Hurwitz combination, equal on Re s > 1 to Σ χ(n) n^{-s} with χ(n) = 0 for
    gcd(n, q) > 1.
- **The PV interval sum** covers every block of N consecutive integers, including N = 0, and q > 1 is needed.
- **No junk values.** Every log argument is positive, every divisor is nonzero, and every rpow base is positive.
- **Non-vacuous.** For example, m = 2983 (d = 2983, h = 20) and m = 1003 (d = 1003, h = 4).
- **Compared with v1, every bound is stronger and nothing is dropped:** (L′) uses 1/3 in place of 9/50; (U′) holds for
  d ≥ 5 with (1/π)√d(log d + 7/6) in place of (6/5)√d log d; and the half-log and PV forms are new.

**The CNF characterisation (your question 2): acceptable.**
- **χ is fixed.** On Re s > 1, Mathlib's LFunction_eq_LSeries and the tsum form of ζ reduce hχ to a_K = 1 ⋆ χ. Möbius
  inversion then fixes χ(n) for every n, and the restriction to Re s > 1 suffices (LSeries.eq_of_LSeries_eventually_eq).
- **The level is fixed and χ ≠ 1.** At |disc K|, which is the conductor of χ_{-d}, a level with an extra unramified prime
  admits no solution. χ = 1 is impossible (ne_one_of_factorisation, Residue.lean:40), so L(1, χ) is not the junk value at
  the pole.
- **Existence and primitivity.** Existence is its own compared statement (S4). P6 delivers IsPrimitive, which is exactly
  the PV hypothesis at q = |disc K| ≥ 7.
- **Optional.** Uniqueness is proved only on the solution side (eq_of_LFunction_eq), while the docstrings assert it. bb
  recommends, without requiring it, making S4 `∃!`. It costs about 5 lines and makes the docstring claim a compared fact.
  It is a statement change, so it would come back to bb.

**Lows**, wording only:
- **S1.** The docstring's log-argument list is incomplete. P1 applies log at q ≥ 2, and P4/P5 apply it at log d ≥ log 5.
  No junk value results.
- **S2.** The docstrings claim χ is unique and is χ_{-d}, which no compared statement carries. See the optional `∃!`
  above.
- **S3.** KT item 0 contradicts itself on uniqueness ("not proved in Lean", and also "P6's solution proves it").
- **S4.** The trust-base list omits Complex.re, the trivial character `1`, the cast ℕ → K, and natural powers and field
  operations.
- **S5.** The docstring names a superseded ClassNumberFormula.lean that is not in the tree, and it omits the superseded
  PV draft.
- **S6.** v1 Boundary.lean and v2 declare the same names with different types, in the same namespace and lean_lib. "Never
  imported together" is a promise, not a check. Move v1 out (to archive/, under another namespace) before publication.
- **S7.** The PV credit obligation (Stoll's Gauss sums; Loeffler's DFT and primitive Gauss-sum formula) is in KT
  v2:156-158 but not in the docstring. Decide whether it is required.
- **S8.** The compile artifact records neither the command nor the exit code. Save both at the freeze run.

## 2. Numerics: every statement holds wherever it can be tested

bb rebuilt its own reduced-form class-number table and extended it to D ≤ 9·10⁶ (2,735,649 fields). On 4,018 samples it
agrees with PARI's qfbclassno and quadclassunit. The table to 3·10⁶ is byte-identical to the v1 one.

| statement | worst case over the table | violations |
|---|---|---|
| (L′) | 3h log D/√D ≥ 2.3703 (D = 5923) | 0 |
| (P′) | 17h/D^{7/16} ≥ 2.5237 (D = 111,763) | 0 |
| (U′) | ≤ 0.4901 of its bound (D = 311) | 0 |
| half-log | ≤ 0.5582 of its bound (D = 18,191) | 0 |
| loglog | ≤ 0.5400 of its bound (D = 18,191) | 0 |
| (B′), (B*) | — | 0 |

**The (T) thresholds.**
- For N ≤ 100 they are fully checked. The largest d with h ≤ N is:

  | N | 1 | 2 | 3 | 4 | 5 | 10 | 20 | 100 |
  |---|---|---|---|---|---|---|---|---|
  | largest d | 163 | 427 | 907 | 1555 | 2683 | 13,843 | 58,507 | 2,383,747 |
  | X_N / largest d | 4.05 | 5.18 | 5.23 | 5.34 | 4.85 | 3.94 | 4.12 | 3.62 |

- N = 1000, 2000 and 5000, and the three point values, lie beyond any table here. In PARI samples just above each
  threshold and point, including adversarial D with χ(p) = -1 for every p ≤ 47, the smallest h is ≥ 2.55× the bound. The
  implied X(N) is strictly increasing over all 13 (T) values.

**Characters.**
- PV holds for all 16,670 primitive characters of level 3 ≤ q ≤ 300, complex ones included. The worst ratio is 0.460
  (q = 5).
- ‖L(1, χ)‖ ≤ log q + 7/6 holds for all 12,026 non-principal characters of level 7 ≤ q ≤ 200, primitive or not. The worst
  ratio is 0.484 (q = 119).
- The half-log and loglog forms hold for every primitive character, with worst ratios 0.506 and 0.484.
- The CNF L(1, χ_{-D}) = 2πh/(w√D) holds to 10⁻⁴⁰ at D = 3, 4, 7, 8, 11, 15, 20, 23, 3071 and 5923.

**The margin rows (your question 3).** These rows are N = 20, 2000, 5000, the 2⁴⁰ point and Part A's A12.
- bb parsed all 14 Thresholds instances and checked every norm_num hypothesis of lt_classNumber_of_bounds in exact
  Fractions. All hold, and they reproduce margin_table.out to 4 digits. For example, N = 5000 has 3.162·10⁻⁴ against a
  loss of 1.977·10⁻⁴, and the 2⁴⁰ point has 3.819·10⁻⁴ against 4.501·10⁻⁴.
- A12's 4.8·10⁻⁵ is the greedy plan's exact rational slack, not a bracket loss.
- Each row is a Lean-proved fact in dOf form, not a COMPUTED one, so keeping the sharper constants is fine. The only risk
  is a fragile build, and the build has already gone through.

**Lows:**
- **N1.** The (P′) rows of margin_table.out still say PENDING and measure a different chain from the one PowerBound.lean
  proves. Regenerate them from the five head slacks and the tail. LEAN_FACTS:301 quotes the tail margin as 0.314, but the
  value Lean checks is 0.307.
- **N2.** Keep the qualifier "in dOf form" on every PROVED label until the |discr K| bridge is built and Comparator has
  run.

## 3. The routes: PASS at paper level

**The lower bound** (Floor, BesselHalf, RemainderHalf, FloorSum, SevenEighths, Thresholds, LprimeA, LprimeB,
PowerBound, Version2):
- **Floor per class.** The per-class Bernoulli floor min_u (Z u^p − K u) was re-derived: u* = (δK/(σZ))^{δ/(1−2δ)}.
- **The new remainder, R2,** is an exact K_{1/2} kernel bound, `integral_rpow_kernF_le` and `norm_tsum_T_le_half`. It
  uses K_ν ≤ K_{1/2} for 0 < ν ≤ 1/2, via the symmetry t ↦ (B/A)/t, giving κ(2c). The derivation is correct and the
  result is NEW. HCN enters only through summable_norm_T.
- **The principal class** uses a = 1 (exists_classReps). Every other class is charged the floor.
- **OAI's theorem** is used only at real σ: through CN-1's positivity lemma for σ > 7/8, and as a limit for σ = 7/8.
- **The brackets** hold against true values: ζ(3/4), ζ(7/4), Γ(3/8)/Γ(7/8), π^{7/8}, Γ(7/8) by Bohr–Mollerup, and
  e^{−3π/4}.
- **(L′) Part A** uses σ = 7/8 on 18 contiguous intervals covering [8, 16]. Fixing σ there loses nothing: a scan shows
  7/8 is optimal up to L = 18.
- **(L′) Part B** uses σ = 1 − 2/L for L ≥ 16. Every step was re-derived, and the Lean constant is ≥ 0.36385 > 1/3.
- **(P′)** has a head made of integer thresholds, maximal and exact at 3166, 7998, 15438, 25709 and 39001, plus a tail.
  The tail margin Lean checks is 0.307.
- **Class by class on real fields.** At d = 1003, 2203, 2983, 3071, 4740 and 5923, every per-class inequality the proof
  uses holds. The class sums reproduce ζ(σ)L(σ, χ) to 10⁻²⁹. The route's H stays below the true h; for example, at
  d = 2203, H = 2.00018 against h = 5.

**CNF, (L1), (U′), PV and primitivity:**
- **The CNF.** It comes from Mathlib's residue formula. The invariants r₁ = 0, r₂ = 1 and regulator 1 are PROVED in
  Invariants.lean, not cited. (s−1)ζ(s) → 1, and L is continuous at 1 because χ ≠ 1. S2 and S3 work directly from hχ; S4
  and S5 use CN-1's kroneckerChar and factorisation.
- **(L1)** splits the series at N = q, with head ≤ H_{q−1} and an Abel-summation tail. Interval sums are ≤ q/2. It is
  valid for imprimitive χ of level q.
- **(U′)** uses seven_le_disc: d ≥ 5 forces d ≥ 7.
- **P1** goes through τ·conj(τ) = q from Mathlib's DFT and the primitive Fourier formula, with geometric sums ≤
  1/sin(πv/q). This gives √q(log q + 1/3).
- **P2 and P3** use the split B = √q(log q + 1/3) > 6.
- **P4 and P5** combine the CNF with `kroneckerChar_isPrimitive` directly; P6 is not in their closures.
- **The P6 criterion is sound.** Kronecker.lean exhibits, for each p | d, an explicit a with χ(a) = −1.
- **Hygiene.** There is no decide, native_decide or sorry in these sources. Their import cone is Mathlib plus 8 vendored
  CN-1 modules: no OAI, PNT+, RK or HCN.

**Lows:**
- **R1.** "The optimal δ is 2/L" (SCOPE:165) holds only asymptotically. For the floor route σ = 7/8 is best up to L ≥ 18.
- **R2.** KT 2(d)'s (P′) row ("worst point d = 1000") describes the real-valued chain, not the integer head that is
  actually proved.

## 4. KT_EHC1_v2 rev 4: NOT READY

### V1 (medium). The T1 mechanism is stated backwards (your question 1). The full profile does close T1, under conditions.

Verified by bb in the toolchain source.

- **What Lean does.** At v4.34.1, `finalizeImport` handles two same-name, same-type theorems (Environment.lean:2340-2344)
  as follows:
  - when the new copy subsumes the previous one, `privateConstantMap.insert cname cinfo` **replaces the entry with the
    LATER import**;
  - while `const2ModIdx.insertIfNew` **keeps the FIRST module**.
- **The consequence.** env.find?, the kernel environment, the closure walk and lean4export all hold the **last** copy.
  getModuleIdxFor? (#origin) and collectAxioms (#print axioms) report the **first**. Different types are refused with
  "environment already contains".
- **So CPV6DiagRev is the dangerous case.** Your "first import wins" (KT:26, :683, :712, :736, :761; KT_PV:193;
  PV_FACTS:246) describes what the diagnostics show, not what the environment holds. CPV6DiagRev, which the KT reads as
  the clean case (solution imported first), actually holds the challenge's sorry terms in the environment, while both
  diagnostics print the solution module and the standard three axioms. The h3_three_dup control shows exactly this: the
  per-target axioms are clean, and the closure axioms contain sorryAx.

**Does origin check + dup scan close T1?** Yes, if all the pieces run together:
- **The dup scan** (closure_audit.py at 2d26f03f8, template :535-554) reads `env.header.moduleData`, that is, every
  module's own constNames and constants, not env.constants. It covers the whole environment and compares type and value
  through `valueOf?`, which returns theorem values. The C7 toy shows it catches a same-type re-declaration that the old
  checks pass.
- **The closure walk** goes over env values. Its axioms are compared in Lean, as Names, against collectAxioms
  (`axioms_consistent`).
- **Case by case:**
  - **Challenge and solution imported together, challenge first:** origin and collectAxioms flag it, and the walk sees the
    solution, so axioms_consistent fails.
  - **The same, solution first:** origin and collectAxioms look clean, but the walk sees sorryAx.
  - In both orders, the dup scan and the forbidden-import rule catch it.
  - **A helper declared twice:** the dup scan catches it in either order. A skipKernelTC copy with no sorry is caught by
    the dup scan in the audit, and by the kernel replay in Comparator when that copy is exported.
  - **A root shadowed by a vendored or Mathlib copy:** the dup scan catches it.
  - **Export soundness:** lean4export exports the environment's single copy of each name, and both kernels re-check every
    exported declaration. So the soundness of the exported closure does not depend on duplicates.
- **The conditions:**
  - the pinned `valueOf?` template (V3);
  - `check_duplicate_declarations = true`;
  - the audit environment ⊇ the Comparator environment;
  - no in-process forgery (V4).

**Fix:**
- Correct the wording everywhere: same-type theorems import silently, the environment keeps the LAST copy, and
  getModuleIdxFor? and collectAxioms report the FIRST.
- Register **both** orderings as closure-audit positive controls, each expected to FAIL with registered messages:
  - solution first: sorryAx in the closure;
  - challenge first: axioms_consistent = false;
  - in both: duplicate_decl for the roots, and forbidden_import BoundariesOfClassChallenges.*.
- Say that the origin check alone misses the solution-first case.

### V2 (medium). The audit profile cannot express several rev 4 rules, and the CNF/PV roots have no proper specs

- **Subset and prefix checks only.** The profile cannot express:
  - 3(a): "the module set must equal this list";
  - 3(b): "Converse contributes only …";
  - 3(h)(b): "per-declaration module sets … exactly these";
  - 3(d): "must EQUAL this reviewed allowlist" of four HCN constants. This is a constant-level equality, but
    `type_scan_allowed_module_prefixes` works by module.
  - item 4: "exactly one edge over the closure of EACH theorem". The tool takes the union of a spec's targets. That is
    still sound for "no other edge", so this part is wording.
- **The (U′) spec has the wrong allowlist.** The only KT-profile spec for a CNF/PV root, S5 (ehc1_KT_U_classNumber_le_sharp),
  carries the lower-bound allowlist: OAI, PNT+, RK, HCN.CS.*, HCN.Statements.*, CN1.ChowlaSelberg.* and all of
  BoundariesOfClass. 3(h)(a)'s CNF allowlist is what it needs. Under the current spec, item 4's "no HCN constant" and the
  "no class sums" rule are not enforced for (U′). The C-CNF3 decoy, registered as "FAIL at 3(a)", would pass 3(a).
- **Missing specs.** S1 to S4 and P1 to P6 have no spec.
- **The dry-run specs are stale.** The spec still requires HCN.CSAux.norm_tsum_T_le, so it FAILs on exactly the four
  reviewed constants.
- **Frozen too late.** The specs are "frozen with the REPORT", that is, after the counted run, which defeats
  pre-registration.

**Fix:**
- Write one spec per CNF/PV root, or per group whose module sets coincide, carrying 3(h)(a)'s exact allowlist plus
  absent-lists for HCN, CN1.ChowlaSelberg, CN1.Numerics, CN1.Finite, CN1.Assembly, CN1.Epstein.{Lattice, Epstein,
  Bridge}, CN1.Main and BoundariesOfClass.{Assembly, CS, Analytic, Numerics}.
- Never run them together with lower-bound roots.
- Add the equality, "only" and per-declaration rules as a pinned postcheck, or as tool features.
- Use required_per_target for every lower-bound target.
- md5-pin every spec and postcheck in the KT **before** the counted run, under STOP (iv).

### V3 (medium). The audit code that actually runs is not pinned, and one cited dry run used a pre-fix template

- **Not pinned.** run_audit.py imports telperion through an editable install of the live worktree [Arda checkout],
  which loads about 290 modules from it. That worktree's HEAD moved during this review: cc7e5d178, then b4384c8ea,
  8c6c2332f and e4dbb2fda, four commits past 2d26f03f8.
  - closure_audit.py (`c9faff34`) and comparator.py (`5b6904d7`) equal the pin today, but only because nobody has
    touched them since.
  - boclean.sh (`fd72b670`), which chooses LEAN_PATH and the Lean binary, is not pinned.
  - Neither is the interpreter.
- **The ktU dry run is not valid evidence.** TELPERION_MAP §1.1b presents the (U′) run (json `203bdb10`) as the
  2d26f03f8 profile. Its rendered script uses `c.value?` / `ci.value?`, and on v4.34.1 those return `none` for theorems.
  So that run's dup scan compared types only, and its decide and edge passes read no theorem bodies.
  - Its "no OAI module in (U′)'s closure" census still stands, because closureOf walks values.
  - Its duplicate, decide and edge results do not stand.
- **Also:** DROPIN step 3 counts `verdict`, but `AuditResult.ok` also requires Lean exit 0.

**Fix:**
- Run from `git archive 2d26f03f8` on PYTHONPATH, not from the editable worktree.
- md5-pin closure_audit.py, comparator.py, boclean.sh and kt_postcheck.py.
- Record the rendered .lean's md5 in each counted JSON, and check it against `render_audit_script(spec, nonce)` under the
  pin.
- Count `ok`.
- Re-run (U′) with the pinned template.
- Put all of this under STOP (iv).

### V4 (medium). Two hostile-solution evasions are not gated

**(a) In-process forgery.** The audit runs unsandboxed and in-process after importing the solution, so imported
initializers run first. The per-run nonce is written into the rendered script on disk, so an `initialize` block could
read it, print a complete forged PASS protocol, and `IO.Process.exit 0`. The parser would accept that. The tool's own
docstring, at :55-59, concedes the point.

**(b) The library-root exemption.** "Library" is decided by the root of the module's name. A solution module named
`Mathlib.*`, `Init.*` or `Aesop.*` would be exempt from the module allowlist, the type scan, the decide pass and the edge
pass. Comparator still guarantees soundness, but items 3 and 4 would be bypassed.

The current tree is clean: grep finds no initialize, elab, macro, #eval or run_cmd in the BoundariesOfClass, CN1 or HCN
sources, and every module root is BoundariesOfClass, CN1 or HCN.

**Fix.** Turn 5(d)'s grep into KILL gates:
- (1) no initialize, builtin_initialize, @[init], elab, macro, syntax, *_elab attributes, #eval, run_cmd or IO.Process.exit
  in the solution sources;
- (2) every module of the solution libraries is rooted at BoundariesOfClass, checked against the lakefile globs and the
  md5 list;
- (3) optionally, run the audit under the landrun shim, with the script outside any path the solution can read.

### V5 (medium). Three K1 controls are defeated by integrality (your question 4)

The controls are `not_Lprime_c`, `not_Lprime_d0` and `not_Pprime_c`. Each negates only the real-valued engine output.
Because h is a natural number, each tampered statement follows from B through the thresholds that are already built:

| tampered statement | B-form value | rounds up to | from |
|---|---|---|---|
| (L′) with 7/20, at d = 2981 | H_B = 2.354 | h ≥ 3 > 2.389 | `lt_classNumber_of_le_dOf_le_two` |
| d0′ = 2400 | H_B = 2.095 | h ≥ 3 > 2.098 | `lt_classNumber_of_le_dOf_le_two` |
| (P′) with 1/15, at d = 1000 | H_B = 1.285 | h ≥ 2 > 1.369 | the X_1 = 660 threshold |

These tampers are derivable on their whole ranges, too. So the docstrings' claim that "the tampered value is not
derivable from the bracket set" does not hold. The "argued step" you asked about (F antitone in Hc, and value > Hc) is
valid and cheap to make a Lean fact, but doing so would not repair these three controls.

**Fix.** Replace them with integer-rounded controls at actual fundamental discriminants. For each, prove value(d*) > N−1
in Lean and negate F(N−1) over every admissible datum at X = d*. bb's lane checked candidates that stay non-derivable
under B, under the true constants and under the reduced-form sharpening:

| control | field d* | h | value | H_B | negate |
|---|---|---|---|---|---|
| (L′) with c1′ = 3/8 | 4699 | 12 | 3.0403 | 2.9900 | F(3) |
| d0′ = 2150 | 2152 | 10 | 2.0150 | 1.9746 | F(2) |
| (P′) with c′ = 1/14 | 2191 | 30 | 2.0674 | 1.9940 | F(2) |

Avoid 2199 for (P′): the reduced-form sharpening reaches 2.0001 there.

### V6 (medium). The X′_2 = 2200 control sits at a non-discriminant

- 2200, 2201 and 2202 are not fundamental discriminants. The first field above 2200 is 2203 (h = 5).
- At 2203, the tamper "h ≤ 2 ⇒ d < 2200" is non-derivable from B by only 7.9·10⁻⁵ (H_B = 1.999921). That is below the
  Γ-ratio bracket width. With the true constants (H = 2.000177), or with either single sharpening, it becomes derivable.
- not_T2 at X = 2200 does not cover X = 2203, because the admissible set grows with X.
- KT:403 cites the true-chain threshold, 2202.64, in the B-form column. The B-form value is 2203.16.

**Fix.** State every (T) control at the smallest fundamental discriminant ≥ X′_N. Move X′_2 to 2190, with the control at
field 2191 (H_B = 1.99399). Move not_T4 to 8291, where it is robust.

### V7 (medium). K8 and the CNF/PV negative controls are mostly unbuilt, but the KT reports them as built

- **Lower-bound side.** LowerTampers.lean has only three refutations: (P′′), (B*′) and (T′4). The (L′′), (U′′), (B′′),
  (T′), (T′′) and (P′) rows (KT:305-314) and the K_2983 non-vacuity witness (KT:322) have no Lean file.
  `squarefree_2983` in Fields.lean is unused. C13 registers only the three that exist.
- **CNF and PV side.** No file implements C-CNF1, C-CNF2, C-CNF3, C-CNF9, TU1, TL1, TU2, TC1 or the K_7 witness. The PV
  controls exist only in the pv/ copy and were not merged into the main tree.
- **But the KT says otherwise.** KT 2(b), at :290, says the tampers "are refuted in Lean", and the K8 delta row (:890)
  says they are done. bb's v1 decision under 2(b) required them. The item 6 replay reruns only registered controls, so it
  would not exercise them.

**Fix.** Build them on Fields.lean, merge the PV controls into the main tree, and register all of them in C13 or C-CNF4.
Or reword the KT to say exactly what is built and what is pending.

### V8 (medium). SCOPE and the K9 manifest do not describe the v2 routes

- **SCOPE v3 is still the v1 scope:**
  - :24-28 give c1 = 9/50, c2 = 6/5, A = 100h/9 and the old path lean/EHCChallenges/Boundary.lean;
  - §2.4 still cites HCN.CSAux.norm_tsum_T_le as "PROVED", and it is absent from every v2 closure;
  - §5 still recommends against route 3, which is (U′)'s route;
  - there is no CNF or PV section.
- **NEW steps without labels.** KT 1a lists only the v1 NEW steps. These v2 steps carry no NEW label:
  - floor_le;
  - the K_{1/2} chain: integral_rpow_kernF_le, norm_T_le_half, norm_tsum_T_le_half and norm_Eg_ofReal_le_half(_max);
  - classSum_floor_half;
  - gamma_seven_eighths_ge and kappa_three_pi_div_two_le;
  - LprimeB's Γ and ζ lemmas, and lprimeB_numeric;
  - PowerBound's tail;
  - all of the CNF and PV lemmas.
- **Lost pointers.** The merge dropped KT_CNF's and KT_PV's pointers to the CNF_FACTS §2 and PV_FACTS §2 labels.
  cnf/CNF_SCOPE.md exists but is not adopted.
- **The R2 change matters.** Swapping in the R2 remainder changes what the manifest certifies: the kernel bound is now NEW
  mathematics, not a reviewed vendored lemma. bb's lane re-derived it, and it is correct.

**Fix:**
- Write a SCOPE v4 that has the 28 statements and every v2 route with a label on each step, or adopt CNF_SCOPE §2,
  CNF_FACTS §2 and PV_FACTS §2 by md5.
- Annotate §5 as superseded.
- Label the R2 lemmas NEW in KT 1a, with file:line.
- Restore the label-source sentences.
- State which manifest STOP (iii) uses for S1-S5 and P1-P6.

### Lows

- **K1-L1.** The KT 2(c) tightness table puts true-chain values in its "B-form value" column: 0.34490, 2202.64,
  8.6059·10⁶, 17463.52 and 2419.4. The B-form values are 0.34485, 2203.16, 8.6086·10⁶, 17461.08 and 2421.11. Give both
  columns.
  - The sentence about "at least a factor of 5" holds for the true-chain margins. For the proved chain the factor is 3.4.
  - LEAN_FACTS says "two irrational statement values"; there are three.
- **K1-L2.** Add one sentence to 2(c): the controls certify non-derivability under the frozen B only. A route change voids
  them and comes back to bb. With reduced representatives, or a σ other than 7/8, every (T) control becomes derivable;
  for example, σ = 0.907 gives 18,292 at 2⁴⁰.
- **K1-L3.** C6's "named lemma and registered message" are still not named.
  - K1.lean restates F and Admissible "verbatim". Only probe/K1Match.lean links them to the engine.
  - Register K1Match as part of C6, or derive F and Admissible from the engine's own statement.
- **K-L4.** 3(f) should also name HCN.classNumber_eq_two_iff, which HCNChallenges declares at :35 and which the K8
  refutations use. Apply the origin check to the NegControls environment too.
- **K-L5.** C12 is registered as caught by the "printed-s check", but the tool only prints s. The dry run caught C12 by the
  edge rule instead, which under 5(f) is an unexpected outcome. Register "unexpected edge", or add a check on s.
- **K-L6.** 5(b) says identical realised duplicates are "counted and reported", but parse_audit_output discards that line,
  so the JSON cannot show the scan ran. Put the count, and the names of identical duplicates, in the JSON.
- **K-L7.** The 3(d) pattern as worded (classNumber, Fintype.card ClassGroup, Nat.card ClassGroup) is narrower than what
  the tool scans, which is any mention of ClassGroup. State the broader pattern.
- **K-L8.** Items 0 and 5 still have v1 wording: "the three statement names", "the challenge's three statements", and
  "Boundary.lean" as the pinned challenge. There are 28 statements, in BoundaryV2.lean.
- **K-L9.** 3(h)(b) lists Aesop.BuiltinRules, which the tool counts as library. Exact equality would fail spuriously.
- **K-L10.** The must-NOT-contain columns test name prefixes, but names do not track modules: CN-1's single OAI-edge
  constant has the name prefix CN1, not CN1.Assembly. Test modules of origin instead.
- **K-L11.** The must-contain tables abbreviate solution names. The frozen required_per_target lists need full names.
- **K-L12.** The PV TT2 reason is imprecise. Its conclusion is right.
- **Info:**
  - The decoy dry runs test the mechanisms, not the KT's exact controls: C11 is a bare `True`, and C10, C9 and the
    solution-first dupImport have no dry run.
  - The edge rule was dry-run only on (T) and Part A, not on (P′), (B′), (B*) or the full (L′).
  - "Different types are refused" rests on the toolchain source and the design doc; no run in the package demonstrates
    it.

## What goes back to bb

KT rev 5 with V1 to V8 and the lows. Specifically:
- the corrected T1 wording, with both-order controls;
- per-root CNF/PV specs and pinned postchecks, md5-pinned before the counted run;
- the audit code run from a git archive of the pin, with every tool file md5-pinned;
- the kill gates against forgery and library-root names;
- the replacement K1 controls at real discriminants;
- the missing K8 and CNF/PV controls built and registered;
- SCOPE v4 with labels.

**The statements need no change.** The optional `∃!` in S4, and moving v1 out, would each come back as a statement or
library delta. Docstring-only edits (S1, S4, S5, S7) keep the theorem text. If the docstring changes, pin the new md5
again; the `sorry` line labels move.

Nothing here leaves the team. Approving the KT, the counted runs and any publication are the lead's and the user's
decisions.

---

## Addendum 1: KT rev 5 (partial), statements v2 rev 3, SCOPE v4 and the controls, 2026-10-24 about 00:45 EDT

*AI review by bb, NOT an operator read-back.* The account's weekly limit stopped all subagents, so bb did this delta itself
with read-only commands. No lake or lean was run. bb verified every md5 below with `md5 -q`:

| file | md5 |
|---|---|
| BoundaryV2.lean (statements rev 3) | `fc55db128ee8596029634ec52e9dea15` |
| BoundaryV2_compile.log | `c6093bac` |
| statements_v2_rev2_to_rev3.diff | `8bc00d17` |
| BoundaryV2_pre_rev3.lean | `9ceeb7b5` (the rev 2 bb passed) |
| lean/v1/Boundary.lean | `be717241` |
| KT_EHC1_v2.md rev 5 | `a0b425b6bc589ea5736dd6871002b6e1` |
| SCOPE.md v4 | `4924b4018806c3965efd2221e22f15ac` |
| LEAN_FACTS.md | `6b496dd7` |
| negcontrols_md5s_lead.txt | `ee10c9b2` |

All 28 NegControls files match the list, and the set of files equals it.

**Verdict on what is here: PASS, with two open items and two lows.** KT rev 5 as a whole stays **NOT READY** until V2,
V3 and V4 (telperion-o's part) arrive. The statements need no further change.

### Statements v2 rev 3: PASS

- **The diff.** bb reproduced the shipped diff from the files, and it matches. Below the module docstring, the only change
  is S4: `∃` becomes `∃!`, and S4 is renamed `existsUnique_LFunction_factorisation`. Every other theorem text is
  byte-identical to rev 2.
- **`∃!` is faithful.** It is unique existence of a χ with the factorisation, which is exactly the uniqueness the
  docstrings assert.
- **The docstring fixes are in:** S1 (the full list of log arguments), S2, S4 (the trust base adds Complex.re, the
  trivial character, ExistsUnique, ℕ → K, natural powers and the field operations), S5 (no out-of-tree file names) and
  S7 (Stoll and Loeffler credited).
- **v1 is archived.** It is at lean/v1/Boundary.lean, in namespace BoundariesOfClassV1, outside every lean_lib glob.
  BoundariesOfClassChallenges/ now holds only BoundaryV2.lean.
- **The compile log** now records the command (under leanlock), the date, free disk, `exit code: 0` and 28 `sorry`
  warnings (S8).
- **Feasibility of `∃!`.** probe/S4Unique.lean (`50b8be15`) derives the `∃!` form from cnf-o's existence lemma, pv-o's
  `Primitivity.eq_of_LFunction_eq` and `riemannZeta_ne_zero_of_one_lt_re`, and it compiles (exit 0). This is supporting
  evidence, NOT COUNTED.
- **Obligation.** The solution must declare `BoundariesOfClass.existsUnique_LFunction_factorisation`. ClassNumberFormula/Main.lean
  today has only `exists_LFunction_factorisation`. The final solution module is on hold; Comparator will enforce the
  name.

### V1 (the T1 mechanism): RESOLVED

The KT header (:31-40), 5(b) (:788-805) and the controls C1a and C1b (:826-827) now state the mechanism correctly. That
is: the environment keeps the LAST copy, while getModuleIdxFor? and collectAxioms report the FIRST, and the
solution-first order is the dangerous one. Both orders are registered with expected failures:
- **C1a (solution first):** `sorryAx` in the walk, `duplicate_decl`, and `forbidden_import`.
- **C1b (challenge first):** `axioms_consistent = false`, the origin flag, `duplicate_decl`, and `forbidden_import`.

bb's four conditions are listed.

**Supporting evidence (pre-run).** pv/main_build_negm1.log:829-846 runs CPV6SolutionFirst. For all six PV roots it
prints the solution module as the origin and collectAxioms as [propext, Classical.choice, Quot.sound], yet reports "walk
reaches sorryAx: true", with BoundaryV2 loaded. That is exactly the case bb described.

**Low V1-r.** The C-PV6 block copied from KT_PV (KT:870-882) still says "So a duplicate import is silent, and the first
import wins", and presents CPV6DiagRev as the clean case. KT_PV:193 and PV_FACTS:246 have the same text, and their
relabel is pending. Annotate the copied block, pointing to the header's correction.

### V5 (integrality of the K1 controls) and V6 (non-discriminants): RESOLVED

The K1 controls are rebuilt (K1.lean `dbdf8f5b`; k1v5_build.log, 'Build completed successfully'). They are integer-rounded:
for every admissible datum at X = d*, ¬ 0 < F(N − 1). The value lemmas are kernel-checked bounds, not argued steps. For
example:
- `value_Lprime_c` uses log 4699 < 17/2 (from 4699² < 2.7182818283^17 ≤ e^17, by `exp_one_gt_d9`) and √4699 > 68;
- `value_Pprime_c` uses 28^16 < 2191^7.

`F_antitone` is proved. bb rechecked every control point itself:
- **Fields.** PARI `isfundamental(-n)`: 2191 (h = 30), 2152 (10), 4699 (12), 8291 (47), 8600003 (836) and 1099511627779
  (196678) are all fundamental. Each is the least fundamental discriminant at or above its tampered threshold: 2190,
  2150, 8290, 8.6·10⁶ and 2⁴⁰. The non-fields 2190, 2150, 2151, 8290, 8600000-02 and 2⁴⁰+0..2 are excluded.
- **Values**, from bb's own engine (the scratch directory ehc1v2/lower/engine.py of the V2 review):

  | d* | needs | H_B | true chain |
  |---|---|---|---|
  | 4699 | < 3 | 2.990028 | 2.990428 |
  | 2152 | < 2 | 1.974588 | 1.974840 |
  | 2191 | < 2 | 1.993988 | 1.994243 |
  | 8291 | < 4 | 3.998161 | 3.998706 |
  | 8600003 | < 100 | 99.955707 | 99.969720 |
  | 2⁴⁰+3 | < 17464 | 17461.08 | 17463.52 |

  Each tampered value exceeds N − 1: 3.0403, 2.0150 and 2.0673.
- **No built threshold rounds over any of them.** (T3)'s 4740 > 4699; (T2)'s 2210 > 2152 and 2191; (T4)'s 8310 > 8291;
  (T100)'s 8.62·10⁶ > 8600003. Part B does not reach 17464 at 2⁴⁰, and neither does the (P′) tail.
- **The KT 2(c) table** (:483-489) matches these numbers in both its B-form and true-chain columns (K1-L1 resolved). The
  scope sentence about B-tightness is present (K1-L2).

### V7 (the controls): the lower-bound side is RESOLVED; one CNF item is open

**Lower-bound side.** There are nine refutations:
- LowerTampers (`35eda489`): (P′′), (B*′) and (T′4);
- LowerTampersRest (`4d18c8f0`): (L′′) with c1 = 1/2 and d0 = 163, at 163; (U′′) with 1/200, at 2983, using
  `HCN.classNumber_le_two_iff` (h ≥ 3); (B′′) with 150h², at 163; (T′) with X1 = 163; (T′′) with X2 = 427; and the point
  d ≥ 427 ⇒ h ≥ 3, at 427.

There is also `witness_2983`: finrank 2, squarefree, the root, and |disc| ≥ 2981. Each refutation is a kernel-checked
theorem through CN1.Main or HCN.Main, never through HCNChallenges. k8rest_build.log ends 'Build completed successfully'.
The tampers are stated at universe 0, which is enough for a refutation. C13 registers all of them, with the matching
md5s.

**Open item V7-r (CNF).** All seven ClassNumberFormula controls are in the main tree with matching md5s, but only four
have build evidence:
- Origin, Sorry and Tampers, in cnf/build_negctl_b1.log;
- TamperHCN, in the lead's rebuild, build_tamperhcn_lead.log (exit 0). Its fix is in the proof only.

**Checks.lean, DecoyClassSum.lean and DecoyOAI.lean appear in no build log, and have no olean** in
lean/.lake/build/lib/lean/BoundariesOfClassNegControls/ClassNumberFormula/. Checks.lean is the in-Lean check: it
`throwError`s unless C-CNF1 sees sorryAx, the real (U′) has the standard three, and C-CNF9 fires on both decoys. So
C-CNF1, C-CNF2, C-CNF3 and C-CNF9 have no evidence yet. Build these three modules (`lake build
BoundariesOfClassNegControls.ClassNumberFormula.Checks` pulls in the decoys) and record the log before the freeze.

**PV side.** All 17 PolyaVinogradov control modules built in pv/main_build_negm1.log ('Build completed successfully').

### V8 (SCOPE): RESOLVED in substance; one item is open

SCOPE v4 (`4924b401`, written at 00:15):
- states the 28 statements;
- gives the lower-bound route with labels and file:line, and records that HCN's norm_tsum_T_le is not used (:50);
- adopts the CNF and PV routes by md5 (§3, §4);
- names the manifest that STOP (iii) uses (§5);
- marks the v1 material as superseded (§6).

The adopted md5s check out for CNF_SCOPE (`f08efe62`) and PV_FACTS (`552a8169`).

**Open item V8-r.** SCOPE:112 and :145, and KT:236 and :280, pin CNF_FACTS.md as `61080dc0`, but the file is now
`e51746b8`. The lead's TamperHCN note (:345-349) was appended at 00:36, after SCOPE v4 (00:15) and KT rev 5 (00:19), and
no pre-edit copy was kept, so bb cannot verify that §2, the label source, is unchanged. Re-pin to `e51746b8` in SCOPE and
the KT, and state that the delta is the appended note outside §2. Keep pre-edit copies from now on.

### The other lows

Spot-checked:
- **K-L4:** 3(f) (:658-666) now names both HCNChallenges collisions, and requires the K8 refutations to resolve through
  HCN.Main.
- **K-L5:** C12 is now registered as an edge-rule FAIL (:838).
- **N1, N2 and R2:** the (P′) tail is 0.307 in KT 2(d) (:558, :578) and in LEAN_FACTS:362, with the dOf qualifiers.

The rest of the delta table (:1045-1063) is accepted as listed.

**Low (noted by the lead).** lean/lakefile.lean's module docstring (line 7) still says
"`BoundariesOfClassChallenges/Boundary.lean` states them".

### Still pending: the follow-up delta after the reset

- V2, V3, V4, K-L6 and K-L9 (telperion-o): the profile's expressiveness and per-root CNF/PV specs; pinning, with the
  audit run from a git archive; the forgery and library-root kill gates; the JSON fields; the library-root list.
- The lakefile docstring.
- V7-r (build Checks, DecoyClassSum and DecoyOAI) and V8-r (re-pin CNF_FACTS).
- The C-PV6 relabel in KT_PV and PV_FACTS (V1-r).

The MainTen Comparator dry run is NOT COUNTED. Approving the KT for counted runs follows bb's pass on the complete rev 5,
and the decision is the lead's and the user's.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add1_4277a330.md.

---

## Addendum 2: fixes for the Add.1 open items, 2026-10-24 about 00:58 EDT

*AI review by bb, NOT an operator read-back.* bb checked everything below itself, with read-only commands and `md5 -q`.

**V7-r: RESOLVED.**
- **The build.** cnf/build_checks_lead2.log (`0bcaac63`) records its command (`ARDA_LEAN_SLOTS=2 leanlock
  lake build BoundariesOfClassNegControls.ClassNumberFormula.Checks`), the date and free disk. It shows Built for
  DecoyClassSum and Checks, then 'Build completed successfully (11921 jobs)', exit=0.
- **DecoyOAI** had already built in the first attempt (cnf/build_checks_lead.log `9c8b7516`, line 430). That attempt
  failed only at DecoyClassSum.lean:30:7, with "failed to infer universe levels". All seven ClassNumberFormula oleans
  are now present.
- **Checks.lean's pre-registered outcomes all hold:**
  - `classNumber_le_sharp_sorry` contains sorryAx (C-CNF1);
  - `classNumber_le_sharp` has exactly the three axioms;
  - forbidden constants = 0 for all five CNF roots;
  - the detector fires on the OAI decoy (27,255) and on the class-sum decoy (106) (C-CNF2, C-CNF3, C-CNF9).

  This is pre-run evidence, NOT COUNTED. The closure audit remains the authoritative test.
- **DecoyClassSum's statement** (`9d1d5521`) is the S5 statement verbatim. The fix is in the proof: `@…classSum_le_sq K`.
  No pre-edit copy was kept, so bb takes the "proof only" description from the failing log line, which points at that
  `have`.
- **The md5 list.** negcontrols_md5s_lead.txt (`5ebd1469`) matches all 28 files.

**V8-r: RESOLVED.**
- **CNF_FACTS.md (`a59e5620`).** The pre-edit copies reconstruct exactly: `_pre_lead_note.md` = `61080dc0` (342 lines),
  and `_pre_lead_note2.md` = `e51746b8`. Each later version only appends after line 342 (7 lines, then 11 lines), with
  nothing removed or changed, so §2 is byte-identical to `61080dc0`.
- **The re-pins.** SCOPE.md (`a1727f96`) differs from `4924b401` only at :112 and :145. KT_EHC1_v2.md (`f33ba324`) differs
  from `a0b425b6` only at :236 and :280, plus V1-r below.

**V1-r: RESOLVED in the KT** (KT:869). The copied C-PV6 block now opens with a correction paragraph: its text describes
the diagnostics, not the environment; the solution-first order is the dangerous one; C1a and C1b are the positive
controls. The KT_PV and PV_FACTS relabel stays on pv-o's list.

**Recorded.** The Phase 2b obligation that the solution declare `existsUnique_LFunction_factorisation`.

**Status.** All of ehc1-o's and the lead's parts of rev 5 PASS. KT rev 5 stays **NOT READY** only for the work pending
after the reset:
- V2, V3, V4, K-L6 and K-L9 (telperion-o);
- the lakefile docstring;
- pv-o's relabel.

bb will review those as the final delta. The decision on counted runs then rests with the lead and the user.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add2_052046f8.md.

---

## Addendum 3: the final rev 5 delta (V2, V3, V4, K-L6, K-L9, the pinned audit harness), 2026-10-24 about 11:10 EDT

*AI review by bb, NOT an operator read-back.* The lead built this part during the usage pause, so bb checked it hard.
Subagents are still stopped, so bb did all of it itself:
- reading every harness script in full;
- regenerating the git archive and comparing it file by file;
- re-running the postcheck controls on a scratch copy;
- running the static gate on scratch fixtures.

Nothing was run in Lean, and nothing in the internal tree was written.

**Inputs.** All 23 md5s the lead listed match bb's `md5 -q`, including KT_EHC1_v2.md `de72dbf3`. The KT diff from
`b5bd66c7` is exactly two status lines, the item-5 block (audit/KT_item5_V2V3V4.md `b3358142`, present verbatim) and the
delta row.

**Verdict.**
- **V2: RESOLVED.** K-L6 and K-L9: RESOLVED.
- **V3: PARTIAL** (G2). **V4: NOT CLOSED** (G1, G3).
- **KT rev 5 stays NOT READY for counted runs.** The remaining fixes are small and mechanical; bb reviews them as a delta,
  together with the Phase 2b dry run (G6).

### What passes

- **The archive is the pinned code.** tp_2d26f03f8.tar (`a0dc8cff`) is not byte-equal to a whole-repo or whole-subtree
  `git archive`; it is a subset. But all 458 of its files are byte-identical to `git show 2d26f03f8:<path>` in
  [Arda checkout], and none is outside the commit. audit/telperion_2d26f03f8/ equals the tar, apart from 289 `__pycache__`
  .pyc files (see G2). closure_audit.py is `c9faff34`.
- **The runner and its parts:**
  - **run_one.py** (`4b3c1f4d`) puts the archive first on sys.path. It refuses unless the imported closure_audit.py is
    that file, with md5 `c9faff34`, and unless boclean_pinned.sh is `fd72b670`. It counts `ok`, and it records
    provenance: the spec md5, the rendered-script md5, every tool md5 and the nonce.
  - **dupscan.py** (`bd7111d2`) is correct. It takes only nonce-tagged lines, demands exactly one count line, and
    otherwise sets `ran = false`.
  - **kt_postcheck2.py** (`f44d0f38`) implements the KT 3 rules as stated: `ok`; the scan ran with 0 differing; 3(d)
    hits equal the four reviewed constants for lower roots and are empty for CNF and PV; 3(b) Converse-only; 3(c)
    Lattice; 3(a) equal to the frozen set; 3(h)(b) equal to the frozen set.
- **The postcheck controls reproduce.** bb re-ran postcheck_controls.py (`d9bc49ff`) on a scratch copy of
  dry1_kl6/ and specs_frozen/: positive 29 of 29, and N1–N9 each FAIL with the expected message, so `CONTROLS PASS`.
- **dry1** (run_kt.log `1030af6d`): GATE PASS; 29 of 29 roots `ok=True` and POSTCHECK PASS; `KT AUDIT PASS`.
  - From the JSONs: each of the 18 lower roots has exactly one edge and expected_edges = 1, with 3 third-party modules.
  - All 11 CNF and PV roots have T configured, expected_edges = [], 0 edges and 0 third-party modules, so the edge pass
    ran and found nothing.
  - Identical realised duplicates number 111 per lower root and 28–56 per CNF/PV root, with 0 differing.
- **3(a) frozen.** freeze_3a's logic (refuse unless every lower root is ok and all share one CN1/HCN set) is right. The
  33-module set lies inside 3(a)'s allowlist. specs_dry is unchanged.
- **K-L9.** Aesop.BuiltinRules is omitted from the 3(h)(b) sets.

### G1 (medium). V4 is not closed: the static gate can be evaded

bb ran static_gate.py (`be6146a6`) on scratch fixtures under a BoundariesOfClass/ root. It reported **GATE FAIL with only
one finding**, the plain `initialize` control. It passed all four of these:

- **(i) A char literal holding a double quote:** `def q : Char := '"'`. `strip()` does not handle char literals, so the
  `"` opens a phantom string that blanks everything up to the next `"`. An `initialize` on the next line went unseen.
- **(ii) A raw string ending in a backslash:** `r"\"`. `strip()` treats `\"` as an escaped quote, so the string never
  closes, and the following `initialize` went unseen. `r#"…"#` raw strings that contain quotes behave the same way.
- **(iii) The init attribute in a multi-attribute list:** `@[reducible, init f] opaque g : Unit`. The SUBSTR test looks
  only for `@[init`, so `@[x, init f]` and `attribute [init f] g` pass. The same holds for `implemented_by` and
  `extern`.
- **(iv) Elaborator registration by attribute:** `@[command_elab Lean.Parser.Command.eval] def hijack …`. Neither
  `command_elab` nor `term_elab` is on the list, and the word test for `elab` deliberately skips `_elab`.
  - By Lean's standard extension mechanism, such an elaborator stays registered in every module that imports the
    solution, including the rendered audit script. So it could intercept the script's own commands and print a forged
    protocol, with no `initialize` at all.
  - The same applies to `@[term_elab]`, `@[tactic]`, and to `@[delab]` / `@[app_unexpander]`, which can change printed
    output such as the edge `s` argument.
  - Identifiers such as `unsafeBaseIO`, `unsafeIO` and `unsafeCast` are not matched either: the `unsafe` word test
    requires a non-word character after it.

bb did not build a working exploit in Lean. (i)–(iv) are demonstrated against the gate. Their Lean-side effect rests on
Lean's documented attribute and elaborator mechanisms. Comparator still guarantees soundness: lean4export plus two
kernels, under landrun. What a forged in-process verdict could bypass is the policy items 3 and 4 (circularity, and OAI
only at real points), and that is exactly what the gate is meant to protect.

**Fix:**
1. **Repair the lexer.** Handle char literals (including `'\''` and `'"'`), raw strings `r"…"` and `r#…#"…"#…#`, and the
   `{…}` parts of interpolated strings.
2. **Widen the rules.** Lean is a math solution; it needs none of this. Flag:
   - any attribute list (`@[…]`, or `attribute […]`) containing init, builtin_init, any `*_elab`, command_elab,
     term_elab, tactic, macro, delab, app_unexpander, implemented_by, extern, export or csimp;
   - any identifier beginning with `unsafe`;
   - the tokens IO, BaseIO and EIO;
   - `open Lean`, `Lean.Elab`, `Lean.Meta`, `Lean.Parser`, CommandElab, TermElab and MacroM.
3. **Add a semantic backstop that does not import the solution.** A small Lean program reads each solution .olean with
   `Lean.readModuleData` and requires that its extension entries for the init attributes, and for the
   command/term/tactic/macro elaborator and delab/unexpander attributes, are empty.
4. **Add positive controls** for (i)–(iv) to C15's gate_fixture.

### G2 (medium). V3 is partial: the harness is mostly logged, not enforced

- **(a) Only two files are md5-enforced at run time.** run_one.py enforces closure_audit.py and boclean_pinned.sh.
  - kt_postcheck2.py, static_gate.py, dupscan.py and run_one.py are only logged (run_kt.sh, provenance). The other ~289
    telperion modules that closure_audit imports from the extracted tree are not checked at all.
  - A log written by the same script that ran is self-attestation.
  - **On your question:** no, an md5 in run_kt.log alone is not enough. Enforce instead:
    - run_kt.sh verifies, before anything runs, every harness file against a pinned manifest whose md5 is in the KT, and
      refuses on any mismatch;
    - run_one.py verifies every file of the archive tree against the tar, or extracts the tar fresh into a temp dir
      each run after checking `a0dc8cff`;
    - KT item 6 says explicitly that bb's replay re-runs the counted audit from bb's own copies of the harness, each
      checked against the KT's md5s. That is the real defence against a modified harness.
- **(b) .pyc shadowing.** Python's default timestamp check uses a `__pycache__` .pyc whose header matches the source's
  mtime and size, even when the bytecode differs. So the source-md5 pin on closure_audit.py does not cover what
  executes. Fix: run with `-B` and a fresh `PYTHONPYCACHEPREFIX` (or delete `__pycache__` first), or extract fresh per
  run.
- **(c) The specs are not verified.** run_kt.sh logs the MANIFEST.json md5 but does not check it, does not check each
  spec and post file against it, and audits whatever `*.spec.json` the glob finds. A missing spec would leave its root
  unaudited while the run still ends `KT AUDIT PASS`. Fix:
  - check MANIFEST.json against the KT-pinned md5, and every spec and post file against MANIFEST;
  - require the set of roots to equal the expected list: for the counted run, the 28 challenge names.
- **(d) EXTRA_LEAN_PATH.** boclean_pinned.sh prepends `$EXTRA_LEAN_PATH` to LEAN_PATH, and run_one.py passes its
  environment through unchanged. A set variable would let other oleans shadow the project's. Fix: in run_one.py, unset
  it (or refuse when it is set), and record LEAN_PATH in provenance.

### G3 (medium). V4: the gate scans sources, but the audit imports oleans

static_gate.py scans the .lean sources under the project. The audit then imports `$proj/.lake/build/lib/lean`. Nothing
ties those oleans to the scanned sources, so an olean built from other sources, or left stale, passes a clean-source
gate.

**Fix.** Immediately before the audit, run `lake build --no-build` over the solution libraries under leanlock. It fails
if any target is out of date against Lake's source-hash traces. Also log the md5 of every scanned source, so that the
gate, the oleans and the audit all refer to the same tree.

### Lows and info

- **G4 (low). Gate (b) reads file paths, not module names.** Module names come from the lakefile: `srcDir`, `roots` and
  `lean_lib` names. lakefile.lean is skipped, and `.lake` directories are excluded, so a lakefile could map a file
  outside a library-root directory to a `Mathlib.*` module. Fix: pin the lakefile's md5 in the KT (lakefile edits are
  already a STOP), and take module roots from the audit environment's module list.
- **G5 (low). The postcheck does not check identity.** It does not verify that the result belongs to its root
  (`targets[0] == post.root`), or that the provenance md5s equal the pinned ones and the MANIFEST's spec md5. Add both;
  it is cheap and makes swapped or stale JSONs fail.
- **G6 (info). dry1 used the old harness.** dry1 ran with the pre-K-L6 run_one.py (`59d94379`) and kt_postcheck2.py
  (`63b4a236`). The final harness has run end to end on one root only (test2).
- **On your 3(a) question.** Freezing from the dOf-form roots is acceptable as specified (a difference fails the counted
  run). Make the sequence explicit:
  1. a Phase 2b dry run, dry2, with the final harness over the 28 challenge-named roots;
  2. freeze from dry2 only if its sets equal dry1's; otherwise, only after bb reviews the difference;
  3. pin specs_frozen/MANIFEST.json in the KT;
  4. bb's delta review;
  5. the user's approval;
  6. the counted run.
- **K-L6, bb's decision: the count suffices, and no re-pin is needed.** At v4.34.1 the only duplicates that import
  silently are theorem/theorem pairs with equal types (`subsumesInfo`); everything else raises "already contains".
  "Identical" means equal type and equal value, so whichever copy the environment holds is the same term. Differing
  duplicates are named and fail, and roots are covered separately, by the origin check and the forbidden imports. Freeze
  each root's expected identical count from dry2 into its post.json, and require equality, so that any drift becomes
  visible.
- **Info.** boclean_pinned.sh runs leanlock with 2 slots. That was the lead's choice, and bb notes it only.

### To clear V3/V4

G1 to G3 as above, G4 and G5, the dry2 sequence, and the frozen identical counts. Then bb reviews the delta, and the
user decides on counted runs.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add3_9283aa68.md.

---

## Addendum 4: the [local path] replay tools] package restore, verified independently, 2026-10-24 (afternoon EDT)

*AI review by bb, NOT an operator read-back.* This addendum checks the lead's repair after bb's G3 recommendation caused
the damage. It used read-only git commands, a read-only fetch of upstream patch files and md5 comparisons. No Lean was
run.

**The restore is VERIFIED.**
- **Revisions.** All 42 packages in [local path] replay tools]/lake-manifest.json are present, with HEAD equal to the pinned rev.
- **Patches.**
  - Exactly the 23 patched packages show local changes.
  - All 23 patches pass `git apply -R --check`.
  - In every patched package, each changed or untracked path (`status --porcelain -uall`) is one its patch touches
    (`apply --numstat`).
  - All 23 patch files in [local path] replay tools]/patches are byte-identical to upstream openai/math
    `adc7f1241b42e322a6451854ab7e4b4c146bf78a:lean/patches/` (raw fetch, 23 of 23).
- **KT item 7.** `git diff HEAD` md5 is `2f584140` for PrimeNumberTheoremAnd and `f7611853` for rellich-kondrachov,
  both equal to KT item 7.
- **Toolchain.** The olean headers of the restored mathlib and of the surviving OAI build read 4.34.1, githash
  `5045d0056413266e57c625dcd7c365b10e377c52`. mathlib has 8,548 oleans.
- **Recompiles.** The lead's three recompiled oleans in audit/restore_check/out are byte-identical to the project's and
  OAI's surviving builds: Floor `84c013e4`, CN1 Basic `5225020b`, and DirichletRealZeroBoundProof (which imports
  PNT+/RK) `cbe4b7d4`.
- **The broken clones are kept**, all 42, at [local path] replay tools]/.lake/packages_reclone_2026-10-24.
- **Root cause.** The lead verified it as git's "dubious ownership" refusal under `env -i`, as root. That matches bb's
  hypothesis.

**Accepted:**
- G3 is replaced by the lake-free design: a fresh `lean -o` per module from the gated sources, with byte equality
  required against the project's oleans.
- bb's `lake build --no-build` recommendation is withdrawn.
- From here on, every replay is against this restored physical copy, verified as above.

**Noted for the coming delta.** The lead's G1 v2 adds two things beyond bb's list:
- instance-head allowlisting, since a solution `ToString` or `Repr` instance could alter the printed protocol;
- an orphan-olean rule, with stale CN1Challenges and HCNNegControls build outputs moved, reversibly, to
  vendor_removed/build_orphans_2026-10-24.

Both are sound additions. bb will review G1, G2, G4 and G5 as one delta.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add4_d904cb42.md.

---

## Addendum 5: harness v3 (G1–G6, K-L6), 2026-10-24 about 13:40 EDT

*AI review by bb, NOT an operator read-back.* This is lead work, so bb checked it hard, by itself (subagents are stopped):
- every v3 script was read;
- the gate controls and the postcheck controls were re-run in fresh scratch directories;
- new evasion fixtures were run against static_gate v2.

Nothing was run in Lean, and nothing in the internal tree was written.

**Inputs.** KT_EHC1_v2.md is `2212544d`. Its diff from `de72dbf3` is only a status line plus the v3 block (KT_item5_G1G5.md
`9ede20af`, present verbatim). HARNESS_MANIFEST.json (`77158f06`) lists 11 files, and every md5 matches. run_kt.sh is
`796f7857`, specs_frozen3/MANIFEST.json `1e474030`, DRY2_MD5S.txt `7b196666`, and kt_postcheck2.py `81796e99`. The
buggy postcheck is kept as `e24fd4e2`.

**Verdict.**
- **RESOLVED in design:** G2, G3, G4, G5, G6 and K-L6.
- **G1 is mostly resolved, with one medium gap left (H1).**
- **dry2 is not an end-to-end pass**, as the lead says. KT rev 5 stays **NOT READY**. Two things are needed: the H1 fix,
  which changes the harness manifest, and then dry3 passing end to end under the final manifest.

### What passes (bb's checks)

- **The gate catches the earlier evasions.** static_gate v2 (an allowlist) catches bb's (i)–(iv). The olean backstop
  (`readModuleData` in a process that imports only `Lean`; nonce-tagged; a completeness check) allows 41 extensions.
  bb read all 41: none of the execution- or printing-relevant ones are allowed (init, any elab, macro, parser, delab,
  unexpander, implementedBy, extern, export, csimp, simproc, unification hints, default instances, norm_num or
  positivity extensions). So notation, unif_hint and initializer-generating commands are all caught by the backstop.
- **The controls reproduce.** gate_controls.py, re-run fresh: `GATE CONTROLS PASS` (37 cases, verdict on the fixture
  GATE FAIL (67)). postcheck_controls.py, re-run on scratch copies of specs_frozen3 and dry2: positive 29 of 29, and
  N1–N13 all fail as required, so `CONTROLS PASS`. N10b's message prints the same root twice; it tests the
  single-target rule, so only the wording is off.
- **G2 (verify_inputs.py `run_kt` order; run_one v3):**
  - the harness manifest and the specs manifest are each checked against the KT-pinned md5;
  - no unlisted files;
  - ROOTS.txt drives the loop, with each spec having a single target;
  - in counted mode, ROOTS.txt must equal BoundaryV2's theorem names. bb ran `theorem_names` on BoundaryV2 (`fc55db12`):
    28 names, exactly bb's own `^theorem` extraction;
  - run_one re-extracts the md5-checked tar per root (member-safe), refuses unless PYTHONPYCACHEPREFIX is a fresh empty
    directory, refuses when LEAN_PATH or EXTRA_LEAN_PATH is set, runs Python with `env -i ... -s -B`, and records the
    recomputed LEAN_PATH.
- **G3 (g3_recompile.py): the induction is sound.**
  - Each project olean must equal, byte for byte, a fresh `lean -o` compile of its gated source, using a setup JSON
    built from pinned values only. Imports resolve to the same project oleans the audit loads.
  - So, by induction over the import graph, the whole set is what the gated sources produce, given the external oleans.
    Those are the restored packages verified in Add.4.
  - The source md5s are tied to the gate's manifest.
  - G3 covers BoundariesOfClass, CN1 and HCN, which are all the project modules the audited roots import. HCNChallenges
    and NegControls are forbidden in the audit environment.
  - The stale CN1/Numerics/AxiomCheck olean that the first pass found is exactly the failure G3 exists to catch, and
    setting it aside (not deleting it) was right.
- **G4 and G5:** the lakefile and library-root checks and the orphan and missing olean checks are in place. G5 identity
  checks are done (single target; provenance md5s equal to the pins; spec md5 equal to the MANIFEST entry).
- **K-L6:** the identical counts are frozen from dry2, and N13 checks them.
- **dry2** (run_kt.log `54871279`): INPUTS VERIFIED; GATE PASS (36 solution, 75 vendored, 141 oleans); EXT CHECK PASS
  (111 oleans); G3 111/111; 29/29 audits `ok=True`. All 29 postchecks failed only on the G5 bug (a dict compared with a
  name). The postcheck-only rerun gives 29/29 PASS.

### H1 (medium). Lying instances: allowed class heads on core types, and `sorry` is not denied

bb's fixtures under a BoundariesOfClass/ root gave **GATE PASS** for:
- **(B)** `instance lyingDec (a b : String) : Decidable (a = b) := if h : a.length = b.length then isTrue sorry else
  isFalse sorry`;
- **(C)** `instance inhabNat : Inhabited Nat := ⟨42⟩`.

Both heads are in INSTANCE_HEAD_ALLOW, and `sorry` is on no deny list. The backstop allows `Lean.Meta.instanceExtension`,
so it passes them too. Neither is in any root's closure, so the closure audit never sees them.

**Why this matters (not built in Lean; by Lean's standard semantics).**
- The rendered audit script is elaborated with the solution imported. Instance resolution tries later-declared
  instances first, so the solution's instances win over core's.
- Proofs are erased in compiled code, so `isTrue sorry` runs.
- A lying `Decidable (a = b)` on String or Nat, or a different `Inhabited` default, would therefore change the audit's
  own compiled comparisons, `getD`/`[i]!` defaults and the like.

(The `(priority := high)` form happened to be rejected, only because the `:=` inside the priority truncates the head
parse. The priority is not needed.)

**The fix**, all three parts cheap:
1. Deny `sorry` and `admit` in every scanned source. The real tree has none.
2. Shrink INSTANCE_HEAD_ALLOW to what the tree uses, {DecidablePred} (two instances, in CN1 and HCN), or require every
   instance's type to mention a solution or vendored constant.
3. Semantically, have the backstop require that the instanceExtension entries of the scanned oleans equal a pinned list
   of instance names, so that any new instance FAILS.

Add (B) and (C) to gate_controls, and add a backstop control olean with one instance.

### Lows

- **H2. `_root_.IO.Process.exit` and `_root_.Lean.Name` pass the gate** (fixture A). The deny-word regex exempts tokens
  preceded by `.`. On its own this is not executable, since an execution vector is needed and the backstop catches those.
  Close it anyway: apply the namespace-root denies (Lean, IO, BaseIO, EIO, ST and the monads) to every identifier
  component. The real tree uses `_root_` five times, all for Mathlib names, so `_root_.` alone cannot be banned.
- **H3. An indented `unif_hint` passes the gate** (fixture D). The backstop should catch it, since the unification-hint
  extension is not on the allowlist. Add `unif_hint` to the deny words, and add a backstop control.
- **H4. run_kt.sh continues to the in-process audits after the gate, ext check or G3 has failed.** Those audits would
  import, and run the initializers of, a solution that was just flagged, as root. Abort before any audit import when any
  of the three fails.
- **H5. Time-of-check to time-of-use.** Record every olean's md5 at G3, and re-verify after the audits, or audit from a
  read-only copy.

### Your attack questions

1. **The comment stripper.** With `"`, backtick, guillemets and char literals banned, bb found no lexing in which Lean
   treats something as code that the stripper treats as comment. One mismatch exists, in the safe direction: `/--/`. The
   stripper closes a block at the `-/` that overlaps the doc-comment opener; Lean does not. So the stripper sees more
   code, and can only produce false positives.
2. **The column-0 allowlist.** Continuation lines in column 0 give false positives only, which is safe. Indented
   commands escape it, but every dangerous construct is checked anywhere in the text (instance, set_option, `@[…]`,
   `#cmd`, the deny words). That leaves benign commands, plus `unif_hint` (H3). As a supplementary rule it is
   acceptable.
3. **The 41 extensions.** reducibilityCore and simpExtension cannot change the compiled audit. instanceExtension is the
   one that matters: see H1.
4. **The G3 induction.** It is sound (see above), on two conditions: H5, and G3's roots covering every project module
   the audited roots import, which they do.
5. **The verify_inputs regex.** It is not a general Lean parser (its comment strip does not nest). On the md5-pinned
   BoundaryV2 it yields exactly the 28 names, which is all counted mode needs.

### Before counted runs

H1, plus H2–H5, then a new HARNESS_MANIFEST pinned in the KT, then dry3 over the challenge-named roots after Phase 2b
passing end to end, then bb's delta review, then the user's approval.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add5_9797944a.md.

---

## Addendum 6: harness v3.1 (H1–H5) and dry2b, 2026-10-24 about 15:35 EDT

*AI review by bb, NOT an operator read-back.* This is lead work. The user approved the fix plan through bb; counted runs
are NOT approved. bb checked it by itself: it read the changed code and ran new evasion fixtures against static_gate
v3.1 in scratch. Nothing was run in Lean, and nothing in the internal tree was written.

**Inputs.**

| file | md5 | check |
|---|---|---|
| KT_EHC1_v2.md | `8b9e2f1d` | the diff from `2212544d` is a status line plus the v3.1 block, verbatim (KT_item5_H1H5.md `9f602ff1`) |
| HARNESS_MANIFEST.json | `ac51a1aa` | 13 files, all md5s match |
| run_kt.sh | `f941c9b8` | — |
| specs_frozen3/MANIFEST.json | `1e474030` | — |

**Verdict.**
- **RESOLVED:** H2, H3, H4 and H5.
- **H1 is closed for the present tree, by the backstop's instance-name pinning,** but the gate-level H1 rules claim
  more than they enforce (H1-r1 to H1-r3, below).
- **dry2b PASSED end to end.** Its run_kt.log (`313cd6f9`) shows, under run_kt `f941c9b8`:
  - INPUTS VERIFIED (13 harness files);
  - GATE PASS;
  - EXT CHECK PASS (111 oleans);
  - G3 111/111;
  - 29/29 `ok=True` with POSTCHECK PASS;
  - "reverify over 111 oleans: 0 changed, 0 new", OLEANS UNCHANGED;
  - `KT AUDIT PASS`.

  This is the first full pass of the pipeline. It is a dry run over the dOf-form roots, NOT COUNTED.
- **KT rev 5:** after the H1-r fixes, which are small, re-pin the harness. Then Phase 2b, dry3, bb's delta review and the
  user's approval for counted runs.

### What bb verified

- **H2.** bb's fixtures `_root_.IO.Process.exit` and `Nat.unsafeThing` FAIL ("denied identifier component"), and
  `_root_.Nat.succ` passes.
- **H3.** `unif_hint` is in DENY_WORDS.
- **H4.** run_kt.sh aborts after each stage: gate, then extension check, then G3, then the audits (`abort` exits the
  script). The order is right. G3 compiles sources, so the gate must come first. The compiles import project oleans,
  whose initializers run, so the extension check must come before G3. The EXIT trap writes DONE on every path.
- **H5.** reverify_oleans.py runs after the audits; dry2b shows 0 changed and 0 new.
- **H1, backstop.** The decoded instanceExtension names must EQUAL ext/inst_allow_v1.json. That is 9 names, all in
  vendored CN1/HCN modules; the solution has none today. So any new instance fails, in either tree.

### H1-r1 (medium). The sorry ban misses the sorry-equivalents `sorryAx` and `lcProof`

bb's fixtures `instance decP (n : Nat) : Decidable (P n) := if h : n = 0 then isTrue (sorryAx _) else isFalse (sorryAx _)`,
the same with `lcProof` (a core axiom that proves any proposition), and theorems `: 1 = 2 := sorryAx _` and
`:= lcProof`, all gave **GATE PASS**.

- For theorems in a root's closure, the closure-axiom check and Comparator still catch them.
- For instances, which are outside every closure, the gate's claim "sorry denied, so Decidable instances are honest"
  does not hold.

Today only the backstop's name pinning stops this. A future inst_allow change, or a changed body behind a pinned name
(see H1-r3), would rest on the gate.

**Fix:**
- Deny `sorryAx` and `lcProof` as words and as identifier components.
- Better, check semantically: put every pinned instance constant into its own audit spec whose axioms must be exactly the
  standard three. That catches every sorry-equivalent.
- Add both fixtures as gate controls.

### H1-r2 (low). An `abbrev` counts as a "project head"

An `abbrev` is reducible, and instance discrimination-tree keys unfold reducible heads. So `abbrev MyEq (a b : Nat) :
Prop := a = b` plus `instance … : Decidable (MyEq a b)` can serve queries for `Decidable (a = b)` on Nat. bb's fixture
passes the gate. Fix: accept only def, structure, inductive and class as heads, not abbrev, and add a control.

### H1-r3 (low-medium). Vendored instances are pinned by header only, and vendored sources are not verified in the run

VENDORED_INSTANCES pins the md5 of the declaration text up to `:=`, so the bodies are not pinned. No stage of run_kt.sh
checks the vendored CN1/HCN sources against vendor_md5s.txt (the v1.2.0 identity). A changed vendored body using
`lcProof` would pass the gate (header unchanged), the backstop (name unchanged) and G3 (which recompiles the changed
source).

The nine pinned instances are all on project predicates, which the audit script never queries, so there is no path to
the audit's own logic today. Still, the identity the KT relies on is unchecked.

**Fix:** have verify_inputs.py require every vendored source (CN1, HCN, HCNChallenges) to equal vendor_md5s.txt, with
that file's md5 pinned in the KT.

**Standing rule.** Any change to inst_allow_v1.json, for example by Phase 2b, comes to bb with each new instance's full
declaration and body.

### The new queue item

ehc1/h1000/BLOCK_SIEVE_STATEMENTS.md, the h ≤ 1000 block-sieve statement plan, is noted. bb will review it as
a separate item.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add6_77ff02c7.md.

---

## Addendum 7: harness v3.2 (H1-r1 to H1-r3) and dry2c, 2026-10-24 about 18:57 EDT

*AI review by bb, NOT an operator read-back.* This is lead work within the H1 fix plan the user approved; counted runs
are NOT approved. bb checked it by itself, with no Lean run.

**Inputs.**

| file | md5 | check |
|---|---|---|
| KT_EHC1_v2.md | `aa243e7c` | the diff from `8b9e2f1d` is a status line plus the v3.2 block, verbatim (KT_item5_H1r.md `34612c93`) |
| HARNESS_MANIFEST.json | `99bb3545` | 14 files, all md5s match |
| run_kt.sh | `cbdc1d88` | equal in the manifest, the KT table and dry2c's log |
| specs_frozen4/MANIFEST.json | `ce8f45f3` | 60 files, including INSTANCES.spec.json |

**Verdict.** H1-r1, H1-r2 and H1-r3 are RESOLVED. dry2c PASSED end to end. The harness is ready in design.

Counted runs still need:
1. Phase 2b, the challenge-named roots;
2. dry3, run in counted-mode configuration (`--challenge BoundaryV2 fc55db12`), so that the ROOTS = 28 theorem names path
   is exercised end to end;
3. bb's delta review of the Phase 2b specs, the frozen sets and any inst_allow change, with full bodies;
4. the user's approval.

### What bb verified

- **All of bb's earlier bypass fixtures now FAIL static_gate v3.2:**
  - `sorryAx` and `lcProof`, in instances and in theorems ("denied word" and "denied identifier component");
  - the abbrev head ("instance type mentions no constant declared …, head 'MyEq'");
  - `sorry`, with a binder as the proposition head;
  - `Inhabited` ("instance of Inhabited is not allowed");
  - `_root_.IO` and `_root_.Lean`;
  - `unif_hint`.
- **The INSTANCES spec** has the 9 pinned names as targets, with the axioms allowed limited to the standard three, and
  `sorryAx` and `lcProof` absent. It also forbids OAI, PNT+, RK and challenge modules, and has no edges. run_kt.sh runs it
  after G3 and before any root audit, and aborts on failure.
  - The lead's ctl_sorry result is the H1 attack live: the audit script itself aborted on "depends on the 'sorry' axiom",
    because the imported lying String instance was used by the audit's own comparisons. It was caught (ok=false).
  - The lcProof kernel refusal (gate_fixture4/KERNEL_REFUSAL.txt: "uses unsafe declaration") is consistent with lcProof
    being an unsafe axiom. It can only occur in unsafe code, and the gate (`unsafe*`) and the closure audit
    (forbid_unsafe_partial) exclude that.
- **H1-r3.** verify_inputs `--project` checks ext/vendor_md5s_v1.txt (`0dc30f3e`, equal to ehc1/vendor_md5s.txt)
  and rejects unlisted vendored .lean files.
  - bb independently compared all 76 entries with `git show v1.2.0:hcn/formalization/<path>`, and with the current
    files: 76 of 76 identical.
  - The list's md5 changed from `5ca93e9b`, because its header now correctly calls 7486b7ae the tag object, as bb's
    earlier low asked.
- **dry2c** (run_kt.log `f7ced26a`): 76 vendored sources checked; INPUTS VERIFIED; GATE PASS; EXT CHECK PASS (111); G3
  111/111; the INSTANCES audit ok, plus 29 roots ok (30 ok lines) with 29 POSTCHECK PASS; OLEANS UNCHANGED; `KT AUDIT
  PASS`. It ran in dry-run mode over the dOf roots and is NOT COUNTED.

**Standing rule (in the block).** Any inst_allow change comes to bb with full bodies, and is added to
INSTANCES.spec.json.

**Next for bb:** h1000/BLOCK_SIEVE_STATEMENTS.md, a separate item.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add7_24eb19c8.md.

---

## Addendum 8: Phase 2b and harness v3.3 (lake-free Comparator), dry3c in counted mode, 2026-10-25

*AI review by bb, NOT an operator read-back.* This is lead work. bb checked it by itself, read-only; no Lean was run.

**Inputs.** bb computed every md5 with `md5 -q`:
- KT_EHC1_v2.md, `5a5f3344`. Its diff from `aa243e7c` is a status line plus the v3.3 block, verbatim
  (KT_item5_v33.md, `09220492`).
- HARNESS_MANIFEST.json, `7aeb5c32`: 17 files, every md5 matches. It now includes challenge_check.py,
  run_comparator.sh and ext/leanpath_pin.txt (`2fec4d31`).
- run_kt.sh, `1d550c16`. The challenge BoundaryV2.lean is still `fc55db12`.
- specs_ch3/MANIFEST.json, `bb696ba4`; DRY3C_MD5S.txt, `91a06168`.

**Verdict: PASS.** From bb's side, KT-EHC1 v2 rev 5 with harness v3.3 is READY for counted runs. **The counted run
itself still needs the user's explicit approval.** The lows below are not blocking.

### What bb verified

- **The main module.** lean/BoundariesOfClass/Main.lean (`f111c2d8`) is installed as an olean (`2f7093b2`).
  - The bridge is `abs_discr_eq_dOf`, via `ClassNumberFormula.natAbs_discr_eq` and a local `disc_eq_dOf'` proved by
    `rfl`, which avoids CN1.Finite.Bridge (DENY_LOWER).
  - m = 1, 3 are handled by `dOf_le_four_of_eq_one_or_three`.
  - The module declares the 18 missing challenge names. Its helper names do not collide with any challenge name.
- **The statement match.** TypesChallenge.lean imports ONLY the challenge, and TypesSolution.lean ONLY the solution, so
  T1 is respected. Each `#check`s all 28 names under `pp.all`. bb found all 28 in the output: 24 with universe-polymorphic
  `.{u_1}` headers, and the 4 character theorems with `@…` headers. types_challenge.out and types_Solution2.out are
  **byte-identical** (`fb068cda`), and neither mentions sorryAx.
- **The specs and frozen sets.**
  - Counted-mode verify_inputs reports "28 roots (counted mode: roots = challenge theorems)".
  - In specs_ch3, all 17 lower roots share ONE frozen CN1/HCN set of 33 modules, equal to specs_frozen4's (dry1/2c).
  - `duplicate_identical_equal` is frozen per root.
  - inst_allow is unchanged; Main declares no instance.
- **dry3c** (run_kt.log `9f94b8b5`, 10-24 23:16 to 10-25 00:49), in this order:
  - 76 vendored sources verified; INPUTS VERIFIED (17 harness files, 58 spec files, 28 roots, counted mode);
  - GATE PASS (37 solution files);
  - EXT CHECK PASS (112 oleans);
  - G3 112/112 byte-identical;
  - **COMPARATOR PASS.** The comparator log shows "nanoda kernel accepts the solution", "Lean default kernel accepts the
    solution" and "Your solution is okay!";
  - 29 `ok=True` (INSTANCES plus the 28 roots), with 28 POSTCHECK PASS;
  - OLEANS UNCHANGED (112);
  - `KT AUDIT PASS`.
- **The Comparator copy** is [local path] tools]/comparator-nolake.
  - `git diff v4.34.0 --stat` shows only Main.lean (+9/−18) and lean-toolchain.
  - The copy's Main.lean is `e0289c69`, equal to the reviewed Main.lean.nolake. The binary is `2da1112f`.
  - run_comparator.sh refuses an inherited LEAN_PATH or EXTRA_LEAN_PATH; checks the md5s of comparator-nolake,
    lean4export `b8b81a76` and nanoda `f6268f7a`; runs C1 and C4; requires the computed LEAN_PATH to EQUAL the 12-entry
    pin; and runs under `env -i`.
- **The Comparator controls** (ctl3.out). Each fails as required, with its registered message:
  - (b) "statement do not match";
  - (c) with nanoda on, rejected by nanoda and the Lean kernel; with nanoda off, Lean's "declaration type mismatch";
  - (d) "REFUSED (lake-free patch)";
  - (e) C1 REFUSED;
  - (f) "Illegal axiom detected: 'sorryAx'";
  - (g) REFUSED;
  - then `CMP CONTROLS PASS`.

### Lows, not blocking

- **L-a. The copy is not root-owned.** It is owned by [owner]: `.`, `.lake` and `.lake/packages`, as of the 21:44
  build. That contradicts "root-owned" in the report; the ownership hook probably ran after the build. comparator-nolake
  never runs lake, so this does not affect any run. But any REBUILD of the copy must re-check ownership under the STOP
  rule.
- **L-b. The pin-equality branch is untested.** No control exercises the "LEAN_PATH ≠ the pinned list" branch of
  run_comparator.sh; (g) tests only the inherited-environment branch. Add one, for example an extra built package
  directory that makes the computed path differ, to the CMP control suite. That changes no harness file.
- **L-c. One stock test is skipped.** numeric_namespace needs a custom lakefile; record the reason with the stock-test
  results.

### For the counted run, once the user approves

Run exactly `run_kt.sh 7aeb5c32… specs_ch3 bb696ba4… <project> <lakefile md5> <out> BoundaryV2.lean fc55db12…`, with
nothing changed since dry3c. bb then does its KT item 6 replay from bb's own copies of the harness, verified against
these md5s.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add8_be941b00.md.

---

## Addendum 9: the Add.8 lows, and the state just before the counted run, 2026-10-25

*AI review by bb, NOT an operator read-back.* bb checked this by itself, read-only. LOWS_ADD8.md is `4dd67869`.

- **L-a: noted.** The copy was root-owned at build time and the ownership hook reverted it afterwards. There is no
  runtime effect. The rule is recorded: re-check ownership before any rebuild, and STOP if anything is not as required.
- **L-b: DONE.** ctl_pin/result.txt (`fe30a285`) ends with "COMPARATOR REFUSED: LEAN_PATH != the pinned list
  ext/leanpath_pin.txt". The control ran on a scratch copy of the wrapper, with no harness file touched.
- **L-c: recorded.** numeric_namespace needs a multi-module Challenge library and its own lakefile, which the fixture
  runner skips.

**Nothing has changed since dry3c.** bb recomputed every input of the proposed counted command:

| input | md5 now | check |
|---|---|---|
| HARNESS_MANIFEST.json | `7aeb5c32` | all 17 listed files still match |
| specs_ch3/MANIFEST.json | `bb696ba4` | all 58 listed files still match |
| run_kt.sh | `1d550c16` | — |
| BoundaryV2.lean | `fc55db12` | — |
| lakefile.lean | `560fbda3` | equal to dry3c's sources.json entry |

In addition:
- all 113 sources recorded in dry3c/sources.json are unchanged (0 differ);
- all 112 oleans recorded in dry3c/g3/OLEANS.json are unchanged (0 differ).

**The counted command,** `run_kt.sh 7aeb5c32… specs_ch3 bb696ba4… ehc1/lean 560fbda3… <out>
…/BoundaryV2.lean fc55db12…`, matches Add.8. It runs only on the user's explicit approval. bb then does its KT item 6
replay.

The pre-addendum review is kept as REVIEW_EHC1_V2_pre_add9_1a721c82.md.
