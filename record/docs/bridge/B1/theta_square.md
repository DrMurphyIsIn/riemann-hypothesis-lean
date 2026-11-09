# BRIDGE B1 `theta-square`: van der Geer–Schoof h⁰ lifted to two legs (2026-10-14)

AI work (agent `theta-square`). Nobody, human or agent, has reviewed it. conjecture1_proved = False. A reformulation of RH is not progress.
Labels: PROVED (argument given here, or an elementary standard fact), COMPUTED (script and output named), CITED-READ (read in the primary text this session; location given), UNVERIFIED (from memory), CONJECTURED.

## Summary (6 lines)

1. **FF calibration fails for the rank-2 lift.** Over F_q(C), rank-2 vdG–S data are rank-2 bundles on C. Their χ is affine in n, so the derived pairing is B ≡ 0 and the Hodge test fails on 20/20 true curves. The graded lift Sym^n gives C × P¹: every curve, fake, DH object and twist passes, so G2, G3 and G5 FAIL. Only the push-forward pr₁*O(nD) reproduces Weil's sign, and that construction *is* C × C (PROVED; COMPUTED in the harness).
2. **The precise failure point.** The calibrating lift needs the second leg as a curve over the first leg's function field, F_q(C)(C). Over Q this would be Spec Z̄ as a curve over the generic point of Spec Z̄. Since Z ⊗_Z Z = Z, no such object exists. This is exactly obligation (H) / 𝒦 of twoleg/B. Every two-leg lattice family that does exist has fixed rank, so its derived pairing is ≡ 0 (PROVED; COMPUTED).
3. **The sign mechanism works only under a MODIFIED eff axiom, and even then carries no content (see §6: with RRSquare as written, eff, rr and bound/domain all fail).** Bounded h⁰_θ plus a threshold form of effectivity runs Grothendieck's argument in `RRSquare.hodge_index`. On the only graded two-leg theta family, P¹_Z = Sym^n(Z²), this gives a true Hodge index. But NS is the hyperbolic plane, the primitive part of the graph span is 0, and the Gram is the same matrix in every world, so G2–G5 all FAIL (COMPUTED).
4. **The graph-class numbers do not match.** The index count Γ_n·Δ = n − 1 is the product of the proved local terms 1/|1−u|_p at the rational point u = n, which the product formula collapses to |1 − n|_∞. It is not Λ(n)n^{−1/2} (correlation −0.39). The count pairing is the alternating H₁ form of the torus R²/Z², which has no symmetric part (COMPUTED).
5. **Δ² is derived from Poisson self-duality, but carries no sign.** 2(log Z_∞)′(½) for the vdG–S effectivity e^{−πt²} equals c_∞ = −5.37218341922566558 to 20 digits. The same functional gives DH the value of the genuine L-functions with its Γ-factor (−0.62115), and gives the RH-violating FK5 exactly its (2−2g)log q. So the derivation is functional-equation-only, as gates 11–12 found (PROVED; COMPUTED).
6. **New fake EP5 shows the two theta axioms cannot carry the sign.** The theta-square's own graph zeta at λ² = 5 is the Epstein zeta of x² + 5y² = ζL(χ₋₂₀) + L(χ₋₄)L(χ₅). It has h⁰ ≥ 0 and exact Poisson RR, yet has zeros off the line, the first at 0.9376669067 + 29.9833952352i, verified from the theta side alone (COMPUTED). **Verdict: NO.**

---

## 0. Inputs read

- **van der Geer–Schoof, primary text** (arXiv math/9802121v3, saved as `refs/vdgs.pdf` and `refs/vdgs.txt`). CITED-READ:
  - §3: e(D) = exp(−π‖1‖²_D) and h⁰(D) = log Σ_{f∈I} e^{−π‖f‖²_D}.
  - Prop. 1: RR h⁰(D) − h⁰(κ−D) = deg D − ½log|Δ|, proved by Poisson. The authors add: "We do not have a definition of h¹(D) without recourse to duality."
  - §4: Z_F = ∫ e(D)N(D)^{−s} dD gives Γ-factors times ζ_F.
  - Prop. 3: degree bound, conditional on a maximum at O_F (trivial for Q).
  - Prop. 4: η(Q) = π^{1/4}/Γ(3/4).
  - §5 end: Clifford "comes down to studying h⁰ on a space parametrizing bundles of rank 2".
  - §8: rank-r bundles with χ(M) = −log covol, RR via Poisson.
  - §9: h⁰(L) on arithmetic surfaces, with no h¹.
- **Plan and published map.** PLAN.md; obstruction paper.tex: 'What an analogue over Q must supply' (items (i)–(v)), the RR-square collapse theorem, the guard definitions, the gate 10–12 subsections, and 'The sharpened missing piece and the kill tests' (M1, kill tests 1–11). CITED-READ.
- **Two-leg memos.** twoleg/B/local.md (model Γ_{a,b} = q^{min}Γ_{b−a}; (K)/(E)/(H); FK5) and twoleg/C/harness.md with harness.py. CITED-READ; the harness was imported read-only.
- **Lean.** `RRSquare.lean` on Arda origin/main, read with `git show`. Fields used: `h0_nonneg`, `h1_nonneg`, `rr`, `eff`, `compat`, `bound`, `domain`. CITED-READ.
- **Prior notes, cited and not redone.**
  - scale1/J/jacobian.md C2: Bost theta gives genus 0.
  - [Arda checkout]/research_notes/…/arakelov_positivity.md: Faltings–Hriljac.
  - next/abs/sphere.md §3.5: "Arakelov adjunction 0".
  - Kill test 7's "Arakelov (gives 0)".

## 1. Choices, made explicit (task 1)

| object | definition used here |
|---|---|
| two-leg divisor D | a positive form Q_D on Z². Diagonal: Q_D = diag(e^{−2x}, e^{−2y}), i.e. one archimedean coordinate per leg. Off-diagonal entries are the coupling. These are the rank-2 Arakelov bundles of vdG–S §8 for F = Q. |
| h⁰(D), κ − D | h⁰(D) = log Σ_{v∈Z²} e^{−πQ_D(v)}. κ − D is the dual lattice (Z², Q_D^{−1}), since κ_Q = 0 and |Δ| = 1. |
| nD | Q_{nD} = expm(n·logm Q_D). This is the log-additive group law; it is n·D in the rank-1 case. |
| fibres, graphs, Δ | f₁ = Z(1,0), f₂ = Z(0,1). Γ_{a/b} = Z(b,a), the Z-points of the line {(x, λx)}, λ = a/b ∈ Q₊^×. Δ = Γ₁. |
| graded lift (V2) | E_n(D) = Sym^n(Z², Q_D) with the symmetric-power metric ‖X^aY^b‖² = (a!b!/n!)e^{−2(ax+by)}, i.e. H⁰(P¹_Z, O(n)). |
| graph zeta (V4) | the Mellin transform of t ↦ Θ(t·Q_λ) − 1 along the ray of Q_λ = diag(1, λ²). |

No zeros are used anywhere. The only arithmetic inputs are Z², Poisson summation and the Gaussian.

## 2. FF calibration, done first (task 4; `t1_ff_calibration.py` → `out/t1_ff_calibration.{txt,json}`)

Over F_q(C), vdG–S h⁰ is dim H⁰ and their RR is ordinary RR (vdG–S §4, CITED-READ). The two-leg lifts specialise as follows.

**V1: rank-2 data on the curve.** E_D = O(D₁) ⊕ O(D₂), optionally a nonsplit extension, which has the same χ.
- χ(E ⊗ L^n) = deg E + 2n·deg L + 2(1−g) is affine in n. So the Grothendieck polarisation gives B ≡ 0 on all classes (PROVED: RR on C).
- Harness, with B = 0 on [f₁, f₂, Γ_n, |n| ≤ 4]:
  - h·h = 0, so the Hodge test fails on **0/20 true curves**.
  - G2 FAIL. G5 FAIL (TSI 0). (The harness's "G3 PASS" here is an artefact: everything fails.)
- COMPUTED. **This is the stop condition of PLAN item 4 for the literal rank-2 lift.**

**V2: graded rank growth from a rank-2 bundle.** Sym^n(O ⊕ O) on C gives the ruled surface C × P¹.
- NS = Zf₁ ⊕ Zf₂, since Hom(J_C, J_{P¹}) = 0. The graph of a degree-d map C → P¹ is f₂ + d·f₁ (PROVED).
- Harness: 20/20 curves pass. **FK1, FK2, FK4, FK5 and DH1–DH3 also pass.** 0/15 point twists fail.
- G2, G3 and G5 FAIL. COMPUTED.

**V3: rank growth with the second leg a curve over the first leg's function field.** E_n = pr₁*O(nD) for D on C × C.
- By Leray, h⁰(C, E_n) = h⁰(C×C, nD), so this **is** C × C (PROVED).
- Harness:
  - curves 20/20 pass;
  - FK1, FK2, FK4, FK5 and DH1–DH3 fail (FK5 with primitive λ_max = 4.3e−4);
  - FK3 passes, being on the circle, as expected;
  - point twists fail 15/15.
- G2, G3 and G5 PASS (TSI 0.997, 100% flips). COMPUTED, reproducing twoleg/C §2(b) with FK5 added.

**Reading.** The theta formalism calibrates only in its V3 form, and V3 consumes the function field F_q(C×C) = F_q(C)(C). That is precisely twoleg/B's datum 𝒦 (H1–H3).
- The Q counterpart would need Spec Z̄ to be a relative curve over the generic point of Spec Z̄.
- Z ⊗_Z Z = Z, so the fibre product is the diagonal. This is kill test 9's "base with π₀ = Z collapses".
- V3 over Q is therefore **undefined**. Every rank-growing theta family that does exist over Q is a genuine arithmetic surface X → Spec Z̄ (§4).

## 3. The Q constructions and their derived numbers (tasks 1–2)

### 3.1 Rank 1 sanity check (`t2_theta_rank1.py` → `out/t2_theta_rank1.txt`; COMPUTED)

- RR h⁰(x) − h⁰(−x) = x holds to 1e−39 on x ∈ [−3, 4].
- η(Q) = ω to 5e−42. h⁰(κ) = log ω = 0.08290152003.
- **Which RRSquare axioms hold.** Here Div = Arakelov divisors of Q, with Pic ≅ R via deg.

  | axiom | status | reason |
  |---|---|---|
  | `h0_nonneg` | holds | h⁰ > 0 everywhere, e.g. 3.25e−222059 at x = −6 |
  | `bound` | holds | h⁰(x) ≤ max(x, 0) + h⁰(0) |
  | `eff`, literal | FAILS | h⁰ > 0 also in negative degree. This is Bost's filter, as in scale1/J C2. |
  | `eff`, threshold form (h⁰ ≥ 1 ⇒ deg > 0) | holds | h⁰ = 1 at x* = 0.99999999983 |
  | `domain` | FAILS | h⁰(0) = 0.0829 > h⁰(−1) = 1.7e−10 |

- `RRSquare.hodge_index` only ever uses eff at a point where it has already shown h⁰(m·v) ≥ 1. So **bounded + threshold-eff runs Grothendieck's argument for theta-type h⁰** (PROVED by inspection of the Lean proof). The available mechanism is therefore not the obstacle.
- χ(nD) = nx, with fitted n² coefficient ≈ 1e−16. So B = 0, the genus-0 RR of scale1/J C2, and the Hodge index reads 0 ≤ 0.

### 3.2 Two legs, fixed rank (`t3_theta_rank2.py` → `out/t3_theta_rank2.txt`; COMPUTED)

- **(a) Exact 2D Poisson RR.** h⁰(Q) − h⁰(Q^{−1}) = −½ log det Q to 5e−31 on random forms, and h⁰ ≥ 0.
- **(b) The polarised pairing vanishes.** χ(nD) − nχ(D) has fitted n² coefficient ≤ 4e−13.
  - PROVED: χ = −½ log det is a character of GL₂(R), hence linear on one-parameter groups. So B ≡ 0 on all two-leg data, couplings included.
  - The same holds in every fixed rank. That includes the "two legs" of a real quadratic field (Spec O_K̄ with two infinite places, vdG–S Fig. 3–4), which is again a curve.
- **(c) Graph-class pairings.**
  - **Index count.** [Z² : Γ_λ + Γ_μ] = |ad − bc| = |ω(Γ_λ, Γ_μ)|, where ω = det is the **alternating** intersection form on H₁ of the real torus R²/Z².
    - Its symmetric part is identically 0.
    - |ω| is not bilinear: |ω(f₁+f₂, f₁+f₂)| = 0 ≠ 2.
    - So no NS-type symmetric pairing comes out, and a Hodge index cannot even be stated (COMPUTED).
  - **Fibres and Δ-row in counts.** Γ_n·f₁ = n, Γ_n·f₂ = 1 and Γ_n·Δ = n − 1. This is the q → "n" shadow of the FF table (Γ·f = q^n; N_n).
  - **Product-formula identity.** Γ_n·Δ = n − 1 = Π_p 1/|1−n|_p: the proved local Lefschetz terms loc_p(u) = 1/|1−u|_p of twoleg/B, evaluated at the *rational* point u = n, which the product formula collapses to the archimedean |1−n| (PROVED; COMPUTED n ≤ 16).
  - **Comparison with Weil.** Weil's Δ-row integrates loc_p over idèle shells and gives Λ(n)n^{−1/2}. Over n = 2..16, corr(log(n−1), Λ(n)n^{−1/2}) = −0.386. The theta-square sees Q^× points, not the idèle class flow, so its Δ-row is the (K)-type product-formula identity: blind to sign, positions and twists (local.md §3.3).
  - **Arakelov restriction degree.** deg(D|Γ_{a/b}) = −½ log(b²e^{−2x} + a²e^{−2y}) (exact rank-1 RR on the sublattice, residual 0 to 15 digits). This is a Fubini–Study height of (b:a), which points to §3.3.

### 3.3 Graded lift: P¹_Z (`t4_graded_P1.py` → `out/t4_graded_P1.txt`)

**Why this is the only graded lift (PROVED, elementary).** An n² term in χ needs rank growing with n. A graded ring generated in degree 1 by the rank-2 lattice is a quotient of Sym(Z²), which is P¹_Z or a subscheme of it. So the only nontrivial graded two-leg theta-square is P¹_Z, the "ruled cyclotomic surface" of the paper's TWOLEG subsection.

**Results** (COMPUTED unless labelled):
- **(a) RR and the Grothendieck inequality.** Poisson RR on E_n holds for n = 1, 2, 3 (residual ≤ 1.5e−16), and h⁰(E_n) ≥ χ(E_n) in every case. This is Grothendieck's inequality with the theta h¹ := h⁰(E_n^∨) ≥ 0.
- **(b) The quadratic term.**
  - χ(E_n(x, y)) = ½n²(½ + (x+y)) + O(n log n), with Ĥ² = 0.4999999 from the fit (n = 40..200).
  - PROVED exactly: χ(E_n(x, y)) − χ(E_n(0, 0)) = (x+y)·n(n+1)/2.
  - So **the two legs enter only through x + y**, as the fibre class ((x+y)/2)F. The ratio x − y is the torus action λ, an automorphism, and is invisible. This is the "inert second leg" of twoleg/C design (i), seen from the theta side.
- **(c) Graph classes.**
  - The graph classes are the sections P_λ = (1:λ), each ≡ H + h(λ)F.
  - On span{F, H, P_λ (7 labels)} the Gram has inertia (1, 7, 1), and the Hodge test gives primitive λ_max = 2e−15, i.e. 0. The sign holds, saturated, with nothing in it.
  - The finite parts log|ad − bc| are cancelled by the archimedean Green terms to h(λ) + h(μ) (product formula). Faltings–Hriljac gives primitive square = −2ĥ_NT on Jac(P¹_Q) = 0 (UNVERIFIED citation, from memory; the computation does not use it).
- **(d) Δ².** Δ² = 2h(1:1) = log 2 = 0.693 by adjunction with the FS metric. Rescaling the metric on ω shifts it: the δ-torsor of gates 11–12. The Δ-row is Δ·P_n = ½log 2 + ½log(1+n²): smooth in n, with no Λ.

### 3.4 Δ² from Poisson self-duality (`t5_delta2_cinf.py` → `out/t5_delta2_cinf.txt`; task 2)

| candidate Δ² at ∞ | value | − c_∞ |
|---|---|---|
| D1: −deg κ_Q (Arakelov adjunction; vdG–S κ has x_σ = 0) | 0 | +5.372 |
| D2: 2 − 2h⁰(κ) (theta genus, log ω) | 1.83420 | +7.206 |
| **D3: 2(log Z_∞)′(½), with Z_∞(s) = ∫e^{−πt²}t^s dt/t = ½Γ_R(s) (vdG–S §4)** | **−5.37218341922566558** | **0 (20 digits)** |

- **The Poisson self-dual point derives c_∞ exactly.** PROVED: Z_∞ = Γ_R/2, and ξ′/ξ(½) = 0 gives Γ_R′/Γ_R(½) = −ζ′/ζ(½). The effectivity-Mellin check holds to 18 digits at s = ½, 2 and ½ + 7i.
- This is also how W_∞ itself arises (the log-derivative of the same Mellin transform on the critical line). So kill test 7's "kernel plus constant" is met **in exactly the sense in which the explicit formula already meets it**.
- **It carries no sign.** The same functional gives:

  | object | value of the functional |
  |---|---|
  | DH (Γ_R(s+1), conductor 5) | −0.621152853202, identical to the genuine L-functions with that Γ-factor |
  | G2_F5 | −2 log 5 = (2−2g) log q |
  | FK5 (golden-ratio Frobenius, RH false) | 0 = (2−2g) log q |

  So it is DH-blind and FK5-blind: the functional equation, as in O49. Answer to "is Δ² derived from Poisson self-duality?": **yes, and that is exactly why it is sign-free.**

### 3.5 The fake EP5 (`t3_theta_rank2.py` (d), `t3b_epstein_zeros.py` → `out/t3b_epstein_zeros.txt`; COMPUTED)

- **The graph zeta is an Epstein zeta.** The graph Mellin transform of the two-leg theta along the ray of diag(1, λ²) is π^{−s}Γ(s)Z_{x²+λ²y²}(s) (checked to 1e−26 / 2e−16).
  - At λ = 1 it is 4ζ(s)L(s, χ₋₄), i.e. Q(i).
  - At λ² = 5 it is ζL(χ₋₂₀) + L(χ₋₄)L(χ₅) (genus theory for disc −20, class number 2). The identity is checked against the direct lattice sum at s = 2, 3.
- **Its zeros.** Λ(s) = (√20/2π)^sΓ(s)Z(s) = Λ(1−s) holds to 1e−58.
  - The scan of 1/2 < σ ≤ 1.2, 0 < t < 200 finds **18 off-line zeros**, the first at **0.9376669067 + 29.9833952352i**. Next: 0.8231873 + 44.0001i, 0.6349076 + 46.7584i, …
  - **Independent confirmation.** At the first two zeros, the theta side ∫(Θ_Q(t) − 1)t^{s−1}dt (continued by subtracting the Poisson main term; no L-function code) reproduces the L side to relative 1e−21 at ρ + 0.05 and ρ + 0.05i, and vanishes at ρ to the quadrature floor.
  - The mirror zeros 1 − ρ̄ vanish too.
- **What EP5 shows.** The lattice (Z², x² + 5y²) has h⁰ ≥ 0 and exact Poisson RR exactly as (Z², x² + y²) does.
  - So **"h⁰ ≥ 0 + exact RR" cannot by itself imply RH-type positivity for the objects it produces.** EP5 is the theta-formalism counterpart of FK5 (FE + Euler product + effectivity, yet off the circle), and gives G3 at the level of the construction's own fibres.
  - Davenport–Heilbronn's 1936 theorem on such Epstein zetas: UNVERIFIED citation, not used.
- **Twists.** Prime-phase twists that are not Hecke characters are not additive characters of the lattice, so Poisson does not transform them. The construction is undefined for them, not sign-sensitive to them. Only the Hecke-character twists survive, matching O52, "realisable twists are Hecke characters" (PROVED, elementary).

## 4. The sign (task 3) and the amended G1 / guards (`t6_q_harness.py` → `out/t6_q_harness.{txt,json}`)

**Does h⁰ ≥ 0 plus RR force a Hodge index via the RRSquare axioms?**

| lift | χ(nD) | axioms | Hodge index obtained | content |
|---|---|---|---|---|
| V1, V1′ (fixed rank: two-leg lattices, real-quadratic two legs) | affine | bound + threshold-eff hold; literal eff and domain fail (§3.1) | 0 ≤ 0 | none (B ≡ 0) |
| V2 = P¹_Z (graded) | ½n²D̂² + O(n log n) | the h⁰_θ(E_n^∨) ≥ 0 inequality holds (§3.3a). RRSquare's `rr` needs the exact form ½n²B − ½na + χ, and the n log n term needs the o(n²) variant, (H3) of local.md. | yes: the arithmetic Grothendieck argument; consistent with Faltings–Hriljac | none: primitive span 0, world-independent |
| V3 (would calibrate) | n/a | n/a | n/a | **undefined over Q** |

**Amended G1 ("sign established without Weil positivity").** For V2 the sign is indeed established without Weil positivity. But it is not Weil's sign, because the derived graph Gram is not Weil's Gram.

Harness, Q side (families (L, K, γ) = (1, 16, 14.13) and (2, 24, 85.7); COMPUTED):
- **V2-Q.** The Gram is identical on all 19 worlds (ζ, χ₄, χ₅, DH, arch-only, 12 twists, 2 off-line quadruples): inertia (1, 16, 1), primitive λ_max 9e−17, passes everywhere.
  - G1 PASS (derived).
  - G2 FAIL (off-line worlds pass).
  - G3 FAIL (DH passes).
  - G4 FAIL (arch-only passes).
  - G5 FAIL (TSI 0).
- **V1-Q.** B = 0, so the test fails everywhere, ζ included. G4 and G5 FAIL. The harness's "G2 FAIL 2/2" and "G3 PASS" are artefacts of the base failing.
- **V3-Q.** Undefined on 19/19 worlds.

**Collapse check (task 5).**
- None of the derived pairings is −Weil, so this is not the Lefschetz-square trap.
- The trap is where a repair would land. To make V3-Q "defined" one has to declare graph·graph := the proved local terms, which is twoleg/C design (i), whose primitive Gram is −Weil to 1e−14 (CITED-READ, harness.md §3). The sign would then be Weil positivity (collapse).
- So, plainly: **every defined theta-square has a contentless sign, and the only way to give it content is to insert Weil's local numbers, which collapses.**

## 5. Verdict: **NO**

**Precise failure point.** The theta formalism supplies, without zeros:
- h⁰ ≥ 0;
- an exact Poisson RR;
- the Grothendieck sign mechanism (bounded + threshold-eff);
- Δ² at ∞ = c_∞ from the Poisson self-dual point.

It does not supply a rank-growing lattice family on a two-leg base whose graph classes carry Weil's numbers:
- **Over F_q** the family that calibrates is pr₁*O(nD) on C × C. It needs F_q(C)(C) (§2, V3).
- **Over Q**:
  - the two-leg base Spec Z̄ ⊗ Spec Z̄ = Spec Z̄ has only fixed-rank lattice families, so B ≡ 0;
  - its unique graded lift is P¹_Z, with NS = hyperbolic plane, primitive 0 and Δ-row log|n−1| via the product formula;
  - every other arithmetic surface has primitive span equal to a Néron–Tate lattice of finite rank, which is ζ-blind (CONJECTURED as stated, by Mordell–Weil; UNVERIFIED that no exotic arithmetic surface escapes).
- **EP5** shows that h⁰ ≥ 0 and exact RR are satisfied by RH-violating graph zetas, so they cannot be the source of the sign.
- The missing input is twoleg/B's 𝒦: a group of global functions on a square whose section lattices grow in rank. The theta construction measures such lattices perfectly, but it does not create them.

**What is new here, relative to the map:**
1. FF calibration of the vdG–S lift itself: rank 2 → B ≡ 0; graded → C × P¹, which fails G2, G3 and G5; only pr₁* calibrates.
2. The proof that the Lean Grothendieck argument runs on theta-type h⁰ through a threshold form of `eff`.
3. The identification of the graph-count pairing as the alternating H₁ form of R²/Z². Its Δ-row is the product of the proved local terms at rational points, collapsed by the product formula.
4. D3: c_∞ derived canonically as the Poisson-self-dual log-derivative of the vdG–S effectivity, and shown to be sign-free.
5. The fake EP5 (Epstein x² + 5y²), with off-line zeros verified from the theta side.

None of these is progress on RH. No Lean and no git were used; the plan's gate is not met. conjecture1_proved = False.

## Files (all under `bridge/B1/`)

- `common.py`: helpers; BLAS pinned to 1 thread.
- `t1_ff_calibration.py` → `out/t1_ff_calibration.{txt,json}` (FF, run first).
- `t2_theta_rank1.py` → `out/t2_theta_rank1.txt`.
- `t3_theta_rank2.py` → `out/t3_theta_rank2.txt`.
- `t3b_epstein_zeros.py` → `out/t3b_epstein_zeros.txt`. The 453 s grid scan that located the zeros was run once from the scratch directory with the same `Z`; this script re-verifies all 18 zeros and does the independent theta-side check.
- `t4_graded_P1.py` → `out/t4_graded_P1.txt`.
- `t5_delta2_cinf.py` → `out/t5_delta2_cinf.txt`.
- `t6_q_harness.py` → `out/t6_q_harness.{txt,json}`.
- `refs/vdgs.{pdf,txt}`: van der Geer–Schoof, arXiv math/9802121v3.

## 6. Addendum: the e9 and session-23 early warnings, checked on paper (2026-10-14)

All four of e9's points, plus session 23's (i)–(iv), had already bitten. None is feasible as stated, so I do **not** write out an instantiation (V, Div, B, f, ι, deg, Prin, h0, h1, K, a, χ) for Lean. The reasons follow.

**e9 #1 and 23 (ii): effectivity.**
- I agree. The raw vdG–S h⁰ fails `eff` in every negative degree (§3.1, PROVED).
- §3.1 uses a "threshold form" (h⁰ ≥ 1 ⇒ deg > 0). That is **my modification, not the Lean axiom**. It works only because the proof of `hodge_index` happens to obtain h⁰(m·v) ≥ 1 before it invokes `eff`. The statement of `RRAxioms` would have to change.
- Its provenance is analytic, not geometric. It comes from vdG–S Cor. 1: h⁰ is doubly exponentially small in negative degree. That is a quantitative size bound, not a vanishing theorem.
- Truncating h⁰ instead (for example to max(h⁰ − 1, 0)) breaks the exact Riemann–Roch *equality* that `rr` requires.
- **Correction to §3.1 and summary line 3.** "The mechanism is available" holds only for a modified axiom. It is not available with RRSquare as written.
- No sign lives here in any case. Wherever the threshold variant applies, B is 0 (fixed rank) or contentless (P¹_Z).

**e9 #2: the shape of RR.**
- I agree. vdG–S is linear (genus 0). In rank 2 with a fixed rank, χ is still linear and B ≡ 0 (§3.2b, PROVED).
- A quadratic χ needs rank growing with n. The only such family generated by the two-leg lattice is P¹_Z (§3.3).
- Even there χ = ½n²D̂² + O(n log n). That is not the exact ½n²B − ½n·a + χ that `rr` demands, so `rr` fails as an equality.

**e9 #3: degree bound or domain.**
- **Both fail in rank 2** (`t7_rank2_degree_bound.py` → `out/t7_rank2_degree_bound.txt`, COMPUTED).
- At degree 0 with shape diag(e^{−2s}, e^{2s}), h⁰ = 0.166, 1.0, 2, 5, 10, 20 for s = 0, 1, 2, 5, 10, 20. So h⁰ ~ s is unbounded at fixed degree, and no single β(deg) works. h⁰ is controlled by the slope μ_max, not by the degree.
- Domain fails because h⁰ > 0 everywhere while h⁰ decreases toward negative degree.
- The rank-1 degree bound of §3.1 holds only because Pic⁰(Q) is a point.

**e9 #4: collapse.**
- Every Div, Prin and deg used here is zero-free: lattices, the product formula and Poisson.
- But no derived B equals Weil's. Making B Weil's requires inserting the local terms, which is design (i) and collapses (§4).

**23 (i): is the vdG–S metric the hand-inserted Γ_R?**
- Yes, it is the same insertion. vdG–S say explicitly that they *chose* e^{−π‖x‖²} because it makes RR symmetric (§3, after Prop. 1, CITED-READ).
- That choice is Tate's self-dual Gaussian. Its Mellin transform is Γ_R (§3.4). Arakelov adjunction alone gives Δ² = 0 (D1).

**23 (iii): Δ² from Poisson.**
- Confirmed: D3 = c_∞ is the functional-equation restatement, and DH gets −0.62115 from the same functional (§3.4).
- Nothing beyond that identity appears.

**23 (iv): `hodge_index_of_domain`.**
- Tested: domain fails in rank 1 (§3.1) and in rank 2 (t7).

**Net effect.** The verdict stays **NO**, and is sharper than in §5. With RRSquare as written, the vdG–S theta h⁰ fails three things on the two-leg data:
- `eff`, in every negative degree;
- `rr`, which needs a quadratic in n (rank 2 is linear; P¹_Z has an n log n term);
- both `bound` (in rank 2) and `domain`.

So the theta construction is not an RR-square model at all, even before the question of content arises.
