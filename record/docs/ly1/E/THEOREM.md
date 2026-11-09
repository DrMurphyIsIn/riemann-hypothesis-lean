# LY-1/E: RH for the short Euler-product model near the line, above an explicit height (lead, 2026-10-13)

conjecture1_proved = False. This is a statement about a MODEL, not about ζ.

## Setup
- E_X(s) = ∏_{p≤X} (1 − p^{−s})^{−1}.
- χ(s) = π^{s−1/2} Γ((1−s)/2)/Γ(s/2).
- Z_X(s) = E_X(s) + χ(s) E_X(1−s).
- Z_X is entire away from the poles of E_X on Re s = 0 and of E_X(1−s) on Re s = 1, and away from the poles of the Γ
  ratio.
- Since χ(s)χ(1−s) = 1, we have Z_X(1−s) = χ(1−s) Z_X(s). So the zeros are symmetric about σ = 1/2.

## Theorem (lead derivation; to be kernel-checked)
Let X ≥ 2 and 0 < y < 1/2. Define
  Λ_X(y) := (1/y) Σ_{p≤X} log[(1 − p^{−1/2−y})/(1 − p^{−1/2+y})] = Σ_{p≤X} Σ_{k≥1} (2 p^{−k/2}/k) · sinh(k y log p)/y.

If t > 0 and log(t/2π) − 1/t − 2/t² > Λ_X(y), then Z_X(σ + it) ≠ 0 for every σ with 0 < |σ − 1/2| ≤ y.
By conjugation symmetry the same holds at −t.

**Consequences.**
- Every zero of Z_X in the strip |σ − 1/2| ≤ y above height T_X(y) ≈ 2π·exp(Λ_X(y)) lies on the critical line.
- Λ_X(y) is increasing in y, and Λ_X(0+) = S_X = 2 Σ_{p≤X} log p/(√p − 1). The near-line height is therefore
  2π e^{S_X}.

## Proof
1. **Zero condition.** Put s = 1/2 + δ + it with 0 < δ ≤ y (for δ < 0, use the symmetry). If Z_X(s) = 0 then
   |E_X(s)| = |χ(s)|·|E_X(1−s)|. E_X has no zeros, so this means R := |χ(s)|·|E_X(1−s)|/|E_X(s)| = 1.
2. **Prime factor.** Write w = p^{−it}. Then p^{−s} = p^{−1/2−δ} w and p^{−(1−s)} = p^{−1/2+δ} w̄. So
     |E_X(1−s)|/|E_X(s)| = ∏_p |1 − a_p w|/|1 − b_p w̄|,  with a_p = p^{−1/2−δ} < b_p = p^{−1/2+δ} < 1.
   Since |1 − b w̄| = |1 − b w|, each factor is |1 − a w|/|1 − b w|. For a < b < 1 this is maximised at w = 1, where it
   equals (1−a)/(1−b): the map u ↦ |1−au|²/|1−bu|² on the circle is (1+a²−2a cos)/(1+b²−2b cos), which is monotone
   in cos.
   So the prime factor is at most Π_X(δ) = e^{δ Λ_X(δ)}, with equality iff every p^{−it} = 1. (Sharp torus-wide.)
3. **Archimedean factor.** ∂_σ log|χ(σ+it)| = log π − ½ Re ψ((1−s)/2) − ½ Re ψ(s/2). Use
   ‖ψ(z) − Log z‖ ≤ 1/(2‖z‖) + 1/(2‖z‖²) for Re z > 0 (DBNStirling.norm_digamma_sub_log_le, on main), together with
   Re Log(s/2) + Re Log((1−s)/2) = log(|s||1−s|/4) ≥ log(t²/4).
   This gives ∂_σ log|χ| ≤ −log(t/2π) + 1/t + 2/t². With |χ(1/2+it)| = 1 (Γ(z̄) = conj Γ(z)), integrating over
   σ ∈ [1/2, 1/2+δ] gives
     log|χ(1/2+δ+it)| ≤ −δ (log(t/2π) − 1/t − 2/t²).
   Here 1/2 + δ < 1, so Re((1−s)/2) > 0.
4. **Combine.** log R ≤ δ(Λ_X(δ) − log(t/2π) + 1/t + 2/t²) < 0 by monotonicity, since Λ_X(δ) ≤ Λ_X(y). So R < 1 and
   there is no zero. ∎
5. **Monotonicity.** log[(1−p^{−1/2−δ})/(1−p^{−1/2+δ})] = Σ_k (p^{−k/2}/k)(p^{kδ} − p^{−kδ}) = Σ_k (2p^{−k/2}/k) sinh(kδ log p).
   The function sinh(cδ)/δ is increasing in δ > 0. ∎

## Sharpness and evidence (COMPUTED: B/s10, E/check.py)
- **Torus-wide the bound is exact.** The aligned phase w_p = 1 attains equality in step 2, so no phase-blind argument
  can beat T_X(y).
- **Last off-line zero with 0.501 < β < 0.9 versus the proved height at y = 0.4:**
  - X = 2: last window t ≈ 720, proved 794. A single prime phase is hit periodically, so the bound is nearly sharp.
  - X = 3: last window ≈ 66,270, proved 71,100.
  - X ≥ 5: the proved height exceeds the scanned range (1e5).
- **Lead check of the χ bound** over t ∈ [5, 1e5], δ ∈ [0.01, 0.49]: it holds, worst slack 1e-7 at large t.

## What it is and isn't
- **It is:** an exact, explicit "RH above height e^{S_X}" for the holomorphic Euler model in a near-line strip, with a
  torus-sharp constant.
- **It isn't:** anything about ζ. X is fixed, and the height e^{S_X} = exp(~4√X / log X) outruns the regime
  X ≈ (log t)²/16 as X → ∞. Near σ = 1 (y → 1/2) it degenerates, because of the pole shadows of E_X(1−s).
- **Novelty:** UNCHECKED. Gonek's "Finite Euler products and the Riemann Hypothesis" (Trans. AMS 2012) is the nearest
  candidate and must be compared before any claim.

## Novelty (ly-novelty, 2026-10-13; see novelty.md)
- **Verdict:** APPARENTLY NEW as a stated theorem, folklore-grade.
- **Nearest prior result:** Gonek, Trans. AMS 364 (2012), arXiv:0704.3448, Thm 6.2. It is RH above C_0 < 6.3 for his
  NON-holomorphic ζ_X = P_X + χ·conj(P_X).
- Gonek wrote down the holomorphic P_X(s) + χ P_X(1−s) as his eq. (35) and set it aside, without studying its zeros.
- The χ-bound mechanism is his Lemma 6.1; only our explicit error 1/t + 2/t² is new.
- **Safe wording:** "an explicit, sharp companion to Gonek's Thm 6.2 for the holomorphic version he set aside".
- **Before any external claim:** a forward-citation search (MathSciNet/zbMATH) of Gonek 2012, and re-check the
  Gonek-Montgomery DOI (rns187 vs rns182).

## Kernel check (ly-lean; lead re-verified 2026-10-13)
- **Location:** branch ly1/euler-model-rh, local commit 927c0c5d2 on origin/main b17b3c68f, NOT pushed.
  File: telperion/examples/dbn/lean/DBNEulerModelRH.lean.
- **Main theorems:** ZX_ne_zero, ZX_ne_zero_of_abs (any t ≠ 0), and the instance ZX_two_ne_zero (X = 2, y = 2/5,
  t ≥ 1000).
- **Supporting lemmas:** L1 norm_eulerX_one_sub_le, L2 norm_chiM_le (needs only t ≠ 0), L3 LamX_monotoneOn.
- **Lead rebuild** of the single target (with leanlock): success. `#print axioms` on the 4 headline theorems gives
  [propext, Classical.choice, Quot.sound]. No sorry, native_decide, admit or axiom in the file.
- **Not yet done:** the full AxiomGuardDBN run, and the Comparator judge.
