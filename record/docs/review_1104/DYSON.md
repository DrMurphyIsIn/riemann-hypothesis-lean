# DYSON (2026-11-04): Lee–Yang, quasicrystal and Dyson-programme variations against the walls

Creative scout, read-only. AI work, not reviewed by bb. conjecture1_proved = False. Nothing here is progress on RH.
Sources read at source this session (alphaXiv): Kozitsky–Holovatch 2607.16958; Newman–Wu 1708.08820 and 1901.06596;
Alon–Kummer–Kurasov–Vinzant 2407.11184; Borcea–Brändén II 0809.3087; Rodgers–Tao 1801.05914; Schumayer–Hutchinson 1101.3116;
Sra 2611.02944 (2 Nov 2026); Liu–Mao 2610.04972; Nguyen–Vishnyakova 2212.05692; Liu–Sinclair–Srivastava 1807.06577.
Labels: CITED-READ (location given), CITED-RECORD (file:§), FROM MEMORY (not load-bearing), PROVED (elementary, written here,
unaudited), COMPUTED (scratch directory script `dyson/turan_emn.py`, mpmath 40 digits, single thread, uncertified).

## 0. The walls, and what the record already closes in these directions

Walls (a) twist-invariance (KT74), (b) archimedean-only = DH-shared, (c) t = 0 value = RH; F0 (prime-side mass ~4e^{R/2}, KT38);
Lemma D (dq1/P2/memo.md:212, positive line kernel gives no power-saving approximation); QC-1 (truncations not Lee–Yang,
Euler products Lee–Yang only on Re s = 0, qc1/gates/gate0.md item 4); Curie–Weiss (ly1/gates/gate0.md item 4; P2 O4/O25 FAILS);
Calogero (R3 Lemma U: the zero flow is a bijection, no monotone real-forcing functional, REVIEW_DQ1_DIVE §3).

Already closed in the record and NOT repeated below (pointers): the Ising-behind-ζ programme and Knauf's chain (ly1/A/map.md
§1–2: zeros are Fisher-plane poles past the transition); Newman–Wu closure with Euler-measure approximants Φ* ∗ ν_{p₁} ∗ … (dq1/S1
C3: exponential tails, poles at Im z = ±½, never in class X); the Pólya transfer λ_k = b_k/b*_k (S1 §2.1: not a multiplier
sequence, DH-blind); Borcea–Brändén on the Bohr lift (S1 N.2(b): polydisc stability rotation-invariant, KT74); Gonçalves/Vedana
exponential-growth classification (R2: membership ⇔ GRH for pole-free L; DH in the strip class); Schoenberg dual at time t (R4 K2:
PF_k of S_t, DH passes PF₁, PF₂, Toeplitz 3–6); Jensen/GORZ (search2/M2 §5: EP5-blind to d ≤ 8); Hankel/Toeplitz ⇔ RH (nip1 §1.6,
KT39, KT63); de Branges positivity FALSE for ζ (nip1 §1.2, Conrey–Li, T2 CERTIFIED); model sets (S3: rank lemma; R2* OPEN);
Hardy-form truncations D_N + χD_N(1−s) (LY-1 Thm B, R1 L2, QC-1 T4/T5); backward heat as a device (Y4 NG(d), KT57).

## 1. Ranked ideas

### 1. Unconditional kernel-side positivities of Ξ (EMN/GHS, PF orders, infinite log-concavity) — a derived sign family that
### escapes (a), and the exact law of its blindness

**Object and claim.** Three unconditional theorems of the last five weeks, none in the record (grep: Sra, Liu–Mao, "infinite
log-concavity", "reciprocal law" absent):
- Sra 2611.02944 (CITED-READ pp. 1–3, Thm 1.1–1.2): the densities Θ on (0, ∞) and Λ on ℝ with Laplace transforms 1/ξ(½+√s) and
  1/Ξ exist WITHOUT RH, are strictly log-concave (= PF₂, zeros used only to height 100), and are PF_{k*} with
  k* = 1 810 540 931 075 using the Platt–Trudgian verification. Converse (Thm C.11, Cor. C.12, CITED-READ p. 33): "if either density
  is PF_k then every zeta zero lower than the (k+2)-nd lies on the critical line"; more precisely Λ ∉ PF_{d_Λ+1} with
  d_Λ = N₀(Γ−) + …, Γ = the height of the lowest off-line zero.
- Liu–Mao 2610.04972 (CITED-READ pp. 1–3, Thm 1.1): (λ_n), λ_n = ξ^{(2n)}(½)/(2n)!, is strictly infinitely log-concave,
  unconditionally (Brändén 2011: LP with nonnegative coefficients ⇒ infinitely log-concave, so this is RH-necessary). Inputs: the
  positive moment representation λ_n = ∫K(t)t^{2n}dt (theta kernel, Lemma 2.3), saddle-point estimates, interval arithmetic for
  n ≤ 12016. No zeros, no Euler product.
- Newman 1991 (Constr. Approx. 7; FROM MEMORY, not on arXiv): V = −log Φ has V′ convex on [0, ∞) — the Ellis–Monroe–Newman
  single-site class, i.e. the GHS inequality for a hypothetical ferromagnet with a-priori measure Φ. COMPUTED here: V‴ ≥ 0 on a
  grid of [0, 1.2] (min −2.7·10⁻⁵⁶ at u = 0, i.e. 0 by evenness), consistent. Φ ∈ PF₂ is Csordas 1998 Cor. 2.11 (CITED-SECOND via
  Sra p. 7).

The idea: treat this family as the programme's "derived sign" on the ADDITIVE side (theta over n, not a Dirichlet polynomial), and
calibrate it, which none of these authors do.

**Walls.** Escapes (a): these are properties of Φ(u) = Σ_n φ_n(u) and of its moments; a prime twist a(n) → χ(n)a(n) destroys the
termwise positivity of the theta kernel (for q > 2π/3 the n = 1 term of a conductor-q kernel is already negative near u = 0,
PROVED by inspection of 2πn²e^{2u}/q > 3), so no torus statement is involved. Hits (b) in refined form, and here the law is exact
(PROVED from Sra Thm C.11 plus the Hadamard product): a finite-order coefficient or PF inequality sees an off-line zero
ρ = ½ + δ + iγ only through Σ_ρ ρ′^{−2k} = Σ|ρ′|^{−2k}cos(2k arg ρ′), ρ′ = γ − iδ, so an order-k test is sensitive only when
k ≳ π γ/(4|δ|) for a lone pair, and the PF order of the reciprocal law fails exactly at N(Γ) + O(1), the INDEX of the first off-line
zero. DH: γ = 85.70, δ = 0.3085, N(Γ) = 28 zeros below (its off-line pair is the 29th/30th occurrence); so Λ_DH ∉ PF_{≈30} while
Λ_DH ∈ PF_k for small k. For ζ a hypothetical off-line zero above 3·10¹² has index > 10¹³: every reachable order is blind. This is
KT63 ("finitely many ⇒ none") in PF language: finite PF order = finite verification, with the exact exchange rate. Not (c) (no
flow, no limit) but RH-equivalent only at order ∞ (Sra Prop. A.1 (vii)–(viii), CITED-READ p. 16).

**Six requirements.** (1) definitions, not constructions; (2) MET: the sign is log-concavity/total positivity, not Weil; (3) FAILS:
no Euler product (Liu–Mao use only K ≥ 0); (4) FAILS; (5) MET (n² in the theta kernel); (6) FAILS (modulus-type).

**Closed in the record?** No. Adjacent: R4 K2 (the t > 0 version), nip1 §1.6 (order ∞), search2/M2 §5 (Jensen), KT63.

**Decidable first test (calibrated).** Compute, with Arb enclosures of the coefficients, (i) the PF order of Λ_F (Hankel/Toeplitz
minors of the reciprocal density) and (ii) the m-fold log-concavity of (λ_n^F) for n ≤ 400, m ≤ 14, for F ∈ {ζ, L(·,χ₅), DH, EP5,
G}. Prediction (so the test can fail): ζ and χ₅ pass everything; DH passes (ii) and passes (i) up to order ≈ 30 and FAILS at the order
predicted by Thm C.11 from its certified zero list (W1 gate3 / Berzai layer); EP5 fails at the kernel level (Φ_EP5 < 0 on [0, 0.3],
CITED-RECORD search2/M2 §5 [1]) or at the first orders. If DH fails earlier than predicted, Thm C.11's accounting is wrong and
the test is informative; if everything passes to order 400, the family is confirmed (b)-blind at every computable order. ζ(s − 0.3):
n/a (no even kernel; the test uses the FE). Cost: hours, mpmath/Arb.

**Telperion.** Yes, fully certificate-shaped: `PSDFormEmitter` (k×k Hankel/Toeplitz minors ≥ 0 at exact rational enclosures),
`InterlacingEmitter` (Newton inequalities of DH's Jensen polynomials where real-rooted), `SturmPositiveEmitter` for Sra's
generalised Laguerre L_n[Ξ](x) ≥ 0 on an interval, `IntervalBracketEmitter`/`AlgebraicBracketEmitter` for the coefficient
enclosures, `WindingBoxZeroEmitter` for the DH zero count that fixes the predicted failure order. The order-∞ statement is not
emittable (it is RH).

**Honest verdict.** A genuine, unconditional, Weil-independent sign family, new to the record, with a PROVED exchange rate
"order k ↔ zeros below the k-th". It is a zero-detector of KT63 type, not a sign source; its value is the calibration table and the
law, which the literature lacks.

### 2. Pólya's theta-term approximants ARE the Hardy-form truncations; ferromagnetic coupling of prime sites is undefined;
### the one decidable object left is the certified Λ(ξ*_N) ladder (DQ-1 H0 on the theta side, never run)

**Object and claim (PROVED, elementary Mellin).** In the Rodgers–Tao normalisation Φ(u) = Σ_n φ_n(u),
φ_n(u) = (2π²n⁴e^{9u} − 3πn²e^{5u})e^{−πn²e^{4u}} (CITED-READ 1801.05914 eq. (3)). With v = e^{4u} and s = ½ + iz/2,
∫_ℝ φ_n(u)e^{izu}du = ½ s(s−1)π^{−s/2}Γ(s/2) n^{−s} exactly (the two terms give Γ(9/4 + iz/4) and Γ(5/4 + iz/4), both
proportional to n^{−1/2−iz/2}; the polynomial factor assembles to s(s−1)/2). Hence Pólya's symmetrised N-term approximant
ξ*_N(z) := Σ_{n≤N}∫(φ_n(u) + φ_n(−u))e^{izu}du equals G(s)D_N(s) + G(1−s)D_N(1−s), G(s) = ½s(s−1)π^{−s/2}Γ(s/2),
D_N = Σ_{n≤N}n^{−s}: LY-1's holomorphic Dirichlet lift, R1 L2's object, QC-1's T4 (CITED-RECORD qc1/Q1/screen.md:101). Pólya's
ξ* (S1 §1.2, N = 1) is the n = 1 case. Consequences, all CITED-RECORD: torus-wide HB fails for N ≥ 3 at every height (LY-1 Thm B,
ly1/A/map.md:224–231); the limiting real-part set of off-line zeros is the twist-invariant torus set Σ_N (R1 L2); the N = 2 case
is the only one with an all-σ torus bound (1 ≥ 2^{−σ}), so ξ*_2 is the single approximant that could be real-rooted. Hejhal 1990
("On a result of G. Pólya concerning the Riemann ξ-function", J. Analyse Math. 55; FROM MEMORY, unread, not on arXiv) studied
exactly these approximants.

Direction 1's literal construction (couple the local Euler measures ν_p of S1 C3 ferromagnetically) is not merely in the wrong
regime: it does not exist (PROVED). ν_p sits on (log p)ℤ with weights ≍ p^{−|k|/2}; the Gibbs tilt e^{J s_p s_q} with J > 0 has
Σ_{k,l} p^{−|k|/2}q^{−|l|/2}e^{J kl log p log q} = ∞. Newman's Theorem 11 / Lieb–Sokal need ∫e^{bs²}d|μ₀| < ∞ (CITED-READ
1901.06596 p. 11, Thm 11; 1708.08820 Def. 6), i.e. sub-Gaussian sites; the only way to make a prime site sub-Gaussian is a
Gaussian factor e^{−tu²}, which is the heat flow, and then the coupling is P2's N-replica Curie–Weiss (O4/O25: FAILS, (c)).
Kozitsky–Holovatch's "coupling induces Lee–Yang" (CITED-READ 2607.16958 pp. 2–4) is a dimer mechanism: pair the sites, prove the
two-site function Ψ(x, y) = e^{κD_xD_y}Z₁(x)Z₁(y) factorises into two stable factors once cosh κ ≥ θ², then Lieb–Sokal for the
rest; it needs a uniform lower bound κ on every dimer (their condition (c), p. 3) and sub-Gaussian sites. Nothing in Φ's structure
(a MIXTURE Σ_n φ_n, not a product or convolution) offers dimers or couplings; the Lee–Yang machinery controls products and
convolutions (Newman–Wu Thm 1, Lieb–Sokal; CITED-READ), never mixtures.

**Walls.** Escapes nothing: ξ*_N is a torus object with the archimedean chirp (R1: freezing the chirp makes the phase one more
torus coordinate). (a) hits at N ≥ 3 by Thm B. The coupling lemma hits (c) through the heat regularisation.

**Six requirements.** (1) MET (a construction); (2) MET (Lee–Yang sign); (3) FAILS (no Euler product in D_N, and the Euler-product
model E_X is LY-1 Thm C); (4) FAILS (independent sites); (5) MET (n); (6) FAILS at N ≥ 3 (twist-invariant limit set).

**Closed in the record?** The objects, yes (LY-1 Thm B/C, R1 L2, O9/O26, QC-1 T4). The identification Pólya ⇔ Hardy form, the
non-existence of the ferromagnetic tilt, and the certified Λ(ξ*_N) ladder are new. REVIEW_PLAN_DQ1 §(c) stopped H0 for the
Dirichlet-polynomial models by a gate lemma; the theta-side objects are the same functions, so the same lemma applies to the
RH question, not to the computation.

**Decidable first test.** Certify Λ(ξ*_N) for N = 1, 2, 3, 5, 10 (ζ coefficients) and for the DH and χ₅ analogues: bracket by
bisection in t with Arb winding counts in boxes |Im z| ≤ 1, heights to 2000, as W1's cert_all.py did. Predictions: Λ(ξ*_1) ≤ 0
(Pólya, PROVED in S1 §1.2); Λ(ξ*_2) decided by the box count (no prediction; this is the one open point); Λ(ξ*_N) > 0 for
N ≥ 3 with the first non-real pair at the torus-predicted height; χ₅ indistinguishable from ζ (KT74); DH's analogue differs only
through its signed coefficients. Note Λ(ξ*_N) < ∞ for every N (zeros in a strip by Bohr's edge σ_N, de Bruijn's theorem), unlike the
hard theta truncation Φ_N (R1 L5, Λ = +∞ by the kink): the smooth truncation is the right finite model, which is why the ladder is
new. ζ(s − 0.3): n/a (FE used).

**Telperion.** `WindingBoxZeroEmitter` (arb_winding) for certified non-real counts; `LehmerPairEmitter` for the collision pair at
t = Λ(ξ*_N); `IntervalBracketEmitter` for the t-bracket; the Lean layer is DQ-1 H2's GenDeBruijn extension (finite exponential
sums, top-frequency dominance), listed in PLAN §2 H2, never built.

**Honest verdict.** Fake-blind by construction (KT74) and RH-blind in the limit; its product is a table, a small theorem
(Pólya = Hardy form; no ferromagnetic tilt on prime sites) and the H2 Lean piece. Ranked second because every step is decidable and
the identification removes a whole class of "coupling" proposals at once.

### 3. Stability preservers: Ξ = T_Φ[cos] collapses (KT1), and no ratio-type certificate for Ξ ∈ LP can exist (PROVED)

**Object and claim.** Pólya–Schur: Ξ(z) = Σ_k (−1)^k c_k z^{2k} with c_k = m_{2k}/(2k)!, m_{2k} = ∫u^{2k}Φ(u)du > 0, so Ξ is the
image of cos z under the multiplier z^{2k} ↦ (2k)! c_k z^{2k}, i.e. under the even multiplier sequence {m_{2k}}. By Pólya–Schur's
transcendental criterion (Borcea–Brändén II Thm 7.2 and Cor. 4.6, CITED-READ pp. 15, 20–21: T preserves real stability iff its
symbol G_T(z, ±w) is in the Laguerre–Pólya class; constant-sign multiplier sequences are exactly the stability-preserving diagonal
operators), the sequence {m_{2k}} is a multiplier sequence iff Σ m_{2k}z^{2k}/(2k)! = Ξ(iz) ∈ LP, i.e. iff RH. So "Ξ is a preserver
image of a stable object" is RH restated at the input (the preserver is RH, the object cos is trivial), or at the object (Euler
factors are stable on Re s = 0 only, QC-1; polydisc objects are twist-invariant, S1 N.2(b)). Lieb–Sokal's operator (Thm 8.3,
CITED-READ p. 23) likewise needs R(u, v) = ΣP_i(u)Q_i(v) already weakly Hurwitz stable: the sign is always in the input.

The only non-circular fragments of preserver theory are SUFFICIENT coefficient conditions. Hutchinson 1923: q_k := a_{k−1}²/(a_{k−2}a_k)
≥ 4 for all k ⇒ LP (CITED-READ 2212.05692 Thm B); every sharpening keeps a lower constant ≥ q_∞ ≈ 3.2336 (Katkova–Lobova–
Vishnyakova; Remark 2.3 there), even with monotone-decreasing q_k (their [17]: lim q_k ≥ q_∞ needed) or two-sided intervals
[α, 8/(α(4−α))] with α ≥ 1 + √5 (Thm 2.1). For Ξ in the variable w = z²: COMPUTED here r_k = c_k²/(c_{k−1}c_{k+1}) = 2.1497,
1.5941, 1.4057, …, 1.0585 (k = 1, …, 24), decreasing; asymptotically log r_n = g₀(n) < 9/(2n) for n ≥ 12000 (Liu–Mao Lemma 3.3(iv),
CITED-READ p. 31; r_n → 1 is also GORZ's δ(n)² → 0, CITED-RECORD search2/M2 §5). Hence (PROVED): no Hutchinson/Katkova–
Vishnyakova-type ratio condition, nor any condition requiring second quotients bounded below by a constant > 1, can certify
Ξ ∈ LP; the whole family is inapplicable to Ξ from k = 1 on.

**Walls.** The preserver route hits (c) by KT1 collapse; the sufficient-condition route is simply false for Ξ. Neither is fake-blind:
both are blind to everything.

**Six requirements.** None met beyond (5).

**Closed in the record?** The Bohr-lift version yes (S1 N.2(b)); the one-variable Pólya–Schur collapse and the no-ratio-certificate
theorem are new, small, and final.

**Decidable first test.** None needed; the computed ratios and the two citations decide it. For the record: emit the finite table
r_k < 1 + √5 (k ≤ 24) as exact rational facts from Arb enclosures of m_{2k}.

**Telperion.** `IntervalBracketEmitter` + `ExactFactEmitter` for the table; nothing deeper.

**Honest verdict.** RH restated (preservers) or dead (certificates). Ranked third only because it is a clean, citable closure of
direction 2 that the record lacked.

### 4. Dyson Brownian motion / heat flow, combined with window positivity: the heat family IS Weil's criterion on Gaussian tests,
### and every finite-order form is verification

**Object and claim (PROVED, one line).** Sra's H(t) := Σ_{ρ∈Z⁺}e^{−t(γ−iδ)²} (CITED-READ 2611.02944 p. 1) satisfies
H(u_i + u_j) = Σ_ρ ĝ_i(ρ′)·conj ĝ_j(ρ̄′) with ĝ_i(z) = e^{−u_i z²}, i.e. the Hankel kernel [H(u_i + u_j)] is the zero-side Weil
form Q(g_i, g_j) of Theorem K∞ (dq1/Z1/memo.md §2.4) on the Gaussian test family. Sra Prop. A.1 (CITED-READ p. 16): RH ⇔ H completely
monotone ⇔ [H(u_i+u_j)] PSD in every finite size ⇔ Θ, Λ ∈ PF_∞. So de Bruijn's heat flow seen from the Weil side is "Weil positivity
restricted to Gaussian (infinite-window) tests", and the de Bruijn–Newman constant is its strip-contraction post-processor (R4 L0).
Combination with Theorem N1 (nip1/SCOPE.md §2): a state-type source for the Gaussian family needs window L = ∞, where N1(a) is
Weil positivity itself; no finite window reaches it. Combination with the Λ_χ bounds: the conductor is a genuine second scale (F11)
and gave the unconditional Λ_χ → 0 rate (P5 §A; R3 C2); it does not feed back to ζ because the heat operator does not factor
over products (e^{−tD²}(fg) ≠ (e^{−tD²}f)(e^{−tD²}g); PROVED), so Λ(ζ_K) is not max(Λ_ζ, Λ_χ) and ζ_K's bound says nothing about ζ.
Rodgers–Tao's mechanism (CITED-READ 1801.05914 pp. 3–6, §9): backward flow for Λ < t ≤ 0, Hamiltonian H(t) with ∂_tH = −4E,
relaxation to local equilibrium, contradiction with CGGGH small gaps; Remark 2: for ANY t > 0 the zeros of H_t are spaced like an
arithmetic progression on average regardless of Λ (KKL Thm 1.14) — the de-crystallisation of R2 C1 and the Curie–Weiss wall in one
sentence. Dobner's proof avoids the flow (Remark 3): a Riemann–Siegel approximation to H_t exhibits off-line zeros for t < 0, i.e.
H_t at t < 0 behaves like a weighted Dirichlet polynomial, the twist-invariant class.

**Walls.** (c) for the order-∞ statements; (b) for the archimedean dominance region x ≥ exp(C/t); R3 U for monotone functionals;
KT57 for near-coincidence directions. Finite PF order of the Schoenberg dual S_t at time t (R4 K2) is, by Sra C.11 transported along
the flow, "the zeros of H_t below the (k+2)-nd are real" — Polymath15's architecture (verify low zeros, dominate high ones).

**Six requirements.** (2) MET only in the Gaussian-test reading, which is Weil; the rest FAIL.

**Closed in the record?** Yes in substance (R3 U, R4 L0/K2, Y4 NG(d), KT57, P2 O4/O25, P5); the Gaussian-test identification is a
new one-line remark that unifies R4 K2, Sra and the window programme.

**Decidable first test.** Finite-size Hankel PSD of H_F(t) computed from the PRIME side (explicit formula with Gaussian weights,
e^{−tγ²} ↔ Σ_n Λ(n)n^{−1/2}e^{−log²n/(4t)}/√t plus the archimedean term) for F ∈ {ζ, DH}, sizes k ≤ 40 on a u-grid in [0.01, 1]:
DH must FAIL at a size and u-range dictated by its pair at γ = 85.7, δ = 0.31 (the oscillating term e^{−tγ²}cos(2tγδ)e^{tδ²} of Sra
B.3). If DH passes all k ≤ 40 on the grid, the finite-size test is confirmed blind. ζ(s − 0.3): n/a.

**Telperion.** `PSDFormEmitter` on exact rational Hankel enclosures; `BraggAmplitudeEmitter`/`ZeroSumMajorantEmitter` for the
prime-side Gaussian sums with tails majorised. Certificate-shaped only at finite size, where it is verification.

**Honest verdict.** RH restated at order ∞; verification at finite order; (c) along the flow. Ranked fourth for the unifying
identity, not for promise.

### 5. Fourier quasicrystals beyond the classical class: nothing escapes F0; the higher-dimensional and strip classes change nothing

**Object and claim.** AKKV 2407.11184 (CITED-READ pp. 1–6): an FQ-set in ℝ^d is Λ(X, L) = {x : exp(2πiLx) ∈ X} for a strict
Lee–Yang variety X ⊂ (ℙ¹)ⁿ and L with positive d×d minors (Thm 2.3); Definition 1.1 requires |Λ ∩ B_R| + Σ_{ξ∈Λ′∩B_R}|c_ξ| ≤ CR^m
(polynomial growth of support AND spectrum mass); the spectrum is contained in {Lᵗk : var(k) < d}, of ℚ-rank ≤ n (Thm 2.6(2));
Lagarias/Lev–Olevskii: Delone FQ with translation-bounded transform is periodic in d = 1 (p. 2); Cor. 6.10: Λ(X, L) meets every
cut-and-project set in finitely many points. Every one of these is killed on ζ by F0 (prime-side mass e^{R/2}, KT38) or by the
finite ℚ-rank of the spectrum (S3 C3 rank lemma). Gonçalves' exponential-growth class and Vedana's strip class are the only
frameworks that admit ζ's growth, and there membership is GRH for pole-free L and DH sits in the strip class (R2, bb §1.2): (c) and
(b). The "non-uniformly-discrete, infinite-dimensional analogue fitting {±log p^k}" is the Bohr torus of all primes, i.e. wall (a)
(KT74); Favorov's infinite-frequency extensions need bounded spectrum and absolute convergence (ly1/A/map.md §4), which ζ violates.
Meyer's curious crystals and Guinand's measure: tempered iff RH (Arias de Reyna Thm 3, WALL-6 Q2).

**Walls.** F0, (a), (c). **Six requirements.** None. **Closed in the record?** Yes (WALL-6 Q1/Q2, S3, R2, KT38–KT43); AKKV's
definition is now CITED-READ with the exact growth clause, closing the "higher-dimensional" loophole explicitly.
**Decidable first test.** None: F0 is a theorem. **Telperion.** None. **Honest verdict.** Dead; the lens is faithful (WALL-6).

### 6. Primon / Riemann gas: Lee–Yang zeros never approach the Möbius point, and Fisher-zero theory has only convergence-side
### theorems (correlation decay ⇔ zero-free), the physics name of "the Euler product converges for Re s > 1"

**Object and claim.** Julia's boson gas Z_B = ζ(s), fermion gas Z_F = ζ(s)/ζ(2s), Bakas–Bowick parafermions ζ(s)/ζ(κs), Hagedorn
point s = 1 (CITED-READ 1101.3116 pp. 20–21): all FREE (product) systems; the record's §3 point stands (ly1/A/map.md:116). In the
fugacity z (per-site, Beurling-style pe^{−μ} = Julia 1994, p. 20), the finite-y fermionic gas Z_y(z, s) = Π_{p≤y}(1 + z p^{−s}) has
Lee–Yang zeros exactly at z = −p^{s}; on s = ½ + it these are −√p e^{it log p}, so |z + 1| ≥ √2 − 1 for every y, t (PROVED): the
Yang–Lee zero distribution in the fugacity plane never reaches the Möbius point z = −1 where 1/ζ lives, for any y; the thermodynamic
limit's "phase transition" is the Hagedorn line Re s = 1, and ζ's zeros are singularities of the continuation of a free energy
past the region where any ensemble exists. With ζ(s − 0.3) the same lemma holds with √p replaced by p^{0.8}: the lemma is blind to
the shift, i.e. content-free for zero location, as the brief's calibration demands. Fisher zeros: the one general theorem is Liu–
Sinclair–Srivastava Thm 1.2 (CITED-READ 1807.06577 pp. 2–4): the zero-field Ising model on graphs of degree ≤ Δ has NO Fisher zeros
in a complex neighbourhood of the correlation-decay interval ((Δ−2)/Δ, Δ/(Δ−2)); "very little is known about the zeros in terms of
the interaction parameter" (p. 2). Fisher's 1965 circles for the square lattice pass THROUGH the self-dual point (FROM MEMORY): self-
duality (= the functional equation) does not confine Fisher zeros to the self-dual locus, which is wall (b) with DH as the witness.
Knauf's Farey chain Z_N(s) = Σ_σ h_N(σ)^{−s} is a Dirichlet polynomial in Stern–Brocot denominators (CITED-RECORD ly1/A/map.md §2),
so its finite-N zero-free half-planes are twist-invariant (KT74) and its limit ζ(s−1)/ζ(s) is reached only for Re s > 2.

**Walls.** QC-1 item 4 (products Lee–Yang only where they converge), (a) for every finite chain, (b) for self-duality.
**Six requirements.** (3) MET trivially (the Euler product is the system) but only on its convergence side; the rest FAIL.
**Closed in the record?** Yes (ly1/A/map.md §2–3; QC-1); the Möbius-point lemma and the Liu–Sinclair–Srivastava citation are new.
**Decidable first test.** None worth running; the lemma is exact. **Telperion.** `AlgebraicBracketEmitter` for |−√p e^{iθ} + 1| ≥ √2 − 1
if anyone wants it kernel-checked. **Honest verdict.** Dead as a sign source; a physics restatement of the convergence half-plane.

## 2. Two cross-field remarks (not ranked)

- **Random-matrix "determinantal" positivity is Weil's form on specific tests.** Montgomery's F(α) ≥ 0 is Σ|Σ_γ w T^{iαγ}|²: a
  Weil-form value on a band-limited test (Bombieri's reading), and the Gaussian family of idea 4 is the same with heat tests. So every
  RMT/log-gas sign on the record (pair correlation, sine-kernel positivity, Dyson-gas energy) is either Weil (requirement 2 fails) or a
  statistic blocked by AH (CORE). None is a derived sign.
- **Newman's classification of Λ = −∞ (CITED-READ 1901.06596 Thm 10, p. 10):** H_{ρ,λ} is real-rooted for ALL λ iff ρ is two atoms
  or a φ⁴-type density Kt^{2m}e^{−αt⁴−βt²}Π(1 + t²/a_j²)e^{−t²/a_j²}; Φ is excluded by its super-exponential decay. Proposition 18
  (p. 17): measures with ∫e^{bt²}dρ = ∞ for all b have non-real zeros for every λ < 0. Tails decide the whole Λ-theory of a measure;
  the prime side enters only through the n-sum inside Φ. This is why every "ferromagnet of primes" either has undefined tilts (idea 2)
  or is the heat flow.

## 3. Summary table

| # | Idea | Escapes | Hits | Record | First test | Telperion | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Unconditional kernel-side positivities (Sra PF_{k*}, Liu–Mao ∞-log-concave, Newman EMN) + calibration | (a) | (b) at order k ↔ index of first off-line zero (PROVED) | new | PF order / m-log-concavity for ζ, χ₅, DH, EP5, G; DH must fail at order ≈ 30 | PSDForm, Interlacing, SturmPositive, IntervalBracket, WindingBox | derived sign, KT63-type detector |
| 2 | Pólya ξ*_N = Hardy-form truncation; no ferromagnetic tilt on prime sites; certified Λ(ξ*_N) ladder | — | (a) N ≥ 3, (c) via heat | objects closed (LY-1 B, R1 L2); identification + ladder new | Λ(ξ*_N), N ≤ 10, ζ/χ₅/DH; ξ*_2 undecided | WindingBox, LehmerPair, IntervalBracket; H2 Lean | fake-blind; small theorem + table |
| 3 | Preservers: Ξ = T_Φ[cos] collapse; no ratio certificate (r_k → 1 < q_∞) | — | (c) KT1 | new closure | table r_k < 1+√5 | IntervalBracket, ExactFact | RH restated / dead |
| 4 | Heat flow = Weil on Gaussian tests; finite PF order along the flow = verification | — | (c), (b), R3 U, KT57 | closed; identity new | prime-side Hankel PSD, DH fails at predicted size | PSDForm, Bragg, ZeroSumMajorant | restated |
| 5 | FQ beyond classical (AKKV, strip classes) | — | F0, (a), (c) | closed (WALL-6, S3, R2) | none | none | dead |
| 6 | Primon/Fisher: Möbius-point lemma; LSS zero-free ⇔ correlation decay | — | QC-1 item 4, (a), (b) | closed; lemma new | none | AlgebraicBracket | dead |

## 4. Files and computation

- This memo: review_1104/DYSON.md (md5 in the report).
- Script: scratch directory `dyson/turan_emn.py` (mpmath 40 digits, OMP_NUM_THREADS=1, < 2 min): Turán ratios r_k of c_k = m_{2k}/(2k)!
  for k ≤ 24 (2.1497 → 1.0585, monotone decreasing) and V‴ for V = −log Φ on [0, 1.2] (≥ 0 on the grid). Uncertified; no Lean,
  no git, no external code run.
- Nothing leaves the team.
