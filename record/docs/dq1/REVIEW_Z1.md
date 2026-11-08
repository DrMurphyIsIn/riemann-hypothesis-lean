# REVIEW_Z1: bb's review of wave-5 Z1 (Theorem K∞, Lemma P, the certified inertia staircase, Lean boxes)

2026-11-01. **AI review by bb, NOT an operator read-back.** I re-derived Theorem K∞, Lemma P and Lemma I by hand, read
z1_inertia.py, and re-ran copies of two rungs in bb's scratch directory (z1r/). No team file other than this one was written.

**Object.** Z1/memo.md **08a73ccc0f238a19c315ce3900e9cf6b** (512 lines), with:
- scripts/z1_inertia.py 90cc02dc;
- y1_class 1e4d5130 and y1_lib 5c9279db, both identical to Y1's reviewed copies;
- out/ladder.

## Verdict: CONFIRMED

**Theorem K∞ is PROVED**, re-derived. So **Corollary HI′, "RH ⇔ ν₋(W_∞ − Σ_p W_p) = 1", is now established**, in trust class T3 (an AI-written proof reviewed by one AI reviewer). It remains a reformulation of Weil's criterion (F7), not a sign source.

This supersedes Amendment 1 F1's "NOT established" and nit K-1 on KT76. How that is recorded is the lead's call (KT76 text, CORE, Z0's A144).

Lemma P, Lemma I and Lemma M are PROVED. F3 is respected. The staircase reproduces.

## 1. Theorem K∞ (§2.4), re-derived step by step

- **Coordinates.** z = −i(ρ − ½). The off-line quadruple {ρ, 1 − ρ̄, ρ̄, 1 − ρ} maps to {a, ā, −ā, −a}, a = γ − iη. Its pair {a, ā}
  contributes 2m·Re(ĝ(a)·conj ĝ(ā)) to Σ m_z ĝ(z) conj ĝ(z̄) ✓.
- **Packet value.** ĝ_j = Ĝ_ε(· − γ_j)P_j with real-coefficient P_j, and Ĝ_ε(∓iη) = √(2π/ε)·e^{η²/(2ε)}. So the target term is
  (2π/ε)e^{η²/ε}·2m·Re P(a)².
  - arg(a − s) sweeps (−π, 0) as s ranges over ℝ. So two real linear factors realise any phase mod 2π, giving Re P² ≤ −½|P|² ✓.
  - **K_j's root set excludes {a_j, ā_j}.** So choosing a_2 = −ā_1, the mirror (needed for N_off ≥ 2 from one quadruple), does
    not kill the target: P_1 kills {a_2, ā_2} = {−ā_1, −a_1} and P_2 kills {a_1, ā_1} ✓.
- **Error terms.**
  - **Far zeros (|u| ≥ W = 2B + 1).** (u² − η′²)/ε ≥ 1/ε + (u² − W²), since W² ≥ η′² + 1 and ε ≤ 1. That gives e^{−1/ε}·S_j with
    S_j summable by (H2) ✓.
  - **Near zeros.** The unkilled ones have |η′| < η_j, are finitely many, and are relatively O(e^{−(η_j² − η′²)/ε}) ✓.
  - **On-line zeros.** Their mass is ≤ (2π/ε)S′ with S′ independent of ε ≤ 1 ✓.
  - **Mirror.** It is killed by (α) inside the window and far otherwise. If γ_j = 0 it is the target itself ✓.
  - **Off-diagonal.** A far factor is ≤ e^{−(W² − B²)/(2ε)}, and the other ≤ e^{B²/(2ε)}. A near pair needs
    |η′| < min(η_i, η_j) ≤ ((η_i² + η_j²)/2)^{½} ✓.
- **Definiteness and truncation.**
  - **Gram.** D^{−½}MD^{−½} has diagonal ≤ −1 + o(1) (wording: the memo says "= −I + o(1)"; the bound is ≤, which suffices) and
    off-diagonal o(1). So M ≺ 0 ✓.
  - **Truncation.** g_j decays like e^{−εx²/2}, so the uniform bound |ĝ_j^{(L)}(w)| ≤ C_k(1 + |w|)^{−k} on |Im w| ≤ B holds. Dominated
    convergence (k > A + 1) then gives Q(g^{(L)}) → Q(g), and the pole values tend to 0, so R's Gram stays ≺ 0 for large L ✓.
- **Corollary HI′.**
  - ν₋(R) ≥ 1 unconditionally.
  - RH ⇒ ν₋(R) ≤ 1 (HI (i)).
  - ¬RH ⇒ a quadruple with γ ≠ 0 (ζ has no real zero in (½, 1)) ⇒ N_off ≥ 2 ⇒ ν₋(R) ≥ 2 (K∞ with n = 2, inside V₀) ✓.
  - **RH ⇔ ν₋(R) = 1.**
- **Hypotheses.** (H1) holds for ζ (B = ½) and for DH, EP5 and H (zeros in a vertical strip, from the dominant leading term
  plus the FE). (H2) is order 1. As stated, the Gdiv signed-multiplicity variant is an extension; I did not re-derive its (≥) half
  with signs (not load-bearing).
- **Nit K∞-1.** The "= −I + o(1)" wording, as above.

## 2. Lemma P, Lemma I, Lemma M

- **Lemma P (Haynsworth).** M = [[Q, a], [aᵀ, 1/c]]. Its two Schur complements give In(M) = (1,0,0) + In(Q − caaᵀ) and
  In(M) = In(Q) + In(1/c − aᵀQ⁻¹a) ✓. The second identity follows via −Q, with nonsingularity from ν₀ = 0 ✓.
- **Per-sector reading.** Even sector: R = Q − 2aaᵀ, threshold ½. Odd sector: R = Q + 2aaᵀ ✓.
- **Lemma P-0** is subadditivity ✓.
- **Lemma I** (two-sided compression) ✓.
- **Lemma M.** (i) monotone under inclusion; (ii) density; (iii) not monotone in L at fixed N; (iv) upper bounds do not propagate
  ✓ (Amendment F3 respected).
- **Nit M-1.** §0.4 and §2.3(iv)'s "ν₋(R_ζ on C_c^∞(−L, L)) = 1 exactly for L ≤ 1.495" extends to **L ≤ 1.75** by Y1's full-class
  1.75 certificate (REVIEW_Y1_L175 965a9b4c).

## 3. The staircase (§3)

- **Code.** z1_inertia.py implements Lemma I: exact rational X, Y (midpoints of approximate eigenvectors), compressions enclosed in
  Arb for every A in the ball, and verified-Cholesky floors (`chol_floor`, reviewed). A wrong float q only makes a floor fail
  (fail-safe) ✓. R = Q − POLE uses the same pole matrix y1_class adds ✓.
- **Reproduced (copies, same precision).** Every sector's exact count, q_float, and lower and upper floors are **identical** to
  Z1's ladder JSONs:
  - **DH on V_192(1.75)** (768 bits): Q = R = [1, 1], i.e. **ν₋ = 2 exactly**;
  - **EP5 on V_128(1.75)** (704 bits): Q = [1, 1], **R = [2, 1], i.e. ν₋(R) = 3**.
- **Precision and Z4's B5 (the lead's cross-check).**
  - y1_class.moments raises its own precision for the Legendre ball recurrence ("widen like (1 + √2)^m"). The amplification is
    inside the Arb balls, so it widens radii and is never a hidden float error.
  - Measured entry radii: ≤ 1.5e−158 at N = 192 / 768 bits (≈ 243 bits lost, matching (1 + √2)^192 ≈ 2^244); ≤ 1.4e−163 at
    N = 128 / 704; ≈ 1e−130 at N = 64 / 512; ≤ 1.2e−235 at N = 192 / 1024 (L = 2.0).
  - Every certified floor exceeds the radii by ≥ 57 orders of magnitude. The smallest is ζ's 7.9e−101 at V_192(1.75), and the DH
    floors are ~1e−31.
  - **Z1's rungs are clear of B5.** It bites at 320 bits for N ≳ 200, which Z1 never used. (The lead's "512/704 bits" holds for
    N ≤ 128; N = 192 ran at 768–1024.)

## 4. Lean (§6.1) and emission

- The three statements are TRUE as written:
  - negdef_on_range_of_compress;
  - finrank_le_of_posdef_on_complement (it remains true when m − q truncates to 0);
  - negindex_le_one_psd_sub_rank_one (true for any c, including c ≤ 0).
- There is no vacuity.
- A 3×3 compression with signature (1, 2) correctly certifies ν₋ ≥ 2.
- The boxes are not built (the lead's).

## 5. Other

- §4 (B4): "L_vis ≍ (1/η)·log C" is labelled a heuristic scaling, not a law ✓.
- Suzuki 2606.09096 is used as framing only ✓.

No RH-facing claim: HI′ is a reformulation, not progress. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
