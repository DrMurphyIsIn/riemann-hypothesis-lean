# Gate 3: the near-kernel of the restricted Weil form (2026-10-12)

`conjecture1_proved = False`. This is numerical exploration, not a proof attempt. Labels: **PROVED** (with citation), **COMPUTED** (numbers below, from a finite Legendre class, never Arb-certified end to end), **CONJECTURED** (an empirical rule fitted to the numbers), **SPECULATIVE**.

## Verdict: MIXED

There is an explicit algebraic structure, and it is not a restatement of RH. But it is the wrong algebra for RH: it comes from the functional equation (the theta kernel Φ), not from the Euler product. It appears identically, with the conductor in place, for Davenport-Heilbronn (DH).

- **Ground state.** The bottom eigenvector g_L is, to within 1% in L², the truncated Riemann kernel Φ_T on [−L, L]. Its transform is ĝ_L(r) ≈ c·Ξ(r)·exp(a_L r²), with a single Gaussian parameter a_L ≈ 0.021·q·e^{−2L} (q = 1 for ζ, 5 for DH). (COMPUTED; the scaling is CONJECTURED.)
- **Excited states.** The k-th rung of the near-kernel ladder is Ξ(r)·e^{a r²}·p_k(r), where p_k is a real-rooted polynomial of degree k whose roots interlace from one rung to the next. Equivalently, the ladder is p_k(D)Φ in u-space. This is the exact analogue of the function-field kernel φ̂·P(q^{−1/2−ir}), with Ξ in place of P(Frob) and a polynomial-times-Gaussian φ̂ in place of an arbitrary φ̂. (COMPUTED)
- **Dimension.** The near-kernel is not one-dimensional. It is a geometric ladder, each rung about 10³ above the previous one. The number of eigenvalues below 0.1 matches 2e^{2L}/q − 7/4 to within one at every converged L. It does **not** grow like N(T*). (COMPUTED; the formula is CONJECTURED.)
- **Why the structure carries no RH content.** Φ∗φ lies in the kernel of the *unrestricted* Weil distribution whether or not RH holds, since Ξ·φ̂ vanishes at every zero, on or off the line. This is a standard explicit-formula consequence (PROVED modulo a routine admissibility check not written out). The restricted near-kernel is the truncation of this exact kernel. Positivity lives entirely in the truncation residual. DH, whose ĝ has the same Ξ_DH·e^{ar²} form, turns negative **inside** its near-kernel at L ≈ 1.713, a rung *below* gate 0's L* = 1.86.
- **Answer to the question.** The near-kernel is the image of the functional-equation kernel, not a "Cayley-Hamilton for ζ" built from the Euler product. Its smallness is unconditional. Its sign is not explained by it.

## Setup

- **Engine.** Gate-0 `weil_arb.py` (copied unchanged), unmodulated Legendre class of degree < N. H commutes with parity, so it was split into even and odd blocks (off-block entries below 1e-120). Each block got full `acb_mat.eig` (Rump) enclosures and its bottom eigenvectors.
- **Grid.** L ∈ {0.5, 0.75, 1, 1.25, 1.2825, 1.5, 1.75, 1.86, 2.0}. N ∈ {32, 48, 64, 80, 96} at 768 bits, 96 at 1536, and {128, 160, 192} at 1536 **and** 3072. L = 1.2825 also has N = 256 at 3072. **Precision doubling changed no eigenvalue at 50 printed digits, at any grid point, for ζ or DH.**
- **Transforms.**
  - ĝ(r) = √L Σ c_j √((2j+1)/2)·2 i^j j_j(rL), via a Miller recurrence at 100 digits (checked against `besselj`).
  - Φ_T uses Titchmarsh 2.16.1, with zeros at t = γ: Φ_T(u) = 2Σ(2π²n⁴e^{9u/2} − 3πn²e^{5u/2})e^{−πn²e^{2u}}. The brief's e^{4u} form is de Bruijn's, with zeros at 2γ. Checked: 2∫Φ_T cos(10u) = Ξ(10) to 40 digits.
  - The DH analogue is Φ_DH(u) = 2√(π/5) e^{3u/2} Σ n a(n) e^{−πn²e^{2u}/5}, which transforms to Λ_DH(½ + ir) to 40 digits.
- **Zeros.** ζ: γ₁…γ₃₀ recomputed to 85 digits, γ₃₁…γ₃₀₀ to 38 (gate-0 table). DH: all 146 on-line zeros below 230 and the four off-line zeros, refined here to 55 digits.

## 1. Zeros of the minimiser match ζ's zeros (Task 1)

The real zeros of ĝ_L were found by a sign-change scan with step 0.05 and refined at 100 digits. The table counts consecutive ζ ordinates from γ₁ that are matched within the stated tolerance.

| L | N | # within 1e-3 | within 1e-10 | last matched γ | \|δγ₁\| | \|δγ₂\| | \|δγ₁₀\| | T* = 2πe^{2L} | N(2πe^{2L+½}) |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 96–192 | 1 | 0 | 14.1 | 6e-4 | – | – | 17 | 6.2 |
| 0.75 | 96–192 | 6 | 1 | 37.6 | 8e-12 | 3e-9 | – | 28 | 8.3 |
| 1.0 | 96–192 | 18 | 9 | 72.1 | 3e-26 | 3e-23 | 1e-10 | 46 | 19.1 |
| 1.25 | 192 | 43 | 31 | 129.6 | 4e-51 | 6e-48 | 4e-33 | 77 | 41.0 |
| 1.2825 | 192/256 | 47 | 34/35 | 138.1 | 2.1e-55 / 1.8e-55 | 4e-52 | 3e-37 | 82 | 45 |
| 1.5 | 192 | 48 | 40 | 139.7 | 2e-77 | 7e-74 | 4e-57 | 126 | 82 (class-limited) |
| 1.75–2.0 | 192 | 47–50 | 39–41 | ~140 | <1e-84 (table limit) | <1e-84 | 1e-73…1e-82 | 208–343 | class-limited |

- **Accuracy decays smoothly, then matching stops.** At L = 1, |δγ_k| grows about 0.4 decades per unit of γ (3e-26 at γ₁, 5e-4 at γ₁₈). Beyond that, ĝ's zeros take the free spacing ≈ π/L. Ξ's own decay e^{−πr/4} is 0.34 decades per unit: the signature of ĝ = Ξ + small broadband error. (COMPUTED)
- **Horizon (CONJECTURED rule).** Where the class has converged (L ≤ 1.28, stable from N = 96 to 256), the number of matched zeros is ≈ N(2πe^{2L+½}): 6 against 8, 18 against 19, 43 against 41, 47 against 45. So the horizon sits at √e·T*. For L ≥ 1.5 the count is capped by the class band r ≲ N/L.
- **Against Connes' letter.** Connes (arXiv:2602.04022, abstract) reports, with primes < 13 (L = log√13 = 1.2825), the first 50 zeros at accuracies from 2.6e-55 to 1e-3. Our Legendre class at that L gives 2.1e-55 (N = 192) and 1.8e-55 (N = 256) for γ₁, and 47 consecutive zeros within 1e-3. An independent reproduction in a different basis. (COMPUTED)

## 2. Simple and even (CCM missing step (a), Task 2)

At **every** grid point, for every N, the bottom eigenvalue lies in the even block. It is simple and the second eigenvalue is odd. The two parities interleave all the way up the ladder: e, o, e, o, …

| L | λ₁ (even), N = 192 | λ₂ (odd) | λ₂/λ₁ | even gap e₂/e₁ | converged in N? |
|---|---|---|---|---|---|
| 0.5 | 9.335e-7 | 1.938e-4 | 207.6 | 1.93e4 | yes |
| 0.75 | 3.635e-15 | 3.363e-12 | 925 | 3.19e5 | yes |
| 1.0 | 5.795e-30 | 1.462e-26 | 2522 | 3.67e6 | yes (2540 at N = 128) |
| 1.25 | 5.29e-55 | 4.05e-51 | 7664 | 3.3e7 | no: 346–7664 across N |
| 1.5 | 2.31e-81 | 1.35e-77 | 5847 | 2.5e7 | no |
| 2.0 | 4.26e-115 | 2.64e-111 | 6187 | 2.8e7 | no |

- **Simple, even, and gapped (COMPUTED).** On this class, step (a) holds everywhere tested. The gap ratio grows from 2e2 to about 3e3 over the converged range. Beyond that, values are upper bounds still falling with N: at L = 2, from 2e-69 (N = 96) to 4e-115 (N = 192). The even/odd interleaving is explained in §3c.

## 3. The Cayley-Hamilton test (Task 3)

**(a) u-space: g_L is the truncated theta kernel.** Project Φ_T|[−L,L] and its derivatives Φ^{(k)} onto the class. Compare span{Φ, Φ″, …} (even) and span{Φ′, Φ‴, …} (odd) with the bottom eigenspaces of the matching parity through the largest principal angle, sin²θ.

| L (N = 192) | overlap² ⟨P_NΦ, g_L⟩ | sin²θ, even m = 1, 2, 3, 4 | odd m = 1, 2, 3 | W(P_NΦ)/‖·‖² | λ₁ |
|---|---|---|---|---|---|
| 0.5 | 0.9817 | .018 .035 .99 .59 | .039 .16 .45 | 7.0e-4 | 9.3e-7 |
| 0.75 | 0.99473 | .0053 .027 .11 .15 | .014 .049 .21 | 1.2e-7 | 3.6e-15 |
| 1.0 | 0.99829 | .0017 .0081 .030 .11 | .0045 .014 .076 | 1.2e-14 | 5.8e-30 |
| 1.25 | 0.99942 | 5.8e-4 .0027 .0089 .038 | .0015 .0044 .023 | 6.9e-27 | 5.3e-55 |
| 1.5 | 0.99992 | 7.8e-5 4.2e-4 .0015 .0068 | 2.3e-4 7.5e-4 .0037 | 1.3e-47 | 2.3e-81 |

- **The bottom m eigenvectors are the first m derivatives of Φ, up to edge corrections.** The angle closes as L grows. The ladder stops being Φ-like exactly where the eigenvalues jump to O(1): m ≥ 3 at L = 0.5. (COMPUTED)
- **The Weil value is carried by the corrections.** Truncated Φ has Rayleigh quotient 1e-47 at L = 1.5, against λ₁ = 2e-81; the ~1% edge correction kills the tail. DH: Φ_DH overlap² is 0.9957–0.9997 (L ≤ 1.5, N = 192) and 0.99997 / 0.9999996 at L = 1.86 / 2.0 (N = 96).

**(b) r-space: ĝ_L/Ξ is a Gaussian.** Take q(r) = ĝ_L(r)/Ξ(r) on 0 < r < 60. The ratio is smooth, positive and pole-free across all matched zeros. ln q(r)/r² is nearly constant.

| | L = 0.75 | 1.0 | 1.25 | 1.5 (N-dependent) |
|---|---|---|---|---|
| a_L, ζ (r from 4 to 36–56) | 4.74e-3 → 5.0e-3 | 2.80e-3 → 2.92e-3 | 1.672e-3 → 1.695e-3 | 6.2e-4 (N = 192), −1.6e-3 (N = 96) |
| a_L·e^{2L} | 0.0212 | 0.0207 | 0.0204 | — |
| a_L, DH | | | 8.8e-3 (r ≤ 18) | 5.15e-3 → 5.5e-3 (r ≤ 38) |
| a_L·e^{2L}/5 | | | 0.107/5 = 0.021 | 0.104/5 = 0.021 |

- **The fit is tight.** At L = 1.25 the one-parameter model c·Ξ·e^{ar²} holds to about 7% over a range where q itself varies 200-fold. At L = 1.5, an even polynomial of degree 6 in r fits q to 4e-9 on r ≤ 10 and 3e-3 on r ≤ 60. The coefficients are those of exp(a r²): 6.26e-4, 1.83e-7 ≈ a²/2, 3.5e-11 ≈ a³/6. (COMPUTED)
- **CONJECTURED scaling: a_L ≈ 0.021·q·e^{−2L} = 0.13·q/T*.** It is the same constant for ζ and DH once the conductor is included. It is N-stable at L ≤ 1.25 (2.802e-3 against 2.804e-3 for N = 96 and 192). At L ≥ 1.5 the class has not converged and a_L is unreliable, even in sign.
- **SPECULATIVE reading.** e^{ar²} is exp(−a∂_u²) on Φ, a short backward heat flow that sharpens Φ to fit the window. Its time shrinks like 1/T*, so ĝ_L → Ξ: the CCM "k̂_λ → Ξ" picture. It is dual to the de Bruijn-Newman deformation.

**(c) Excited states are Ξ × polynomial.** Count the real zeros of ĝ for the k-th rung that are *not* ζ zeros (L = 1, N = 96, r < 62):

| rung | e₀ | o₀ | e₁ | o₁ | e₂ | e₃ |
|---|---|---|---|---|---|---|
| extra zeros (r ≥ 0) | none | r = 0 | ±3.38 | 0, ±5.71 | ±2.45, ±7.48 | ±2.06, ±6.21, ±10.49 |
| ζ zeros matched (< 1e-3) | 18 | 17 | 15 | 15 | 14 | 12 |

- **Rung j carries exactly j extra real zeros.** They interlace from rung to rung (2.45 < 3.38 < 7.48; 2.06 < 2.45 < 6.21 < 7.48 < 10.49), so ĝ_j ≈ Ξ·e^{ar²}·p_j(r) with {p_j} behaving like an orthogonal-polynomial family. Higher rungs give up a few top zeros. The same structure, with one extra zero at 3.26–3.54, appears at L = 0.75, 1.25 and 1.5. (COMPUTED)

**(d) f\* against the Φ shape.** Let f* be the minimiser's autocorrelation at log n (L = 1.5, N = 192). It is linear in n on a log scale, i.e. doubly exponential in u, as gate 1 found. The slope is −7.8 per unit n for n from 3 to 17. Truncated Φ_T's autocorrelation has slope −5.8, against the asymptotic −2π. Gate 1's −3.39 at N = 64 was a class artefact. The shapes agree, and f* matches Φ's autocorrelation at n = 2 (0.0701 against 0.0756). At large n, f* falls 1e2–1e9 below it: the edge correction that kills the tail also suppresses the prime terms. (COMPUTED)

## 4. Near-kernel dimension (Task 4)

The ζ spectrum is a near-geometric ladder. ln λ_{j+1} − ln λ_j ≈ 6–7.5, a factor of 500–1800 per rung, and the parities alternate. It ends at a cliff to O(0.1–1). There is no internal gap, so "the near-kernel" is a graded flag, not a subspace.

| L | # eig < 1e-1 (ζ, largest N) | 2e^{2L} − 7/4 | 2N(T*) | # eig < 1e-1 (DH) | 2e^{2L}/5 |
|---|---|---|---|---|---|
| 0.5 | 3 | 3.7 | 1.8 | 0 | 1.1 |
| 0.75 | 7 | 7.2 | 6.2 | 1 | 1.8 |
| 1.0 | 12 | 13.0 | 16.5 | 2 | 3.0 |
| 1.25 | 22 | 22.6 | 38.3 | 4 | 4.9 |
| 1.5 | 38 (32/35/37/38 at N = 96…192) | 38.4 | 82.1 | 7 | 8.0 |
| 1.75 | 54 (not converged) | 64.5 | 167 | 12 | 13.2 |
| 2.0 | 68 (not converged) | 107 | 329 | 19–22 | 21.8 |

- **The count fits 2e^{2L}/q − O(1)** wherever the class has converged (CONJECTURED rule). 2e^{2L} = T*/π is the Landau degree-of-freedom count of a type-L function in the band |r| < T* = 2πe^{2L}/q, the band where ζ's zero density is still below ĝ's. Subtracting 2N(T*) zeros leaves T*/π − 7/4.
- **The dimension does not grow like N(T*).** It grows like the dimension of the space of p_j(D)Φ's affordable inside the window. In the function field the exact kernel has dimension n − 2g beyond L = g log q; here every rung costs about 10³.

## 5. Davenport-Heilbronn control (Task 5)

**DH has the same structure.**
- The DH minimiser is the truncated Φ_DH (overlap² ≥ 0.995).
- ĝ_DH ≈ c·Ξ_DH·e^{ar²}, with a scaled by the conductor (§3b).
- The near-kernel count is ≈ 2e^{2L}/5.

**DH on-line zeros are matched** with the conductor-shifted horizon:

| L | 1.0 | 1.25 | 1.5 | 1.75 |
|---|---|---|---|---|
| matched (< 1e-3) | 1 (5.09, 4e-4) | 5 | 14 (δγ₁ = 5e-17) | 26 (N = 192), δγ₁ = 7e-24 |

**Off-line zeros are not matched.** |ĝ(ρ)| at ρ = 85.70 − 0.309i is never smaller than |ĝ(85.70)| on the real line: 1.1e-11 against 1.1e-12 at L = 1.75. The first off-line ordinate lies beyond the matching horizon, about 57 at L = 1.75. The minimiser does not vanish there. It *feels* the zero only through the sign of its contribution.

**New: DH fails inside the near-kernel at L* ≈ 1.713, not 1.86.**
- With N ≥ 160 the bottom even eigenvalue is first negative between L = 1.710 and 1.715: +3.3e-30 at 1.71, −5.97e-30 at 1.715 (N = 192).
- N = 256 at 2048 bits gives +1.44e-30 and −6.81e-30.
- Doubling to 3072 bits with doubled panels and nodes leaves −5.9677067e-30 unchanged. The enclosure radius is 1.6e-38.
- Also checked: −6.67e-21 (odd) at L = 1.75, N = 160, unchanged under 4→16 panels and 1536→2048 bits.

**The zero-sum anatomy at L = 1.75 (N = 192, odd bottom vector) confirms the mechanism.** The 146 on-line zeros give +1.470e-19. The 85.70 quadruple gives 4Re ĝ(ρ)² = −1.547e-19. The total is −7.7e-21, against λ = −7.17e-21; the gap is the truncated on-line tail. This vector peaks at r = 8 and has |ĝ|² ≈ 1e-21 near r = 85. It is a near-kernel vector, Φ-like at low frequency, with a faint tail that "sees" the off-line zero. Even at L = 1.5 the quadruple already contributes −5e-20 against λ = +2.8e-18.

**What changes at L ≈ 1.86.** With N ≥ 160 the negative eigenvalues become O(0.1) (−0.088 odd, −0.043 even). The bottom vector switches to a high-frequency probe peaking at r ≈ 84, with zero overlap with Φ_DH and no matched zeros. This is gate 0's failure; its −1e-10 threshold could not see the 1e-30 to 1e-20 negativity from 1.713 to 1.86. The DH horizon 2πe^{2L+½}/5 also reaches 85.7 at L = 1.86 (CONJECTURED coincidence).

## 6. Interpretation (Task 6)

**The analogue of P(Frob) exists and is explicit.** It is Φ: the inverse transform of Ξ, built from Jacobi's θ.
- In the function field, P(q^{−1/2−ir}) transforms a finite measure on [0, 2g log q], so P(Frob)∗φ is an *exact* kernel once L > g log q, for any φ (exp. 1).
- For ζ, Φ lives on all of ℝ but decays like exp(−πe^{2|u|}). Truncation turns the exact kernel {Φ∗φ} into a near-kernel where only "local" φ survive: φ̂ a polynomial times a Gaussian. Each degree costs about 10³; the affordable dimension is ≈ 2e^{2L}/q.
- This explains the simple even ground state, the 1e-55 zero matching, and why DH's λ_min is larger (Φ_DH decays like exp(−(π/5)e^{2u})).

**It is not RESTATES-RH,** because the structure is explicit (θ, Ξ, a Gaussian, real-rooted polynomials). It is not a description of "functions small on the zeros".

**It is not ALGEBRAIC in the sense the programme needs.**
- The kernel identity W(Φ∗φ) = 0 holds for any self-dual L-function with a theta series, with or without RH and with or without an Euler product. DH realises it to the same accuracy.
- Positivity is decided by the truncation residual. For DH that residual turns negative at L ≈ 1.713 inside the near-kernel. Nothing in the Φ-structure distinguishes the two signs.
- A "Cayley-Hamilton for ζ" that proves RH would need to control the residual's sign, which is where the Euler product would have to enter. Nothing here supplies it.

**On CCM's missing steps.**
- Step (a) (simple-even) holds numerically on our class at every L, with gap ratio 2e2–8e3 (COMPUTED).
- Step (b) (ξ_λ ≈ k_λ with k̂_λ → Ξ) is consistent with ĝ_L = c·Ξ·e^{a_L r²}, a_L ∝ e^{−2L} → 0 (COMPUTED/CONJECTURED).
- Both steps hold equally for DH at L < 1.71. So by themselves they cannot be what forces RH. Any proof via Hurwitz must use the fact that QW_λ is positive, which DH's restricted form stops being. **SPECULATIVE consequence:** DH should violate the conclusion of CCM's conditional theorem precisely when its ground state turns negative. That is a sharp test of where their argument consumes positivity.

## What remains open

1. Derive the three fitted constants: a_L·e^{2L}/q ≈ 0.021, the horizon 2πe^{2L+½}, and the count 2e^{2L}/q − 7/4.
2. Converge L ≥ 1.5, which needs N ≥ 300. λ₁, a_L and the counts there are upper bounds or unreliable.
3. Pin down DH's first negative L. The value 1.713 is N-stable from 192 to 256 but not certified, since the quadrature truncation is not enclosed.
4. Identify the weight of the p_j. Is it Hermite-like, given the e^{ar²} factor?
5. Find a residual-sign quantity that separates ζ from DH inside the near-kernel. The 85.7 quadruple term is the place to look.

## Literature checked

- **arXiv:2511.22755**, Connes-Consani-Moscovici, *Zeta Spectral Triples* (27 Nov 2025): listing and abstract verified.
- **arXiv:2602.04022**, Connes, *The Riemann Hypothesis: past, present and a letter through time* (3 Feb 2026): listing and abstract verified. The "first 50 zeros, 2.6e-55 to 1e-3, primes < 13" figure is quoted from that abstract.
- **Abstracts only.** For both papers I read only the abstracts. Fact 6.4, the missing steps and k_λ come from `gate0/connes_consani_map.md`, not the PDFs.
- **Titchmarsh 2.16.1** is cited from memory and confirmed numerically above.

## Reproduce

Run everything in `gate3/nearkernel/` with `PY=[local engine dir]/venv/bin/python`. BLAS is pinned to 1 thread.

```
$PY nk_eig.py {zeta|dh} L N prec          # spectra + eigenvectors -> out/eig_*.json (runjobs.sh jobs.txt 6)
$PY nk_zeros.py which L N prec [k par]    # Task 1/5 zeros -> out/zeros_*.json ; zsum.py which
$PY summarize.py which ; $PY counts.py which   # Tasks 2, 4
TRANS=0 $PY nk_phi2.py L N prec which     # Phi-derivative principal angles -> out/phid_*.json
$PY ratio.py which L N prec 0 R           # ghat/Xi Gaussian fits ; fstar.py which L N prec
$PY qcheck.py L N prec panels ngextra     # DH threshold scan ; dhneg.py L N prec par k (zero-sum anatomy)
$PY z80.py ; $PY dhz_refine.py            # 85-digit zeta zeros, 55-digit DH zeros
```

No Lean was run. Nothing outside `gate3/` was written. No processes were left running.
