# Connes-Consani(-Moscovici) program: state-of-the-art map, 2026-10-11

`conjecture1_proved = False`. Labels: **[P]** proved, **[N]** numerical only, **[C]** conjectured or missing step, **[Prog]** programmatic.

## Verdict

No paper proves Weil positivity on any support containing a prime. The program's only proved positivity theorem is archimedean: Yoshida (1992), strengthened by Connes-Consani (2021). It covers supp g ⊂ [2^{-1/2}, 2^{1/2}], i.e. ladder half-width L = (log 2)/2 = 0.3466, and only the **pole-free class** ĝ(i/2) = 0. Connes' 2026 survey calls Yoshida's proof "a numerical analysis". CC's proof is computer-assisted in floating point (Toeplitz spectra, an L¹ kernel bound ≈ 0.00122) with no interval enclosure. So the rung is a natural Telperion target: a proved theorem whose published proofs are uncertified. Since 2021, everything beyond the first prime is conditional or numerical. The best is Zeta Spectral Triples (Nov 2025): a proved conditional theorem giving real-rooted approximants from Euler products over p ≤ λ², with numerics matching the first zero to 1e-55 at λ² = 13. Its two missing steps (simple-even lowest eigenvalue of QW_λ; convergence to Ξ) are open. The Arda ladder's "zero-sum floor" is CC's ε(λ), already measured in 2021: a rediscovery, not a new obstruction. **Recommended rung:** kernel-checked pole-free archimedean positivity at L = (log 2)/2 via a Galerkin plus tail certificate, not via prolates. It is past PR #604's L ≤ 1/10 but only in a codimension-one subclass, and it cannot separate ζ from Davenport-Heilbronn.

## 1. The archimedean theorem (Q1)

**Statement [P]** ([arXiv:2006.13771](https://arxiv.org/abs/2006.13771), Selecta Math. 27 (2021) no. 4, paper 77). Let g ∈ C_c^∞(R*_+) be supported in [2^{-1/2}, 2^{1/2}] with ĝ(i/2) = 0 and ĝ(0) = 0. Here ĝ(s) = ∫ g(u) u^{-is} d*u. Then

  W_∞(g * g*) ≥ Tr(ϑ(g) S ϑ(g)*) ≥ 0,

where W_∞ = −W_R is the archimedean distribution, ϑ is the scaling action on L²(R)_ev, and S projects onto the Sonin space. The Sonin space consists of even functions that vanish on [−1, 1] together with their Fourier transform (Thm 1, p. 3). Thm 6.11 drops ĝ(0) = 0 at the price of −c|ĝ(0)|² with c = 4γ/log 2. Remark 6.12 shows the best c satisfies 13 < c < 17.

- **Plain positivity is Yoshida's [P]**: "On Hermitian forms attached to zeta functions", Adv. Stud. Pure Math. 21 (1992) 281-325, Thm 1: W_∞(f) ≥ 0 for positive-definite f on (1/2, 2) with f̂(±i/2) = 0. Credited in CC's intro and in Connes' survey ([arXiv:2602.04022](https://arxiv.org/abs/2602.04022) §4.1).
- **Threshold and variable.** Multiplicative: g on [λ^{-1}, λ], λ = √2, so f = g*g* on [1/2, 2]. With x = log u, **L = log λ = (log 2)/2 = 0.34657**, exactly the ladder's half-width (CCM 2025 write L = 2 log λ for the full length). The p = 2 term sits on the closed boundary and vanishes by continuity.
- **Pole condition.** f̂(±i/2) = ĝ(±i/2)·conj(ĝ(∓i/2)), so ĝ(i/2) = 0 alone kills both pole terms. This is a proper subclass of the Arda goal-node class, which keeps the indefinite rank-2 pole terms.
- **Proof architecture [P, computer-assisted, not certified].** The vanishing conditions turn into the operator Q = −(ρ∂_ρ)² + ¼, which turns the remainder into −2·Id plus a Hilbert-Schmidt K (Thm 3.6). Prolate functions PS_{2n,0}(2π,·) move it into the Sonin trace (Thm 4.7). Eleven prolate terms fit the kernel to 2.4e-12 (Lemma F.1, proved). A Toeplitz discretisation then guesses a finite-rank T with ‖K − T‖ ≲ 0.00122 by "computer calculation" (eq. 115). Since λ_max(K) ≈ 1.05158 > 1, one direction must be conditioned out, which is why ĝ(0) = 0 or the c|ĝ(0)|² correction is needed.
- **Elementary sub-rung [P]**: CC Cor 3.8/Rem 3.9 (Boas-Kac) reach f-support s = 0.1404, i.e. L ≈ 0.07, already below PR #604's L ≤ 1/10.
- **Past the first prime: nothing proved.** The tools "make sense in the general semi-local case" [Prog]; no paper proves positivity for any S ∋ p.

## 2. Later papers (Q2)

| Paper | Main result | Status | Distance to full Weil positivity |
|---|---|---|---|
| Connes-Consani, *Spectral triples and ζ-cycles*, [arXiv:2106.01715](https://arxiv.org/abs/2106.01715), Enseign. Math. 69 (2023) 93-148 | A ζ-cycle is a circle C = R*_+/μ^Z of length L = log μ on which Σ_μE(S_0^ev) is not dense in L²(C). Thm 1.1: the scaling spectrum on the orthogonal complement consists of critical zeros, and every circle of length k·2π/s with ζ(½+is) = 0 is a ζ-cycle. | Thm 1.1 **[P]**. The 31 zeros from the perturbed spectral triple are **[N]**. | It concerns only zeros already on the line and gives no positivity. |
| Connes-Moscovici, *Prolate spheroidal operator and zeta*, [arXiv:2112.05500](https://arxiv.org/abs/2112.05500), PNAS 119 (2022) | Negative prolate eigenvalues off [−λ, λ] have Sonin eigenfunctions and UV growth like squared zeta zeros. | **[P]** for the spectral asymptotics, **[N]** for the match. | Ultraviolet only, no positivity. |
| Connes-Consani-Moscovici, *Zeta zeros and prolate wave operators*, [arXiv:2310.18423](https://arxiv.org/abs/2310.18423), Ann. Funct. Anal. 15 (2024) no. 4, paper 87 | Semilocal prolate operator. The semilocal Sonin space is proved stable as places are added. A metaplectic/Jacobi picture. | **[P]** structural, **[Prog]** for positivity. | It proposes comparing an automatically positive trace with the semilocal Weil functional. That comparison is not carried out. |
| Connes-van Suijlekom, *Quadratic forms, real zeros and echoes of the spectral action*, [arXiv:2511.23257](https://arxiv.org/abs/2511.23257), CMP 406 (2026) | Thm 1.2/6.1 assumes a real distribution on [0, L] whose form is lower-bounded, with a simple isolated bottom eigenvalue and even eigenvector ξ. Then ξ̂ has only real zeros. It is proved via the Carathéodory-Fejér corollary (PSD Toeplitz of corank 1 has unimodular kernel roots) plus Hurwitz. | **[P]** | This is the self-adjointness engine. It makes zeros real, but only after the "simple-even" hypothesis is verified. |
| Connes-Consani-Moscovici, *Zeta spectral triples*, [arXiv:2511.22755](https://arxiv.org/abs/2511.22755), EMS Lect. Math. (2026) | Thm 1.1: if the smallest eigenvalue ε_N of QW_λ restricted to 2N+1 modes is simple with an even eigenvector, then a rank-one perturbation D_log^(λ,N) is self-adjoint. Its regularised determinant is ∝ ξ̂, whose zeros are all real. | Theorem **[P]** but conditional. Spectral agreement **[N]**. Convergence **[C]**. | Missing steps (§8): (a) simple-even for QW_λ; (b) ξ_λ ≈ k_λ = E(h_λ). Together these would give ξ̂_λ → Ξ and RH by Hurwitz. |
| Connes, *The Riemann Hypothesis: past, present and a letter through time*, [arXiv:2602.04022](https://arxiv.org/abs/2602.04022) (2026) | Survey. Fact 6.4: k̂_λ → Ξ uniformly on substrips, with error c·λ^{−½−α}(1−2α)^{−1} on Im z = α. | Fact 6.4 is stated as a consequence of classical prolate-to-Hermite estimates. Treat it as **[P]**, sketch-level. §6.6 restates both missing steps as open. | Same as above. |
| Connes-Consani geometry papers 2022-2026: Riemann-Roch for Spec Z, Jacobian of Spec Z, [arXiv:2606.06604](https://arxiv.org/abs/2606.06604), [arXiv:2609.00299](https://arxiv.org/abs/2609.00299); list at [alainconnes.org](https://alainconnes.org/publications/) | Riemann-Roch equalities, adele class space as monoidal Picard extension, absolute curves. | **[P]** own statements, **[Prog]** for RH. | No intersection pairing with a Hodge-index inequality. |

**Low zeros reproduced to precision improving with L?** Numerical only **[N]**. ZST §6 first-zero errors are 3.4e-50, 2.4e-55 and 1.1e-60 at λ² = 12, 13, 14. Groskin ([arXiv:2605.20224](https://arxiv.org/abs/2605.20224), not refereed) reports 1.5e-168 at cutoff 67. No theorem gives a rate. Śliwiński ([arXiv:2601.12133](https://arxiv.org/abs/2601.12133), 7 pp., not refereed) says the discrepancy "either appears to or can be proven to be" inverse-logarithmic. ζ-cycles are exact at special lengths only because those lengths are built from known zeros.

**Relation to the Arda ladder.** QW_λ in ZST (eqs. 3.10-3.16) is the full Weil form, with poles W_{0,2}, all p ≤ λ² and W_R, on L²([λ^{-1}, λ]). So the ladder's λ_min(L) at L = log λ is CC's ε(λ) up to normalisation. CC measured ε(λ) → 0 exponentially in μ = λ² (survey Fig. 1); only the ladder's Davenport-Heilbronn comparison is new.

## 3. Arithmetic-surface programs (Q3)

None of these four gives a candidate Spec Z × Spec Z carrying an intersection pairing with a proved positivity.

- **Deninger [Prog].** Deninger conjectures a foliated dynamical system whose Lefschetz formula is the explicit formula. [arXiv:1807.06400](https://arxiv.org/abs/1807.06400) (v4 2024) builds candidates from rational Witt vectors. Morishita [arXiv:2508.15971](https://arxiv.org/abs/2508.15971) links them to CC's adelic spaces for abelian fields.
- **Haran [Prog].** [arXiv:1508.04636](https://arxiv.org/abs/1508.04636) (Mem. AMS 246) contains an "arithmetical surface" object. No intersection theory is proved on it.
- **Borger [Prog].** [arXiv:0906.3146](https://arxiv.org/abs/0906.3146) treats F₁-structure as Λ-structure, which gives the Witt-vector product. No pairing and no RH claim.
- **Kucharczyk-Scholze [P, not RH].** [arXiv:1609.04717](https://arxiv.org/abs/1609.04717) is Deninger's input and has no zeta content. I found no Clausen-Scholze statement about an arithmetic surface with a pairing.

## 4. Formalization (Q4)

- **Nothing found** in Lean, Coq or Isabelle on prolate functions, Sonin space, the CC/Yoshida theorem or Carathéodory-Fejér. I searched GitHub Lean code and the web.
- The Lean Zulip thread "Weil Positivity Criterion" ([archive](https://leanprover-community.github.io/archive/stream/116395-maths/topic/Weil.20Positivity.20Criterion.html), Aug 2025) holds only a GPT-generated statement with opaque definitions.
- `psinary-sketch/SIDE-global-section` counts finite-place "Sonin dimensions" with decide-only Lean. It has no analytic content. MATHFORGE [#262](https://github.com/grandchallenge/MATHFORGE/issues/262) is a prose audit of ZST.
- Mathlib, from memory and worth a spot-check, has the Fourier integral, Gamma, AddCircle Parseval and Hermitian spectral theory. It lacks digamma (the island has psiR), prolates and trace-class traces.

## 5. Deliverable (Q5): smallest new rung

**Target theorem (Yoshida 1992 Thm 1, CC 2021 Thm 6.11 form), in Arda conventions.** Let g ∈ C_c^∞(R) with tsupport g ⊆ [−L, L], L = (log 2)/2, and ∫ g(x) e^{-x/2} dx = 0 (ĝ(−i/2) = 0, sign per Arda's transform convention). Then 0 ≤ Re weilForm(autocorr g).

On this class the prime side vanishes (RvMBridge31 already does this for 2L ≤ log 2) and the pole side vanishes. Q reduces to (1/2π)∫|ĝ(r)|² Φ(r) dr with Φ(r) = Re ψ(¼ + ir/2) − log π. Note Φ(0) = −5.372 and Φ changes sign at r₀ = 6.2898.

- **Why this one.** Proved, concrete, and its published proofs are uncertified numerics. It is 3.5x PR #604's half-width, but in a codimension-one subclass. The goal node's full-class window is a different, much tighter statement (margin 1.3e-3‖g‖², no literature proof).
- **Margin.** Earlier project numerics: 0.547‖g‖² at this L. A scratch Galerkin run here gives the same order (0.07 to 0.7, cutoff-dependent, not converged). That is about 10% slack against |Φ(0)|, unlike the full class.
- **Do not route through prolates.** That route proves the stronger Sonin-trace inequality and needs prolate expansions, Toeplitz spectra and trace-class operators. Use the CC "Q-trick" directly: g = (½ − D)h with h ∈ H¹₀[−L, L], so |ĝ|² = (¼ + r²)|ĥ|². The form becomes ⟨h, Mh⟩ with symbol (¼ + r²)Φ(r).
- **Recommended route: Galerkin plus tail certificate.**
  1. Bound Φ below by an Arb-certified piecewise function (psiR_ge_series is on the island).
  2. Split the symbol into c₁r² on |r| > R minus a band-limited bump with smooth kernel κ_R(x − y). Prolates live here, but only as matrix entries.
  3. In the Dirichlet sine basis the Laplacian is diagonal, (nπ/2L)²; κ_R gets interval-enclosed entries and a Hilbert-Schmidt tail bound.
  4. A Schur-complement lemma reduces positivity to a rational N×N LDL certificate (PSD Gram / FiniteDecide emitters) plus a Wirtinger/Parseval tail lemma.
- **Scratch check, numerical only.** The crudest version closes only up to L ≈ 0.236. It uses |ĥ|² ≤ 2L‖h‖² on |r| < r₀, plus Poincaré, and no Galerkin. So the sharp window genuinely needs the finite-matrix step. Even so, L ≤ 0.236 is a cheap intermediate rung in the pole-free class.
- **Rough cost.** Arda already has weilForm, the r-space representation (E6Bridge31), psiR series, and prime vanishing at 2L ≤ log 2. New work:
  - the Q-trick reduction and its support lemma, which is small;
  - a sine-basis Parseval/Wirtinger tail lemma, which is medium;
  - Arb enclosures of N² entries, about N ≈ 20 to 40, with a Comparator-checked emitter;
  - the Schur-complement assembly.

  Guess: 2 to 3 times the E6Bridge31-34 effort.
- **Secondary option.** The finite Carathéodory-Fejér corollary (CvS Prop 2.2) is proved, algebraic and cheap to formalize. It is a tool, not a rung: it gives real zeros of a fixed Weil-Galerkin approximant, not of ζ.

**What it would NOT give.**
- No prime enters, so the ladder result applies: no rung below L ≈ 1.86 separates ζ from Davenport-Heilbronn.
- It does not touch either ZST missing step.
- It does not give the goal node's full-class window.
- It is not semilocal positivity, which is open for every S containing a prime.

## Correction (2026-10-11, coordinator)
The "recommended rung" above is REDUNDANT for the Arda project. Main already kernel-proves a STRONGER statement:
`telperion/examples/rvm_bridge/lean/KWin_Bridge.lean` `weil_positivity_prime_free_window` (every C_c^infinity g, pole terms
kept, 2L <= log 2; node MM_weil_positivity_prime_free_window proved, comparator-recorded, granted, 2026-09-24), and
`KWin2_BridgeHeavy.lean` extends Weil positivity past the first prime to 2L <= 1. The Yoshida / Connes-Consani pole-free
archimedean theorem follows as a short corollary (the pole terms vanish when ghat(i/2) = 0). The literature finding stands
(no published certified proof); the project's KWin certificate is such a proof, at least for C_c^infinity test functions.
