# Gate 7c: signed prime graphs and frustration

Date 2026-10-12. Agent g7-frustration. `conjecture1_proved = False`. This is research, not progress on RH. AI work, not reviewed.
Code, logs and JSON are in `gate7/frustration/`. The engine is `gate0/dh_diagnostic/{diag,weil_arb}.py`,
imported read-only; new archimedean factors are monkeypatched in-process. No repository edits, no Lean.

## Verdict: EQUIVALENT TO Λ ≥ 0 (classical, edge-of-strip only)

Weil's form can see exactly one sign property of the prime graph: whether it is **unsigned**. Balance in the signed-graph
sense (switching equivalence to unsigned) is invisible to it, because the archimedean term is not switching-invariant and
no nontrivial measurable switching exists on the line. "Unsigned" has a single consequence. The graph Laplacian then
annihilates the constant (Perron) direction at frequency 0, and that direction must be paid for by a pole. That is the
Landau / PNT / de la Vallée Poussin mechanism, and it sits at d = 1 on the gate-5 ladder.

DH's frustration does not cause its failure. At frequency 0 it is what keeps DH positive: DH with |b(n)| fails at L = 0.7.
At the failing frequency γ ≈ 85, removing the signs *removes* the failure. The controls separate cleanly. 11a is frustrated
and positive. χ₅ and random multiplicative signs are both balanced, and one is positive while the other fails. Random
independent signs are frustrated and fail at the same L as the balanced random sets. At γ ≠ 0 the right "frustration" is the
U(1) gain graph with gains sgn(w_n)·n^{−iγ}, and its spectrum is the zero sum, i.e. Weil's criterion itself.

## 0. Set-up

Forms are W = W_arch(+poles for ζ) − Σ_n w_n·2∫g(u)g(u + log n), with w_n = c(n)/√n, on Legendre degree < 16 modulated by
e^{−iγu}. I take the minimum over γ ∈ {0..40 step 1, 42..120 step 2}, at 256 bits. B = −W_nopole as in gate 7.

| set | c(n) | archimedean factor | exact graph |
|---|---|---|---|
| ζ | Λ(n) | Γ_R(s), poles | unsigned |
| χ₄, χ₅ | Λ(n)χ(n), χ = χ₋₄ (odd) and (·/5) (even) | Γ_R(s+1), q = 4; Γ_R(s), q = 5 | signed, balanced |
| 11a | Λ_E(n) = (α_p^k + β_p^k) log p | Γ_C(s+½), N = 11 | signed, frustrated |
| DH | b(n) | Γ_R(s+1), q = 5 | signed, frustrated |
| DH-abs | \|b(n)\| | DH's | unsigned |
| rmult (5 seeds) | Λ(n)ε(p)^k, random ε(p) = ±1 | χ₅'s | signed, balanced |
| rind (5 seeds) | Λ(n)·(independent ±1 per n) | χ₅'s | signed, frustrated |

New archimedean factors are validated by the genuine L-functions coming out positive with tiny margins (§2).

## 1. Frustration index (Q1)

**Exact cycles (PROVED).** In the continuum graph u ~ u + log n, a cycle closes iff its steps satisfy a multiplicative
relation (n₁n₂ = n₃, n₁n₂ = n₃n₄, …). If sgn w_n is completely multiplicative on the support, every cycle is balanced. So
ζ, χ and rmult are balanced. DH is not: b(2) > 0, b(4) < 0, and the triangle 2·2 = 4 enters at L = log 2. Nor is GL(2): the
triangle p·p = p² has sign sgn(x_p² − 2) with x_p = a_p/√p, which is negative whenever |a_p| < √(2p).

**Exact frustration (COMPUTED).** F3 is the |w|- and placement-weighted fraction of unbalanced triangles, with counts given
as unbalanced/total.

| L | 1.0 | 1.25 | 1.5 | 1.75 | 2.0 |
|---|---|---|---|---|---|
| DH | 1.00 (2/2) | 1.00 (6/6) | 0.73 (9/11) | 0.65 (18/21) | 0.75 (38/42) |
| 11a | – | 1.00 (1/1) | 0.78 (1/2) | 0.62 (2/5) | 0.54 (3/6) |
| ζ, χ₄, χ₅, rmult, DH-abs | 0 | 0 | 0 | 0 | 0 |

**Cell graph (COMPUTED, h = ⅛, N = 1).** On this graph the prime part of B is literally A_jk = Σ w_n·tri(...). I computed
the exact frustration index (MILP, all solves optimal), its weighted version relative to the total weight, and ε = 1 − λ_max(A)/λ_max(|A|).

| L = 2 | ζ | χ₄ | χ₅ | 11a | DH | rmult | rind |
|---|---|---|---|---|---|---|---|
| edges / negative | 313/0 | 239/115 | 294/209 | 284/196 | 312/152 | 313/105 | 313/113 |
| frustration index | 0 | 80 | 106 | 92 | 110 | 105 | 109 |
| weighted, relative | 0 | 0.34 | 0.33 | 0.31 | 0.33 | 0.29 | 0.32 |
| ε | 0 | 0.63 | 0.62 | 0.48 | 0.60 | 0.51 | 0.56 |

Exactly balanced χ₄ and χ₅ are as frustrated as DH here: the discretisation closes approximate cycles
(|Σ ± log n_i| < h) that are not multiplicative relations. The cell-graph index measures that artefact, not arithmetic.

**Growth and comparison with the failure (COMPUTED).** DH's relative weighted frustration rises smoothly: 0.11, 0.15, 0.19,
0.26, 0.31, 0.33 at L = 0.75 to 2.0. Its exact F3 is 1 from L = log 2 onward. Nothing happens at L ≈ 1.713 (gate 3's failure,
−6e−30) or at the L = 2 pair near r ≈ 85 (−0.65 here). Frustration is of order one a full unit of L before DH fails, and 11a
carries the same density without failing. **Size of frustration does not predict the failure.**

## 2. Does frustration enter Weil's form? (Q2)

**Decomposition (PROVED, exact).** 2w·g(u)g(u+x) = |w|(g(u)² + g(u+x)²) − |w|·|g(u) − sgn(w)g(u+x)|². Summed over the window,

  W = W_arch − M + Lap_γ,

where M is multiplication by m(u) = Σ|w_n|(1[u ≤ L − x_n] + 1[u ≥ −L + x_n]). M is gauge-invariant and identical for DH
and DH-abs. Lap_γ ≥ 0 is the window's signed Laplacian at γ = 0, and its U(1) gain Laplacian with gains sgn(w_n)·n^{−iγ}
otherwise. For an unsigned graph Lap₀ annihilates constants. Check: the computed Lap is PSD to 1e−15 in every run.

**Two PROVED facts.**
1. x^T A x ≤ |x|^T|A||x|. Removing signs can only raise the prime part of B at γ = 0, so unsigned is the *worst* case for
   positivity.
2. A measurable s: ℝ → {±1} with s(u + log n) = ε_n·s(u) a.e. has periods 2log 2 and 2log 3, so it is a.e. constant. A
   balancing switching therefore exists in L² only when every ε_n = +1. W_arch is a Fourier multiplier, invariant under
   modulation and not under switching. So Weil's form cannot distinguish "balanced signed" from "frustrated". COMPUTED:
   λ_min(Lap₀) > 0 for every signed set, χ₅ and rmult included (0.09 to 4.6), and = 0 for ζ and DH-abs.

**Positivity (COMPUTED, minimum over γ, K = 16).**

| set | balanced? | first negative L | λ_min at L = 1 / 2 |
|---|---|---|---|
| ζ, χ₄, χ₅ | yes | none ≤ 2 | +1e−12 to +3e−6 / +2e−17 to +5e−13 |
| 11a | **no** | none ≤ 2 | +1.4e−4 / +5.6e−11 |
| DH | no | 1.9 (1.713 in gate 3's class) | +3.8e−5 / −0.65 (γ = 82) |
| DH-abs | yes, unsigned | **0.7** (γ = 5) | −1.01 / −8.37 (γ = 5) |
| rmult, 5 seeds | yes | 0.5, 0.9, 0.5, 0.6, 0.9 | −0.19 to −2.2 / −2.8 to −3.9 |
| rind, 5 seeds | no | 0.5, 0.8, 0.5, 0.8, 0.5 | −0.23 to −2.2 / −1.9 to −4.1 |

**Split on the bottom vector (COMPUTED, `decomp.py`).** At γ = 0 the mass form W_arch − M is negative on 15 to 16 of the 16
directions for L ≥ 1.5. The Laplacian lifts all of them.
- For ζ, Lap₀ has the constant in its kernel. The pole supplies that direction: arch+pole = +0.21, +0.68, +1.30 on the
  bottom vector at L = 1, 1.5, 2.
- DH and DH-abs share W_arch and M; only the Laplacian differs. At L = 2, γ = 0, DH's Lap contributes +4.37 and λ = +3e−11.
  DH-abs's contributes +0.80 and λ = −8.37. DH has no pole, so frustration is *necessary* for its low-frequency positivity.
- At DH's failing frequency (L = 2, γ = 84) it reverses: DH gives −0.649, DH-abs gives +0.071. The same holds at
  L = 1.9, γ = 86 (−0.179 against +0.478). There the signs of b(n) line up with the phases n^{−iγ}: the off-line zero at
  85.70 makes Σ b(n)n^{−σ−iγ} coherent. Low U(1) frustration at γ, not Z/2 frustration, is the failure.

**Answer.** Positivity does not track balance. It tracks being a genuine L-function, with a functional equation and its
zeros on the line in the range the window sees: ζ, χ₄, χ₅ and 11a pass, while DH beyond 1.71 and every counterfactual fail.
Balanced and frustrated random sets fail at statistically the same L (medians 0.6 and 0.5, ranges 0.5 to 0.9 and 0.5 to
0.8; λ at L = 2 is −2.8 to −3.9 and −1.9 to −4.1). As dh_diagnostic found, sets with no zero set behind them fail
generically.

## 3. Known context (Q3)

- **3-4-1 (classical).** Σ a_n(3 + 4cos θ_n + cos 2θ_n) ≥ 0 needs a_n ≥ 0. In graph terms the γ = 0 Perron direction, which
  is the pole, dominates the frequencies t and 2t. It gives ζ(1+it) ≠ 0 and σ > 1 − c/log t. On the gate-5 scorecard
  that is "Hadamard-dlVP, P(1)" and the dlVP region, d = 1 and t-dependently just below.
- **Balance is what the classical extension to χ uses (PROVED, standard).** ζ³L(χ)⁴L(χ²) relies on χ being multiplicative,
  i.e. on the gain graph χ(n)n^{−it} being switching-equivalent to ζ's. DH has no such structure, and it has zeros with
  Re s > 1 (Davenport-Heilbronn 1936; Saias-Weingartner 2009, cited from memory). So at the edge of the strip, frustration
  is a fair description of why DH fails. That is the d ≥ 1 region, where the gate-5 scorecard already shows DH failing for
  every d ≤ 1 at some unlocated height.
- **GL(2) shows it is not a σ = ½ mechanism.** 11a's graph is frustrated (§1), yet its zero-free region is classical: one
  applies 3-4-1 to the Rankin-Selberg L(E×E), whose prime coefficients |α_p^k + β_p^k|²-type are unsigned. The classical
  positivity source is always an auxiliary *unsigned* graph, never balance as such.
- **Toward d < 1.** On the window, unsigned-ness acts only through Lap₀'s one-dimensional kernel, the single positive
  direction of B that the pole absorbs (gate 7's "exactly one"). Every other direction is decided by Lap_γ at γ ≠ 0, whose
  bottom is controlled by Σ w_n n^{−½−iγ}, that is, by the zeros. So the observation carries nothing below d = 1
  (CONJECTURED as a general statement; COMPUTED in the cases above).

## 4. Verdict detail

The asymmetry is real (PROVED), but the form sees only its γ = 0 shadow, the Perron direction and the pole that cancels
it. Z/2 frustration helps DH at low frequency, is shared by 11a, and does not predict where or how hard DH fails. The
version that does locate the failure, U(1) coherence at γ ≈ 85, is the zero sum. SPECULATIVE: any frustration invariant
that sees σ = ½ would be U(1)-valued and global in γ, which restates the explicit formula.

## Reproduce

```
cd gate7/frustration; PY=[local engine dir]/venv/bin/python
$PY t_validate.py 1.0 16                  # genuine L-functions positive; arch patches sane
$PY weil_scan.py 16 0.4 2.0 0.1           # Q2 table (out/weil_scan_K16_0.4_2.0.json), ~12 min
$PY frust.py 0.125 0.5 2.0 0.25 30        # Q1 tables (out/frust_h0.125_0.5_2.0.json)
$PY decomp.py 16                          # mass / Laplacian split (out/decomp_K16.json)
```
Limits: K = 16 resolves neither gate 3's 1.713 failure (1e−30) nor margins below about 1e−17. The failures of
counterfactual sets are failures in a subclass, so they are valid. Positivity of genuine sets at K = 16 is evidence, not
proof. Random sets use χ₅'s archimedean factor (ζ's without poles has constant −5.37 and fails trivially).
