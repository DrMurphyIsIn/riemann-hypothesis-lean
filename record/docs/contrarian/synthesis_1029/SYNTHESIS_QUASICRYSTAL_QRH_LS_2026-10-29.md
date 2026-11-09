# Dyson's quasicrystal and the new half-plane results: a synthesis

*Contrarian session, 2026-10-29. Sources:*
- *the Arda paper "Toward Dyson's Quasicrystal" (`paper/sections/05-rh.tex` at origin/main af4fde8);*
- *the Registry Explorer;*
- *the dBN island (`DrMurphyIsIn/qrh-debruijn-newman` afd94c7);*
- *this session's Lean checks of 26–29 Oct.*

*Labels:*
- *KERNEL: a Lean theorem, with the checks run stated.*
- *READ: read at source.*
- *CLASSICAL / FROM MEMORY: standard mathematics not re-checked here.*
- *HEURISTIC: a structural observation, not a theorem.*

*`conjecture1_proved = False`. Nothing below bears on RH itself.*

---

## 0. The claim of this synthesis, in one paragraph

The paper's reverse program ends in a conservation-of-difficulty map:
- positivity, multiplicativity, density and the defect arithmetic are unconditional;
- "RH-hardness concentrates in exactly one clause—FQ-grade temperedness of the dual comb" (05-rh.tex l.716–721, READ).

The October results change the status of that clause. A zero-free half-plane Re s > θ is *exactly* a quantified, exponent-α version of the same clause, with α = θ − ½. The program's own Lean code already reads α in two further ways:
- the spectral strip of H₀;
- the de Bruijn–Newman heat time 2α².

So the new results do not sit beside the quasicrystal picture. They are the first unconditional, machine-checked rungs *on the one clause the paper says carries all of RH*:
- OpenAI's 7/8 gives α = 3/8.
- Liu refines it to α ≈ 0.374957.
- Cureton–Thorner over ℚ gives α = 15/32, with no openai/math code in its closure.

OpenAI's Landau–Siegel theorem is the family-uniform, twisted version of the same story. In diffraction language, it says the χ-twisted prime comb cannot be phase-locked.

## 1. One parameter, three faces

Fix θ ∈ [½, 1) and set α = θ − ½. The following are one statement, read three ways.

| Face | Statement at parameter α | Status at α = 3/8 (OAI) | Status at α = 15/32 (CT@ℚ) |
|---|---|---|---|
| **Half-plane** | ζ(s) ≠ 0 for Re s > ½ + α | KERNEL (see below) | KERNEL (see below) |
| **Spectral strip** | every zero z of H₀ has \|Im z\| ≤ 2α | KERNEL, given the half-plane: `dbn_H0_im_sq_le_of_qrh` | same lemma, generic θ: `H0_im_sq_le_of_zeta_halfplane` |
| **Heat time** | every zero of H_t is real for t ≥ 2α², i.e. Λ ≤ 2α² | KERNEL: Λ ≤ 9/32, and Λ ≤ 0.2811857 via Liu (two kernels, per README and explorer) | **available by composition**: Λ ≤ 225/512 ≈ 0.4395, with no OAI in the closure (P2) |
| **Comb temperedness** | ψ(x) = x + O_ε(x^{½+α+ε}). In u = log x: the normalized comb Σ Λ(n)n^{−½}δ_{log n} differs from its mean by O(e^{(α+ε)u}) | CLASSICAL (Landau/Ingham), not in our kernel | same |

Kernel status of the half-plane face:
- At α = 3/8 (OAI): OpenAI's 7/8. Two kernels have checked it: via the CN1 Comparator in our tenth-discriminant repo, and via the dBN judge.
- At α = 15/32 (CT@ℚ): `CTRat.riemannZeta_ne_zero_of_thirtyone_div_thirtytwo_lt_re`.
  - Axioms: the standard 3.
  - Cureton–Thorner's `main` passed `lake comparator --paranoid`, accepted by lean4lean, nanoda, con-leche, con-ron and Lean's kernel.
  - The ℚ reduction was audited by bb, with tamper controls.
  - The closure contains no openai/math module.

Reading the table:
- **RH is α = 0 on every face:** a half-plane at ½, a spectral strip of width 0 (real spectrum, which is Dyson's quasicrystal proper), heat time 0 (Λ ≤ 0, so Λ = 0 by Newman/Rodgers–Tao, which is KERNEL on the dBN island), and a tempered comb.
- **The trivial rung is α = ½** (θ = 1): de Bruijn's Λ ≤ ½, and an e^{u/2}-tempered comb, which is only PNT-strength.
- **The heat flow is the strip-shrinking operator.** The island's `dbn_debruijn_parametric` (KERNEL, READ) says: if every zero of H_{t₀} has (Im z)² ≤ Y, then every zero of H_t has (Im z)² ≤ max(Y − 2(t − t₀), 0).
  - So a half-plane hands the heat flow a strip of width 2α.
  - The flow collapses it onto the real line, a genuine real-supported point set, at time 2α².
  - **In Dyson's terms: ζ's zero set is a backward heat deformation, of time at most 2α², of a point set with real support** (HEURISTIC phrasing of KERNEL content).
- **The comb face is the one face not yet in our kernel.** It is the face the paper names as the location of RH-hardness. Closing it is proposal P3.

## 2. The Euler-product clause: what the new proofs use, and why DH must break them

The falsification harness (05-rh.tex l.703–708, READ) isolated **weight positivity, i.e. the Euler product**, as the clause that kills Davenport–Heilbronn while ζ's unconditional clauses pass. DH's certified inventory (Arb class, segment method) has off-line zeros at real parts ≈ 0.60, 0.8085 and 0.8695 below height 300. DH also has zeros with Re s > 1 (CLASSICAL). So DH violates **every** half-plane θ < 1, and any proof of a half-plane must use a clause DH lacks.

Both new proofs do, and the step can be located. This comes from my line-by-line read and bb's of the 9-page Landau–Siegel paper (READ). The 7/8 paper I only skimmed (READ, partial).

- **Landau–Siegel, Lemma 2 (prime bias).**
  - The engine is the nonnegative series −ζ′/ζ(s) − L′/L(s,χ) = Σ Λ(n)(1+χ(n))n^{−s} ≥ 0.
  - That positivity exists only because ζ·L(·,χ) is the Dedekind zeta of ℚ(√d), an Euler product.
  - DH has no such factorization.
- **Landau–Siegel, Lemma 7 (Frobenius divisibility).** θ^p ≡ σ(θ) or στ(θ) (mod pR) for inert p. This is χ(p) read as a Frobenius class in a Galois extension, the strongest form of multiplicativity. DH's coefficients are not a character.
- **The 11/12 argument, Step 3 (Gauss–Jacobi absorption)** (the 11/12 paper's outline, READ; the 7/8 paper's Part I proves the same 11/12 bound). μ(n)γ₋₁(n) = χ_n(−1)G(n)⁻¹α(n)γ₂(n). The Möbius function is eaten by the multiplicativity of sextic Gauss sums (Hasse–Davenport type). With no Euler product there is no Möbius inversion of this shape.

**The diffraction form of the clause** (HEURISTIC bridge to KERNEL content):
- Telperion's *leakage dictionary* (explorer, READ) formalizes that complete multiplicativity forces **zero Bragg amplitude at composite frequencies**: the peaks of −ζ′/ζ sit only at m·log p.
- DH's log-derivative coefficients are not supported on prime powers, so its diffraction pattern has **composite Bragg leakage**.

So the harness's verdict now has a proof-theoretic counterpart: *the visible signature "no composite Bragg leakage" is the property both half-plane proofs consume.* Proposal P4 turns this into an instrument.

A further observation on the heat flow (HEURISTIC). H_t for t > 0 is not an L-function. The Gaussian multiplier destroys the Euler product. So along the dBN flow the two clauses trade:
- at t = 0, multiplicativity holds and reality is the open problem;
- at t ≥ Λ, reality holds and multiplicativity is gone.

The flow is a one-parameter picture of the paper's conservation of difficulty. The half-plane results bound *how far* along this trade one must travel: at most 0.2811857.

## 3. Landau–Siegel in diffraction language: no phase-locking of the twisted comb

For a real primitive χ mod q, the twisted comb Σ χ(n)Λ(n)n^{−½}δ_{log n} carries a sign χ(p) = ±1 on each Bragg peak at log p.

- **Lemma 2 (READ) says a Siegel zero is a phase-lock.** If (1−β)log q = δ → 0, then the split-prime mass Σ_{p≤X, χ(p)=+1} (log p)/p is ≪ log q + δ(log X)²/log q. So up to X = q^{A}, essentially *every* twisted peak has sign −1. A Siegel zero is a coherent anti-phase of the twisted diffraction pattern over a window of log-primes of length ≍ A·log q.
- **The 9-page proof's mechanism is integrality versus phase-locking.**
  - An interpolation determinant Δ ∈ ℤ[√d, √2] has norm a nonzero integer.
  - Each phase-locked prime p contributes divisibility p^{Σ⌊α₁/p⌋}. Frobenius lands in the two retained conjugates {σ, στ}.
  - Hadamard's bound caps the size.
  - Calibration (mine and bb's, by hand): unlocked phases supply ½ of the log-mass (¾ if the split primes with Frobenius = id are counted), against a threshold of ¾. Locked phases supply 1. So locking is impossible: 1 ≤ 13/16 + 1/16.
- **This is the family face of §1.** The classical obstruction to *uniform* bounds across the family {L(s,χ)} was exactly the possible phase-lock of one exceptional comb. Fixed half-planes rule out a uniform region, and the LS theorem rules out the lock directly. CT's Hecke corollary gives the same α = 15/32 uniformly over every Dedekind and finite-order Hecke comb.
  - For the reverse program, which needs a classification *across a family*, this is the first family-uniform tempered bound in the kernel.
- **Effectivity, carried as a caveat:**
  - The LS write-up is by contradiction along a sequence. All its constants look explicit; bb's note gives H ≥ 86,713,344 for S₂/S₁ ≤ 1/12.
  - The 7/8 theorem already implies the LS statement with the explicit c = (log 3)/8, since 1 − β ≥ 1/8.
  - The arithmetic payoff, effective class-number bounds and the tenth discriminant, lives in Q78 and T-565 and is not re-litigated here. Per bb's U3, per-conductor computations do not count toward T-565.

## 4. What changes in the paper (honesty edits, no new mathematics)

The paper's title and abstract headline "an Effective Zero-Free Region" are now dominated:

| Region | Zero-free width at height \|t\| | Status |
|---|---|---|
| paper's dVP, `riemannZeta_ne_zero_region` | ≤ (1/1792)/log\|t\| ≤ 4.5·10⁻⁴ at \|t\| = 55/16, decreasing | KERNEL, Mathlib-only closure |
| CT@ℚ | 1/32 = 0.03125, every height | KERNEL, 5 kernels, no OAI in closure |
| OAI | 1/8 = 0.125, every height | KERNEL, 2 kernels |

The paper's region lies strictly inside both half-planes at every height. What it keeps is real but different:
- a **small trust base**: Mathlib only, against 757k lines (CT) or 487k lines (OAI DirichletL);
- a self-contained proof with an explicit constant.

Suggested edits. These are wording only, for the operator to place; this session pushes nothing.
1. **Title / abstract / 01-intro l.40 / 09-conclusion l.8.** Re-scope "an effective zero-free region" to "a Mathlib-only effective de la Vallée-Poussin region". Add one sentence: *"Stronger fixed half-planes are now machine-checked by others—Re s > 7/8 (OpenAI) and, with an import closure free of OpenAI's code, Re s > 31/32 (Cureton–Thorner at K = ℚ)—and strictly contain this region; ours is retained for its trust base."*
2. **05-rh.tex §"The honest comparison"** (l.56–103). Add a third register after "Vinogradov–Korobov is stronger still": the fixed half-planes, with the table above.
3. **05-rh.tex §"Directions"** (l.851). The axis "a zero-free half-strip reaching Re = ½" now has machine-checked rungs at 7/8, 0.874957 and 31/32, and a documented ceiling for OpenAI's method (explorer: 7/8 is a two-sided vertex; Liu's 0.874957 is the optimum at κ = ¾). Say so, and keep the honesty theorem intact: the rungs do not change the cardinality of the quantifier.
4. **05-rh.tex §"reverse program"** (l.716–721). Restate the conservation-of-difficulty sentence with the α-ladder of §1. Use "temperedness exponent α ∈ [0, ½], proved unconditionally at α = 3/8 (and 15/32 independently); RH is α = 0", in place of an all-or-nothing clause.
5. **Explorer.** The θ-slider note says "Only θ = 1 and θ = 7/8 are kernel-checked half-planes in this registry". Add θ = 31/32, with the independence caveat in §6.

## 5. Proposals, ranked by value per effort

| # | Work | Effort | Value |
|---|---|---|---|
| **P1** | The honesty edits of §4 | small, wording | keeps the paper's headline truthful |
| **P2** | **An OAI-free Λ ≤ 225/512 in Lean**: compose `CTRatZeta` with the island's parametric `dbn_real_zeros_of_zeta_halfplane (31/32)`. That theorem imports only Mathlib (READ: `DBNZeroFreeHalfplane.lean`). It needs the DBN island ported to CT's pins (Lean v4.35.0-rc3, Mathlib 0493595). Then Comparator with nanoda. | a few hours (port, then one-line composition) | a second, closure-independent witness that Λ < ½ |
| **P3** | **The comb face in the kernel**: from the hypothesis "ζ ≠ 0 on Re s > θ", derive ψ(x) − x = O_ε(x^{θ+ε}) via the existing explicit-formula nodes (`MM_bragg_bridge`, `RH_limit_explicit_formula`) or PNT+/StrongPNT Perron machinery | days | closes the triangle: every face of §1 in the kernel, at α = 3/8 and 15/32; the first kernel statement that the dual comb is e^{(3/8+ε)u}-tempered |
| **P4** | **A proof-level DH negative control**: for each half-plane proof (LS paper; 7/8 Step 3; CT's corresponding step), record the first lemma that fails when ζ·L is replaced by DH, and enter it in the falsification harness beside the leakage dictionary | small for LS (two lemmas, §2); moderate for 7/8 and CT | confirms at proof level the harness's Euler-product verdict; a new negative-control class for Telperion |
| **P5** | **Phase-lock certificates**: a Telperion emitter certifying, per conductor q, a lower bound on the split-prime mass Σ_{p≤X, χ(p)=1}(log p)/p (the Lemma 2 statistic). With an explicit LS constant it would be a per-q effective exclusion. | moderate | an instrument in the twisted diffraction picture; *does not count* toward T-565 (U3) |
| **P6** | **Open question**: for t ≥ Λ the zeros of H_t are real. Is their counting measure a Fourier quasicrystal (Kurasov–Sarnak / Olevskii–Ulanovskii sense)? If not, which FQ axiom fails, and is it the multiplicativity lost under the flow (§2)? | research | locates exactly where the heat-flow route and the FQ-classification route diverge |

My recommendation:
- Do **P1** now. It is the only correction of an overstatement.
- Take **P2** next. It is cheap and mechanical, and I can do it in this container on request; the CT build is already here.
- Pick between **P3** (mathematical substance) and **P4** (instrument), depending on whether the paper or Telperion is the priority.

## 6. Caveats carried

- **OpenAI's papers are unrefereed.** Human verification is reported pending (SNIPPET, Quanta 19 Oct). The catalogue withdrew 3 papers on 7 Oct (READ, history.md). The *statements* used above are the kernel-checked Lean statements, whose fidelity to Mathlib's definitions bb audited. No paper-level claim is relied on beyond them.
- **Trust base.**
  - The OAI SiegelZeros check passed a 318/318 leanchecker replay plus a nanoda Comparator run. It still relies on OAI's 34k-line PNT+ patch, and its Comparator no-prior-compile assumption does not hold.
  - The CT check has the same pre-build caveat, mitigated by bb's lakefile/IO read.
- **Independence.** CT@ℚ's closure has no openai/math module, but 69 of CT's 3,867 files are adapted from openai/math code (large sieve, harmonic analysis, theta). It is independent as a formal witness, not as a mathematical method. Given formal verification, correctness depends only on the kernel, Mathlib's definitions and statement fidelity. Method-sharing bears on insight, not on correctness.
- **Classical inputs not in our kernel.** The equivalence half-plane ⇔ ψ-error exponent (§1, comb face) and the DH zeros with Re s > 1 are CLASSICAL. The heat-flow/FQ statements in §1–2 marked HEURISTIC are interpretations, not theorems.
- **Liu** is kernel-checked per the explorer and README (Λ ≤ 0.2811857, two kernels). I did not re-run that check this session. **Collet's** 0.874861 is CITED-SECOND only (from a Palomar record's source list); its Lean status is unknown to me.

---

**Erratum (2026-11-08, appended; the text above is unchanged).** The auditor's release-sample review (S121, S122) found the "rungs"
framing reads as progress toward RH, against this document's own line 15.
- **Line 29** should read: the fixed half-plane results are unconditional, machine-checked values of α (3/8 from OpenAI's 7/8,
  15/32 from 31/32) for that clause. They do not approach α = 0, and they have no bearing on RH. OpenAI's 7/8 is a Lean theorem;
  its manuscript is not refereed.
- **Line 123** should read: the fixed half-planes Re s > 7/8, 0.874957 and 31/32 are machine-checked; none approaches Re s = ½.
