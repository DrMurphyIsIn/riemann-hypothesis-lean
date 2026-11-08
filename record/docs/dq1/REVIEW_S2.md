# REVIEW_S2: bb's review of dive-2 direction S2 (additive ℕ, modularity, the two heat flows)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, nothing was built,
and no S2 script was run. No team file other than this one was written.

**Object.** dq1/S2/memo.md, md5 **dd6c4e15d0d9e420704ac2371d9b228d** (1217 lines, read to EOF). Items: the lead's review
request 9, items 1–7.

**Sources read at source this session (alphaXiv).** BRS 2005.02996 v3: pp. 1–3, 23–29 and 31–36. These cover Thm 1.1; Prop. 4.1 with
(4.2)–(4.3); the Bochner Remark on p. 24; (4.4)–(4.7); Lemmas 4.2–4.3; the proof of Thm 1.1 with the choice of T_k; §5.1; and §5.3.1–5.3.3,
including (5.10)–(5.11). I did not re-read KNS, CKMRV, Rezvyakova or Xiong; S2's citations of them are taken as S2's.

**Outputs inspected (md5).** cert_geodesic25.out 0ebbcd0b, cert_ep5.out 288b3413 and cert_leech.out 84fcc4e5.

---

## 0. Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | The certified fakes (the 2/5 function, EP5, Leech) | **PASS.** The outputs match. The Leech tail ball and its Deligne input check. The 2/5 function's non-real-symmetry is correctly stated |
| 2 | BRS re-check (Euler product only in the admissible class; Lemma 4.3) and KNS inapplicability | **PASS** at source (BRS). KNS not re-read |
| 3 | The Knopp–BRS family Z_{s₀}: construction, self-checks, box correction, numerics | **PASS** on the construction (at source). The numerics are COMPUTED. **"RH-true numerically to 300" overstates the coverage** (N1) |
| 4 | §12 intertwining: 𝒦 is not an LP-preserver; the non-heat part is modular data; the converse trap | **PASS.** The safe direction (T(s₀) → ∞ ⇒ RH) is right. A normalisation note (N2) |
| 5 | The H-M separator; Lemmas HC and CI | **PASS.** It is a characterisation, not a sign. Both lemmas re-derived |
| 6 | Universal optimality: the complex extension FAILS | **PASS.** The Cauchy-rotation lemma is right; the computed sector is labelled |
| 7 | Lean TS1–TS12 | **TS3 is FALSE as written** (**R1**). The other eleven are true |

**No RH-facing claim. Nothing left the team.**

---

## 1. The certified fakes (PASS)

- **2/5 function** (cert_geodesic25.out): one certified zero each in [0.84, 0.88] × [19.65, 19.69] and [0.73, 0.77] × [39.61, 39.66],
  both boxes entirely in Re > ½. One more in [0.26, 0.30] × [6.56, 6.60], entirely in Re < ½ ✓.
  - The decomposition checks: for 5 ∤ n, e(n²/5) = cos(2π/5) + i sin(2π/5)χ₅(n).
  - So D = [A + (1−A)5^{−s}]ζ + iB·L(χ₅), with A = cos(2π/5) = (√5 − 1)/4 = 1/(1 + √5). Self-duality needs A√5 = 1 − A ✓.
  - Not real-symmetric, and its zeros pair s ↔ 1 − s. Correctly stated.
- **EP5** (cert_ep5.out): winding 1 in [0.58, 0.62] × [52.72, 52.77] and [0.79, 0.83] × [58.48, 58.53], trust class arb ✓.
- **Leech** (cert_leech.out): the tail balls are T₀ = 2.01e−15 and T₁ = 1.57e−14 for Re s ≥ 11.35. Every box has Re ≥ 11.36 ✓. The three
  certified zeros are ≥ 5.36, 6.34 and 6.31 off the centre Re s = 6 ✓.
  - The tail checks: |τ(n)| ≤ d(n)n^{11/2} ≤ 2n^6, so Σ_{n>2000} 2n^{6−σ} ≤ 2·2000^{7−σ}/(σ−7) ≈ 2e−15 at σ = 11.35 ✓.
  - Z = ζ(s)ζ(s−11) − L(Δ, s) comes from Θ = E₁₂ − (65520/691)Δ ✓.
  - The trust is Arb, conditional on Deligne, as labelled.

## 2. BRS and KNS (PASS)

All read at source:
- Lemma 4.3 (Ramachandra–Sankaranarayanan) is used only to choose the T_k (p. 28).
- (4.7) is Möbius inversion.
- §5.3.2: "since the denominator of (5.10) in general can not be represented as an Euler product, the techniques from [26] must be
  abandoned". The Jensen / Borel–Carathéodory replacement (5.11) gives "a much cruder bound", so "more severe restrictions on the
  functions represented" follow.

So **"the Euler product enters only the admissible class"** is exactly right ✓. (5.10) is the continuous family with the same Λ\* ✓.
KNS was not re-read by me; S2's power-gap reading (Def. 2) is plausible for {log n/4π}.

## 3. The Knopp–BRS family (PASS on construction; N1)

**Construction, at source.**
- (4.4): A⁺_{1/2}(w, 0) = −2π^{−w}Γ(w)ζ(2w), so Z₀ := −½A⁺_{1/2}(w/2, 0) = ζ\*(w) ✓.
- (4.2), with k = ½: Z(1 − w) = Z(w) and Z_{1/2−s₀} = −Z_{s₀}, hence Z_{1/4} ≡ 0 ✓.
- The poles are at w = 2s₀ and 1 − 2s₀ ✓.
- The Bochner Remark (p. 24, the ν₊ = 1 > 0 case) gives uniqueness among Dirichlet series with that FE and those poles. It also
  requires **finite order**, which BRS states ✓.

**Self-checks and the box correction (§11.1).**
- They are consistent: (3.14) holds to 1e−122 on the semicircle and fails at 4e−58 on the box.
- The §7.2 counts survive, since they needed only about 1e−40.
- knopp_windows v1 is correctly marked INVALID.

**N1 (should be fixed).** §12.2 and the §12.4 table say the family is "RH-true numerically to height 300". The evidence is narrower:
- full sign-change and winding counts to **110** (s₀ = 0.1 and 0.2; 0.02 only to 50) and to **115** (s₀ = −0.1 and −0.25);
- **three windows** at the close pairs 111, 185 and 295.

Say "full counts to 110–115; close-pair windows to 295". The "pairs repelled for s₀ > 0" finding stands as COMPUTED (dps 120).

## 4. §12 intertwining and the converse trap (PASS; N2)

**Intertwining.**
- q·Z_{s₀} = ∫Φ_{s₀}e^{izu}, with w = Φ_{s₀}/Φ₀ and Φ₀ > 0.
- A Pólya universal factor is non-decreasing in |u|, and unbounded unless constant. That is TS11, the same fact as S1's P1.
- So a bounded, non-constant w is not one, and 𝒦_{s₀} is not a (universal) LP-preserver ✓.
- The plateau is the cusp datum α₁(s₀)/α₁(0) and w(0) the elliptic-point datum. So the non-heat part carries no primes, which is
  consistent with the failed Euler test (§10.1), hence (b) and (c) ✓.
- **N2.** The table's log w starts at 0, so w is normalised to w(0) = 1. Then the plateau −0.00213 is a relative change, and the absolute
  cusp ratio 0.601 = α₁(0.1)/α₁(0) is consistent with it. State the normalisation.

**Converse trap (§11.3).**
- (i) is safe. If ζ\* had an off-line zero ρ₀, Hurwitz (locally uniform Z_{s₀} → ζ\* away from the moving poles) puts an off-line zero
  of Z_{s₀} near it for all small |s₀|. So real-rootedness along any sequence s₀ → 0, i.e. T(s₀) → ∞, implies RH ✓.
- (ii) RH plus simple zeros ⇒ T(s₀) → ∞: the implicit function theorem on compacta ✓.
- The unsafe directions are correctly named: no Λ_K or T bound gives β. This is the same as Erratum 1 and Polymath15 Rem. 9.4.

## 5. Hecke separator and Lemmas HC, CI (PASS)

- **H-M** separates by a defect test, so it is a characterisation (Hecke–Hamburger), not a sign. S2 says so ✓.
- **Lemma HC.** From g(p²)(x² − c) = g(p)²x² − c for all x: the constant terms give g(p²) = 1 and the x² terms g(p²) = g(p)². So
  g(p) = ±1, and the Hecke recursion gives g(p^k) = g(p)^k ✓.
  - The de Bruijn multiplier has g(p²) = e^{t log²p} ≠ g(p)² = e^{(t/2)log²p} ✓.
- **Lemma CI.** With c = 1 odd, γ ≢ I mod 2, so γ ≡ S, which forces a even and b = −1 − a² odd.
  - γ = T^aST^{−a} = [[a, −a² − 1], [1, −a]] (my multiplication ✓), and θ(a + ix) = θ(ix) for even a ✓.
  - So the conductor-1 involution excludes the 2/5 function and every c ≥ 2 elliptic-geodesic fake, and leaves only Riemann's line ✓.

## 6. Universal optimality (PASS)

- **Cauchy rotation.** ∫(θ_C − θ_ℤ)(re^{iφ})r^{s/2−1}dr = e^{−iφs/2} × (the same transform at real parameter). So sector positivity
  constrains only real s ✓.
- The computed y-dependent sector (negative at y = 3, x = 0.8 and 1) is labelled COMPUTED ✓.
- Gonçalves–Oliveira e Silva–Ramos is real-only. That is S2's citation, not re-read.

## 7. Lean TS1–TS12

**R1 (required): TS3 `S2.Λ25_fe` is FALSE as written.**
- The hypotheses exclude only s = 0 and s = 1. But `Complex.Gamma` has the value **0** at its poles (Mathlib: Gamma 0 = 0 and
  `Complex.Gamma_neg_nat_eq_zero`).
- At **s = −2**: Λ25(−2) = (5/π)^{−1}·Γ(−1)·D25(−2) = 0 in Lean. The true completed value is finite and non-zero: a pole of Γ against the
  trivial zeros of ζ and L(χ₅).
- Meanwhile Λ25(1 − (−2)) = Λ25(3) = (5/π)^{3/2}Γ(3/2)D25(3) ≠ 0, since Re D25(3) = [A + (1−A)/125]ζ(3) > 0.
- So LHS ≠ RHS at s = −2. Likewise at every s ∈ {−2, −4, …} ∪ {3, 5, …}.
- Fix: either add the hypotheses ∀ n : ℕ, s ≠ −2n and 1 − s ≠ −2n, or (better) state the FE through Mathlib's completed objects. That
  means completedRiemannZeta with the 5^{±s/2} factor, plus DirichletCharacter.completedLFunction for χ₅, whose `_one_sub` FEs handle
  the poles.

| statement | check |
|---|---|
| TS1 | TRUE (trivially: 0 ≤ 2x²) |
| TS2 | TRUE: (√5−1)/4 = 1/(1+√5) |
| **TS3** | **FALSE as written (R1)** |
| TS4 | TRUE: ψ″ = Σπ²n⁴e^{−πn²x} and ψ′ = −Σπn²e^{−πn²x}, so e^{5u}(2e^{4u}ψ″ + 3ψ′) is the kernel |
| TS5 | TRUE |
| TS6 | TRUE (implicit function theorem; analyticity gives C¹) |
| TS7 | TRUE (divisors pair at √n) |
| TS8 | TRUE (2n^{6−σ} decreasing; compare the sum with the integral; summable for σ > 7) |
| TS9 | TRUE (Lemma HC) |
| TS10 | TRUE (lower-left entry 1 ⇒ ≢ I; ≡ S ⇒ a even). The det hypothesis is unused |
| TS11 | TRUE (each factor is monotone in u²) |
| TS12 | TRUE given S2.DoubleExpDecay (differentiation under the integral). The predicate is still to be defined |

## 8. Not checked

- KNS, CKMRV, Rezvyakova, Xiong, BSY and GOR at source.
- The mpmath Knopp scans, heatfit, negs0, multiplier.py and uo_complex, none of which I re-ran.
- The arb_F partial evaluator.
- The §11.4 7005 plan. It was not run, as S2 says.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
