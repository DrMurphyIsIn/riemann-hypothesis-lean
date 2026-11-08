# NIP-1: non-invariant positivity, scope and first decidable tests

2026-11-03, rev. 2 (bb R1–R5 applied). Scoping agent (nip1-scope), read-only. NOT RH progress; nothing here changes conjecture1_proved = False.
Companion script: cl_check.py (md5 2d30f9d9) → cl_check.out (md5 2648eb80), mpmath at 60 and 120 digits.

Labels: CITED-READ (read at source this session, location given), CITED-RECORD (read in the internal tree this session, file:§ given),
FROM MEMORY (not read; not load-bearing), PROVED (elementary proof written here), COMPUTED (cl_check.out).

## 0. The question, and the answer in one paragraph

M1 §27 (CITED-RECORD dq1/M1/memo.md §27, Lemma 27.1) proved that every σ-invariant positive functional of any arithmetic
C*-system has a Gram that is block-diagonal in dilation degree, so its cross-degree couplings vanish and its canonical
degree-0 couplings are wrong-signed (+n^{−1/2}, not −Λ(n)n^{−1/2}; bb R2). §29 lists "(2) NON-invariant positivity" as a
surviving escape with "no decidable first test on record". This memo surveys every non-invariant positivity on record or in the
literature that is attached to ζ and not defined from the zeros, and finds that each is one of three things:

- (A) a positive functional built so that its EQUALITY with the Weil form W is the trace formula / outerness statement that is
  RH itself (Connes 1999; Connes–Consani 2020, 2021; CCM 2023; Burnol's co-Poisson; Suzuki's screw line);
- (B) a POSITED positivity condition that implies RH and is FALSE for ζ (de Branges's condition; Conrey–Li 2000, COMPUTED here);
- (C) an RH-EQUIVALENT reformulation whose "positivity" is a norm (Nyman–Beurling, Báez-Duarte, the Hardy-space H² version,
  the Laguerre–Pólya / Hankel / Toeplitz families), a zero-detector in the sense of KT39.

The structural reason (Theorem N1 below, PROVED, elementary; Lemma K = Krein's extension for the window form, proved here) is that a
state-type sign source on a window of half-width L exists IF AND ONLY IF the Weil form is positive-semidefinite on that window. "Non-invariant"
buys nothing: pulled back along the dilation representation, every positive functional is a positive-definite function on
ℝ_+^* (Bochner), invariant or not on its ambient algebra. So escape (2), in its state-type form, is the (Precision) obstruction
of CORE (CORE.md:63–65) wearing a C*-coat: the content is constructing the window form's positive spectral measure without the
zeros, at ζ's margin. The one member of the family that is not a collapse by construction is Connes's reduction (a FAMILY of
positive functionals Δ_Λ, positive by projection domination, with a DERIVED limit Δ_Λ → W that is the global trace formula), and the
record already has it: finite S closes at 2L = log q (M1 §20, Theorem 20.4), the global object's RH content is Nyman–Beurling
outerness (M1 §23.1). Hence the three tests below are closures, not openings. Gate default NO.

## 1. Literature, read at source

### 1.1 Bost–Connes-type systems and their "symmetry breaking" (Laca–Larsen–Neshveyev; Ha–Paugam; Connes–Marcolli GL₂)

- CITED-READ, Laca–Larsen–Neshveyev arXiv:0710.3452, p. 2: "Recall that a KMS state for σ at inverse temperature β ∈ ℝ, or
  σ-KMS_β-state, is a σ-INVARIANT state ϕ such that ϕ(ab) = ϕ(bσ_{iβ}(a))". p. 5: "Recall that a σ-INVARIANT state ϕ is called a
  ground state if the holomorphic function z ↦ ϕ(aσ_z(b)) is bounded on the upper half-plane"; KMS_∞ states are weak* limits of
  KMS_{β_n} states, hence ground states. Theorem 2.1 (p. 6): KMS_β unique for 0 < β ≤ 1; for β > 1 the extremal KMS_β states are
  indexed by Y₀ ≅ G(K^ab/K) (2.1); ground states ϕ_{∞,w}(f) = f(w). Remark 2.2(i): the symmetry that acts freely and transitively
  on the extremal states is the GALOIS group G(K^ab/K), not the time flow. p. 1: this system "is also isomorphic to a particular
  case, for Shimura data arising from a number field, of a general construction due to Ha and Paugam".
- Consequence (PROVED from the definitions): the "spontaneous symmetry breaking" of BC-type systems is breaking of the Galois /
  idele-class symmetry at β > 1. Every KMS_β state (0 < β ≤ ∞) and every ground state is σ_t-invariant BY DEFINITION. Lemma 27.1
  applies to all of them, for ℚ, for every number field, for Ha–Paugam's Shimura systems, and for Connes–Marcolli GL₂ (memo §27:
  "the lemma uses ONLY σ-invariance"). There is no non-invariant state in this literature's classification at all; the only
  non-invariant positive functionals on these algebras are vector states of non-equilibrium representations, i.e. the
  Fock/ℓ²(ℕ^×) vector states whose couplings φ_ξ(μ_k) = Σ_n c̄_{kn}c_n memo §27 (bb R2) already computed: canonical weights
  lcm(n,m)^{−1/2}, positive, WRONG-SIGNED against −Λ(n)n^{−1/2}.
- DERIVED or POSITED (KT1): derived (states). RH-equivalent by construction (KT39): no, they are ζ-blind (the partition function is
  ζ_K, the couplings are not Weil's). Scaling invariance: NOT broken. Record: CLOSED, memo §27 (invariant) + this note (the
  non-invariant members are vector states, wrong-signed, §27 bb R2). No test needed.

### 1.2 de Branges spaces attached to ζ (de Branges 1986/1992/1994; Conrey–Li 2000; Lagarias 2006)

- CITED-READ, Conrey–Li, arXiv:math/9812166 (IMRN 2000), §2–3. The space H(E) with E(z) = ξ(1 − iz), ξ(s) = s(s−1)π^{−s/2}Γ(s/2)ζ(s),
  inner product ⟨F, G⟩ = ∫ F Ḡ |E|^{−2} dx (p. 1). E is Hermite–Biehler and |E(x+iy)| is strictly increasing in y > 0
  UNCONDITIONALLY, from 0 < Re ρ < 1 (p. 6). Theorem 1 (de Branges): if Re⟨F(z), F(z+i)⟩_{H(E)} ≥ 0 for every F with F(z+i) ∈ H(E),
  then the zeros of E lie on Im z = −1/2 (i.e. RH) and Re{Ē′(w)E(w+i)/2i} ≥ 0 at every zero w. Section 3.1: at the 34th zero
  ρ = 1/2 + 111.0295…i, Re{−ξ′(ρ)ξ(1+ρ)} = −5.389100507182945·10^{−69} < 0, so (3.1) FAILS for ζ. Theorem 2 and (3.3)–(3.4): the
  F(W) version with W = 1/ξ(1−iz) fails at w = 282, Re{ξ(1+282i)/ξ(2+282i)} = −0.000131957 < 0. §3.2: both fail for L(s, χ₄) too.
  Remark p. 9 (Sarnak): the F(W) failure is PROVED without numerics, from the density of the values of log ζ(s) in 1/2 < σ < 2
  (Titchmarsh XI), for ζ and for every Dirichlet L-function. Conclusion p. 9: "It is possible that these positivity conditions
  are too strong for Hilbert spaces of entire functions associated with the Riemann zeta function".
- COMPUTED (cl_check.out, mpmath, 60 and 120 digits, identical): Re[−ξ′(ρ₃₄)ξ(1+ρ₃₄)] = −5.389100507182945181443853·10^{−69},
  |ξ′(ρ₃₄)ξ(1+ρ₃₄)| = 6.13·10^{−68} (the real part is 9% of the modulus: not a cancellation artefact);
  Re[ξ(1+282i)/ξ(2+282i)] = −1.31957293372083·10^{−4}. Both Conrey–Li witnesses reproduce.
- T2 RUN 2026-11-03 on the user's word (T2/MEMO.md af890db6; script 8e0fef94, out 920c7612; python-flint/Arb, 450 bits, 0.06 s):
  interval Newton certifies a unique zero t* ∈ 111.029535543169674524656450309944350415… ± 2.3·10⁻¹³² of Ξ(t) = ξ(1/2+it), and over
  the whole box Re[−ξ′(ρ)ξ(1+ρ)] ∈ −5.3891005071829451814438528723672085…·10⁻⁶⁹ ± 7.3·10⁻¹⁹⁹ < 0 (CERTIFIED), with
  Re[ξ(1+282i)/ξ(2+282i)] < 0 CERTIFIED too. So de Branges's (3.1) (Conrey–Li Thm 1) and (3.3) (Thm 2) are FALSE for ζ: closed row.
- Lagarias, "Hilbert spaces of entire functions and Dirichlet L-functions" (2006): FROM MEMORY, not reached in the alphaXiv index
  this session; the content I recall is the shifted family E_h(z) = ξ(1/2 + h − iz), Hermite–Biehler iff no zero has β ≥ 1/2 + h,
  hence unconditional for h ≥ 1/2 (Conrey–Li's E is h = 1/2). The record already has the shifted structures "encode θ rather than
  produce it" (CITED-RECORD obstruction/paper_v1.1.tex:269, 381; CLAIMS O14, O17: the de Branges phase form equals Weil's form on
  the damped test fe^{−h|u|} minus an explicit term from zeros with β > 1/2 + h).
- Suzuki 2023, CITED-READ arXiv:2301.00421 §1: under RH the Weil-form completion H_W is isomorphic to H(E_ξ) with
  E_ξ(z) = ξ(1/2 − iz) + ξ′(1/2 − iz) (Theorem 1.1); E_ξ is Hermite–Biehler UNDER RH (p. 2, citing [5, Thm 1]); "it is not even
  possible to define H_W, H(E_ξ) and K(Θ_ξ) without assuming the RH" (p. 3). Theorem 1.2 / Cor. 1.1: RH ⇔ ‖P̂_{Dψ}‖²_{L²} = π⟨ψ,ψ⟩_W
  for all ψ, where P̂ is built from the screw line S_t(z) of (1.5)–(1.6), which "can be expressed without zeros" (via ζ′/ζ and
  Θ_ξ = E_ξ^♯/E_ξ), and "the non-negativity of Weil's hermitian form is explained by the non-negativity of the L²-norm" (p. 4).
- Verdict. DERIVED or POSITED: de Branges's (3.1)/(3.3) are POSITED conditions (hypotheses of Theorems 1–2), and they are FALSE
  for ζ (Conrey–Li; Sarnak for (3.3)). Suzuki's identity is an RH-equivalent EQUALITY between a norm and W: type (A)/(C), KT39.
  Scaling invariance: the H(E) inner product is not invariant under the shift z ↦ z + i (the "flow" is the shift; condition (3.1)
  couples F to its shift); the Hermite–Biehler structure of E_h breaks it through the shift h. Record: NEW to the record as a
  closed item (Conrey–Li is not cited anywhere in the internal tree; grep this session). Status: CLOSED-BY-LITERATURE, pending the Arb
  certification of test T2.

### 1.3 Burnol: Sonin spaces, co-Poisson, the Krein string, and the Nyman–Beurling lower bound

- CITED-READ, Burnol, "On Fourier and Zeta(s)", arXiv:math/0112254 (Forum Math. 2004). Def. 6.1: K_λ = L²((λ,∞)) ∩ F₊L²((λ,∞)),
  the Sonin space; Thm 6.3: Mellin transforms of K_λ are entire with the functional equation, and the evaluators Z^λ_{w,k} exist.
  Def. 6.11–6.13: W_λ (closure of co-Poisson sums Σ α(t/n)/n with supp α ⊂ [λ, 1/λ], α̂(0) = α̂(1) = 0), Z_λ (span of the
  zero-evaluators Z^λ_{ρ,k}, k < m_ρ). Main Theorem 6.14: for 0 < λ < 1, K_λ = W′_λ ⊥ Z_λ; for λ ≥ 1, K_λ = Z_λ. Thm 6.20: the
  Mellin transforms of Z_λ^⊥ are exactly ζ(s)s(s−1)β(s), β entire of exponential type ≤ log(1/λ). p. 25: "the zeros of the
  Riemann zeta function are the obstructions for … the co-Poisson sums to fill up the full spaces". Note 5.6: the asymptotic
  decrease of the NB distance is (presumably) (Σ m_ρ²/|ρ|²)/|log λ| under RH.
- CITED-READ, Burnol, arXiv:math/0103058 (Adv. Math. 2002), Thm 1.3: lim inf_{λ→0} D(λ)√log(1/λ) ≥ √(Σ_ρ m_ρ²/|ρ|²) (unconditional;
  trivially +∞ if RH fails). p. 3, on Nyman–Beurling: "It is a disappointing fact that this theorem can be proven without leading
  to any new information whatsoever on the zeros lying on the critical line (basically what is at work is the factorization of
  functions belonging to the Hardy space of a half-plane)".
- Verdict. DERIVED: the positivity is the L² norm of K_λ (free). RH-equivalent by construction: K_λ = W′_λ ⊥ Z_λ makes the
  zeros the orthogonal complement of the co-Poisson (prime-side) space, and "W_λ dense in K_λ as λ → 0 after removing Z_λ" is
  the NB criterion (type (A)/(C)). Scaling invariance: broken by the cut-off λ (K_λ is not dilation-invariant; the chain K_λ is
  decreasing). Record: KT5 (KT_INDEX.md:132) already kills "Burnol's operator alone" (archimedean conductor); M1 §23.2 asked to read
  Burnol at source for the Sonin/co-Poisson ↔ NB link: DONE above; it is Theorem 6.14. CLOSED as a reformulation.

### 1.4 Nyman–Beurling / Báez-Duarte / Hardy-space H²

- CITED-READ, Báez-Duarte, arXiv:math/0202141, Thm 1.1: RH ⇔ χ ∈ closure of B_nat = span{ρ_a : a ∈ ℕ}, ρ_a(x) = {1/(ax)}, in
  H = L²(0,∞). p. 2: the natural approximation F_n = Σ_{a≤n} μ(a)ρ_a DIVERGES in H ([2],[3]); the Selberg-mollified S_n is the
  Conrey–Myerson object; (1.2): any F in span{ρ_{a_k}} with max a_k = N has ‖F − χ‖ ≥ C/√log N. Cor. 3.1: RH ⇔ f_{ε,n} =
  Σ_{a≤n} μ(a)a^{−ε}ρ_a converges in H as n → ∞ for all sufficiently small ε > 0. The ⇒ direction uses Littlewood/Balazard–Saias
  (Σ μ(a)a^{−s} → 1/ζ(s) for Re s > 1/2 under RH); the ⇐ direction is the NB theorem itself.
- CITED-READ, Manzur–Noor, arXiv:2610.03568 (2026): Noor's H²(𝔻) reformulation: RH ⇔ N = span{h_k} dense in H²; (D): the Riesz
  kernel k_s ∈ N^⊥ ⇔ ζ(s) = 0 (Re s > 1/2); Thm 5.1: RH ⇔ N̄ is invariant under the group T_τ (quasi-conjugate to the diagonal
  unitary (j+1)^{iτ}); (21): if ζ(ρ) = 0 with Re ρ > 1/2 then dist(T_τ h_k, N̄) ≥ |ζ(ρ−iτ)||k^{1−ρ+iτ} − 1|/(|ρ|‖k_ρ‖) > 0, i.e. the
  reproducing-kernel floor. (Acknowledged AI assistance in §6; the mathematics is elementary and checked here.)
- Record: M1 §23.1–23.2 (CITED-RECORD) already identifies the global object's RH content with Beurling's outerness = NB;
  Telperion's BaezDuarteEmitter certifies the Bagchi-family caps U₂..U₇ (CITED-RECORD ehc1/release5/clone1/telperion/README.md:258).
- Verdict. DERIVED: the positivity is a norm (free). RH-equivalent by construction: yes (Nyman, Beurling, Báez-Duarte, Noor).
  Where it breaks scaling invariance: the target χ = 1_{(0,1]} and the half-line (0,1] are not dilation-invariant; the dilations
  act as a semigroup on L²(0,1), which is why Beurling's invariant-subspace theorem applies at all. KT39: the criterion detects a
  zero ρ with β > 1/2 through the explicit floor √(2β−1)/|ρ| (Prop. N3 below), i.e. it visibly breaks on DH THROUGH THE ZERO, not
  at the Euler-product axiom; the Euler product enters only through the Möbius approximants (the "Euler side"), and their
  convergence is Littlewood's theorem, i.e. a zero-free half-plane. CLOSED as type (C).

### 1.5 Connes–Consani(–Moscovici) 2020–2026

- CITED-RECORD: Connes 1999 (M1 §14: Δ_Λ = Tr((S_Λ − Q′_Λ)V(f)) of positive type by projection domination; the global cutoff trace
  formula ⇔ RH; over ℚ the sharp B_Λ = {0}); CC 2006.13771 (M1 §15: Sonin compression at ∞, 2L ≤ log 2, the compact K with one
  eigenvalue > 1 conditioned away by Toeplitz discretisation, Thm 6.11 computer-assisted); CCM 2310.18423 (M1 §15: semilocal Sonin
  spaces realised in one de Branges space with S-dependent inner products); CC 2106.01715 (M1 §23: E(S₀^ev) lies in the RADICAL of
  the Weil form; ζ-cycles carry the critical zeros only; Thm 6.4 / Cor 6.5); CC 2205.01391 and the Jacobian paper 2602.15941
  (M1 §25.4, §13: RR on the curve, no square, no positivity); CCM zeta spectral triples 2511.22755 (search2/M2/approximants.md §6:
  any Toeplitz-like T ≥ 0 gives real zeros of det_reg(D″ − s), "EP5/DH-blind by construction"; the content is window positivity;
  C2 tracks DH to L = 1.75 and fails at 1.86).
- CITED-READ this session, Suzuki arXiv:2610.32704 (Oct 2026), abstract and §1–3: assuming RH, the differentiation operator on the
  window Weil Hilbert space H(A_a) (Q_W-completion of C_c^∞(−a,a)) has a distinguished self-adjoint extension D̄_{a,π} (phase π,
  reflection-invariant, 0 ∉ spectrum) whose positive eigenvalues t_{a,n} ↘ γ_n; Thm 3.3: (D̄_{a,π})^{−1} = j_a^* D_{π/2}^{−1} j_a, a
  COMPRESSION of the global inverse. p. 1: "All these finite-interval results hold without assuming RH" for H(T_a), T_a = A_a − λ,
  λ below the bottom of the spectrum (from 2606.09096). §6: the Gram matrix G_{a,N} "does not require RH or any information about
  the zeros"; condition numbers 4.7·10⁷ (X = 3) to 2.3·10³⁴ (X = 11); "the numerical agreement should not be interpreted as a
  rigorous error bound".
- The alphaXiv recency search (keywords Connes, Consani, Weil positivity, Sonin, prolate, ζ-cycles, RR Spec ℤ) returned no CC paper
  after 2602.15941 on positivity; 2606.06604 and 2609.00299 ("absolute geometry of Spec ℤ", "absolute twistor line") are not by
  CC and claim no positivity (abstracts only; not read further).
- Verdict. DERIVED: yes, by projection domination (S_Λ ≥ Q′_Λ; Sonin compression; L² on a circle). RH-equivalent by construction: the
  EQUALITY lim Δ_Λ = W is the global trace formula ⇔ RH (Connes Thm 5); the ζ-cycle statement sees critical zeros only (§23);
  Suzuki's H(A_a) exists iff window positivity (λ_a ≥ 0), and H(T_a) exists always by a free shift. Scaling invariance: broken by the
  cut-offs Q_Λ, S_Λ, the window (−a,a), the Sonin condition at λ; restored in the limit. Record: CLOSED at finite S (M1 §20 Thm 20.4,
  log singularity at ρ = q); global = NB outerness (§23.1); (Precision) obstruction (CORE:63–65). No new decidable test beyond the
  record; CC 2021's numerics are published (31 zeros).

### 1.6 Toeplitz / Hankel / Laguerre–Pólya families (boundary-condition and truncation positivities)

- CITED-READ, Min–Kang, alphaXiv 2609.riemann-xi-pairing-hankel-stieltjes (Sept 2026), Thm 3.3: RH ⇔ the two Hankel families
  H_N = (m_{i+j}), H_N^{(1)} = (m_{i+j+1}) of the Taylor coefficients of R = F′/F, ξ(s) = F((s−1/2)²), are positive definite at every
  order (Stieltjes moment problem + Hadamard product of genus 0, p. 3–4). The paper itself says (p. 1): "Merely changing the Riemann
  hypothesis into another equivalent proposition does not complete a proof"; §7.4: "checking Δ_N, Δ_N^{(1)} > 0 only up to a finite
  N₀ does not imply RH"; the Euler product appears nowhere in the criterion. Appendix B: low-order determinants are positive
  numerically (not interval-certified).
- Record: the Laguerre–Pólya / Jensen family and Schoenberg's total positivity are CITED-RECORD search2/M1/mult_positivity.md §1
  ("the multiplicative or ID structure is indexed by the ZEROS: the Hadamard product … It is not Euler's product") and
  search2/M2/approximants.md §5 (GORZ 2019). The Toeplitz-minor version (alphaXiv 2607.16795, abstract only) is the same LP class.
- Verdict. DERIVED: no, POSITED-as-equivalent. KT39: yes, by construction. Scaling invariance: these are positivities of a
  coefficient sequence, with no flow at all; they are "non-invariant" vacuously. Fakes: a Hankel/Toeplitz minor of finite order
  fails for DH at the order where its off-line zero is felt (Stieltjes measure with a non-real atom): a zero-detector. KT63
  ("finitely many ⇒ none") governs the finite rungs. CLOSED, type (C).

### 1.7 Suzuki's screw function and the window Hilbert space with boundary conditions

- CITED-RECORD hodge1/A/literature_map.md:167–204 (Suzuki 2606.09096 v3: A_a = Friedrichs extension of D*G_aD; Thm 1.4 simple even
  ground state for small a only; the constant −log a − (2A+1) = −1.815 at a = 0.549 so "perturbative log-dominance cannot reach the
  window"). CITED-READ 2301.00421 §2.1: the screw kernel G_g(t,u) = g(t−u) − g(t) − g(−u) + g(0) is non-negative definite iff g ∈ G_∞,
  and under RH g_ξ(t) = Σ m_γ (e^{iγt} − 1)/γ² with τ = Σ m_γ δ_γ (5.3): the positive measure IS the zero measure.
- Verdict: the screw kernel's increments are translation-INVARIANT (that is the definition of a screw line, §2.1), so this is
  not a non-invariant positivity; it is Weil positivity on triangle tests (search2/M1 §1 already recorded the collapse). The
  boundary-condition structures (self-adjoint extensions D̄_{a,θ}, 2610.32704) live on H(A_a), which needs λ_a ≥ 0 = window
  positivity, or on H(T_a) after the free shift. CLOSED by Theorem N1.

## 2. The structural theorem: escape (2) in state form is a window collapse

(Revised after bb REVIEW_NIP1_N1 9f5f0bce, R1–R5, pre-revision copy SCOPE_pre_R_d97ebd35.md; bb Add.1 ac87d68f PASS, two nits
applied, pre-nit copy SCOPE_pre_nits_548fbb3f.md.)

**Definition.** A state-type sign source on the window of half-width L is a triple (𝒜, π, φ): 𝒜 a unital *-algebra; π a
*-homomorphism from the convolution *-algebra C_c^∞(ℝ) (f* := f̃, f̃(x) = conj f(−x); x = log of the dilation, so π is a dilation
representation, Connes's ϑ) into 𝒜; φ a positive linear functional, or positive weight, on 𝒜 (φ(a*a) ≥ 0 wherever finite), NOT
assumed invariant under any flow on 𝒜, such that
  φ(π(f)π(f)*) = W(f ∗ f̃)  for every f ∈ C_c^∞(−L, L),
W the Weil distribution (Bombieri's normalisation, pole terms included). Connes's Δ_Λ = Tr((S_Λ − Q′_Λ)V(·)) is of this form with
𝒜 = B(L²(X)), π = V, φ = the weight Tr((S_Λ − Q′_Λ)·) (CITED-RECORD memo §14).

**Inputs, read at source.**
- Krein's extension theorem. CITED-READ Jorgensen–Tian arXiv:1712.07264, Cor. 2.2 (p. 4): "Let a function f (or a tempered
  distribution) be given on a finite open interval in ℝ, but assumed positive definite there; then it automatically has a positive
  definite extension to ℝ (in the same category)"; proof deferred there to [JPT16] = Jorgensen–Pedersen–Tian, LNM 2160 (2016), and
  Lemmas 1.3–1.4. The original is M. G. Krein 1943 (CITED-READ as a reference only: Pevnyi–Sitnik arXiv:1609.01218 p. 3, "this
  article considers the problem of extending a function positive definite on (−R, R) to the whole real axis", ref. [6], Selected
  Works vol. 1 pp. 16–48). Krein's theorem is NOT load-bearing below: Lemma K re-proves the distributional case we need.
- Bochner–Schwartz. CITED-READ Norvidas arXiv:2009.02802 p. 3: "A distribution F ∈ D′(ℝ) is said to be positive definite if
  (F, φ ∗ φ⋆) ≥ 0 for all φ ∈ D(ℝ). The Bochner–Schwartz theorem states that F ∈ D′(ℝ) is positive definite if and only if F is the
  Fourier transform of a nonnegative tempered measure on ℝ [Vladimirov, p. 125]"; and Jorgensen–Tian Thm 2.1(a)–(b) (p. 4): the
  Hilbert completion H_f of {φ ∗ f} under ⟨f(x−y), φ ⊗ φ̄⟩ maps isometrically onto L²(ℝ, μ) by φ ∗ f ↦ φ̂, i.e. ‖φ ∗ f‖² = ∫|φ̂|² dμ.
  Lemma 2.6 there (p. 6) is the Stone-theorem proof of the isometry; Remark 2.7: "mutatis mutandis" for p.d. tempered distributions.

**Lemma K (Krein for the window form; PROVED, self-contained, no coercivity, no RH).** Let T be a distribution on (−2L, 2L) with
T(f ∗ f̃) ≥ 0 for all f ∈ C_c^∞(−L, L), Hermitian (T(φ̃) = conj T(φ)) — the Weil distribution is real and even, so it qualifies. Then
there is a positive Radon measure ν on ℝ with
  T(f ∗ f̃) = ∫_ℝ |f̂(t)|² dν(t)  for all f ∈ C_c^∞(−L, L),   f̂(t) := ∫ f(x)e^{itx}dx.
Proof. (i) The window space. Let N := {f ∈ C_c^∞(−L,L) : T(f ∗ f̃) = 0}; by Cauchy–Schwarz for the PSD form ⟨f, g⟩ := T(f ∗ g̃), N is a
subspace and the form descends to C_c^∞(−L,L)/N; let H be the completion, v_f the class of f. No strictness is used.
(ii) The symmetric operator. S v_f := v_{if′}. Symmetry: ⟨if′, g⟩ = T(i(f ∗ g̃)′) = ⟨f, ig′⟩, since (g̃)′ = −(g′)~ gives
f ∗ (ig′)~ = i(f ∗ g̃)′. Well-defined on the quotient: if f ∈ N then |⟨if′, g⟩|² = |⟨f, ig′⟩|² ≤ ‖f‖²‖ig′‖² = 0 for all g, hence
v_{if′} = 0 (this answers bb R2: the quotient keeps S well-defined). S is densely defined on H.
(iii) A self-adjoint extension exists. J v_f := v_{f̃} is a well-defined antiunitary involution on H (‖f̃‖ = ‖f‖ and ⟨f̃, g̃⟩ =
conj⟨f, g⟩ by Hermitian symmetry and commutativity of convolution), and J S = S J (both send v_f to v_{(if′)~} = v_{i(f̃)′}: indeed
conj(i f′(−x)) = −i conj f′(−x) = i d/dx[conj f(−x)]). A symmetric operator commuting with a conjugation has equal deficiency indices
and therefore a self-adjoint extension S̄ (von Neumann; Reed–Simon II, Thm X.3; FROM MEMORY for the theorem number, the statement is
standard). Fix one.
(iv) The local translations are implemented. Let U(x) := e^{ixS̄}. For f ∈ C_c^∞(−L+δ, L−δ) and |x| < δ, τ_x f := f(· − x) lies in
C_c^∞(−L, L), and c(x) := v_{τ_x f} is differentiable in H with c′(x) = v_{−(τ_x f)′} = i S c(x) = i S̄ c(x) (T is continuous on
C_c^∞(K) for compact K ⊂ (−2L, 2L), so f ↦ v_f is continuous from C_c^∞(K′), K′ ⊂ (−L, L)). d(x) := U(x)v_f satisfies the same
equation with the same initial value; e := c − d has d/dx‖e‖² = 2 Re⟨iS̄e, e⟩ = 0, so e ≡ 0: U(x)v_f = v_{τ_x f} for |x| < δ. Hence,
for supp h ⊂ (−δ, δ): ∫ h(x) U(x) v_f dx = v_{h ∗ f} (Riemann sums converge on both sides), i.e. v_{h∗f} = ĥ(S̄) v_f, with
ĥ(S̄) := ∫ h(x) e^{ixS̄} dx by the spectral theorem.
(v) The measure. Fix g ∈ C_c^∞(−1, 1), g ≥ 0 even, ∫g = 1, so ĝ is real with ĝ(t) ≥ ∫ g cos(x) dx =: c₀ > 0 for |t| ≤ 1; put
g_n := n g(n·), so ĝ_n(t) = ĝ(t/n) ≥ c₀ on [−n, n] and |ĝ_n| ≤ 1 everywhere. Let μ_n be the spectral measure of S̄ in the vector
v_{g_n} (n > 2/L). By (iv), for k ≥ n: v_{g_n ∗ g_k} = ĝ_n(S̄) v_{g_k}, so its spectral measure is |ĝ_n|² μ_k. As k → ∞,
g_n ∗ g_k → g_n in C_c^∞, so v_{g_n∗g_k} → v_{g_n} in H, and spectral measures of norm-convergent vectors converge in total
variation. Hence |ĝ_n|² μ_k → μ_n in total variation for every n, and on [−n, n], where |ĝ_n|² ≥ c₀², μ_k|_{[−n,n]} converges in
total variation to μ_n/|ĝ_n|². The limits are consistent across n (they come from the one sequence μ_k), so they define a positive
Radon measure ν on ℝ with |ĝ_n|² ν = μ_n for every n (on each [−m, m], hence on ℝ).
(vi) The identity. For f ∈ C_c^∞(−L, L) choose n with supp f ⊂ (−L + 1/n, L − 1/n). By (iv), v_{f∗g_n} = f̂(S̄) v_{g_n}, so
T((f∗g_n) ∗ (f∗g_n)~) = ‖v_{f∗g_n}‖² = ∫|f̂|² dμ_n = ∫ |f̂|²|ĝ_n|² dν. As n → ∞ the left side tends to T(f ∗ f̃) (f ∗ g_n → f in
C_c^∞); on the right, Fatou gives ∫|f̂|² dν ≤ T(f ∗ f̃) < ∞, and then dominated convergence (|ĝ_n| ≤ 1, ĝ_n → 1 pointwise) gives the
limit ∫|f̂|² dν. ∎
Remarks. The choice of S̄ in (iii) is free; different extensions give different ν. ν is tempered, directly from (v): ν([−n, n]) ≤
c₀^{−2} μ_n([−n, n]) ≤ c₀^{−2} ‖v_{g_n}‖² = c₀^{−2} T(g_n ∗ g̃_n) = O(n^{k+1}), where k is the order of T on a compact neighbourhood of
0 (g_n ∗ g̃_n = n(g ∗ g̃)(n·) has j-th derivative of size O(n^{j+1})). So f ↦ ∫ f̂ dν is a positive-definite tempered distribution on ℝ
extending T from the window: Krein's theorem in Jorgensen–Tian's form, Cor. 2.2, recovered. Temperedness is not used below.

**Theorem N1 (PROVED).**
(a) A state-type sign source on the window L exists iff W(f ∗ f̃) ≥ 0 for all f ∈ C_c^∞(−L, L) (window Weil positivity at L).
(b) Let 𝒦_L be the set of positive Radon measures ν on ℝ with W(f ∗ f̃) = ∫|f̂|² dν for all f ∈ C_c^∞(−L, L). If the window form is
  PSD then 𝒦_L is a non-empty CONVEX set (Lemma K; convexity is immediate), in general not a point: its members are the Krein
  extensions of the window form. For ANY state-type source (𝒜, π, φ) on window L, only the restriction of ψ := φ∘π to the window
  enters the defining identity, and that restriction is W; so the content of every source, invariant or not on 𝒜, is the window form,
  represented by the members of 𝒦_L and by nothing else.
(c) Consequences. (i) Existence of a state-type source is not a discriminator between ζ and the zoo: by (a) it exists for DH exactly on
  L ≤ L* ≈ 1.713 (CITED-RECORD KT4, KT_INDEX.md:131: DH's window form first fails past L* ≈ 1.713 through the zero 0.8085 + 85.70i) and for
  every fake on its own positive windows, i.e. for DH on L ≤ L* ≈ 1.713, the boundary included (λ = 0, the PSD case of Lemma K). (ii) A
  candidate of type (2) must therefore present a FAMILY ν_Λ ∈ 𝒦_{L} computed WITHOUT the zeros, together with a DERIVED convergence of
  ν_Λ to Weil's spectral side on every window; the limiting equality is the global trace formula, RH-equivalent (Connes 1999 Thm 5,
  memo §14). "Non-invariance" of φ on 𝒜 is not the lever, because W sees φ only through φ∘π, which is a positive-definite object on
  the dilation group (a translation-invariant kernel on the window); φ's behaviour on the rest of 𝒜, invariant or not under any flow,
  is invisible to W. M1 §27's σ-invariance is invariance under the DUAL (time) flow, which is what kills cross-degree couplings; a
  non-invariant φ can carry them, and N1 shows that requiring them to equal Weil's on window L is window positivity at L. (iii)
  Escape (2) in state form is a collapse in the KT1 sense at every L: its existence follows from window positivity, which is the
  (Precision) obstruction (CORE.md:63–65).

Proof. (a, ⇒) φ(π(f)π(f)*) ≥ 0 by positivity of φ. (a, ⇐) By Lemma K pick ν ∈ 𝒦_L. Take 𝒜 := L^∞(ℝ, ν), π(f) := f̂|_{supp ν} (a
*-homomorphism: (f ∗ g)^ = f̂ ĝ and (f̃)^ = conj f̂), φ(a) := ∫ a dν (a positive weight, finite on ν-integrable a). Then
φ(π(f)π(f)*) = ∫|f̂|² dν = W(f ∗ f̃) for supp f ⊂ (−L, L). One line, valid in the PSD case. (b) Non-emptiness is Lemma K; convexity
is linear; the statement about an arbitrary source is the observation that φ enters the definition only through f ↦ φ(π(f)π(f)*) =
φ(π(f ∗ f̃)) on the window, which equals W there. (c) follows. ∎

Remark (strict case; the de Branges refinement; not load-bearing). If the window form is strictly positive (λ_L > 0, Suzuki's (2.4),
CITED-READ 2610.32704 §2.2), then ANY ν ∈ 𝒦_L makes the Fourier image of the window space a de Branges space: with a representing
measure in hand, |F_w(t)| = |F(t)| on ℝ gives the zero-shift isometry, which is exactly the step Suzuki's Prop. 2.1 takes from the
spectral sum (2.3) over real zeros, i.e. from RH (bb R1: Prop. 2.1 is stated and proved under RH; the SCOPE's earlier claim that it
uses only (2.4) was WRONG and is withdrawn). In that setting the self-adjoint extensions D̄_{L,θ} of i d/dx (deficiency (1,1) by
2610.32704 §3.1 (3.1), whose continuity argument uses (2.2) and so RH; an RH-free version of the deficiency computation would have to
come from 2606.09096, not re-read, bb) give atomic measures ν_θ = Σ_{t∈σ(D̄_{L,θ})} J_L(t,t)^{−1} δ_t, by de Branges's orthogonal-set
theorem (Theorem 22, FROM MEMORY for the number); these are distinguished extreme members of 𝒦_L, not "the only content" (bb R4).
Under RH the θ = π atoms converge to the zeros (2610.32704 Thm 1.1) and W(L, π; ·)/W(L, π; 0) → Π(1 − z²/γ²) (Thm 1.2): the
location-free data of KT76. The constructed source Tr(ρ_θ ·) is Ad(e^{ixD̄_{L,θ}})-invariant; that is a property of this construction,
not of every source (bb R5). Nothing in Lemma K or Theorem N1 uses ζ: they run verbatim for DH, EP5, Beurling systems, any Hermitian
distribution positive on the window. That is the point.

Status of Theorem N1: elementary; the only external inputs are von Neumann's conjugation criterion, Stone's theorem and the spectral
theorem. A located form, not RH progress.

## 3. Candidate table

| Candidate | Positivity | KT39 (RH-equiv. by construction) | Breaks scaling invariance at | Record status | Pointer |
|---|---|---|---|---|---|
| BC / Hecke / LLN / Ha–Paugam / CM-GL₂ KMS, ground, symmetry-broken states | derived (states) | no; ζ-blind | NOT broken (σ-invariant by definition) | CLOSED | memo §27; LLN 0710.3452 p. 2, 5, 6, 8 |
| Fock vector states on C*(ℕ^×) (the only non-invariant states there) | derived | no; wrong-signed | the vector ξ | CLOSED | memo §27 bb R2 |
| Connes 1999 Δ_Λ; CC 2020 Sonin at ∞; CCM 2023 semilocal; M1's ε_S | derived (projection domination) | equality with W ⇔ RH | cut-offs Q_Λ, S_Λ; Sonin at λ | CLOSED finite S (Thm 20.4); global = NB | memo §14, §15–20, §23 |
| CC 2021 ζ-cycles | derived (L²) | sees critical zeros only | circle length L | CLOSED (redoes published work) | memo §23 |
| CCM zeta spectral triples, Toeplitz T | derived (any T ≥ 0) | content = window positivity | Toeplitz truncation | CLOSED | search2/M2 §6 |
| de Branges condition (3.1)/(3.3) on H(E), E = ξ(1−iz) | POSITED, and FALSE for ζ | would imply RH | the shift z ↦ z+i | NEW; closed by literature; T2 certifies | Conrey–Li math/9812166 §3 |
| Lagarias shifted E_h, differenced ξ | derived for h ≥ 1/2 | encodes θ | shift h | CLOSED | paper:269, 381; CLAIMS O14, O17 |
| Burnol K_λ, co-Poisson W_λ, Krein string | derived (L²) | K_λ = W′_λ ⊥ Z_λ: NB | cut-off λ | CLOSED (KT5 + §23.2 verified) | math/0112254 Thm 6.14 |
| Nyman–Beurling, Báez-Duarte, Noor H² | derived (norm) | yes | half-line (0,1]; target χ | CLOSED (C) | math/0202141; 2610.03568 |
| Hankel–Stieltjes, Toeplitz minors, LP/Jensen | posited-as-equivalent | yes (Hadamard product) | no flow | CLOSED (C); KT63 | 2609.…hankel-stieltjes Thm 3.3; search2/M1 §1 |
| Suzuki screw line S_t; H_W; H(A_a), H(T_a); D̄_{a,θ} | derived (L²) under RH / after shift | equality ⇔ RH; λ_a ≥ 0 = window positivity | window (−a,a); boundary phase θ | CLOSED by Theorem N1 | 2301.00421 Thm 1.2; 2610.32704 Thm 3.3 |

Every entry is already in the closed list, is closed by Theorem N1, or (de Branges) is closed by a published counter-witness that the
record did not yet hold. No candidate is left for which a first test could PASS.

## 4. The three decidable first tests, ranked

### T1 (rank 1). Lemma K and Theorem N1 written up and bb-checked; the DH consistency check.
- Object: the triple (𝒜, π, φ) of §2, the window form W|_{C_c^∞(−L,L)}, and the convex set 𝒦_L of its representing measures.
- What decides it: the proofs in §2 (no code; inputs: von Neumann's conjugation criterion, Stone, the spectral theorem; Krein and
  Bochner–Schwartz are CITED-READ but not load-bearing). Then one finite consistency computation already on record: DH's window form is
  positive for L < 1.713 and not beyond (KT4), so a state-type source exists for DH on L ≤ 1.713 (PSD case included). If someone
  exhibits a state-type source on a window where the window form is NOT positive, Theorem N1(a) is refuted (it cannot be, but that is
  the falsifier).
- Named failure on the zoo: Theorem N1 is object-agnostic; the calibration is that it assigns a state-type source to EVERY fake on
  its positive windows (DH to 1.713; EP5/EPQ2 on their windows), so "non-invariant positivity exists" fails CORE's closure rule
  (CORE.md:40–44) by never failing at any axiom. That is the closure.
- Early stop: if bb finds a gap in Lemma K, fall back to Krein's theorem as CITED-READ (Jorgensen–Tian Cor. 2.2, proof in JPT16 LNM
  2160) plus Bochner–Schwartz (Norvidas p. 3), which give the same ν; (a, ⇐) via L^∞(ν) is unchanged. The de Branges remark is not
  load-bearing and may be dropped.
- Outcome: CLOSED for escape (2) in state form; the surviving form is Connes's family-with-derived-limit, already located (§14, §23).

### T2 (rank 2). de Branges's positivity condition: Arb-certified counter-witness.
- Object: H(E), E(z) = ξ(1 − iz), condition (3.1) Re⟨F, F(z+i)⟩_{H(E)} ≥ 0 for all F with F(z+i) ∈ H(E) (Conrey–Li §2–3), and the
  F(W) condition (3.3) with W = 1/ξ(1−iz).
- What decides it: (3.1) is universally quantified; de Branges's Theorem 1 gives the necessary condition Re{−ξ′(ρ)ξ(1+ρ)} ≥ 0 at
  every zero ρ. Certify in Arb (ball arithmetic, ≥ 400 bits): ρ₃₄ to 10^{−50} (Arb's zeta zero isolation), ξ′(ρ₃₄) by the
  ball-arithmetic derivative of ξ, ξ(1+ρ₃₄), and the sign of the real part of the product. Expected: Re = −5.3891…·10^{−69} with the
  ball excluding 0 (COMPUTED here in mpmath at 60 and 120 digits, cl_check.out). For (3.3), certify Re{ξ(1+282i)/ξ(2+282i)} < 0 the
  same way, and record Sarnak's analytic proof (Conrey–Li p. 9) as PROVED-CITED. Cost: under one hour; Telperion's existing Arb
  harness suffices (DH off-line zeros to 20000 are already Arb-certified, memory reference_dh_offline_zeros_20000).
- Named failure on the zoo: not applicable as a mechanism: the condition is false for the true object. For the record: Theorem 1
  applies verbatim to any Hermite–Biehler E with E* = E(z−i), so for DH's completed function the condition fails too (contrapositive
  of Theorem 1, DH has off-line zeros): the condition fails for ζ and DH alike, at different witnesses, which is the KT4-type
  signature of a zero-detector, not a sign source.
- Early stop: if the Arb ball at ρ₃₄ contains 0 at 400 bits, raise precision; the mpmath values are stable to 25 digits, so a
  failure to certify would indicate a harness bug, not a mathematical doubt.
- Outcome: CLOSED-PROVED (posited positivity, false) — a new closed row for the record. DONE 2026-11-03: T2/MEMO.md af890db6.

### T3 (rank 3). The equivalence family: the zero-detector floor, with DH's number.
- Object: Bagchi's NB family g_k = {1/(kx)} − {1/x}/k on (0,1] (Telperion's family), target χ = 1_{(0,1]}, and the analogous family
  for any Dirichlet series F(s) = Σ a_n n^{−s} (a₁ = 1) of the zoo, ρ_F(x) := c_F/x − Σ_{n≤1/x} a_n restricted to (0,1] (c_F the
  residue at s = 1, 0 for DH), whose Mellin transform on 1/2 < σ < 1 is (c_F − F(s))/s up to the (1,∞) correction.
- Proposition N3 (PROVED, five lines). If F(ρ₀) = 0 with β₀ = Re ρ₀ > 1/2, then for every finite combination G of the family,
  ‖χ − G‖_{L²(0,1)} ≥ √(2β₀ − 1)/|ρ₀|. Proof: ĝ(ρ₀) = 0 for every family member (Mellin transform −(F(s)/s)(k^{−s} − k^{−1}) vanishes
  at a zero), χ̂(ρ₀) = 1/ρ₀, and |ĥ(s)| ≤ ‖h‖_{L²(0,1)}(2σ − 1)^{−1/2} by Cauchy–Schwarz against x^{σ−1}. (This is Manzur–Noor's (21)
  in the Mellin picture.) For DH's zero the floor is 0.0091655351876034… (CERTIFIED in Arb, T3/MEMO.md §2, together with the simple
  off-line zero ρ₀ = 0.808517182456637… + 85.699348485377592…i; cl_check.out's 0.0091652 came from the rounded 0.8085 + 85.70i and is
  superseded). For ζ the floor is 0 iff RH;
  Telperion's certified cap at N = 7 is U₇ = 0.02439 (CITED-RECORD README:258), above every hypothetical floor.
- What decides it: the proof; optionally the exact Gram of the DH family at N ≤ 7 to watch d_N^{DH} stall above 0.00917 (step
  functions with algebraic values, exact arithmetic; ≤ 30 min). Not needed for the verdict.
- Named failure on the zoo: the NB machinery runs unchanged on DH (no Euler product is used anywhere in Beurling's theorem) and
  fails THROUGH THE ZERO, with the explicit floor; it fails at no axiom. That is exactly KT39's "if it does not visibly break there
  [on DH] at the axiom, it is wrong" in the zero-detector direction. The Euler side (Möbius approximants, Báez-Duarte Cor. 3.1) is
  Littlewood's theorem: convergence of Σ μ(a)a^{−s} is a zero-free half-plane, i.e. a QRH statement, not a sign source.
- Early stop: none needed; if a referee insists on the finite Gram computation, stop at N = 7.
- Outcome: CLOSED (C) for NB, Báez-Duarte, Noor-H², Burnol's K_λ, and (by the same Hadamard-product argument, search2/M1 §1) the
  LP/Hankel/Toeplitz families. The equality statements (Suzuki 2301.00421 Thm 1.2; Connes Thm 5) are the same family in equality
  form. DONE 2026-11-04: T3/MEMO.md (Prop N3 proved with the per-family hypothesis check; DH zero and floor Arb-certified;
  per-family theorem and RH-entry table), script t3a 0.2 s.

## 5. KT-NIP1 v1 (draft kill test; KT73, KT1, KT39 and CORE's closure rule apply by reference)

A "non-invariant positivity" candidate passes only if it meets every item 0–7:
- 0. Statement exact. The algebra 𝒜, the dilation representation π, the positive functional φ (or family φ_Λ), and the window L,
  stated exactly; which of the three types (A) family-with-derived-limit, (B) posited condition, (C) equivalence it is.
- 1. Labels. Every step PROVED or CITED-READ.
- 2. Not Theorem N1. The candidate's positivity is not the window form's own GNS: its Bochner measure ν_Λ (or its Gram on the
  window span) is computed WITHOUT the zeros and WITHOUT positing W, and is exhibited numerically on a window where W's positivity is
  non-trivial (even sector, L ∈ [0.45, 0.55] at least; CITED-RECORD memo §15 T-S2).
- 3. Derived limit. For type (A): the convergence ν_Λ → Weil's spectral side on every window is PROVED, with the ζ-specific step
  named (KT73(1): Γ_ℝ, Λ_F = Λ, a(n) ≡ 1, conductor 1). For a finite-S construction: it does not stop at 2L = log q (M1 Theorem 20.4
  must be circumvented, not ignored).
- 4. Not type (B) or (C). A posited positivity condition must be TRUE for ζ (de Branges's (3.1) and (3.3) are false: T2); an
  RH-equivalence is a reformulation (KT39) unless it comes with item 3.
- 5. Sign is non-invariant for a reason. The candidate names where its positivity breaks scaling invariance (cut-off, boundary,
  Sonin, Toeplitz, target vector) and shows that Lemma 27.1 (memo §27) is not re-entered in the limit, i.e. that the cross-degree
  couplings −Λ(n)n^{−1/2} appear with the right sign in ν_Λ before the limit is taken.
- 6. Calibration (CORE :38–43). Run on each zoo fake, it fails at exactly the fake's axiom, with the step named: DH, EP5, EPQ2 at
  "no Euler product" (not through the fake's off-line zero: a construction that merely stops where the fake's window form goes
  negative is Theorem N1(c)(i) and fails this item); TW at the functional equation; G at the single pole and Ramanujan; N8, ζ_A at real
  weights; BDR-deletion, PT2 at no FE or wrong support. Quadratic ζ_K consistent with the verified zeros (Platt 2016; Watkins 2004;
  Lu–Zaman–Zhao 2026). An empty calibration set is never passed. Ring-less fakes: the candidate says at which step a fake's Dirichlet
  series or comb breaks the construction of ν_Λ (for Connes: the adele class space does not exist for DH; KT4's router).
- 6b. KT73 (KT-SYN) in full.
- 7. Independent check by bb; governance as in har1/PLAN.md item 8.

**Gate default: NO.** A GO needs every item met with evidence.

**Early stops.**
- CLOSED needs a PROVED negative. Theorem N1 (T1) is a proved negative for the state form; T2 is a proved negative (certified
  witness) for de Branges's condition; Proposition N3 (T3) is a proved negative for the equivalence family as a sign source.
- A negative found only on a finite truncation (e.g. finite-S) is recorded as NOT FOUND with its range, as the record already does
  for Theorem 20.4 (closed at 2L = log q, finite S).
- Order: T1 (no code) first; T2 (one Arb run) second; T3 only if a reader wants the DH number certified. T1 written (§2, bb PASS), T2 and T3 RUN and CERTIFIED.

## 6. What is NOT closed, honestly

- Connes's global reduction (type (A), all primes at once) is not closed by anything here; it is located (M1 §14: S-locality of the
  global cutoff; §23: its RH content is Beurling outerness). Theorem N1 says nothing new about it except that its "non-invariance"
  is not what carries the content.
- Lemma K is this memo's own proof of Krein's theorem for the window form; Krein (Jorgensen–Tian Cor. 2.2, proof in LNM 2160, not
  read) and Bochner–Schwartz (Norvidas p. 3) are CITED-READ as statements and are not load-bearing. The de Branges remark cites
  Theorem 22 by number FROM MEMORY and is not load-bearing. The earlier claim that Suzuki's Prop. 2.1 uses only coercivity was wrong
  (bb R1) and is withdrawn; the remark now says where RH enters there.
- Lagarias 2006 was not reached at source; nothing here depends on it.
- The de Branges closure rests on one certified witness (T2 pending Arb); Conrey–Li's and my mpmath values agree to 25 digits.

Not progress on RH.

## 7. Sources consulted

CITED-READ this session (alphaXiv page text): Conrey–Li math/9812166 pp. 1–10; Burnol math/0112254 pp. 1, 4–5, 25, 32–37, 40, 43, 45,
49; Burnol math/0103058 pp. 1–17; Báez-Duarte math/0202141 pp. 1–7; Laca–Larsen–Neshveyev 0710.3452 pp. 1–12; Suzuki 2301.00421
pp. 1–5, 9–17, 19; Suzuki 2610.32704 pp. 1–10, 14–16; Manzur–Noor 2610.03568 pp. 1–7; Min–Kang 2609.riemann-xi-pairing-hankel-stieltjes
pp. 1–9, 12–14; Jorgensen–Tian 1712.07264 pp. 1–13 (Thm 2.1, Cor. 2.2, Lemma 2.6, Remark 2.7); Norvidas 2009.02802 pp. 1–3; Pevnyi–Sitnik
1609.01218 pp. 2–3, 8 (Krein 1943 reference). bb's REVIEW_NIP1_N1.md 9f5f0bce (CITED-RECORD). Abstract only: 2606.06604, 2609.00299, 2607.16795, 2203.05030, 2606.22562, 1608.07887, 2405.06349.
CITED-RECORD: dq1/M1/memo.md §14, §15, §23, §26, §27, §29, §30; CORE.md :38–44, :63–73; synthesis/SYNTHESIS.md §5; KT_INDEX.md rows
KT1, KT4, KT5, KT8, KT9, KT39, KT73–KT76; har1/PLAN.md; hodge1/A/literature_map.md :160–230, :360–380; search2/M1/mult_positivity.md §1;
search2/M2/approximants.md §6; next/semi/semilocal.md :140–150; obstruction/paper_v1.1.tex :269, :273, :381; obstruction/CLAIMS.md O6,
O11, O14, O17; ehc1/release5/clone1/telperion/README.md :258.
FROM MEMORY: de Branges Theorem 22 (number only); Reed–Simon Thm X.3 (number only); JPT16 LNM 2160 (not read); Lagarias 2006;
Hedenmalm–Lindqvist–Seip (not used).
