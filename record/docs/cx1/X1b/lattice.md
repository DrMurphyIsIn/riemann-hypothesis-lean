# CX-1 / X1b: the membership table completed, the property lattice, and the fakes that bar it

2026-10-18 (work started 2026-10-17 late). Revision 2: §9 reproduce note on BLAS pinning only (pre-edit copy out/lattice_pre_v2.md, md5 261e3085). Revision 3: bb's X1b-B1 (§5.1 table transcription) and X1b-B2 (z = −3 excluded; growth clause stated; L3 upper side), and erratum Ec2 (PLAN.md Addendum 4, approved 2026-10-18: 'Ramanujan' = a(n) ≪ n^ε; the Euler-product growth clause is not a lattice property; H breaks Λ ≥ 0; TW's pole cell ✗) cited wherever the reading mattered (pre-edit copy out/lattice_pre_v3.md, md5 eaabf6f3). Round CX-1 (lead: the Riemann researcher, [session id]), track X1b as
briefed by the lead. One agent, one session, **unreviewed** until bb records it. **conjecture1_proved = False. Nothing here is progress on
RH**: this memo measures barriers (KT-CX1 v2 item 5 inputs) and sorts lattice nodes into D's three outcomes; it proposes no class
theorem and passes no kill test. Sibling X1a computes the one-prime function c\*; nothing here duplicates it, but §6.3 hands it one fact.

Inputs read in full this session (md5): `cx1/PLAN.md` 1a7beffb (Addendum 1 = KT-CX1 v2 in force; §A membership table, §B
window data, §D outcomes, §E items); `ww1/W1/crossings.md` dbdd71d9 (§0 table, object table :96–107, §4, §9, §10);
`ww1/W1/out/wobjects.py` 39228e11, `wf64.py` 819b6d3b, `wcert2.py` 73cfbbcc, `wcert.py`; `CORE.md` 263fc7da (read
only; quoted verbatim where quoted); `wall2/H/harness.py`; `wall6/Q1/dictionary.md` 0c588e32 §3.1, §4.2 (Lemma G0);
`wall8/A/finite_rank.md` f5b9ddab (header, Theorems A′₁, A′₂); `wall7/R/SOURCES.md` (access record for the sources below).
Sources read (text copies in `wall7/R/refs/`): Perelli 2016 (arXiv 1605.02354) §2.1 Theorem 2.1 and §3.3 (lines 453–498,
1065–1098 of the .txt), Soundararajan 2003 (arXiv math/0306300) in full, Zaghloul 2019 (arXiv 1903.06145) §1 Theorems 1–2 (the
restatement of Kaczorowski–Perelli 1999). NOT read: Kaczorowski–Perelli 1999 (Acta Math.; bot-walled, per SOURCES.md row 4), Hamburger
1921 (primary), KP 2011/2022 (I did not open them this session).

Labels: **PROVED** (argued here), **CERTIFIED** (python-flint arb, every operation enclosed, explicit exact witness on disk; not a
kernel check), **COMPUTED** (float64, N named; values below 1e-12 are noise), **CITED-READ** (file and line named), **CITED-SECOND**
(statement read in a named secondary), **FROM MEMORY**.

Scripts (all in `X1b/out/`, python3 3.9 + python-flint 0.6.0, BLAS pinned to one thread **at the shell level** — see §9):

| file | does | writes |
|---|---|---|
| `cx1lib.py` | generic object Spec; float form on W1's `wf64.Window` nodes (same E(u), kernels, pole matrix); `certify` = W1's `wcert2` exact-polynomial engine with the Spec's archimedean data and arb prime list; builders `zeta_times_Z`, `zeta_frame` | library |
| `test_lib.py` | reproduces W1's λ_min for zeta, H, Gdiv from the generic builder to all digits; certifies an H witness with both engines | `test_lib.txt` |
| `members.py` | the membership table's computed cells (TW's pole in arb, Hardy-Z sign change for γ₁, κ, EP5/EPQ2 exact Λ values, G/H weights) | `members.txt` |
| `fam_zZ.py` (+`run_zZ.sh`, `run_batch2.sh`) | family (i) ζ(s)Z(p^{−s}) and family (b) (full-divisor): weights, N-check, Z(1/p), a(p^k), float crossing, CERTIFIED witness | `fam_zZ_<tag>.{log,json}`, `witness_<tag>.npy` |
| `fam_noFE.py`, `fam_noFE2.py` | FE-less Euler products in ζ's frame: ζ(1+2^{−s}), ζ/(1−2^{−s}), ζ(1+3^{−s}), ζ(1+2^{−s})², ζ exp(c 2^{−s}) | `fam_noFE.{log,json}`, `fam_noFE2.{log,json}` |
| `fam_epstein.py` | Epstein mixing (ζL(χ₋₂₀) + c L(χ₋₄)L(χ₅))/(1+c), c exact rational | `fam_epstein.log`, `fam_epstein_default.json` |
| `fam_dh.py` | KP S♯₁ real self-dual entire spaces mod q (q = 5, 7, 11, 13): basis E_χ, FE check (mpmath), mixing scan, CERTIFIED witnesses | `fam_dh_q<q>.{log,json}` |
| `primefree.py` | where the prime-free form arch(Γ, Q) + r·pole first goes negative, per frame | `primefree.txt` |

---

## 0. One screen

1. **The membership table is complete** (§2): every "—" of KT-CX1 v2 §A is filled, each cell PROVED or ARB-checked, under the definitions
   fixed in §1. Two cells of the in-force table change, now by erratum Ec2 (PLAN.md Addendum 4, user-approved 2026-10-18): TW's Ramanujan cell is ✓
   (a(n) ≪ d₃(n)) and H's Ramanujan cell is ✓ (a(n) bounded) — H's broken axiom is Λ ≥ 0 (c(3) = −log 3); W1's "Ramanujan step" is the
   Euler-product growth clause ϑ < 1/2, which under Ec2 is not a lattice property. TW's pole-data cell is ✗ (Ec2; pole at ρ₁ + ρ₀ − 1 =
   0.35 + 28.27i, ARB) and its Λ first goes negative at n = 4, not 23.
2. **The 0.535 record is broken, by a lot, in every direction the lattice allows** (§5). With a Γ-FE, a(1) = 1, an Euler product over the
   actual primes, integral coefficients, a simple pole and bounded coefficients, dropping ONLY the sign condition Λ_F ≥ 0:
   F_z = ζ(s)(1 + z·2^{−s} + 2·4^{−s}), z ∈ ℤ, |z| ≥ 3, z ≠ −3 (at z = −3 the factor is (1 − 2^{−s})(1 − 2^{1−s}) and the pole cancels: F₋₃
   is entire; Γ_R(s), q = 4, F_z ∈ S♯₁), has CERTIFIED crossings L\* ≤ 0.469375 (z = 3),
   0.393125 (4), 0.360469 (6), 0.348594 (10), 0.346875 (20), **0.3467188 (z = 50, 200)**, against log 2/2 = 0.3465736; the family's
   infimum is exactly log 2/2 (PROVED both sides, L3: ≥ by KWin, since for 2L ≤ log 2 the form is ζ's plus 2 log 2‖g‖²; ≤ because at any
   fixed L > log 2/2 a g ≥ 0 has f(log 2) > 0 and c(2) = (1 + z) log 2 → ∞ makes Q < 0). The mechanism is a wrong-size c(2) at the flat
   test. F_z fails the Euler-product growth clause ϑ < 1/2, and must: its inverse local roots have |α_max| ≥ 2 (real roots for |z| ≥ 3),
   and a member satisfying the clause would be ζ by Soundararajan (§3). Under Ec2 that clause is not a lattice property, so F_z fails
   exactly one lattice property, Λ ≥ 0. Every lattice node that drops Λ ≥ 0 is therefore barred at B(P) ≤ 0.3467188, i.e. no class
   inequality without the sign condition reaches even 2L = 0.694.
3. Dropping only the Γ-FE (ζ's frame, as for TW): F₂ = ζ(s)(1 + 2^{−s}) (Λ ≥ 0, integral, a(1) = 1, simple pole, bounded, Euler product;
   no FE, PROVED) crosses at **0.363125** (CERTIFIED). Dropping the single pole and bounded coefficients together (Λ ≥ 0 kept, full-divisor
   form as for Gdiv): ζ(s)P(2^{−s})/((1−2^{−s})(1−2^{1−s})) with P = 1 + 2T + 4T² + 4T³ + 4T⁴ (q = 4) crosses at **0.352344** (CERTIFIED);
   the conductor-1 member ζ(1+2^{−s})(1+2^{1−s})/((1−2^{−s})(1−2^{1−s})) is negative at 0.107 before any prime enters (its pole-free
   archimedean form is). Under the zeros-only convention these pole-row objects are not fakes (their zeros are on the line) and the node's
   barrier reverts to H's 1.129493.
4. **Collapses by theorems read**: degree 1 with the Euler-product growth clause added (Selberg (v), ϑ < 1/2; not a lattice property under Ec2, but Ec2's own remark) collapses to ζ by Soundararajan
   (READ in full; axioms 1–4 = a(1) = 1, a(n) ≪ n^ε, (s−1)^m F entire, Γ-FE, Euler product with b(n) ≪ n^ϑ) — **neither Λ ≥ 0 nor
   integrality is used**; and (Γ_R(s), q = 1) with (s−1)^m F entire collapses to cζ by Hamburger (Perelli Thm 2.1 and the S♯ form of §3.3,
   READ). KP's S♯₁ structure (finite-dimensional spaces per conductor) is CITED-SECOND (Zaghloul Thm 2) and used only descriptively.
5. **The lattice reading (§6)**: in degree 1 every node is either collapsed (P\* and {I}: they keep E, N, Γ, S, R, so the growth clause follows by L6 and
   Soundararajan applies) or barred at B ≤ 0.3631 (if it drops Λ ≥ 0, or the Γ-FE, or {single pole, Ramanujan} together), or has no fake on
   record; integrality is never load-bearing in degree 1, and the sign condition is load-bearing only through the growth clause it implies
   (a degree-1 class that adds that clause explicitly collapses to ζ with Λ ≥ 0 unused: Ec2). In degree 2 the nodes keeping Λ ≥ 0, the Γ-FE and (single pole or Ramanujan) are open and fake-free on the
   record (ζ_K-type, Siegel-routed: outcome (3)); whether they contain any fake is undetermined (outcome (4) for the "fake" question).
   For the targets T1, T1b, T2 (2L ≥ 1.07) the barred set is the same: every barrier found lies at 2L ≤ 0.7262, far below the targets.
6. The S♯₁ DH-type spaces (lead's item 3): q = 5 is rigid (DH alone; L\* = 1.75, W1). For q = 7, 11, 13 the real self-dual entire spaces
   have ≥ 2 dimensions and the a(1) = 1 slice has unbounded a(2) as the mixing approaches the a(1) = 0 point (EPQ2's mechanism): CERTIFIED
   crossings 0.380156 (q = 7), 0.557344 (q = 11), **0.352656 (q = 13)**, coefficient-driven (flat minimiser). Members with |a(n)| ≤ 1
   cross late and deep (zero-driven; N = 64 resolves only γ ≲ 64/L). These objects are entire and fail E, N, I: they bar no node that
   F_z does not already bar.
7. Two facts for X1a / X2: the one-prime function is **two-sided** (certified crossings with c(2) < 0 at odd minimisers: Epstein c = −2 at
   0.578438 with c(2) = −3 log 2; S♯₁(11) at 0.571875 with c(2) = −4.01 log 2), and ζ's prime-free frame (Γ_R, q = 1, r = 1, c(2) = 0)
   is itself indefinite from L = 0.375 (COMPUTED): p = 2 is load-bearing for ζ from there on.

---

## 1. Definitions fixed for this memo (one meaning per property; used consistently in §2–§6)

All objects are Dirichlet series F(s) = Σ a(n) n^{−s} (or, for EPQ2 and the full-divisor objects, the generalised series W1 uses),
absolutely convergent for σ > 1, meromorphic on ℂ, with −F′/F(s) = Σ_λ c(λ) e^{−λs} and Λ_F(n) := c(log n). Normalisation: when a(1) ≠ 0,
F is replaced by F/a(1) (the Weil form does not see the scalar: −F′/F is unchanged).

- **E (Euler product over the actual primes)**: c(λ) = 0 unless λ = k log p; equivalently a(n) is multiplicative with F = Π_p F_p(p^{−s}).
  (E ⇒ a(1) = 1 after normalisation, so E ⇒ U; Lemma L1.)
- **N (Λ_F ≥ 0)**: every c(λ) is real and ≥ 0 (on all λ, not only prime powers).
- **I (integral local data / coefficients)**: the normalised a(n) are integers (for EPQ2: the b_n = a(n)/2 of W1's H(s) = 1 + Σ b_n (n/2)^{−s}).
  For Euler products this implies Λ_F(p^k)/log p ∈ ℤ (Newton's identities with integer e_j give integer power sums); the converse fails
  (p₁ = 1, p₂ = 0 gives e₂ = 1/2), which is why the coefficient form is the one fixed.
- **U (a(1) = 1)**: a(1) ≠ 0 (then normalised to 1).
- **Γ (Γ-FE with its (Γ, q))**: Selberg-type: Λ_F(s) = Q^s Π_j Γ(λ_j s + μ_j) F(s) = ω Λ̄_F(1 − s) with λ_j > 0, Re μ_j ≥ 0, |ω| = 1, and
  (s−1)^m F entire of finite order (S♯ axioms (ii)–(iii), Perelli §3.1 / Zaghloul §1, READ). The pair (Γ-shape, q_F = (2π)^d Q² Π λ_j^{2λ_j})
  is part of the datum; all objects here are self-dual with ω = 1.
- **S (single pole)**: a simple pole at s = 1 and no other singularity (CORE's P\* clause). Entire objects (DH) fail S in this sense; so do
  objects with pole rows (Gdiv). "S(weak)" below means only "(s−1)^m F entire for some m" (what Hamburger and Soundararajan need).
- **R (Ramanujan)**: a(n) ≪ n^ε for every ε > 0 (Selberg axiom (i); CORE :13–18; fixed by erratum Ec2, PLAN.md Addendum 4). The
  **growth clause G_ϑ** (Selberg axiom (v) growth): Λ_F(p^k)/log p ≪ p^{kϑ} for some ϑ < 1/2 at prime powers (for Euler products: all inverse
  local roots have |α| ≤ 1, with the Selberg-class convention). Under Ec2 it is **not a lattice property**: it follows from Λ ≥ 0 + Ramanujan
  inside P\* (Lemma L6), and a degree-1 class that adds it collapses to ζ by Soundararajan (§3). It is tracked in the tables as information.
- **The window Weil form**: exactly W1's (crossings.md §1, wobjects.py docstring), Q_L^F(g) = W_F(g ⋆ g̃) for supp g ⊂ [−L, L]. Conventions
  where the explicit formula does not fix the form: (a) objects without a Γ-FE are placed in **ζ's frame** (Γ_R(s), Q = π^{−1/2}, r = 1,
  the object's own prime side), as W1 does for TW (KT-CX1 v2 item 0(iii): P specifies); (b) objects with pole rows use the **full-divisor
  form** (zeros minus ALL poles, r = 0, no separate pole term), as W1 does for Gdiv; the zeros-only alternative is stated wherever it changes
  an outcome. λ_min(L; N) is the minimum over the degree-< N Legendre class; L\*_F is the smallest L at which a CERTIFIED negative quotient
  is held (W1's T12 definition: a rigorous upper bound on the true first crossing).
- **B(P)** := inf_{F ∈ C_P} L\*_F over objects whose membership in C_P is PROVED; a certified member gives B(P) ≤ L\*_F.

---

## 2. The membership table, completed (KT-CX1 v2 §A; every cell PROVED or ARB unless marked)

Checks and witnesses: `out/members.txt` (from `members.py`). ✓ = has the property, ✗ = lacks it.

| F | L\*_F (CERTIFIED, W1) | E | N (Λ ≥ 0) | I | U | Γ-FE (Γ, q) | pole data (S) | R (a(n) ≪ n^ε) | G_ϑ |
|---|---|---|---|---|---|---|---|---|---|
| ζ | — | ✓ | ✓ | ✓ | ✓ | ✓ Γ_R(s), q = 1 | ✓ simple at 1 | ✓ | ✓ |
| TW | 0.358008 | ✓ (formally: ratio of Euler products, local roots 1, p^{ρ₀−1}, p^{ρ̄₀−1}) | ✗ Λ_TW(4) = log 2(1 − 2·4^{−0.15}cos(γ₀ log 4)) = −0.26864 (ARB; first negative n is 4; also 9, 23, 53) | ✗ a(2) = 1 − 2·2^{−0.15}cos(γ₀ log 2) = 2.678776… ∉ ℤ | ✓ | ✗ **PROVED**: TW has a pole at s\* = ρ₁ + ρ₀ − 1 = 0.35 + 28.26945…i (ζ(s\*) = 2.686 − 1.396i ≠ 0 and ζ(s\* + 1 − ρ̄₀) = ζ(0.5 + 42.404i) = 1.083 − 0.042i ≠ 0, ARB; γ₁ located by a Hardy-Z sign change in arb), so (s−1)^m TW is never entire and TW ∉ S♯: no Γ-FE of Selberg type. (The exact pole is at γ₁ + ρ₀ − 1 with γ₁ inside the 1e-12 ball; the two non-vanishing values are of size 3 and 1 and move by O(1e-12).) ζ's frame is a choice. | ✗ poles at 1 and at every ρ_ζ + ρ₀ − 1, ρ_ζ + ρ̄₀ − 1 | ✓ **PROVED**: a_TW = 1 ∗ μ_{1−ρ₀} ∗ μ_{1−ρ̄₀}, so |a(n)| ≤ Σ_{d₁d₂d₃=n} d₂^{−0.15}d₃^{−0.15} ≤ d₃(n) | ✓ (|Λ_TW(p^k)/log p| = |1 − 2Re p^{k(ρ₀−1)}| ≤ 3) |
| EPQ2 | 0.413867 | ✗ (a(1) = 0; the support of −F′/F contains log(3/2): W1's semigroup) | ✗ first negative weight at λ = log(9/4), c = −1.621860 (W1's exact integer-log combination; sign COMPUTED) | ✓ b_n = a(n)/2 ∈ ℤ (r_Q(n) is even: (m, k) ↦ (−m, −k)) | ✗ a(1) = 0 | ✓ Γ_C(s), q = 20 (PROVED below) | ✓ simple at 1, residue L(1, χ₋₂₀) = 1.40496 ≠ 0 | ✓ a(n) = r_Q(n) ≤ 2d(n) | (not an Euler product; c(λ) growth COMPUTED only) |
| Gdiv | 0.553125 | ✓ | ✓ Λ_G(3^k)/log 3 = 2 + 3^k − p_k = 3, 25, 57, 37, 3, 703, … > 0 for all k (Lemma G0, dictionary §4.2 CITED-READ; checked to k = 40) | ✓ (Z_fake ∈ ℤ[[T]]) | ✓ | ✓ Γ_R(s), q = 9 (PROVED below) | ✗ double pole at 1, simple poles at 2πik/log 3 and 1 + 2πik/log 3 (k ≠ 0) | ✗ **a(3^k) = 1, 3, 17, 61, 204, 644, … ≍ c·3^k** (coefficients of P/((1−T)²(1−3T)) at T = 3^{−s}): a(n) ≫ n | ✗ (ϑ = 1) |
| H | 1.129493 | ✓ | ✗ c(3) = −log 3, c(3⁴) = −45 log 3 | ✓ | ✓ | ✓ Γ_R(s), q = 81 (PROVED below) | ✓ simple at 1 (P(1/3) = 11/9 ≠ 0) | ✓ a(3^k) = 1, −1, 8, 2, 11, 11, 11, … bounded (**changes the in-force cell**) | ✗ \|Λ_H(3^k)\|/3^{k/2} = 5.0, 29.7, 278.8 at k = 4, 8, 12: ϑ = log 2.6145/log 3 = 0.875 (W1's "Ramanujan step" is this clause) |
| EP5 | 1.493945 | ✗ a(2)a(3) = 0 ≠ a(6) = 2 (normalised integers) | ✗ Λ_EP5(36) = −3 log 4 − 4 log 6 − 3 log 9 + 3 log 36 = −7.167038 (exact rational combination; sign COMPUTED); next 54, 84, 126, 189 | ✓ a(n)/2 = r_Q(n)/2 ∈ ℤ | ✓ (normalised; unnormalised a(1) = 2) | ✓ Γ_C(s), q = 20 | ✓ simple at 1 | ✓ | (not an Euler product; max \|Λ(n)\|/√n = 3.45 to 400, COMPUTED) |
| DH | 1.75 (onset 1.710–1.715 COMPUTED, W1) | ✗ a(2)a(3) = −κ² = −0.0807 ≠ a(6) = a(1) = 1 | ✗ c(3) = −κ log 3 = −0.31209 < 0 | ✗ κ irrational (**PROVED**: κ ∈ ℚ would give, from (κ(√5−1) + 2)² = 10 − 2√5, both 3κ² − 2κ − 3 = 0 and κ² − 2κ − 1 = 0, which have no common root) | ✓ | ✓ Γ_R(s+1), q = 5 (PROVED below as E_χ; mpmath check 1.2e-16) | ✗ entire, r_F = 0 (no pole at all) | ✓ \|a(n)\| ≤ 1 | (not an Euler product) |

**Proofs of the Γ-FE cells.** (i) Gdiv, H: with T = 3^{−s}, P(T) = 1 − 2T + 9T² − 6T³ + 9T⁴ satisfies 9T⁴P(1/(3T)) = P(T) (coefficientwise:
c_{4−j} = 3^{2−j}c_j, checked exactly in `members.py` via `fe_symmetric`), and (1−T)(1−3T) satisfies 3T²·D(1/(3T)) = D(T). Hence
3^{2s}P(3^{−s}) and 3^{s}P(3^{−s})/D(3^{−s}) are invariant under s ↦ 1 − s, and multiplying ζ's Λ_ζ(s) = Λ_ζ(1−s) gives Λ_H = π^{−s/2}Γ(s/2)9^sH
and Λ_G = π^{−s/2}Γ(s/2)3^sG symmetric; conductors q_F = 2π·Q²·(1/2) with Q = 9/√π, 3/√π give 81 and 9. H ∈ S♯ ((s−1)H entire); G ∉ S♯
(pole rows), so its "Γ-FE" is the identity Λ_G(s) = Λ_G(1−s) without S♯'s axiom (ii). (ii) EP5, EPQ2: ζ(s)L(s, χ₋₂₀) and L(s, χ₋₄)L(s, χ₅)
both have Λ(s) = (√20/2π)^s Γ(s) × (·) symmetric: Γ_R(s)Γ_R(s+1) = 2(2π)^{−s}Γ(s) up to a constant, conductors 1·20 and 4·5, root numbers 1
(real primitive characters), parities even·even and odd·odd. A linear combination of two series with the same completed FE satisfies it.
(iii) DH: see Lemma L5 (E_χ for χ mod 5 with χ(2) = i reproduces (1, κ, −κ, −1) to 5.6e-17, `members.txt`).

**Where the in-force table is corrected.** TW: Λ ≥ 0 fails first at n = 4 (the dictionary's "p = 23, 53" lists primes only); Ramanujan ✓
(was "—"); pole data ✗ (was "ζ's, by that choice": the choice fixes the frame, not TW's actual poles). EPQ2, EP5, DH: Ramanujan ✓ (were "—");
N ✗ with witnesses (were "—"). H: Ramanujan ✓ and the broken axiom is Λ ≥ 0 (Ec2); the growth clause H also fails is not a lattice property
(Ec2). Gdiv: Ramanujan ✗ as before, now with the reason (a(3^k) ≍ 3^k), and G_ϑ ✗. TW's pole-data cell ✗ (Ec2).

---

## 3. Collapse theorems, as read, and what each collapses

- **Hamburger** (CITED-READ: Perelli 2016 Theorem 2.1, .txt lines 456–461; general S♯ form and its proof from the standard twist, lines
  1077–1098). Statement read: a Dirichlet series F, absolutely convergent for σ > 1, with (s−1)^m F entire of finite order and
  π^{−s/2}Γ(s/2)F(s) = π^{−(1−s)/2}Γ((1−s)/2)F(1−s), is cζ. S♯ form read: F ∈ S♯ with degree 1 and conductor 1 ⇒ F = cζ. **Collapses**: every
  node whose Γ-datum is (Γ_R(s), q = 1) and which keeps S(weak): to ζ (with U). Hence a fake with ζ's own Γ_R(s) needs q > 1 (F_z: q = 4) or
  pole rows (b2_q1: q = 1 but S(weak) fails, so Hamburger does not apply — consistent, §5.2).
- **Degree-1 Selberg class** (CITED-READ: Soundararajan 2003, read in full; Perelli Theorem 3.6, lines 1069–1073, as the statement of
  Kaczorowski–Perelli). Soundararajan's Theorem: Axioms 1–3 (a(1) = 1, a(n) ≪ n^ε; (s−1)^m F entire; Γ-FE) and degree 1 ⇒ a(n)n^{−iA}
  periodic mod q; with Axiom 4 (log F = Σ b(n)Λ(n)/(n^s log n), b(n) ≪ n^ϑ, ϑ < 1/2: Euler product + growth) ⇒ F = L(s + iA, χ′). A pole at 1
  forces A = 0 and χ′ trivial: F = ζ. **Collapses** (degree 1): every node containing {E, U, Γ, S(weak), R, G_ϑ} — regardless of N and I. He
  remarks (READ) that KP prove the same without a(n) ≪ n^ε; that is CITED-SECOND and not counted below.
- **KP S♯₁ structure** (CITED-SECOND: Zaghloul Theorem 2, restating KP 1999 Thms 1–2). Read: F ∈ S♯₁ has q ∈ ℕ, a(n)n^{iθ} periodic mod q,
  and F(s) = Σ_{χ ∈ X(q, ξ)} P_χ(s + iθ)L(s + iθ, χ\*) with P_χ Dirichlet polynomials in S♯₀(q/f_χ); S♯₀(q, ω) = Dirichlet polynomials
  supported on n | q with a(n) = ω(n/√q)ā(q/n) (Theorem 1 and Remark 1), real dimension d(q). **Used only descriptively** (§5.4): it says the
  degree-1 no-Euler-product nodes are finite-dimensional per conductor and shows where my S♯₁ fakes sit (F_z = P(s)ζ(s) with
  P = 1 + z2^{−s} + 2·4^{−s} ∈ S♯₀(4, 1); E_χ combinations).
- **Theorem A′₁ / KT61** (CITED-READ: finite_rank.md lines 82–85): no F ∈ S♯₁ has finite-rank support. Consequence used: every fake with a
  Γ-FE here carries ζ's full prime support (as all of mine do: ζ times a local factor), and no FE-object can be built on one prime alone.
- **Degree 2**: KP's classification covers conductor 1 only (finite_rank.md header, CITED-READ as a pointer; I did not read KP22 this
  session). Nothing in degree 2 is counted as collapsed. CORE's statement that P\*'s nameable degree-2 objects are the quadratic ζ_K is
  quoted, not re-derived.

---

## 4. Structural lemmas (PROVED here; short)

- **L1.** E ⇒ U: a formal Euler product has constant term 1. So "drop U" is only meaningful when E is dropped; nodes {U} and {U, x} for
  x ≠ E coincide with P\* and {x}.
- **L2 (one bad local factor).** Let F = ζ(s)Z(p^{−s}) with Z = P/D rational, P(0) = D(0) = 1, coprime, FE-symmetric (Z(1/(pT)) = p^{g}T^{2g}Z(T)·const
  so that p^{gs}Z(p^{−s}) is s ↦ 1−s symmetric). Then: (a) S ⇒ D = 1 (a root T₀ of D gives the pole row s = −log T₀/log p + 2πik/log p, which is
  not a single pole, and ζ has no periodic zero row to cancel it); (b) if P is non-constant then N fails: the inverse roots α_i of P come in pairs
  (α, p/α) up to conjugation, so some |α| ≥ √p > 1; p_k = Σ α_i^k is real, has mean zero and positive mean square over k (distinct θ_j), so p_k ≥
  c·r^k for a positive proportion of k, hence 1 − p_k < 0 for some k (sketch; every member below carries its explicit first negative k); also
  G_ϑ fails (|p_k| grows like r^k with r ≥ √p); (c) if D is non-constant then R fails: FE-symmetry pairs a root T₀ of D with 1/(pT₀), so some
  |T₀| ≤ p^{−1/2} and a(p^k) ≫ |T₀|^{−k} ≥ p^{k/2}. Consequences: within this family N ∧ S ⇒ Z = 1, S ∧ R ⇒ Z polynomial (so the family bars
  no node keeping both N and S, nor any node keeping S and R without dropping N).
- **L3 (lower bound for family (i)).** For 2L ≤ log 2 the prime side of F_z is empty and Q_L^{F_z} = Q_L^ζ + 2 log 2·‖g‖² ≥ Q_L^ζ > 0 by
  KWin (2L ≤ log 2 PROVED on main; CITED from PLAN §1). So L\*_{F_z} ≥ log 2/2 for every z, and the family's infimum of L\* is exactly log 2/2.
  Upper side (PROVED): fix L > log 2/2 and take g ≥ 0 on [−L, L] (e.g. the flat test), so f(log 2) = ∫ g(v)g(v − log 2) dv > 0; every term of
  Q_L^{F_z}(g) except the n = 2 term is independent of z, and the n = 2 term is −2(1 + z) log 2 · e^{−log 2/2} f(log 2) → −∞ as z → ∞; so for
  every L > log 2/2 some F_z has L\*_{F_z} ≤ L. (The certified sequence of §5.1 alone gives only inf ≤ log 2/2 + 1.45e-4.)
- **L4 (Weil-circle members are not fakes).** If all inverse roots of P have |α| = √p, the zero rows of P(p^{−s}) lie on Re s = 1/2; the zero
  set of ζP(p^{−s}) is then ζ's zeros ∪ rows on the line, and for every real g, Q_L^F(g) = Σ_ρ |ĝ(γ)|² ≥ 0 under RH. Such members (z ∈
  {−2, …, 2} at p = 2; the g = 2 numerators [1,2,4,4,4], [1,3,6,6,4], [1,0,4,0,4]) fail N and G_ϑ but satisfy RH; COMPUTED: no crossing to
  L = 1.7 at N = 64. They are members of C_{P\*∖{N}} that are RH-true — the node is barred by its other members.
- **L5 (self-dual degree-1 combinations).** For a primitive χ mod q with ε_χ = τ(χ)/(i^a√q), Λ(s, χ) = ε_χ Λ(1−s, χ̄), and ε_χ ε_χ̄ = 1.
  E_χ := uL(s, χ) + ūL(s, χ̄) has real coefficients 2Re(uχ(n)) and Λ_{E_χ}(s) = Λ_{E_χ}(1−s) iff u ε_χ = ū, i.e. arg u = −arg(ε_χ)/2 mod π:
  one real line of u per pair. DH is E_χ for q = 5, χ(2) = i, normalised (members.txt: 5.6e-17). The FE of each basis element used in §5.4 is
  also checked with mpmath at 40 digits (defects ≤ 8.5e-15, `fam_dh_q*.log`).
- **L6 (CORE's remark).** E + N + R ⇒ G_ϑ: with Λ(p^k) ≥ 0, log F_p = Σ_k Λ(p^k)/(k log p) T^k has non-negative coefficients, so a(p^k) ≥
  Λ(p^k)/(k log p) ≥ 0 and Λ(p^k)/log p ≤ k·a(p^k) ≪ p^{kε}. Conversely G_ϑ does not follow from E + R alone: F_z (§5.1) has bounded a(n) and
  |Λ(2^k)|/log 2 ≍ 2^{k}·c for z = 3.
- **L7 (FE-less objects).** ζ(s)(1 + 2^{−s}) has a zero row on Re s = 0 (2^{−s} = −1) and none on Re s = 1 (|2^{−s}| = 1/2 there and ζ ≠ 0);
  an S♯ FE would make the non-trivial zero set symmetric under s ↦ 1 − s̄, and a vertical row cannot be cancelled by Γ-poles (which lie on
  horizontal lines). So it has no Γ-FE. Same for ζ/(1 − 2^{−s}) (pole row on Re s = 0, none on Re s = 1) and ζ(s)exp(c2^{−s}) (no zeros or poles
  beyond ζ's; Λ_F(s)/Λ_F(1−s) = exp(c(2^{−s} − 2^{s−1}))·(Γ-ratio) ≢ 1 for any admissible Γ-data since it would have to hold with ζ's own data).

---

## 5. New fakes, with CERTIFIED crossings and PROVED membership rows

All certifications: `cx1lib.certify` = W1's `wcert2` engine (exact dyadic Legendre witness, exact autocorrelation polynomial, enclosed kernel
moments, arb prime side; 2048 bits); "CERTIFIED at L" means the enclosure's upper end is < 0 at that L for the witness stored in
`witness_<tag>.npy`; radii are ≤ 1e-240 throughout. Float brackets are N = 64 bisections (step 0.01 or 0.005 grid, tol 2e-4). Mechanism
is read off W1's diagnostics: peak of |ĝ|² and share below t = 20 at the minimiser, and the per-λ decomposition.

### 5.1 Family (i): F_z = ζ(s)(1 + z·2^{−s} + 2·4^{−s}),  z ∈ ℤ  (Γ_R(s), Q = 2/√π, q = 4, r = 1)

Membership (PROVED for every z ≠ −3; at z = −3 the pole cancels and F₋₃ is entire): E ✓ (a function of 2^{−s} times ζ: local factor (1 − T)^{−1}(1 + zT + 2T²) at p = 2); I ✓ (a(n) ∈ ℤ);
U ✓; Γ ✓ (1 + zT + 2T² is FE-symmetric at p = 2: c₂ = 2c₀, c₁ = c₁; F_z ∈ S♯₁(4), P ∈ S♯₀(4, 1) per KP Thm 1's a(n) = (n/√q)ā(q/n): a(4) = 2a(1),
a(2) real); S ✓ (simple pole, residue (3 + z)/2 ≠ 0 for z ≠ −3; no other singularity); R ✓ (a(2^k) = 3 + z for k ≥ 2, a(n) ≤ (3 + |z|)); N ✗
(first negative k below); growth clause G_ϑ ✗ for |z| ≥ 3 (real roots, |α_max| ≥ 2, ϑ ≥ 1; necessarily so: a member with ϑ < 1/2 would be ζ by Soundararajan), boundary
for |z| ≤ 2 — not a lattice property under Ec2, so F_z fails exactly one lattice property, N.

| z | Λ(2^k)/log 2, k = 1..6 | first k with Λ(2^k) < 0 | zero rows of 1 + zT + 2T² at Re s = | float bracket (N = 64) | **CERTIFIED L\* and Q/‖g‖²** | mechanism |
|---|---|---|---|---|---|---|
| −2, −1, 0, 1, 2 | e.g. z = 2: 3, 1, −3, 9, −7, 1 | 3 (z = 2), 3 (1), 4 (0), 5 (−1), 1 (−2) | 1/2, 1/2 (Weil circle) | none to L = 1.7 | — (RH-true under RH, L4) | not a fake |
| 3 | 4, −4, 10, −16, 34, −64 | 2 | 0 and 1 | (0.46922, 0.46938] | **0.469375**: −2.434313e-4 ± 1.8e-257 | c(2) = 4 log 2; flat minimiser (peak t = 0, 97 % below 20) |
| 4 | 5, −11, 41, −135, 465, −1583 | 2 | −0.77 and 1.77 | (0.39297, 0.39313] | **0.393125**: −5.634276e-4 ± 7e-249 | c(2) = 5 log 2; flat |
| 6 | 7, −31, 181, −1015, … | 2 | −1.50 and 2.50 | (0.36031, 0.36047] | **0.360469**: −2.181380e-4 ± 2e-244 | c(2) = 7 log 2; flat |
| 10 | 11, −95, 941, … | 2 | −2.31 and 3.31 | (0.34844, 0.34859] | **0.348594**: −2.045173e-4 ± 7e-242 | c(2) = 11 log 2 |
| 20 | 21, −395, … | 2 | | (0.34672, 0.34688] | **0.346875**: −8.896817e-1 ± 1e-241 | c(2) = 21 log 2 |
| 50 | 51, −2495, … | 2 | | (0.34656, 0.34672] | **0.3467188**: −1.066821e+1 ± 6e-241 | c(2) = 51 log 2 |
| 200 | 201, −39995, … | 2 | | (0.34656, 0.34672] | **0.3467188**: −6.445090e+1 ± 6e-241 | c(2) = 201 log 2 |

(L\* ≥ log 2/2 = 0.3465736 for all z by L3.) Decomposition at the z = 3 witness: const −1.4005, kernel +2.3614, pole +0.9815, primes −1.9426
(all from n = 2). For z ≥ 20 the N = 64 minimiser is no longer flat (share below t = 20: 0.17–0.11): at L − log 2/2 ≈ 3e-4 it is tuned to
make f(log 2) > 0 while the window barely contains log 2; the crossing is still the single coefficient c(2). Zero-side reading: the rows of
P at Re s = 0, 1 (z = 3) or outside the strip (z ≥ 4, δ = β − 1/2 ≥ 1.27) are seen through e^{δu} growth, not a resolved frequency (W1 §9's
"growth-driven" regime).

Same family at p = 3 (q = 9) and p = 5 (q = 25), for the record (CERTIFIED): z = 10, p = 3: 0.550625 (−2.390372e-3); z = 50, p = 3: 0.549375
(−4.554448), against log 3/2 = 0.549306; z = 10, p = 5: 0.806563 (−1.268708e-1); z = 50, p = 5: 0.804844 (−7.994765), against log 5/2 = 0.804719.
The barrier of the p-family is (log p)/2: the entry of p. H is the p = 3, g = 2 member with z = −2 (off-circle roots at Re s = 0.125, 0.875).

### 5.2 Family (b): Λ ≥ 0 with pole rows (full-divisor form), ζ(s)P(2^{−s})/((1 − 2^{−s})(1 − 2^{1−s}))

Membership (PROVED): E ✓, I ✓, U ✓, N ✓ (Λ(2^k)/log 2 = 2 + 2^k − p_k; for the three q = 4 members all inverse roots of P have |α| = √2, so
|p_k| ≤ 4·2^{k/2} and 2 + 2^k − p_k ≥ (2^{k/2} − 2)² − 2 ≥ 0 for k ≥ 4, and k = 1, 2, 3 are checked: (6, 10, 6), (4, 14, 10), (2, 10, 14); for
the q = 1 member p_k = (−1)^k + (−2)^k and the weights are 7, 1, 19, 1, 67, 1, …), Γ ✓ (Λ_F = π^{−s/2}Γ(s/2)2^{gs}F symmetric; g = 1 for the
degree-4 numerators, q = 4; g = 0 for P = (1+T)(1+2T), q = 1), S ✗ (pole rows on Re s = 0, 1; double pole at 1), R ✗ (L2(c): a(2^k) ≍ 2^k), G_ϑ ✗.

| P | q | c(2)/log 2 | **CERTIFIED L\*** (full-divisor form) | mechanism |
|---|---|---|---|---|
| (1+T)(1+2T) = 1 + 3T + 2T² | 1 | 7 | **0.1071875**: −2.157337e-4 ± 5e-188 | no prime inside: the pole-free archimedean form of (Γ_R, Q = π^{−1/2}) is itself negative (primefree.txt: from L = 0.110 at step 0.005; §5.6) |
| 1 + 2T + 4T² + 4T³ + 4T⁴ | 4 | 6 | **0.352344**: −2.146110e-3 ± 5e-245 | c(2) just inside (entry 0.3466); flat |
| 1 + 4T² + 4T⁴ | 4 | 4 | **0.356250**: −7.721399e-4 ± 2e-245 | same |
| 1 − 2T + 4T² − 4T³ + 4T⁴ | 4 | 2 | **0.363125**: −4.122691e-4 ± 4e-247 | same (c(2) = 2 log 2 against a 2 log 2 conductor cushion and no pole term) |
| Gdiv (p = 3, W1's object, re-run as a check) | 9 | — | 0.553125: −3.204979e-4 (W1's N = 64 value −3.2050e-4 reproduced) | |

**Convention caveat.** The three q = 4 members have all their ZEROS on Re s = 1/2 (ζ's under RH, P's rows on the line): under the zeros-only
convention their forms equal those of ζP(2^{−s}) (conductor 16, Weil-circle members) and never cross. The node they bar ({S, R} dropped, N
kept) is barred under W1's full-divisor convention at 0.352344, and under the zeros-only convention only by objects whose P has off-circle
roots while 2 + p^k − p_k ≥ 0 — Gdiv/H at p = 3 (H's form, 1.129493); the candidate [1, 0, 9, 0, 9] at p = 3 fails N at k = 4 (`fam_zZ_b3_gdiv_g2…log`).

### 5.3 FE-less Euler products in ζ's frame (TW's convention)

| F | membership (PROVED) | **CERTIFIED L\*** | mechanism |
|---|---|---|---|
| F₂ = ζ(s)(1 + 2^{−s}) | E ✓ N ✓ (Λ(2^k)/log 2 = 1 − (−1)^k ∈ {0, 2}) I ✓ U ✓ S ✓ (residue 3/2) R ✓ (a(n) = 1 + [2 | n] ∈ {1, 2}) G_ϑ ✓; Γ ✗ (L7) | **0.363125**: −6.626897e-6 ± 2e-248 | c(2) = 2 log 2; flat (99.9 % below t = 20); const −2.4397 kernel +1.2886 pole +1.1537 primes −0.0026 |
| ζ(s)/(1 − 2^{−s}) | as F₂ but S ✗ (pole row Re s = 0) and Λ(2^k) = 2 log 2 | **0.363125** (same window data) | same |
| F₃ = ζ(s)(1 + 3^{−s}) | as F₂ at p = 3 | **0.560425**: −9.222916e-5 ± 3e-261 (bracket (0.55547, 0.55563]) | c(3) = 2 log 3 after 3 enters at 0.5493 |
| ζ(s)exp(c·2^{−s}), c = 1, 5, 20, 100 | E ✓ N ✓ (Λ(2) = (1 + c) log 2, Λ(2^k) = log 2) U ✓ S ✓ R ✓ (a(2^k) ≤ e^c); I ✗, Γ ✗ (L7) | **0.363125 / 0.349688 / 0.3467188 / 0.3467188** (§5.6a) | c(2) → ∞ pushes L\* → log 2/2 in the node {Γ, I} dropped |
| control: ζ(s)(1 + 2^{−s})² | N ✗ (Λ(4) = −log 2) | 0.356563: −3.678096e-5 | c(2) = 3 log 2 |

Reading: in ζ's frame the only thing an FE-less fake can change is c(2), and c(2) = 2 log 2 already crosses 0.0166 past the entry of 2 (TW's
2.68 log 2 crossed at 0.358008, W1). F₂'s window data at L < 0.549 is (ζ's frame, c(2) = 2 log 2): identical to the window data of ζ_K for
K real quadratic with 2 split, in a different frame — the frame (Γ_R², Q = √D/π) is what separates the genuine object from the fake; the
FE is load-bearing exactly through the archimedean budget.

### 5.4 Epstein mixing (degree 2): F_c = (ζ(s)L(s, χ₋₂₀) + c·L(s, χ₋₄)L(s, χ₅))/(1 + c),  Γ_C(s), q = 20, r = 1

Membership (PROVED for each c ∈ ℚ∖{−1}): Γ ✓ (§2 (ii)); S ✓ (residue L(1, χ₋₂₀)/(1+c) ≠ 0); U ✓; E ✗ for c ≠ 0 (the script prints the multiplicativity witness (2, 3), a(2)a(3) ≠ a(6), for every c run: e.g. c = 1: 0 ≠ 2;
c = −2: normalised a(2) = −3, a(3) = −4, a(6) = 6 ≠ 12); N ✗ for every c run (first negative c(n) at n = 2, 4, 12 or 36,
`fam_epstein.log`); I ✓ iff (1 + c) divides every A(n) + cB(n) in ℤ: true for c ∈ {1, −2, −3, −1/2, −4/5, −9/10, −99/100, −999/1000} and false
for c ∈ {2, 3, 10, 1/2} (checked to n = 300; for c = −k/(k+1) or integers c with (1+c) | 1, 2 it is an identity: A(n) + cB(n) ∈ (1 + c)ℤ since
A ≡ B mod 2 — the script's check to 300 is the evidence; PROVED only for c ∈ ℤ with 1 + c = ±1 and c = 1 (A + B = r_Q even)). R ✓ (bounded by
(|1| + |c|)·2d(n)/|1 + c|).

| c | normalised a(2) = (1 − c)/(1 + c) | I | **CERTIFIED L\*** | minimiser | mechanism |
|---|---|---|---|---|---|
| 1 (EP5) | 0 | ✓ | 1.495000: −3.052918e-6 (W1: 1.493945 at N = 128) | even, peak t = 3.05 | W1's: n = 9, 6, 5, 14 |
| 1/2 | 1/3 | ✗ | 1.584375: −1.698078e-5 | odd | n = 6, 9, 5 |
| 2 | −1/3 | ✗ | 1.596094: −1.388287e-4 | even, t = 14 | n = 9, 21, 14 |
| 3 | −1/2 | ✗ | 1.632519: −1.739726e-5 | | |
| 10 | −9/11 | ✗ | 1.696931: −1.352424e-6 | | |
| −3 | −2 | ✓ | 0.624844: −1.144097e-3 | odd, t = 3.4 | c(3) = −4 log 3 and c(2) = −2 log 2 with f < 0 at both |
| −2 | −3 | ✓ | **0.578438**: −1.004496e-3 ± 1e-259 | **odd**, f(log 2)/f(0) = −0.431 | c(2) = −3 log 2 (negative!) and c(3) = −6 log 3: two-sided c\* |
| −1/2 | 3 | ✓ | **0.596875**: −1.974812e-3 | even, flat | c(2) = 3 log 2, c(3) = 6 log 3 |
| −4/5 | 9 | ✓ | 0.398750: −9.963345e-4 | flat | c(2) = 9 log 2 |
| −9/10 | 19 | ✓ | 0.350938: −4.269686e-2 | | c(2) = 19 log 2 |
| −99/100 | 199 | ✓ | **0.3467188**: −5.588218e+1 | | c(2) = 199 log 2 (EPQ2's a(1) → 0 mechanism) |
| −999/1000 | 1999 | ✓ | 0.3467188: −7.014626e+2 | | |

So in the degree-2 Epstein frame (Γ_C, q = 20) the integral, pole-bearing, Ramanujan, a(1) = 1 members with E and N dropped have barrier
→ log 2/2 as c → −1 (the conductor cushion 2 log(√20/2π) is smaller than the Γ_R, q = 4 one; the crossing at c = −99/100 is at the same grid
point as F₂₀₀'s). With |a(2)| ≤ 3 the barrier is 0.578–0.597 (both signs of c(2)).

### 5.5 KP S♯₁ real self-dual entire spaces (DH-type), q = 5, 7, 11, 13  (Γ_R(s+1), Q = √(q/π), r = 0)

Basis per q (L5): one E_χ per conjugate pair of odd primitive characters, plus L(s, χ) for the real odd character when q ≡ 3 mod 4. The
a(1) = 1 slice of the span is scanned along coef = (1, t) (and (1, 0, t) for q = 11, 13). Membership of every member: Γ ✓ (L5 + mpmath
check), U ✓, R ✓ (periodic coefficients), E ✗ (witness (2, 3) printed for every member), N ✗ (first negative c(n) ∈ {2, 3, 4, 5, 6}), I ✗
(a(n) algebraic irrational: the u's), S ✗ (entire). q = 8 and q = 12 have no complex odd primitive characters; their odd S♯₁ spaces are
L(s, χ₋₈) alone, resp. the P_χL(s, χ\*) forms with imprimitive χ (not built; see §8).

| q | dim | member (coef) | normalised a(2) | **CERTIFIED L\*** | mechanism |
|---|---|---|---|---|---|
| 5 | 1 | DH | 0.2841 | none at N = 64 to L = 2.0 (W1: 1.75 at N = 192, zero-driven by 0.8085 + 85.70i) | rigid: no mixing exists |
| 7 | 2 | (1, 0) = E_χ alone | 0.0761 | 1.284550: −1.883305e-6 | n = 6, 4 (composites), peak t = 1.85 |
| 7 | | (1, −0.5) | −0.320 | 0.771094: −1.831752e-5 | c(3) = 2.16 and sign-tuned f |
| 7 | | (1, −5) | 1.461 | 0.803281: −2.230825e-6 | c(2) = 1.46 log 2 (= 1.013) with n = 4 and a sign-tuned c(3) term |
| 7 | | **(1, −2)** | **5.596** | **0.380156**: −3.402862e-3 ± 2e-247 | c(2) = 5.6 log 2; flat; a(1) → 0 nearby |
| 7 | | (1, 1), (1, 2), (1, 5), (1, ±20), (1, ±200): \|a\| ≤ 1.2 | 0.42–1.08 | none to 2.0 at N = 64 | zero-driven, unresolved at N = 64 |
| 11 | 3 | (1, 1) | 1.145 | 1.228456: −8.097681e-6 | n = 2 (c(2) = 0.79), flat |
| 11 | | (1, 2) | 1.280 | 1.122500: −5.900520e-6 | flat |
| 11 | | (1, −2) | −4.008 | **0.571875**: −8.352960e-4 | **odd minimiser**, f(log 2)/f(0) = −0.495: negative c(2) |
| 11 | | (1, 0, −1) | 2.832 | **0.557344**: −2.079847e-4 | c(2) = 1.96; flat |
| 11 | | (1, −5) / (1, −20) / (1, ±200) | 2.46 / 1.84 / 1.72–1.74 | 0.588906 / 0.674375 / 0.6941–0.7077 | flat; c(2) |
| 13 | 3 | (1, 0) = E_χ alone | 1.146 | 1.857869: −1.111576e-6 | n = 11, 2, 15, 17; peak t = 9.1 |
| 13 | | (1, −0.5) | 1.491 | 1.027969: −8.091783e-4 | n = 2, 4, 7 |
| 13 | | (1, 5), (1, ±20), (1, ±200) | 0.72–0.81 | 1.24–1.40 | flat, c(2), c(3) |
| 13 | | **(1, 0, −1)** | **10.95** | **0.352656**: −1.658900e-2 ± 3e-244 | c(2) = 7.59 (= 10.95 log 2); flat (24 % below t = 20) |
| 13 | | (1, 0, −10) | −1.750 | 1.088906: −1.351227e-4 | n = 5, 2, 6 |

The lead's question "break 0.535 within S♯₁ with a Γ-FE and a(1) = 1": yes, at q = 7 (0.380) and q = 13 (0.3527), by the EPQ2 mechanism
(the normalised a(2) is unbounded as the a(1) = 1 slice approaches a(1) = 0). These objects keep Γ, U, R and drop E, N, I, S; F_z (§5.1)
keeps everything but N and crosses earlier. The DH crossing (1.75) is special to q = 5's rigidity: the single self-dual object has |a(n)| ≤ 1
and its only defect is multiplicativity, which the window form sees through the off-line zero (W1 §4.3). Members here with |a(n)| ≤ 1.2 are
in the same regime and their crossings are not resolved at N = 64 (resolution rule N ≳ γL: a zero at height 60 needs N ≥ 100 at L = 1.7).

### 5.6 Frame facts (COMPUTED, `primefree.txt`; N = 64, step 0.005): where the prime-free form arch(Γ, Q) + r·pole first goes negative

| frame | first negative L | what it says |
|---|---|---|
| Γ_R, q = 1, r = 1 (ζ) | **0.375** | ζ's own data with c(2) := 0 is indefinite from 0.375: p = 2 is load-bearing for ζ from there on (W1 §5's "p = 2 rescues the arch-only form", located); X1a's c\*_L(Γ_R, π^{−1/2}, 1) has a positive LOWER end for L ≥ 0.375 |
| Γ_R, q = 1, r = 0 (full-divisor, q = 1) | 0.110 | b2_q1's crossing (§5.2) is this |
| Γ_R, q = 4, r = 1 (family (i)) | 1.030 | the F_z crossings at 0.35–0.47 are c(2) alone, against a frame that would stay positive to 1.03 without primes |
| Γ_R, q = 4, r = 0 (family (b)) | 0.380 | |
| Γ_R, q = 9, r = 0 (Gdiv) / r = 1 | 0.735 / 1.360 | |
| Γ_R(s+1), q = 5, r = 0 (DH) | 0.845 | DH's frame needs its prime side from 0.845; the Spira zero takes it down at 1.75 |
| Γ_R(s+1), q = 7 / 13, r = 0 | 1.660 / > 2.0 | the S♯₁ mixing fakes (§5.5) cross far below this: coefficient-driven |
| Γ_R(s+1), q = 3, r = 0 (L(s, χ₋₃)) | 0.415 | the genuine L(χ₋₃) needs its primes from 0.415 |
| Γ_C, q = 20, r = 1 (EP5) | 1.235 | |
| Γ_C, q = 3, r = 1 (ζ_{ℚ(√−3)}) / q = 4 (ζ_{ℚ(i)}) | 0.630 / 0.715 | the genuine degree-2 objects with the smallest conductors need their prime side from 0.63 |

**5.6a The FE-less non-integral family ζ(s)exp(c·2^{−s}) in ζ's frame** (`fam_noFE2.log`; membership in §5.3): CERTIFIED crossings
c = 1: 0.363125 (−6.626897e-6; the same window data as F₂), c = 5: **0.349688** (−1.889329e-5), c = 20: **0.3467188** (−1.341178), c = 100:
0.3467188 (−29.976). So the node {Γ, I} dropped has barrier → log 2/2 (≥ log 2/2 by the L3 argument in ζ's frame: for 2L ≤ log 2 the form is ζ's).

---

## 6. The lattice

Properties P\* = {E, N, I, U, Γ, S, R} (R = a(n) ≪ n^ε per Ec2; the growth clause G_ϑ is not a lattice property and is only tracked). Degree ≤ 2 throughout. Each node
P = P\* minus one or two properties; by L1 the nodes dropping U coincide with the corresponding nodes not dropping it unless E is also
dropped, so the distinct nodes are: P\*; the 6 single drops {E}, {N}, {I}, {Γ}, {S}, {R}; and the 16 pair drops with U only in {E, U}.
Outcome codes (KT-CX1 v2 §D): **(1)** collapsed by a theorem read; **(2)** barred by a certified fake with membership PROVED, B(P) ≤ L\*;
**(3)** open fake-free class of genuine L-functions (GRH-type, Siegel-routed); **(4)** undetermined.

| node (dropped) | degree 1 | degree 2 | B(P) ≤ (CERTIFIED) | by | notes |
|---|---|---|---|---|---|
| ∅ (P\*) | **(1)** {ζ}: Soundararajan (READ) with G_ϑ from L6 | **(3)** quadratic ζ_K (CORE); other members unknown | — | — | degree-2 classification open beyond q_F = 1 |
| {N} | **(2)** (adding the growth clause would collapse it to ζ by Soundararajan with N unused — Ec2's remark; not a lattice node) | (2) | **0.3467188** | F₂₀₀, F₅₀ (§5.1); also H 1.129493, F_c Epstein 0.3467188 | inf over family (i) = log 2/2 (L3) |
| {I} | **(1)** {ζ}: Soundararajan (I unused; G_ϑ from L6 since N, R, E kept) | (3)/(4): ζ_K and unknown non-integral members | — | — | the one-bad-factor family contributes nothing (L2: N ∧ S ⇒ Z = 1) |
| {Γ} | **(2)** | (2) | **0.363125** | F₂ = ζ(1 + 2^{−s}) in ζ's frame (§5.3) | convention: ζ's frame (item 0(iii)) |
| {S} | **(4)** | (4); ζ² and ζ(s)ζ(s+iτ)-type members have ζ's form (RH-true) | — | no fake: L2(c) (pole rows cost R); entire Λ ≥ 0 Euler products with Γ-FE: none known | |
| {R} | (1) CITED-SECOND only (KP without a(n) ≪ n^ε, via Soundararajan's remark): **not counted → (4)** | (4) | — | no fake: L2 (N ∧ S ⇒ Z = 1) | |
| {E} | **(4)** | (4) | — | no fake with N kept; KP S♯₁ (CITED-SECOND) makes the degree-1 class finite-dimensional per q | N on all n is the obstacle to a construction |
| {E, U} | (4) with N kept | (4) | — | EPQ2 fails N too | |
| {E, N} | (2) | (2) | 0.3467188 | F_z; Epstein c = −99/100 (same L); with I: Epstein c = −2 (0.578438), c = −1/2 (0.596875) | |
| {E, I} | (4) | (4) | — | | |
| {E, Γ} | (2) | (2) | 0.363125 | F₂ | |
| {E, S} | (4) | (4) | — | the S♯₁ entire objects all fail N | |
| {E, R} | (4) | (4) | — | | |
| {N, I} | (2) | (2) | 0.3467188 | F_z | |
| {N, Γ} | (2) | (2) | 0.3467188 | F_z (or F₂, ζ exp(c2^{−s})) | |
| {N, S} | (2) | (2) | 0.3467188 | F_z | b2_q1 (0.107) and the q = 4 full-divisor members (0.3523) also qualify |
| {N, R} | (2) | (2) | 0.3467188 | F_z; Gdiv 0.553125 | |
| {I, Γ} | (2) | (2) | 0.363125 | F₂; ζ exp(c2^{−s}) → log 2/2 (§5.6a) | |
| {I, S} | (4) | (4) | — | | |
| {I, R} | (4) | (4) | — | | |
| {Γ, S} | (2) | (2) | 0.363125 | F₂, ζ/(1 − 2^{−s}) | |
| {Γ, R} | (2) | (2) | 0.363125 | F₂ | |
| {S, R} | **(2)** | (2) | **0.352344** (full-divisor) / 1.129493 (zeros-only, via H) | ζP(2^{−s})/((1−T)(1−2T)), P = [1,2,4,4,4]; b2_q1 at 0.1071875 | the one node whose barrier depends on the convention of §1 |

**Summary by property.** (a) Every node dropping N is barred at 0.3467188 (2L = 0.6934, 7e-4 past log 2). (b) Every node dropping Γ is
barred at 0.363125 (2L = 0.7262) in ζ's frame. (c) Dropping S and R together is barred at 0.352344 (full-divisor) or 1.129493 (zeros-only).
(d) The nodes that keep N, Γ and at least one of S, R — P\*, {E}, {I}, {S}, {R}, {E, U}, {E, I}, {E, S}, {E, R}, {I, S}, {I, R} — have **no fake
on record**; among them P\* and {I} collapse to ζ in degree 1 by a theorem read, {R} by one cited second-hand, and the rest are undetermined
in degree 1 and open (ζ_K-type) or undetermined in degree 2. (e) In degree 1, {I} collapses to ζ (Soundararajan; G_ϑ from L6) and {N} is barred at 0.3467: integrality is never load-bearing in degree 1,
and Λ ≥ 0 acts only through the growth clause it implies (a degree-1 class that adds that clause collapses with Λ ≥ 0 unused: Ec2). A
degree-1 class theorem either is about ζ alone or reaches at most 2L = 0.6934.

---

## 7. Reading per target window (KT-CX1 v2 §B targets; no scoring of candidates — X2's)

- **T1, 2L ∈ (1.07, log 3), L ∈ (0.535, 0.549)**: barred below it: every node dropping N (0.3467), every node dropping Γ (0.3631), {S, R}
  (0.3523 full-divisor; under the zeros-only convention its barrier is H's 1.1295, above T1 — see T1b). Collapsed: P\*, {I} (degree 1). Open fake-free (degree 2): P\*, {I}, and the N-Γ-keeping nodes as far as ζ_K goes. Undetermined: {E}, {S}, {R},
  {E, U}, {E, I}, {E, S}, {E, R}, {I, S}, {I, R} (degree 1 and 2), {R} in degree 1. In T1 only c(2) enters, and for the undetermined nodes
  with E + I + N the window data is (Γ, Q, r, c(2) = m log 2, m ∈ ℤ≥0); a fake needs a global object with m ≥ 2 (or a frame with a small
  budget), none on record; ζ_K with 2 split has m = 2 and is the genuine object at that window (outcome (3), Siegel-routed via item 8).
- **T1b, 2L ∈ [log 3, log 4), L ∈ [0.549, 0.693)**: the same barred set; additionally the zeros-only reading of {S, R} is barred at 1.1295
  (H), which is above T1b; so under the zeros-only convention {S, R} is NOT barred below T1b (B ≤ 1.1295 only), while under the full-divisor
  convention it is (0.3523). Everything else as T1 (c(3) now enters: the p = 3 members of family (i) bar nothing new since their crossings
  0.5494–0.5506 are above the p = 2 ones).
- **T2, 2L ≥ log 4, L ≥ 0.693**: same barred set (all barriers ≤ 0.3631 except the convention-dependent 1.1295). The first window where
  multiplicativity can act (PLAN §B); the only nodes left for a multiplicative inequality are those keeping N, Γ and S or R, i.e. (degree 1)
  ζ alone, (degree 2) ζ_K-type open classes plus whatever undetermined members {E}, {S}, {R}, … may hold.

In the class form of C (scope sentence): no inequality whose premises are shared by F₂₀₀ (Euler product, integral, a(1) = 1, Γ-FE with
(Γ_R, 4), simple pole, bounded coefficients) reaches 2L = 0.6934; none shared by F₂ (same, without the FE, in ζ's frame) reaches 0.7262.
Both are below the proved KWin2 window (2L ≤ 1): the proofs that exist use ζ's sign condition and ζ's frame non-vacuously already at 2L = 1.

---

## 8. What is not established, and caveats

- **Conventions** (§1): the FE-less barriers (F₂, 0.3631) are in ζ's frame; another frame changes the number (a larger Q cushions). The pole-row
  barriers ({S, R}: 0.3523 vs 1.1295) depend on full-divisor vs zeros-only; I follow W1 and flag both. Family (i) and the S♯₁/Epstein numbers
  are convention-free (simple pole, honest Γ-FE, explicit formula).
- **Growth clause**: settled by Ec2 (Addendum 4): R = a(n) ≪ n^ε and the Euler-product growth clause is not a lattice property; node {N} is
  barred. A class that adds the clause explicitly is not a lattice node; in degree 1 it collapses to ζ (Soundararajan), and the family (i)
  fakes leave it (real roots, ϑ ≥ 1).
- **Not read**: KP 1999 (S♯₁ structure; CITED-SECOND via Zaghloul; the S₁ collapse is covered independently by Soundararajan READ, but his
  version uses a(n) ≪ n^ε), Hamburger 1921 (primary; Perelli's statement and proof sketch READ), KP 2022 (degree 2, conductor 1). Nothing in
  degree 2 is counted as collapsed.
- **Scans are N = 64 float** (grid 0.005–0.01, bisection 2e-4): they find coefficient-driven crossings (N-stable from N = 64, W1 §4.3) and miss
  deep zero-driven ones (DH-type members with |a(n)| ≤ 1.2 at q = 7, 11, 13, and DH itself). The certified values are rigorous upper bounds on
  L\*; "none to 2.0" is COMPUTED and class-restricted, not a lower bound.
- **"No fake on record" is not "no fake"**: {E}, {S}, {R}, {E, I}, {E, S}, {E, R}, {I, S}, {I, R}, {E, U} (with N kept) are undetermined. The
  one-bad-local-factor lemma L2 only shows these nodes get nothing from ζ·Z(p^{−s}); constructions with Λ ≥ 0 on all n and no Euler product,
  or with Λ ≥ 0 and two poles / no pole, were not found and not excluded.
- **Membership PROVED but not re-certified by bb** (obstruction branch (c) asks for bb's re-certification of each negative quotient); witnesses
  and JSON enclosures are on disk for that.
- q = 8, 12 DH-type spaces (imprimitive P_χL(χ\*) forms) not built; the real odd L(s, χ₋₈), L(s, χ₋₃), L(s, χ₋₇) are genuine members (GRH-type).
- Epstein integrality for c ∉ {1, −2, 0} is checked to n = 300, not proved.
- The two-sided c\* observation (§0 item 7) is handed to X1a; nothing here computes c\*.

---

## 9. Reproduce

```sh
cd cx1/X1b/out
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1   # at the SHELL level:
#   the scripts imported numpy BEFORE cx1lib set the variables, so an in-process pin came too late (lead's diagnosis, 2026-10-18: the first,
#   unpinned launch of fam_zZ.py ran 12 x 32 threads; those stale processes were killed by the lead). Every script now sets the five
#   variables at its top, before numpy. The recorded results all come from shell-pinned drivers; the family (i) batch was re-run pinned
#   at 6 concurrent (2 threads, <= 100 % CPU per process) and is identical to the record to every printed digit (out/rerun/diff_vs_record.txt)
python3 test_lib.py            # W1 reproduced to all digits (test_lib.txt)
python3 members.py             # membership cells (members.txt)
./run_zZ.sh; ./run_batch2.sh; ./run_batch3.sh    # families (i), (b), FE-less, Epstein, S^#_1, prime-free table (logs/, *.log, *.json, witness_*.npy)
```
No Lean, no git, nothing written outside `cx1/X1b/`. Inherited trees were only read. Disk free at the end: 108 GB.
