# DQ-1 R3 memo: zero dynamics under the de Bruijn heat flow (Dyson/Calogero view)

*AI research memo (agent dq1_R3), 2026-10-31. Not an operator read-back. conjecture1_proved = False. Nothing here is progress on
RH.*

## Verdict

**The direction is dead for RH.** The reason is structural, and fits in one lemma (Lemma U, §0).

- The zero flow is the same deterministic map for every kernel in the class: ζ, L(s, χ), DH and the rest. So any quantity along
  the flow is ζ-specific only through its value at t = 0.
- Since Λ ≥ 0, a Lyapunov argument for Λ ≤ 0 needs exactly that t = 0 value. It is therefore a static statement about ξ, and
  the dynamics contributes nothing.
- Arithmetic reaches the flow at t > 0 by only two routes:
  - finite verification of RH;
  - bounds for ξ in Re s > 1 (the Euler product), passed through the heat convolution.
- The second route is F5 (RH-blind). It only improves constants in Λ upper bounds; it never moves them to 0.

The 2026 literature has already industrialised the one real dynamical gain, collective contraction (Planat; Hakimoglu-Brown;
Gordon; Raymond; Gomila; Kornaus). Under OpenAI's 7/8 it composes with the Λ_χ paper's strip exactly as that paper composes
with de Bruijn: Λ_ζ ≤ 0.13963 (Hakimoglu-Brown, CITED-READ).

**What survives is one small, non-RH output (C2).** It is a conductor-uniform, unconditional bound Λ_χ ≪ log log m / log m for
real primitive χ, obtained by composing the trivial strip with collective contraction. Its t = 0 necessary condition passes.

**The literal question has answer NO.** The only ζ-specific *signed* flow quantity found is the formal log-coefficient cone
(C1). It fails F5, and also F1 or F6 depending on the version. Its falsifier was run (§3).

---

## 0. The structural lemma (PROVED here, elementary; please re-check)

**Lemma U (universality of the zero flow).**
- **Setting.** Let K be a real even kernel with super-exponential decay, the Λ_χ paper's DecayKernel class (ζ's Φ, Φ_χ and Φ_DH
  are all in it). Let H^K_t(z) = ∫ e^{tu²} K(u) e^{izu} du, an even, real entire function of order 1 (Polymath p.2,
  CITED-READ).
- **(a)** The zero multiset Z_0 of H^K_0 determines H^K_0 up to a scalar. Hadamard gives order < 2, hence genus ≤ 1. Evenness
  pairs the factors (1 − z/ρ)e^{z/ρ}(1 + z/ρ)e^{−z/ρ} = 1 − z²/ρ² and kills e^{bz}. Since H_t = e^{−t∂²}H_0 is linear, Z_0
  determines Z_t for every t. So the trajectory t ↦ Z_t is one fixed map Z_0 ↦ Z_t, the same for every K. On simple zeros it
  is the ODE ż_k = 2Σ′ 1/(z_k − z_j) (Polymath Prop 3.1, CITED-READ).
- **(b) Lyapunov obstruction.** Let M be any functional on configurations such that:
  - t ↦ M(Z_t) is non-increasing along ζ's trajectory;
  - M(Z) ≤ m₀ implies Z ⊂ ℝ.

  For t < 0, Z_t ⊄ ℝ by Λ ≥ 0 (Rodgers–Tao, CITED-READ abstract), so M(Z_t) > m₀. An RH proof through M therefore needs
  M(Z_0) ≤ m₀, which is a t = 0 statement about ξ's zeros. The flow contributes only "real at 0 ⇒ real later", which is de
  Bruijn monotonicity.
- **The one escape is a limit from the gaseous side,** lim_{t→0⁻} M(Z_t) ≤ m₀ with semicontinuity. That needs control of
  non-real zeros at t < 0. Nothing in the literature read gives this. Rodgers–Tao use the t < 0 side only in the Λ ≥ 0
  direction (KT57). Dwars' numerics show that for t < 0 the non-real zeros organise on curves away from the line (CITED-SECOND
  via Rodgers–Tao, Remark 3, p.6).
- **(c) Where arithmetic can enter at t > 0.** H_t is the vertical Gaussian average of ξ (Polymath (35), CITED-READ). So any
  bound on H_t, or on its log-derivative, comes from one of three sources:
  - ξ inside the verified region (finite RH verification);
  - ξ at Re s > 1, through the Euler product (Polymath §8.5 "Euler mollifier"; Hakimoglu-Brown Prop. 8);
  - archimedean asymptotics, which are universal.

  The Euler-product route only sharpens constants. Hakimoglu-Brown's own table gives Λ ≤ 0.17172 with the triangle bound
  (|a_n| ≤ 1, no Euler product) and 0.16408 with the Euler product (Tables 1–2, CITED-READ). The Euler-product step is F5: it
  carries only Re s > 1 information.

**Consequence for the brief.** "A monotone quantity that fails on DH's heat flow" can only mean a quantity whose *initial value*
separates ζ's zero set from DH's. That is a t = 0 property, and the flow neither creates nor destroys it. F9's E3 result (a
universal log-gas phonon law) is the dynamical shadow of (a).

---

## (i) Literature map

| # | Source | What it gives R3 | Label |
|---|---|---|---|
| L1 | Rodgers–Tao, arXiv:1801.05914v5 | ODE (5) via Csordas–Smith–Varga (CSV) [11]; formal Hamiltonian H = Σ log 1/\|x_j − x_k\| with ∂_tH = −4E and E formally non-increasing (pp.5, 28–29); relaxation time α/log T (pp.27–28); Λ<0 ⇒ local AP at t=0, contradicting the gap statistics of CGGGHB [7] (§9, p.59); Remark 2 (for t>0 zeros are AP-spaced on average, citing KKL Thm 1.14); Remark 3 (Dobner; Dwars curves at t<0); fn 14 (Dyson BM / Erdős–Schlein–Yau inspiration) | CITED-READ |
| L2 | Polymath15, arXiv:1904.12438v2 | Thm 1.2 barrier criterion (p.2); Thm 3.2 de Bruijn strip (p.14); Prop 3.1 ODE and Hermite splitting at multiple zeros (pp.12–13); Thm 1.3 effective approximation with b_n^t = e^{(t/4)log²n} (p.6); Thm 1.5: for x ≥ e^{C/t} the zeros are real, simple, within O(x^{−ct}) of x_n with g(x_n,t) = n (pp.9–10); Remark 1.6, gas/liquid/solid (pp.10–11); Euler mollifier (§8.5, p.51; heuristic (79), p.37); Remark 9.4: a zero at height x lands in time ≍ 1/log x, drift −π/4 (p.62); §10: verification to T ⇒ Λ ≲ 1/log T, and an RH failure at height T ⇒ Λ ≳ 1/log T ("not easy to improve without a major breakthrough", pp.62–63) | CITED-READ |
| L3 | Planat, arXiv:2609.37164v2 (unrefereed) | Thm 2.1 collective contraction (y²)′ ≤ −2 − 4y²G, G ≥ 0 (exact pair identity (4)); Cor 2.2 landing time (1/4G₀)log(1 + 2G₀y₀²); Prop 2.3 bridge from G to one off-zero log-derivative; Thm 2.5. Cites the 2026 computer-assisted claims: Gordon ≈ 0.15766, Raymond < 0.149396, Gomila 0.1787854, Kornaus < 0.172422 | CITED-READ (others CITED-SECOND) |
| L4 | Hakimoglu-Brown, arXiv:2610.12803 (working draft) | Under Re ρ ≤ 7/8: Λ ≤ 0.13963 (Thm 1). Uses q′ ≤ −2 − (4q/p)S + 8q/(p²−q) (derivation of (18)); stepped comparison (Thms 9, 12); Euler product only for ζ at Re s ≈ 2 (Prop 8); triangle 0.17172 vs Euler 0.16408 (Tables 1–2); Remark 5 (general half-plane) | CITED-READ |
| L5 | FGMPS, arXiv:2610.27343 | Effective Riemann–Siegel for H_t^L with conductor tracked (Thm 4.3); Λ_L ≤ 0.2978 for m ≤ 400 (Thm 1.1); D = 3/4 conditional (Rem. 3.1); heat representation (4.1); Thm 2.7 (finitely many non-real zeros, m ≤ 4·10⁵). **No conductor-asymptotic bound in the parts read** (abstract, §§1–3) | CITED-READ |
| L6 | Hall–Ho–Jalowy–Kabluchko, arXiv:2304.06665 | Heat flow on order ≤ 2; Thm 5.3: z″ = −2Σ 1/(z−w)³ in their τ (Calogero–Moser form) for order < 2; Thm 1.1: GAF zeros invariant in law under heat flow up to scaling (the only exact "invariant measure" found); Ex. 2.15 (theta lattice) | CITED-READ (pp.1–31) |
| L7 | E3, telperion/research/heat_flow_diffraction/HEAT_FLOW_DIFFRACTION_2026-10-11.md | ODE normalisation; universal phonon damping (u/4)(log(γ/2π) − u); Burgers identity; coefficient law d/dt Λ_D(n) = ¼[log²n Λ_D + log n (Λ_D*Λ_D)]; DH comb decays the same way | CITED-READ (team doc, §§1–8) |
| L8 | Λ_χ paper, [local path] | Strip contraction by T_δ^N averaging + Hurwitz (no ODE); 9/32 = FGMPS Rem. 3.4 composed with OAI | CITED-READ (abstract, §1, §3.4) |
| L9 | Ki–Kim–Lee 2009 (Λ < 1/2; finitely many non-real zeros for t > 0); CSV 1994 (simplicity for t > Λ; Lehmer pairs); Dobner (Λ ≥ 0 on the extended Selberg class); Platt–Trudgian (Λ ≤ 0.2); Papanicolaou–Kallitsi–Smyrlis | as quoted in L1–L5 | CITED-SECOND |
| L10 | Calogero (1978) and Airault–McKean–Moser (1977): zeros of polynomial solutions of the heat equation lie on the CM locus; Craven–Csordas complex-zero-decreasing operators; Griffin–Ono–Rolen–Zagier on Jensen polynomials; Selberg/Bombieri–Hejhal on DH-type zero statistics | context only; nothing below rests on them | FROM MEMORY |

---

## (ii) Candidates

**Scoring.** Each line is PASS, FAIL or n.a.; the failing line is named in each candidate's verdict. Probabilities are mine.

### C1. The formal heat-flowed log-coefficient cone (the only ζ-specific signed flow quantity found)

**Statement (PROVED here).**
- **Setup.** For F(s) = Σ f(n) n^{−s} with f(1) = 1, let F_t := Σ f(n) e^{(t/4)log²n} n^{−s}. This is formal; it is the series
  in Polymath's f_t, Thm 1.3. Write log F_t = Σ a(n,t) n^{−s}.
- **Coefficient law.** With τ = t/4, g = log F satisfies ∂_τ g = g″ + (g′)². Hence
  ∂_t a(n) = ¼[log²n · a(n) + Σ_{dm=n; d,m>1} a(d) log d · a(m) log m].
  This is E3's coefficient law, with the sign kept explicit.
- **Cone preservation.** The system is triangular with a non-negative source. So a(·, t₀) ≥ 0 implies a(·, t) ≥ 0 for all
  t ≥ t₀.
- **ζ sits on the boundary at t = 0.** For ζ, a(n, 0) = Λ(n)/log n ≥ 0 and a(6, 0) = 0, while ∂_t a(6) = ½ log 2 log 3 > 0.
  Hence Λ_arith(ζ) := inf{t : a(·, t) ≥ 0} = 0 exactly: the boundary of the cone at t = 0, matching Λ = 0 under RH.
- **DH is never in the cone.**

**Computation** (scripts/cone.py → cone_out.txt, n ≤ 1000; count of n with a(n,t) < 0):

| model | t = −0.1 | −0.01 | 0 | 0.01 | 0.1 | 0.5 |
|---|---|---|---|---|---|---|
| ζ | 531 | 531 | **0** | 0 | 0 | 0 |
| DH | 395 | 395 | 249 | 397 | 402 | 400 |
| L(s, χ₅) (twist control) | 402 | 402 | **96** | 400 | 400 | 400 |
| Liouville ζ(2s)/ζ(s) | 732 | 732 | 176 | 507 | 507 | 507 |
| ζ(s)ζ(s+0.1) (Euler, Λ_F ≥ 0, zeros at Re ρ − 0.1, off the line) | 527 | 531 | **0** | 0 | 0 | 0 |

**Twist check (exact).** a_χ(n, t) = χ(n) a_ζ(n, t) for χ₅ and for Liouville, at t = −0.1 and t = 0.3. The maximum deviation
is 0.0: the flow commutes with completely multiplicative twists.

**Relation to the strip machinery: none.** The cone is a statement about formal coefficients, not about zeros. The flowed series
diverges for t > 0, and enters the zero problem only through Polymath's truncated f_t.

**Score.**

| Line | Result | Why |
|---|---|---|
| F1 | FAIL | In the twist-relative form (a/χ ≥ 0), the cone is twist-invariant, so the Liouville series (zeros at Re s = 1/4) passes. In the raw form it is twist-sensitive but kills the twist control χ₅ (next row). |
| F2 | n.a. | |
| F3 | n.a. | |
| F4 | PASS | Not used as a Curie–Weiss coupling. |
| F5 | **FAIL (primary)** | It is the Euler product with non-negative local data, i.e. Re s > 1 information. Every such Euler product has Λ_arith = 0, including ζ(s)ζ(s+0.1), which has off-line zeros. |
| F6 | FAIL | Correctly fails DH at the Euler-product axiom, but also fails the twist control L(s, χ₅), which should behave as ζ does, and passes an off-line Euler product. |
| F7 | PASS | Not RH restated, because it is not about zeros. |
| F8 | n.a. | |
| F9 | adjacent | It is the coefficient form of E3's law. The sign exists at the coefficient level and is destroyed on the zero side by the cross term −¼ log N Λ(N) log(γ/2π), which is why E3 found no sign. |

**P(RH-relevant) < 0.1%.** The "0 = 0" coincidence with Λ = 0 is universal over Euler products, and so does not see the line.

### C2. Collective contraction composed with the trivial strip, uniform in the conductor (the paper's composition, rate improved)

**Statement (CONJECTURE; t = 0 part checked).**
- **Setup.** Let χ be a real primitive character mod m and q₀ = 1 (the trivial strip; no OAI). Take p ≥ √5 and set
  C_m := inf{S_χ(x, p, t) : x ∈ ℝ, 0 ≤ t ≤ T}, where S_χ(x, p, t) = −Im(H_t′/H_t)(x + ip).
- **Contraction.** Planat Thm 2.1 with the Hakimoglu-Brown kernel comparison (CITED-READ) gives q′ ≤ −2 − k q with
  k = 4C_m/p − 8/(p² − 1).
- **Landing bound.** Hence Λ_χ ≤ T(m) = (1/k) log(1 + k/2) whenever k > 0.
- **Claim.** C_m = ¼ log m − O(1) uniformly. If so, Λ_χ ≤ (√5 + o(1)) log log m / log m unconditionally. This is below the paper's
  OAI-conditional 9/32 for large m, and tends to 0.

**Relation to the paper.** It keeps the paper's architecture (initial strip ∘ contraction) but replaces de Bruijn's uniform rate
(y²)′ ≤ −2 by −2 − 4y²G. For ζ (m = 1) the floor is ≈ 0, which is why Polymath and Hakimoglu-Brown need RH verification at
small x.

**t = 0 floor** (scripts/logderiv_ladder.py → ladder_out.txt). The infimum is over x ∈ [0, 40] and always sits at x = 0; the
truncation tail is subtracted.

| m | ¼ log m | floor S (q₀=1, p=√5) | T (q₀=1; de Bruijn 0.5) | floor S (q₀=9/16, p=1.677) | T (q₀=9/16; de Bruijn 0.28125) |
|---|---|---|---|---|---|
| 1009 | 1.729 | 0.906 | none (k<0) | 0.706 | none |
| 10009 | 2.303 | 1.477 | 0.434 | 1.242 | none |
| 100049 | 2.878 | 2.197 | 0.350 | 1.982 | 0.243 |
| 1000033 | 3.454 | 2.692 | 0.312 | 2.449 | 0.217 |

**The t > 0 transfer is NOT proved.** The first numerical step is under "Cheapest falsifier" in §(iii).

**Score.**

| Line | Result | Why |
|---|---|---|
| F1 | PASS | The archimedean factor and the conductor carry the floor; no Bohr-torus property. |
| F2 | n.a. | |
| F3 | n.a. | No converse. |
| F4 | PASS | The heat flow is used as dynamics; it is not a Curie–Weiss coupling. |
| F5 | **FAIL as an RH input** | The arithmetic input is \|L′/L\| at σ > 1. |
| F6 | **FAIL** | The mechanism is ζ-blind. At p ≥ 3 the triangle bound (\|a_n\| ≤ 1) suffices (Hakimoglu-Brown Prop. 7), so DH-type series with conductor m get the same bound. |
| F7 | PASS | It cannot reach Λ ≤ 0: T(m) > 0 for every m (Polymath §10's 1/log T lower heuristic). |
| F8 | n.a. | |
| F9 | PASS | Not the Burgers identity. |

**Probabilities.**
- P(the asymptotic statement is true and provable with FGMPS-type estimates) ≈ 0.6.
- P(new): ≈ 0.35. It is not in FGMPS §§1–3, but my search was not exhaustive, and the 2026 preprint stream is dense.
- **P(RH-relevant) = 0.**

### C3. What Λ ≤ 0 means dynamically: collision-freeness and backward criticality

**Statement (PROVED here, modulo cited inputs).** RH ⇔ H_t has only simple zeros for every t > 0.
- **(⇒)** RH gives Λ ≤ 0, and the zeros are real and simple for t > Λ (CSV Cor. 1, CITED-SECOND via Rodgers–Tao p.7, §3).
- **(⇐)** Suppose RH fails. For t > 0 there are finitely many non-real zeros (KKL; Planat p.3), and none at x ≥ e^{C/t}
  (Polymath Thm 1.5(i)). Their number falls to 0 by t = Λ. By conjugate symmetry, a pair can become real only through a real
  multiple zero. Hence some t ∈ (0, Λ] has a multiple zero.
- **Calogero–Moser form.** In CM language (L6: z̈ = −8Σ′(z_k − z_j)^{−3} in our t), RH says that the attractive CM flow on the
  gradient locus, started at ξ's zeros, has no collision on (0, ∞).
- **Backward side.** Λ = 0 under RH means ζ is exactly critical. Any converse from local statistics (the Rodgers–Tao mechanism
  run in reverse) is killed by KT57 (near-coincidence ⇒ Λ ≥ only) and by AH (F8).

**Score.**

| Line | Result | Why |
|---|---|---|
| F1–F5 | n.a. | |
| F6 | FAIL | DH has collisions, but so does every function without RH; nothing is arithmetic. |
| F7 | **FAIL** | RH restated. |
| F8 | **FAIL** | For any statistics-based converse. |
| F9 | n.a. | |

**P = 0.**

### C4. Integrability: Calogero–Moser and Lax structure, and the conserved quantities

**Statement (CITED-READ + PROVED).**
- **CM form.** For any order-< 2 kernel, the first-order flow implies the second-order attractive CM equation (L6, Thm 5.3).
  The flow is the zero-energy gradient locus: Σż_k² = 8Σ_{j<k} (z_j − z_k)^{−2} for finite systems. This follows from the
  three-term identity; derived here, FROM MEMORY as literature.
- **Linearisation.** The system is trivially linearisable. The moments m_j(t) = ∫ u^{2j} e^{tu²} Φ evolve linearly,
  m_j(t) = Σ_k (t^k/k!) m_{j+k}(0), and the even power sums Σ′ z_k^{−2j}(t) are rational in the m_j (Newton/Hadamard).
- **Flow invariants.** These are exactly the functionals of Φ modulo multiplication by Gaussians, e.g. (log Φ_t)‴ = (log Φ)‴.
  A ζ-specific invariant ("e^{−tu²}Φ_t is ζ's theta kernel") is definitional and carries no sign.
- **No Dyson-BM analogue with an exact invariant measure for ξ.** The only exact heat-flow invariance found is the planar GAF's
  (L6, Thm 1.1), which is unrelated to ζ.

**Score.**

| Line | Result | Why |
|---|---|---|
| F1–F5 | n.a. | |
| F6 | **FAIL** | The structure is universal; DH has the same Lax/CM structure. |
| F7 | **FAIL** | A ζ-specific invariant is "this is ζ". |
| F8, F9 | n.a. | |

**P ≈ 0.**

### C5. A "quasicrystal at t > Λ", generalised: an asymptotic chirped crystal at every t > 0

**Statement (CITED-READ).**
- **Asymptotic crystal.** For each t ∈ (0, ½], the zeros at x ≥ e^{C/t} are real and simple, and lie within O(x^{−ct}) of the
  chirped lattice g(x_n, t) = n (Polymath Thm 1.5).
- **In the unfolded variable** g, Z_t is ℤ plus a decaying perturbation outside a compact set. Its Fourier side is a Dirac comb
  plus decaying arithmetic modulations at log n with per-zero weight ~T^{−(t/4)log n} (E3 §4, CITED-READ).
- **Λ plays no role at infinity.** This holds for every t > 0, not only t ≥ Λ. Λ is decided at bounded height (Polymath Rem.
  9.4, §10).
- **The same holds for L(χ)** (FGMPS Thm 2.7 and §8, CITED-READ), and for DH-type series by the same Dirichlet-domination
  argument (FROM MEMORY / not run).

**Score.**

| Line | Result | Why |
|---|---|---|
| F1 | n.a. | |
| F2 | FAIL | Not a Fourier quasicrystal in x; a crystal only after the chirp is unfolded, which is the Γ-factor. |
| F6 | **FAIL** | Universal. |
| F9 | **FAIL** | This is E3. |

**P ≈ 0.**

---

## (iii) The single most promising candidate and its cheapest falsifier

**Most promising as an output: C2. Not an RH route.** It is the one place where dynamics adds to the Λ_χ paper. The trivial
strip and collective contraction give a conductor-uniform, unconditional Λ_χ → 0, at rate log log m / log m.

**Cheapest falsifier, in two steps.**
1. **(Done.)** The t = 0 floor inf_x S_χ(x, p, 0) must grow like ¼ log m − O(1). It does: the floor sits at x = 0 and is
   ≈ ¼ log m − 0.8 (table above).
2. **(Run, see `scripts/heat_axis_out.txt`.)** The floor must survive t ∈ [0, T(m)] at the worst abscissa x = 0. This is
   computed exactly on the imaginary axis from FGMPS (4.1):
   - h_t(y) = E_v ξ_L((1−y)/2 + √t v), and S(0, p, t) = h_t′(p)/h_t(p);
   - ξ_L is evaluated by the exact incomplete-gamma theta series (checked against (m/π)^{s/2}Γ(s/2)L(s, χ) to 25 digits at
     m = 13);
   - **kill rule:** if S(0, p, t) falls below the value needed for k > 0 at t ≤ T(m), C2 dies.

   RESULT: see the addendum at the end of this memo.
3. **Proof obligation if it survives.** A uniform version over x, i.e. FGMPS Thm 4.3 extended to small x at Re s ≥ 1.6. This is
   a literature-style estimate, not a computation.

**For the brief's literal question** (a ζ-specific monotone quantity, failing on DH, not F9), the best candidate was C1. Its
cheapest falsifier is already run. ζ(s)ζ(s+0.1) passes the cone exactly as ζ does, and L(s, χ₅) fails it. So the cone sees
"Euler product with Λ_F ≥ 0", not the line. **Answer: none found, and Lemma U says the flow cannot manufacture one.**

---

## (iv) What is NOT new

- **The ODE and its gradient-flow, Hamiltonian and energy monotonicity.** CSV; Rodgers–Tao §4.
- **Relaxation to arithmetic progressions and the Dyson-BM analogy.** Rodgers–Tao fn 14; KKL Thm 1.14 (via Rodgers–Tao Rem. 2).
- **Asymptotic crystallisation at t > 0.** KKL; Polymath Thm 1.5; FGMPS §8 for L(χ); "gas/liquid/solid" is Polymath Rem. 1.6.
- **Λ ≈ 1/log(verified height), in both directions.** Polymath Rem. 9.4 and §10.
- **Collective contraction and log-derivative barriers.** Planat; Hakimoglu-Brown, including the 7/8 composition (0.13963) and
  the Euler-product refinement; Gordon, Raymond, Gomila and Kornaus (unrefereed).
- **The second-order Calogero–Moser form of heat-flow zeros.** Hall–Ho–Jalowy–Kabluchko Thm 5.3; classically Calogero and
  Airault–McKean–Moser (FROM MEMORY).
- **The coefficient-level Burgers law.** E3 §5. C1's cone is only its sign, made explicit.
- **"RH ⇔ no multiple zeros for t > 0".** Folklore-level consequence of CSV, KKL and Polymath. I did not find it stated in the
  sources read, but it is a one-line restatement.
- **Lemma U.** Elementary; it is the dynamical form of the DH-control principle in RH_CLOSURE_SHAPE §1.

## Files

All scripts and outputs are in the internal tree/dq1/R3/scripts/. I wrote all of the code (no external code was run).
Single core, mpmath/numpy, total under 20 CPU-min.

| file | content |
|---|---|
| cone.py → cone_out.txt (md5 of script 664e8d1b) | C1 table and the exact twist check |
| logderiv_floor.py (d1d1fd06) → logderiv_out.txt | t = 0 floors, p = 2.25 |
| logderiv_ladder.py (14d19e9b) → ladder_out.txt | conductor ladder, tail-adjusted |
| heat_floor_axis.py → heat_axis_out.txt | C2 step 2, t > 0 floor on the imaginary axis |

## Addendum: C2 step-2 result (heat_axis_out.txt; heat_floor_axis.py md5 9143f93d)

S(0, p, t) on the imaginary axis (x = 0, the t = 0 argmin), with p = √5 and 20-node Gauss–Hermite quadrature. The script's
printed label "t=0.1" is t = 0.15.

| m | t = 0 | t = 0.15 | t = 0.3 |
|---|---|---|---|
| 10009 | 1.4778 | 1.5873 | 1.6892 |
| 100049 | 2.1976 | 2.3274 | 2.4297 |
| 1000033 | 2.6928 | 2.8727 | 3.0047 |

**C2 survives step 2.** The t = 0 column reproduces the ladder floor. At x = 0 the floor rises with t, so the t = 0 landing
bounds T(m) are not undercut there.

**Not checked:** the infimum over all x at t > 0. The remaining work is the uniform estimate (step 3). None of this bears on RH.
