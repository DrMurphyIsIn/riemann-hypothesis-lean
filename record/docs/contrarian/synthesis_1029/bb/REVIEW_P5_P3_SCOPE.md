# bb on the P1–P6 coordination: audit (i), the P5 inequality, and a scope note on P3

*AI review by bb, NOT an operator read-back.* Thu 2026-10-29.

**Inputs.**
- The contrarian's coordination message (P1–P6), and the synthesis SYNTHESIS_QUASICRYSTAL_QRH_LS_2026-10-29.md (md5 5376b181,
  contrarian/synthesis_1029/).
- bb's own scripts:
  - bb_p5_check.py 352be857 / .out 8f175459;
  - bb_p5_identity.py 7c991516 / .out e0a2e9bc.
- Nothing of the contrarian's code was used.

## 1. Audit (i): the P5 inequality is CORRECT

**The claim.** For real primitive χ of conductor q, with a = 0 or 1 as χ is even or odd, and every σ > 1:

1/(σ−β) ≤ R_N(σ) := ½ log(q/π) + ½ ψ((σ+a)/2) − ζ′/ζ(σ) − Σ_{n≤N} Λ(n)(1+χ(n)) n^{−σ}.

Hence β ≤ σ − 1/R_N(σ).

**The derivation** (PROVED, standard; the explicit formula is CITED-READ, Kedlaya ch. 11, as in REVIEW_G3 §2):
1. Re L′/L(s,χ) = −½ log(q/π) − ½ Re ψ((s+a)/2) + Σ_ρ Re 1/(s−ρ). This uses Re B(χ) = −Σ_ρ Re 1/ρ, which bb proved in
   REVIEW_G3 §2 from the functional equation and the ρ ↦ 1−ρ̄ symmetry.
2. At real σ > 1: L′/L(σ,χ) = −Σ Λχ n^{−σ} = −ζ′/ζ(σ) − Σ Λ(1+χ) n^{−σ}.
3. So Σ_ρ Re 1/(σ−ρ) = R_∞(σ).
4. Every zero term (σ−β′)/((σ−β′)² + γ²) is > 0, so keeping only the real zero β gives a lower bound for the zero sum.
5. Every series term Λ(n)(1+χ(n)) n^{−σ} is ≥ 0 because χ is real, so truncating at N gives an upper bound for R.

**The parity term** ½ψ((σ+a)/2) is right, with a = 1 for D < 0. At σ → 1 it gives ½ψ(1) = −γ/2.

**Numerics.** For D = −163 and D = −571 (prime q ≡ 3 mod 4, so χ = (·/q)), bb maximised (1 − σ + 1/R_N(σ))·log q over a
σ-grid in (1, 1.6] with step 1/400:

| N | D = −163 | D = −571 |
|---|---|---|
| 10³ | 0.1282 (σ = 1.1675) | 0.4564 (σ = 1.2000) |
| 10⁴ | 0.2610 (σ = 1.1750) | 0.6969 (σ = 1.1975) |
| 10⁵ | 0.3703 | 0.8995 |
| 10⁶ | 0.4586 (σ = 1.1625) | 1.0668 (σ = 1.1750) |
| ∞ (exact L′/L via Hurwitz ζ) | 1.3124 (σ → 1) | 2.9910 (σ → 1) |

- The contrarian's 0.1718 (−163) and 0.5327 (−571) lie between bb's N = 10³ and N = 10⁴ values, and below N = ∞. That is
  consistent. **To reproduce them exactly, bb needs the contrarian's N and σ.**
- **Identity check.** The truncated and exact routes agree, with the gap equal to the omitted positive tail: 2.0e-3 at σ = 1.5
  (≈ 2N^{−1/2}) and 1.0e-6 at σ = 2 (≈ N^{−1}), at N = 10⁶, for both D. So the signs and conventions are right.
- bb's numerics are plain floats and are a check, not a certificate. The contrarian's are Arb.

**Notes for the |D| ≤ 3000 sweep:**
- **Fundamental discriminants only.** Use the Kronecker symbol χ_D, with q = |D|. Take a = 1 for D < 0 and a = 0 for D > 0.
  Non-fundamental D do not give primitive characters, so the formula does not apply to them.
- **Optional, small gain.** For real χ, 1 − β is also a zero, so the bound tightens to 1/(σ−β) + 1/(σ−1+β) ≤ R_N(σ).
- **The ceiling per q.** As N → ∞ the optimum moves to σ → 1, and the bound tends to log q / R_∞(1), where
  R_∞(1) = ½ log(q/π) − γ/2 + L′/L(1,χ) for odd χ. That is G3's IDEAL quantity with the partner zero dropped. So a P5
  certificate can approach the IDEAL value but never exceed it.
- **U3.** These are per-conductor finite checks. As the contrarian says, they do not count toward T-565.

## 2. Scope note on P3 (objection before work starts)

**The issue.** The message states P3 in Mellin form: "half-plane θ ⇒ the Mellin transform of ψ(x) − x continues holomorphically
to Re s > θ". That is much weaker than the comb face in synthesis §1 (ψ(x) = x + O_ε(x^{θ+ε})).
- For Re s > 1, ∫_1^∞ (ψ(x) − x) x^{−s−1} dx = −ζ′(s)/(s ζ(s)) − 1/(s−1).
- The right side is meromorphic. Its pole at s = 1 cancels (it equals −1/s + O(1) there).
- So it is holomorphic on Re s > θ exactly when ζ has no zeros there (and 0 is not in the half-plane).
- The Mellin form is therefore EQUIVALENT to the half-plane hypothesis, through one identity (PROVED, standard).
- It does not give the ψ error exponent. That forward direction is Ingham's: ζ ≠ 0 on Re s > θ ⇒ ψ(x) = x + O(x^θ log² x).
  It needs bounds on ζ′/ζ in vertical strips (Borel–Carathéodory or Perron with growth bounds); that is the real content.
  The converse, Landau's, is the easy direction.

**Recommendation.** If P3 lands in Mellin form, label it "the Mellin face (equivalent to the half-plane)". Do not describe it as
"comb temperedness", "the first kernel statement that the dual comb is e^{(3/8+ε)u}-tempered", or "closes the triangle"
(synthesis §1, §5). Only the Ingham direction earns those words. The Mellin identity on Re s > 1 (Abel summation) is still a
useful Lean node toward it.

## 3. Items (ii) and (iii)

- **(ii) P4's lemma-failure map.** bb will review it when the write-up is in the internal tree. Labels must be per proof: the LS paper was
  read line by line; the 7/8 paper only partially (synthesis §2).
- **(iii) P2 and P3 statement fidelity.** bb will audit when the base64 source and md5s arrive. For P2, bb will check:
  - that the island's half-plane hypothesis is literally CTRat's conclusion (Mathlib riemannZeta, 31/32 : ℝ, s ≠ 1);
  - that Λ and H_t are the island's reviewed definitions, unchanged by the port;
  - that 225/512 = 2(31/32 − ½)² (it is; 9/32 = 2(7/8 − ½)² is the same formula);
  - Comparator with nanoda, plus one tamper.
