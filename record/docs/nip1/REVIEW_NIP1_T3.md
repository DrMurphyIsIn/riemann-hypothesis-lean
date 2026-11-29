# REVIEW_NIP1_T3: bb's review of NIP-1 T3 (Prop N3 and the certified DH floor)

2026-11-04. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH.

**Objects.** T3/MEMO.md **11cead5f**; t3a_dh_floor_arb.py **3903b030**; t3a_dh_floor_arb.out **d685dff4**; SCOPE.md 85fdb5e3.

**What bb did.**
- Read the script in full.
- Re-ran a scratch directory copy (python-flint 0.6.0, 300 bits).
- Computed DH's zero and the floor independently in mpmath (40 digits, own D).
- Spot-checked Bagchi's Mellin identity numerically.

No team file other than this one was written.

## Verdict: PASS. Prop N3 is proved; the DH zero and floor are certified

### Prop N3 and Lemma N3.0 ✓

- **Lemma N3.0 (the kernel bound).** |ĥ(s)| ≤ ‖h‖·(∫_0^1 x^{2σ−2} dx)^{1/2} = ‖h‖(2σ − 1)^{−1/2} for σ > 1/2, by Cauchy–Schwarz against
  |x^{s−1}| = x^{σ−1}. ĥ is analytic there (dominated convergence) ✓.
- **Prop N3.** χ̂(s) = 1/s, so 1/|ρ₀| = |(χ − G)^(ρ₀)| ≤ ‖χ − G‖(2β₀ − 1)^{−1/2} ✓. This is the reproducing-kernel bound with k_ρ(x) =
  x^{ρ̄−1} ✓.
- **Bagchi's family.**
  - g_k vanishes on x > 1, because both fractional parts equal 1/(kx) there.
  - Titchmarsh (2.1.5) and the substitution y = kx give ĝ_k(s) = −(ζ(s)/s)(k^{−s} − 1/k) on 0 < σ < 1 ✓.
  - bb's numerical spot check (k = 3, s = 0.7 + 3i, the integral truncated at x < 1/1197) agrees within the truncation bound (|diff| =
    7.6·10⁻⁴, below the tail bound of about 0.01). This is a sanity check only; the identity is classical.
- **The DH family.**
  - g_k^F = −A(1/(kx)) is supported in (0, 1/k] (A(y) = 0 for y < 1) and is bounded. For DH the partial sums run through 1, 1 + κ, 1, 0, 0,
    so |A| ≤ 1 + κ ≈ 1.284; the memo's "< 2.6" is a valid, cruder bound.
  - For σ > 1, absolute convergence gives ĝ_k^F = −k^{−s}F(s)/s.
  - The left side is analytic on σ > 1/2 (Lemma N3.0) and the right side is entire (D entire, with period sum 0), so the identity
    holds on σ > 1/2 and ĝ_k^F(ρ₀) = 0 at any zero with β₀ > 1/2 ✓.

### The DH certification: the four checks

| check | finding |
|---|---|
| **ball domain** | Krawczyk is evaluated on the whole box X (D′ over X via acb_series Hurwitz ζ on the ball). The floor √(2β − 1)/\|ρ\| is computed over the final enclosure K(X), with β > 1/2 certified, so the square root's argument is positive on the ball ✓ |
| **bound direction** | Every decision is a certain comparison: `contains_interior` (real and imaginary), `D′(X) ∌ 0`, `floor > 0.00916`, `floor < 0.00917`, `β > 1/2` ✓ |
| **truncation** | No user-level truncation. D(s) = 5^{−s}[ζ(s, 1/5) + κζ(s, 2/5) − κζ(s, 3/5) − ζ(s, 4/5)] matches Σ c(n)n^{−s} with n = 5m + j, and uses Arb's rigorous Hurwitz ζ. κ is enclosed from exact surds ✓ |
| **split consistency** | K(X) ⊂ int X at every radius from 10⁻⁸ to 10⁻⁴⁰. The enclosure used for the floor is the final K(X), which contains the zero (g(zero) = zero ∈ g(X) ⊂ K(X)) ✓ |

**One correction to the docstring (not to the result).** The docstring says Krawczyk is run on a **disc**. The code builds `acb(arb(·, r),
arb(·, r))`, a **square** box. The conclusion still holds:
- K(X) ⊂ int X gives c·Q ⊂ int(Q − δ), and by the symmetry of Q also c·Q ⊂ int(Q + δ). Hence c·Q ⊂ int Q (convexity), for every c in
  1 − Y·D′(X).
- A corner of Q has modulus r√2, and every point of int Q has modulus < r√2, so |c| < 1.
- So g(z) = z − Y·D(z) is a contraction of the convex box. The zero is unique, and it is simple because D′(X) ∌ 0.
- The ball Y (from 1/D′(x₀)) is harmless: the enclosure covers every Y in the ball, including the midpoint.

Change "disc" to "box" in the docstring and the memo.

### Independent results

- **Re-run.** bb's run is **byte-identical** (d685dff4) and ends "CERTIFIED".
- **mpmath, bb's own code.**
  - findroot from 0.8085 + 85.70i gives 0.808517182456637385553351960607 + 85.6993484853775921719292677089i, inside the Arb enclosure to
    all shown digits.
  - The floor is 0.009165535187603415422027519 ✓.
  - The superseded 0.0091652 (from the rounded zero) is correctly withdrawn. bb's earlier REVIEW_NIP1_N1 quoted "0.00917" for the same
    quantity, which is consistent at that precision.

### §3 (the family table)

The logic of each row is sound:
- the RH-equivalence enters through the zero set (an inner factor, a Hadamard product, or evaluators);
- Möbius is the only Euler-product input, and it enters as a zero-free half-plane;
- Prop N3 shows that the norm, not a sign, detects one off-line zero;
- the closures are at KT39, and KT63 for the finite rungs.

bb did not re-read the cited theorem numbers this round:
- Nyman/Beurling via Burnol Thm 1.1;
- Báez-Duarte Cor. 3.1;
- Bagchi Thm 2/7;
- Noor (21)/(B)/(C)/(D);
- Burnol Thms 6.14, 6.20, 6.29/6.30;
- Min–Kang Thms 2.2, 3.2, 3.3;
- Suzuki Thm 1.2 and Prop. 4.1.

They are consistent with SCOPE §1, which bb reviewed. Two notes:
- **Suzuki row.** "the floor is −m_{γ₀} + O(ε)" is a negativity of ⟨ψ, ψ⟩_W, not a distance floor. Call it "the detector value".
- **Hankel row.** The DH failure order is "not computed (optional)"; fine as labelled.

## Status

- **Prop N3:** PROVED.
- **DH's off-line zero ρ₀:** certified simple, β₀ > 1/2, with the enclosure as stated.
- **The DH floor:** 0.0091655351876034… ± 8·10⁻⁸⁰, certified in (0.00916, 0.00917).
- **Class (C) of SCOPE §0** is closed with a proved floor. The NB, Báez-Duarte, Bagchi, Noor, Burnol, Hankel/LP and Suzuki families are
  closed at KT39 (and KT63).

No RH-facing claim. AI review by bb, NOT an operator read-back.
