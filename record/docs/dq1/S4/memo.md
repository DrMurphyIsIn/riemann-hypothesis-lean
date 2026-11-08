# DQ-1 dive 2 / S4: trace-formula quasicrystals on the modular surface (memo, 2026-10-31)

Agent S4. Same-session AI work, not reviewed by bb. conjecture1_proved = False. Nothing in this memo is progress on RH.

**Verdict (rev 1, kept; rev 2 status below).** As first stated, the direction is closed at the Euler edge, and the reason can be stated exactly. On every congruence
surface the unitary axis Re s = 1/2 of the Laplacian corresponds to the line Re w = 1 of the L-functions in the scattering
matrix. For SL₂(ℤ), with w = 2s, φ(s) = ξ(2s−1)/ξ(2s) · s/(s−1). So every positivity that comes from the spectral theory sees
ζ only through the condition "no zero with Re w ≥ 1", plus at most a de la Vallée-Poussin-width margin. That covers
self-adjointness, Lax–Phillips contractivity, positive time delay, Maass–Selberg norms, and the sign in Fermi's golden rule. The
condition "no zero with Re w ≥ 1" is the Euler-product half-plane of F5. Davenport–Heilbronn fails it (Saias–Weingartner,
CITED-READ). A ξ with an off-line zero inserted by hand satisfies it (COMPUTED).

The one construction that puts ζ's critical line on a unitary axis is the Colin de Verdière / Hejhal / Bombieri–Garrett
"designed pseudo-Laplacian" at a Heegner point. Self-adjointness there certifies only the zeros that are eigenvalues; nothing
forces any zero into the spectrum. Bombieri–Garrett prove that at most 94% of zeros can be eigenvalues under pair correlation,
and the same construction applies verbatim at the point i√5, where it produces EP5, which has off-line zeros.

The brief's literal question was whether a positivity of the modular pair constrains the resonances. The strongest such
positivity is Maass–Selberg Gram positivity at minimal cusp height T = 1. Its cheapest falsifier fired: RH-false perturbed φ's
satisfy it on every point set tested (§3, C1).
- **CORRECTION (rev 2).** The first version said an RH-true fake *violates* it. That was an artifact: g1 was fixed to 32
  digits, so the fake's factor left a ~1e-32 zero/pole dipole. With g1 = zetazero(1) at working precision, every model
  (ζ, two RH-false fakes, two RH-true fakes) is PSD for T ≥ 1 on all 90 cases, and every model including ζ fails at T = 0.9.
  This is in `s4_ms_recheck.out`; see §3 C1.

**Rev 2 (constructive amendments 1 and 2).** The obstructions above stay as stated, but the direction is OPEN. Each obstruction
now has a repair that was attempted at least two levels deep, with Telperion certificates for the calibration facts (§6).
- Lemma E's edge can be escaped only through **periods**: CM-point and geodesic evaluations of E(z, s) put ζ_k's critical line
  on the unitary axis.
- The most promising repair is the scattering matrix φ_θ of the Heegner pseudo-Laplacian (§6.6). It is the only object found
  where a self-adjointness inequality involves ζ_k inside the strip 1/2 < Re s < 1.

**Labels.**
- CITED-READ: read at source this session; arXiv id plus page, section or equation.
- CITED-SECOND: a statement read in another paper, which is named.
- FROM MEMORY: never load-bearing.
- PROVED: elementary; the argument is given here, same session, unaudited.
- COMPUTED: mpmath, scripts in this directory; float, not certified.

---

## 1. Literature map

| # | Source | What it gives S4 | How read |
|---|---|---|---|
| L1 | Müller, *Weyl's law in the theory of automorphic forms*, 0710.2319 | Selberg's Weyl law N_Γ(λ) + M_Γ(λ) ~ (Area/4π)λ², where M_Γ is the winding of φ(½+ir) (p.3, (1.4)). Trace formula with the term (1/4π)∫h(r) φ′/φ(½+ir) dr (p.16, (4.1)). Huxley's φ for Γ(N): A^{1−2s}(Γ(1−s)/Γ(s))^k ∏_χ L(2−2s, χ̄)/L(2s, χ) (p.17, (4.4)). SL₂(ℤ): φ = √π Γ(s−½)ζ(2s−1)/(Γ(s)ζ(2s)) (p.17, (4.5)). φ′/φ(½+ir) = O(log r) for congruence groups, so M_Γ ≪ λ log λ and cusp forms are abundant (p.17, (4.6)–(4.8)). Colin de Verdière: generic conformal perturbations dissolve all cusp forms into poles of φ in Re s < ½. Phillips–Sarnak and Sarnak's conjecture that generic Γ is not essentially cuspidal (pp.19–20) | CITED-READ |
| L2 | Friedman–Jorgenson–Smajlović, *The determinant of the Lax–Phillips scattering operator*, 1603.07613 | φ is regular in Re s > ½ apart from finitely many poles in (½, 1] (§2.5, p.6). Divisor of Z_Γ: item 4, "zeros at each s = ρ, where ρ is a pole of φ with Re ρ < ½" (§2.6, p.7). Lax–Phillips: B has pure point spectrum and Spec(½I + B) = N(Z₊), which includes the resonances (§3, p.9, (3.1), p.10). Surfaces without elliptic points | CITED-READ |
| L3 | Connes, *Trace formula in NCG and the zeros of ζ*, math/9811068 | Critical zeros appear as an absorption spectrum; "the non critical ones will appear as resonances and enter in the trace formula through their harmonic potential" (pp.2, 37). For number fields, the validity of the global trace formula is asserted to be equivalent to RH for all L-functions with
Grössencharakter (intro p.3, and "the analogue of … Theorem 5" on p.47), the equivalence resting on **Weil's positivity
criterion**. Thm 5 itself (p.42) is stated for global fields of **positive characteristic** *(bb fix 4, REVIEW_S4 §6)* | CITED-READ (pp.1–9, 25–28, 37–50) |
| L4 | Humphries, *Effective lower bounds for L(1, χ) via Eisenstein series*, 1602.07256 | Fourier coefficients of E are ∝ σ_{1−2s}(m)/L(2s) (Prop 2.6, p.5). The Maass–Selberg relation for the truncated Λ^T E, T ≥ 1 (Prop 3.5, p.10). Sarnak's method: MS gives an upper bound, Parseval over the 1/ζ(2s) Fourier coefficients gives a lower bound, so \|ζ(1+it)\| ≫ (log t)^{−3}. "The chief novelty … is the inhomogeneous nature of the Fourier expansion." Gelbart–Lapid: C\|t\|^{−n} for general Langlands–Shahidi L; Goldfeld–Li (p.2) | CITED-READ |
| L5 | Petridis–Risager, *Dissolving cusp forms: higher order Fermi's golden rules*, 1003.2820 | Phillips–Sarnak: Re s_j^{(2)}(0) = −(1/4r_j²)\|⟨Δ^{(1)}u_j, E(·, ½+ir_j)⟩\|² (p.2, (1.3)). Higher orders: Re ŝ^{(2n)} = −½ C(2n,n) ‖res D^{(n)}‖² (Thm 3.1, p.8). "A singular point cannot move to the right half-plane" (p.16). Avelin's numerics on the Teichmüller space of Γ₀(5) (p.2) | CITED-READ |
| L6 | Bombieri–Garrett, *Designed pseudo-Laplacians*, 2002.07929 | For k imaginary quadratic, a self-adjoint S̃_θ whose discrete spectrum λ_s > ¼, if any, sits at zeros of ζ_k on the critical line; "no assertion of existence of any eigenvalues"; at most 94% of zeros of ζ can occur under pair correlation (pp.2–3; Cor 69, p.72). Lax–Phillips cut-off Laplacian: a^s + c_s a^{1−s} = 0 only for s ∈ ½ + iℝ or [0, 1] (p.3). θE_s = (√d_k/2)^s ζ_k(s)/ζ(2s) (p.6). "No general assurance of existence of any discrete spectrum" (Rem 13, p.26). The construction applies to any real-linear combination of Eisenstein–Dirac δ's (§5.8, p.45). "Appealing but incorrect" argument: the naive symmetry u_{θ,1−w} = u_{θ,w} would give 100% of zeros of ζ_k on the line, but the functional equation of u has an extra term (§6.7, p.62) | CITED-READ |
| L7 | Manivel, 2610.22291 | History of Haas, Hejhal and Colin de Verdière: the "spurious" Haas eigenvalues at zeros of ζ(s)L(s, χ₋₃) came from (Δ − λ)u = δ at e^{2πi/3}; Sands's Hamiltonian (pp.1–2) | CITED-READ (secondary) |
| L8 | Soundararajan–Young, *The prime geodesic theorem*, 1011.5486 | Lengths of closed geodesics are 2 log ε_d with multiplicity h(d) (Sarnak's bijection, §2, p.3). Ψ_Γ(x) = 2Σ_{n≤X} √(n²−4) L(1, n²−4) (Prop 2.2, p.6). GRH for Zagier's L(s, δ) ⇔ GRH for L(s, χ_D) (Lemma 2.1, p.5). Explicit formula Ψ_Γ(x) = x + Σ_{\|t_j\|≤T} x^{s_j}/s_j + O(x log²x / T) for T ≤ √x/(log x)² (eq. (18), p.9). The trace formula alone gives only E(x) ≪ x^{3/4+ε} (p.1) | CITED-READ |
| L9 | Sarnak–Ubis, *The horocycle flow at prime times*, 1110.0777 | Closed horocycles on SL₂(ℤ)\G: "the rate is O_ε(y^{1/4+ε}) if and only if RH is true" (p.16, citing Sarnak, CPAM 1981) | CITED-READ (the statement; Sarnak 1981 itself not read) |
| L10 | Saias–Weingartner, *Zeros of Dirichlet series with periodic coefficients*, 0807.0783 | A periodic-coefficient Dirichlet series not of the form P·L_χ has ≍ T zeros in 1/2 < σ₁ < σ₂ < 1 + η, in particular in σ > 1 (Thms 2 and 4, pp.2–3). DH is such a series | CITED-READ |
| L11 | Datta–Jana, 2407.11961 | Adelic constant term ζ(2s)/ζ(1+2s), with \|ζ(1−2s)/ζ(1+2s)\| = 1 on the unitary axis Re s = 0 (Lemma 4.2, p.10): the same edge in the adelic normalisation | CITED-READ |
| — | Lax–Phillips 1976 book; Pavlov–Faddeev 1972; Uetake; Selberg's Göttingen notes; Phillips–Sarnak 1985/1992; Sarnak 1981/1982/2004; Zagier 1979/1981; Gelbart–Lapid 2006; Iwaniec–Sarnak 2000 | Not on arXiv or not found. Used only through L1–L9, or FROM MEMORY and never load-bearing | — |

The alphaXiv searches found no Uetake paper. I make no claim about Uetake's content.

---

## 2. The structural lemma behind every candidate

**Lemma E (the unitary axis is the Euler edge). PROVED from L1 (4.5).**

Let S(s) := φ(s)(s−1)/s = ξ(2−2s)/ξ(2s), with w = 2s and ξ(w) = ½w(w−1)π^{−w/2}Γ(w/2)ζ(w).

- **(i) Contractivity.** If Ξ is entire of order 1, real on ℝ, and satisfies Ξ(w) = Ξ(1−w), then
  \|Ξ(2−w)/Ξ(w)\| < 1 on Re w > 1 holds **if** Ξ has no zero with Re w > 1. The converse needs the non-degeneracy hypothesis
  below. *(bb fix 1, REVIEW_S4 03103ace §1.)*
  - *Proof.* Write \|Ξ(w)\| = \|Ξ(0)\| ∏_ρ \|1 − w/ρ\|, pairing ρ with ρ̄. The exponential factor drops out because
    B = −Σ Re(1/ρ) and Σ Im(1/ρ) = 0.
  - Then \|Ξ(2−w̄)\| / \|Ξ(w)\| = ∏_ρ \|ρ − w*\| / \|ρ − w\|, where w* = 2 − w̄ is the mirror image of w across Re w = 1.
  - Each factor is < 1 when Re ρ < 1 < Re w, and the product converges because Σ 1/\|ρ\|² < ∞.
  - Converse, **under non-degeneracy:** a zero ρ₀ with Re ρ₀ > 1 is a pole of S at s = ρ₀/2, with Re s > ½, **provided Ξ(2 − ρ₀)
    does not vanish to at least the same order**. By the functional equation that means: provided ρ₀ − 1 is not also a zero of
    order ≥ ord_{ρ₀}Ξ. Sufficient: take ρ₀ to be a zero of maximal real part, which is not matched at ρ₀ − 1. Without this the
    "only if" can fail. □
  - Only the "if" direction is used for ζ, for the calibration and for the KT candidate below.
  - For ζ this is unconditional. It is Lax–Phillips contractivity of the scattering matrix in the physical half-plane, and it is
    exactly the statement that resonances lie in Re s < ½.
- **(ii) Positive time delay.** On the axis, −S′/S(½+ir) = 4 Re Ξ′/Ξ(1+2ir) = 4 Σ_ρ (1−β)/((1−β)² + (2r−γ)²).
  - Every term is positive whenever β < 1.
  - The Eisenstein term of the trace formula (L1 (4.1)) therefore contains ζ only as a Poisson smoothing of the zero measure at
    distance 1 − β ≥ ½. Its positivity holds for any zero configuration in the open strip.
- **(iii) Congruence groups.** Huxley's formula (L1 (4.4)) and Humphries' Prop 2.7 have the same shape, L(2−2s, χ̄)/L(2s, χ). So
  (i) and (ii) hold verbatim for every Γ(N), with the edge Re 2s = 1 for each L(·, χ).
- **Calibration.**
  - DH fails (i) for the right reason: L10 gives ≍T zeros in σ > 1, so S_DH has poles in Re s > ½. That is the Euler-product
    half-plane (F5), not the critical line.
  - The fake ξ_F = ξ · Q replaces the pair ½ ± iγ₁ by {0.8 ± iγ₁, 0.2 ± iγ₁}. It passes (i) and (ii) (COMPUTED, §3 C1).
  - The generic surface is the brief's calibration fake. It passes (i) and (ii) by self-adjointness (L2 §2.5; L5 p.16), with
    poles anywhere in Re s < ½ and N + M ~ (Area/4π)λ² (L1 (1.4)).

**KT candidate (bb's test form, REVIEW_S4 §1.3; candidate, numbering is the user's call).**

> **KT (unitary axis = Euler edge; DQ-1 S4).** A mechanism whose positivity comes from the self-adjoint or Lax–Phillips spectral
> theory of Eisenstein series on a congruence surface must be run on two objects:
> 1. a Blaschke fake ξ·Q with on-line zeros moved off the line but none placed in Re w ≥ 1 (S4's b = 0.8 and b = 0.55, which pass
>    contractivity, time delay and Maass–Selberg PD);
> 2. DH, which fails at σ > 1 by Saias–Weingartner.
>
> If it passes (1), it sees only Re w ≥ 1: F5's Euler half-plane. The Blaschke fake is not FJS-realisable, so this is a
> necessary-condition test for arguments using only the listed positivities.
>
> **Escape:** place the critical line on a unitary axis (CM-period evaluation; the Bombieri–Garrett pseudo-Laplacian). Then supply
> completeness or a lower-bound positivity. In BG's family completeness is tautologically RH (§11.2). The construction must also
> fail on the single-CM-point value E(i√5, s) = EP5 at ψ-isotypy.

Scope (bb §1.3): contractivity and time delay are proved; Maass–Selberg Gram is tested on finite point sets only; Fermi's rule is
self-adjointness. The test form above supersedes the broader §4 wording.

**Lemma S (Sarnak's method is confined to the edge). PROVED from L4 Prop 2.6 and Prop 3.5.**

- At s = σ + it, Sarnak's inequality reads A(s)/\|ξ(2s)\|² ≪ N_η · ‖Λ^T E(s)‖².
  - A(s) ≥ 0 is the Parseval sum over the divisor-function Fourier coefficients. It is free of ζ-zeros.
  - The right side is given by Maass–Selberg: (T^{2σ−1} − \|φ\|²T^{1−2σ})/(2σ−1) + (φ(s̄)T^{2it} − φ(s)T^{−2it})/(2it).
- Multiply by \|ξ(2s)\|². Then \|φ\|²\|ξ(2s)\|² = \|ξ(2−2s)\|² \|s/(s−1)\|², and the inequality becomes
  A(s) ≪ N_η [ T^{2σ−1}\|ξ(2s)\|²/(2σ−1) + T^{1−2σ}\|ξ(2−2s)\|² \|s/(s−1)\|²/(1−2σ) + O(\|ξ(2s)\| \|ξ(2−2s)\|/\|t\|) ].
- For σ > ½ this gives a lower bound for \|ξ(2s)\|, so a lower bound on Re w > 1. Sarnak's \|ζ(1+it)\| ≫ (log t)^{−3} is the limit
  σ → ½.
- For σ < ½ the first term is negative. The second term involves ξ at Re(2−2s) > 1, where it is large and zero-free, and it
  dominates. The inequality stays true with ξ(2s) = 0, so it says nothing about zeros with Re w < 1. □
- So the spectral side gives a quantitative version of (i), never more.

---

## 3. Candidates

### C1 (the brief's question): Maass–Selberg Gram positivity of the modular pair as a constraint on resonances

**Exact statement tested.**
- For SL₂(ℤ) and T ≥ 1, the kernel
  K_T(s, r) = (T^{s+r̄−1} − φ(s)φ̄(r)T^{1−s−r̄})/(s+r̄−1) + (φ̄(r)T^{s−r̄} − φ(s)T^{r̄−s})/(s−r̄)
  is the Gram kernel ⟨Λ^T E(s), Λ^T E(r)⟩ (L4 Prop 3.5 with q = 1). It is therefore positive semidefinite on every finite set of
  non-poles, including points in Re s < ½ near the resonances.
- This is a two-variable reproducing-kernel positivity, strictly stronger than (i). It is the natural "de Branges-type" object
  for the modular pair.
- **Candidate claim:** PSD-ness of K_T at small T, for all point sets, forces the poles of φ (that is, ρ/2) onto Re s = ¼.

**COMPUTED** (`s4_ms_psd.py`, `s4_ms_psd_hp.py`, `s4_ms_controls.py`, `s4_ms_nearpole.py`, outputs `*.out`; dps 30 → 60 → 90/110,
signs stable across precisions).
- **Contractivity (i).** Grid σ ∈ {.505, .55, .7, 1, 1.5}, t ∈ [0, 40]: max \|S\| = 0.99954 for ζ and 0.99944 for the off-line
  fake ξ_F (b = 0.8).
- **Time delay (ii).** min over r ∈ (0, 40] of 4 Re ξ′/ξ(1+2ir) is 0.0924 for ζ and 0.1124 for the fake. Both are positive.
- **Gram positivity (smallest normalised eigenvalue).**
  - Random points in Re s ∈ [0.05, 1.5], Im s ∈ [0.3, 20], three seeds, T ∈ {1, 1.1, 1.5}: positive for ζ, for the off-line
    fakes b = 0.8 and b = 0.55, and for the on-line fakes γ₁ → γ₁ + 0.5 and γ₁ + 0.05 (RH true).
  - ~~First set near the fake's pole: off-line fake −8.9·10⁻³⁴; near-pole clusters: on-line fake −5.4·10⁻³⁸.~~ **Withdrawn
    (rev 2).** Both were artifacts of g1 being fixed to 32 digits: the fake's factor Q left an uncancelled zero/pole dipole of
    size ~1e-32 at s = 1/4 + ig1/2, which is far above eigenvalues of size 1e-38.
  - Found by `s4_ms_arb_witness.py`. There, with a 50-digit g1, the Arb-rigorous quadratic forms came out positive
    (3.5·10⁻⁴² and 7.9·10⁻³⁵), not negative.
  - **Corrected run** `s4_ms_recheck.py`: g1 = zetazero(1) at the working precision, dps 60 and 100, signs stable.
    - Six point families (two random, four clustered at each model's poles), T ∈ {1, 1.2, 2}, five models: **every model is
      PSD in all 90 cases.** The minima are 1.7·10⁻⁴² (ζ), 1.9·10⁻³⁷ (off .80), 1.7·10⁻³⁷ (off .55), 1.6·10⁻⁴² (on +.5) and
      1.7·10⁻⁴² (on +.05).
    - At T = 0.9 **every model, ζ included**, has a non-positive diagonal (30 of 30). This is the T ≥ 1 validity bound of the
      MS formula, and it does not depend on where the zeros are.
- **Reading (rev 2).** For T ≥ 1, Gram positivity holds for every contractive, functional-equation-symmetric φ tested, RH-true
  or RH-false. It is RH-blind, and the falsifier "an RH-false φ passes" fires cleanly. Conjecture (not proved): it holds for
  every φ = Ξ(2s−1)/Ξ(2s)·s/(s−1) with Ξ zero-free on Re w ≥ 1, presumably through the abstract Lax–Phillips model.

**FILTER.**
- F1: passes (not a log-n torus object).
- F2: n/a.
- F3: inputs are defined without RH, and DH breaks only at σ > 1.
- F4: n/a.
- **F5: FAILS.** The failing line. Everything RH-relevant in C1 reduces to Lemma E(i), the Euler half-plane.
- **F6: FAILS.** The generic surface and the off-line fake pass; the RH-true fake fails.
- F7: no collapse, but no output.
- F8, F9: n/a.
- F10: escapes (a), since it uses the cusp and additive Fourier structure. It touches (b) only through Re w > 1. It does not
  escape (c).
- F11: no second scale.
- F12: SEARCH-2 M2 §4 stated "self-adjointness constrains resonances only to Re s < ½ (LP/FP CITED, UNVERIFIED)". New here: the
  exact equivalence with HB at shift ½ (Lemma E), the DH failure at σ > 1 from L10 at source, and the MS-Gram computation.

**Status (rev 2): closed as stated, because the falsifier fired.** Repairs R3.1 and R5.1 are in §6.

### C2: Sarnak / Gelbart–Lapid spectral zero-free region pushed into the strip

- **Statement.** Use MS together with arithmetic Parseval lower bounds (more Fourier coefficients, T depending on t, sieve on
  primes as in Sarnak and Humphries, L4 §4) to obtain zero-free regions of ζ inside Re w < 1 from the modular surface.
- **Result.** Lemma S. The inequality is vacuous for σ < ½. What it gives is the edge bound (log t)^{−3} (Sarnak, via L4 p.2) and,
  through Landau-type continuation, at most a classical-width region.
- **FILTER.**
  - **F5 FAILS** (the failing line: edge only).
  - F6: passes for the right reason. The generic surface has no multiplicative Fourier coefficients, so A(s) has no arithmetic
    lower bound and the method gives nothing. DH has no Eisenstein series at all.
  - F7: passes.
  - F10: escapes (a) and (b), since it uses Hecke multiplicativity and primes. Not (c).
- **Status (rev 2):** edge-confined as stated (Lemma S). Repair R1.1, Pick positivity at depth, is in §6.

### C3 (top by structure): designed pseudo-Laplacians at Heegner points

- **Statement (L6, CITED-READ).** Let θ be the Eisenstein–Heegner distribution of k = ℚ(√−d), so that θE_s = (√d/2)^s ζ_k(s)/ζ(2s).
  Then S̃_θ is self-adjoint, and its discrete spectrum λ > ¼ lies among s(1−s) for zeros of ζ_k on Re s = ½.
- **Why it is top.** This is the only S4 object in which ζ's critical line is a unitary axis. Point evaluation at a CM point
  turns ζ_k(s)/ζ(2s) into the Eisenstein transform on Re s = ½. So it is the one place where Lemma E's edge obstruction does not
  apply.
- **Why it is dead.**
  - (α) Self-adjointness certifies only the zeros that are eigenvalues. "No general assurance of existence of any discrete
    spectrum" (Rem 13). At most 94% of zeros can be eigenvalues under RH and pair correlation (Cor 69). The naive route to 100%
    breaks on an extra term in the functional equation of u_{θ,w} (§6.7).
  - (β) **Built-in fake.** §5.8 covers any real-linear combination of Eisenstein–Dirac δ's. Take θ = δ at z₀ = i√5. Then θE_s is
    ½·5^{s/2}·EP5(s)/ζ(2s) (SEARCH-2 M2 §4(iii), PROVED by inspection there). EP5 has off-line zeros (G programme / WALL-9 zoo).
    So the self-adjoint machinery is identical for an RH-false object; only the Hecke orbit sum separates the two, and that is
    the Euler product again.
- **FILTER.**
  - F1: passes.
  - F3: passes; inputs are defined without RH.
  - **F6 FAILS at EP5.** The failing line.
  - **F7.** Upgrading "eigenvalues are on-line zeros" to "zeros are eigenvalues" is RH-strength. BG's own spacing corollaries
    (Cor 76–77) are about on-line zeros only.
  - F10: escapes (a) (CM point, additive lattice) and (b) (ζ_k). Geometrically it sidesteps (c), since the critical line is the
    unitary axis, but it does not escape (c) logically: the completeness of the spectrum would be RH.
  - F12: M2 §4 had the EP5 kill test. New here: BG's theorem read at source, the 94% bound, and the §6.7 flaw.
- **Status (rev 2): OPEN through repairs R2.1–R2.3 (§6).** As stated, no route from the literature makes the spectrum complete, and EP5 shows that self-adjointness alone
  cannot.

### C4 (F11 "second scale"): class numbers and regulators through the length spectrum

- **Statement (L8, CITED-READ).**
  - Lengths are 2 log ε_d, with multiplicity h(d).
  - Ψ_Γ(x) = 2Σ_{n≤X} √(n²−4) L(1, n²−4).
  - Ψ_Γ(x) = x + Σ_{\|t_j\|≤T} x^{s_j}/s_j + O(x log²x / T).
- **Where ζ enters.** ζ's zeros enter Z_Γ at s = ρ/2 (L2 item 4) and contribute terms of size x^{β/2} ≤ x^{½}. That is below the
  explicit-formula error x log²x / T ≥ √x log⁴x for every admissible T. So **the length spectrum carries ζ's zeros only below its
  own spectral floor** (PROVED from (18)).
- **The second scale.** The scale the length spectrum does carry is the discriminant family δ = n² − 4, through Zagier's
  L(s, δ). Its RH is GRH for the quadratic family L(s, χ_D) (Lemma 2.1), not RH for ζ.
- **FILTER.**
  - F1: passes (frequencies log ε_d², not log n).
  - F11: names a second scale, the conductor d with regulator log ε_d, but it is the second scale of the family {χ_d}, not of ζ.
    The failing line.
  - F7: any ζ-statement needs the cuspidal spectrum to infinite precision, that is, cancelling Σ x^{½+it_j} exactly.
  - F6, generic surface: lengths have no class-number structure. Its resonances sit in Z_Γ the same way and are just as hidden.
  - F10: escapes (a) and (b). Not (c) for ζ.
- **Status (rev 2):** closed for ζ as stated. Repair R4.1 is in §6.
- Non-RH side remark (FROM MEMORY, not load-bearing): the family-level use of this structure is Iwaniec–Sarnak territory
  (Siegel zeros via central values). It is known and is not pursued here.

### C5: Phillips–Sarnak deformation and the sign of Fermi's golden rule

- **Statement (L5).** Along any Teichmüller or character deformation, Re s_j^{(2n)}(0) = −½ C(2n,n) ‖res D^{(n)}‖² ≤ 0. "A
  singular point cannot move to the right half-plane" (p.16).
- **Assessment.** This is the only sign in resonance dynamics, and it is self-adjointness again: Lemma E(i), resonances confined
  to Re s < ½. The ζ-resonances ρ/2 lie in Re s < ½ whatever β is, so the sign constrains nothing.
- **Calibration.** The generic surface is exactly where the rule operates (cusp forms dissolve; L1 pp.19–20). Avelin's Γ₀(5)
  numerics (L5 p.2) show resonance curves with high-order contact to the axis but no line structure.
- **FILTER.** F5 and F6 fail. F10: (a) only.
- **Status (rev 2):** closed as stated. Repair R5.1 (the arithmetic reflection) is in §6.

---

## 4. Top candidate and its cheapest falsifier

- **By structure: C3**, the Heegner-point pseudo-Laplacian. It is the only object in which ζ_k's critical line is a unitary axis.
  - Cheapest falsifier: the same construction at z₀ = i√5, which yields EP5 with its off-line zeros, plus BG's Cor 69.
  - It fired at source. No computation is needed: L6 §5.8 together with SEARCH-2 M2 §4(iii).
- **For the brief's literal question: C1**, Maass–Selberg Gram positivity. Its cheapest falsifier was a perturbed φ, run
  RH-true and RH-false, near and away from the poles. It also fired:
  - Rev 2, corrected: the RH-false fakes pass PSD in every case, and so do the RH-true fakes and ζ.
  - The earlier negative signs were a 32-digit-g1 artifact and are withdrawn (§3 C1).
  - The conclusion "RH-blind" stands, now on the cleaner ground that both RH classes always pass.
- **Proposed KT (for the lead to number).** *Unitary-axis / Euler-edge lemma.*
  - **Statement.** Any positivity taken from the spectral theory of Eisenstein series on a congruence quotient constrains the
    zeros of the constant-term L-functions only to Re w < 1, plus at most a classical-width margin (Lemma E, Lemma S). This
    covers self-adjointness, Lax–Phillips contractivity, time-delay positivity, Maass–Selberg norms and the Fermi golden-rule
    sign. It is F5's half-plane seen from the spectral side.
  - **Escape clause.** The object must place the critical line on a unitary axis, for example by CM-point evaluation, and then
    prove the spectrum complete. Completeness is RH-strength, and the construction must fail for E(i√5, s).

## 5. What is NOT new

- Resonances and RH: ζ's zeros are scattering poles of SL₂(ℤ), and RH is a statement about the Lax–Phillips generator B
  (Lax–Phillips, Pavlov–Faddeev; FROM MEMORY; the FJS spectral identification L2 is CITED-READ).
- Self-adjointness confines resonances only to Re s < ½ (SEARCH-2 M2 §4). The EP5-as-Eisenstein-value kill test (M2 §4(iii)).
- Connes's absorption spectrum. Off-line zeros as resonances; trace formula ⇔ RH through Weil positivity (L3). This is R4's
  coverage and is (c).
- Horocycle equidistribution: rate y^{1/4+ε} ⇔ RH (Sarnak 1981 via L9). It escapes (a) and (b) but is Mellin-equivalent to RH, so
  F7.
- Sarnak's spectral proof of ζ(1+it) ≠ 0 and its generalisations (L4). Bombieri–Garrett's 94% (L6). The x^{3/4} trace-formula
  barrier and the class-number structure of the prime geodesic theorem (L8). Phillips–Sarnak and Fermi's rule (L5). The Weyl-law
  dichotomy between arithmetic and generic surfaces (L1).
- The cocompact genus-2 Z_Γ one-pair object and the FJS cusp divisor (WALL-9 F).
- New in this memo, all unreviewed:
  - Lemma E stated as an exact HB-at-shift-½ equivalence, with DH failing at σ > 1 (L10, at source).
  - Lemma S, the edge-confinement form of Sarnak's inequality.
  - The MS-Gram computation showing RH-blindness (rev 2: every model passes for T ≥ 1 and every model fails at T = 0.9; the earlier sign artifact is withdrawn).
  - The observation that ζ's zeros in Z_Γ sit below the explicit-formula floor of L8 (18).
  - The proposed KT.

## Files

- `the internal tree/dq1/S4/memo.md` (this file)
- Scripts and outputs (md5):

| File | md5 |
|---|---|
| s4_ms_psd.py | c81524880e7518d17fd0b4af606e9a8e |
| s4_ms_psd.out | eb84286863e5995e15cccb12b258b56c |
| s4_ms_psd_hp.py | e200026f44daf059219c6137a266855a |
| s4_ms_psd_core.py | 2ffe7bfb200792d27101daaf2ff16f9e |
| s4_ms_psd_hp.out | 9fcb2fff35a80310f06cd9807eb75800 |
| s4_ms_controls.py | f262ffb1d0e9a48f23d2369b02b656be |
| s4_ms_controls.out | ea58f019ecf7289f6a6759ca2a46053e |
| s4_ms_nearpole.py | b03ffdf72aa17db7ce28d4fe317db1f7 |
| s4_ms_nearpole.out | 8033ac56cdaa0e6075d174d1e1271162 |

- Total compute for rev 1: about 45 s on one core. The rev 2 files are in §8.

---

# Rev 2: repairs and attempts (amendments 1 and 2, 2026-10-31)

The rules are unchanged: same labels, nothing FROM MEMORY is load-bearing, conjecture1_proved = False, nothing here is progress on
RH. For each obstruction there is a repair, an attempt and a recorded outcome, and where the attempt hit a new obstruction, a
second attempt. **TELPERION** marks results produced in `[Telperion checkout]` (main 49f930b), using only the
pure-Python verbs `prove` and Arb `arb_winding`. Nothing in rev 2 ran lean or lake.

## 6.0 Telperion-certified calibration facts

These are Arb segment-enclosure winding numbers (`s4_winding.py` → `s4_winding.out`). The resonances in the strip are the zeros
of g(s) = L(2s), the L-function of each model evaluated at 2s; the Γ-factors do not vanish there. Each box is a rational
rectangle and each count is an integer certified by the winding routine.

| Model | Box (s-plane) | Certified count | Meaning |
|---|---|---|---|
| ζ (SL₂(ℤ)) | 0.26 < Re < 0.49, 5 < Im < 40 | **0** | no off-line resonance up to height 80 in w (RH region) |
| ζ | 0.2 < Re < 0.3, 5 < Im < 40 | **21** | the 21 zeros 10 < γ < 80, all inside the Re s = 1/4 strip |
| ζ | 0.51 < Re < 0.99, 1 < Im < 40 | **0** | Lax–Phillips physical half-plane is pole-free (Lemma E(i)) |
| fake ξ·Q (b = 0.8) | 0.3 < Re < 0.49, 5 < Im < 10 | **1** | the inserted off-line resonance 0.4 + iγ₁/2 |
| fake ξ·Q | 0.51 < Re < 0.99, 1 < Im < 40 | **0** | the fake satisfies Lemma E(i): contractivity is RH-blind |
| DH | 0.3 < Re < 0.49, 42.6 < Im < 43.1 | **1** | DH's off-line zero w = 0.8085 + 85.70i as an off-line "resonance" |
| DH | 0.51 < Re < 0.99, 1 < Im < 60 | **0** | no DH zero with 1.02 < Re w < 1.98 below height 120 (Saias–Weingartner's σ > 1 zeros are higher) |

Also from `prove`:
- `S4LemmaEFactor` gives 0 ≤ 4ac. This is the per-factor inequality in Lemma E(i), with a = Re w − 1 and c = 1 − β.
- `S4PartnerCS` gives 0 ≤ 1 − 4b(1−b), via an SDP-SOS certificate, tight exactly at b = 1/2 (used in R5.1).
- Both are emitted Lean text, not built. They go to the lead (§7).

## 6.1 Obstruction O1, the Euler edge (Lemma E; fails F5 and (c))

**R1.1, deepening the positivity (Pick positivity at depth h).**
- **Statement.** Let F = Λ′/Λ. For an analytic F on Re z > c, Re F > 0 holds if and only if every Pick matrix
  P_jk = (F(z_j) + F̄(z_k))/(z_j + z̄_k − 2c) is PSD.
  - Spectral theory supplies c = 1, that is, depth 0 below the edge (Lemma E).
  - RH is c = 1/2, which is Lagarias's Re ξ′/ξ > 0 on Re s > 1/2 (FROM MEMORY; the equivalence itself is PROVED by the
    Hadamard sum, as in Lemma E).
- **Attempt** (`s4_pick_depth.py`, 12 points at heights 84.5–87):

  | Depth | ζ | DH |
  |---|---|---|
  | 0 | PSD | PSD |
  | 0.15 | PSD | PSD |
  | 0.25 | PSD | **fails** (diagonal −1789.5) |
  | 0.45 | PSD | **fails** (diagonal −125.5) |

  DH is killed exactly once the depth passes 1 − 0.8085 = 0.19.
- **Outcome.** The repair calibrates correctly, but Pick positivity at depth h is equivalent to a zero-free region
  Re w > 1 − h. **New obstruction O1′:** the depth must come from somewhere. The modular surface supplies depth 0, plus the
  1/log width of Lemma S.

**R1.2, moving the unitary axis (the attempt on O1′).**
- **Derivation.** For every congruence Γ (L1 (4.4), Huxley) and in the adelic normalisation (L11 Lemma 4.2), the constant-term
  ratio is L(2−2s)/L(2s). So the unitary axis Re s = 1/2 always maps to Re w = 1.
- The general Langlands–Shahidi statement, with constant terms L(s)/L(1+s), is FROM MEMORY and not load-bearing.
- **Periods do move the axis.** Evaluating E at a CM point gives θE_s = (√d/2)^s ζ_k(s)/ζ(2s) (L6 p.6, CITED-READ). The critical
  line of ζ_k then is the unitary axis Re s = 1/2.
- **Outcome.** The axis can be moved only through periods, which sends the problem to O2.

**R1.3, Ramanujan for resonant states (a second attempt on O1′).**
- **Derivation (PROVED).**
  - The resonances of SL₂(ℤ) come in reflected pairs ρ/2 and (1−ρ̄)/2. Both are zeros of ξ(2s), because ξ(w) = ξ(1−w) and ξ is
    real.
  - This is an **arithmetic reflection symmetry about Re s = 1/4**. Generic surfaces lack it; their resonance sets have only
    conjugation symmetry (L1 pp.19–20; L5 p.2, Avelin).
  - The resonant state E*(·, ρ/2) is a Hecke eigenfunction with λ(p) = p^{s−1/2} + p^{1/2−s}. Its exponent is θ = 1/2 − β/2,
    and the partner's is β/2.
  - Hence **RH ⇔ every resonant Hecke state of SL₂(ℤ) obeys the half-Ramanujan bound θ ≤ 1/4**.
- **Attempt** at the Rankin–Selberg / Landau argument. L(w, π_ρ × π̄_ρ) has non-negative coefficients \|λ(n)\|² (Rankin), but
  its rightmost pole sits at w = 2 − β exactly, so the abscissa is tautologically 2 − β.
- **New obstruction O1″:** the Hecke data of resonant states is explicit (divisor sums), so bounds toward Ramanujan for them are
  tautological. The non-trivial content of Kim–Sarnak (cuspidality and unitarity of Sym^n lifts, FROM MEMORY) is exactly what
  resonant states lack.
- **Repair at level 3 (not attempted):** realise the resonant states as limits of unitary cuspidal objects. No such limit exists:
  Hecke structure dies under deformation (L5 works only at arithmetic points).

## 6.2 Obstruction O2, completeness, and EP5 (C3; fails F6 and F7)

**R2.1, Hurwitz transfer from the BG determinant.**
- BG prove that G(w, a) = (a^w + c_w a^{1−w})·θu_{θ,w} − a^{1−w}(θE_w)²/(2w−1) has zeros **only** on Re w = 1/2 and [0, 1], by
  self-adjointness (L6 Cor 28 and 30, pp.42–45, CITED-READ).
- **Attempt:** can G(·, a) tend, in the Hurwitz sense, to θE (or to (θE)²)?
- **Derivation (PROVED from L6 Rem 14 and p.3).** Let ρ₀ be an off-line zero of θE with Re ρ₀ > 1/2. Then
  G(ρ₀, a) = (a^{ρ₀} + c a^{1−ρ₀})·θu_{θ,ρ₀}.
  - Both factors are non-zero: the first by the Lax–Phillips cut-off fact on p.3, the second because Rem 14 shows θu_{θ,w} has
    non-zero imaginary part off the line and off ℝ.
  - So **zeros of G never approach off-line zeros of θE** for any a. The transfer fails.
- **General form (new obstruction O2′, PROVED, finite-rank Krein formula).** For any self-adjoint restriction-extension built
  from functionals θ₁, …, θ_m:
  - eigenvectors are u = Σ c_i R(λ)θ_i;
  - the eigen-condition is det M(λ) = 0, with M_ij = θ_j R(λ) θ_i a Nevanlinna (Herglotz) matrix;
  - det M ≠ 0 for non-real λ.
  - So off-line zeros of any θE can never be eigenvalues. They must be forced in by completeness, and completeness is the
    missing piece (BG Cor 69: at most 94% under pair correlation).

**R2.2, the scattering matrix of the Heegner pseudo-Laplacian (the attempt on O2′; see §6.6).**
- **Derivation.** For Re s > 1/2 and s ∉ ℝ, set E_θ(s) := E(s) − (θE_s/θu_{θ,s})·u_{θ,s}.
  - Then θE_θ(s) = 0 and (−Δ − λ_s)E_θ(s) ∈ ℂθ. This is BG's eigen-characterisation (p.6), used formally because E_θ is not in
    L².
  - Above supp θ, the constant term of u_{θ,s} is B(s)y^{1−s}, with B(s) ∝ θE_s/(2s−1) (L6 p.7; the normalisation of η_a still
    has to be checked against BG §5).
  - Hence **φ_θ(s) = φ(s) − κ(θE_s)²/((2s−1)·θu_{θ,s})**, with κ fixed by BG §5.
  - S̃_θ is self-adjoint with one cusp, so φ_θ is unimodular on the axis and contractive-type in Re s > 1/2.
- **This escapes O1.** The inequality involves ζ_k(s) at 1/2 < Re s < 1, inside the strip, not at the edge.
- **New obstruction O2″ (PROVED from the formula).** Contractivity is an upper bound on \|θE_s\|², which zeros satisfy trivially.
  The resonances of S̃_θ are the zeros of Φ(s) := (2s−1)θu_{θ,s}φ(s) − κ(θE_s)², reflected. At an off-line zero ρ₀ of θE,
  Φ(ρ₀) = (2ρ₀−1)θu_{θ,ρ₀}φ(ρ₀) ≠ 0. So off-line zeros of ζ_k are **neither eigenvalues nor resonances** of S̃_θ: they are
  invisible again.

**R2.3, Pontryagin index (the attempt on O2″).**
- **Statement.** A Krein-space self-adjoint realisation in Π_κ has at most κ pairs of non-real eigenvalues. If the off-line zeros
  below height T could be made the non-real eigenvalues of a Π_{κ(T)} operator, then κ(T) would be the negative inertia of a
  finite Hermitian matrix, a certificate shape that Telperion's `psd` verb handles.
- **Outcome.** The natural Hermitian form here is Weil's explicit-formula form, whose negative index counts off-line zeros
  (FROM MEMORY). That is R4's (c), already covered.
- **Calibration.** EP5 has ≫T off-line zeros (prior-round zoo), so any finite-κ construction must use the Hecke orbit.

**R2.4, the Heegner family as a second scale (F11; the attempt on O2 through the d-family).**
- **Derivation (PROVED from L6 p.6, plus Hecke's real-quadratic analogue FROM MEMORY).** An off-line zero ρ₀ of ζ is a
  **common** zero of the whole family θ_dE_s = c_d^s ζ(s)L(s, χ_d)/ζ(2s), for every discriminant d. So E(·, ρ₀) is a
  moderate-growth Δ-eigenfunction all of whose Heegner traces vanish.
  - EP5's off-line zeros are zeros of one point value E(i√5, s), not of the family. **The fake fails the hypothesis, as it
    should.**
  - The generic surface has no CM cycles at all.
- **Repair statement (R2.4).** "A moderate-growth SL₂(ℤ) eigenfunction with every Heegner trace zero has s ∈ ½ + iℝ ∪ ℝ."
  This implies RH. With the classification of moderate-growth eigenfunctions (E(·, s) plus cusp forms), it is equivalent to RH.
- **Attempt.** Use Duke-type equidistribution of Heegner points against E(·, s). Tr_d E/h(d) ~ \|d\|^{(s−1)/2}ζ(s)L(s,χ_d)/L(1,χ_d),
  which tends to 0 for Re s < 1 whatever ζ(s) is. Equidistribution cannot see it.
- **New obstruction O2‴ (factorisation tautology, PROVED).** The whole d-family carries ζ(s) as a common **scalar** factor. Its
  generating function (the Cohen/Zagier half-integral-weight lift) is ζ(s)·(non-zero)/ζ(2s), so "all traces vanish" is literally
  "ζ(s) = 0". No family-level positivity can see the scalar separately.

## 6.3 Obstruction O3, Maass–Selberg rigidity (C1)

**R3.1, Hecke-equivariant Maass–Selberg.**
- **Statement.** Use ⟨P Λ^T E(s), Λ^T E(r)⟩ ≥ 0 for positive combinations P of Hecke operators.
- **Derivation.** The Hecke eigenvalues of E(·, s) are λ_s(n) = n^{s−1/2}σ_{1−2s}(n), with L(w, E_s) = ζ(w+s−½)ζ(w−s+½). At
  the centre w = ½ on the unitary axis, L(½, E_{½+it}) = \|ζ(½+it)\|² ≥ 0. So the critical line appears, but only **on** the axis.
  An off-line zero needs s off the axis, where the form is no longer Hermitian.
- **Outcome.** This is the same as O2″. Positivity lives on the unitary axis; off-line zeros live off it.

## 6.4 Obstruction O4, the length-spectrum floor (C4)

**R4.1, kill the cuspidal spectrum on the geometric side.**
- **Derivation.** Projecting the trace formula onto the continuous spectrum leaves exactly the Eisenstein term
  (1/4π)∫h·φ′/φ (L1 (4.1)), which by Lemma E(ii) is the Poisson smoothing of the zeros at distance 1 − β.
- **Level 2.** Poisson deconvolution by depth 1/2 is R1.1 (Lagarias positivity). The loop closes on O1′.

## 6.5 Obstruction O5, resonances not constrained by self-adjointness (the brief's central question)

What extra operator structure would constrain them, and what each version needs of SL₂(ℤ) versus a non-arithmetic surface:

| Structure | What it needs for SL₂(ℤ) | Generic surface | Attempt and outcome |
|---|---|---|---|
| Lax–Phillips + positivity (contraction semigroup Z(t)) | an a-priori decay rate e^{−t/4} on the ζ-resonant part | resonances anywhere in Re < ½, so no rate (L1, L5) | the decay rate is RH (L2 (3.1): Spec(½+B) contains ρ/2), so (c) |
| **Krein / J-self-adjoint B with the arithmetic reflection s ↦ ½ − s̄** (R5.1) | a J on the Lax–Phillips space with JBJ⁻¹ = −B* − ½ on the ζ-part, and J-definiteness on resonant states | **no reflection symmetry**: fails, correctly | see below |
| Pavlov–Faddeev-type contraction with a definite form | same as J-definiteness | — | reduces to R5.1 |
| Connes's adelic realisation | Weil positivity (L3 p.3 and p.47, with Weil's criterion; Thm 5 is the positive-characteristic case) | n/a | (c), R4's coverage |

**R5.1, attempt.** The natural Hermitian form on resonant states is the Maass–Selberg one.
- **Derivation (PROVED from L4 Prop 3.5).** Let R_ρ = Λ^T E*(·, ρ/2) with σ = β/2. Then
  ‖R_ρ‖² = \|A_ρ\|²T^{1−β}/(1−β) with A_ρ = ξ(ρ−1)(ρ/2)/(ρ/2 − 1).
  - The partner has ‖R′‖² = \|A′\|²T^{β}/β.
  - The cross term is ⟨R_ρ, R′⟩ = 2A_ρĀ′T^{1/2}.
- Cauchy–Schwarz then reads 4β(1−β) ≤ 1. TELPERION `S4PartnerCS` certifies this, and it is tight exactly at β = 1/2, where the
  partners coincide.
- **Outcome.** The Maass–Selberg form is definite and admits off-line partner pairs for every β: there is no contradiction. So
  **J must be a genuinely indefinite (Krein) structure built from the reflection, not the MS form.** Constructing J is the open
  step. It is Hilbert–Pólya in Krein form, and definiteness of J is RH-strength.

## 6.6 Most promising repair and its next concrete step

**Choice: R2.2, the scattering matrix φ_θ of the Heegner-point pseudo-Laplacian.**
- It is the only object found that (i) escapes the Euler edge O1, because a self-adjointness inequality involves ζ_k(s) at
  1/2 < Re s < 1, and (ii) uses the CM point. That is the place where the EP5 calibration bites: θ = δ at i√5 gives the
  RH-false analogue.
- Its known weakness is O2″: off-line zeros are invisible to its eigenvalues and to its resonances at first order.
- The untested point is second order. (θE)² has a **double** zero at ρ₀, and φ_θ − φ = O((s−ρ₀)²), so the argument-principle
  count of resonances of S̃_θ near ρ₀ carries the zero with multiplicity 2. Counting arguments, as with the Weyl-law winding M_θ,
  are the only S4 tool that sees multiplicities.

**Next concrete steps, in order.**
1. **Read** BG §5.1–5.6 (2002.07929, pp.36–46) at source, to fix κ and the η_a normalisation in φ_θ.
2. **Lemma to prove:** the Weyl-law identity for S̃_θ. N_θ(T) + M_θ(T) = N(T) + M(T) + O(1), a finite-rank change. Hence
   M_θ(T) − M(T) is the change in the winding of φ_θ, computable from the right side of Φ.
3. **Compute**, for k = ℚ(i), θE_s = ζ(s)L(s, χ₋₄)/ζ(2s) up to a constant:
   - Φ(s) on a box 0.1 < Re s < 0.9, 5 < Im s < 40 by mpmath (θu_{θ,s} as the BG Stieltjes integral);
   - its zero count by TELPERION `arb_winding` once an Arb evaluator for θu exists. The float version comes first.
4. **Test whether the winding of φ_θ on the axis differs between ζ_ℚ(i) and the EP5 analogue** (θ = δ_{i√5}). A difference that
   tracks off-line zeros would be a counting observable that sees them. No difference closes R2.2.

**Gate.** Nothing here is progress until bb reviews and a gate passes. The direction's status is **OPEN, through R2.2**.

## 7. Telperion statement layer (for the lead: leanlock build and Comparator; nothing built here)

```lean
import Mathlib

namespace DQ1.S4

/-- Lemma E(i), one factor: reflecting w across Re = 1 brings it closer to every ρ with Re ρ < 1. -/
theorem reflect_dist_lt (ρ w : ℂ) (hρ : ρ.re < 1) (hw : 1 < w.re) :
    ‖ρ - (2 - (starRingEnd ℂ) w)‖ < ‖ρ - w‖ := by sorry

/-- Lemma E(i), finite-product (polynomial) form: contractivity of the reflected product. -/
theorem finite_contraction (Z : Finset ℂ) (hZ : Z.Nonempty) (h : ∀ ρ ∈ Z, ρ.re < 1)
    (w : ℂ) (hw : 1 < w.re) :
    ∏ ρ ∈ Z, ‖ρ - (2 - (starRingEnd ℂ) w)‖ < ∏ ρ ∈ Z, ‖ρ - w‖ := by sorry

/-- Lemma E(ii): each Poisson term of the time delay is positive. -/
theorem poisson_term_pos (β x : ℝ) (hβ : β < 1) : 0 < (1 - β) / ((1 - β) ^ 2 + x ^ 2) := by sorry

/-- Lemma S: left of the edge, Sarnak's right-hand side stays non-negative with ξ(2s) = 0. -/
theorem sarnak_vacuous (σ T Y : ℝ) (hσ : σ < 1 / 2) (hT : 1 ≤ T) (hY : 0 ≤ Y) :
    0 ≤ (T ^ (2 * σ - 1) * 0 - T ^ (1 - 2 * σ) * Y) / (2 * σ - 1) := by sorry

/-- R1.1, finite model: zeros left of Re = c give Re of the log-derivative > 0 right of c. -/
theorem pick_depth_finite (Z : Finset ℂ) (hZ : Z.Nonempty) (c : ℝ) (h : ∀ ρ ∈ Z, ρ.re ≤ c)
    (z : ℂ) (hz : c < z.re) : 0 < (∑ ρ ∈ Z, (z - ρ)⁻¹).re := by sorry

/-- R2.1 / O2′, finite-rank Krein obstruction: a positive Stieltjes sum has no non-real zero. -/
theorem herglotz_nonvanishing {n : ℕ} (μ t : Fin n → ℝ) (hμ : ∀ i, 0 < μ i) (hn : 0 < n)
    (lam : ℂ) (hl : lam.im ≠ 0) : (∑ i, (μ i : ℂ) / ((t i : ℂ) - lam)) ≠ 0 := by sorry

/-- R5.1: the partner Cauchy–Schwarz bound, tight only at β = 1/2 (Telperion S4PartnerCS, SOS). -/
theorem partner_cs (b : ℝ) : 4 * b * (1 - b) ≤ 1 ∧ (4 * b * (1 - b) = 1 ↔ b = 1 / 2) := by sorry

end DQ1.S4
```

The `sorry`s are placeholders for the lead's build; the statements are the deliverable. Telperion has already emitted
kernel-shaped discharges for the core inequalities of `reflect_dist_lt` (4ac ≥ 0, `S4LemmaEFactor`) and of `partner_cs`
(`S4PartnerCS`).

## 8. Rev 2 files (md5)

| File | md5 |
|---|---|
| s4_winding.py | 2f5128308d96326c2f0a5fcc3ce896fa |
| s4_winding.out | f408a6986ee44c61cc4ea93da1319293 |
| s4_ms_arb_witness.py | 44b5c7e93cea2fd7efc258aaf36fa508 |
| s4_ms_arb_witness.out | 3c49cc7886145c0f606bd54b8d907460 |
| s4_ms_recheck.py | 741bcc547723dbe2c7eefbb02eca79e4 |
| s4_ms_recheck.out | c7870cedda1c1d75eb08b99e55637798 |
| s4_pick_depth.py | e41897d3f9c203711e7bb8a456184198 |
| s4_pick_depth.out | 2a9a46cddfdcee9cab9bd5432bdffb3d |

- Notes on the scripts:
  - s4_ms_arb_witness.py was written to certify the rev-1 negative eigenvalues. It found them positive at 50-digit g1, which
    exposed the artifact.
  - s4_ms_recheck.py is the corrected Gram test.
- Rev 2 compute: about 40 s on one core.

---

# §9 Repairs (Amendments 1–2), round 3: the lead's items 1–5 (2026-10-31)

This section extends §6; it was requested as "§6 Repairs". The lead's request was written against memo 4437e267. Rev 2
(8a910017) already held §6–8, so this section adds only the five requested items. The labels are as before. Nothing here ran
lean or lake, and nothing here is progress on RH.

## 9.1 Item 1: C3 at the Heegner orbit, the arithmetic repair of the EP5 falsifier. Result: WORKS for calibration; PARTIAL overall

**Construction.**
- D = −20 has class number 2. Its Heegner points are z₁ = i√5 (form x² + 5y²) and z₂ = (1 + i√5)/2 (form 2x² + 2xy + 3y²).
- For a class-group character ψ, set θ_ψ = Σ_A ψ(A)δ_{z_A}. Then θ_ψE_s ∝ (√20/2)^s L_K(s, ψ)/ζ(2s).
  - ψ trivial gives the orbit sum, with L_K = ζ_K = ζ·L(χ₋₂₀), which has an Euler product.
  - ψ the genus character gives L_K = L(χ₋₄)L(χ₅), which also has an Euler product.
  - The single point gives EP5 = ½(ζ_K + L(χ₋₄)L(χ₅)), up to normalisation. This is `arb_fakes`'s definition,
    ζL(χ₋₂₀) + L(χ₋₄)L(χ₅) = Σ′(m² + 5n²)^{−s}.
- BG's Eisenstein–Heegner distribution θ_d already **is** the orbit sum (L6 (5.18), p.42, CITED-READ:
  θE_s = Σ_d ν_d(√|d|/2)^s ζ(s)L(s, χ_d)/ζ(2s)).
- BG's Theorem 10 applies to every real θ ∈ E^{−1} (L6 pp.5–6). Both real characters (trivial and genus) qualify.

**Are the spectral parameters still constrained?** Yes. By L6 Thm 10, the discrete spectrum λ > ¼ of S̃_{θ_ψ} lies among the
on-line zeros of L_K(s, ψ).

**Where the EP5 objection goes.** EP5 comes from the point functional δ_{z₁}, which is **not ψ-isotypic**: it is not an
eigen-combination for the class group acting on Heegner points. That class-group action is the Hecke/Galois action, so EP5
fails the averaged construction at its own axiom, ψ-isotypy, which amounts to Hecke equivariance.

**TELPERION** (Arb winding boxes, `s4_winding_ep5.py` → `.out`):

| Function | Box near 0.93297 + 15.66825i | Box near 0.93767 + 29.98340i | Region 0.55 < Re w < 0.99, 1 < Im w < 40 |
|---|---|---|---|
| EP5 (one CM point) | **1** | **1** | **3** off-line zeros |
| Orbit sum ζ·L(χ₋₂₀) | **0** | **0** | **0** |
| Genus L(χ₋₄)L(χ₅) | **0** | **0** | **0** |

EP5's off-line zeros are zeros of **neither** isotypic component. The sum of two Euler products creates them, the
Davenport–Heilbronn mechanism, and averaging over the orbit removes it. This is S2's finding again: ζ needs the Hecke
interaction, and here the Hecke interaction is ψ-isotypy.

**Level 2: is anything left?** Yes. O2′ (§6.2, PROVED) holds for every θ: for non-real λ the Herglotz matrix has non-zero
determinant, so off-line zeros of L_K(s, ψ) are never eigenvalues. Averaging fixes the calibration but leaves completeness
untouched.
- Item 1 outcome: **WORKS** as the arithmetic repair of the calibration (EP5 excluded at its own axiom). **PARTIAL** overall,
  since completeness is open.

## 9.2 Item 2: BG's 94% barrier and the extra functional-equation term. Result: (a) WORKS; (b) FAILS, computed

**(a) The barrier is per operator. The family S̃_{a,θ} removes it.**
- Derivation from L6 Thm 72 (p.74, CITED-READ). The eigen-condition for w = ½ + iτ is
  cos(τ log a + ψ(τ))·J_{θ,w} = sin(τ log a + ψ(τ))·θE_{1−w}θE_w/(−4τ).
- At an on-line zero τ₀ of θE the right side vanishes, so the condition is cos(τ₀ log a + ψ(τ₀))·J(τ₀) = 0.
- If J(τ₀) ≠ 0, then a_k = exp((π/2 + kπ − ψ(τ₀))/τ₀) works for every large k (PROVED; Lean statement `exists_cutoff` in §9.6).
- So **every on-line zero of θE with J(τ₀) ≠ 0 is an eigenvalue of S̃_{a,θ} for infinitely many cut-off heights a**.
  - Cor 69's 94% bound concerns one operator; it comes from interleaving with the zeros of a^s + c_s a^{1−s}.
  - The family covers 100% of on-line zeros.
  - Off-line zeros are untouched by O2′. This is the right shape for an RH argument but not one: it upgrades "some" on-line zeros
    to "all".

**(b) The extra term, attacked directly.**
- **Derivation (PROVED, Sokhotski–Plemelj).** For Re w > ½, H(w) := θu_{θ,w} is the Stieltjes transform of the positive spectral
  measure of θ: a constant term plus (1/2π)∫g(t)dt/(¼ + t² − λ_w), with g = \|θE_{½+it}\|² (L6 p.6).
  - As Re w crosses ½ at height T > 0, λ_w crosses the cut [¼, ∞) from Im < 0 to Im > 0.
  - The continuation is **H̃(w) = H_formula(w) + F(w)/(2w−1), where F(w) = θE_w·θE_{1−w}**.
  - This rank-one second-sheet density is **BG's "extra term"** (§6.7): it is why u_{θ,1−w} ≠ u_{θ,w}.
- **Can it be absorbed?**
  - For several functionals θ₁, …, θ_m the extra term is the rank-one matrix v(w)v(1−w)ᵀ/(2w−1), with v_i = θ_iE_w.
  - Any recombination θ = Σc_iθ_i has extra term (c·v(w))(c·v(1−w))/(2w−1). This vanishes identically only if c·v ≡ 0, that is,
    θE ≡ 0.
  - The orbit average of 9.1 is one such recombination. A different boundary condition (η_a) adds a row with the same rank-one
    structure.
  - **No linear absorption exists (PROVED).** *(bb fix 3, REVIEW_S4 §5.)* The scope is **linear** recombinations of functionals
    and of boundary rows. Non-linear mechanisms, such as a w-dependent recombination, are **not** excluded.
  - Citation: the term is BG Cor 52's own: θu_{θ,w} = (real) + (real) + **θE_{1−w}θE_w/(2(1−2w))**, the last term purely
    imaginary on Re w = ½ (p.61, CITED-READ). H̃ = H + F/(2w−1) is the same object up to sign convention.
- **Cheapest test** (`s4_bg_resonances.py` → `.out`; k = ℚ(i), θ = δ_i/2, θE_s = ζ_K(s)/ζ(2s); float).
  - The continuity of H̃ across Re w = ½ is verified: the gap halves as ε halves (0.08 → 0.04 → 0.02). That fixes the sign of
    the extra term.
  - Zeros of H̃ in Re w < ½ are resonances of S̃_θ. At least **5** were found, at w = 0.4921 + 12.865i, 0.4871 + 16.276i,
    0.4917 + 21.550i, 0.4690 + 24.888i and 0.4848 + 29.717i.
  - All are **off the line**, with Re w − ½ between −0.008 and −0.031, and none is a zero of ζ_K (\|ζ_K\| between 0.14 and 0.37
    there).
  - So the zeros of the continued θu, which BG's naive argument needs on the line, are demonstrably not on it. The extra term
    produces genuine off-line resonances.
- Item 2 outcome: **(a) WORKS** for its own claim, 100% of on-line zeros are eigenvalues of some S̃_{a,θ}. **(b) FAILS**:
  the extra term is not absorbable by any **linear** recombination (proof), and the computation agrees. Non-linear absorption is
  not addressed.
- **Next step:** treat those resonances as the **observable**. They shadow on-line zeros of ζ_K at distance about 0.01–0.03. If
  an off-line zero of ζ_K existed, would the resonance pattern near it change in a detectable way, through the double zero of
  F? This is the same second-order mechanism as §6.6 R2.2.

## 9.3 Item 3: Lemma E's escape clause, as a construction. Result: PARTIAL

Candidates that place ζ's **critical line**, not the Euler edge, on a unitary axis:

| Candidate | Does it put the critical line on the axis? | Attempted? | Outcome |
|---|---|---|---|
| **BG family / CM periods** | **Yes**: θE_s ∝ ζ_k(s)/ζ(2s) on Re s = ½ (L6 p.6, CITED-READ) | **Yes**: 9.1, 9.2, §6.2 | axis moved; completeness open (O2′); the a-family covers all on-line zeros |
| Lax–Phillips at another level or group (Γ(N), Γ₀(q), adelic) | **No**: Huxley's L(2−2s)/L(2s) (L1 (4.4)); adelic ζ(2s)/ζ(1+2s) (L11) | by derivation | edge again (Lemma E(iii)) |
| Weight-k Maass Laplacians and cusp-width rescaling | **No**: same ζ(2s−1)/ζ(2s), up to Γ-factors and c^{1−2s} | derivation (FROM MEMORY for weight k) | edge again; c^{1−2s} is a singular-inner factor and does not move zeros |
| de Branges spaces H(E_h), E_h(z) = ξ(½ + h − iz) | Lemma E(i) is "E_{1/2} is Hermite–Biehler". The Lax–Phillips space of SL₂(ℤ) models H(E_{1/2}) (FROM MEMORY, not load-bearing). RH ⇔ E_h is HB for every h > 0 | **Yes**: Pick depth R1.1, `s4_pick_depth.out` | geometry gives h = ½, periods give h = 0 (the degenerate on-axis density), intermediate h ⇔ zero-free regions. **The gap 0 < h < ½ is the whole problem** |
| Connes's adelic prolate operator | yes, as an absorption spectrum (L3 pp.2, 37) | no; R4's coverage | self-adjoint, so the Herglotz obstruction O2′ applies; Weil positivity is (c) |

- **One more level, attempted.** Is there a contractive (Lax–Phillips) structure on the period side? Yes: the scattering matrix
  φ_θ of S̃_θ (§6.6 R2.2). Its unitary axis is the surface's Re s = ½, where θE_s sits on its own critical line. So its inner
  function in Re s > ½ encodes ζ_k in the strip ½ < Re < 1.
- This is the construction the escape clause asks for. What remains is the direction of its inequality (O2″).
- Item 3 outcome: **PARTIAL.** The axis can be moved (periods, φ_θ); completeness, or a lower-bound positivity, is open.

## 9.4 Item 4: C1, Maass–Selberg Gram positivity. Result: PARTIAL; the Arb certificate withdraws the −5e-38 sign

**The premise is corrected.** The "fired both ways" was a 32-digit-γ₁ artifact (rev 2). Now **TELPERION-style Arb certificates**
(`s4_arb_ldl.py` → `.out`) settle it.
- Method: 1600-bit Arb ball elimination (LDLᴴ) of the exact Maass–Selberg Gram at T = 1, with γ₁ = flint `acb.zeta_zero(1)`.
- Every pivot ball is strictly positive, so the exact Gram is **certified positive definite** in all **9/9** cases:
  - models: ζ, the RH-false fake (b = 0.8) and the RH-true fake (d = +0.5);
  - sets: the rev-1 "RH-true fails" set, the off-line fake's pole cluster, and a random set.
  - Smallest pivots run from 1.9·10⁻²⁸ to 1.0·10⁻²³, with radii around 10⁻³⁴.
- **The rev-1 −5.4·10⁻³⁸ sign is rigorously withdrawn.**
- IntervalGramInertiaEmitter could not be used. The instance is complex Hermitian, which the emitter refuses because the real
  embedding is not built. The box is also definite (p = 0 or q = 0), which the emitter leaves to `psd_form`. The certificate is
  therefore the Arb-ball LDL above, the same trust class as `arb_winding`.

**Which hypothesis excludes the RH-false pass?**
- **FJS realisability (L2 (2.6)–(2.9), CITED-READ):** for every cofinite Γ, φ = L(s)H(s), where H is a generalized Dirichlet
  series, so log H decays exponentially as Re s → ∞.
- For the Blaschke fake, log(φ_F/φ) = log(Q(2−2s)/Q(2s)) decays like 1/σ (COMPUTED, `s4_fjs_realizability.out`: σ·\|log\| → 1.00
  at σ = 80, while \|log H\| for SL₂(ℤ) is 10⁻²⁵ already at σ = 40).
- **So the Blaschke fake is not the scattering determinant of any surface. It fails a geometric axiom.**
- **Level 2.**
  - The brief's honest fake, a non-arithmetic surface, satisfies FJS (2.6) and, being a genuine surface, the Maass–Selberg
    relation, with resonances anywhere in Re s < ½. So realisability plus Maass–Selberg positivity still admits "RH-false" φ's.
  - The hypothesis that excludes those is **Hecke multiplicativity of the coefficients d(n)**. For SL₂(ℤ), d(n) is Euler's
    totient, since ζ(2s−1)/ζ(2s) = Σφ(n)n^{−2s}. That is the Euler product.
  - With Euler product plus functional equation plus positivity we are in **KT26's silent region**, where no fake is known.
- Item 4 outcome: **PARTIAL.** The −5e-38 sign is withdrawn by certificate. Realisability excludes the Blaschke fake, but the
  hypothesis that excludes all RH-false passes is the Euler product, and there Maass–Selberg adds nothing beyond Lemma E(i).

## 9.5 Item 5: C4, the second scale and the Conrey–Iwaniec direction. Result: FAILS for ζ-RH; PARTIAL as a non-RH lead (to X0)

**Derivation of the combination.**
- **Toric periods.** For a Hecke–Maass form u_j, Waldspurger and Katok–Sarnak give
  \|P_d(u_j)\|² ∝ L(½, u_j)L(½, u_j ⊗ χ_d) ≥ 0 (FROM MEMORY, not load-bearing). The Eisenstein part is
  \|ζ_K(½+it)\|²/\|ζ(1+2it)\|² (the BG p.6 density, CITED-READ).
- **Geometric side.** Class-number-weighted geodesic and Heegner sums (L8 Prop 2.2, CITED-READ).
- **CI's direction.** Non-negativity plus a family average, then dropping all terms but one, gives an **upper bound** for a single
  member: subconvexity, Lindelöf direction.
  - Run here, it bounds L(½, u_j ⊗ χ_d) or \|ζ_K(½+it)\|² from above **on the critical line**.
  - An upper bound on \|ζ\| on the line is compatible with off-line zeros, so it gives no ζ-zero information.
- **Reversed direction.** Lower bounds and non-vanishing proportions through mollified moments (Iwaniec–Sarnak 2000, FROM
  MEMORY) give zero-free information **only for real zeros of the χ_d family near s = 1** (Siegel zeros). That is the Euler edge
  again, in the family.
- **The second scale (d, log ε_d)** is the conductor scale of the χ_d family. It enters ζ_K = ζ·L(χ_d) only through the L(χ_d)
  factor. ζ itself is the common scalar (O2‴, §6.2).
- Item 5 outcome: **FAILS** for ζ-RH. Both directions avoid the interior of ζ's strip: the CI direction is a magnitude bound on
  the line, and the reversal is a family edge statement. **PARTIAL** as a non-RH lead: Iwaniec–Sarnak-type Siegel-zero
  statements through the length spectrum, handed to X0. No computation was run, since none would bear on the direction
  argument.

## 9.6 Telperion statement layer (additions; for the lead, not built here)

```lean
import Mathlib

namespace DQ1.S4

/-- 9.2(a): for any phase ψ₀ and frequency τ₀ > 0 there are arbitrarily large cut-offs a with
cos(τ₀ log a + ψ₀) = 0, so every on-line zero with J ≠ 0 is an eigenvalue of some S̃_{a,θ}. -/
theorem exists_cutoff (τ₀ ψ₀ A₀ : ℝ) (hτ : 0 < τ₀) :
    ∃ a : ℝ, A₀ < a ∧ Real.cos (τ₀ * Real.log a + ψ₀) = 0 := by sorry

/-- 9.2(b): the extra term of any recombination of functionals is rank one in the coefficient vector. -/
theorem extra_term_rank_one {m : ℕ} (c v u : Fin m → ℂ) :
    (∑ i, c i * v i) * (∑ j, c j * u j) = ∑ i, ∑ j, c i * c j * (v i * u j) := by sorry

/-- 9.1: the single-CM-point Epstein value is the average of its two class-group isotypic components. -/
theorem ep5_isotypic_split (Z₁ Z₂ : ℂ) :
    Z₁ = ((Z₁ + Z₂) + (Z₁ - Z₂)) / 2 := by sorry

end DQ1.S4
```

Arb-trust certificates produced in this round (python-flint, not Lean kernel):
- `s4_winding_ep5.out`: EP5 has 3 off-line zeros in 0.55 < Re w < 0.99, 1 < Im w < 40; both isotypic components have 0.
- `s4_arb_ldl.out`: Maass–Selberg Gram is PD for 9/9 model/set pairs.

## 9.7 Round-3 summary per repair

| Item | Outcome | Next step |
|---|---|---|
| 1. EP5 via orbit average | **WORKS** (calibration; EP5 fails at ψ-isotypy, certified) / **PARTIAL** (completeness) | completeness for ψ-isotypic θ: see 9.2 next step |
| 2a. 94% barrier | **WORKS** (the a-family captures every on-line zero with J ≠ 0) | prove J(τ₀) ≠ 0 generically, or treat J = 0 as BG's a-independent case |
| 2b. Extra FE term | **FAILS** (rank-one, BG Cor 52's term; not absorbable by linear recombinations; 5 off-line resonances computed) | use the resonances as an observable near ζ_K zeros (second order) |
| 3. Escape clause | **PARTIAL** (periods and φ_θ move the axis; the gap 0 < h < ½ remains) | BG §5 read, then the φ_θ winding computation (§6.6 steps 1–4) |
| 4. Maass–Selberg Gram | **PARTIAL** (Arb certificate withdraws the sign; FJS realisability kills the Blaschke fake; the Euler product is what remains) | none in S4; KT26 territory |
| 5. Second scale / CI | **FAILS** for ζ-RH; **PARTIAL** non-RH (Siegel, to X0) | X0 combination wave |

KT candidate for bb, as recorded by the lead: "unitary axis = Euler edge", with the escape clause "periods move the axis;
completeness or a lower-bound positivity is then required, and the construction must fail EP5 at ψ-isotypy".

### Round-3 files (md5)

| File | md5 |
|---|---|
| s4_winding_ep5.py | f42a44c19ea37fe14a009b25e97fd0f0 |
| s4_winding_ep5.out | 8c03fcb134fff8a55c9f80e145871413 |
| s4_arb_ldl.py | b6953b9d01e7d64fa2d4666d5b4de7ce |
| s4_arb_ldl.out | d7442fa9cf4b9c01aa220c39fe763990 |
| s4_bg_resonances.py | 5d3c6efce22abab46f811e97bc1ec1fa |
| s4_bg_resonances.out | 494823b2119915d6ded15cc490f7feb7 |
| s4_fjs_realizability.py | b41dbeaa2f53c57025dbb6f4f0443ad3 |
| s4_fjs_realizability.out | bdb5df478c56104db2021e02f90abb85 |

- s4_bg_g.npy holds the cached density grid; it is regenerable.
- Round-3 compute: about 5 minutes on one core. An earlier mpmath grid attempt was killed for being too slow and redone with
  Arb.

---

# §10 (rev 3): R2.2, the Heegner pseudo-Laplacian scattering matrix φ_θ (the lead's steps 1–3, 2026-10-31)

The labels are as before. Telperion results here are Arb `arb_winding` counts of a **discretised model** H_N: an exact rational
function. The quadrature and tail error of H_N against the true H is estimated, not enclosed. Nothing here ran lean or lake, and
nothing here is progress on RH.

**Models.** E(z, s) = Σ_{Γ∞\PSL₂(ℤ)} Im(γz)^s, so E(z_Q, s) = ½(√|D|/2)^s Z′_Q(s)/ζ(2s) (PROVED by the substitution
\|mz+n\|² = Q(n, −m)/a).

| Model | θ | θE_s | θ(1) | Isotypic? |
|---|---|---|---|---|
| **Qi** | δ_i | 2ζ(s)L(s, χ₋₄)/ζ(2s) | 1 | — |
| **D20t** | δ_{z₁} + δ_{z₂} | 5^{s/2}ζL(χ₋₂₀)/ζ(2s) | 2 | yes, trivial character |
| **D20g** | δ_{z₁} − δ_{z₂} | 5^{s/2}L(χ₋₄)L(χ₅)/ζ(2s) | 0 | yes, genus character |
| **D20p** | δ_{z₁} | ½5^{s/2}EP5/ζ(2s) | 1 | no (the EP5 fake) |
| **D20q** | δ_{z₂} | ½5^{s/2}EPQ2/ζ(2s) | 1 | no |
| **D20m** | δ_{z₁} + ½δ_{z₂} | non-isotypic mix | 1.5 | no |

The points are z₁ = i√5 and z₂ = (1 + i√5)/2.

## 10.1 Step 1: κ, read at source. Result: WORKS

- **BG 2002.07929, CITED-READ:**
  - Thm 26 (p.41): η_a(u_{θ,w}) = θ(v_{w,a}).
  - Thm 25, (5.13) (p.40): θ_d(v_{w,a}) = (1/(2w−1)){a^{1−w}θ_dE_w − R_w(d,a)}, with R_w = 0 once a is above every Heegner point.
  - Thm 27, (5.16) (p.41): θu_{θ,w} = \|θ(1)\|²/(⟨1,1⟩(λ₁−λ_w)) + (1/4πi)∫\|θE_s\|²ds/(λ_s−λ_w).
  - The Eisenstein functional equation c_{1−s}E_s = E_{1−s} (p.38).
- Hence the constant term of u_{θ,w} above the Heegner points is (θE_w/(2w−1))y^{1−w}.
- With E_θ(s) := E_s − (θE_s/θu_{θ,s})u_{θ,s}: θE_θ = 0, and (−Δ−λ_s)E_θ ∈ ℂθ, which is BG's eigen-characterisation (p.6).
- So **φ_θ(s) = φ(s) − (θE_s)²/((2s−1)·θu_{θ,s}), that is, κ = 1.**
- **Sign check.** BG mix λ conventions: λ_w = w(1−w) on p.3, but "λ_w < −1/4" in Thm 72, p.74. So I pinned the sign numerically in
  our convention (−Δ ≥ 0, λ = s(1−s)) by unimodularity on the axis (`s4_kappa_check.out`).
  - κ = +1 gives \|φ_θ(½+iτ)\| = 1 ± 10⁻⁵ for all 4 models at 5 heights each.
  - κ = −1 gives 1.001–2.93.
- **Corollary (PROVED).** Write F = θE_sθE_{1−s}, so that (θE)² = φF.
  - Then φ_θ = φ·(H − F/(2s−1))/H.
  - On the axis, Sokhotski gives Im H₋ = −F/(4τ), where H₋ is the boundary value from the physical side Re s > ½.
  - So **φ_θ(½+iτ) = φ(½+iτ)·conj(H₋)/H₋.**

## 10.2 Step 2: the Weyl-law winding identity. Result: PARTIAL (the identity is PROVED; the Weyl-law form is conditional)

- **Identity (PROVED from 10.1).** arg φ_θ − arg φ = −2·arg H₋(τ) along the axis.
  - Herglotz gives Im H₋ ≤ 0, so arg H₋ ∈ [−π, 0]. Equality holds exactly where F = 0, the on-line zeros of θE, where H₋ = J is
    real.
  - **Hence the windings of φ_θ and φ differ by at most one full turn, uniformly in T: M_θ(T) − M(T) = O(1).**
- **What the winding sees.** ζ_k's zeros appear only as **tangencies** of arg H₋ to {0, −π} at its on-line zeros; the sign of J
  decides which. Off-line zeros leave no trace at all. **The winding is location-blind beyond O(1).**
- **Where the proof stops.**
  - (i) E_θ is identified with the generalized eigenfunction (the "Eisenstein series") of S̃_θ only formally: it is not in L², and
    BG do not develop the scattering theory of S̃_θ.
  - (ii) The Weyl-law form N_θ(T) + M_θ(T) = (Area/4π)T² + … needs a trace formula, or a Birman–Krein theorem, for the
    restriction-extension S̃_θ, which I have not proved. Only the difference identity above is proved.

## 10.3 Step 3: resonance counts, and whether the multiplicity signature separates the models. Result: FAILS to separate

**Method (validated).**
- H is continued across the axis by the contour 0 → iδ → X + iδ in t = (s−½)/i, with δ = 0.15 and X = 300, using that the
  integrand is even. This is `s4_phi_theta.py`.
- It matches the real-line integral to about 10⁻⁶ (3 models × 3 points).
- It reproduces §9.2's five Qi resonances to all printed digits, by an independent method.
- **Bug found and fixed:** a first full-line shift crossed the mirror pole −τ_w and was wrong. `s4_phiT_grids.out` still prints
  values from that version, which are superseded.
- New resonances of S̃_θ are the zeros of the continued H in Re w < ½. The old ones are ρ_ζ/2.

**TELPERION Arb winding of the discretised H_N** (`s4_phiT_winding.out`):
- Qi: **7** zeros in Re ∈ [0.42, 0.499] × Im ∈ [5, 40], and **0** in Re ∈ [0.501, 0.60]. The second count is Herglotz, confirmed.
- D20p (EP5): **11** in the first box, **0** in the second.
- The float argument principle agrees: Qi 7, D20t 6, D20g 6, D20p 11.
- Locations are in `s4_phiT_analysis.out`. Re w lies between 0.42 and 0.4996; none is a zero of θE.

**At EP5's off-line zeros themselves:** H(0.93297 + 15.66825i) = 0.146 − 0.342i and H(0.93767 + 29.98340i) = 0.156 − 0.195i.
Both are non-zero, so there is no eigenvalue and no resonance there. φ_θ − φ = O((s−ρ₀)²): the double zero exists but is
invisible to the counts.

**Signature test**, per height window, 0.42 ≤ Re w ≤ 0.60 (`s4_phiT_counts.out`, `s4_phiT_counts2.out`). Off-line zeros of each
numerator in 0.55 < Re w < 0.99 are TELPERION-certified.

| Window | Qi | D20t | D20g | D20p | D20q | D20m |
|---|---|---|---|---|---|---|
| [5, 20] | 2 | 3 | 1 | 3 (off 1) | 3 (off 0) | 4 (off 1) |
| [20, 40] | 5 | 3 | 5 | 8 (off 2) | 5 (off 0) | 4 (off 1) |
| [40, 60] | 6 | 6 | 6 | 8 (off 4) | 8 (off 2) | 5 (off 3) |
| [60, 80] | 6 | 6 | 7 | 11 (off 4) | 9 (off 0) | 7 (off 4) |
| [80, 100] | 6 | 8 | 4 | 9 (off 2) | 10 (off 1) | 10 (off 2) |
| **Total** | 25 | 26 | 23 | **39 (off 13)** | **35 (off 3)** | **30 (off 11)** |

- The non-isotypic models carry more near-axis resonances than the isotypic baseline (24.5): +14.5, +10.5 and +5.5.
- The excess **does not track** their off-line zeros (13, 3 and 11). D20q has almost no off-line zeros yet a large excess.
- So the resonance excess reflects non-isotypy and normalisation, not zero location. **The multiplicity signature does not separate
  RH-true from RH-false θ.** This matches 10.2: off-line zeros enter only at second order, which the counts cannot see.
- **Repair attempted (level 2):** count resonances against **all** zeros, by the argument principle on F along Re w = x₀ < ½.
  - Derivation (heuristic, not proved): when F/(2w−1) dominates the continued H, the count tends to the number of θE zeros in the
    strip \|Re w − ½\| < ½ − x₀, **whether or not they are on the line**.
  - That is a Riemann–von Mangoldt-type count, also location-blind inside the strip.
  - The present data (low heights, H not yet dominated) are far from that regime: 25 resonances against about 60 zeros.
  - **New obstruction:** any argument-principle count built from H counts zeros near the line regardless of their real parts.
- **Next step, if pursued:** none promising inside φ_θ. The second-order information sits in φ_θ − φ = O((s−ρ₀)²), and only an
  identity that weights that difference, not a count, could see it. No such identity is known to me.

# §11: isotypic completeness and J ≠ 0 (the lead's second request)

## 11.1 J ≠ 0 at the on-line zeros. Result: WORKS numerically; and not needed for coverage

- J(τ₀) = H₋(½+iτ₀) at an on-line zero, which is real there (BG Cor 52, p.61).
- Computed at **every** on-line zero of θE in [5, 40] (`s4_phiT_analysis.out`):

  | Model | Zeros, all with J ≠ 0 | min \|J\| |
  |---|---|---|
  | Qi | 20 | 0.0204 (τ = 29.656) |
  | D20t | 29 | 0.0187 |
  | D20g | 30 | 0.0080 |
  | D20p | 24 | 0.0056 |

- The model error is about 3·10⁻⁶ (the residual imaginary part at the zeros, and the real-line cross-check), so the margins are at
  least 1800× the model error.
- **Not certified** for the true H: the tail beyond X = 300 and the quadrature error are estimated, not enclosed.
  - TELPERION workaround: the Arb winding/evaluation of H_N certifies the **model** value.
  - What is missing for the true value is an explicit tail ball, which needs explicit bounds for \|ζ_K\| on Re = ½ ± 0.15. Those are
    FROM MEMORY only, so I give no certificate.
- **Meaning.** J(τ₀) = 0 would make λ an eigenvalue of S̃_θ itself (BG Cor 49 and 52). Here **none** of the 103 zeros is one,
  which is consistent with BG's expectation of "few or no eigenvalues for S̃_θ" (p.76).
- **Correction to the request.** J does not depend on a (BG p.73 defines it with no a). Coverage over a does not need J ≠ 0;
  see 11.2.

## 11.2 Completeness for isotypic θ_ψ. Result: the on-line part WORKS (PROVED); the RH-strength part is a tautology

**On-line coverage (PROVED, for every θ, isotypic or not).**
- Let s₀ = ½ + iτ₀ be an on-line zero of θE. With c the scattering coefficient, \|c_{s₀}\| = 1, so a^{2iτ₀} = −c_{s₀} has the
  solutions a_k = exp((arg(−c_{s₀}) + 2πk)/(2τ₀)), which tend to infinity.
- For a_k above the Heegner points, BG Thm 18 (p.29, CITED-READ) makes ∧^{a_k}E_{s₀} an eigenfunction of S̃_Θ.
- Since ∧^aE = E below height a, θ(∧^{a_k}E_{s₀}) = θE_{s₀} = 0. So it lies in ker θ, and it is an eigenfunction of S̃_{Θ,θ}, the
  Friedrichs extension of the restriction to ker θ (BG p.6, eigen-characterisation).
- This is the B-only solution of Thm 72 and is excluded by BG's Baire adjustment on p.74, which is why their Cor 69 is per
  operator.
- **So every on-line zero of θE is an eigenvalue of S̃_{a,θ} for an infinite discrete set of a.** EP5 included: this part uses no
  arithmetic at all.

**The direction that is easy, not RH-strength (correcting the framing).**
- "No off-line zero is ever an eigenvalue" is PROVED and trivial, **by self-adjointness**. The eigenvalues of each S̃_{a,θ} are
  real, so λ = ρ(1−ρ) forces Re ρ = ½ or ρ ∈ ℝ. For the truncation eigenvectors specifically, **BG Cor 53** (p.61, CITED-READ)
  gives: a^w + c_wa^{1−w} = 0 implies Re w = ½ or w ∈ [0, 1].
- *(bb fix 2, REVIEW_S4 §4.)* Rev-1 to rev-4 argued "\|c_ρ\| < 1 < a^{2β−1} by Lemma E(i)". **Withdrawn:** Lemma E(i) bounds
  S = φ·(s−1)/s, not c = φ, and \|s/(s−1)\| > 1 on Re s > ½. The conclusion is unchanged.
- A union over a, or an inverse or strong-resolvent limit, of self-adjoint operators stays self-adjoint, so off-line zeros never
  enter.

**The RH-strength step is completeness: "every zero of ζ_K is an eigenvalue of some S̃_{a,θ_ψ}".**
- By the line above (self-adjointness; BG Cor 53 for the truncation eigenvectors), completeness forces β = ½ for every zero,
  while Thm 18 gives the converse on the line. So it is equivalent to β = ½ for all zeros. It is
  **tautologically RH for ζ_K**: in this family there is no completeness mechanism independent of zero location.
- **What it would need:** a construction that turns an *arbitrary* zero of θE_ψ into an eigenvector. Equivalently, a counting
  identity, eigenvalue parameters of the family at zeros of θE against N_K(T), derived from geometry.
- **Why the family cannot supply it:** by 10.2 and BG Thm 73, eigenvalue counts of S̃_{a,θ} interlace those of S̃_Θ, and the
  winding carries ζ_K only to O(1).
- So **completeness FAILS** at exactly this step. Isotypy (9.1) and per-operator coverage (9.2a) do not get around the Herglotz
  obstruction: they live entirely on the line.

## 11.3 Calibration on a non-arithmetic surface or G₅. Result: not computed; the derivation shows the proved parts are RH-blind

- **Not computed.** E_Γ(z₀, s) for a non-arithmetic Γ (G₅) needs Hejhal's algorithm. External code is not allowed, and a
  from-scratch implementation does not fit a 30-minute job.
- **Derivation.**
  - BG's Friedrichs-extension machinery and the truncation of Thm 18 use one cusp and self-adjointness, not arithmetic.
  - So 11.1's coverage and 11.2's exclusion hold verbatim for any cofinite Γ with a cusp, any point z₀ and θE = E_Γ(z₀, s)
    (CONJECTURED by derivation, not checked).
  - **They are therefore RH-blind:** the generic fake passes them.
- **Isotypy on G₅.** Non-arithmetic Γ has no infinite Hecke algebra; its commensurator is a finite extension of Γ (Margulis,
  FROM MEMORY). Isotypic components under the finite isometry group exist formally but carry no Euler product (expected, FROM
  MEMORY). So the construction "fails at isotypy" in the sense that isotypy has no arithmetic content there. The parts proved in
  §11 never used isotypy.

## 11.4 Telperion statement layer (additions)

```lean
import Mathlib

namespace DQ1.S4

/-- 10.2: a Herglotz boundary value in the closed lower half-plane has argument in [-π, 0]
(so the winding of φ_θ differs from that of φ by at most one turn). -/
theorem arg_mem_of_im_nonpos (z : ℂ) (hz : z.im ≤ 0) (h0 : z ≠ 0) :
    -Real.pi ≤ Complex.arg z ∧ Complex.arg z ≤ 0 := by sorry

/-- 10.1: the axis multiplier is unimodular: with Im H = -F/(4τ), H - F/(2iτ) = conj H. -/
theorem axis_multiplier_conj (J F τ : ℝ) (hτ : τ ≠ 0) :
    ((J : ℂ) - Complex.I * (F / (4 * τ))) - (F : ℂ) / (2 * Complex.I * τ) =
      (starRingEnd ℂ) ((J : ℂ) - Complex.I * (F / (4 * τ))) := by sorry

/-- 11.2: on-line coverage: a unit-modulus scattering coefficient admits arbitrarily large truncation heights. -/
theorem exists_truncation_height (c : ℂ) (hc : ‖c‖ = 1) (τ₀ A₀ : ℝ) (hτ : 0 < τ₀) :
    ∃ a : ℝ, A₀ < a ∧ 1 < a ∧ Complex.exp (2 * Complex.I * τ₀ * Real.log a) = -c := by sorry

/-- 11.2: elementary inequality q < 1 < a^(2β-1) (true as stated). NOT the right input for the off-line exclusion,
which is BG Cor 53 / self-adjointness, since |c_ρ| < 1 is not supplied by Lemma E (bb fix 2). -/
theorem no_truncation_offline (β a q : ℝ) (ha : 1 < a) (hβ : 1 / 2 < β) (hq : q < 1) :
    q ≠ a ^ (2 * β - 1) := by sorry

end DQ1.S4
```

## 11.5 Round-4 summary

| Item | Outcome | Next step |
|---|---|---|
| 10.1 κ | **WORKS** (κ = 1 CITED-READ, pinned numerically by unimodularity) | — |
| 10.2 Winding identity | **PARTIAL** (difference identity PROVED: M_θ − M = O(1), location-blind; the Weyl-law form needs scattering theory for S̃_θ) | prove (i) and (ii) of 10.2, a Birman–Krein theorem for S̃_θ |
| 10.3 Resonance signature | **FAILS** to separate (TELPERION model counts 7 and 11; the excess tracks non-isotypy, not off-line zeros) | none inside φ_θ; the second-order difference needs a weighting identity |
| 11.1 J ≠ 0 | **WORKS** numerically (103/103 zeros, min \|J\| 0.0056, about 1800× the model error); not certified (tail) | an explicit tail ball, then a Telperion certificate |
| 11.2 Completeness | the on-line part **WORKS** (PROVED, all θ); the RH-strength part **FAILS** (tautological in this family) | needs a location-free eigenvector construction; none exists in BG's family |
| 11.3 Calibration (G₅) | **not computed**; by derivation the proved parts hold on generic surfaces, so they are RH-blind | Hejhal's algorithm, outside the current rules |

**R2.2 status.** Closed as a sign source: every self-adjoint and winding statement it supports lives on the line or is O(1). It
stays a useful exact object: φ_θ = φ·conj(H₋)/H₋ on the axis. The KT candidate ("unitary axis = Euler edge" plus the escape
clause) gains a corollary: **periods move the axis, but completeness in the BG family is tautologically RH**.

### Round-4 files (md5)

| File | md5 |
|---|---|
| s4_phi_theta.py | 938fd83f3f7d5bec4faab633570ad2f6 |
| s4_phiT_analysis.py | 2d844cb54936acc9cc6f6d2c908ff197 |
| s4_phiT_analysis.out | 87ed64c3eaeee7dde211d14134aa024b |
| s4_phiT_winding.py | d780d81c16e63935ab2778af31cc29f9 |
| s4_phiT_winding.out | bf86b4bdee1f8fddedafb718b1207fbe |
| s4_phiT_counts.py | 9587c87b89f470c23e469007d24749dd |
| s4_phiT_counts.out | 36dd2d46a8098e2e86cccf24712d93ce |
| s4_phiT_counts2.py | 3f0cca5d7e590fce2dcab28836954e93 |
| s4_phiT_counts2.out | fb7dd2e9cf3d0e3dea8271241de588da |
| s4_kappa_check.py | 384628e406284ef62b451e5cd97ddbe0 |
| s4_kappa_check.out | a826c24b0cc6c144a23847eb80aba3f0 |

- The grids `s4_phiT_grid_*.npz` are regenerable.
- `s4_phiT_counts.out` begins with a repeat of the analysis run, caused by an import side effect, followed by the window table.

---

# §12: closing section (2026-10-31)

## 12.1 Desk paragraph: is any location-free eigenvector construction on record?

**What it would have to satisfy.** The construction must (i) produce, from **every** zero ρ of ζ (or ζ_K), whatever its location,
a vector v_ρ with Av_ρ = μ(ρ)v_ρ, where μ(ρ) is real exactly when Re ρ = ½. Examples are μ = ρ(1−ρ), or μ = (ρ−½)/i. It must
then (ii) place the v_ρ in a space whose form is **positive definite** and in which A is symmetric. Then (i) and (ii) give RH. Each
candidate on record fails one of the two clauses.

- **The Eisenstein value E(·, ρ).**
  - It satisfies (i) location-free: it exists for every zero, has eigenvalue ρ(1−ρ), and satisfies every ψ-isotypic Heegner
    constraint (§6.2 R2.4).
  - It fails (ii): it is not normalisable. Its truncations are normalisable but stay eigenvectors only if
    a^ρ + c_ρa^{1−ρ} = 0, which by BG Cor 53 forces β = ½ (§11.2).
- **Connes's adelic construction (L3, CITED-READ).**
  - In the δ-Sobolev version, critical zeros appear as point spectrum, but "L²_δ(X) artificially eliminates the non-critical zeros"
    (p.37). That is not location-free.
  - In the cut-off version, "all zeros will play a role in the spectral side", but non-critical zeros enter "as resonances … through
    their harmonic potential" (pp.2, 37). They are trace contributions, not eigenvectors. The required positivity is the Weil
    distribution's, equivalent to RH by **Weil's criterion**. Connes asserts the number-field trace-formula equivalence on p.3 and
    p.47; his Thm 5 (p.42) is the positive-characteristic case *(bb fix 4)*.
- **The Weil explicit-formula functional.**
  - It sums over all zeros, so it is location-free, but it is a quadratic form, not an eigenvector family.
  - Its positivity is RH. This is (c), R4's coverage.
- **Krein / Pontryagin realisations (§6.2 R2.3).**
  - They satisfy (i) and symmetry, with off-line zeros as non-real eigenvalues of J-neutral vectors.
  - They fail (ii) by exactly the negative index, which is the number of off-line zeros (FROM MEMORY for the Weil-form version).
- **de Branges spaces H(E_h)** (§9.3). They exist unconditionally only at h = ½ (Lemma E). Existence for every h > 0 is
  equivalent to RH.

**Verdict.** No candidate on record satisfies (i) and (ii) together. The location-free ones (E(·, ρ), Weil, Krein) all lose (ii),
and the positive ones (BG, Connes δ, Lax–Phillips) all lose (i). The missing piece is exactly a positivity that holds before
location is known: obstruction (c), restated as an operator-theoretic requirement. **Status: OPEN** as a requirement; there is no
candidate.

## 12.2 Memo-wide table: obstruction | workaround attempted | outcome | next

| # | Obstruction | Workaround attempted | Outcome | Next |
|---|---|---|---|---|
| 1 | Euler edge (Lemma E): spectral positivity sees only Re w ≥ 1 | Lemma E proved (HB at shift ½). Telperion winding: ζ/fake/DH resonance counts | **WORKS** as a lemma (KT candidate). DH fails at σ > 1 (Saias–Weingartner); the off-line fake passes | bb review of the KT candidate |
| 2 | Sarnak's method is edge-confined (Lemma S) | Pick positivity at depth h (R1.1, computed) | **PARTIAL**: calibrates (DH dies past h = 0.19), but depth h equals a zero-free region | depth needs a source; see row 4 |
| 3 | Maass–Selberg Gram positivity (C1) | float, then a high-dps recheck, then Arb-ball LDL certificate; FJS realisability; Hecke-equivariant MS (R3.1) | **PARTIAL**: rev-1 sign artifact withdrawn by certificate (9/9 PD). Realisability kills the Blaschke fake; what excludes all RH-false passes is the Euler product (KT26 region) | none in S4 |
| 4 | Move the unitary axis (escape clause) | congruence/adelic/weight-k (edge again); periods (CM points); de Branges h-family; Connes | **PARTIAL**: only periods move the axis | completeness; rows 6–9 |
| 5 | EP5 inside the BG construction (C3) | orbit or class-group isotypic θ_ψ (§9.1), Telperion-certified | **WORKS** for calibration: EP5 has 3 off-line zeros, both isotypic components 0 | — |
| 6 | Herglotz obstruction (finite rank; off-line zeros never eigenvalues) | BG determinant transfer (R2.1); φ_θ (R2.2); Pontryagin (R2.3); Heegner d-family (R2.4) | **FAILS**: proved for every construction; the d-family is a scalar tautology | row 12 |
| 7 | BG's 94% barrier | per-operator vs the a-family (§9.2a); truncation coverage (§11.2) | **WORKS**: every on-line zero of every θE is an eigenvalue for infinitely many a (PROVED; EP5 too, so RH-blind) | — |
| 8 | BG's extra functional-equation term (Cor 52) | linear absorption (PROVED impossible; non-linear not addressed); resonance computation for ℚ(i) | **FAILS**: off-line resonances of S̃_θ computed and Telperion model-certified (7 for ℚ(i)) | — |
| 9 | Completeness for all zeros | union or limit over a; isotypy | **FAILS**: in BG's family it is tautologically RH (self-adjointness / BG Cor 53; on-line converse by Thm 18) | row 12 |
| 10 | Winding of φ_θ | identity arg φ_θ − arg φ = −2 arg H₋ (PROVED) | **PARTIAL**: M_θ − M = O(1), location-blind; the Weyl-law form needs scattering theory for S̃_θ | Birman–Krein for S̃_θ |
| 11 | Multiplicity signature of off-line zeros | resonance counts per window, six models, Telperion off-line counts | **FAILS** to separate: the excess tracks non-isotypy, not off-line zeros (39/35/30 against off-line 13/3/11) | a weighting identity for φ_θ − φ = O((s−ρ₀)²), none known |
| 12 | Location-free eigenvectors | desk survey (12.1) | **OPEN** requirement, no candidate: the location-free ones lose positivity, the positive ones lose location-freedom | equivalent to (c) |
| 13 | Ramanujan for resonant states (R1.3) | Rankin–Selberg / Landau | **FAILS**: tautological, since the abscissa is 2 − β | — |
| 14 | Krein J from the arithmetic reflection s ↦ ½ − s̄ (R5.1) | Maass–Selberg form on resonant pairs | **FAILS** for the MS form (4β(1−β) ≤ 1, Telperion SOS); a genuine J is unconstructed | open, RH-strength |
| 15 | Second scale / Conrey–Iwaniec (C4) | CI direction and its reversal | **FAILS** for ζ-RH. **PARTIAL** non-RH: Siegel-zero route handed to X0 | X0 |
| 16 | Length-spectrum floor (C4) | kill the cuspidal spectrum (R4.1) | **FAILS**: reduces to row 2 | — |
| 17 | J ≠ 0 at on-line zeros | contour-quadrature J at 103 zeros | **WORKS** numerically (min \|J\| 0.0056, about 1800× the model error); not certified | an explicit tail ball, then a certificate |
| 18 | Non-arithmetic (G₅) calibration | derivation only (Hejhal's algorithm is out of scope) | **not computed**; the proved parts use no arithmetic, so they are RH-blind | Hejhal's algorithm, if the rules allow |
| 19 | Rev-1 errors found and corrected in this memo | (a) 32-digit-g1 Gram sign artifact (rev 2, Arb-withdrawn in round 3); (b) full-line contour crossing a mirror pole (round 4) | both corrected; the earlier outputs are marked superseded | — |

**Overall status.** The direction is closed as a sign source along every route tried. The precise residue is row 12: a positivity
that holds before the zeros' location is known.

## 12.3 Consolidated Telperion statement layer

This merges §7, §9.6 and §11.4 for the lead: leanlock build, then Comparator. Nothing was built here, and the `sorry`s are
placeholders. One fix against §11.4: `arg_mem_of_im_nonpos` was **false** for negative reals (arg = π). It is replaced by the
strict version `arg_mem_of_im_neg`. The real case, H₋ = J at on-line zeros, is handled separately in §10.2.

Telperion `prove` has already emitted kernel-shaped discharges, not built, for the core inequalities `S4LemmaEFactor`
(0 ≤ 4ac, underlying `reflect_dist_lt`) and `S4PartnerCS` (SOS 1 − 4b(1−b) = (1−2b)², underlying `partner_cs`).

```lean
import Mathlib

namespace DQ1.S4

/-! ### Lemma E (unitary axis = Euler edge), §2 -/

/-- E(i), one factor: reflecting w across Re = 1 moves it closer to every ρ with Re ρ < 1. -/
theorem reflect_dist_lt (ρ w : ℂ) (hρ : ρ.re < 1) (hw : 1 < w.re) :
    ‖ρ - (2 - (starRingEnd ℂ) w)‖ < ‖ρ - w‖ := by sorry

/-- E(i), finite-product form: contractivity of the reflected product. -/
theorem finite_contraction (Z : Finset ℂ) (hZ : Z.Nonempty) (h : ∀ ρ ∈ Z, ρ.re < 1)
    (w : ℂ) (hw : 1 < w.re) :
    ∏ ρ ∈ Z, ‖ρ - (2 - (starRingEnd ℂ) w)‖ < ∏ ρ ∈ Z, ‖ρ - w‖ := by sorry

/-- E(ii): each Poisson term of the time delay is positive. -/
theorem poisson_term_pos (β x : ℝ) (hβ : β < 1) :
    0 < (1 - β) / ((1 - β) ^ 2 + x ^ 2) := by sorry

/-! ### Lemma S (Sarnak's method is edge-confined), §2 -/

theorem sarnak_vacuous (σ T Y : ℝ) (hσ : σ < 1 / 2) (hT : 1 ≤ T) (hY : 0 ≤ Y) :
    0 ≤ (T ^ (2 * σ - 1) * 0 - T ^ (1 - 2 * σ) * Y) / (2 * σ - 1) := by sorry

/-! ### R1.1 (Pick depth), §6.1 -/

theorem pick_depth_finite (Z : Finset ℂ) (hZ : Z.Nonempty) (c : ℝ) (h : ∀ ρ ∈ Z, ρ.re ≤ c)
    (z : ℂ) (hz : c < z.re) : 0 < (∑ ρ ∈ Z, (z - ρ)⁻¹).re := by sorry

/-! ### Herglotz / finite-rank Krein obstruction (O2′), §6.2 -/

theorem herglotz_nonvanishing {n : ℕ} (μ t : Fin n → ℝ) (hμ : ∀ i, 0 < μ i) (hn : 0 < n)
    (lam : ℂ) (hl : lam.im ≠ 0) : (∑ i, (μ i : ℂ) / ((t i : ℂ) - lam)) ≠ 0 := by sorry

/-! ### R5.1 (partner Cauchy–Schwarz), §6.5; Telperion S4PartnerCS -/

theorem partner_cs (b : ℝ) : 4 * b * (1 - b) ≤ 1 ∧ (4 * b * (1 - b) = 1 ↔ b = 1 / 2) := by sorry

/-! ### §9: isotypy, the 94% barrier and the extra term -/

/-- 9.1: a single CM-point value is the average of its two class-group isotypic components. -/
theorem ep5_isotypic_split (Z₁ Z₂ : ℂ) : Z₁ = ((Z₁ + Z₂) + (Z₁ - Z₂)) / 2 := by sorry

/-- 9.2(a): arbitrarily large cut-offs a with cos(τ₀ log a + ψ₀) = 0. -/
theorem exists_cutoff (τ₀ ψ₀ A₀ : ℝ) (hτ : 0 < τ₀) :
    ∃ a : ℝ, A₀ < a ∧ Real.cos (τ₀ * Real.log a + ψ₀) = 0 := by sorry

/-- 9.2(b): the extra term of any recombination of functionals is rank one in the coefficients. -/
theorem extra_term_rank_one {m : ℕ} (c v u : Fin m → ℂ) :
    (∑ i, c i * v i) * (∑ j, c j * u j) = ∑ i, ∑ j, c i * c j * (v i * u j) := by sorry

/-! ### §10–11: φ_θ on the axis, coverage, exclusion -/

/-- 10.2 (corrected): a boundary value strictly in the lower half-plane has argument in (-π, 0). -/
theorem arg_mem_of_im_neg (z : ℂ) (hz : z.im < 0) :
    -Real.pi < Complex.arg z ∧ Complex.arg z < 0 := by sorry

/-- 10.1: the axis multiplier is unimodular: with Im H = -F/(4τ), H - F/(2iτ) = conj H. -/
theorem axis_multiplier_conj (J F τ : ℝ) (hτ : τ ≠ 0) :
    ((J : ℂ) - Complex.I * (F / (4 * τ))) - (F : ℂ) / (2 * Complex.I * τ) =
      (starRingEnd ℂ) ((J : ℂ) - Complex.I * (F / (4 * τ))) := by sorry

/-- 11.2: on-line coverage: a unit-modulus scattering coefficient admits arbitrarily large truncation heights. -/
theorem exists_truncation_height (c : ℂ) (hc : ‖c‖ = 1) (τ₀ A₀ : ℝ) (hτ : 0 < τ₀) :
    ∃ a : ℝ, A₀ < a ∧ 1 < a ∧ Complex.exp (2 * Complex.I * τ₀ * Real.log a) = -c := by sorry

/-- 11.2: elementary inequality q < 1 < a^(2β-1) (true as stated). NOT the right input for the off-line exclusion,
which is BG Cor 53 / self-adjointness, since |c_ρ| < 1 is not supplied by Lemma E (bb fix 2). -/
theorem no_truncation_offline (β a q : ℝ) (ha : 1 < a) (hβ : 1 / 2 < β) (hq : q < 1) :
    q ≠ a ^ (2 * β - 1) := by sorry

end DQ1.S4
```

**Certificates of other trust classes** (python-flint Arb, not the Lean kernel), all in `dq1/S4/`:

| File | What it certifies |
|---|---|
| `s4_winding.out` | ζ, fake and DH resonance-box counts |
| `s4_winding_ep5.out` | EP5's 3 off-line zeros; 0 for both isotypic components |
| `s4_arb_ldl.out` | Maass–Selberg Gram PD, 9/9 |
| `s4_phiT_winding.out` | discretised H_N resonance counts, 7 for ℚ(i) and 11 for EP5 (model-level) |
| `s4_phiT_counts2.out` | off-line zero counts per window for the three non-isotypic numerators |

Memo closed for bb review.

---

## Rev 5: bb corrections applied (REVIEW_S4.md, md5 03103ace)

The pre-edit copy is `memo_pre_bbfix.md` (md5 6131913d426360a703370de882c05118). bb's verdict: all 7 items PASS, with four
corrections, all applied in place:

1. **Lemma E, converse.** The "only if" now carries a non-degeneracy hypothesis: ρ₀ − 1 must not also be a zero of at least the
   same order. Only the "if" direction is used anywhere.
2. **§11.2 off-line exclusion.** The argument "\|c_ρ\| < 1 by Lemma E(i)" is withdrawn, since it conflated c = φ with
   S = φ(s−1)/s. It is replaced by self-adjointness and BG Cor 53. The conclusion is unchanged. Also updated: §12.1, §12.2 row 9,
   and the Lean docstrings.
3. **Extra FE term.** The scope is stated as **linear** recombinations only, and the term is cited as BG Cor 52's own,
   θE_{1−w}θE_w/(2(1−2w)). Also updated: §9.2(b), §9.7 and §12.2 row 8.
4. **Connes.** Thm 5 (p.42) is the positive-characteristic case. The number-field claim is cited as p.3 and p.47 together with
   Weil's criterion. Also updated: L3, the §6.5 table and §12.1.

**KT candidate:** bb's §1.3 test form is adopted in §2, marked as a candidate, with numbering left to the user.
