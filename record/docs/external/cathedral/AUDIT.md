# Static audit: "The Cathedral" (Zenodo 20803093)

**Record:** "The Cathedral: A Machine-Verified Architecture for the Riemann Hypothesis", Zenodo 20803093, publication date 2026-06-22. Files audited: `cathedral-lean-proofs.tar.gz` (2.36 MB, extracted to `src/`), `cathedral.pdf` (main paper, dated June 18 2026), `cathedral-lean.pdf`, `cathedral-ai.pdf`, `cathedral-frontiers.pdf`, `README.md` (Zenodo) and `src/README.md` (tarball).

**Audit type:** STATIC ONLY. No `lake build`, no Mathlib download, no `#print axioms` run. **"No build" means there has been NO kernel verification on our side of anything in this package.** Every statement below about what a theorem depends on comes from reading `.lean` source text and following `import` lines by hand or script; none of it has been confirmed by Lean's kernel. The package's compile status, the actual `#print axioms` output of its crown theorems, and the absence of elaboration-level tricks are all unverified by us. See "What was and was not checked" at the end.

**Crux, stated up front (for the second reader):**
1. **Is the one axiom literally RH-equivalent, or stronger?** The forward implication axiom ⇒ RH is formalised (`overcancellation_implies_rh`). The backward implication RH ⇒ axiom is **not** formalised anywhere in the package; the only in-Lean "iff" with RH discards the RH hypothesis and cites the axiom (§3.3). Mathematically, Nyman–Beurling/Báez-Duarte gives RH ⇔ d_N → 0, i.e. RH ⇔ inf_v ∫(1 − f_v)² → 0; the Cathedral's axiom asserts the sharper statement that the *specific* vector v = −μ(k)(1 − ln k/ln N) has vᵀG_N v ≤ 1 **exactly** for all large N. RH (via Báez-Duarte) gives at most vᵀGv ≤ 1 + o(1) for some good sequence of vectors, not ≤ 1 for this one. So the honest classification is: **the axiom is at least as strong as RH and not known to be equivalent to it; the package has, at minimum, assumed RH under another name, and possibly assumed more.** Its own text says "This IS the Riemann Hypothesis" and "Any proof that removes this axiom is a proof of the Riemann Hypothesis"; the "equivalent" half of that is asserted, not proved.
2. **Which RH?** Mathlib's `RiemannHypothesis` over Mathlib's `riemannZeta`, not a local definition (§3.1, quoted there). This part is faithful.

**Auditor:** AI session (Claude, the internal tree session e4 worker), 2026-10-15. All work in `external/cathedral/`. Nothing outside that directory touched. `conjecture1_proved = False` throughout; this audit is of the package's claim and makes no RH progress claim of its own.

---

## 1. Inventory

| Item | Value |
|---|---|
| `lean-toolchain` | `leanprover/lean4:v4.29.0` |
| Mathlib rev (`lake-manifest.json`) | `8a178386ffc0f5fef0b77738bb5449d50efeea95` (inputRev `v4.29.0`) |
| PrimeNumberTheoremAnd rev | `d7f9e2bfdcc7e34dfb9328b7494a6d424ff50c96` (inputRev `v4.29.0`) |
| Other deps | PrimeCert, leancert, checkdecls, LeanArchitect, Cli, batteries, plausible, LeanSearchClient, importGraph, proofwidgets, aesop, Qq |
| `.lean` files, total | 659 |
| `.lean` files excluding `archive/` and `Cathedral/Archive/` | 513 |
| Lines, total | 192,743 |
| Lines, excluding archives | 160,024 |
| Lakefile `lean_lib Cathedral` explicit roots | 482 |
| File list | `audit/file_list.txt` |

Per-directory line counts: Physics 87 files / 32,009 lines; Geometry 79 / 26,779; Archive 112 / 25,279; Vasyunin 70 / 20,262; Covariance 36 / 9,762; Assembly 29 / 9,096; Zeta 26 / 8,410; Spectral 18 / 8,036; the rest smaller.

The package's own numbers are inconsistent with each other: the Zenodo README says "504 active Lean files (~158,000 lines)"; `src/README.md` (inside the tarball) says "227 active files, 113 archived, ~60,500 lines (active), 82 custom axioms"; `cathedral.pdf` §6.3 says "~504 active files contain ~118 custom axioms; an additional ~60 axioms reside in archived"; `cathedral-lean.pdf` says "1 substantive on crown, ~92 active total". My counts: 513 non-archive files, 160,024 non-archive lines, **179 `axiom` declarations outside archive directories** (577 including archives).

The front-door file `Cathedral.lean` imports only `Cathedral.Assembly.MainChain` and `Cathedral.Assembly.OracleCascade`; its import closure is 172 Cathedral files.

## 2. Trust-boundary grep

Across all 659 `.lean` files. "raw" = any textual hit; "code" = hit after stripping `--` line comments and nested `/- -/` block comments (heuristic; strings not specially treated). Full file:line lists in `audit/grep_<pattern>.txt`; axiom declaration list in `audit/axiom_decls.txt`.

| pattern | raw | code |
|---|---:|---:|
| `axiom` | 1918 | 577 (= axiom declarations; 179 outside archives) |
| `sorry` | 716 | 63 (33 files; 27 outside archives, see below) |
| `admit` | 1 | 0 |
| `native_decide` | 104 | 89 |
| `decide +kernel` | 0 | 0 |
| `ofReduceBool` | 0 | 0 |
| `implemented_by` | 0 | 0 |
| `extern` (incl. `@[extern`) | 0 | 0 |
| `@[extern` specifically | 0 | 0 |
| `unsafe` | 0 | 0 |
| `opaque` | 23 | 6 (`baezDuarteWitness`, `lambdaMinClass`, `lambdaMinClass_mod`; none on the crown paths) |
| `set_option maxRecDepth` | 1 | 1 |
| `set_option maxHeartbeats` | 90 | 90 |
| `@[simp] axiom` | 0 | 0 |
| `noncomputable axiom` | 0 | 0 |
| claims of `Classical.choice`-freeness | none found | — |

On the last row: grepping code and all four PDFs for "choice-free", "without choice", "no Classical.choice", "constructiv" finds **no claim that any theorem avoids `Classical.choice`**. The package lists `[propext, Classical.choice, Quot.sound]` as the kernel-axiom footprint of every crown theorem (`Axioms.lean`, `MainChain.lean`, cathedral.pdf line 162, cathedral-lean.pdf §2.2). `cathedral-lean.pdf` §2.3 says only that the converse is "partially constructive: the bound d²_N ≥ δ > 0 is computed explicitly given ρ; only the existential over ρ in ¬RH is non-constructive", which is a remark about proof shape, not a choice-freeness claim. The code-level hits for "constructive" are all the physics sense (constructive interference) or informal docstring language.

Non-archive `sorry` (code) by file: `PNT/UnconditionalMertens.lean` 4; `ZeroAxiom/TaperedAbel.lean` 3; `Compute/BaseCaseCertificates.lean` 3; `PNT/Bridge.lean` 2; `Geometry/Bounds/BaselBridge.lean` 2; `Covariance/CovarianceAbel.lean` 2; **`Assembly/DirectMellinBound.lean` 2** (lines 135, 375, both in theorems the file itself labels "ZERO consumers"); one each in `Structural/PrimeFractal.lean` (line 701, inside a `def` via `Classical.choose (sorry : ...)`), `Structural/CholeskyDecrement.lean`, `Physics/Bridges/DedekindReciprocity.lean`, `Geometry/GlassBox/GlassBox2Graduation.lean`, `Geometry/Fiber/DragonfruitNegativity.lean`, `Geometry/Bounds/FiniteBaseCaseVerification.lean`, `Geometry/Bernoulli/BernoulliCrown.lean`, `F1/HodgeQuadForm.lean`, `Covariance/EulerProduct.lean`, `Covariance/AbelCovarianceBound.lean`, `Assembly/QualitativeForward.lean`.

`native_decide` (89 code hits) is concentrated in `Physics/GaugeTheory/*` (34), `Physics/GramWiring/DiagonalBound.lean` (14), `Robin/BaseCases.lean` (10), `Vasyunin/Witness.lean` (5), `Defs.lean` (5, Liouville-function values `liouville_one` etc.). Only `Defs.lean`'s five appear inside the converse's import closure; they are small Liouville evaluations, not used by the converse theorem.

Axiom declarations outside archives by directory: Physics 33, Geometry 26, Assembly 23, Compute 20, Spectral 18, MellinBridge 14, Vasyunin 12, Covariance 7, Sieve 6, F1 4, Zeta 3, PNT 3, IntegralBasis 3, Structural 2, Robin 2, Wall.lean 1, NymanBeurling 1, NumberTheory 1.

## 3. The crown path

### 3.1 Which "RH"?

`RiemannHypothesis` is **not** defined anywhere in the package (no `def RiemannHypothesis` hit). `Cathedral/Defs.lean` imports `Mathlib.NumberTheory.LSeries.RiemannZeta`, so the symbol is Mathlib's:

```lean
[Code from the Cathedral Lean source (no licence file found) (2 lines), omitted from this copy; the surrounding text names the file and lines]
```

(quoted from a local Mathlib copy at a later rev; the definition has been stable). The RH statement is therefore the standard one, over Mathlib's `riemannZeta`. This is the one part of the headline I would call fully faithful.

The Nyman–Beurling side uses the locally defined Báez-Duarte basis (`Cathedral/NymanBeurling/BDMellin.lean:51`):

```lean
[Code from the Cathedral Lean source (no licence file found) (2 lines), omitted from this copy; the surrounding text names the file and lines]
```

i.e. f(x) = Σ_{k=1}^{N-1} w_k {1/(kx)}. The "d² → 0" predicate used throughout is

```lean
[Code from the Cathedral Lean source (no licence file found) (2 lines), omitted from this copy; the surrounding text names the file and lines]
```

This is a faithful rendering of "the Báez-Duarte distance d_N → 0" (with the basis indexed from k=1, which includes the constant-type function {1/x}; Báez-Duarte's criterion is for the span of {1/(kx)}, k ≥ 1, so this is fine).

### 3.2 The headline theorems (verbatim)

**(A) Analytic Crown**, `Cathedral/Assembly/MainChain.lean`:

```lean
[Code from the Cathedral Lean source (no licence file found) (5 lines), omitted from this copy; the surrounding text names the file and lines]
```

**(B) Oracle Crown**, `Cathedral/Compute/OracleCertificates.lean:176` and `Cathedral/Assembly/OracleCascade.lean`:

```lean
[Code from the Cathedral Lean source (no licence file found) (6 lines), omitted from this copy; the surrounding text names the file and lines]
```

**(C) Wall / Fermionic Crown** (the paper's "primary export"), `Cathedral/Geometry/Wall/VacuumStability.lean:239`, `Cathedral/Assembly/GramCrown.lean:119`, `Cathedral/Geometry/SUSY/FermionicLowerBoundGraduation.lean:110`:

```lean
[Code from the Cathedral Lean source (no licence file found) (10 lines), omitted from this copy; the surrounding text names the file and lines]
```

Also `rh_from_margin : RiemannHypothesis` (`Assembly/MarginCertificate.lean:252`) from `axiom asymptotic_margin_certificate`, and `riemann_hypothesis_from_gram_direct` / `_subseq` from `axiom gram_form_upper_bound_direct` / `_subseq`.

Note: (B) and (C) have **no hypotheses**. They are theorems of type `RiemannHypothesis` whose entire content sits in the axioms they cite.

### 3.3 The "one axiom", verbatim

`Cathedral/Wall.lean`:

```lean
[Code from the Cathedral Lean source (no licence file found) (4 lines), omitted from this copy; the surrounding text names the file and lines]
```

Here `logCutoffWitness N` is the vector v_k = −μ(k)(1 − ln k / ln N), k = 1..N−1 (Möbius with a log taper), and `vasyuninGramMatrix N` is the Gram matrix G_{jk} = ∫₀¹ {1/(jx)}{1/(kx)} dx via Vasyunin's cotangent formula. In plain terms the axiom asserts: **for all sufficiently large N, the Báez-Duarte quadratic form vᵀG_N v, evaluated at the specific Möbius log-taper vector, is at most 1.**

Is this RH restated? The package itself says so, in the same file:

> "AXIOM. This IS the Riemann Hypothesis, stated in the language of Vasyunin Gram forms and BD Möbius weights."

and

> "**Backward** (RH → Wall): This IS the claim that RH implies the Möbius function overcancels in the Vasyunin inner product. Proving this would require complex-analytic machinery ... that essentially reconstructs the RH content. The Wall is the Wall. It cannot be graduated further. It can only be **proved**."

Mathematically: by the proved identity ∫₀¹(1 − f_v)² = 1 − 2bᵀv + vᵀGv and the PNT fact bᵀv → 1, the axiom (vᵀGv ≤ 1 eventually) gives d_N² → 0, hence RH by Nyman–Beurling–Báez-Duarte. So the axiom **implies RH** (this is what `overcancellation_implies_rh` formalises). The converse (RH ⇒ vᵀGv ≤ 1 eventually for *this specific* v) is **not** proved in the package, and is not a known theorem: Báez-Duarte's theorem gives, under RH, that *some* sequence of coefficient vectors achieves d_N → 0; it does not say the log-taper Möbius vector achieves vᵀGv ≤ 1 exactly (as opposed to ≤ 1 + o(1)). So the axiom is **at least as strong as RH** and plausibly strictly stronger. The paper's "equivalent to RH" (cathedral.pdf §2.3, "Theorem 1.3") is asserted, not formalised: the only in-Lean "iff" with RH on the right, `witness_covariance_decay_iff_rh` (`Vasyunin/Proof/WitnessConditional.lean:151`), proves its RH ⇒ ... direction by

```lean
[Code from the Cathedral Lean source (no licence file found) (2 lines), omitted from this copy; the surrounding text names the file and lines]
```

i.e. it discards the RH hypothesis and cites a theorem that rests on `axiom gram_form_upper_bound` (≡ the Wall with slack K/ln N). The backward direction is the axiom, not a proof.

The `cathedral.pdf` abstract and §2.1 name the crown axiom `fermionic_overcancellation` (`fermionicSector N ≥ bosonicExcess N`). In the shipped code (`FermionicLowerBoundGraduation.lean:69`) that is a **theorem** derived from `overcancellation_axiom`; the paper's "Step 1 ... Axiom" row is out of date relative to the tarball, which consolidated everything onto `overcancellation_axiom` on June 4 (`Wall.lean`, `Audit/AxiomTrace.lean`).

### 3.4 Tracing crown (A): `nyman_beurling_equivalence`

The forward direction `baez_duarte_forward : RiemannHypothesis → d² → 0` is a theorem (not an axiom, despite `src/README.md` and `Axioms.lean` saying `#print axioms` shows `[baez_duarte_forward, propext, Classical.choice, Quot.sound]` — that output is stale and cannot be current, since a theorem cannot appear in its own `#print axioms`). Its proof chain, each link read in source:

1. `baez_duarte_forward` (`MainChain.lean`) ← `rh_l2_decay_clean hRH` + `log_grows_unboundedly`.
2. `rh_l2_decay_clean (_hRH : RiemannHypothesis)` (`Assembly/DirectMellinBound.lean:109`) — **the RH hypothesis is unused** (underscore-prefixed, discarded). Body: `obtain ... := l2_decay_existential`.
3. `l2_decay_existential` ← `bd_witness_l2_error_decay_proved` (`NymanBeurling/WitnessDecayProved.lean:112`).
4. `bd_witness_l2_error_decay_proved` ← `log_cutoff_witness_bound` (`Vasyunin/Proof/WitnessAsymptotics.lean`).
5. `log_cutoff_witness_bound` ← `witness_covariance_decay` = `discrete_riemann_hypothesis` (same file, line 138):
   ```lean
[Code from the Cathedral Lean source (no licence file found) (3 lines), omitted from this copy; the surrounding text names the file and lines]
   ```
6. `witness_covariance_decay_from_gram_bound` (`Vasyunin/Proof/GramBoundReduction.lean:138`) — its body opens by obtaining the bound from `gram_form_upper_bound`.

So the forward direction rests on two **axioms**:

```lean
[Code from the Cathedral Lean source (no licence file found) (10 lines), omitted from this copy; the surrounding text names the file and lines]
```

plus the PNT-bridge axioms `pnt_mu_log_sq_div_k` (`PNT/AbelMean.lean:142`) and `frac_error_isLittleO` (`PNT/LogBridge.lean:146`).

Two consequences:

* Because step 2 discards RH, the same axioms prove `d² → 0` outright, and then `nyman_beurling_converse` gives `RiemannHypothesis` with no hypothesis. The "equivalence" theorem is therefore not a conditional equivalence; its axiom set already entails RH. The package acknowledges `gram_form_upper_bound` is "≡ RH" (`WitnessAsymptotics.lean`: "THE SOLE RH-LEVEL AXIOM OF THE CATHEDRAL ... EQUIVALENT to the Riemann Hypothesis").
* `mertens_34_unconditional` is labelled "**PNT-LEVEL AXIOM (unconditional, does NOT require RH)** ... a classical consequence of the Prime Number Theorem (de la Vallée-Poussin, 1899)" and the docstring adds "PNT gives O(x · exp(−c·(log x)^{1/10})) which is much stronger". **This is a mathematical error.** M(x) = O(x^{3/4}) is not a known theorem; by the standard result the package cites (Titchmarsh, Thm 14.25), M(x) = O(x^{θ+ε}) for some θ < 1 forces ζ(s) ≠ 0 for Re s > θ, so this axiom implies a zero-free half-plane Re s > 3/4, which is open (the best current Lean-formalised zero-free region known to this team is Re s > 7/8, and even classical results do not reach 3/4). Also x·exp(−c(log x)^{1/10}) is x^{1−o(1)}, i.e. *weaker* than x^{3/4}, not stronger. The paper (cathedral.pdf §2.3, §16.1) repeats the "unconditional PNT consequence" characterisation. This axiom sits on the import chain of `nyman_beurling_equivalence` and of every "cascade" theorem in `OracleCascade.lean`.

File-level import-closure of `MainChain.lean` (165 Cathedral files; `audit/import_closure.txt`) contains 11 axiom declarations: `gram_form_upper_bound`, `mertens_34_unconditional`, `pnt_mu_log_sq_div_k`, `frac_error_isLittleO`, `covariance_bound_from_mertens_34` (self-labelled "MATHEMATICALLY FALSE under Mertens x^{3/4} alone", `Covariance/GramFormProof.lean:42-57`), `rh_implies_mertens_bound`, `bd_witness_l2_error_decay`, `gram_eigenvalue_polynomial_scaling`, `spectral_concentration`, `liouville_delocalization`, `rh_zeta_lower_bound_from_zero_counting`. The file-level closure over-approximates declaration-level dependence; only the first four are on the traced proof chain. But the presence in the loaded environment of an axiom its own docstring calls mathematically false is a trust problem independent of whether the crown theorem cites it.

### 3.5 Tracing crown (B): `rh_from_oracle` / `oracle_crown`

`Cathedral/Compute/OracleCertificates.lean`:

```lean
[Code from the Cathedral Lean source (no licence file found) (15 lines), omitted from this copy; the surrounding text names the file and lines]
```

The nine individual `axiom oracle_N2 ... oracle_N55440` are declared but **not used** by `rh_from_oracle`; the dispatch axiom `oracle_certificates` is. Because `hcSubseq (n+8) = 55441 + n` and `hcBounds` defaults to `0.99`, this single axiom asserts

> **vᵀG_N v ≤ 0.99 for every integer N ≥ 55441** (and the eight tabulated values below).

That is not a GPU certificate. It is an infinite family of claims, none of which was computed, and it is at least as strong as the Wall axiom (vᵀGv ≤ 1 eventually), hence at least as strong as RH. The paper's description ("a Flyspeck-style conditional certificate from DD-precision GPU computation ... trust reduces to the correctness of open-source Rust code", cathedral.pdf §13, §16.1) does not match the shipped axiom: no finite computation, however trusted, can discharge `oracle_certificates` as written. `rh_from_oracle : RiemannHypothesis` and `oracle_crown : RiemannHypothesis` are RH behind an axiom that already contains RH.

(Statically, the chain `rh_from_certificates → gram_bound_subseq_implies_rh → nb_subseq_convergence_implies_rh → nyman_beurling_converse` is a genuine proof *from the hypothesis* "vᵀGv < 1 along an unbounded sequence"; that hypothesis-form theorem is fine. The problem is solely the axiom supplied to it.)

### 3.6 The converse: `nyman_beurling_converse`

`Cathedral/NymanBeurling/Separation.lean:187`:

```lean
[Code from the Cathedral Lean source (no licence file found) (4 lines), omitted from this copy; the surrounding text names the file and lines]
```

Proof by contrapositive: `rh_neg_gives_critical_strip_zero` (uses Mathlib's `riemannZeta_ne_zero_of_one_le_re` and a local functional-equation argument `zeta_nontrivial_zero_re_pos`) produces a zero ρ with 0 < Re ρ < 1, Re ρ ≠ 1/2; then `zeta_zero_separates = zeta_zero_separates_bd` (`BDMellin.lean:987`) gives δ > 0 with ∫(1 − f_v)² ≥ δ for all N ≥ 2 and all real v. The separation argument: reflect to Re ρ' > 1/2 if needed; the Mellin transform ∫₀¹(1 − f_v)(x) x^{ρ'−1} dx equals 1/ρ' − W/(ρ'−1) with W = Σ v_k/k real ("rank-1"); since Im ρ' ≠ 0 this is bounded away from 0 by t'²/(|ρ'|⁴|ρ'−1|²); Cauchy–Schwarz with ∫₀¹ x^{2σ'−2} dx = 1/(2σ'−1) gives the lower bound. This is a correct and standard-shape argument (it is essentially the easy direction of Nyman–Beurling as presented by Báez-Duarte / Balazard–Saias).

**Basis-family note (comparison with our own Telperion history, from bb):** Cathedral's `bdLinComb` (`NymanBeurling/BDMellin.lean:51`) is Σ_i w_i·{1/((i+1)x)} over `i : Fin (N-1)`, i.e. the family {1/(kx)} for k = 1..N−1 **including k = 1**. It therefore does **not** suffer the 1/2 − (ln 2)² distance floor that Telperion's earlier Báez-Duarte implementation had (fixed in our PR #739), where the constant function on (1/2, 1) could not be reached because the k = 1 term was missing: here {1/x} is present and supplies that constant. So the converse "d² → 0 ⇒ RH" is stated for a genuine Báez-Duarte family whose distance can in principle go to zero; the hypothesis is not vacuously unsatisfiable, and the theorem is non-trivial in content.

Static dependency closure of `Separation.lean`: **24 Cathedral files, 0 axiom declarations**, external imports Mathlib only (no PrimeNumberTheoremAnd). The only trust-boundary hits in the closure are the five `native_decide` Liouville evaluations in `Defs.lean` (unrelated to the converse) and the `sorry` inside `def primeFractalDimension` in `Structural/PrimeFractal.lean:701` (reached only because `Structural/Structural.lean` re-exports it; it is a definition the converse does not reference). The converse claim "zero custom axioms" is **consistent with the static evidence**, with the caveat that this is file-level and un-kernel-checked.

## 4. Optional kernel check (step 4): SKIPPED

No local project has Mathlib at `8a178386ffc0f5fef0b77738bb5449d50efeea95`. The 200+ `lake-manifest.json` files under `~` pin `81a5d257…` (v4.32.0), `d13f23b7…`, `de5ce8a9…`, `0493595e…` or `51e6992e…`. Per instructions, Mathlib was not downloaded and nothing was typechecked. Everything in this document is from reading source, not from the kernel.

## 5. Characterisation

In the lead's (a)/(b)/(c) terms:

* **(a) A restatement of RH behind a differently named axiom** — this is the correct classification for every theorem of type `RiemannHypothesis` in the package: `riemann_hypothesis`, `riemann_hypothesis_from_gram_global`, `rh_from_unified_fermionic`, `rh_from_margin`, `riemann_hypothesis_from_gram_direct/_subseq`, `rh_from_oracle`, `oracle_crown`, `rh_unconditional`. Each is `RH-equivalent-or-stronger axiom → RH`. The package says this itself for the Wall ("This IS the Riemann Hypothesis"), for `gram_form_upper_bound` ("EQUIVALENT to the Riemann Hypothesis"), for `asymptotic_margin_certificate` ("AXIOM STATUS: RH-equivalent"), and for `gram_form_upper_bound_direct` ("This IS the Riemann Hypothesis, reformulated"). The exception in self-description is `oracle_certificates`, which the package presents as a trusted finite computation but which, as written, quantifies over all N ≥ 55441.
* **(b) A genuine conditional reduction to a non-obviously-RH-equivalent statement** — not present. The one candidate, "RH ⇐ vᵀG_N v ≤ 1 eventually for the Möbius log-taper vector", is a reformulation whose forward implication is a two-line consequence of Nyman–Beurling + PNT; the package's own text says any proof of it "is a proof of the Riemann Hypothesis". The package offers no new way to attack the axiom.
* **(c) An unconditional proof claim** — the paper explicitly disclaims it: "We do not resolve this conjecture" (§1); "The formalization is not an unconditional proof of the Riemann Hypothesis" (§16.1). But the Lean exports `rh_unconditional : RiemannHypothesis` and `oracle_crown : RiemannHypothesis` ("This theorem has zero hypotheses — it is an unconditional fact", `OracleCascade.lean`) and the README's "Oracle Crown — 1 computation axiom (`oracle_certificates`, GPU-verified)" read as (c). The gap between the paper's framing and these in-code docstrings is the most misleading aspect of the package.

**On the Nyman–Beurling equivalence specifically:** "RH ⇔ d_N → 0" is Nyman (1950) / Beurling (1955) / Báez-Duarte (2003) for the {1/(kx)} basis. The converse direction "d_N → 0 ⇒ RH" appears to be genuinely formalised here with zero custom axioms (statically). That is a worthwhile formalisation of a known theorem, and nothing more. The forward direction "RH ⇒ d_N → 0" (Báez-Duarte's actual theorem, which needs the Montgomery–Vaughan / Mellin-Plancherel machinery) is **not** formalised: `baez_duarte_forward` is a theorem in name only; its RH hypothesis is discarded and the conclusion is taken from an axiom (`gram_form_upper_bound`) that is itself RH-strength. So the package's "Nyman–Beurling equivalence" is: converse proved, forward assumed. The classical equivalence is not established in Lean here.

Secondary findings worth recording:

1. `mertens_34_unconditional` (|M(x)| ≤ C x^{3/4}) is mislabelled as an unconditional PNT consequence; it implies a zero-free region Re s > 3/4, which is open. It is on the forward chain of `nyman_beurling_equivalence`.
2. `covariance_bound_from_mertens_34` is declared as an `axiom` while its own docstring says it "is MATHEMATICALLY FALSE under Mertens x^{3/4} alone". It is in the import closure of the front door (`Cathedral.lean`), though not on the traced chain.
3. `arithmetic_rh_equivalences` (`Robin/Defs.lean:124`) axiomatises Robin ⇔ RH and Lagarias ⇔ RH (true literature theorems, off-path).
4. 179 non-archive `axiom` declarations total; the "one axiom" count refers to the shortest path only, and the four internal counts (82 / ~92 / ~118 / "one") disagree with each other and with this count.
5. The docstring axiom audits in `MainChain.lean`, `Axioms.lean`, `src/README.md` and `cathedral-lean.pdf` report different `#print axioms` outputs for the same theorem (`[baez_duarte_forward, ...]`; `[R_isLittleO, covariance_bound_from_mertens_34, ...]`; `[R_isLittleO, frac_error_isLittleO, gram_quadratic_form_decay, mu_pnt_alt, ...]`; `[overcancellation_axiom, frac_error_isLittleO, pnt_mu_log_sq_div_k, ...]`). None can be the current output as traced above (`gram_form_upper_bound` and `mertens_34_unconditional` must appear). No `#print axioms` output is shipped as an artefact; every one is a comment.

## 6. The companion claims, in the package's words

Status (cathedral.pdf): abstract — "a Lean 4 formalization—the Cathedral—that reduces the Riemann Hypothesis to one irreducible axiom"; §1 — "We do not resolve this conjecture. Instead, we construct a machine-verified containment vessel: a formal proof that reduces RH to one precisely stated, irreducible postulate"; §2.3 — "Any proof that removes this axiom is a proof of the Riemann Hypothesis. ... Why is the axiom believable? Numerics at every tested N ∈ [10, 20,000] show the margin fermion − bosonExcess ≈ 2.82/log N > 0"; §16.1 — "The formalization is not an unconditional proof of the Riemann Hypothesis. It is a proof that the Riemann Hypothesis is exactly as hard as one well-understood physical inequality (crown path), or as hard as verifying a finite computation (Oracle path)"; §16.2 — "The axiom says: trust the pattern." The last two sentences of §16.1 overstate: the "finite computation" characterisation of the Oracle path is contradicted by the shipped axiom (§3.5 above), and "exactly as hard as" asserts an equivalence not formalised.

Zenodo README: "The proof achieves a zero-`sorry` verification with a one-axiom foundation"; "Axiom Foundation: One axiom (`overcancellation_axiom`, equivalent to RH)"; "zero `sorry` on the crown path".

AI methodology (cathedral-ai.pdf): "a human mathematician collaborated with two large language models—Google DeepMind's Gemini and Anthropic's Claude—to produce a ~158,000-line Lean 4 formalization"; Claude is credited with "Writing and debugging ~158,000 lines of formal proof code (504 active files)", Gemini with "mathematical strategy", the human with "Reading every line of generated Lean code"; §4.1 "AI-Generated Circular Proofs: The most dangerous failure: AI-generated proofs that 'type-checked' but were logically circular"; the Lean compiler is described as "an incorruptible referee". cathedral.pdf acknowledgments: "All proofs are compiler-verified"; "~75 days (March–June 2026)". The code is dense with session-log docstrings, emoji, dated "GRADUATED" banners and physics vocabulary ("fermionic sector", "Ward identity", "SUSY").

Numerical claims: vᵀGv at N = 720/2520/5040/10080/20160/55440 = 0.587/0.645/0.671/0.693/0.712/0.737 ("HPDF-validated", Wall.lean); "d²·ln(N) ≈ 3.08 at N=55,440" (MainChain.lean); "(1 − vᵀGv)·ln N ... 2.876 at 55,440, stabilizing near π" (cathedral.pdf §8.1); "validate the spectral correspondence to 10⁻¹⁷ precision at N = 55,440" (abstract). Note that the sequence vᵀGv = 0.587 → 0.737 is **increasing toward 1** across the tabulated range; the axiom asserts it never exceeds 1. The tables are not evidence for the asymptotic claim beyond "not yet falsified". Several in-code tables are mutually inconsistent (e.g. `GramBoundDirect.lean` gives vᵀGv ≈ 0.95/0.97 at N = 2520/5040 in one docstring and 0.6446/0.6705 in the next; cathedral.pdf §15.4 gives 0.939/0.852 at the same N).

## 7. What was and was not checked

Checked (statically, by reading source): toolchain/manifest; file and line counts; comment-stripped greps for the trust-boundary patterns above; the exact statements of every theorem of type `RiemannHypothesis` or of `↔ RiemannHypothesis` shape outside archives; the proof terms of `nyman_beurling_equivalence`, `baez_duarte_forward`, `rh_l2_decay_clean`, `l2_decay_existential`, `bd_witness_l2_error_decay_proved`, `log_cutoff_witness_bound`, `discrete_riemann_hypothesis`, `witness_covariance_decay_from_gram_bound`, `rh_from_oracle`, `rh_from_certificates`, `gram_subseq_from_certificates`, `oracle_crown`, `rh_unconditional`, `riemann_hypothesis`, `rh_from_unified_fermionic`, `fermionic_overcancellation`, `overcancellation_implies_rh`, `nyman_beurling_converse`, `zeta_zero_separates_bd`, `witness_covariance_decay_iff_rh`, `rh_implies_covariance_decay`; file-level import closures of `MainChain.lean`, `OracleCascade.lean`, `Separation.lean`, `Wall.lean`, `OvercancellationChain.lean`, `Cathedral.lean`, `FermionicLowerBoundGraduation.lean`, `MarginCertificate.lean`, `VacuumStability.lean`, `GramCrown.lean`, with axiom declarations in each (`audit/import_closure.txt`); the PDFs' status language.

Not checked: nothing was compiled or kernel-checked; no `#print axioms` was run; declaration-level dependency (as opposed to file-level import closure) was traced by hand only along the chains named above, so an axiom not listed here could still be reached via a lemma I did not open; whether the package builds at all against Mathlib `8a178386`; whether any proof contains an elaboration-level trick that defeats a static read (none of `implemented_by`/`extern`/`unsafe`/`ofReduceBool` appears anywhere, and `native_decide` appears only off the crown chains, which is reassuring but not conclusive); the GPU/Rust numerics.

## 7a. Second-reader confirmation

bb (second reader, other session) has CONFIRMED this audit on both crux points (axiom is RH-strength-or-stronger with the backward direction unformalised; RH predicate is Mathlib's) and on the `mertens_34_unconditional` characterisation. Confidence on the converse's axiom-freedom remains **medium**, since nothing was kernel-checked on our side. The basis-family note in §3.6 is bb's addition.

## 8. Verdict (plain language)

The Cathedral is a large (160k-line, 513-file) LLM-generated Lean 4 codebase that **does not prove, or make progress on, the Riemann Hypothesis**, and its main paper says so. What it does contain is: (i) a plausibly correct, statically axiom-free formalisation of the easy direction of the Nyman–Beurling–Báez-Duarte criterion (d_N → 0 ⇒ RH) over Mathlib's standard `RiemannHypothesis`, which is a legitimate if modest formalisation result that would need a kernel check to confirm; and (ii) several theorems of type `RiemannHypothesis` each of which is RH deduced from an axiom that is RH-strength or stronger, which the package's own docstrings concede for the Wall axiom ("This IS the Riemann Hypothesis"). The "equivalence" RH ⇔ d_N → 0 is not established: the forward direction discards its RH hypothesis and draws its conclusion from the axiom `gram_form_upper_bound`, so the headline `nyman_beurling_equivalence` is converse-proved, forward-assumed. Two specific claims should be treated as incorrect rather than merely conditional: the "Oracle Crown" axiom `oracle_certificates` is described as a trusted finite GPU computation but as written asserts vᵀGv ≤ 0.99 for every N ≥ 55441, so no computation discharges it; and `mertens_34_unconditional` (|M(x)| ≤ Cx^{3/4}) is labelled an "unconditional consequence of the Prime Number Theorem" when it in fact implies the open zero-free region Re s > 3/4. In our project's terms this package is category (a): RH behind a renamed axiom, with a correctly formalised known converse attached. Classification confidence is high for the axiom structure (read directly in source), medium for the converse's axiom-freedom (static closure only, not kernel-checked).
