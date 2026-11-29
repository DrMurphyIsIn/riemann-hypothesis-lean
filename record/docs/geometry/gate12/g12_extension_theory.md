# Gate 12.1: is the δ-ambiguity at u = 1 intrinsic, and can a canonical principle fix it with a sign?

**VERDICT: The ambiguity is intrinsic and it is exactly one constant: c·δ, nothing else (PROVED). It is not a new requirement. The constant is fixed by the functional equation, through Tate's local ρ-factor together with a global additive character that is trivial on Q. That fixes the number Φ(0) = −2ζ′/ζ(½) = c_∞ and gives it no sign, so it is a RESTATEMENT. No canonical principle gives c_∞ together with an inequality. The sign cannot live in the δ coefficient at all, because whether RH holds does not depend on it. For every c, the shifted form W_c is bounded below on the unit sphere if and only if RH holds (PROVED under the mild hypothesis (F) in §3). When RH holds, c_∞ is exactly the sharp positivity threshold.** conjecture1_proved = False.

**Single most important new fact.** The extension constant affects only where the positivity threshold sits, not whether RH is true. The infimum of W(g)/‖g‖² over pole-free g is either 0 or −∞:
- It is 0 under RH, so c_∞ is the sharp threshold and the true form is saturated.
- It is −∞ given an off-line zero, under (F).

A δ-shift moves the form by a bounded amount c‖g‖², so it can never convert one case into the other. The numbers confirm this:
- DH's λ_min falls like −e^{2δX}, with fitted rate 0.6186 against 2δ = 0.6170.
- ζ's margin on windows of half-width L is 1.19e−2 at L = 0.5, 1.5e−23 at L = 1, and at most 1.2e−64 at L = 2.

So any extension "with a sign" must reproduce a saturated global positivity, and that is Weil's criterion.

Labels: PROVED / COMPUTED / CONJECTURED / SPECULATIVE. AI work, not reviewed. Scripts and logs are in `gate12/ext/`:
- `e1_extension.py` (mpmath, 25-60 digits)
- `e2_margin.py` (float64, gate-11 window model)
- `e3_margin_arb.py` (gate-0 arb engine at 512 and 896 bits, with a pole-free projection)
- `e4_dichotomy.py` (zero-side)

[internal operating detail omitted from this copy]

## 1. The kernel, its scaling degree, and the extension family (task 1)

**Setup (PROVED, standard; COMPUTED E3).** Write x = log u and Φ(t) = Re ψ(¼ + it/2) − log π = 2 Re Γ_R′/Γ_R(½ + it). Then

  W_∞(f) = (1/2π)∫ f̂ Φ dt = c_∞ f(0) + ∫_R (f(0) − f(x)) K(x) dx,  K(x) = e^{|x|/2} / (2 sinh|x|),

with c_∞ = Φ(0) = ψ(¼) − log π. Two facts about K:
- K is even, and K(x) = 1/(2|x|) + ¼ − |x|/48 + … (E1). The remainder after 1/(2|x|) is continuous but not smooth.
- Φ(t) − Φ(0) = ∫_0^∞ (1 − cos tx) e^{x/2}/sinh x dx (E3, 15 digits).

**Lemma 1 (kernel determines the symbol up to a constant; PROVED).** The off-diagonal kernel K, which lives on u ≠ 1, determines Φ exactly up to an additive constant. The entire extension datum is the single number Φ(0).

**Lemma 2 (scaling degree; PROVED, COMPUTED E2).** sd_0(K) = 1 = dim R. So the degree of divergence is ω = sd − n = 0, and the divergence is logarithmic.
- Proof: λK(λx) → 1/(2|x|) in D′(R∖0). For the Lévy extension ⟨K_L, f⟩ = ∫(f − f(0))K, the scaled pairing ⟨λK_L(λ·), f⟩ ~ −f(0) log(1/λ).
- E2 gives the ratio to log(1/λ) as −1.47 at λ = 1e−3 and −1.35 at λ = 1e−4, tending to −1.
- Hence λ^ω K_L(λ·) → 0 if and only if ω > 1.

**Theorem 1 (extension family; PROVED, elementary Epstein-Glaser/Brunetti-Fredenhagen argument).**
- (i) Every extension of K to R has the form K_L + Σ_{k≤N} c_k δ^{(k)}, because two extensions differ by a distribution supported at the point 0.
- (ii) The extensions that keep the scaling degree at 1 are exactly {K_L + cδ : c ∈ R}. This is because sd(δ^{(k)}) = 1 + k.
  - Equivalently, on the Fourier side: δ^{(k)} adds t^k to the symbol. Requiring the symbol to keep its Stirling growth O(log|t|), or anything o(|t|), forces k = 0.
- (iii) δ′ is excluded even without the scaling-degree condition. The involution u ↦ u^{−1}, which is the functional-equation parity Φ(−t) = Φ(t), forbids it. Also f′(0) = ∫g′ḡ is purely imaginary for f = g∗g^*.
- (iv) δ″ is excluded only by the scaling degree, that is, by Γ_R's growth. Note that its pairing −c₂‖g′‖² would have a definite sign, but this sign is not available.

So the ambiguity is exactly one real constant.

**No homogeneous extension (PROVED; COMPUTED E6).** The family |x|^s has a pole at s = −1 with residue 2δ (E6: (s+1)·⟨|x|^s, e^{−x²}⟩ → 2). The corresponding Hörmander-type statement, from memory, is ALPDO I Thms 3.2.3-3.2.4: a degree −n homogeneous distribution extends homogeneously iff its sphere mean vanishes, and here the mean is 1 ≠ 0. So no dilation-covariant choice exists.

Citations:
- Brunetti-Fredenhagen, CMP 208 (2000) 623, arXiv math-ph/9903028. The listing was checked; the theorem numbers 5.2/5.3 are from memory.
- Epstein-Glaser 1973, from memory.

## 2. Candidate canonical principles (task 2)

| principle | fixes c? | value | sign? | status |
|---|---|---|---|---|
| (a) Fourier self-duality / local FE | NO: c is a torsor | c ↦ c ± log\|a\| | no | PROVED, COMPUTED E7, E8 |
| (b) global FE / Poisson | YES | Φ(0) = c_∞ = −2ζ′/ζ(½) | no | restatement of the FE, not circular in the zeros |
| (c) RG / homogeneity | NO: no fixed point | MS(μ): −(γ + log 2π) − log μ | no | PROVED, COMPUTED E4-E6 |
| (d) Hecke / idele equivariance | NO | covariant (cocycle) | no | PROVED |
| (e) positivity, local | YES, but to the wrong value | Lévy remainder: Δc = −c_∞ = +5.372 | yes | PROVED |
| (e) positivity, global | gives c_∞ iff RH | c_crit = c_∞ (RH) or +∞ | yes | circular (Weil) |

### (a) Fourier self-duality / local FE
- **Φ is the log-derivative of Tate's factor (PROVED, COMPUTED E8).** Φ(t) = (ρ′/ρ)(½ + it), with ρ = Γ_R(s)/Γ_R(1 − s) for the standard character and self-dual measure.
- **Self-duality does not pick a character (PROVED, COMPUTED E7).** Every ψ_a(x) = e^{−2πiax} has its own self-dual measure and self-dual Gaussian e^{−π|a|x²}. Its factor is ρ_a(s) = |a|^{s−½} ρ(s).
- **So c is a torsor under R*₊ (COMPUTED E7).** Connes's Thm-3 extension with L̂(1) = 0 relative to ψ_a moves the δ-mass by exactly log a, for a = 2, 10, 0.1 (10 digits).
- **Meaning.** The δ-ambiguity *is* the choice of archimedean additive character. This is the Q-analogue of the |d|-offset found in g11 §1, where Δ² log q = log|d| in function fields.

### (b) Global FE / Poisson summation
- **What fixes the character.** Requiring ψ = Π_v ψ_v to be trivial on Q, with ψ_p unramified at every p (d_Q = 1), forces |a| = 1. That gives c = Φ(0) = c_∞.
- **Not circular in the zeros.** Tate's thesis uses only Poisson summation. The phrasing "the explicit formula holds for all Schwartz f" is circular, since it uses the zero side, but the Tate route is not.
- **Still a restatement.** This is the FE identity ξ′/ξ(½) = 0 that the coordinator flagged, and it adds nothing beyond it.
- **No sign, and blind (COMPUTED E9).** DH and L(s, χ₅ odd) get the same constant, ψ(¾) − log π + log 5 = −0.62115.

### (c) Homogeneity / renormalisation-group covariance
- **Dimensional regularisation in the log-scale variable (COMPUTED E4, E5).** Minimal subtraction, FP_{s=0} ∫|x|^s K f, gives the δ coefficient −(γ + log 2π). This matches **Connes's character scheme exactly**, to 13 digits. It is a small new identification.
- **Lévy is a different point on the same flow.** The Lévy scheme is MS at log μ = π/2 + 2 log 2.
- **No fixed point.** The beta function is constant (dc/d log μ = −1 ≠ 0). This is the nonzero residue 2δ from §1 (PROVED).
- **A renormalisation condition is still needed.** The natural one, "the symbol at t = 0", is (b) again.
- Connes-Kreimer, CMP 210 (2000) 249, arXiv hep-th/9912092 (listing checked). The Connes-Marcolli book is from memory. No RG fixed point exists to quote.

### (d) Hecke equivariance / multiplicativity under the archimedean idele action
- **Translations give nothing (PROVED).** R*₊ acts by x ↦ x + log λ on both variables. Both K(x − y) and δ(x − y) are invariant, so this imposes no constraint.
- **Reflection gives nothing new.** The idele −1 gives the separate transversal point at u = −1 with smooth density ¼, which carries no ambiguity.
- **Characters only move c.** The action on characters makes c an additive cocycle (log|a|). It is pinned only globally, by the product formula, which is (b).
- **Finite Hecke operators** do not reach the archimedean δ (gate-10 T1).

### (e) Positivity
- **Local version (PROVED).** W_∞ + Δc·δ is PSD on all of L² if and only if Φ + Δc ≥ 0. Since Φ is increasing in |t| with minimum Φ(0) = c_∞ (E3), this means Δc ≥ −c_∞ = 5.372.
  - So the unique *canonical semidefinite* extension is the Lévy remainder E_∞ ⪰ 0. It is canonical and carries a sign.
  - Weil's distribution sits 5.372 = 2ζ′/ζ(½) = −c_∞ below it.
  - On windows, E_∞ is PSD with a large margin: λ_min(E_∞) on pole-free tests is 6.25, 5.55, 4.84, 4.01 at L = 0.25, 0.5, 1, 2 (COMPUTED e3).
  - The archimedean part alone is negative from L ≈ 0.75 on (−0.235, −0.535, −1.364): this is the G4 band.
- **Global version.** See §3. Asking for "the minimal c that makes the global form PSD" returns c_∞ if and only if RH holds, which is circular.

## 3. Load-bearing measurement and the dichotomy (task 3)

**Exact sensitivity (PROVED).** Adding c′δ adds c′ f(0) = c′‖g‖², which is c′·I in an orthonormal basis. Therefore:
- λ_min(c) = λ_min(c_∞) + (c − c_∞), with dλ_min/dc = 1 exactly.
- The margin, meaning how far c can drop before positivity fails on a window, is λ_min itself.

**Window margins, pole-free tests (COMPUTED e3).** Gate-0 convention: half-width L, supp g ⊂ [−L, L]. The arb engine is projected onto ĝ(±i/2) = 0, at 896 bits, Legendre basis. Full-form values reproduce gate 0: 6.2828e−30 at L = 1 and 2.0299e−69 at L = 2.

| L | N | λ_min pole-free = c-margin | relative to \|c_∞\| | full form | status |
|---|---|---|---|---|---|
| 0.25 | 32 | 0.8749 | 0.16 | 3.3e−2 | converged |
| 0.5 | 64 | 1.1879e−2 | 2.2e−3 | 9.35e−7 | converged (N 48→64: 1e−3) |
| 0.75 | 64 | 7.54e−10 | 1.4e−10 | 3.8e−15 | — |
| 1.0 | 96 | 1.539e−23 | 2.9e−24 | 6.28e−30 | ~converged (N 80→96: 8%) |
| 2.0 | 96 | ≤ 1.24e−64 | ≤ 2.3e−65 | ≤ 2.0e−69 | upper bound, still falling with N |

- **Decay rate.** The margin decays like exp(−(50–65)L²) over 0.5 ≤ L ≤ 1. This is the same scale as HODGE-1's even pole Schur scalar, about exp(−57L²).
- **What it means.** The δ coefficient is not a red herring for the threshold. At L = 1 positivity fixes c to 23 digits. All the following candidate values break every window from L = 0.5 on: Lévy minus the scheme gap (−8.329), or any value below c_∞ by more than about e^{−60L²}.
- **Candidates above c_∞ stay PSD on every window.** These are the character/MS value −2.415 and the Arakelov/tangential value 0 (e2 table; e2's "BREAKS" for c_∞ at L ≥ 2 is a float64 artefact at ±1e−13).
- **Where the margin comes from.** The archimedean part alone is about −0.5 at L = 1. The primes cancel it to 1e−23 relative.

**Theorem 2 (dichotomy; PROVED, with (ii) under hypothesis (F)).** Let W be the pole-free Weil form, normalised by ‖g‖².
- **(i) If RH holds, inf W/‖g‖² = 0.** Take ĝ = (t² + ¼)ĥ, so that g = (¼ − ∂²)h is pole-free with compact support. Let ĥ be concentrated between two ordinates and widen h. COMPUTED e4(c): the ratio is 1.8e−1, 5.1e−5, 4.2e−20, 1.9e−45, 6.1e−81 for w = 0.5 to 4. Consequence: c_crit = c_∞ exactly, and the true form sits on the boundary of the cone.
- **(ii) If ρ₀ = ½ + δ + iγ is off the line, inf = −∞.** Hypothesis (F): only finitely many zeros have Re ρ ≥ Re ρ₀.
  - Take g = φ(x − X) − e^{iα}φ(x + X), with φ pole-free, compactly supported, and φ̂ vanishing at the finitely many competing points.
  - The pair term 2 Re ĝ(z₀) conj ĝ(z̄₀) is −C e^{2δX}. All other terms are O(e^{2δ′X}) with δ′ < δ, and ‖g‖² stays bounded.
  - COMPUTED e4(a), DH: λ_min is +5.16, −2.97, −20.4, −84.2, −302, −1048, −3611 for X = 0 to 12. The growth rate tends to 0.6186 against 2δ = 0.6170.
  - Under the same construction ζ stays positive and bounded (e4(b)).
  - Without (F) the statement is CONJECTURED.
- **Corollary.** For every c ∈ R: W + cδ is semibounded if and only if RH holds (under F). The truth of RH does not depend on the extension. Only the sharp threshold does, and that threshold equals c_∞ if and only if RH holds.

## 4. Verdict (task 4)

**Intrinsic: yes.** sd = dim gives exactly cδ (Theorem 1).

**A new requirement: no.** c is fixed by Tate's ρ-factor together with a Q-trivial global character, that is, by the functional equation. This is a restatement with no sign, and it is blind to G3 (DH and χ₅ odd share the constant). No local principle (a), (c), (d), (e-local) produces c_∞ together with an inequality:
- the only canonical semidefinite extension is E_∞, which is 5.37 off;
- RG has no fixed point;
- self-duality and equivariance leave c as a torsor.

**What would remain, in its sharpest form.** The sign Weil needs is not in the δ coefficient. It is the semiboundedness of the *global* form, which by Theorem 2 is independent of c. That is RH itself, and its threshold is saturated: inf = 0, with window margins about e^{−60L²}.

So a "canonical extension across u = 1 carrying a sign" would have to be a positivity statement about the archimedean kernel *together with the primes*, sharp to within e^{−60L²} on every window. It could not be a property of the local distribution. Such a statement is Weil's criterion, consistent with TWOLEG's "the true object sits on the cone boundary".

**What G4 needs.** The band |t| < 6.29 cannot come from a local extension: every extension changes Φ only by a constant, and the band is a property of Φ, which is fixed. Nothing here is progress on RH.

**SPECULATIVE.** The one residual handle is the identification "δ-mass = log|a|, the archimedean share of the product formula". Any geometric object whose Δ² is to be derived must produce the global trivialisation of ψ, an adelic differential. It must also produce the semiboundedness. The first is FE-level; the second is RH.
