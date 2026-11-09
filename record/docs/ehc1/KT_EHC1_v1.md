# KT-EHC1 v1 (DRAFT, for bb's review; not in force)

This is the kill test for EHC-1. EHC-1 is a kernel-checked, explicit, two-sided growth theorem for the class number of an
imaginary quadratic field, with its boundary corollary. The statements are lean/EHCChallenges/Boundary.lean. The route is
SCOPE.md. Drafted by ehc1-o on 2026-10-23, Phase 1.

The draft has no force until bb has reviewed it and the lead or the user has approved it. Each item is a gate: if an
item fails, the round's result is not claimed. Nothing leaves the team without the user's word. This is not RH work, and
conjecture1_proved = False.

Labels are COMPUTED, CITED-READ (file:line) or FROM MEMORY. FROM MEMORY is never load-bearing.

## 0. Statement fidelity

The three theorems in Boundary.lean must say what SCOPE §1 says, and nothing weaker.

- **(a) Vocabulary.** It is CN-1/HCN's: abstract `K`, `Module.finrank ℚ K = 2`, `Squarefree m`, `∃ α, α² = -m`,
  `NumberField.classNumber`.
- **(b) The discriminant.** d is Mathlib's `|(NumberField.discr K : ℝ)|`. This is a deliberate change from CN-1/HCN,
  which have only m: it removes the mod-4 encoding. The bridge |discr K| = dOf m is CN-1's `discr_eq`
  (CN1/Foundations/Discr.lean:56, CITED-READ), used only on the solution side.
- **(c) Implied hypotheses.** There is no `m ∉ {1, 3}` hypothesis, because d ≥ 2981 implies it (d = 4 and d = 3 there).
  The statements are therefore slightly stronger than the brief's. bb checks that this implication holds and is used.
- **(d) Constants.** They are rationals: c1 = 9/50, c2 = 6/5, d0 = 2981, A = (100/9) h. `Real.sqrt` and `Real.log`
  are applied only to quantities ≥ 2981 or ≥ 100/9, so no junk value of `Real.log` on a nonpositive argument is reached.
  bb checks this for (B) at h = 1, where log A = 2.408 and log(2 log A) = 1.572.
- **(e) Monotone form of (B).** (B) is stated for h(K) ≤ h. That implies the "class number exactly h" form.
- **(f) Not vacuous.** For example, m = 5923 (d = 5923, h = 7) satisfies every hypothesis of (L) and (U).
- **(g) Scope sentence.** The "other side of the boundary" sentence is present. No statement claims that fields of class
  number h exist near D(h).
- **(h) Comparator.** The challenge is Mathlib-only and compiles with exactly three `sorry` warnings (Phase 1, done).
  Comparator compares the solution's three theorems against it constant by constant.

## 1. Proof labels

Every analytic input in SCOPE §2–§4 carries one label: PROVED (with file:line in the HCN/CN-1 tree), NEW, NEW (probe) or
CITED (Mathlib). The REPORT keeps the labels.

- Every NEW item must be kernel-checked by the end of Phase 2.
- A NEW (probe) lemma counts only when it has been rebuilt in the EHC tree and has passed item 5.
- No COMPUTED number is load-bearing in Lean. Every numerical fact used is either a rational bracket proved in Lean (π,
  e, √2, √e, e^{-3π/4}, κ) or a polynomial inequality proved by `nlinarith`/`norm_num`.
- `native_decide` is forbidden.

## 2. Calibration

Each part states a reference value, and the outcome that kills.

- **(a) Consistent with the data.** The statements must hold on every known field. COMPUTED (numerics/calib.gp →
  calib.out, PARI qfbclassno): of the 911,876 fundamental discriminants -D with 5 ≤ D ≤ 3·10⁶, none violates (L), (U) or
  (B). The PARI table hmax3.out is complete by Watkins for h ≤ 100, and (B) holds for every h ≤ 100 with a ratio
  D(h) / (max d) between 18.3 (h = 1) and 77.0 (h = 37) over all h ≤ 100 (corrected 2026-10-23 from "18 and 62", which sampled 8 values of h). Kill: any violation stops the round. It would mean a statement bug, not a numerical
  slip.
- **(b) Field-level tampers must be refuted by actual fields.** The statements are true with wide slack. COMPUTED:
  min h log d/√d = 0.7901 over d ≥ 2981 (at m = 5923, h = 7), and max h/(√d log d) = 0.1708 (at m = 3071 = 37·83,
  h = 76). **Doubling c1, to 9/25, is NOT refuted by any field up to 3·10⁶,** and heuristically never will be (FROM MEMORY: L(1, χ) ≫ 1/log log d under GRH). The brief's
  example therefore does not work as stated, and the controls use larger tampers:
  - (L) with c1' = 4/5 is refuted by m = 5923, since 0.8 √5923 / log 5923 = 7.088 > 7. In total, 151 fields with
    d ≥ 2981 have h log d/√d < 1.
  - (U) with c2' = 1/6 is refuted by m = 3071, since √3071 log 3071 / 6 = 74.16 < 76. 3,870 fields refute c2' = c2/10.
  - (B) with D'(h) = 150 h² is refuted by m = 1,856,563 (h = 100), since 1,856,563 > 1,500,000.

  Each tamper is written as a Mathlib-only challenge variant in EHCNegControls/Tamper. It must be disproved in Lean by
  exhibiting the field, if that is cheap, or at least shown false by the PARI certificate. bb decides which is required.
  Kill: a tamper that no actual field refutes is reported as such, and is not dressed up as a control.
- **(c) Proof-tightness controls** (the analogue of THEOREM_A's 1/11). Each tampered constant is TRUE as a statement but
  NOT provable by this route at d0. Replacing it inside the solution's numerics must make the build FAIL at the named
  bracket lemma:
  - c1' = 37/200: at L = 8 the Lean-form right side is 12.1001, against a left side of 11.9976 (numerics §5).
  - c2' = 23/20: the Lean-form bound at L = 8 is 1.1597 > 1.15.
  - d0' = 2980: log 2980 = 7.99968 < 8, so σ = 1 - 1/log d < 7/8, and OpenAI's theorem does not apply. The failure must
    occur at the 7/8 hypothesis of `LFunction_ofReal_re_pos_of_seven_eighths_lt_of_isQuadratic`.

  Kill: if any of the three builds, the numerics or the 7/8 use are not load-bearing as claimed, and the round stops.
- **(d) Mid-range consistency** with the lead's Theorem A (COMPUTED, crossover.out). D(h) is below Corollary A2's cutoff
  for h ≥ 44 and above it for h ≤ 43. Both lie above the PARI truth. This is a sanity check only, since A2 is not in Lean.

## 3. No circularity

The constant closure of the three solution theorems must contain none of the following:
- any constant of CN1.Finite.Witnesses*, CN1.Finite.Elementary, CN1.Finite.SplitPrime, HCN.Finite.*, HCN.Assembly.Range,
  CN1.Main or HCN.Main;
- `CN1.Finite.classNumber_eq_one_of_mem_nine` (CN1/Finite/Converse.lean:160). Its module is imported through HCN's
  ClassPartition for the Minkowski lemma at :31;
- any theorem whose statement mentions `classNumber K = 1`, `classNumber K ≤ 2` or an explicit radicand set;
- any `decide` over a class-number table.

No challenge module (EHCChallenges, HCNChallenges, CN1Challenges) may be imported by a solution module. This is the T1
hazard: never import a challenge module and its solution together.

The check is closure-based: we walk the constants of the final theorems, not the import graph, and the whole output is
matched. Kill: any hit.

## 4. OpenAI's 7/8 theorem only at real points

- Within (L)'s closure, the only OAI constant referenced by a non-OAI constant is
  `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`. Every other OAI constant in the closure must lie in
  that theorem's own closure. The theorem is referenced only by `CN1.LFunction_ofReal_re_pos_of_seven_eighths_lt`
  (CN1/Assembly/Positivity.lean:152), where it is applied at `s = (t : ℂ)` with t real (CITED-READ, :161). The check
  computes the set of (referrer, OAI constant) edges that cross from non-OAI to OAI, and that set must be exactly this
  one edge.
- **(U)'s closure contains no OAI constant at all.** (U) uses Re s > 1 only.
- (B) inherits (L)'s single use.

Kill: an OAI constant anywhere else, or any OAI constant in (U).

## 5. Closure audit and Comparator

- **Closure.** A closure walk over the three final theorems (not `#print axioms` alone, which reads the module cache) must
  find exactly [propext, Classical.choice, Quot.sound], with the whole output matched. It must also find no `sorryAx`,
  `Lean.ofReduceBool`, `Lean.trustCompiler`, `implemented_by` or `extern`, and no `debug.skipKernelTC` in any EHC source,
  checked by grep as supporting evidence.
- **Comparator.** It runs against Boundary.lean under the Lean kernel and under nanoda, with a pinned toolchain
  (v4.34.1, Mathlib d13f23b) and the landrun shim as in HCN. Both must PASS.
- **Negative controls must FAIL.**
  - A solution through a non-permitted axiom, and a solution with `sorry`.
  - The tampered challenges of 2(b): Comparator must reject a solution file whose statement differs from them.
  - The tightness controls of 2(c): the build must fail.

Kill: any PASS of a negative control, or any FAIL of the real run.

## 6. Independent replay (bb)

bb rebuilds the EHC tree from the md5-listed sources in a fresh copy. bb reruns Comparator under both kernels and the
closure walk, and reruns numerics/ehc1_constants.py and calib.gp. bb independently re-derives the two constants (L) at
L = 8 and (U) at L = 8 from SCOPE §2.5 and §3, by their own derivation and not by reading ours. An AI read-back stands
for an operator read-back under the 2026-10-12 rule. It is never done under the user's identity, and the building
session never audits itself.

Kill: any mismatch that is not explained in writing.

## 7. Governance

- No pushes, PRs, posts, Zenodo, or contact with anyone outside the team without the user's word.
- Nothing is modified in [local path] or hcn/lean.
- Lean runs only via `ARDA_LEAN_SLOTS=1 leanlock`. There is no `lake update`, and no git stash.
- Free disk space is checked before every build, and we STOP below 40 GB.
- md5s are computed with `md5 -q` before they are quoted.
- Attribution in every artefact: OpenAI's 7/8 theorem (openai/math); LemmaLab's class-sum extension in Tao's thread; the
  lead's Theorem A.
- The REPORT says plainly what is and is not proved. In particular, (U) is weaker than the classical bound, and nothing is
  claimed about the existence of fields near D(h).
- conjecture1_proved = False.

## STOP rule

Stop work and report to the lead, without patching around the problem, on any of these:
- (i) an item 0–5 kill;
- (ii) a Lean numeric bracket that cannot reach c1 = 9/50 or c2 = 6/5 at L = 8. **Changing a constant changes the
  statement, and that goes back to bb before any further build;**
- (iii) any need to modify the HCN tree, [local path], or the Comparator configuration;
- (iv) a PARI or Lean fact contradicting SCOPE's mathematics, such as a bracket in numerics §1 failing;
- (v) disk space below 40 GB, a permission prompt, or a stalled build.

A STOP is reported with the failing item, the evidence (log path and md5), and a proposed remedy that is not applied.
