# DQ-1 wave 5 / Z1: the Hodge-index ladder (memo, 2026-11-01)

Agent Z1. Same-session AI work. Not reviewed by bb. conjecture1_proved = False. **Nothing in this memo is progress on RH.**
Brief: WAVE5.md §3 Z1 (read at e574af4a; Amendment 1 F1/F3 read at 2ad590b4 and applied). Inputs read in full: Y4/memo.md
(9d9dbd1b) §0–§11, REVIEW_Y4.md, Y1/memo.md (0438fab0) §0–§12, REVIEW_Y1.md, Y0/matrix_v2.md §3 Q1, Q6, §8–§9, WAVE4.md §1–§2.

**Labels.** PROVED = argued in full here, elementary. CERTIFIED = python-flint 0.6.0 ball arithmetic (Arb trust class), every
remainder enclosed, same-session code, unreviewed. COMPUTED = float decision or float number. RECORD = team file, file:line.
CITED-READ = read at source this session (alphaXiv, page/section given). FROM MEMORY = none is load-bearing.

---

## 0. One screen

1. **The zero-free certified inertia staircase exists (§3).** For ζ, DH, EP5, H and Gdiv, on the Legendre classes V_N(L) of
   Y1's engine, the EXACT negative index of both the Weil form Q and its pole-stripped part R = Q − r·POLE is CERTIFIED per parity
   sector by a two-sided compression (§2.1): ν₋ ≥ q from a verified Cholesky of −YᵀAY on the q bottom directions, ν₋ ≤ q from a
   verified Cholesky of XᵀAX on the remaining m − q directions. No zero of any function enters.
   - ζ: ν₋(Q|V_N(L)) = 0 and **ν₋(R|V_N(L)) = 1 exactly** at every rung run (N ∈ {32, 64, 128, 192}, L ∈ [0.8, 2.0]).
   - DH (no pole, R = Q): **ν₋ = 2 exactly** on V_192(1.75) (both sectors (95, 1, 0)); this upgrades the record κ_DH(1.75) ≥ 2
     (REVIEW_Y4 §3, Y1 §6.2) to an exact class count. Invisible (ν₋ = 0) on V_128(1.75); ν₋ = 2 on V_128(2.0).
   - EP5 (pole): ν₋(Q) = 2, **ν₋(R) = 3** on V_128(1.75) and V_192(1.75): the first class-level Hodge-index separation
     (ν₋(R_EP5) ≥ 2 against ν₋(R_ζ) = 1).
   - H (pole): ν₋(Q) = ν₋(R) at every rung (1 at V_64(1.15); 16 at V_128(1.75); 20 at V_192(1.75)). **The pole square is absorbed.**
2. **Why the pole square can be absorbed: the finite-class Hodge-index count (Lemma P, §2.2, PROVED).** For an invertible
   symmetric Q and a vector a, ν₋(Q − 2aaᵀ) = ν₋(Q) + [aᵀQ⁻¹a > ½]. Hence, per sector, ν₋(R) = ν₋(Q) + [π_e > ½] − [π_o < −½],
   with π = aᵀQ⁻¹a the pole pairing. Consequences: on any class where Q_F ≻ 0 (below F's own onset), ν₋(R_F) = 1 for EVERY F with a
   pole, exactly as for ζ; **the class-level Hodge-index count is never a sharper detector than the Weil index κ, and it can be
   blunter** (H on V_64(1.15): κ = 1, ν₋(R) = 1).
3. **Lemma K's infinite case is CLOSED (Theorem K∞, §2.4, PROVED).** Under (H1) the zeros lie in a vertical strip and (H2) the
   zero-counting function is polynomially bounded, the Krein index of the zero-side form equals the number of distinct off-line
   zeros, κ = N_off ∈ ℕ ∪ {∞}, with no finiteness or accumulation hypothesis. The construction: Gaussian packets centred at chosen
   off-line zeros, multiplied by real polynomials that kill the finitely many competitors in a height window and fix the phase,
   then truncated to [−L, L] by dominated convergence. The polynomial factor (z² + ¼) also kills the pole, which gives the HI
   version directly. **Consequence (Theorem HI′): for ζ, RH ⇔ ν₋(W_∞ − Σ_p W_p) = 1.** This removes the SKETCH that Amendment 1
   F1 flagged (Y4 B1). It is a reformulation of Weil's criterion (F7), not a mechanism.
4. **What interlacing gives and does not give (§2.3).** Lower bounds propagate: ν₋(R|V_N(L)) ≥ q ⇒ ν₋(R on C_c^∞(−L′, L′)) ≥ q
   for all L′ ≥ L and ν₋(R|V_{N′}(L)) ≥ q for N′ ≥ N. Upper bounds do not propagate from a class. For ζ the exact "= 1" is
   calibration (Amendment F3), except in one place: on C_c^∞(−L, L) for L ≤ 1.495, ν₋(R_ζ) = 1 EXACTLY and zero-free, because
   Y1's full-class certificate gives ν₋(R) ≤ 1 (Lemma P-0: PSD minus rank one) and the class witness gives ≥ 1.
5. **Lean (§6).** Telperion `interval_gram_inertia` boxes emitted and self-checked at n = 16 (V_32 sector, (15, 1), 812 KB) and
   n = 32 (V_64, (31, 1), 5 MB) for ζ's R_even, 2×2/4×4 compressions, a 3×3 compression of DH's R on V_192(1.75) with signature
   (1, 2) and of EP5's R_even on V_64(1.75) with (1, 2); the definite half (ζ's Q_even, n = 16 and 32) via Telperion's exact
   LDLᵀ `psd` checker rendered in the `psd_form` shape, since the symbolic `psd_form` emitter did not finish at n = 16 in 20 min.
   The lead builds (island v4.32.0 for the inertia prelude).
6. **B4 (visibility-length law): NOT a law; a scaling and certified class onsets (§4).** The packet construction gives
   L_vis ≲ (2/η)·log C(F, γ), i.e. η·L_vis = O(log C). The three certified onsets give η·L_vis = 0.528 (DH), 0.647 (EP5), 0.423 (H).
   The finite-class onsets in N are tabulated; X1's rule N ≳ γL is not sharp (DH is visible on V_128(2.0) with γL = 171).
7. **New avenue (read at source):** Suzuki, "Weil's quadratic form via the screw function", 2606.09096v3 (Sept 2026): λ_a is
   continuous in a (Thm 1.3), λ_a = log(1/a) + μ₁ − log 2π + ψ(2) − 1 + O(a) with a simple even ground state (Thm 1.4), the parity
   split λ_a = min(λ_a⁺, λ_a⁻) (eq. (4.10)), Q_W(v) = Q_G(Dv) (§8.1). Used here only as framing (§4.3): the windowed index jumps
   exactly where a continuous eigenvalue branch of A_a crosses 0. Also read: Carneiro–Ismoilov–Ramos, "Sign uncertainty and de
   Branges spaces", 2408.01186 (Thm 2, Thm 3, §1.5.1): a sign-uncertainty route to B4 was considered and set aside (§4.4).

**Reassortment pairings tried (WAVE5 §1):** Y1 A5 (class-Gram engine) × Y4 B5 (float pilot) = the staircase; Y4 A3 (HI) × Y1 B4
(Γ_C twins): the class engine already evaluates Γ_C fakes exactly, so at the class level B4 is moot and EP5's HI count is certified;
Y4 B1 (Lemma K infinite case) × Y0 Q1 (window index) = Theorem K∞; Y4 B4 × Y1 A2 (full-class certificates): the full-class
exact "ν₋(R_ζ) = 1" to 1.495.

---

## 1. Target, stated exactly

**Setting (RECORD: X1/memo.md:237–243 normalisation = W1 §1 = Y1 §2).** g ∈ C_c^∞(−L, L), ĝ(z) = ∫ g(u)e^{izu}du. The Weil form
Q^F(g) = r_F·POLE(g) + ARCH_F(g) − PRIME_F(g) is computed from the prime side; by the explicit formula it equals the zero side
Q^F(g) = Σ_z m_z ĝ(z) conj ĝ(z̄) over the zero multiset in the z-plane (CITED-READ 2606.09096 p. 13 eq. (3.1) for ζ; W1's
convention for the fakes, RECORD ww1/W1/crossings.md §1). The pole term is the rank-two hyperbolic form
POLE(g) = 2 Re(ĝ(i/2) conj ĝ(−i/2)); on real g in parity sectors it is +2|E|² (even) and −2|O|² (odd), E = ĝ_e(i/2), O = ĝ_o(i/2)
(Y1 §2 remark, bb PASS). Define

  R^F := Q^F − r_F·POLE   (the "Hodge-index form": archimedean minus prime, Y4 §2.6).

**Classes.** V_N(L) = polynomials of degree < N on [−L, L], Legendre-orthonormal, split into parity sectors of size m = N/2.
Y1's engine (y1_class.gram, copied unchanged, md5 1e4d5130) returns the Arb Gram of Q^F on V_N(L) from Λ_F(n), the Γ-data and the
pole, with every remainder enclosed (RECORD Y1 §3.1, §6.2; bb REVIEW_Y1 item 5). The pole Gram is POLE_jk = 2 r sgn a_j a_k on
same-parity pairs with a = pole_vec (y1_lib:199). R's Gram is Q's Gram minus that.

**Target.** Certify ν₋(R^F|V_N(L)) EXACTLY (not only ≥) for F ∈ {ζ, DH, EP5, H, Gdiv} on a ladder of (N, L); state what each rung
implies for larger classes; emit the Lean side; attack B4 and Y4 B1.

---

## 2. Theory (all PROVED here unless labelled)

### 2.1 Lemma I (two-sided inertia by compression). PROVED.
Let A be a real symmetric m × m matrix, Y an m × q matrix with −YᵀAY ≻ 0, and X an m × (m − q) matrix with XᵀAX ≻ 0. Then
ν₋(A) = q, ν₊(A) = m − q, ν₀(A) = 0.
*Proof.* −YᵀAY ≻ 0 forces Y injective (Yv = 0 ⇒ vᵀ(−YᵀAY)v = 0 ⇒ v = 0), so A is negative definite on ran Y, dim q: ν₋ ≥ q.
Likewise A ≻ 0 on ran X, dim m − q: ν₊ ≥ m − q. A negative-semidefinite subspace W meets ran X only in 0 (a nonzero x ∈ W ∩ ran X
has xᵀAx > 0 and ≤ 0), so dim W + (m − q) ≤ m, i.e. every negative-semidefinite subspace has dim ≤ q; hence ν₋ + ν₀ ≤ q. With
ν₋ ≥ q: ν₋ = q, ν₀ = 0, ν₊ = m − q. □
This is what z1_inertia.py certifies: X, Y are the exact midpoints of approximate eigenvectors (any X, Y would do), the
compressions are enclosed in Arb, and each definiteness is a verified Cholesky floor (Y1 A7: λ_min ≥ c − ‖A − cI − L_mL_mᵀ‖_F,
bb PASS). The float eigen-decomposition only CHOOSES X and Y; a wrong choice makes a floor fail (fail-safe), never a wrong
certificate (R-label).

### 2.2 Lemma P (bordered-matrix inertia; the finite-class Hodge-index count). PROVED. (For bb: self-contained, check in isolation.)
Let Q be an invertible real symmetric m × m matrix, a ∈ ℝ^m, c > 0. Then
  ν₋(Q − c·aaᵀ) = ν₋(Q) + [aᵀQ⁻¹a > 1/c],   ν₋(Q + c·aaᵀ) = ν₋(Q) − [aᵀQ⁻¹a < −1/c].
*Proof.* M = [[Q, a], [aᵀ, 1/c]]. The Schur complement of the (2,2) entry is Q − c·aaᵀ, so In(M) = In(1/c) + In(Q − c·aaᵀ) =
(1, 0, 0) + In(Q − c·aaᵀ). The Schur complement of Q is 1/c − aᵀQ⁻¹a, so In(M) = In(Q) + In(1/c − aᵀQ⁻¹a). Compare the negative
parts: ν₋(Q − c·aaᵀ) = ν₋(Q) + [1/c − aᵀQ⁻¹a < 0]. (If aᵀQ⁻¹a = 1/c the scalar is 0 and Q − c·aaᵀ is singular; excluded by the
inertia certificate, which finds ν₀ = 0.) The second identity is the first with (Q, a) ↦ (−Q, a) and signs swapped. □
**Lemma P-0 (corollary, the Hodge shape).** If Q ⪰ 0 then ν₋(Q − c·aaᵀ) ≤ 1, and ν₋(Q + c·aaᵀ) = 0. (Subadditivity of ν₋; this is
Y4 HI (i) in finite dimensions.)

**Reading on the ladder.** Per sector, with π_e := aᵀQ_e⁻¹a and π_o := aᵀQ_o⁻¹a,
  ν₋(R|V) = ν₋(Q_e) + [π_e > ½] + ν₋(Q_o) − [π_o < −½].
- ζ: Q ≻ 0 on every rung, π_e, π_o > 0 and π_e ≫ ½ (Q_e has eigenvalues down to 10⁻¹⁰¹ while a is O(1)): ν₋(R) = 0 + 1 + 0 − 0 = 1.
- Any fake with a pole on a class where Q_F ≻ 0: the same count, ν₋(R_F) = 1. So **below a fake's own Weil onset the Hodge count
  cannot see it**, on any class.
- H on V_64(1.15): ν₋(Q_e) = 1, ν₋(R_e) = 1 ⇒ π_e < ½ (COMPUTED consequence, consistent with the eigenvalues: Q_e has a −0.31
  direction and R_e's bottom is the pole direction at −1.41). On V_128(1.75) and V_192(1.75): ν₋(R_H) = ν₋(Q_H) in both sectors.
- EP5 on V_128(1.75): ν₋(Q_e) = 1, ν₋(R_e) = 2 ⇒ π_e > ½; odd: 1 → 1.
- DH, Gdiv: r = 0, R = Q.
So the finite-class HI count is a function of (κ-type count, pole pairing) and carries no information beyond the Weil Gram plus
one scalar per sector. It is **not** an independent sign source (consistent with Y4's F7 reading and CORE (Sign source over Z)).

### 2.3 Lemma M (monotonicity; what a rung implies). PROVED, elementary.
(i) V ⊆ V′ ⇒ ν₋(A|V) ≤ ν₋(A|V′) (a negative-definite subspace of V is one of V′). So ν₋(R|V_N(L)) is non-decreasing in N at fixed
L, and ν₋(R on C_c^∞(−L, L)) is non-decreasing in L.
(ii) A certified negative-definite subspace of polynomials on [−L, L] yields one in C_c^∞(−L, L) of the same dimension: the
density step (Y0 Q1 (v), bb REVIEW_Y0; RECORD Y0/matrix_v2.md:401–404). Hence ν₋(R|V_N(L)) ≥ q ⇒ ν₋(R on C_c^∞(−L′, L′)) ≥ q for
every L′ ≥ L.
(iii) V_N(L) ⊄ V_N(L′) for L < L′ (a cut-off polynomial on [−L, L] is not a polynomial on [−L′, L′]), so the class counts need not
be monotone in L; the certified staircase in L is max_{L″ ≤ L, N′ ≤ N} q(L″, N′) (Y0 Q1 pass/fail rule).
(iv) **Upper bounds do not propagate from a class** (Amendment F3). ν₋(R_ζ|V_N(L)) = 1 says ν₋(R_ζ on C_c^∞(−L,L)) ≥ 1, which is
unconditional (REVIEW_Y4 item 4). The exact "= 1" propagates only where ν₋(Q) = 0 is known on the larger space: by Lemma P-0,
**ν₋(R_ζ on C_c^∞(−L, L)) = 1 exactly, zero-free, for every L ≤ 1.495** (Y1 A2 full-class Q ≥ c(L) > 0 gives ≤ 1; the V_32 witness
gives ≥ 1). This is the full-class windowed HI for ζ, and by (i) and HI′ it is what RH predicts at every L. It is calibration, not
evidence: every F with a pole and Q_F ≻ 0 on the window has the same count.

### 2.4 Theorem K∞ (Lemma K, infinite case). PROVED.
**Hypotheses on F.** Let Ẑ be the zero multiset of ξ_F in the z-plane (z = (ρ − ½)/i), with multiplicities m_z, symmetric under
z ↦ −z and z ↦ z̄.
- (H1) B := sup_{z ∈ Ẑ} |Im z| < ∞ (the zeros lie in a vertical strip; for ζ, B ≤ ½; for any F with an absolutely convergent
  Dirichlet series in some half-plane and a functional equation, B < ∞).
- (H2) N_F(T) := #{z ∈ Ẑ : |Re z| ≤ T} ≤ C_F (1 + T)^{A} for some A ≥ 0 (for ζ, N(T) ≪ T log T, classical; RECORD via X1's
  CITED-READ Trudgian entry, X1/memo.md:150).
**Which zoo objects satisfy (H1)–(H2).** (H2) holds for every F ∈ 𝔉: ξ_F is entire of order 1, so Jensen's formula gives
n(r) ≪ r^{1+ε} (classical; stated, not re-proved here). (H1): ζ, B = ½ (zeros in the open strip); DH and EP5, B < ∞ because
the Dirichlet series converges absolutely for Re s > 1 and is dominated by its leading term for Re s > σ₀ (DH: a(1) = 1,
|a(n)| ≤ 1, so σ₀ is any σ with ζ(σ) − 1 < 1, e.g. σ₀ = 1.73, B ≤ 1.23; EP5 likewise with its r_Q(n) ≤ 4·d(n) growth, an
explicit σ₀ exists), and there is no zero-free half-plane claim below σ₀ (Saias–Weingartner's zeros up to 1 + η_DH are inside
the strip); H = ζ(s)P(3^{−s}), B = ½ (ζ's zeros, plus P's zeros at Re s = 0.1252 and 0.8748). Gdiv is the full-divisor form with
NEGATIVE weights on the pole rows Re s ∈ {0, 1}: Theorem K∞ as stated assumes m_z > 0, but both halves go through for signed
multiplicities with N_off replaced by the number of distinct off-line points of the divisor (the (≤) half only uses that real
points carry positive weight, which holds since the poles are off the line; in the (≥) half the sign of m_z is absorbed into
the phase choice of P_j). So on Gdiv the certified index bounds the distinct off-line divisor count. TW has no functional
equation and is outside 𝔉 (RECORD W1); it is not used here.

For g in the Schwartz class, or in C_c^∞, the zero-side form Q(g₁, g₂) := Σ_z m_z ĝ₁(z) conj ĝ₂(z̄) converges absolutely, since
|ĝ(z)| ≤ C_k(g) (1 + |z|)^{−k} on |Im z| ≤ B for every k (k integrations by parts, ∫|g^{(k)}| e^{B|x|} < ∞). For g ∈ C_c^∞ it
equals the prime-side form by the explicit formula; κ_L and κ are the negative indices of §1 on C_c^∞(−L, L) and C_c^∞(ℝ).
Let N_off := #{distinct z ∈ Ẑ : Im z < 0} (= # distinct ρ with Re ρ > ½).

**Theorem K∞.** Under (H1)–(H2), κ = N_off (in ℕ ∪ {∞}), and κ_L ↑ κ as L → ∞. Moreover, for every n ≤ N_off the n-dimensional
negative-definite subspace can be taken inside V₀ = {g : ĝ(±i/2) = 0}, so that **ν₋(R) ≥ min(n, N_off) for every n**, where
R = Q − POLE. In particular N_off = ∞ ⇒ ν₋(R) = ∞.

*Proof.* κ ≤ N_off is Lemma K (≤) (Y4 §2.5, bb PASS). For ≥, fix n ≤ N_off and distinct off-line zeros a_1, …, a_n with Im a_j < 0;
write a_j = γ_j − iη_j, η_j > 0. Put W := 2B + 1 and ε ∈ (0, 1].
1. *Packets.* G_ε(x) := e^{−εx²/2}, Ĝ_ε(z) = √(2π/ε) e^{−z²/(2ε)}. For each j let K_j be the real-coefficient polynomial with simple
   roots at every w ∈ Ẑ ∖ {a_j, ā_j} such that either (α) |Re w − γ_j| < W and |Im w| ≥ η_j, or (β) w ∈ {a_i, ā_i, −a_i, −ā_i : i ≠ j},
   together with the conjugate of each such root (so K_j is real), and at ±i/2. These are finitely many roots by (H2). Put
   P_j(z) := K_j(z)(z − s_j)(z − s_j′) with real s_j, s_j′ chosen so that Re(P_j(a_j)²) ≤ −½|P_j(a_j)|²: possible, since
   arg(a_j − s) runs through (−π, 0) as s runs through ℝ, so two real factors realise every rotation in (−2π, 0), and P_j(a_j) ≠ 0
   because a_j is not a root. Define g_j by ĝ_j(z) := Ĝ_ε(z − γ_j) P_j(z), i.e. g_j = P_j(−i d/dx)[e^{−iγ_j x} G_ε]: Schwartz.
2. *Diagonal.* The pair {a_j, ā_j} contributes 2m Re(ĝ_j(a_j) conj ĝ_j(ā_j)). Since Ĝ_ε(−iη_j) = Ĝ_ε(iη_j) = √(2π/ε) e^{η_j²/(2ε)}
   and P_j(ā_j) = conj P_j(a_j), this is 2m (2π/ε) e^{η_j²/ε} Re(P_j(a_j)²) ≤ −m (2π/ε) e^{η_j²/ε} |P_j(a_j)|² =: −d_j e^{η_j²/ε}/ε.
   Every other term of Q(g_j) is bounded as follows, with w = t − iη′, |η′| ≤ B:
   - killed roots (α), (β), ±i/2: zero;
   - zeros with |t − γ_j| ≥ W: |ĝ_j(w) ĝ_j(w̄)| ≤ (2π/ε) e^{−((t−γ_j)² − η′²)/ε} |P_j(w)|² ≤ (2π/ε) e^{−1/ε}·e^{−((t−γ_j)² − W²)}
     |P_j(w)|², because with u = t − γ_j the exponent satisfies (u² − η′²)/ε ≥ 1/ε + (u² − W²) whenever W² − η′² ≥ 1 and
     ε ≤ 1 (and W² ≥ B² + 1, u² − W² ≥ 0); the sum over these zeros is
     ≤ (2π/ε) e^{−1/ε} S_j with S_j := Σ_{Ẑ} e^{−((t−γ_j)² − W²)}|P_j(w)|² < ∞ by (H2);
   - zeros with |t − γ_j| < W not killed, i.e. with |η′| < η_j: finitely many, each ≤ (2π/ε) e^{η′²/ε} |P_j(w)|²; relative to
     the target they are O(e^{−(η_j² − η′²)/ε});
   - the mirror pair {−a_j, −ā_j}: |Ĝ_ε(−a_j − γ_j)| = √(2π/ε) e^{−(4γ_j² − η_j²)/(2ε)}, relative size e^{−2γ_j²/ε}; if γ_j = 0 the
     pair coincides with {a_j, ā_j} and is the target itself;
   - on-line zeros: Σ_t m_t |ĝ_j(t)|² ≤ (2π/ε) Σ_t e^{−(t−γ_j)²/ε}|P_j(t)|² ≤ (2π/ε) S_j′ with S_j′ independent of ε ≤ 1.
   Hence Q(g_j) = −d_j e^{η_j²/ε}/ε (1 + o(1)) as ε → 0.
3. *Off-diagonal.* For i ≠ j, Q(g_i, g_j) = Σ_z m_z ĝ_i(z) conj ĝ_j(z̄). The terms at z ∈ {a_i, ā_i, −a_i, −ā_i, a_j, …} vanish
   because P_j kills a_i, ā_i, −a_i, −ā_i and P_i kills a_j, … . For a remaining zero w: if |t − γ_i| ≥ W or |t − γ_j| ≥ W, one
   Gaussian factor is ≤ e^{−(W² − B²)/(2ε)} ≤ e^{−(B² + ½)/ε} and the other ≤ e^{B²/(2ε)}, so the product is ≤ e^{−1/(2ε)}·(summable
   weights); if both |t − γ_i|, |t − γ_j| < W, then w is not killed only if |η′| < min(η_i, η_j), and the term is
   ≤ (2π/ε) e^{η′²/ε}|P_i(w)P_j(w̄)| = o(e^{(η_i² + η_j²)/(2ε)}). So Q(g_i, g_j) = o(√(d_i d_j) e^{(η_i² + η_j²)/(2ε)}/ε).
4. *Negative definiteness.* With D = diag(d_j e^{η_j²/ε}/ε), the Gram M = (Q(g_i, g_j)) satisfies D^{−1/2} M D^{−1/2} = −I + o(1)
   entrywise as ε → 0. Fix ε with ‖o(1)‖ < 1: M ≺ 0, so Q is negative definite on span{g_1, …, g_n}, dimension n (the packets are
   linearly independent since M is definite). All ĝ_j vanish at ±i/2, so the span lies in V₀, where R = Q.
5. *Truncation.* Let χ ∈ C_c^∞(−1, 1), χ = 1 on [−½, ½], and g_j^{(L)} := g_j·χ(·/L) ∈ C_c^∞(−L, L). For |Im w| ≤ B and L ≥ 1,
   |ĝ_j^{(L)}(w)| ≤ ‖(g_jχ_L)^{(k)} e^{B|x|}‖₁/|w|^k ≤ C_k/(1 + |w|)^k uniformly in L (derivatives of χ(·/L) are bounded uniformly for
   L ≥ 1, g_j is Schwartz), and ĝ_j^{(L)}(w) → ĝ_j(w) pointwise. With k > A + 1, dominated convergence (H2) gives
   Q(g_i^{(L)}, g_j^{(L)}) → Q(g_i, g_j). The pole values ĝ_j^{(L)}(±i/2) → 0 likewise. So for L large the truncated Gram is
   negative definite: κ_L ≥ n, and on V₀^{(L)}-approximants R is negative definite up to the vanishing pole term; precisely,
   ν₋(R on C_c^∞(−L, L)) ≥ n for L large, since R(g^{(L)}) = Q(g^{(L)}) − POLE(g^{(L)}) and POLE(g^{(L)}) → 0 while the Gram of Q
   stays ≺ −½D. □

**Corollary HI′ (completing Y4 Theorem HI (iii); Amendment 1 F1).** For ζ (B ≤ ½, N(T) ≪ T log T, no real zero in (½, 1)):
ν₋(R) ≥ 1 unconditionally (REVIEW_Y4 item 4); RH ⇒ ν₋(R) ≤ 1 (Y4 HI (i)); and ¬RH ⇒ N_off ≥ 2 (ρ and ρ̄ are distinct) ⇒ ν₋(R) ≥ 2
(Theorem K∞ with n = 2). Hence **RH ⇔ ν₋(W_∞ − Σ_p W_p) = 1**, PROVED here (same session, unreviewed). **Status note
(Amendment 1 F1, lead's message):** the record says "RH ⇔ ν₋ = 1 is NOT established" because the infinite case was SKETCH. This
memo claims to close that case by Theorem K∞; until bb re-derives §2.4, the record stays at F1 and this corollary is a CLAIM
with a proof offered, not a result of record. It is a reformulation of Weil's criterion (F7) either way: the content of
"ν₋(R) ≤ 1" is exactly positivity, and nothing here is a sign source.

**Corollary (Y0 Q1 (iv), partial).** The reach question stays open: K∞ gives no bound on the L at which the n-th square appears,
because the truncation length depends on ε and on S_j, S_j′, i.e. on the zero side. See §4.

**What was wrong with the earlier route (why the SKETCH could not be finished as written).** Y4's amplification translates a
compactly supported h by τ, which multiplies ĥ(w) by e^{|Im w| τ} for EVERY zero, so zeros farther from the line than the chosen
pair always win as τ → ∞ unless the chosen pair has maximal displacement; when the supremum is not attained there is no such
pair. The Gaussian packet replaces translation by frequency localisation, which damps every zero at height distance ≥ W
super-exponentially regardless of its displacement, and kills the finitely many near competitors by polynomial factors.
Compact support is recovered afterwards by truncation.

### 2.5 Soundness checklist (WAVE4 §2 + WAVE5 §2)
| item | how it is met |
|---|---|
| R-round | floors via `.lower()` (chol_floor), Rayleigh quotients are Arb balls; rational boxes: lo = floor(lower end·10^D)/10^D, hi = ceil(upper end·10^D)/10^D, symmetrised outward (z1_box.box_of) |
| R-box | the Gram enclosures are Y1's (rigorous moments + exact product integration, bb PASS); compressions XᵀAX are Arb products of exact X with the enclosed A, valid for every A in the ball |
| R-cover | no covering argument here |
| R-vac | no Telperion `prove`; the emitted inertia theorems quantify over every G in a non-empty symmetric box (the emitter refuses empty or asymmetric boxes); the Lean statements in §6 have no unused binders |
| R-prec | no `∫` in the Lean layer |
| R-asrun | scripts and md5s in §7; the ladder runner and every job log are in Z1/out/ladder; nothing VOID |
| R-label | "exact" = both floors certified; "≥ q" = lower floor only; q_float is a float decision and is printed separately |
| R-ball | no logs or roots of balls containing 0; chol_floor only on balls whose midpoint pivots are positive |
| R-dir | lower bounds on ν₋ from negative-definite compressions, upper bounds from positive-definite ones (Lemma I); Lemma P's inequality direction checked on ζ (π_e ≫ ½ ⇒ +1) and H (no increase ⇒ π_e < ½) |
| R-tail | Theorem K∞ step 2: the tail majorant e^{−((t−γ)² − W²)}|P(w)|² is summable under (H2) for all heights |
| R-split | Theorem K∞ splits zeros into killed / near-smaller-displacement / far / on-line / mirror; the seam |t − γ_j| = W is covered by the far case (≥ W) and the near case (< W) |
| process | `ps -axo pid,command | grep z1_inertia` before launching; 2 workers; BLAS pinned; DONE files; jobs ≤ 30 min |

---

## 3. The staircase (CERTIFIED unless marked)

**3.1 Pipeline.** scripts/z1_inertia.py (md5 90cc02dc): for each (L, N) and F ∈ {ζ, DH, EP5, H, Gdiv}, Y1's `gram` (unchanged,
1e4d5130) gives the Arb Gram of Q^F on V_N(L); R^F = Q^F − r_F·POLE with POLE from y1_lib.pole_vec; each parity sector of Q and
of R goes through Lemma I (§2.1). Working precision 512 (N ≤ 64), 704 (N = 128), 768 (N = 192, L ≤ 1.75), 832 (1.9), 1024
(2.0). Entry radii: 1e−131 (512 bits), 1e−164 (704), 1e−180 (768); the smallest certified floor is ζ's Q_even at V_128(2.0),
2.1e−86, and at V_192(2.0) (see table), far above the radii. A pilot at L = 1.15 (N = 32: 2 s; N = 64: 11 s) preceded the ladder
(out/pilot). The ladder runner out/run_ladder.sh (e0bf65dc) uses two worker queues; every job has a DONE file and a log with
/usr/bin/time -l.

**3.2 Exact negative indices (ν₋(Q) | ν₋(R), both sectors summed; per-sector values [even, odd] where they differ from the
obvious split).** "exact" everywhere below means BOTH Lemma-I floors certified in both sectors (ν₀ = 0). Source:
scripts/z1_summary.py over out/ladder/*.json.

| L | N | ζ: ν₋(Q) \| ν₋(R) | DH | EP5: Q \| R | H: Q \| R | Gdiv |
|---|---|---|---|---|---|---|
| 1.0 | 128 | 0 \| 1 | 0 | 0 \| 1 | 0 \| 0 | 1 [1,0] |
| 1.15 | 128 | 0 \| 1 | 0 | 0 \| 1 | 1 [1,0] \| 1 [1,0] | 12 [7,5] |
| 1.3 | 128 | 0 \| 1 | 0 | 0 \| 1 | 4 \| 4 | 21 [11,10] |
| 1.495 | 128 | 0 \| 1 | 0 | 1 [1,0] \| 1 [1,0] | 8 \| 8 | 28 |
| 1.6 | 128 | 0 \| 1 | 0 | 2 [1,1] \| 2 [2,0] | 9 [5,4] \| 9 | 32 |
| 1.75 | 128 | 0 \| 1 | 0 | 2 [1,1] \| **3 [2,1]** | 16 \| 16 | 37 [19,18] |
| **1.75** | **192** | 0 \| **1** | **2 [1,1]** | 2 [1,1] \| **3 [2,1]** | 20 \| 20 | 55 [28,27] |
| 1.9 | 128 | 0 \| 1 | 1 [1,0] | 4 \| 5 [3,2] | 25 [13,12] \| 25 | 36 |
| 2.0 | 128 | 0 \| 1 | 2 [1,1] | 4 \| 5 [3,2] | 27 [14,13] \| 27 | 33 [17,16] |
| 2.0 | 192 | 0 \| 1 | 2 [1,1] | 4 \| 5 [3,2] | 33 [17,16] \| 33 | 49 [25,24] |

The remaining N = 192 rungs (ζ 0|1 at every L; DH 0 at 1.3, 1.495, 1.6 and 2 at 1.9; EP5 0|1 (1.3), 1|1 (1.495), 2|2 [2,0]
(1.6), 4|5 (1.9); H 4, 10, 13, 30 at 1.3, 1.495, 1.6, 1.9 with ν₋(R) = ν₋(Q); Gdiv 32, 42, 47, 51) and the N = 32, 64 rungs at
L ∈ {0.8, 1.0, 1.15, 1.3, 1.495, 1.6, 1.75, 1.9, 2.0} are in out/ladder (36 jobs, all 360 sector certificates exact). Small-N
highlights: ζ 0|1 at all 18 small rungs (one negative square, even sector); DH 0 at every N ≤ 128 rung with L ≤ 1.75 and at every
N ≤ 64 rung; EP5 on V_32: Q = 2 but R = 1 at L = 1.6 ([1,0]: the even pole square is absorbed AND the odd one is lost), R = 3 from
1.75; H on V_64(1.9): Q = 14, R = 15 (the only H rung where the pole adds a square); Gdiv on V_32: 1, 1, 4, 7, 9, 9, 11, 10, 10.
First certified class onsets (smallest N at which ν₋ ≥ 1 for the given L): DH: N = 192 at L = 1.75 (0 on V_192(1.6)), N = 128
at L = 1.9; EP5: N = 64 at 1.495, N = 32 at 1.6; H: N = 32 at 1.15; Gdiv: N = 32 at 0.8.

**3.3 Readings.**
1. **ζ.** ν₋(Q|V_N(L)) = 0 and ν₋(R|V_N(L)) = 1 EXACTLY on every rung, with the one negative square in the even sector (the pole
   direction, eigenvalue ≈ −2‖a‖²: −5.11 at L = 1.15, −9.06 at 1.75, −11.23 at 2.0) and ν₋(R_odd) = 0. This is what HI′ predicts;
   it is calibration (§2.3 (iv)): every pole-fake with Q_F ≻ 0 on the class gives the same.
2. **DH (r = 0).** Exactly 2 on V_192(1.75) (sectors (95, 1, 0) each; eigenvalues −2.213e−23 and −7.172e−21, the W1/Y1 witnesses,
   now with certified complements). On V_128: 0 up to 1.75, 1 (even only) at 1.9, 2 at 2.0 with eigenvalues −6.4e−37 and
   −3.0e−31. So the class sees the 85.70 ± 0.3085i pair at N = 192 from L = 1.75 and at N = 128 from L ≈ 1.9–2.0. The windowed
   parity asymmetry at (128, 1.9) is a class-resolution effect: the odd sector of V_128 does not yet resolve the pair.
3. **EP5 (pole).** Weil count ν₋(Q): 0 (≤ 1.3), 1 (1.495, even), 2 (1.6, 1.75), 4 (1.9, 2.0). HI count ν₋(R): 1 (≤ 1.495), 2 at
   1.6, 3 at 1.75, 5 at 1.9 and 2.0. At 1.6: even 1 → 2 (π_e > ½), odd 1 → 0 (π_o < −½): Lemma P acting in both directions in one
   rung. **ν₋(R_EP5) ≥ 2 is certified from V_128(1.6) on; ν₋(R_EP5) ≥ 3 from V_128(1.75) on**, against ν₋(R_ζ) = 1.
4. **H (pole).** ν₋(R) = ν₋(Q) on EVERY rung (1, 4, 8, 9, 16, 20, 25, 27, 33): the pole square is absorbed in the even sector
   (π_e < ½) and nothing is lost in the odd sector. H's periodic family of off-line zeros (one per 5.719 in height at
   displacement 0.3748) makes ν₋ grow roughly linearly in L·N.
5. **Gdiv (r = 0, full-divisor form).** Large indices from L = 1.15 on; the class count is NOT monotone in L at fixed N
   (37 → 36 → 33 at N = 128 for L = 1.75 → 1.9 → 2.0; 55 → 49 at N = 192) because V_N(L) ⊄ V_N(L′) (Lemma M (iii)); it is monotone
   in N at fixed L (37 → 55 at 1.75, 33 → 49 at 2.0), as Lemma M (i) requires. The certified staircase in L is the running max.
6. **Lemma P check (COMPUTED, scripts/z1_pairing.py on the saved N = 64 matrices at L = 1.15, 1.6, 1.75, 2.0).** For EP5 and H
   (spectra resolvable in float64) the float pairing reproduces every certified R-count from the certified Q-count: 16 of 16
   sector cases OK, e.g. H π_e = −0.11, −0.73, −1.12, −1.53 (< ½: absorbed), EP5 π_e = 1.98, 2440, 2.5e4, 1.3e8 (> ½: +1) and
   π_o = −1.885 at L = 1.6 (< −½: the odd square is lost). For ζ float64 cannot resolve Q's spectrum (down to 1e−101) and the
   diagnostic is void (spurious float negatives); the certified counts settle ζ.
7. **Cost.** 91–98 CPU-s per N = 128 rung (5 objects), 343 CPU-s at V_192(1.75) (768 bits), 390 at V_192(2.0) (1024 bits);
   peak RSS 2.0 GB. Total in §7.

**3.4 What each rung implies (Lemma M), stated exactly.**
- Lower bounds propagate to every larger class and every larger window: from the table, ν₋(R_DH on C_c^∞(−L, L)) ≥ 2 for all
  L ≥ 1.75 (already known from W1/Y1), ν₋(R_EP5 on C_c^∞(−L, L)) ≥ 3 for all L ≥ 1.75 (new; zero-free), ≥ 2 for L ≥ 1.6, ν₋(R_H)
  ≥ 33 for L ≥ 2.0, ν₋(R_Gdiv) ≥ 55 for L ≥ 1.75 (new). Each of these is also a certified lower bound on the fake's distinct
  off-line zero count N_off (Theorem K∞ / Lemma K (≤)): e.g. N_off(EP5) ≥ 2 and N_off(H) ≥ 33, N_off(Gdiv) ≥ 55 from the
  prime side alone, with no zero input.
- Upper bounds (the "exact" halves) are statements about V_N(L) only. ζ's exact 1 says nothing about V_{N′}(L) for N′ > N except
  ν₋ ≥ 1. The only propagating exact statement is §2.3 (iv): ν₋(R_ζ on C_c^∞(−L, L)) = 1 for L ≤ 1.495, from Y1's full-class
  positivity.
- The DH "= 2" on V_192(1.75) and the EP5 "= 3" are exact on their classes; on larger classes they are "≥".

---

## 4. B4: the visibility length (workaround attempted; outcome: a scaling, certified class onsets, no law)

**4.1 What Theorem K∞'s construction says about the onset (heuristic scaling; NOT a proved bound).** For one quadruple at
a = γ − iη, the packet ĝ(z) = Ĝ_ε(z − γ)P(z) is negative once its target term (2π/ε) e^{η²/ε}|P(a)|² beats the on-line mass
(2π/ε) S′ and the unkilled near terms, i.e. once e^{η²/ε} ≳ C(F, γ) := 2S′/|P(a)|² (the ratio of the local on-line zero mass to
the packet's value at the off-line zero). So ε ≈ η²/log C. In x-space the packet's weight at the off-line zero is
∫ e^{ηx − εx²/2}(…) dx, whose integrand peaks at x* = η/ε with width 1/√ε; the truncation at L keeps the peak iff
L ≳ η/ε + O(1/√ε) = (log C)/η + O(√(log C)/η). Hence
  **L_vis ≍ (1/η)·log C(F, γ)**: linear in 1/η, logarithmic in the local on-line density (≈ log γ/2π for ζ-like F) and in the
killing polynomial. The constant C needs the zero side (S′ is a sum over F's on-line zeros), so this is not a zero-free law and not
a certificate. It is the shape Y4 §4 reading 3 asked for, and it explains why the onset is "weak in η only logarithmically
through C, strong in 1/η".
- Certified onsets of the full form (RECORD ww1/W1/crossings.md:30–37; Y1 §6): DH 1.713 (COMPUTED onset; 1.75 certified),
  EP5 1.493945, H 1.129493. With η_DH = 0.3085 (zero 0.8085 + 85.70i, RECORD), η_EP5 = 0.433 (0.933 + 15.668i, RECORD Y0 Q1),
  η_H = 0.37479 (COMPUTED here from the inverse roots of P(T) = 1 − 2T + 9T² − 6T³ + 9T⁴: |α| = 2.6145, Re s = log|α|/log 3 =
  0.87479, period 2π/log 3 = 5.719 in t):
  η·L_vis = 0.528 (DH), 0.647 (EP5), 0.423 (H), i.e. log C ∈ [0.42, 0.65], C ∈ [1.5, 1.9]. H's periodic family (infinitely many
  zeros at the same displacement, one per 5.719 in height) cooperates and gives the smallest constant; EP5's isolated low pair
  the largest. Three points are not a law; the scaling is consistent with them.

**4.2 Certified class onsets in (N, L) (zero-free; from §3).** The staircase tabulates, for each fake, the first rung at which
ν₋ ≥ 1 is certified on V_N(L). X1's rule "N ≳ γL" (RECORD X1/memo.md:751–752) is an estimate, not a bound: DH is certified
negative on V_128(2.0) with γL = 171 > 128 (eigenvalues −6.4e−37 and −3.0e−31, floors certified, radii 2e−164), and invisible on
V_128(1.75) (γL = 150). The resolution onset in N therefore depends on L beyond γL. No N-law is claimed.

**4.3 Framing (new avenue, CITED-READ 2606.09096v3).** Suzuki's Theorem 1.3: the lowest eigenvalue λ_a of the self-adjoint
operator A_a representing Q_W on L²(−a, a) is continuous in a (p. 5); Theorem 1.4: for small a, λ_a = log(1/a) + μ₁ − log 2π +
ψ(2) − 1 + O(a), simple, with an even eigenfunction; and (4.10) λ_a = min(λ_a⁺, λ_a⁻) over parity sectors (p. 19). Consequently
the windowed Weil index κ_a of a fake is a non-decreasing step function of a whose jumps are zero crossings of continuous
eigenvalue branches; the onset a_vis is the first zero of λ_a, and Theorem 1.4 gives an explicit a-range where λ_a > 0 for every
F in the class (a lower bound on a_vis of the form a ≥ a₀(F) from the small-a asymptotics, if the O(a) constant is made explicit,
which the paper does not do). This is the first appearance in the team's record of a continuity theorem for the window
eigenvalue without parity restriction; it is the tool that would turn the ladder's class onsets into statements about the
continuous family, once the class-to-full-form gap is controlled. Not pursued further here.

**4.4 Sign uncertainty (CITED-READ 2408.01186, Carneiro–Ismoilov–Ramos).** Their (EP1): for a measure μ and exponential type δ,
the infimum of the last sign change r(F) over real entire F of type ≤ δ with ∫F dμ ≤ 0 and F eventually non-negative; Theorem 2
gives the sharp value ξ₁/… via the first zero of A = (E + E*)/2 for a de Branges E, and §1.5.1 applies it to the height of the
first zero of an L-function via the explicit formula with a bandlimited φ. Theorem 3 (p. 5): if μ has mass near 0 and
∫e^{ε|x|}dμ < ∞, then E(μ; δ) = 0 for every δ (no sign uncertainty). Attempt: read the visibility length as a sign-uncertainty
constant for the zero-side measure Σ m_z δ_z of F. Outcome: the zero-side measure is not a positive measure on ℝ when F has
off-line zeros (the hyperbolic pairs are exactly the non-positive part), so (EP1) does not apply as stated; what would be needed
is an indefinite (Krein-space) version of their Theorem 2, with the de Branges structure replaced by a Pontryagin one. Located,
not attempted: it is the Krein–Langer continuation problem again (their reference [8], the source Suzuki also cites), which is
not on alphaXiv and was not read.

---

## 5. Obstruction | workaround | outcome | next

| # | Obstruction | Workaround attempted | Outcome | Next |
|---|---|---|---|---|
| 1 | Y4 B5: the Krein-index pilot is float (Nyström) | Y1's zero-free class Gram + two-sided compression (Lemma I) | **WORKS**: exact inertia of Q and R certified per sector, 5 objects, ladder N ≤ 192, L ≤ 2.0 (§3) | V_256 at 1.75 for DH's second quadruple; EP5 ladder in L ∈ [1.45, 1.6] at finer steps |
| 2 | "ν₋ ≥ 2" is only a lower bound (DH at 1.75) | upper half of Lemma I on the 95-dim complement | **WORKS**: ν₋(DH on V_192(1.75)) = 2 exactly, no zero eigenvalue | — |
| 3 | HI count on a finite class does not separate H from ζ at V_64(1.15) | understand the count: bordered-matrix inertia (Lemma P) | **LOCATED, PROVED**: ν₋(R) = ν₋(Q) + [π_e > ½] − [π_o < −½]; the HI count is never sharper than κ; H's pole pairing is < ½ | none: it is a theorem about the finite-class HI, not a bug |
| 4 | Amendment F3: ζ's "= 1" is calibration only | pair with Y1's full-class certificates (Lemma P-0) | **PARTIAL**: ν₋(R_ζ on C_c^∞(−L, L)) = 1 exactly for L ≤ 1.495 (full class, zero-free); still calibration, since every pole-fake below its onset has the same count | a visibility law would be needed to make the ζ side evidential; none exists (§4) |
| 5 | Y4 B1 / Amendment F1: Lemma K's infinite case, accumulation | replace translation amplification by Gaussian packets × killing polynomials × truncation | **WORKS (PROVED)**: Theorem K∞, κ = N_off unconditionally under (H1)–(H2); HI′: RH ⇔ ν₋(R_ζ) = 1 | bb re-derivation; a Lean statement of the finite Gram step only |
| 6 | Y4 B4: no visibility-length law | (a) packet scaling; (b) certified class onsets; (c) Suzuki's continuity theorem; (d) sign uncertainty | **PARTIAL**: L_vis ≍ (1/η) log C(F, γ) (heuristic, C needs the zero side); three certified onsets give η·L_vis ∈ [0.42, 0.65]; no N-law | an explicit C from an N_F(T) bound (zero side; Riemann–von Mangoldt for the fake); or the indefinite sign-uncertainty problem (Krein–Langer) |
| 7 | Y0 Q6: no Lean replay of class certificates | Telperion `interval_gram_inertia` on the R boxes (indefinite, so accepted) and `psd_form` on Q (definite) | **EMITTED** at n = 16 and 32 (+ small compressions and DH's 3×3 at V_192) (§6, §7) | the lead measures the kernel time |
| 8 | Y1 B4: Γ_C twins need an archimedean multiplier | none needed at the class level: Y1's engine integrates W1's kernel for Γ_C exactly | **MOOT at the class level** (EP5's HI count certified) | full-class EP5 twin still needs B4 |
| 9 | Telperion inertia emitter is real-symmetric, island-pinned (Y0 Q1 E) | parity sectors are real symmetric; the island is the lead's | **no blocker for this memo** | — |
| 10 | 2-worker, 4 CPU-h envelope | ladder ordered by value; N = 192 only at L ≥ 1.3; prec per L | **within cap** (§7) | — |

---

## 6. Lean statement layer and Telperion emission (nothing built, no lean or lake run)

**6.1 Statements (Mathlib only; finite cores of Lemma I and Lemma P-0).** R-vac: every hypothesis is used; no `∫`; the binders
range over all vectors/subspaces and the statements are true as written.

```lean
import Mathlib

namespace DQ1.Z1
open Matrix

/-- Lemma I, lower half: if the compression −YᵀAY is positive definite, then Y is injective and A is negative
    definite on range Y (so ν₋(A) ≥ q = number of columns of Y). -/
theorem negdef_on_range_of_compress {m q : ℕ} (A : Matrix (Fin m) (Fin m) ℝ) (Y : Matrix (Fin m) (Fin q) ℝ)
    (hneg : ∀ v : Fin q → ℝ, v ≠ 0 → (Y *ᵥ v) ⬝ᵥ (A *ᵥ (Y *ᵥ v)) < 0) :
    Function.Injective (fun v : Fin q → ℝ => Y *ᵥ v) ∧
      ∀ x ∈ LinearMap.range (Matrix.mulVecLin Y), x ≠ 0 → x ⬝ᵥ (A *ᵥ x) < 0 := by
  sorry

/-- Lemma I, upper half: if A is positive definite on range X with X having m − q columns, then every subspace
    on which A is negative semidefinite has finrank ≤ q (so ν₋(A) + ν₀(A) ≤ q). -/
theorem finrank_le_of_posdef_on_complement {m q : ℕ} (A : Matrix (Fin m) (Fin m) ℝ)
    (X : Matrix (Fin m) (Fin (m - q)) ℝ)
    (hpos : ∀ v : Fin (m - q) → ℝ, v ≠ 0 → 0 < (X *ᵥ v) ⬝ᵥ (A *ᵥ (X *ᵥ v)))
    (W : Submodule ℝ (Fin m → ℝ)) (hW : ∀ x ∈ W, x ⬝ᵥ (A *ᵥ x) ≤ 0) :
    Module.finrank ℝ W ≤ q := by
  sorry
  -- for the lead: X is injective by hpos, so finrank (range X) = m − q; W ⊓ range X = ⊥ (a nonzero common x has
  -- xᵀAx > 0 and ≤ 0); hence finrank W + (m − q) ≤ m.

/-- Lemma P-0 (the Hodge shape in finite dimensions): PSD minus a rank-one term has negative index ≤ 1:
    every subspace on which Q − c·aaᵀ is negative definite has finrank ≤ 1. -/
theorem negindex_le_one_psd_sub_rank_one {m : ℕ} (Q : Matrix (Fin m) (Fin m) ℝ) (hQ : Q.PosSemidef)
    (a : Fin m → ℝ) (c : ℝ) (W : Submodule ℝ (Fin m → ℝ))
    (hW : ∀ x ∈ W, x ≠ 0 → x ⬝ᵥ (Q *ᵥ x) - c * (a ⬝ᵥ x) ^ 2 < 0) :
    Module.finrank ℝ W ≤ 1 := by
  sorry
  -- for the lead: on W ⊓ ker (a ⬝ᵥ ·) the form equals xᵀQx ≥ 0, so that meet is ⊥; ker has codimension ≤ 1.

end DQ1.Z1
```

**6.2 Telperion emission (files in Z1/out/lean; the lead builds; md5s in §7).**
- `interval_gram_inertia` (emit_interval_gram_inertia.py; prelude RHInertia over RHLinalg, island v4.32.0, real-symmetric only):
  a theorem `∀ G, IsHermitian G → lo ≤ G ≤ hi → posIndex = p ∧ defect = q` for a rational box. The emitter's exact self-checks ran
  (symmetric non-empty box, exact congruence, w·S < δ on both sides), so each emitted box is a refused-or-sound certificate.
  The box is the Arb enclosure of Y1's zero-free Gram rounded outward to D digits (CITED-INPUT hypothesis, Arb trust class).
- `psd_form` (emit_psd_form.py): `0 ≤ xᵀ(M_D − σI)x` by `ring; positivity` for ζ's Q_even on V_32(1.15), 16 variables, with
  the exact rational M_D (midpoint rounded) and σ a rational shift below λ_min; with Y0's `interval_weyl` every G in the box has
  xᵀGx ≥ (σ − n·w)|x|². (Y0 Q6's definite half.)
- Measured emission costs and Lean file sizes are in §7; the kernel time is the lead's measurement (Y0 Q6 asked for n = 16 and
  32 first).

**6.3 Emission outcomes (measured).**
| instance | emitter | signature / result | emission time | Lean size |
|---|---|---|---|---|
| ζ R_even V_32(1.15), 16×16 box, D = 60 | interval_gram_inertia | (15, 1), margins δ_X, δ_Y ≫ w·S | 1.7 s | 812 KB |
| ζ R_even V_64(1.15), 32×32 box | interval_gram_inertia | (31, 1) | 26.4 s | 5.06 MB |
| ζ R_even V_32(1.15), 4×4 / 2×2 compressions | interval_gram_inertia | (3, 1) / (1, 1) | 1 s each | 39 / 21 KB |
| DH R V_192(1.75), 3×3 compression (both parities) | interval_gram_inertia | **(1, 2)**: ν₋(R_DH\|V_192(1.75)) ≥ 2 | 258 s gram + 8 s | 23 KB |
| EP5 R_even V_64(1.75), 3×3 compression | interval_gram_inertia | **(1, 2)**: ν₋(R_EP5,even) ≥ 2 | 8 s | 29 KB |
| ζ Q_even V_32(1.15), M_D − σI, σ = 1.09e−21 | psd_form (symbolic sympy) | **did not finish in > 20 min; killed at the cap** (the symbolic completing-the-square on 16 variables with 60-digit rationals is the bottleneck) | — | — |
| same | telperion.psd exact LDLᵀ (find + verify), rendered in the psd_form theorem shape (z1_psd_fast.py) | PD, min pivot 5.5e−7, margin for the box σ − n·w = 1.09e−21 | 0.1 s (+ 1.1 s gram) | 167 KB |
| ζ Q_even V_64(1.15), σ = 1.48e−34 | same | PD, min pivot 5.5e−7 | 1.3 s (+ 7.8 s gram) | 967 KB |
Reading: the inertia boxes scale as n² literals × 60 digits (812 KB at n = 16, 5 MB at n = 32); the compressions are the practical
kernel targets (DH's and EP5's 3×3 carry the separating content); the definite half should go through the exact LDLᵀ path, not
the symbolic one (NEW BLOCKER B5).

---

## 7. Files, md5s, cost

**Code (Z1/scripts; as-run, unchanged after the runs they produced).**

| file | md5 | role |
|---|---|---|
| z1_inertia.py | 90cc02dc97d67df7f778847f93d804a3 | class Grams via Y1's engine; R = Q − r·POLE; Lemma-I inertia certificates per sector |
| z1_box.py | 7fbea3404f5a0b563f9a1413e44d2ace (edited once before its first run: par = 2 option) | rational boxes, Telperion certificates, Lean emission |
| z1_psd_fast.py | f66910dc7b3033a5858be14943f1952b | exact-LDLᵀ definite certificates via telperion.psd |
| z1_summary.py | d46d6d9d5dde9e3b0a24dfcd62f71542 | one line per rung from the JSONs |
| z1_pairing.py | 85fe014296380d2c214f94ffa114eeca | COMPUTED Lemma P check |
| y1_class.py (copy) | 1e4d5130bdd26be376fba9124669f9ab | Y1 A5, unchanged |
| y1_lib.py (copy) | 5c9279db2ca044afaf2b90214c137460 | pole_vec, chol_floor (Y1 A7) |
| y1_bandlib.py (copy) | c3f071e4d3a5485c379385269bc60a1f | abs_max_rect |
| x1copy/wcert.py, wobjects.py (copies) | 88af6ca3888abfa67b6967c20349b184, 39228e11f242e985922c36e15506f953 | W1's Arb constants, prime data, object table |
| out/run_ladder.sh | e0bf65dc9434922dd8fbfbad05468e07 | the two-queue runner |

**Outputs.** out/pilot/L1.15_N{32,64}.json (+ .log, .DONE); out/ladder/L{0.8,1.0,1.15,1.3,1.495,1.6,1.75,1.9,2.0}_N{32,64,128}.json
and L{1.3,1.495,1.6,1.75,1.9,2.0}_N192.json (36 jobs, each with .log from /usr/bin/time -l and a .DONE; ALL.DONE); out/lean/*
(Lean files, JSON boxes, logs). md5s of the Lean files:

| file (out/lean/) | md5 | content |
|---|---|---|
| DH_R_both_N192_L1.75_c3.lean | ada26199582275d04bf6cfe5017e637c | 3×3 compression of DH's R on V_192(1.75) (both parities), signature (1, 2): ν₋ ≥ 2 kernel-checkable; 23 KB |
| EP5_R_par0_N64_L1.75_c3.lean | 8fc7877c07a00d184f736caaec7e9cc0 | 3×3 compression of EP5's R_even on V_64(1.75), (1, 2): ν₋(R_EP5,even) ≥ 2; 29 KB |
| zeta_R_par0_N32_L1.15_box.lean | ea694d8f668170f452b416eb70c6f492 | 16×16 box of ζ's R_even on V_32(1.15), (15, 1); 812 KB (the n = 16 measurement file) |
| zeta_R_par0_N64_L1.15_box.lean | f7ec5d4a12d2d3ce43076d536a8a03c9 | 32×32 box of ζ's R_even on V_64(1.15), (31, 1); 5.06 MB (the n = 32 file) |
| zeta_R_par0_N32_L1.15_compress4.lean | 86aa524fd9627f7ed1948ac976f435e1 | 4×4 compression, (3, 1); 39 KB |
| zeta_R_par0_N32_L1.15_compress2.lean | ee6f2ac977983a562cdc57324c820890 | 2×2 compression, (1, 1); 21 KB |
| zeta_Q_par0_N32_L1.15_psdfast.lean | c650b701111a26bde34f1eb3de5c2563 | exact LDLᵀ (telperion.psd, verified) of M_D − σI, ζ Q_even V_32(1.15), 16 variables; 167 KB |
| zeta_Q_par0_N64_L1.15_psdfast.lean | 61e1468f4131461fa6acc1649bf751a1 | same at V_64 (32 variables); 967 KB |

JSON boxes (same basenames, .json): DH 765e78d9, EP5 b6b54df7, ζ box32 70a86b23, box64 80c5ebae, compress4 06beb95d, compress2
bd135a59, psdfast32 731a83c2, psdfast64 18fe3683. Scripts: z1_box.py 7fbea3404f5a0b563f9a1413e44d2ace, z1_psd_fast.py
f66910dc7b3033a5858be14943f1952b, z1_pairing.py 85fe014296380d2c214f94ffa114eeca.

All boxes use D = 60 digits (w = 5e−61 or 1e−60) against Arb radii ≤ 2.6e−143 (N = 32) and 2.2e−170 (N = 192): the rounding, not
the enclosure, sets w. The emitter's margin checks (w·S < δ on both sides) passed in every emitted case.

**Cost (measured).** Ladder + pilot: 3110 CPU-s = 0.86 CPU-h (36 + 2 jobs; the six N = 192 jobs are 2128 of it); emission: DH
V_192 gram + box 272 s, ζ/EP5 boxes and compressions ≈ 50 s, psdfast 12 s, and the killed symbolic psd_form ≈ 1200 s. Total
≈ 4650 CPU-s ≈ 1.3 CPU-h, within the 4 CPU-h cap; at most 2 workers at any time; peak RSS 2.0 GB; no job over 30 min.

---

## 8. NEW ASSETS and NEW BLOCKERS (one line each; file:line in this memo)

NEW ASSETS:
- A1 Lemma I, two-sided inertia by compression, and its Arb implementation: exact ν₋ of a Gram from two verified Choleskys — Z1/memo.md §2.1; scripts/z1_inertia.py:46.
- A2 The zero-free certified inertia staircase: 36 rungs × 5 objects × 2 forms × 2 sectors, all exact — §3.2; out/ladder/*.json.
- A3 DH: ν₋(Q|V_192(1.75)) = 2 EXACTLY (sectors (95, 1, 0)); ν₋ = 2 on V_128(2.0), V_192(1.9), V_192(2.0) — §3.3 (2); out/ladder/L1.75_N192.json.
- A4 EP5: ν₋(R) = 3 on V_N(1.75) for N = 32, 64, 128, 192 and = 5 at 1.9, 2.0; hence ν₋(R_EP5 on C_c^∞(−L, L)) ≥ 3 for all L ≥ 1.75, zero-free — §3.3 (3), §3.4.
- A5 Lemma P (bordered-matrix inertia): ν₋(Q − c·aaᵀ) = ν₋(Q) + [aᵀQ⁻¹a > 1/c]; the finite-class HI count = Weil count + pole pairing — §2.2.
- A6 Theorem K∞: κ = N_off with no accumulation hypothesis (Gaussian packets × killing polynomials × truncation), inside V₀ — §2.4; Corollary HI′ (claimed, status note) — §2.4.
- A7 Full-class exact HI for ζ: ν₋(R_ζ on C_c^∞(−L, L)) = 1 for L ≤ 1.495, zero-free (Y1 A2 + Lemma P-0 + class witness) — §2.3 (iv).
- A8 Certified zero-free lower bounds on distinct off-line zero counts of fakes from the prime side: N_off(EP5) ≥ 2, N_off(H) ≥ 33, N_off(Gdiv divisor) ≥ 55 — §3.4.
- A9 Telperion-certified Lean boxes: DH 3×3 (1, 2) on V_192(1.75); ζ R_even 16×16 (15, 1), 4×4, 2×2 on V_32(1.15) — §6.2, §7.
- A10 B4 scaling L_vis ≍ (1/η) log C(F, γ) from the packet construction, with η·L_vis = 0.528/0.647/0.423 on DH/EP5/H — §4.1.
- A11 New avenue read at source: Suzuki 2606.09096v3 (continuity of λ_a, Thm 1.3; small-a law, Thm 1.4; parity split (4.10)) — §4.3.

NEW BLOCKERS:
- B1 The finite-class HI count is blunter than κ whenever the pole pairing π_e < ½ (H at every rung; EP5 at V_32(1.6)): the Hodge-index form carries no information beyond the Weil Gram plus one scalar per sector — §2.2.
- B2 No visibility-length law: the packet constant C(F, γ) needs the zero side (an N_F(T) bound and the local on-line mass); no zero-free law in N either (X1's N ≳ γL is not sharp) — §4.1–4.2.
- B3 ζ's exact rungs are calibration only (Amendment F3); the only propagating exact statement is A7, and it holds for every pole-fake below its onset too — §2.3 (iv).
- B4 Theorem K∞ and Corollary HI′ are same-session PROVED, unreviewed; the record stays at Amendment F1 until bb re-derives §2.4 — §2.4.
- B5 Telperion's `psd_form` at n = 16 with 60-digit rationals is slow through sympy (see §6.3 for the measured outcome); the inertia boxes at n = 16 are 815 KB of Lean whose kernel time is unmeasured (the lead) — §6.3, §7.
- B6 Lemma P's float check is void for ζ in float64 (spectrum to 1e−101); a multiprecision pairing would be needed to quote π_e for ζ — §3.3 (6).

conjecture1_proved = False. Nothing in this memo is progress on RH.
