# SEARCH-2 / M1 `mult-positivity`: verdict NO

conjecture1_proved = False. This is same-session AI work and has not been reviewed.

1. **The idea.** Positive-definiteness (PD) and infinite divisibility (ID) are closed under products and limits, so they might separate ζ (one Euler product) from EP5 and DH (sums of Euler products). Seven candidates C1–C7 were tested against gates (a), (b), (c) and G5.
2. **Where product-closure is real, FK5 passes.** It holds only for σ > 1: ID ⇔ the log-coefficients are ≥ 0, i.e. a positive Euler product. FK1, FK4, FK5 and FK5m all pass that test (COMPUTED), so it dies at gate (c).
3. **In the strip ID fails for ζ itself.** Its Lévy measure becomes signed (PROVED under RH; COMPUTED: f^0.05 is not PD at σ = 0.6, 0.75, 0.9), and 0/61 true curves pass. This dies at gate (a).
4. **The PD statements that do hold in the strip are blind to zeros.** C2 (the Müntz kernel of Λ) and C7 (Pólya's / Nakamura's Φ for ξ) are positivity of a theta kernel. The fakes EPQ2 (off-line zero 0.86239 + 41.76697i) and DH pass both (COMPUTED). The FF analogues reduce to a ≤ 2 and a ≤ 0, which reject true curves.
5. **The known RH-equivalent ID statements are collapses.** Nakamura 2015 (pretended-ID) and Nakamura–Suzuki 2023 (ID of exp g_ζ) are CITED-READ. In both the Lévy measure lives on the zeros, not the primes. g_ζ ≤ 0 is Weil positivity for the test functions 1_[0,t] (PROVED, one line), and it reaches RH through Landau's lemma, which is the B2 mechanism.
6. **The precise failure point.** The Euler-product Lévy measure N_σ = Σ p^{-kσ}/k δ_{k log p} has ∫min(1,v²)dN_σ = ∞ for σ ≤ 1. Partial products tend to 1_{x=0}, so Lévy continuity breaks at σ = 1. Crossing the pole means subtracting li (q^m in FF), which leaves the PD cone. After that RH is a size condition on x^{-σ}d(Π − li), not a sign.

Scripts: `s1_kernels.py`, `s1b_toeplitz_and_epq2.py`, `s2_ff.py`, `s3_nf_id.py` (outputs in `out/`). The papers I read are in `refs/`.

---

## 1. Literature (task 1)

**What I read.** I read both papers in full: `refs/nakamura_1504.03438.txt` and `refs/nakamura_suzuki_2306.08317.txt`. Other sources are quoted from them, as labelled below.

- **Khinchine; Gnedenko–Kolmogorov p. 75** (CITED-READ, as Nakamura 2015 (1.4) quotes them). For σ > 1, Z_σ(t) = ζ(σ − it)/ζ(σ) is an ID characteristic function. It is compound Poisson, with Lévy measure N_σ = Σ_p Σ_r p^{-rσ}/r · δ_{r log p}.
- **Lin–Hu 2001, Bernoulli 7, Thm 2** (CITED-READ, as Nakamura–Suzuki 2023 §1 quotes it; I did not read the original). The same holds for Σ c(n) n^{-s} with c completely multiplicative and nonnegative.
- **Aoyama–Nakamura, Remark 1.13** (CITED-READ, via Nakamura 2015 §1.1). Z_σ is not a characteristic function for any 1/2 ≤ σ ≤ 1.
- **Nakamura [9]** (CITED-READ, via Nakamura 2015). ζ(σ − it)/(σ − it), normalised, is a characteristic function for every 0 < σ ≠ 1.
- **Nakamura 2015, Bernoulli 21, Thm 1.1** (CITED-READ). Ξ_σ(t) = ξ(σ − it)/ξ(σ) is a characteristic function for every real σ.
  - The proof is Patterson's kernel f(x) = 2π(2πx⁴ − 3x²)e^{−πx²} > 0 for x ≥ 1. That is Pólya's Φ > 0.
  - The real σ enters only as an exponential tilt of the density, so the statement contains no information about zeros.
- **Nakamura 2015, Thm 1.2** (CITED-READ). RH holds iff Ξ_σ is "pretended-ID" for every 1/2 < σ < 1.
  - "Pretended-ID" means the Lévy–Khinchin form with a *signed* ν and no integrability condition.
  - The direction "pretended-ID ⇒ RH" is only the remark that exp ≠ 0. The statement is a restatement of nonvanishing.
  - Under RH, ν_σ(dx) = −Σ_γ 2cos(γx) x^{-1} e^{-(σ−1/2)x} dx. This is a measure on the zeros, and it is signed.
- **Nakamura 2015, Thm 1.4** (CITED-READ). For σ > 1, Ξ_σ is quasi-ID but not ID.
  - The Γ and s(s − 1) factors contribute the negative density −(1 + e^x)/(x e^{σx}).
  - I re-derived this independently before reading it.
- **Nakamura–Suzuki 2023, arXiv 2306.08317, Thm 1.1** (CITED-READ, full proof read). RH holds iff exp(g_ζ(t)) is an ID characteristic function.
  - g_ζ is Suzuki's screw function: an explicit prime sum plus Γ terms.
  - Under RH it equals Σ_γ m_γ (e^{-iγt} − 1)/γ², with Lévy measure Σ m_γ γ^{-2} δ_{-γ} (Thm 1.2), which again lives on the zeros.
  - Their proof of "ID ⇒ RH" uses only g_ζ ≤ 0 (because |μ̂| ≤ 1). It then applies Widder's Thm 5b, which is Landau's lemma: a one-signed function has a singularity of its Laplace transform at the real point of the abscissa.
- **Schoenberg 1951, Pólya frequency functions** (UNVERIFIED: from memory plus a search snippet; I did not read the original). Ψ is in the Laguerre–Pólya class with Ψ(0) > 0 iff 1/Ψ is the bilateral Laplace transform of a PF∞ function.
  - So "Ξ ∈ LP ⇔ RH" is a total-positivity statement.
  - Its product structure is Hadamard's product over the zeros (each factor (1 − s²/γ²)^{-1} is the transform of a PF∞ density (γ/2)e^{-γ|x|}). It is not Euler's product.

**Observation on Nakamura–Suzuki (PROVED, elementary).** Under RH,
−2g_ζ(t) = Σ_γ m_γ |e^{iγt} − 1|²/γ² = Σ_γ m_γ |ĥ_t(γ)|², with h_t = 1_[0,t].

- So "g_ζ ≤ 0 for all t" is Weil's positivity W(h_t ∗ h̃_t) ≥ 0 on the one-parameter family of triangle test functions.
- Unconditionally, g_ζ is the explicit-formula prime side of exactly that functional.
- So the RH-equivalent ID statement is Weil positivity (amended G1 collapse), and it reaches RH through Landau's lemma. That is the B2 (Fesenko–Suzuki) mechanism, which is already dead.

**Answer to task 1.** All of the following are PD statements in the strip that are known to be RH-equivalent:

- Nakamura's pretended-ID;
- Nakamura–Suzuki's ID;
- Schoenberg's PF∞.

In every one, the multiplicative or ID structure is indexed by the **zeros**: the Hadamard product, or a Lévy measure on γ. None is indexed by the primes. No RH-equivalent PD statement built on the Euler product is known. §3 explains why none can exist in the obvious form.

## 2. The candidates and the early kills (task 3)

Conventions. Λ is the Γ-completed function and ξ = s(s − 1)Λ. Write Λ(1/2 + ix) = ∫ k(u) e^{ixu} du (k real and even).

- Then Λ(σ + ix) = ∫ k(u) e^{(σ−1/2)u} e^{ixu} du for every σ. By Bochner's theorem and uniqueness of the Fourier transform:
  - **C2:** ±Λ(σ+ix)/Λ(σ) is a characteristic function ⇔ k is one-signed. This holds for one σ iff it holds for all σ (PROVED).
  - **C7:** the same for ξ ⇔ Φ := k″ − k/4 ≥ 0 (PROVED; the factor s(s − 1) = −(1/4 + x²) acts as D² − 1/4 on the kernel).
- In FF, T = q^{-s} and Z(q^{-σ-ix}) is periodic in x, with the Laurent coefficients on |T| = q^{-σ} as its Fourier coefficients.
  - The exact image of D² − 1/4 is multiplication by (1 − T)(1 − qT), i.e. the second difference c_j − (q+1)c_{j−1} + q c_{j−2}.
  - So the "ξ" of a curve is P(T) itself (PROVED).

The two-curve gate already lists EP5. I add **EPQ2** = the Epstein zeta of 2m² + 2mn + 3n², which equals ζL(χ₋₂₀) − L(χ₋₄)L(χ₅).

- EPQ2 has the same functional equation and an off-line zero at **0.862385514878 + 41.7669732591i**, with |Z| = 2e−22. A second one is at 0.83666 + 56.18315i (COMPUTED, `s1b`, mpmath findroot at dps 20).
- ζ_K for K = Q(√−5) is (EP5 + EPQ2)/2 and is the true Euler product.

| | Candidate statement P | ζ | EP5 | EPQ2 | DH | FF: true curves pass / fakes passing | Verdict |
|---|---|---|---|---|---|---|---|
| C1 | ID for σ > 1 (log-coefficients ≥ 0; positive Euler product; tensor-product PD on T^∞) | pass (PROVED) | **fail**, b(36) = −2 (COMPUTED) | n/a | fail, not even PD (a(3) < 0) | 61/61 / **FK1, FK4, FK5, FK5m** (COMPUTED) | **(c) KILL**; also lives in σ > 1, so RH-blind; G5: fails for every true L(χ) |
| C5 | PD on the Bohr torus T^∞ (Bohr lift, Bagchi model) ⇔ a(n) ≥ 0 | pass | **pass** | pass | fail | (= coefficient positivity) | **(b) KILL** by EP5; G5: complex twists rotate the torus and destroy it (twist-blind, as LY-1 found) |
| C2 | ±Λ(σ+ix) PD in the strip ⇔ Müntz kernel one-signed | pass (PROVED: θ₃(y) < 1 + y^{-1/2}, Euler–Maclaurin) | **pass** | **pass** | **pass** | 45/61; elliptic ⇔ a ≤ 2 / **FK1, FK5m** | **(b) KILL** by EP5, EPQ2 and DH; (c) KILL both ways |
| C7 | ξ(σ+ix)/ξ(σ) PD ⇔ Φ ≥ 0 (Pólya; Nakamura Thm 1.1) | pass (CITED-READ + COMPUTED) | **fail**: Φ(0) < 0, Toeplitz min eig −4.26 | **pass** | **pass** | 33/61; elliptic ⇔ a ≤ 0 / **FK1, FK5m** | **(b) KILL** by EPQ2 and DH; (c) KILL both ways |
| C3 | Λ(σ+ix)/Λ(σ) ID for some σ ∈ (1/2, 1) | **fail** (PROVED under RH; COMPUTED) | – | – | – | **0/61** | **(a) KILL**: false for ζ |
| C4 | pretended-ID (Nakamura) / ID of exp g_ζ (Nakamura–Suzuki) / PF∞ of 1/Ξ (Schoenberg) | ⇔ RH | fail | fail | fail | true curves pass (⇔ RH), FK5 fails | **G1 collapse**: Weil positivity on 1_[0,t] plus Landau; product over zeros |
| C6 | Lévy-continuity limit of the PD partial Euler products | breaks at σ = 1 | | | | | the precise failure point, §3 |

Notes on the computations:

- **C2 and C7, number field** (`out/s1_kernels.txt`). Kernels were scanned on u ∈ [−4, 4]. For the entire L-functions, u ≥ −0.5 was used together with the functional equation, and evenness was checked to 1e−16.
  - The Epstein Φ was computed in closed form, Φ = e^{u/2} Σ' e^{-w}(w² − 2w) with w = πQ(v)e^u/√5, and cross-checked by finite differences (5 digits).
  - For EP5 the vector (±1, 0) has w = π/√5 < 2, so its term is negative. That gives Φ_EP5(0) ≈ −0.150 and sign changes at u ≈ ±0.30.
  - EPQ2's shortest vector has Q = 2, so w = 2π/√5 > 2, and Φ > 0. ζ_K is the average and is positive.
  - So C7 measures **short vectors of the lattice**, not the Euler product. One fake fails it and the other passes.
- **Independent Toeplitz check from L-values** (`out/s1b`; no theta code). min eig of [Ξ(x_i − x_j)/Ξ(0)] on a 240-point grid:
  - ζ, ζ_K, EPQ2 and DH: ≥ −8e−15;
  - EP5: −4.26.
- **C3** (`out/s3`). f^t was tested with 400-point Toeplitz matrices, using the continuous branch of log f.
  - f itself is PD (C2).
  - f^0.05 has min eig −1.04, −0.80 and −0.60 at σ = 0.6, 0.75 and 0.9.
  - Every finite section of a PD function is PSD, so truncation cannot cause this. f is not ID.
- **FF** (`out/s2_ff.txt`). The test set was:
  - every elliptic curve over F_p for p ≤ 13 (that every a with |a| ≤ 2√p occurs is Deuring's theorem: UNVERIFIED, from memory);
  - G2_F5;
  - FK1–FK5 from `twoleg/B/common_ff.py`;
  - FK5m = 1 + 5T + 5T² (FK5 reflected, defined here).
- **C2 and C7 for elliptic curves** (PROVED). The only constraints are c₀ = (2 − a)/q ≥ 0 for C2 and −a ≥ 0 for C7.
  - These are point-count conditions, N₁ ≥ q − 1 and N₁ ≥ q + 1.
  - So true curves with large a fail them, and the fakes with negative a (FK1, FK5m) pass.

## 3. The obstruction, and exactly where the limit breaks (tasks 2 and 4)

Write ψ_σ(x) = log ζ(σ+ix)/ζ(σ) = ∫(e^{ixv} − 1) dN_σ(v).

1. **Products and limits do give ID, but only for σ > 1** (PROVED, classical). Each local factor is the characteristic function of a geometric law and is ID. Finite products are ID, and the limit is ID by Lévy continuity, because ∫min(1, v²) dN_σ = Σ_{p,k} p^{-kσ}/k < ∞ ⇔ σ > 1.

2. **For σ ≤ 1 the limit escapes** (PROVED and COMPUTED).
   - |f_N(x)| = ∏_{p≤N} |1 − p^{-σ}|/|1 − p^{-σ-ix}| → 0 for every x ≠ 0, because Re ψ = −Σ p^{-σ}(1 − cos(x log p)) + O(1) → −∞.
   - At σ = 3/4 and x = 1, |f_N| = 1.4e−2, 6e−4 and 8e−11 for N = 10², 10⁴ and 10⁷.
   - The limit 1_{x=0} is discontinuous at 0. The Lévy measures are not tight (Lévy mass Σ_{p≤N} p^{-3/4} = 4.7, 9.8 and 20.7 for N = 10³, 10⁵ and 10⁷).
   - This is the first point of failure. Positivity survives every finite stage; **mass escapes to v = ∞**, meaning large primes.

3. **The repairs.**
   - **The only repair that reaches the strip is analytic continuation past the pole.**
     - On the PD side, the factor (s − 1) is the *reciprocal* of the characteristic function of an Exp(σ − 1) law. Multiplying by it subtracts e^{(1−σ)w}/w dw, which is the li density.
     - The continued "Lévy measure" of Λ for 1/2 < σ < 1 is
       e^{-σw}/(w(1 − e^{-2w})) dw + Σ_{p^k} p^{-kσ}/k δ_{k log p} − e^{(1−σ)w}/w dw,
       i.e. Γ_R + primes − li (PROVED under RH; the object is a tempered distribution).
     - Its continuous part is negative exactly for w > log((1+√5)/2) = 0.4812. The interval (0.4812, log 2) contains no prime power, so the measure is negative there.
     - Hence Λ is not ID in the strip. This is a sign defect, not a size defect, and it happens for **every** true zeta in FF as well (C3: 0/61).
   - **What remains is not a sign.** RH ⇔ the signed object x^{-σ}d(Π − li) is a convergent tempered measure for every σ > 1/2 ⇔ Π − li = O(x^{1/2+ε}). That is a growth condition. Positivity in the sense of Schur, Bochner or Lévy–Khinchin has nothing to act on.
   - **Γ_R completion** adds a positive density on the same side. It wins near w = 0 and loses for w > 0.48, as above. So completion makes Λ **PD** (C2, via θ₃(y) < 1 + y^{-1/2}) but not ID.
   - **The PD it does give is the theta kernel's sign**, which Bochner's theorem reads off the Fourier transform. It is blind to complex zeros and excludes only real ones. EPQ2 and DH pass it.
   - **Heat / de Bruijn–Newman damping** multiplies Φ by e^{tu²}, which preserves Φ's sign for every t. That is C7 again: zero-blind. Pushing it to Λ_dBN ≤ 0 is the dead dbn route.
   - **Mollification** would multiply by a Dirichlet polynomial with Möbius-signed coefficients. That is not PD, and it destroys product-closure.
   - **Bohr–Jessen / Bagchi limits in distribution.**
     - On T^∞ the random Euler product converges almost surely for σ > 1/2 (Kolmogorov's three-series theorem, needing only Σ p^{-2σ} < ∞; CITED from memory, UNVERIFIED).
     - As a function on T^∞ it is PD with Fourier coefficients n^{-σ} ≥ 0.
     - But so is EP5's Bohr lift (C5). Its tensor-product (ID) form is C1, which FK5 passes.
     - ζ on the Kronecker line is not a limit point of the model, so the value-distribution side carries no positivity. The RH-equivalent statement on that side, Bagchi's strong recurrence, is itself a reformulation.
   - **G5 twist check.**
     - True L(s, χ) has signed coefficients, so C1 and C5 fail for every nontrivial twist.
     - For complex χ, Λ(1/2 + ix) is not real, so C2 and C7 also fail for genuine L-functions.
     - So none of the candidates is a property of the L-function class. They are at best properties of zeta functions with nonnegative coefficients.

4. **Answer to task 4: where would a structural proof break?** A proof by "Schur product + limit" would need a PD or ID factorisation of Λ(σ + ix) in 1/2 < σ < 1 into local pieces. Three things block it:
   - The local pieces are PD, but their product does not converge (step 2).
   - The renormalised product has a signed Lévy measure (step 3), and it is signed for true curves too.
   - The only RH-equivalent ID structure (C4) factors over zeros, not primes, and is Weil positivity on 1_[0,t].

   The Euler product feeds positivity only into the region σ > 1, where FK5 has it too. The asymmetry the lead proposed is real: ζ is product-closed and EP5 is not, and C1 detects that. But in the function field, products alone cannot force RH, and FK5 is a product.

## Verdict: NO

**Where it fails.**

- **Gate (c) at C1.** The PD/ID property that comes from product-closure holds exactly where Σ_p p^{-σ} < ∞, i.e. σ > 1. In FF it is "N_m ≥ 0" (a positive Euler product), and FK1, FK4, FK5 and FK5m satisfy it.
- **Gate (a) at C3.** Extending past the pole at s = 1 requires subtracting the li compensator, which leaves the PD cone. Λ_ζ is provably (under RH) and numerically not ID in the strip, and neither is any true curve.
- **Gate (b) for the strip PD statements C2 and C7.** These are theta-kernel positivity, which is zero-blind. EPQ2 (off-line zero 0.86239 + 41.76697i) and DH pass them.
- **The RH-equivalent members of the family are collapses.** Nakamura's pretended-ID, Nakamura–Suzuki's ID and Schoenberg's PF∞ all put the product over zeros, and Nakamura–Suzuki reduces to Weil positivity on 1_[0,t] plus Landau's lemma.

**Side findings worth keeping.**

1. Φ-positivity for Epstein zetas is decided by short lattice vectors (πλ_min < 2 gives Φ(0) < 0). EP5 fails it and EPQ2 passes, so "Ξ is a characteristic function" is not an Euler-product property.
2. EPQ2 = ζL(χ₋₂₀) − L(χ₋₄)L(χ₅) is a second Epstein fake, with off-line zero 0.862385514878 + 41.7669732591i (COMPUTED; same-session, not independently confirmed).
