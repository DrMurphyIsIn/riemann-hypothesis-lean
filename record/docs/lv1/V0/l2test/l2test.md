# V0e: the l^2 test of MathCollab.Density.large_values (zeta-density-39-over-17-lean, ee2a8a32)

Track V0e of round LV-1 (lead: [session id]). Written 2026-10-18 by the V0e agent (an AI; this is
AI work, not an operator read-back). Unreviewed until bb records it. conjecture1_proved = False; nothing here is
progress on RH (a large-value theorem bounds a count, never N(sigma, T) = 0). Governance (PLAN.md Addendum 1 section D):
no contact with the external author, nothing public, every statement is about the artefact at commit
ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0 and never about its author. The repository is AGPL-3.0-only for new material;
the modified copy made here lives at lv1/V0/l2test/repo and nowhere else, and is never to be published.
Nothing under lv1/V0/build/ was modified (git status of V0b's copy: 0 lines, checked after every step).

Read first: lv1/V0/mathread/mathread.md (V0d, b32f3a49; section 1.6 is the flag tested here),
[auditor's tree]/review_lv1/V0d/REVIEW_V0d.md (bb's record, with the task and the DECISION TABLE fixed in advance),
lv1/V0/build/verify.md (V0b: build protocol, pins, sandbox, tools).

Labels. PROVED = the Lean kernel accepted it here (lake build + `#print axioms`), or exact Fraction arithmetic in
exponents_l2.py (output exponents_l2.out, 54 checks, 0 fails). COMPUTED = produced by a tool run here (hashes, logs,
timings). CITED-READ = read at the stated page/line in a file in lit/ or in the repository copy. FROM MEMORY = not
re-read today; nothing load-bearing rests on it alone.

## 0. Outcome in one paragraph

(a) COMPILES. In a sandboxed copy of the repository at ee2a8a32, the hypothesis of `norm_sum_mul_sq_le`
(ComparisonAlgebra.lean:46) was changed from `∀ n ∈ S, ‖a n‖ ≤ 1` to the l^2 form `∑ n ∈ S, ‖a n‖^2 ≤ S.card`,
the lemma was re-proved under it (Cauchy-Schwarz), and the weakened hypothesis was propagated through every
statement in the cone of `large_values` that mentions the coefficients: `detecting_insertion_bound`,
`comparison_extension_bound`, `uniform_comparison`, the structure field `LargeValueData.coefficients`,
`detectingPolynomial_norm_le` (re-proved: V ≤ N survives under l^2 by Cauchy-Schwarz against 1), and the statement of
`large_values` itself, which now assumes `∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ N`. No other proof in the cone needed any
change: the four lemmas that consume `d.coefficients` (BootstrapShell.lean:38, LargeValuesOptimization.lean:31,
LargeValueDefinitions.lean:69, LargeValues.lean:94) compile unchanged because they only pass the field through. The
four callers of `large_values` above the cone (IndexedZeroLargeValues, ZeroLargeValues, Stronger/ShortZeroCount,
GuthMaynard/Improvement/ClassicalLargeValues) were kept compiling by inserting a one-line l^infinity-to-l^2 conversion
(`coefficients_l2_of_bounded`, new). The full six-target build (`lake build MathCollab GuthMaynard WeylPort Solution
VerificationStatements Challenge`, the same command V0b ran) completed with EXIT=0, 437 modules rebuilt, 0 errors,
in 246 s wall, network denied; `#print axioms` on the modified `large_values`, on `uniform_comparison`, on
`zeta_density_bound`, on `classical_large_values` and on the 39/17 theorem `global_density_uniform` is exactly
[propext, Classical.choice, Quot.sound] (logs/axioms_l2.log); the l^2 statement was then replayed by Comparator + nanoda, positive accepted and tampered control rejected at the statement comparison (section 2.5). So V0d's reading is confirmed by the kernel: the proof
uses |a_n| ≤ 1 only through norm_sum_mul_sq_le and detectingPolynomial_norm_le, both of which hold under l^2.
(b) NO IN-RANGE l^2 COUNTEREXAMPLE FOUND. Bourgain's 1990/91 "short sums" construction (lit/Bourgain_M_90_31.pdf,
section 2, pp. 3-4, read with formulas) is a single block a_n = 1 on N ≤ n ≤ N+k, valid for T k^2/N^2 = o(1); in l^2
normalisation (sum |a_n|^2 = N, V = sqrt(Nk) = N^sigma, T = N^tau) it gives |W| = N^{tau+1-2 sigma} exactly for
tau ≤ 4 - 4 sigma, which is < 1 for every sigma > 3/4, so it never enters the theorem's range tau ≥ 1; at the corner
(3/4, 1) it equals (R)'s 1/2 (PROVED). The later counterexamples I could READ (Bourgain 1993 J. Anal. Math. via its
zbMATH review, the Kakeya-type constructions in Bourgain 1991 section 5) concern the N^epsilon / log factors in
Montgomery's MODIFIED l^infinity conjecture, not an l^2 family beating a bound of shape N^2/V^2 + N^3 sqrt(T)/V^4.
Enflo-Gurariy-Seoane-Sepulveda, J. Funct. Anal. 267 (2014) 1241-1255 (lit/EGS_JFA_2014.pdf, read in full, formulas
from the page images) contains two l^2-normalised families: Theorem 2.2 is Bourgain's block again (k = N^{1/p}, p > 2,
so sigma = 1/2 + 1/(2p) < 3/4, with the same validity edge tau <= 4 - 4 sigma), and Theorem 2.5's "supershort" family
(N = k^{dM}, block of length k, lobes recurring with periods 2 pi m! N^m up to height T_M = k^{dM^2 + (d-1)M - 1}) has
sigma = 1/2 + 1/(2dM) < 3/4 STRICTLY for every admissible (d, M) (admissibility is dM > M + 1, since k_M = C_M k^{dM-M-1}
must be a positive integer with C_M < 1; the Bourgain corner (3/4, 1, LV = 1/2 = (R)) is only the degenerate limit
(d, M) -> (2, 1)) (PROVED, exact). Neither enters sigma > 3/4. Guth-Maynard's remark (lit/GM.txt l.246-253, l.2562-2566) and Guth's 2025 survey
(section 3.4) confirm that the classical tools (mean value theorem, Halasz-Montgomery, Huxley) are l^2-valid and that
the approximate-geometric-series example is the known l^2 obstruction (CITED-READ). The exact arithmetic (PROVED):
the l^2-known bounds give LV = 2 - 2 sigma exactly for tau ≤ 4 sigma - 2 (bb's FROM-MEMORY claim verified), (R) also
equals 2 - 2 sigma exactly up to tau = 4 sigma - 2 and is strictly below Huxley beyond it, so an l^2 counterexample
would have to live in the window tau ∈ (4 sigma - 2, 3] between (R) and min(MVT, Huxley) (at (13/17, 3/2): between
47/68 and 62/68); the Bourgain block, its restriction to a sub-interval (5 - 6 sigma ≤ 2 - 2 sigma), the l^2-amplified
multi-block family (2 - 2 sigma) and the multi-block-periodic family (≤ 3 - 4 sigma) all stay at or below 2 - 2 sigma
there. DECISION TABLE: branch 2, SETTLED for the literature read (Bourgain 1991 sections 2 and 5, Bourgain 1993 via
review, EGS 2014 Theorems 2.2 and 2.5, Guth-Maynard 2024, Guth 2025): "(a) compiles and (b) finds none"; the l^2 form of
(R) is kernel-checked too and is recorded here as part of the extraordinary claim. A side fact from EGS: their supershort
family does exceed the FORMULA of (R) at (sigma, tau) = (7/12, 5/2) (LV = 2 against 23/12), i.e. the l^2 form of (R) is
false below sigma = 3/4, so the theorem's hypothesis sigma > 3/4 is load-bearing for the l^2 statement, exactly where the
bootstrap needs it (V0d 1.3(f)). It is not a refutation of anything and not a confirmation of the
mathematics beyond the kernel's certificate; the l^2 form is a strictly stronger statement than the one V0b/bb replayed,
and it is far beyond the l^2 record (at (3/4, 3) it claims 3/2 against the l^2-known 5/2).

## 1. Setup [COMPUTED]

Work directory lv1/V0/l2test/: repo/ (the modified copy), scratch/AxiomsL2.lean, sandbox.sb, build_l2.sh,
exponents_l2.py, exponents_l2.out, lit/ (downloaded papers), logs/.

Copy. `cp -Rc lv1/V0/build/repo lv1/V0/l2test/repo` (APFS clonefile: V0b's 11 GB .lake build cache,
including the cache.mathlib.org oleans, is shared copy-on-write, so no network step was needed and no bytes were spent
until files changed). HEAD = ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0, `git status --short | wc -l` = 0 before edits
(logs/copy.log). Disk: 65 GB free before, 59 GB free after everything (the stop rule is 40 GB; never approached).
V0b's own copy was not touched: `git -C lv1/V0/build/repo status --short | wc -l` = 0 at the end.

Sandbox. sandbox.sb (md5 e467e43b) is V0b's v2 profile with the two allowed write subpaths replaced by
the internal tree/lv1/V0/l2test and [temp dir] (TMPDIR exported for every lake command):

    (version 1) (allow default) (deny network*) (deny file-write*)
    (allow file-write* (subpath "the internal tree/lv1/V0/l2test"))
    (allow file-write* (subpath "[temp dir]"))
    (allow file-write* (literal "/dev/null")) (allow file-write* (regex #"^/dev/tty")) (allow file-write* (regex #"^/dev/fd/"))

Self-test before any lake command (logs/sandbox_selftest.log, 19:04:31 UTC): curl https://github.com inside -> exit 6
(DNS denied); curl http://1.1.1.1 inside -> exit 7 (direct IP denied); control outside -> http_code=200; writes inside
the sandbox to ~, to lv1/V0/build, to [scratch directory] and to [temp dir] -> all "Operation not
permitted", file absent afterwards; write to l2test/sandbox_probe_ok and to [temp dir] -> "ok";
`lake --version` / `lean --version` inside -> Lake 5.0.0-src+11acb17, Lean 4.35.0-rc2 commit 11acb17e. Both of bb's
required demonstrations (denied network, denied write outside the work directory) are in the log.

Every lake command ran as `ARDA_LEAN_SLOTS=1 leanlock /usr/bin/sandbox-exec -f sandbox.sb lake ...`
from repo/lean. Builds were polled by grepping the log for a DONE marker; no `pgrep -f`.

## 2. The mechanical test (a)

### 2.1 Where the coefficient hypothesis lives in the cone [CITED-READ, COMPUTED]

`grep -rn 'a n‖ ≤ 1' MathCollab/Density --include='*.lean'` (excluding Stronger/, which is not in the cone) returns
exactly these, all read in full:

    ComparisonAlgebra.lean:47   norm_sum_mul_sq_le        (ha : ∀ n ∈ S, ‖a n‖ ≤ 1)            -- the only consumer: triangle inequality
    ComparisonAlgebra.lean:61   detecting_insertion_bound (ha : ∀ n ∈ Ioc N (2N), ‖a n‖ ≤ 1)    -- passes ha to norm_sum_mul_sq_le (:81-82)
    Comparison.lean:18          comparison_extension_bound                                      -- passes ha to detecting_insertion_bound (:33)
    Comparison.lean:173         uniform_comparison        (hypothesis of the ∀)                 -- passes ha to comparison_extension_bound (:185)
    LargeValueDefinitions.lean:50  structure field LargeValueData.coefficients
    LargeValueDefinitions.lean:56  detectingPolynomial_norm_le (ha) : ‖D‖ ≤ N                   -- the second consumer: triangle inequality
    LargeValues.lean:82         large_values (hypothesis of the ∀), :94 builds the structure with coefficients := ha

and the field is consumed at BootstrapShell.lean:38 and LargeValuesOptimization.lean:31 (both feed `uniform_comparison`)
and LargeValueDefinitions.lean:69 (`height_le_length`, feeds `detectingPolynomial_norm_le`). No other file in the import
closure of MathCollab.Density.LargeValues mentions ‖a n‖, ‖a _‖ or d.a (grep over MathCollab/Density, logs in section 2.2
of this memo are the grep lines themselves). `norm_sum_mul_sq_le` is also the name of two unrelated lemmas in
GuthMaynard/NativeSource/.../ClassicalLargeValues.lean:53 and MathCollab/Density/Stronger/... (different namespaces,
not in the cone, not touched).

Callers of `large_values` above the cone (`grep -rn '\blarge_values\b'`): ZeroLargeValues.lean:33/43,
IndexedZeroLargeValues.lean:33/43, Stronger/ShortZeroCount.lean:34/52, GuthMaynard/Improvement/ClassicalLargeValues.lean:115/148-149.
Each passes an l^infinity hypothesis (`hc`, resp. `source_floor_coefficients hN0.le a ha`) in the coefficient slot.

### 2.2 The diff, in full (logs/l2.diff, md5 38e45f5d, 206 lines; `git -C repo diff` against ee2a8a32) [COMPUTED]

Eight files changed. Before -> after md5 (first 8 hex): ComparisonAlgebra 4c5fdb23 -> 6f3ede38, LargeValueDefinitions
5d236960 -> b8553366, Comparison 45f2f97d -> 43543aa7, LargeValues 89c454ea -> 979dbf13, IndexedZeroLargeValues
1403644f -> 6835384c, ZeroLargeValues 91cc3325 -> 3ea6c780, Stronger/ShortZeroCount 2591a21c -> 31281979,
GuthMaynard/Improvement/ClassicalLargeValues 8b9ccff4 -> 437378ba. (V0d's quoted md5s for the "before" files agree.)

ComparisonAlgebra.lean (the lemma under test):

    -theorem norm_sum_mul_sq_le {ι : Type*} (S : Finset ι) (a f : ι → ℂ)
    -    (ha : ∀ n ∈ S, ‖a n‖ ≤ 1) :
    -    ‖∑ n ∈ S, a n*f n‖^2 ≤ (S.card : ℝ)*∑ n ∈ S, ‖f n‖^2 := by
    -  have hnorm : ‖∑ n ∈ S, a n*f n‖ ≤ ∑ n ∈ S, ‖f n‖ := by
    -    apply (norm_sum_le _ _).trans
    -    apply Finset.sum_le_sum
    -    intro n hn
    -    rw [norm_mul]
    -    simpa only [one_mul] using mul_le_mul_of_nonneg_right (ha n hn) (norm_nonneg (f n))
    -  have hcs := Finset.sum_mul_sq_le_sq_mul_sq S (fun _ => (1 : ℝ)) (fun n => ‖f n‖)
    -  simp only [one_mul, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one] at hcs
    -  exact (pow_le_pow_left₀ (norm_nonneg _) hnorm 2).trans hcs
    +/-- V0e (LV-1 l^2 test): hypothesis weakened from `∀ n ∈ S, ‖a n‖ ≤ 1` to the l^2 form
    +`∑ n ∈ S, ‖a n‖^2 ≤ S.card`; the conclusion is unchanged. -/
    +theorem norm_sum_mul_sq_le {ι : Type*} (S : Finset ι) (a f : ι → ℂ)
    +    (ha : ∑ n ∈ S, ‖a n‖^2 ≤ (S.card : ℝ)) :
    +    ‖∑ n ∈ S, a n*f n‖^2 ≤ (S.card : ℝ)*∑ n ∈ S, ‖f n‖^2 := by
    +  have hnorm : ‖∑ n ∈ S, a n*f n‖ ≤ ∑ n ∈ S, ‖a n‖*‖f n‖ := by
    +    apply (norm_sum_le _ _).trans
    +    apply Finset.sum_le_sum
    +    intro n _
    +    exact (norm_mul (a n) (f n)).le
    +  have hcs := Finset.sum_mul_sq_le_sq_mul_sq S (fun n => ‖a n‖) (fun n => ‖f n‖)
    +  have hf : 0 ≤ ∑ n ∈ S, ‖f n‖^2 := Finset.sum_nonneg (fun _ _ => sq_nonneg _)
    +  calc
    +    _ ≤ (∑ n ∈ S, ‖a n‖*‖f n‖)^2 := pow_le_pow_left₀ (norm_nonneg _) hnorm 2
    +    _ ≤ (∑ n ∈ S, ‖a n‖^2)*∑ n ∈ S, ‖f n‖^2 := hcs
    +    _ ≤ _ := mul_le_mul_of_nonneg_right ha hf

     theorem detecting_insertion_bound {N : ℕ} {a : ℕ → ℂ} (U : Finset ℝ)
    -    (ha : ∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1)
    +    (ha : ∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ (N : ℝ))
         (hD : ∀ t ∈ U, detectingPolynomial N a t ≠ 0) (g : ℝ → ℂ) :
       ...
       rw [he]
    -  have hh := norm_sum_mul_sq_le (Finset.Ioc N (2*N)) a
    -    (fun n => ∑ t ∈ U, dirichletPhase ((n : ℝ)/N) t * g t / detectingPolynomial N a t) ha
       have hc : (Finset.Ioc N (2*N)).card = N := by simp; omega
    +  have hh := norm_sum_mul_sq_le (Finset.Ioc N (2*N)) a
    +    (fun n => ∑ t ∈ U, dirichletPhase ((n : ℝ)/N) t * g t / detectingPolynomial N a t)
    +    (by rw [hc]; exact ha)
       simpa only [hc] using hh

Comparison.lean (two hypothesis lines; proof bodies unchanged):

    comparison_extension_bound:  -    (ha : ∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1)
                                 +    (ha : ∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ (N : ℝ))
    uniform_comparison:          -      (∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1) →
                                 +      (∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ (N : ℝ)) →

LargeValueDefinitions.lean (field, two new helper lemmas, re-proved V ≤ N):

    -  coefficients : ∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1
    +  /-- V0e (LV-1 l^2 test): was `∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1`. -/
    +  coefficients : ∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ (N : ℝ)

    +/-- V0e: the original l^infinity hypothesis implies the l^2 one (used only at the callers). -/
    +theorem sum_norm_sq_le_card_of_bounded {ι : Type*} (S : Finset ι) (a : ι → ℂ)
    +    (ha : ∀ n ∈ S, ‖a n‖ ≤ 1) : ∑ n ∈ S, ‖a n‖^2 ≤ (S.card : ℝ) := by
    +  calc
    +    _ ≤ ∑ _n ∈ S, (1 : ℝ) := by
    +      apply Finset.sum_le_sum
    +      intro n hn
    +      exact pow_le_one₀ (norm_nonneg _) (ha n hn)
    +    _ = _ := by simp
    +
    +/-- V0e: l^infinity to l^2 on the summation range `Ioc N (2N)`. -/
    +theorem coefficients_l2_of_bounded {N : ℕ} {a : ℕ → ℂ}
    +    (ha : ∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1) :
    +    ∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ (N : ℝ) := by
    +  have hc : (Finset.Ioc N (2*N)).card = N := by simp; omega
    +  have hh := sum_norm_sq_le_card_of_bounded (Finset.Ioc N (2*N)) a ha
    +  rwa [hc] at hh
    +
    +/-- V0e (LV-1 l^2 test): `V ≤ N` under the l^2 hypothesis, by Cauchy--Schwarz against 1. -/
     theorem detectingPolynomial_norm_le {N : ℕ} {a : ℕ → ℂ}
    -    (ha : ∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1) (t : ℝ) :
    +    (ha : ∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ (N : ℝ)) (t : ℝ) :
         ‖detectingPolynomial N a t‖ ≤ N := by
    -  calc
    -    _ ≤ ∑ n ∈ Finset.Ioc N (2*N), ‖a n * dirichletPhase ((n : ℝ)/N) t‖ := norm_sum_le _ _
    -    _ ≤ ∑ n ∈ Finset.Ioc N (2*N), (1 : ℝ) := by
    -      apply Finset.sum_le_sum
    -      intro n hn
    -      simpa only [norm_mul, norm_dirichletPhase, mul_one] using ha n hn
    -    _ = _ := by simp; omega
    +  have hc : (Finset.Ioc N (2*N)).card = N := by simp; omega
    +  have h1 : ‖detectingPolynomial N a t‖ ≤ ∑ n ∈ Finset.Ioc N (2*N), ‖a n‖ := by
    +    calc
    +      _ ≤ ∑ n ∈ Finset.Ioc N (2*N), ‖a n * dirichletPhase ((n : ℝ)/N) t‖ := norm_sum_le _ _
    +      _ = _ := by simp only [norm_mul, norm_dirichletPhase, mul_one]
    +  have hcs := Finset.sum_mul_sq_le_sq_mul_sq (Finset.Ioc N (2*N))
    +    (fun n => ‖a n‖) (fun _ => (1 : ℝ))
    +  simp only [one_pow, Finset.sum_const, nsmul_eq_mul, mul_one, hc] at hcs
    +  have hsq : ‖detectingPolynomial N a t‖^2 ≤ (N : ℝ)^2 := by
    +    calc
    +      _ ≤ (∑ n ∈ Finset.Ioc N (2*N), ‖a n‖)^2 := pow_le_pow_left₀ (norm_nonneg _) h1 2
    +      _ ≤ (∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2)*(N : ℝ) := hcs
    +      _ ≤ (N : ℝ)*(N : ℝ) := mul_le_mul_of_nonneg_right ha (Nat.cast_nonneg N)
    +      _ = _ := by ring
    +  exact (pow_le_pow_iff_left₀ (norm_nonneg _) (Nat.cast_nonneg N) two_ne_zero).mp hsq

LargeValues.lean (the theorem statement; proof body unchanged, `coefficients := ha` at :94 still typechecks):

    -      (∀ n ∈ Finset.Ioc N (2*N), ‖a n‖ ≤ 1) →
    +      (∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ (N : ℝ)) →

Callers (one line each, so the rest of the repository keeps compiling against the stronger theorem):

    IndexedZeroLargeValues.lean:43, ZeroLargeValues.lean:43, Stronger/ShortZeroCount.lean:52:
    -    apply hLV H (V j) (N j) (coeff j) (Wj j) hH hN hV hlow hhigh hheight hc
    +    apply hLV H (V j) (N j) (coeff j) (Wj j) hH hN hV hlow hhigh hheight
    +      (coefficients_l2_of_bounded hc)
    GuthMaynard/Improvement/ClassicalLargeValues.lean:149:
    -        (source_floor_coefficients hN0.le a ha) ⟨t₀,hW⟩ hsep
    +        (MathCollab.Density.coefficients_l2_of_bounded (source_floor_coefficients hN0.le a ha))
    +        ⟨t₀,hW⟩ hsep

Nothing else changed (`git status --short` lists exactly these eight files). Mathlib lemmas used, all present at
065356127b1d (grep in .lake/packages/mathlib): Finset.sum_mul_sq_le_sq_mul_sq, pow_le_pow_left₀,
pow_le_pow_iff_left₀ (Algebra/Order/GroupWithZero/Basic.lean:682), pow_le_one₀, mul_le_mul_of_nonneg_right.

### 2.3 Builds [PROVED, COMPUTED]

Leaf build first (logs/build_leaf.log): `lake build MathCollab.Density.LargeValueDefinitions MathCollab.Density.ComparisonAlgebra`,
19:07:12-19:10:55 UTC, "Build completed successfully (3204 jobs)", EXIT=0, both edited leaf modules accepted on the
first attempt (no proof iteration was needed).

Full build (build_l2.sh, logs/build_full.log): from repo/lean,

    ARDA_LEAN_SLOTS=1 leanlock /usr/bin/time -l /usr/bin/sandbox-exec -f lv1/V0/l2test/sandbox.sb \
        lake build MathCollab GuthMaynard WeylPort Solution VerificationStatements Challenge

    START 19:11:15 UTC   END 19:15:21 UTC   (diff md5 recorded in the log header = 38e45f5d)
    Build completed successfully (9762 jobs).   EXIT=0
    246.25 real   1312.98 user   1083.12 sys     maximum resident set size 4 933 517 312 (one lean worker)
    'Built ' lines: 437  (the modules downstream of ComparisonAlgebra/LargeValueDefinitions; the other 9325 jobs were up to date)
    'error:' lines: 0.   'declaration uses sorry': 0 (Challenge.lean was not rebuilt, so its four known stubs did not re-print).
    Every in-source `#print axioms` that re-ran printed [propext, Classical.choice, Quot.sound] (the grep for any other
    axiom list returns only line-wrapped copies of the same three).

The same six targets, the same toolchain (v4.35.0-rc2, commit 11acb17e), the same Mathlib oleans, as V0b section 4.

### 2.4 `#print axioms` on the modified theorem [PROVED, logs/axioms_l2.log]

scratch/AxiomsL2.lean (outside the repository tree; imports MathCollab.Density.LargeValues, .DensityTheorem,
GuthMaynard.Improvement.GlobalDensity, .ClassicalLargeValues), run as
`leanlock.sh sandbox-exec -f ../../sandbox.sb lake env lean ../../scratch/AxiomsL2.lean`, 19:21:00-19:27:03 UTC, EXIT=0.
The kernel-accepted statement, verbatim from `#check`:

    @MathCollab.Density.large_values : ∀ {κ ε : ℝ}, 0 < κ → 0 < ε → ∃ C, 0 < C ∧
      ∀ (T V : ℝ) (N : ℕ) (a : ℕ → ℂ) (W : Finset ℝ),
        2 ≤ T → 0 < N → 0 < V → T ^ (1 / 3) ≤ ↑N → ↑N ≤ T → ↑N ^ (3 / 4 + κ) ≤ V →
        ∑ n ∈ Finset.Ioc N (2 * N), ‖a n‖ ^ 2 ≤ ↑N →
        (∃ t₀, ∀ t ∈ W, t₀ ≤ t ∧ t ≤ t₀ + T) → (∀ t ∈ W, ∀ u ∈ W, t ≠ u → 1 ≤ |t - u|) →
        (∀ t ∈ W, V ≤ ‖MathCollab.Density.detectingPolynomial N a t‖) →
        ↑W.card ≤ C * T ^ ε * (↑N ^ 2 / V ^ 2 + ↑N ^ 3 * √T / V ^ 4)
    'MathCollab.Density.large_values' depends on axioms: [propext, Classical.choice, Quot.sound]

and likewise [propext, Classical.choice, Quot.sound] for norm_sum_mul_sq_le (l^2 statement printed),
detectingPolynomial_norm_le (l^2), uniform_comparison (l^2 hypothesis printed), zeta_density_bound,
GuthMaynard.Improvement.classical_large_values, GuthMaynard.Improvement.global_density_uniform. No sorryAx, no
ofReduceBool, no custom axiom.

What this establishes: the Lean kernel accepts the l^2 form of (R) with the repository's own proof, unchanged except
for the two Cauchy-Schwarz lemmas. The divisor grouping, the reflection, the bootstrap and the optimisation never look
at the coefficients, exactly as V0d section 1.6 read it. The second-kernel replay is section 2.5. What none of it
establishes: any judgment about the mathematics beyond the two kernels' certificates.

### 2.5 Two-kernel replay of the l^2 statement: Comparator + nanoda, local only [PROVED/COMPUTED, logs/l2_positive.log, logs/l2_tampered.log]

Asked by the lead after bb's REVIEW_V0e (recommendation: "replay the modified ℓ² statement with the second kernel ...
local only (AGPL)"). Set-up mirrors V0b section 6 exactly, inside l2test's sandbox:

- Lake project cmp/ (lakefile.toml md5 ed001b48): `packagesDir = "../repo/lean/.lake/packages"`, `[[require]] name =
  "math_collab" path = "../repo/lean"` (the MODIFIED copy), three one-theorem libraries L2Challenge, L2Solution,
  L2ChallengeTampered; manifest = V0b's bridge manifest with the package name changed; toolchain v4.35.0-rc2.
- cmp/L2Challenge.lean (md5 3e24eab5): imports Mathlib and MathCollab.Density.LargeValueDefinitions only (the definitions
  `detectingPolynomial`, `dirichletPhase`; NOT the module that proves the theorem), and states, in namespace V0eL2, the
  theorem `large_values_l2` with the l^2 hypothesis `(∑ n ∈ Finset.Ioc N (2*N), ‖a n‖^2 ≤ (N : ℝ)) →` and
  `MathCollab.Density.detectingPolynomial` written with its full name, proof `sorry`. The statement text is cmp/statement.txt,
  copied verbatim from the modified LargeValues.lean:78-86 with only the name changed.
- cmp/L2Solution.lean (md5 d554ed27): imports Mathlib and MathCollab.Density.LargeValues; the same statement, proof
  `exact MathCollab.Density.large_values hκ hε`. Byte-identity of the two statements (from `theorem` to `:= by`) was checked
  with awk + diff: IDENTICAL. (A first attempt had the proof term written after `:= by` without `exact`, so L2Solution did
  not compile, "unknown tactic" at :19:3, and both runs exited 1 before any comparison; the logs of that set-up failure are
  kept in logs/failed_run1/ and the fix is the single word `exact`.)
- cmp/L2ChallengeTampered.lean (md5 4cc161ad): L2Challenge with the l^2 bound doubled, `‖a n‖^2 ≤ 2*(N : ℝ)`; otherwise
  identical (awk/diff: exactly that one line differs).
- Configs cmp/cfg_positive.json (716d1659; challenge L2Challenge, solution L2Solution, theorem_names
  ["V0eL2.large_values_l2"], permitted_axioms [propext, Classical.choice, Quot.sound], enable_nanoda true) and
  cmp/cfg_tampered.json (92d27586; challenge L2ChallengeTampered, otherwise the same).
- bin/landrun-sbx (md5 a4847ed6): V0b's shim with the profile pointed at l2test/sandbox.sb (e467e43b) and TMPDIR at
  [temp dir] (three-line diff against V0b's, in the command log). run_comparator_l2.sh (40b549bc) = V0b's
  run_comparator.sh with the work directory changed; it uses V0b's Comparator binary (v4.35.0-rc2 tag, sha256 39bf35f5...),
  lean4export (3898472f...) and nanoda (c6796ae8...) read-only; both runs under one leanlock slot (run_both.sh 55383552).

Positive run (cfg_positive.json; logs/l2_positive.log md5 8e56d9cc), queued behind other tracks' slot use, then:

    START 21:49:13 UTC (queued in leanlock until ~22:18)
    Building L2Challenge ... [landrun-sbx] sandbox-exec -f .../l2test/sandbox.sb lake build L2Challenge
    Build completed successfully (8949 jobs).
    Exporting #[Quot, Quot.mk, Quot.lift, Quot.ind, V0eL2.large_values_l2, propext, Classical.choice, Quot.sound, Nat.add, ...] from L2Challenge
    Building L2Solution ... Build completed successfully (8965 jobs).
    Exporting #[..., V0eL2.large_values_l2, ...] from L2Solution
    [landrun-sbx] sandbox-exec ... nanoda_bin [temp dir]
    nanoda kernel accepts the solution
    Lean default kernel accepts the solution
    Your solution is okay!
    148.39 real   131.13 user   33.25 sys     maximum resident set size 6 111 117 312 (6.11 GB)     EXIT=0
    END 22:20:45 UTC

Tampered control (cfg_tampered.json; logs/l2_tampered.log md5 16e6ec0c):

    START 22:20:45 UTC
    Building L2ChallengeTampered ... Build completed successfully (8949 jobs).     Exporting #[..., V0eL2.large_values_l2, ...]
    Building L2Solution ... Build completed successfully (8965 jobs).              Exporting #[..., V0eL2.large_values_l2, ...]
    uncaught exception: Challenge and solution theorem statement do not match: 'V0eL2.large_values_l2'
    56.60 real     maximum resident set size 6 111 723 520     EXIT=1
    END 22:21:42 UTC

So the tampered control fails at the statement comparison (step 4 of Comparator's pipeline), after BOTH builds and both
exports succeeded; it does not fail at a build. The positive run is therefore not vacuous: a one-token change to the l^2
hypothesis (N -> 2N) is rejected, while the exact statement is accepted by the Lean kernel on a fresh replay AND by nanoda.
The solution's transitive closure replayed here is the modified cone of `large_values` (the eight changed files plus the
unchanged reflection/bootstrap machinery and the Mathlib it uses), under the three standard axioms.

Label after this section: the l^2 statement of section 2.4 is KERNEL-CHECKED BY TWO KERNELS (Lean v4.35.0-rc2 and nanoda
3a240721 via leanprover/comparator v4.35.0-rc2), local only; the modified copy and the challenge/solution pair stay under
lv1/V0/l2test (AGPL-3.0-only) and are not published. Still not refereed, still beyond the l^2 record (section 3).

## 3. The literature test (b)

### 3.1 Bourgain 1990/91, read with formulas [CITED-READ: lit/Bourgain_M_90_31.pdf, IHES/M/90/31, May 1990, 13 pp.; the
Springer LNM 1469 (1991) 153-165 version is the same note]

pp. 1-2 (Introduction). (1.1) S(s) = sum_{n≤N} a_n n^{is}. Montgomery's original conjecture (9.1 in [M], Topics,
LNM 227): for 1-separated 𝒯 ⊂ [-T, T],
    (1.2)   sum_{t∈𝒯} |sum_{n≤N} a_n n^{it}|^2 ≤ C_ε (N + |𝒯|^ε |𝒯|) sum |a_n|^2        for ARBITRARY scalars a_n,
and the moment form (1.3) ∫_0^T |S|^{2ν} ≤ (NT)^ε (T + N^ν)(sum|a_n|^2)^ν for ν ≥ 1; (1.4) is the mean value theorem
∫_{T_0}^{T_0+T}|S|^2 ≤ C(T+N) sum|a_n|^2, so (1.3) holds for integer ν; (1.5) is the density hypothesis. Bourgain:
"both conjectures 1.2 and 1.3 are too strong and at least some restrictions on the coefficients have to be made", and
states Montgomery's MODIFIED conjecture (private communication)
    (1.6)   sum_{t∈𝒯} |sum_{n≤N} a_n n^{it}|^2 << N^ε (N + |𝒯|) N        assuming |a_n| ≤ 1,
noting that for zero-density estimates (1.6) "applies equally well". (1.10): the Halasz-Montgomery inequality
sum_{t∈𝒯}|sum_{N}^{2N} a_n n^{it}|^2 << (N + N^α M(α,4T)|𝒯|) sum|a_n|^2 with M the zeta maximum; under Lindelöf the
|𝒯| term carries (NT)^ε N^{1/2}, and "this inequality turns out to be essentially best possible for general
l^2-coefficients." Bourgain remarks that (1.6) bounds the Dirichlet operator from l^∞_{[N,2N]} to l^2_𝒯 rather than from
l^2 to l^2, and that Hilbertian methods ("estimates of ‖D‖ by ‖D*D‖^{1/2}") cannot distinguish the two.

pp. 3-4 (Section 2, Short sums), the l^2 counterexample, transcribed exactly:
    Fix N, N < T < N^2, k a positive integer with   (2.1)  T k^2 / N^2 = o(1).
    (2.3)  a_n = 1 if N ≤ n ≤ N + k, 0 otherwise.           (so sum|a_n|^2 = k + 1)
    (2.4)  𝒯 = ∪_{q = 0, ..., [T/(2πN)]} (𝒯_1 + 2πN q),  𝒯_1 a 1-separated set in [0, N/(100k)];   (2.5) |𝒯| ~ T/k.
    (2.6)  F(t) = sum_{r=0}^k e^{i r t / N} is ≈ k for t ∈ 𝒯   (the linearisation log(1 + r/N) - r/N is absorbed by (2.1)).
    The left member of (1.2) is of order k^2 |𝒯| ~ kT, hence (2.7) > c {(T/N) N + k|𝒯|} sum|a_n|^2;
    (2.8) with T = N^{1+δ}: c (N^{1+δ} + N^{(1-δ)/2} |𝒯|) sum|a_n|^2. "In particular, (1.2) fails and the optimal bound one
    may hope for is essentially N(1 + T^ε N^{1/2}|𝒯|/N ...) sum|a_n|^2, implied by the Lindelöf hypothesis." (2.9)-(2.11)
    T = N^ν, 1 < ν < 2: the moment conjecture (1.3) fails as well. Remark 2.12: Λ_p-set language; the set
    {T log(N+r) : 0 ≤ r ≤ k} is a perturbed arithmetic progression.
pp. 5-13 (Sections 3-5): Lemma 3.3 derives from (1.6) with |a_n| ≤ 1 a function-theoretic inequality (3.4); Section 4:
(1.6) implies that Kakeya sets in R^d have full Hausdorff dimension; Section 5: for every 0 < ρ < 1 there is a 1-bounded
S and separated 𝒯 ⊂ [0, N^2] with sum|S(it)|^2 > exp((log N)^ρ)(N + |𝒯| N^{ε(ρ)}) N, i.e. (1.11): the N^ε in (1.6) must
appear in front. These are l^infinity statements about the unavoidable N^ε/log factors, not l^2 counterexamples.

### 3.2 Later literature [CITED-READ unless marked]

- Guth-Maynard, arXiv 2405.20552v2 (lit/GM.txt), l.149-174: "Bourgain [B5] gave a counterexample to an earlier
  (stronger) formulation given in terms of the ℓ2 norm of the coefficients b_n"; Conjecture 1.5 is stated with |b_n| ≤ 1.
  Footnote 1 (l.157-173) is the ℓ^∞ lower-bound construction: J = εN^{1-σ} blocks of length H = N^σ, each modulated by
  (…)^{i t_j}, giving ≫ N^{2-2σ} 1-separated points with |D| ≫ N^σ. Remark l.246-253: "Many earlier results on large
  values of Dirichlet polynomials (such as those stemming from the Mean Value Theorem or the Montgomery-Huxley-Halász
  large values estimate) allowed one to relax the ℓ∞ constraint |b_n| ≤ 1 on the coefficients to a weaker ℓ2 constraint
  (Σ_{n=N}^{2N} |b_n|^2)^{1/2} = O(N^{1/2}). Our argument crucially relies on the stronger ℓ∞ assumption to bound the
  additive energy E(W) efficiently, and we do not know how to obtain Theorem 1.1 if we only have ℓ2 bounds on the
  coefficients." Remark after Lemma 11.4 (l.2562-2566): "In the final line of the proof of Lemma 11.4 we made important
  use of the assumption |b_n| ≤ 1. This is the only place in the paper where we make use of this ℓ∞ bound rather than an
  ℓ2 bound." This confirms bb's FROM-MEMORY statement that MVT, Halasz-Montgomery and Huxley are l^2-valid.
- Guth, "Large value estimates in number theory, harmonic analysis, and computer science", arXiv 2503.07410
  (lit/Guth_survey.txt), sections 3.3-3.5 (l.464-549): the approximate-geometric-series example on a subinterval
  I = {n_I + 1, ..., n_I + L} ⊂ [N, 2N] with log(n_I + h) ≈ log n_I + h/n_I; "In the counterexample based on approximate
  geometric series, the coefficients b_n are mostly zero. They are normalized to obey an ℓ2 normalization Σ|b_n|^2 = N,
  but max|b_n| is much bigger than 1. If we insist that max|b_n| ≤ 1, then we rule out this counterexample." Conjecture 3.3
  (Montgomery's large value conjecture, M2 p. 142) is stated with |b_n| ≤ 1; "Conjectures 3.3 and 3.4, in their current
  form, date from the late 1980s, when Bourgain found the example based on approximate geometric series. In that time, no
  one has found a counterexample." So the surveyed record (2025) knows ONE l^2 obstruction, the block.
- Montgomery, ICTS slides "Montgomery's conjecture on large values of Dirichlet polynomials" (lit/Montgomery_slides.txt;
  the slides are Guth's talk): the conjecture is stated in the form ‖D‖_{L^p[0,T]} ≲ (N + N^{1/2} T^{1/p}) ‖b_n‖_{ℓ^∞};
  "Theorem (Bourgain, late 80s): Montgomery conjecture implies Kakeya conjecture. Also, in Montgomery conjecture, need a
  factor of log T." (l.587-590). ℓ^∞ throughout.
- Bourgain, "On the distribution of Dirichlet sums", J. Anal. Math. 60 (1993) 21-32: read only through the zbMATH review
  (lit/zb_b93.json; the paper is paywalled): it concerns inequality (1) with max_n |a_n|^2 on the right, and shows
  alpha(N) > exp((log N)^ρ) or beta(N) > N^{ε(ρ)} is forced; and "On the distribution of Dirichlet sums II" (2002,
  zbMATH review): N(σ,T) < T^{2(1-σ)/(3σ)} for σ > 0.7954..., consequences of Montgomery's conjecture for Besicovitch-Kakeya
  sets. Both l^infinity. [CITED-READ via review only]
- Enflo, Gurariy, Seoane-Sepulveda, "On Montgomery's conjecture and the distribution of Dirichlet sums", J. Funct. Anal.
  267 (2014) 1241-1255 [CITED-READ: lit/EGS_JFA_2014.pdf (md5 c9321738, 15 pp., supplied by the user after my fetches
  failed), pages 1242-1248 read from the page images because the text layer garbles the exponents]. Content relevant here:
  - (1.1)/(2.2): Montgomery's original l^2 conjecture Σ_r |Σ_{N}^{2N} a_n n^{it_r}|² ≲ (N + R T^ε) Σ|a_n|²; "Bourgain (1991)
    disproved (1.1), showing actually that if (1.1) holds for all N, R, T, then ε ≥ 1/2" (p. 1242). (1.2): the l^∞ variant
    with max|a_n|² and N(N + T^ε R), "also impossible" by Bourgain 1993 (Theorem 2.9, p. 1248: either α(N) > e^{(log N)^ρ} or
    β(N) > N^ε).
  - Theorem 2.2 (pp. 1243-1244), their rendering of Bourgain's block: ε < 1/2, 2 < p < 1/ε, k = [N^{1/p}], a_n = 1 on
    [N, N+k], Γ_1 = ∪_{l<k'} (Γ_0 + 2πN l) with Γ_0 1-separated in [0, N/(100k)], k' = [k^s], 0 < s < min(p-2, 1/ε - p);
    R ~ k^{p+s-1}, T ~ k^{p+s}; the linearisation error (2.8) is k^{2+s-p} -> 0. Remark 2.3: (2.2) also fails with T^{1/2} o(T)
    in place of T^ε.
  - Problem 2.4 / Theorem 2.5 (pp. 1245-1248), the NEW family ("supershort sums"): for which q > 1, h > 0 does
    g_{2,2}(R, N) ≲ N^q + R T^h hold? Answer: fails for every q ≥ q_0 and h < 1/(4q²). Construction: N = k^{dM}, a_n = 1 on
    [N, N+k] (2.23), Γ_m = ∪_{l<k_m} (Γ_{m-1} + 2π m! N^m l) (2.12), the shift 2π m! N^m l fixing the Taylor phases of
    log(1 + r/N) up to order m exactly mod 2π, with k_m = C_m N/k^{m+1} lobes per level (this is what (2.13), (2.14), (2.18),
    (2.21), (2.22) use; the printed (2.11) has N^{m+1} where N is meant), T_M = k_M N^M = C_M k^{dM² + (d-1)M - 1} (2.22),
    R_M = Π k_m = C̃_M k^{d'M² + (d'-1)M - 1}, d' = d - 1/2 (2.21), |S| ≥ k/2 on Γ_M (2.24). Remark 2.6: d = 3/2 is optimal;
    M = 2 gives T ≤ N². Remark 2.7: log R_M / log T_M can be made arbitrarily close to 1.
  - Section 3 (pp. 1249-1254): "superlong" sums with |a_k| ≤ 1 and Σ|a_k| ≥ C_1 N; the set of t ∈ [0, εN^{3/2}] with
    |S(t)| ≥ C_2 N has measure ≤ K log N (Theorem 3.1). l^∞, level V ≍ N: not relevant to (R).
  The exponent transcription of Theorems 2.2 and 2.5 to our normalisation is section 3.3 item 5. Outcome: neither family
  reaches σ ≥ 3/4; the supershort family has σ < 3/4 strictly, approaching the Bourgain corner only in the degenerate
  limit (d, M) -> (2, 1) (bb's precision note, REVIEW_V0e d86632df).
- Bourgain, IMRN 2000 (3) 133-146 (density hypothesis for σ ≥ 25/32): uses |a_n| ≤ 1; not read today (FROM MEMORY, via L0).
- Terence Tao, 254A Notes 6 (2015): Remark 6 mentions Bourgain's counterexample ("Amusingly, this counterexample relies on
  the existence of Besicovitch sets of measure zero") for the N^ε factor; no l^2 construction is given there.

So: the l^2-normalised counterexamples in the literature are (i) Bourgain's block (section 2 of [Bou91]; EGS Theorem 2.2)
and (ii) EGS's supershort family (Theorem 2.5), and nothing else that I could find. Bourgain 2000 (IMRN) remains unread
today (l^∞ by its statement, FROM MEMORY via L0); everything else cited was read at the stated place.

### 3.3 The exponent arithmetic, exact [PROVED, exponents_l2.py 3682f503 / exponents_l2.out 7d61d590, 54 checks, 0 fails]

Normalisation (TTY/V0d): N = length, T = N^τ, V = N^σ, |W| ≤ N^{LV}; the theorem's range is σ > 3/4, 1 ≤ τ ≤ 3.
(R) := max(2 - 2σ, 3 - 4σ + τ/2). The l^2-valid classical bounds (sum|a_n|^2 ≤ N): MVT = max(2 - 2σ, τ + 1 - 2σ);
Huxley = max(2 - 2σ, 4 - 6σ + τ); Halasz-Montgomery gives 2 - 2σ iff V^2 ≥ N T^{1/2} iff τ ≤ 4σ - 2.

1. Thresholds (bb's FROM-MEMORY claims, verified at σ = 3/4, 13/17, 4/5, 7/8, 9/10): Huxley = 2 - 2σ exactly for
   τ ≤ 4σ - 2 and larger beyond, so l^2-Montgomery is KNOWN for τ ≤ 4σ - 2. (R) = 2 - 2σ exactly for τ ≤ 4σ - 2 too
   (3 - 4σ + τ/2 ≤ 2 - 2σ iff τ ≤ 4σ - 2), and (R) < Huxley strictly for every τ > 4σ - 2 in range. (R) ≤ MVT on
   1 ≤ τ ≤ 3; the second branch of (R) is below MVT iff τ > 4 - 4σ, and 4 - 4σ < 1 for every σ > 3/4. So any l^2
   counterexample to (R) must sit at τ > 4σ - 2 with LV in the window ((R), min(MVT, Huxley)]. Sample windows:
   (3/4, 3/2): (3/4, 1]; (13/17, 3/2): (47/68, 62/68]; (4/5, 2): (4/5, 6/5]; (7/8, 13/8): (5/16, 3/8];
   (19/25, 3): (73/50, 61/25]; at (3/4, 3): (3/2, 5/2]. The l^2 claim is far beyond the l^2 record everywhere in the window.

2. Bourgain's block in l^2 normalisation. Scale (2.3) to sum|a_n|^2 = N: amplitude sqrt(N/k) on k consecutive integers;
   value V = sqrt(N/k) · k = sqrt(Nk) = N^σ, so k = N^{2σ-1}; count |W| = T/k = N^{τ + 1 - 2σ}; validity (2.1):
   T k^2 ≤ N^2 iff τ + 2(2σ - 1) ≤ 2 iff τ ≤ 4 - 4σ. Checks: the block saturates the l^2 MVT where valid
   (LV = τ + 1 - 2σ); its validity range {τ ≤ 4 - 4σ} ∩ {τ ≥ 1} is EMPTY for every σ > 3/4 (tested at σ = 3/4 + 10^{-k},
   k = 1..6, τ = 1, 3/2, 2, 3); at the corner (σ, τ) = (3/4, 1) the block gives 1/2 = (R)(3/4, 1): sharp, no excess.
   Equivalent indicator form of the l^2 claim: for a = 1_S, |S| = K, V = K/2, the l^2 (R) reads
   |W| ≲ T^ε (N/K + N T^{1/2}/K^2) for K ≥ N^{1/2 + 2κ}; Bourgain's count T/K is ≤ N/K + N T^{1/2}/K^2 iff T ≤ N^2/K^2
   (for T ≥ N), which is exactly his validity range, with equality at T = N^2/K^2 (checked numerically at three (N, K));
   and N^2/K^2 < N whenever K > N^{1/2}, i.e. the block's maximal height is below the theorem's T ≥ N whenever the
   theorem's V ≥ N^{3/4+κ} holds. So the block is tangent to (R), never above it.

3. Restricted block: keep T = N^τ ≥ N but use only the height N^{4-4σ} where the block is periodic: |W| = N^{5 - 6σ}, and
   5 - 6σ ≤ 2 - 2σ ≤ (R) for σ ≥ 3/4.

4. Multi-block families (exponents only; FROM MEMORY as constructions, exact as arithmetic). (i) GM-footnote style with
   l^2 amplitude: J blocks of length k, amplitude A, A^2 J k = N, block j modulated by n^{i t_j} so |D| ≈ A k = V on a lobe
   of length N/k around t_j (no height restriction, since the modulation sits in the coefficients): |W| ≈ J N/k = N^2/V^2,
   LV = 2 - 2σ ≤ (R). (ii) Each block also using its 2πN_j-periodicity up to height N^2/k^2: count J N^2/k^3 with
   J = N/(A^2 k) ≤ N/k forces A ≤ 1, so k ≥ V and |W| ≤ N^3/V^4 = N^{3-4σ} ≤ 2 - 2σ for σ ≥ 1/2. Neither reaches the window.

5. EGS 2014, both families, in l^2 normalisation (Σ|a_n|² = k + 1 scaled to N: amplitude sqrt(N/k), V = sqrt(Nk)).
   Theorem 2.2: k = N^{1/p}, p > 2, so σ = (p+1)/(2p) = 1/2 + 1/(2p) < 3/4 strictly; T ~ k^{p+s} = N^{1+s/p} with s < p - 2,
   so τ < 2 - 2/p = 4 - 4σ: the same block with the same validity edge (checked at p = 5/2, 3, 4, 10).
   Theorem 2.5: with N = k^{dM}, V = k^{(dM+1)/2}, T_M = k^{dM² + (d-1)M - 1}, R_M = k^{d'M² + (d'-1)M - 1}:
       σ = 1/2 + 1/(2dM),   τ = M + (d-1)/d - 1/(dM),   LV = (d'M² + (d'-1)M - 1)/(dM),
   admissible iff dM > M + 1 STRICTLY: k_M = C_M k^{dM-M-1} must be a positive integer and C_M ≤ π/(3·2^M) < 1 by (2.10), so
   the exponent dM - M - 1 must be positive; d = (M+1)/M is a degenerate limit, not a member (bb's precision note).
   Hence σ < 3/4 for every admissible (d, M); the Bourgain corner (σ, τ, LV) = (3/4, 1, 1/2), where (R) = 1/2 too, is only
   the limit (d, M) -> (2, 1). For M ≥ 2, dM > 3 and σ < 2/3. The family is sparse, not saturating: LV ≤ MVT at every
   listed point (e.g. (2/3, 2): LV = 1 against MVT 5/3; (5/8, 9/4): 3/2 against 2). Checked exactly for M ∈ {1, 2, 3, 4, 5, 8}
   and d ∈ {3/2, 2, 3} with dM > M + 1 (exponents_l2.out section 5; the (2.21)/(2.22) exponents are re-derived from
   k_m = C_m N/k^{m+1}). So EGS 2014 contributes no l^2 family in σ > 3/4, 1 ≤ τ ≤ 3.
   Side fact (informational, out of range): at (d, M) = (3, 2), i.e. (σ, τ) = (7/12, 5/2), the supershort family has LV = 2
   while the FORMULA max(2 - 2σ, 3 - 4σ + τ/2) gives 23/12. So the l^2 form of (R) is false at σ = 7/12: the hypothesis
   σ > 3/4 cannot be dropped from the l^2 statement. Bourgain's block, by contrast, never exceeds the formula anywhere
   (τ + 1 - 2σ ≤ 3 - 4σ + τ/2 iff τ ≤ 4 - 4σ, its validity edge; equality on the edge).

Conclusion of (b): no l^2-normalised family known to me, in the literature read or in the natural variants above, has
more than N^{o(1)}(N^2/V^2 + N^3 T^{1/2}/V^4) large values for σ > 3/4, 1 ≤ τ ≤ 3. The single known l^2 obstruction sits
at τ = 4 - 4σ < 1 and is tangent to (R) at (3/4, 1). This is the absence of a counterexample, not evidence for the claim:
the l^2 form of (R) asserts, for instance, that a unimodular-coefficient polynomial supported on K ≈ N^{1/2+} integers of
[N, 2N] takes values ≥ K/2 at most ≈ N/K + N T^{1/2}/K^2 times up to height T = N^3, i.e. ≈ N^{3/2} against the l^2-known
N^{5/2}; I have no construction against it and no argument for it.

## 4. Decision-table outcome (bb's table, applied as written)

(a) compiles (section 2) AND (b) finds no in-range l^2 counterexample in the literature read (section 3: Bourgain 1991
sections 2 and 5; Bourgain 1993/2002 via zbMATH reviews; EGS 2014 Theorems 2.2 and 2.5, section 3.3 item 5; Guth-Maynard
2024 footnote 1 and the two remarks; Guth 2025 sections 3.3-3.5) -> branch 2, SETTLED for that literature: "the ℓ² form of
(R) is kernel-checked too; record it as part of the extraordinary claim." The earlier provisional label (EGS 2014 unread)
is lifted: the paper was read and its two l^2 families sit at σ < 3/4 strictly, with the Bourgain corner only as a degenerate
limit (bb's precision note, REVIEW_V0e d86632df, folded in). Not branch 1
(no false statement is known to have been accepted; the one place where an l^2 family beats the formula of (R), EGS at
(7/12, 5/2), is outside the theorem's hypotheses). Not branch 3 (V0d's reading of where |a_n| ≤ 1 enters is complete and
correct, by the kernel). "Settled for the literature read" is not "settled": a construction outside this literature is not
excluded by anything here.

Consequences for the record, stated plainly:
- The kernel-checked content of the repository's component 1 is STRONGER than what V0b/bb replayed: it is the l^2 statement
  of section 2.4, from which the l^infinity theorem follows by `coefficients_l2_of_bounded`. The original l^infinity
  theorem is unchanged and unaffected.
- The l^2 statement is beyond the published l^2 record by the window of section 3.3 item 1, and is tangent to the one
  published l^2 obstruction at the corner (3/4, 1). Classical l^2 tools are not known to be able to prove it
  (Bourgain p. 2: Hilbertian methods cannot separate l^2 from l^infinity; the repository's proof is Hilbertian in exactly
  his sense, so by his remark it could not prove the l^infinity conjecture (2 - 2σ) either, and indeed (R) does not).
- The three sentences a referee would now write: the proof is an l^2 argument; the l^2 statement it proves is not refuted
  by Bourgain's block (which lives at τ < 1); whether an l^2 family exists in the window τ > 4σ - 2 is open as far as
  this search reached.

## 5. What is not established

- The truth of (R), in either form, beyond the two kernels' certificates (Lean kernel at build and on Comparator's fresh
  replay; nanoda on the exported solution, section 2.5). No mathematical re-proof was attempted here.
- Completeness of the literature search: Bourgain 1993/2002 read only through zbMATH reviews; Bourgain 2000 not re-read.
  EGS 2014 is now read (section 3.2, 3.3 item 5); its constants C_m, C̃_m and the "k_M ≥ 1" admissibility were taken from the
  paper's own formulas, and the typo in (2.11) was resolved by the five consistent equations (2.13)-(2.22), not by rederiving
  the construction's error terms myself. Whether an l^2 family outside this literature lives in the window τ > 4σ - 2,
  σ > 3/4 is not excluded by anything here.
- The multi-block families of section 3.3 item 4 are my own exponent sketches (constructions FROM MEMORY, arithmetic exact);
  cross-term control was argued heuristically (random modulations, k > sqrt N), not proved.
- Nothing here is progress on RH. conjecture1_proved = False.

## 6. Files [COMPUTED, md5 first 8 hex]

lv1/V0/l2test/: sandbox.sb e467e43b; build_l2.sh 4a28fdeb; scratch/AxiomsL2.lean ec75f944; exponents_l2.py 3682f503;
exponents_l2.out 7d61d590; logs/l2.diff 38e45f5d (206 lines); logs/copy.log 6e3b2e34; logs/sandbox_selftest.log ef09ae5a;
logs/build_leaf.log beea8edd; logs/build_full.log 9e43a5ab; logs/axioms_l2.log c2e9d455; lit/Bourgain_M_90_31.pdf 2ae2cdb0
(IHES scan, 4.9 MB, 14 pp.; text layer in lit/Bourgain.txt lacks the formulas, which were read from the page images);
lit/GuthMaynard_2405.20552v2.pdf 53f891b3 (text lit/GM.txt); lit/Guth_survey_2503.07410.pdf a599a530 (text lit/Guth_survey.txt);
lit/Montgomery_ICTS_slides.pdf 61a9e5d0 (text lit/Montgomery_slides.txt); lit/zb_egs.json, lit/zb_b93.json (zbMATH API);
lit/EGS_2014_page.html (the ScienceDirect bot page, kept as evidence of the failed fetch); lit/EGS_JFA_2014.pdf c9321738
(15 pp., supplied by the user; text layer lit/EGS_JFA_2014.txt, exponents read from the page images).
Comparator (section 2.5): cmp/lakefile.toml ed001b48; cmp/statement.txt; cmp/L2Challenge.lean 3e24eab5; cmp/L2Solution.lean
d554ed27; cmp/L2ChallengeTampered.lean 4cc161ad; cmp/cfg_positive.json 716d1659; cmp/cfg_tampered.json 92d27586;
bin/landrun-sbx a4847ed6; run_comparator_l2.sh 40b549bc; run_both.sh 55383552; logs/l2_positive.log 8e56d9cc;
logs/l2_tampered.log 16e6ec0c; logs/l2_driver.log; logs/failed_run1/ (the `exact`-less first attempt, both EXIT=1 at build).
Pre-edit copies: out/l2test_pre_v2.md 4ca39c59 (the version bb reviewed first).
repo/: ee2a8a32 + the eight modified files (hashes in 2.2); `git -C repo diff` reproduces logs/l2.diff. AGPL-3.0-only;
stays here; never published. Disk at the end: 70 GB free; V0b's copy untouched (git status 0).
