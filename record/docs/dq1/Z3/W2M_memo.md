# DQ-1 wave 6, W2 (agent w2mid): the middle conductor range for unconditional Λ_χ < 9/32

w2mid, 2026-11-02. AI work by one agent. Not reviewed. No operator read-back. conjecture1_proved = False.
**Nothing here is progress on RH.** Every statement is about Λ_χ for real primitive Dirichlet characters; none is GRH.

Brief: WAVE6.md W2 (lead message). Inputs read to EOF: Z3/memo.md 44cd5258 (post-R1), REVIEW_Z3 e9cdbb52, REVIEW_Z3_R1, Y3/memo.md
3779ce49, WAVE5.md §2 (checklist), the published v2 paper §1 and §7 ([local path] 8135804d, read-only),
Z3/scripts z3_outer_sweep.py, z3_stepped_bound.py, y3_sweep.py, y3_cert.py, y3_big2.py, y3_big.py, p2z_small.py, z3_slab_measure.py,
z3_stepped_design.py, pilot_derivkernel.py, pilot_landing.py/.out (to EOF), Telperion arb_winding.py / arb_platt.py /
emit_winding_box_zero.py (headers). **Read at source this session (alphaXiv, pages of the PDF): Hakimoglu-Brown 2610.12803** pp.9–10
(the kernel inequality and the contact argument), p.12–13 (Thm 9), **pp.13–17 (Lemma 10 with Φ(D, r) (25), Prop 11 (31)–(32): G*
is an upper bound of ∂_pS, where S = −Im(H′_t/H_t)(x + ip) and ∂_pS = −Re(H′_t/H_t)′; Thm 12 with k_i (33))**, p.18 (Table 3),
pp.21–23 (the Bernstein certificate of Φ ≥ 0 after the compactification (34)–(36); scalar bounds in Arb at 160 bits).

Labels: **CITED-READ** (read at source, page given); **PROVED** (argument written here, unreviewed); **COMPUTED** (floats/mpmath,
or Arb values on a fixed grid that are not a cover); **CERTIFIED (Arb)** (0-failure cover, as-run code and md5 archived); **MODEL**
(a design formula standing in for a certifier that does not exist); **FROM MEMORY** (never load-bearing). Trust classes as in WAVE5
Amendment 1 F5: everything built on Y3/Z3 machinery is **T3** (AI-written proofs reviewed by one AI reviewer) with Arb certificates
(T2) and unrefereed preprints (T4); Lemma Z′ beyond 4·10⁵ carries both labels ("FGMPS Thm 4.3/Prop 4.18 for every m: our reading,
auditor-checked only").

Files: `dq1/Z3/w2m_*` (md5s §8). Every job one core, BLAS pinned to 1, at most 4 workers at once, longest job 15.4 min,
memory ≤ 37 MB per worker. **Compute total 0.90 CPU-h** (cap 2 without a go). No Lean, no lake, no git, no external code.

---

## 0. Outcome (the report in one table)

| # | Item (W2 brief) | Outcome |
|---|---|---|
| 1 | The uncovered range, exactly | **Unconditional Λ_χ < 9/32 is established only for odd m ≥ 9 500 000 and even m ≥ 21 000 000** (Theorem Z3-U, Arb class, T3 + the FGMPS reading; m ≥ 10⁸ by C2; the PUBLISHED record is weaker: odd ≥ 15 848 932, even ≥ 36 307 806, Remark U2). **Uncovered: odd 3 ≤ m < 9.5·10⁶ and even 5 ≤ m < 2.1·10⁷: 9 270 900 characters (2 887 661 odd, 6 383 239 even; w2m_count.json, exact), of which 9 027 729 have m > 4·10⁵.** The brief's premise that Z3-B's barrier is "certified per character with Telperion Arb winding boxes for m ≤ 4·10⁵" is **not the state of the record**: Theorem Z3-B is conditional on (B), and REVIEW_Z3 §2 states (B) is "not verified for any character"; Telperion has a generic rigorous winding routine but no evaluator of H_t^χ (Z3 blocker O-Z7). So m ≤ 4·10⁵ is uncovered too (242 characters with m ≤ 400 are partly covered by FGMPS's own D = 1 bounds: 136 of 242, CITED-READ via the published paper §1; 106 are not). §1. |
| 2a | Z3-B2 (corner slack of the floor) | Assessed, not attempted: its ceiling is the exact-floor stepped limit, **10^{6.6} (odd) / 10^{6.86} (even)** (Z3 pilot_landing §(2), COMPUTED, reproduced here as the slack-0.03 row of w2m_b3_design); that would leave 3 412 121 characters. One session of certifier work (P5 A.9.4 "version 2 in the corner"). §3.1. |
| 2b | Z3-B3 (derivative kernel) | **NEW, the one positive finding: on the UNIFORM route (x-uniform floor, no barrier, no zero input) H-B's Thm 12 at p ≈ 3.25–3.5 is worth 0.4–0.5 decades**, where Z3 had measured it only on top of Z3-B and only at p = 5/2 (where it gives nothing). With MEASURED certifier floors at p = 3.5 (fixed grid, Arb values, not a cover) and a MODEL for G, the stepped + derivative-kernel wall is **odd 10^{6.18} ≈ 1.52·10⁶, even 10^{6.48} ≈ 3.05·10⁶** (w2m_slab_p35_*_design.out), against the certified 9.5·10⁶ / 2.1·10⁷. Closing it needs (a) an Arb certifier for G_i = sup_x ∂_pS over each slab (D″ in the LX/G1 machinery: formula in §3.3) and (b) Bernstein certificates of Φ_i ≥ 0 at A² = q_i, B = p² (H-B (34)–(36), exact rationals). **Labelled SKETCH + COMPUTED; nothing certified here.** It would cut the uncovered middle range from 9.03·10⁶ to ≈ 1.2·10⁶ characters, not to zero. §3.2–3.4. |
| 3 | Per-character barrier (B) for m > 4·10⁵: pilot | Built the cheapest evaluator path python-flint allows (acb_dirichlet_l on a BALL argument is useless: radius 22 on \|L\| ≈ 16 at r = 10⁻³, so segment enclosures and acb.integral cannot be driven by it; point evaluations + Cauchy–Taylor models are needed). **Pilot on χ_{−400031} (odd, m = 400 031) at X = 150: 320 point evaluations of Λ(s, χ) at 1.47 s each = 471 s build the models (relative error 10⁻¹² to 3·10⁻¹⁰ against direct values); the barrier box [150, 151] × [0.2, 1] × {10⁻⁴, 0.05, 0.14, 0.28} has numerical winding 0 at every time and min\|H_t\| ≈ 0.1 × median, so (B) plausibly holds there (COMPUTED). The GRH-to-height step (zeros of H_0 with \|x\| ≤ X + 1 real, i.e. Z sign changes to T = 75.5): 756 evaluations at 1.22 s = 923 s, 173 sign changes against 172.9 expected.** Per character at m ≈ 4·10⁵: ≈ 23 min of point evaluations alone, before any rigorous winding/tail algebra (not built). Cost ∝ m per evaluation (Hurwitz route: 0.9–3 s at 4·10⁵, 2–3.7 s at 10⁶, 9–11 s at 5·10⁶). Memory 20–37 MB. §4. |
| 4 | Cost projection, ≤ 4 workers | **≥ 3·10⁶ CPU-h for the 9.03·10⁶ characters of the middle range (lower bound: point evaluations only, prototype accuracy, no failures); ≈ 900 years at 4 workers.** The brief's pilot slice [4·10⁵, 4·10⁵ + 2000] alone (1 216 characters) is ≈ 460 CPU-h. **Not ≤ 30 CPU-h by five orders of magnitude; no full run is proposed.** Even FGMPS's evaluator (0.1–1 CPU-h per character by their mesh sizes, Z3 §5.1) gives ≥ 10⁶ CPU-h. §4.3. |
| 5 | Recommendation | (i) Do **not** pursue per-character closure of the middle range on this machine. (ii) The decidable, cheap next step is **Z3-B3 on the uniform route**: a G certifier + Φ Bernstein certificates + certifying sweeps at p = 3.5 (the floors cost ≈ 5 CPU-min per parity, measured here); expected certified wall ≈ 1.6·10⁶ / 3.1·10⁶ (COMPUTED design), i.e. the published Remark U2 improved by ≈ 1.0 / 1.1 decades. One session plus bb. (iii) B2 on top of (ii) is the only further lever below that; both together cannot reach 4·10⁵ (the exact-floor + derivative-kernel one-step limit is ≈ 3.7·10⁶ / 7.7·10⁶, stepped ≈ 1.4·10⁶ / 2.6·10⁶ at slack 0.03: §3.2). (iv) Everything below ≈ 10⁶ needs zero location per character and is a cluster project or FGMPS's code. §5. |
| 6 | Soundness checklist | Nothing certified this session, so R-ball/R-dir/R-tail/R-split apply only to the design: R-dir checked on every bound used (floors as lower bounds, G as an upper bound, Φ ≥ 0 in the direction of Lemma 10, q ≤ q_i by the strip theorem, p² ≥ 5q asserted); R-tail: the Gaussian-form tail bound of §4.1 is PROVED-shaped but not implemented; R-label: every number here is COMPUTED or MODEL and says so. §6. |

---

## 1. The uncovered range, stated exactly (all inputs CITED-READ from the records)

**Established unconditionally (no OAI half-plane, no GRH, no per-character zero verification):**
- m ≥ 10⁸, either parity: Λ_χ ≤ 0.2764282 (Theorem C2, published v2 §7.2; T2–T4).
- 9 500 000 ≤ m ≤ 10⁸ odd: Λ_χ ≤ 0.2807684; 21 000 000 ≤ m ≤ 10⁸ even: Λ_χ ≤ 0.2807632 (Theorem Z3-U, Z3/memo.md §4.4 with
  R1; bb REVIEW_Z3 CONFIRMS, REVIEW_Z3_R1 PASS; Arb class, T3 + the FGMPS reading through Lemma Z′). **Not yet folded into the
  published record**, whose Remark U2 gives 15 848 932 / 36 307 806 (main.tex lines 866–867).
- 3 ≤ m ≤ 400: FGMPS's unconditional D = 1 bounds are below 9/32 for 136 of the 242 characters (published paper §1, lines 77 and
  172, citing FGMPS §7.7 Table 8; CITED, not reproduced); 106 are not (e.g. χ_{−11}: 0.28605).

**Uncovered (exact counts, w2m_count.py: fundamental discriminants d with m = |d|; odd χ ↔ d < 0, even χ ↔ d > 0; sanity: 242 for
m ≤ 400 = 122 + 120 as in Z3 §5; 243 171 for m ≤ 4·10⁵):**

| range | odd | even | total |
|---|---|---|---|
| 3 ≤ m < 9.5·10⁶ (odd), 5 ≤ m < 2.1·10⁷ (even): uncovered by Z3-U | 2 887 661 | 6 383 239 | **9 270 900** |
| of which the "middle range" 4·10⁵ < m < wall | 2 766 069 | 6 261 660 | **9 027 729** |
| of which m ≤ 4·10⁵ (Platt's range; Z3-B applies but (B) is unverified) | 121 592 | 121 579 | 243 171 |
| uncovered by the PUBLISHED Remark U2 | 4 817 512 | 11 036 230 | 15 853 742 |
| what would remain at the B2 ceiling 10^{6.6} / 10^{6.86} | 1 210 105 | 2 202 016 | 3 412 121 |
| per range: [4·10⁵, 10⁶) / [10⁶, 2·10⁶) / [2·10⁶, 4·10⁶) / [4·10⁶, 9.5·10⁶) / [9.5·10⁶, 2.1·10⁷) | 182 376 / 303 963 / 607 923 / 1 671 807 / — | 182 378 / 303 978 / 607 921 / 1 671 791 / 3 495 592 | |

**Why m ≤ 4·10⁵ is uncovered too.** Theorem Z3-B (Z3 §3.2a, PROVED, bb: "PROVED as a conditional theorem") gives Λ_χ ≤ 0.27462 for
every character whose barrier (B) = {H_t ≠ 0 on [X, X+1] × [y_b, 1] × [0, T]} is verified; the outer floor (F) is CERTIFIED for all
52 bands. (B) has been verified for no character: FGMPS's code is private (their p.79), and no in-house evaluator of H_t^χ in the
strip existed (Z3 O-Z7). Telperion's `arb_winding.rigorous_winding` is a generic segment-enclosure argument-principle routine for
a user-supplied analytic function with derivative jets; it needs exactly the evaluator that was missing. This session built the
cheapest such evaluator path (§4) and measured its cost.

---

## 2. Why the uniform route stops where it does (restating Y3 §2 / Z3 §2.1, with one new number)

From the trivial strip q₀ = 1 (a Siegel zero is allowed), the stepped comparison needs the rate k_i = 4C_i/p − 8/(p² − q_i) to
average ≈ 3.8 over [10⁻⁴, 0.28]; with an x-uniform floor the binding point is x ∈ [0, 0.25], where the floor is F − L/4 =
¼ψ((σ′+a)/2) + ½ζ′/ζ(σ′) at t = 0 (exact, P5 A.3), rising with t through the tilt centre R = σ′ + tL/4. The wall is therefore a
floor-only wall in L (Z3 §2.1); the certified version (p = 2.6, six slabs) sits at L = 14.92 / 15.72. **The new number:** at
p = 3.5 the certifier's measured corner floor at t ≈ 0 is −0.207 (odd) / −0.347 (even) against the exact −0.18 / −0.32 (slack
≈ 0.03 at t = 0, as at p = 2.4–2.6), and it rises to −0.017 / −0.136 by t = 0.29 (w2m_slab_p35_*.json; COMPUTED grid values).

---

## 3. Z3-B2 and Z3-B3 for the middle range

### 3.1 Z3-B2 (corner slack for t > 0): ceiling, not attempted

Z3 §4.2 measured the G1 certifier's slack at the corner: 0 at t = 0, ≈ 0.1 at t = 0.05, ≈ 0.2 for t ∈ [0.1, 0.3]. Removing it
entirely gives the exact-floor stepped limit: pilot_landing §(2) (slack 0.03, p re-optimised): **10^{6.595} (odd) / 10^{6.859}
(even)**; my w2m_b3_design reproduces 10^{6.595} / 10^{6.859} (same model, `stepped=True deriv_kernel=False`, slack 0.03). At the
slack the certifiers actually have (0.15 in C), the same model gives 10^{6.795} / 10^{7.058}, i.e. the stepped route certified by
Z3 (9.5·10⁶ = 10^{6.98} / 2.1·10⁷ = 10^{7.32}) is within 0.2–0.3 decades of its model. **B2 alone cannot reach below ≈ 4·10⁶ /
7·10⁶ and leaves 3.4·10⁶ characters (table §1).** It is a certifier-engineering session (P5 A.9.4), not attempted here.

### 3.2 Z3-B3 (H-B's derivative kernel) on the UNIFORM route: the finding (COMPUTED + MODEL; the theorem shape is PROVED-by-transposition)

**Source (CITED-READ, 2610.12803).** Lemma 10 (p.14): for B = p², 0 < A² < B, λ, μ ≥ 0, with w = D + B − r, Δ = w² + 4Dr,
N = 2λwΔ − μ(2w + 4B)Δ + 8μBw², Φ(D, r) = 2Δ² − (D + A² + 3r)N: if Φ ≥ 0 on D ≥ 0, 0 ≤ r ≤ A², then for 0 < h² ≤ A², 0 ≤ v ≤ h,
K_h(d, v) ≥ h(λK_p/p − μ∂_pK_p). Prop 11 (p.15): S = −Im(H′_t/H_t)(x + ip), ∂_pS = −Re(H′_t/H_t)′, and G* is an UPPER bound of
∂_pS. Theorem 12 (p.17): M(0) ≤ q₀ < B, slabs [t_i, t_{i+1}], S ≥ C_i and ∂_pS ≤ G_i on the slab (for x ≥ X in H-B; here for all x),
Φ ≥ 0 with (A², λ, μ) = (q_i, λ_i, μ_i), **k_i = 4(λ_iC_i/p − μ_iG_i − 2λ_i/(B − q_i) − 2μ_i(B + q_i)/(B − q_i)²) > 0** and the
gate e^{k_id_i}(2 + k_iq_{i+1}) ≥ 2 + k_iq_i ⇒ M(t_n) ≤ q_n, Λ ≤ t_n + q_n/2. The proof (p.17) is the Thm 9 induction with
Lemma 10 at the highest simple zero (the removed conjugate pair contributes K_p(0, h) = 2p/(B − q), ∂_pK_p(0, h) = −2(B + q)/(B − q)²,
and "the last bracket decreases with q < B", which is why q_i may replace q). H-B certify Φ_i > 0 by the compactification
Ψ_i(U, V) = ((1 − U)⁴/B⁴)Φ_i(BU/(1 − U), q_iV), a polynomial of degree ≤ 4 in each variable on [0, 1]², split into 8 strips in U,
all 4800 rational Bernstein coefficients > 13/10000 (pp.22–23); scalar bounds Z, ψ, ψ₂ in Arb at 160 bits (p.23).

**Transposition to L(s, χ) (PROVED-by-transposition; exactly Z3-U's transposition of Thm 9, Z3 §4.1/§4.4 and bb REVIEW_Z3 §1,
with Thm 12 in place of Thm 9).** Theorem Z3-U's proof uses: the kernel inequality at the global highest simple zero (Planat Thm
2.1 + Prop 2.3, generic p ≥ √5·y), the x-UNIFORM floor so that no barrier is needed, Lemma Z′ for compact attainment (m ≤ 10⁸; both
F5 labels), FGMPS Prop 3.2 for multiple zeros and the imaginary axis, the strip theorem for q ≤ q_i. Thm 12 replaces the kernel
comparison by Lemma 10's and adds the hypothesis ∂_pS ≤ G_i on the slab, for all x (uniform route). Nothing else changes: H-B's
"Lemma 2 permits x > X" is only needed when the floors hold for x ≥ X alone. Per-slab p is admissible as in Z3 §4.1 (the proof is
per step). The time restriction t ≤ 1/5 of H-B is Polymath's barrier window and is replaced here by T ≤ t_hi of the floors and
Lemma Z′'s t ≤ ½, as in Y3/Z3. **Trust: T3 (+ the FGMPS reading through Lemma Z′), once certified.**

**What ∂_pS is in the certifiers' variables (PROVED, elementary).** The G1/LX certifiers write S − L/4 = ½Re(D′/D)(c) with
c = R − ix/2, R = σ′ + τ²L/2, σ′ = (1 + p)/2 (y3_big.py docstring; the reflected variable by the FE). Since ∂c/∂p = ½,
**∂_pS = ¼Re[(D′/D)′](c) = ¼Re[D″/D − (D′/D)²] ≤ ¼(|D″/D| + (Im D′/D)²).** D″ needs the second derivative of Φ under the same
contour-shifted Gaussian integral: Φ″/Φ = (Φ′/Φ)′ + (Φ′/Φ)², where (Φ′/Φ)′ = ψ_a′ + (L′/L)′ is majorised by the existing trig
majorant M (DLMF 5.15.1, `M_up`/`trig_up`) and by ψ₂(Re) = (ζ′/ζ)′(Re) (the monotone table `Z2_up` already in y3_big.py), and
|Φ′/Φ|² by the existing numerator majorants squared. So the G certifier is big2/floor_box with one more Riemann sum (a "Nb2") and
the same tails; Im(D′/D) is bounded by |D′/D − β| + |Im β| with |Im β| ≤ π/4 + 1/(4u) + Z (`P_up`). **This is Z3-B3 (a) stated
precisely; it is NOT built. Its B1–B4-class subtleties (the bulk/tail split, the far tails) are exactly where bb found P5's defects,
so it needs bb.** (b) Φ_i ≥ 0 at A² = q_i, B = p²: H-B's exact-rational Bernstein route, one afternoon.

**Design numbers (COMPUTED, w2m_b3_design.py: model floor F(L, p, a, R) − L/4 = ¼ψ((R+a)/2) + ½ζ′/ζ(R) at the slab-start tilt
centre minus a slack; G = ¼ψ₂(R) + (1/16)ψ′((R+a)/2) + g_slack (the x = 0 value: both pieces decrease in |x|, and the Γ part of
∂_p at x = 0 is (1/16)ψ′, ∂σ′/∂p = ½ twice; w2m_b3_uniform.py used ψ′/8, conservative); 12 slabs to 0.30; (λ, μ) on a 30 × 40 grid
with Φ ≥ 0 checked on a 51 × 21 grid plus the large-D leading coefficient, as Z3's pilot did; p ∈ {2.6, 3, 3.25, 3.5, 3.75, 4,
4.5}; the wall = the smallest L with Λ < 9/32):**

| parity | slack (C, G) | one-step plain | one-step + dk | stepped plain | **stepped + dk** |
|---|---|---|---|---|---|
| odd | 0.03, 0.05 | 10^{7.087} (p = 2.6) | 10^{6.573} = 3.7·10⁶ (p = 3.5) | 10^{6.595} = 3.9·10⁶ (p = 2.3) | **10^{6.153} = 1.42·10⁶ (p = 3.25)** |
| even | 0.03, 0.05 | 10^{7.388} | 10^{6.884} = 7.7·10⁶ (p = 3.75) | 10^{6.859} = 7.2·10⁶ | **10^{6.423} = 2.65·10⁶ (p = 3.5)** |
| odd | 0.15, 0.10 | 10^{7.295} | 10^{6.903} = 8.0·10⁶ | 10^{6.795} = 6.2·10⁶ | **10^{6.468} = 2.94·10⁶** |
| even | 0.15, 0.10 | 10^{7.596} | 10^{7.219} = 1.65·10⁷ | 10^{7.058} = 1.14·10⁷ | **10^{6.736} = 5.45·10⁶** |

Sample values (stepped + dk, slack 0.03/0.05): odd m = 10⁶: 0.2865 (fails by 0.005), 2·10⁶: 0.2767, 4·10⁶: 0.2668; even 2·10⁶:
0.2853, 4·10⁶: 0.2756. At m = 4·10⁵ no p lands (k too small at q ≈ 1). The optimum p moves from 2.3–2.6 to 3.25–3.5 because G
falls fast with p (0.49 at p = 2.6 to 0.24 at 3.5, odd) while C/p falls slowly; at p = 2.6 the optimiser returns (λ, μ) = (1, 0),
which reproduces Z3's "nothing at p = 5/2".

### 3.3 The same design from MEASURED certifier floors at p = 3.5 (COMPUTED; w2m_b3_measured.py on w2m_slab_p35_*.json)

z3_slab_measure.py (Z3's tool, unchanged; Y3_P = 3.5) on the bands odd [1.5·10⁶, 10⁸] and even [2.5·10⁶, 10⁸], 136 τ-slabs of
ratio 1.03, G1 x-boxes of width 0.25 on [0, 16] + LX at v₀ = 2500, R-cells ≤ 0.02: 27 885 / 25 805 Arb box values in 331 / 306 s.
Each value is a valid lower bound on its box, so each slab minimum is a valid floor at that grid resolution (a certifying sweep would
bisect and typically raise it; it is NOT a cover). Floors: odd −0.2069 (t ≈ 0) → −0.1868 (0.012) → −0.1629 (0.059) → −0.0173
(0.29); even −0.3468 → −0.3297 → −0.3048 → −0.1355; LX ≥ 1.60 throughout (never binding). With G as in §3.2 (g_slack 0.05):

| parity | band L_lo | stepped plain at L_lo | stepped + dk at L_lo | threshold (plain) | **threshold (stepped + dk)** |
|---|---|---|---|---|---|
| odd | 13.076 (m = 1.5·10⁶) | no landing | 0.28140 (misses by 1.5·10⁻⁴) | 10^{7.497} (p = 3.5 is far from optimal for plain) | **L = 13.087, m = 10^{6.181} = 1.52·10⁶** (λ, μ) from (1.60, 0.64) at q ≈ 1 to (1.72, 0.84) at q ≈ 0.53 |
| even | 13.587 (m = 2.5·10⁶) | no landing | 0.28404 | 10^{7.736} | **L = 13.785, m = 10^{6.484} = 3.05·10⁶** |

So with the floors the certifier actually produces at p = 3.5 (grid values; a certifying sweep is ≈ 5 CPU-min per parity, like
Z3-U's), the uniform wall would move from 9.5·10⁶ / 2.1·10⁷ to **≈ 1.6·10⁶ / 3.1·10⁶**, provided G_i ≤ model + 0.05 can be certified.
The remaining uncovered set would then be ≈ 365 000 odd + 820 000 even in (4·10⁵, wall) plus 243 171 with m ≤ 4·10⁵ ≈ 1.4·10⁶
characters: a factor 6.5 fewer than today, still nowhere near zero.

### 3.4 What B2 + B3 together cannot do

With the exact floor and the model G (slack 0.03/0.05) the stepped + derivative-kernel limit is 1.42·10⁶ / 2.65·10⁶ (§3.2 table);
the one-step limit 3.7·10⁶ / 7.7·10⁶. At m = 4·10⁵ (L = 11.75) the exact floor gives C ≈ 2.78 at p = 3.5 and no (λ, μ) with
Φ ≥ 0 reaches k ≥ 3.77 from q ≈ 1 (w2m_b3_uniform.out: the best one-step is 0.3127 odd, 0.3277 even). **So no floor-only variant
(uniform route) reaches 4·10⁵; below ≈ 10⁶ zero location is required** (Z3 §2.1's structural reason: the x-uniform floor is evaluated
at x ≈ 0, where H_t has no zeros for small m, and nothing in the route knows that). This is COMPUTED (model), consistent with Y3's
PROVED one-step wall; a PROVED version would need an upper bound on the true inf_x S for a worst-case χ, which nobody has written.

---

## 4. The per-character route: the pilot and the projection

### 4.1 The evaluator path (prototype, COMPUTED; w2m_ht_pilot.py)

- **python-flint 0.6.0 has** `dirichlet_char(q, n)` with `.l(s)` (acb_dirichlet_l), `.hardy_z(t)`, `.is_primitive()`, `.is_real()`,
  `.parity()`, and `acb.integral` (acb_calc_integrate). The quadratic character mod a prime q is `dirichlet_char(q, q − 1)`
  (asserted real and primitive at run time).
- **Point evaluations are cheap and tight; ball evaluations are useless** (w2m_probe_l.json): at prec 64, L(½ + iT, χ) for q = 400 031
  costs 0.88 s (T = 5), 2.1 s (T = 150), 3.1 s (T = 375), radius ≈ 10⁻¹⁹; q = 1 000 003: 2.0–3.7 s; q = 5 000 011: 9.3–11.2 s (the
  Hurwitz route, cost ∝ q); prec 128 ≈ 2.5–3×. On a ball argument with Im-radius 10⁻³ the result radius is 22 on |L| ≈ 16 (10⁻²:
  250 on 180), at every q. So `rigorous_winding`'s segment enclosures and `acb.integral` (which evaluates on balls) cannot be driven
  by `chi.l` directly.
- **Path used:** Λ(s, χ) = (m/π)^{s/2}Γ((s+a)/2)L(s, χ) at N = 64 points on circles |s − c_j| = 1.2, c_j = σ_j + i(X/2 + ¼),
  σ_j = 1, …, 5; Cauchy–Taylor models of degree 40 used within radius 0.75 (aliasing ≈ 0.625⁶⁴); the Gaussian form (published v2
  eq. gaussform) H_t(x + iy) = (4πt)^{−1/2}∫H_0(x + i(y + w))e^{−w²/4t}dw with H_0(x + iv) = (1/8)Λ((1 − v)/2 + ix/2), and for
  Re s < ½ the FE with real coefficients and root number +1 (Gauss's sign theorem, published v1): Λ(σ + iT) = conj Λ(1 − σ + iT);
  trapezoid in w on [−7.5, 7.5], step 0.005.
- **Checks (COMPUTED):** model vs direct Λ at three interior points: relative error 8·10⁻¹³, 6·10⁻¹³, 3·10⁻¹⁰; Im H_t(x) on the real
  axis ≈ 10⁻³⁶ against |H_t| ≈ 10⁻²⁴ (12 digits); H_{10⁻⁴}(X) = −6.62025·10⁻²⁵ against H_0(X) = −6.62044·10⁻²⁵ (3·10⁻⁵, the
  trapezoid at a Gaussian of width 0.014).
- **What a rigorous version adds (not built):** (i) the aliasing/Cauchy remainder of each model from an explicit |Λ| majorant on a
  larger circle (Stirling + |L(σ + iT)| ≤ ζ(σ) for σ > 1 and Rademacher's convexity bound in the strip, as P5/Y3 use); (ii) the
  w-integral of the polynomial models against the Gaussian in closed form (Gaussian moments on sub-intervals, Arb erf/incomplete Γ);
  (iii) the tail |w| ≥ W: with B(w) = log of the majorant, B′(w) ≤ ¼log(m/π) + ¼log w − w/(2t) (ψ(x) ≤ log x, ζ′/ζ < 0,
  |Γ(x + iy)| ≤ Γ(x), (σ′ + a)/2 ≤ w for w ≥ 3), decreasing in w, so B′ ≤ −1 on [W, ∞) once it holds at W and the tail is
  ≤ e^{B(W)} (R-tail, PROVED-shaped, unreviewed); (iv) Telperion's `rigorous_winding` on the box boundary at each time node with the
  models supplying f and f′ (derivative jets are exact for polynomials), and a time-cell argument (H_t ≠ 0 on ∂box × [t_j, t_{j+1}]
  by ball enclosures in t, which the Gaussian weight handles directly). The pilot's boundary scan says a rigorous winding would need
  ≈ 50–110 segments per edge per time node (segment length ≤ min|H|/(2 max|H′|)) and a few tens of time nodes: polynomial algebra
  only, cheap next to the 320 L-evaluations.

### 4.2 The pilot numbers (COMPUTED; q = 400 031, odd, X = 150 chosen from Z3's outer-floor model ¼log(x/4) − 0.5 ≥ 3.31 − L/4)

| step | evaluations | s each | wall s | result |
|---|---|---|---|---|
| Taylor models (5 discs × 64) | 320 L | 1.47 | 471 | rel. error ≤ 3·10⁻¹⁰ |
| checks | 4 L | — | ≈ 6 | §4.1 |
| boundary scan of [150, 151] × [0.2, 1] at t ∈ {10⁻⁴, 0.05, 0.14, 0.28} (400 points each) | model algebra | — | ≈ 90 | **winding 0.000 at all four times**; min|H_t| / median = 0.12, 0.13, 0.15, 0.16; max|∂_xH| / min|H| ≈ 14, 12, 9, 6 per unit x |
| GRH to height (X + 1)/2 = 75.5: Z sign changes, step 0.1 (w2m_grh_pilot.py) | 756 Z | 1.22 | 923 | **173 sign changes, 172.9 expected** (Riemann–von Mangoldt, 0 ≤ Im ≤ T); 0 undecided |

**Per character at m ≈ 4·10⁵: ≈ 1 400 s = 23 min of point evaluations** (471 + 923), before the rigorous algebra, and assuming the
first X tried is barrier-free (FGMPS search a window X ∈ [2h − Δ, 2h] of width 100 + 4500/m; a failed X costs another model build).
Memory: 37 MB (models) / 19 MB (Z).

### 4.3 Projection (lower bounds; ≤ 4 workers ≈ 96 CPU-h/day)

- Scaling: L and Z evaluations cost ∝ m (Hurwitz), the model build is 320 evaluations regardless of X, the GRH step needs
  ≈ (X/4π)log(mX/4πe) ≈ 170 (m = 4·10⁵, X = 150) → 45 (m = 5·10⁶, X = 18) zeros at ≈ 4.4 evaluations per zero. Per character:
  ≈ 23 min at 4·10⁵, ≈ 30 min at 10⁶, ≈ 70 min at 5·10⁶ (320 × 10 s + 200 × 9 s).
- **Middle range, 9 027 729 characters: ≥ 3·10⁶ CPU-h (point evaluations only) ≈ 900 years at 4 workers.** Per decade: [4·10⁵, 10⁶):
  3.6·10⁵ characters ≈ 1.6·10⁵ CPU-h; [10⁶, 2·10⁶): 6.1·10⁵ ≈ 3.5·10⁵ CPU-h.
- The brief's pilot slice [4·10⁵, 4·10⁵ + 2000]: 1 216 characters ≈ 460 CPU-h.
- m ≤ 400 (242 characters, the ones that matter for the record): X ≈ 2h_m ≈ 5·10⁵ … 6.7·10⁷, where acb_dirichlet_l's Hurwitz route
  (Euler–Maclaurin at height 3·10⁷) is hopeless; only FGMPS's effective approximation (their Thm 4.3, pp.19–48) works there. Z3 §5.1's
  request to the FGMPS authors stands as the only route for m ≤ 400.
- With FGMPS's evaluator (0.1–1 CPU-h per character, their mesh sizes): ≥ 10⁶ CPU-h for the middle range.

**Verdict: the per-character route is not ≤ 30 CPU-h; it is not ≤ 30 000 CPU-h. No full run is proposed.** The evaluator path is
nevertheless real (it passed its checks) and would be the tool for a FEW characters (e.g. a worst-case list), at ≈ 0.5 CPU-h each.

---

## 5. Recommendation (ranked)

1. **Z3-B3 on the uniform route** (§3.2–3.3): build the G certifier (D″ in big2/floor_box), certify Φ_i ≥ 0 by H-B's Bernstein
   route, run certifying sweeps at p = 3.5 (≈ 5 CPU-min per parity for six slabs, by Z3-U's cost), land in Arb with a Thm-12 version
   of z3_stepped_bound.py (k_i by (33)). Expected: unconditional Λ_χ < 9/32 for odd m ≥ ≈ 1.6·10⁶ and even m ≥ ≈ 3.1·10⁶ (COMPUTED
   design), improving the published Remark U2 by ≈ 1.0 / 1.1 decades and Z3-U by 0.8 / 0.8. One session + bb. Risk: the G certifier's
   slack at t > 0 (the corner slack problem of B2 in the second derivative); the design assumed +0.05.
2. **B2** afterwards, worth ≤ 0.3 decades on top (§3.1), same ceiling ≈ 10⁶.
3. **Per-character work only for a short list** (e.g. characters a future paper names), ≈ 0.5 CPU-h each with the §4 path made
   rigorous (one session + bb); never for the range.
4. **m ≤ 400**: ask FGMPS (Z3 §5.1); nothing here changes that.
5. Fold Z3-U into v2.1 as already decided by the user; the W2 target "every conductor" is **not reachable without zero location
   per character below ≈ 10⁶**, and that is a cluster project or FGMPS's code.

---

## 6. Soundness checklist (WAVE5 §2)

| check | status |
|---|---|
| R-ball | no new Arb certificate; the slab measurements use Z3's unchanged tool (its guards: v₀ ≥ 2500, B3 domain) |
| R-dir | floors used as lower bounds (CF_i = min over the slab's grid), G as an upper bound (its model is the sup at x = 0 of both pieces, PROVED by monotonicity in |x| of Re ψ′ and of |(L′/L)′| ≤ ψ₂), Φ ≥ 0 in Lemma 10's direction, 8/(p² − q_i) with q ≤ q_i (strip theorem), p² ≥ 5q asserted, the derivative-kernel bracket decreasing in q (H-B p.17) |
| R-tail | the Gaussian-form tail (§4.1 (iii)) is written, not implemented; the trapezoid truncation at W = 7.5 loses ≤ e^{−50}·|Λ|-ratio ≈ 10⁻⁹ relative at t = 0.28 (COMPUTED estimate) |
| R-split | slab seams: z3_slab_measure's slabs are contiguous (tau = tb); the design steps use the measured slab edges |
| R-asrun | every script and output has an md5 in §8; nothing was edited after its run except w2m_grh_pilot.py (`.real` fix before its only completed run) and w2m_b3_uniform.py (floats in phi_ok before its only run) |
| R-label | COMPUTED / MODEL throughout; the only CERTIFIED objects cited are Z3's and Y3's, unchanged |
| process | live-copy check before every launch (`ps -axo pid,command | grep w2m_`); ≤ 4 workers; DONE files; BLAS pinned; no pgrep loops; no /tmp |

---

## 7. NEW ASSETS and NEW BLOCKERS (for the ledger)

**NEW ASSETS**
- W2-A1. The exact uncovered-range count (w2m_count.py / .json): 9 270 900 characters below the Z3-U walls, 15 853 742 below the
  published ones; per-range table (§1).
- W2-A2. H-B Thm 12 transposed to the uniform route (§3.2, PROVED-by-transposition, unreviewed) with ∂_pS = ¼Re[(D′/D)′](c) in the
  certifiers' variables, and the design walls 1.4·10⁶ / 2.65·10⁶ (model) and 1.52·10⁶ / 3.05·10⁶ (measured p = 3.5 floors).
- W2-A3. Measured certifier floors at p = 3.5 on [1.5·10⁶, 10⁸] odd and [2.5·10⁶, 10⁸] even (w2m_slab_p35_*.json, 136 slabs each).
- W2-A4. A working prototype H_t^χ evaluator path (Cauchy–Taylor models + Gaussian form) with measured costs (w2m_ht_pilot.py) and
  the finding that acb_dirichlet_l is unusable on balls (w2m_probe_l.json).
- W2-A5. The per-character cost floor: ≈ 23 min at m = 4·10⁵ (320 L + 756 Z evaluations), ∝ m.

**NEW BLOCKERS**
- W2-B1. No certifier for G_i = sup_x ∂_pS (Z3-B3 (a), now with the exact formula): the gate to the 1.6·10⁶ / 3.1·10⁶ walls.
- W2-B2. Below ≈ 10⁶ the uniform route is structurally closed (§3.4); per-character zero location costs ≥ 3·10⁶ CPU-h for the range.
- W2-B3. m ≤ 400 needs FGMPS's effective approximation (height ≥ 5·10⁵); no in-house evaluator reaches it.

---

## 8. Files (dq1/Z3/; md5 prefixes; all as-run)

| file (md5) | content |
|---|---|
| w2m_count.py b028819d → w2m_count.json fbbb48fd | exact character counts (§1), 0.9 s |
| w2m_probe_l.py 18fe8456 → w2m_probe_l.json 340d5fec | L(s, χ) / hardy_z timings and ball-argument test (§4.1), 332 s |
| w2m_ht_pilot.py 6f35d383 → w2m_ht_q400031_X150.json 2a394d37, .DONE 4ef2d597, .log f9ae9acc | the evaluator pilot (§4.1–4.2), 572 s |
| w2m_grh_pilot.py 04c95058 → w2m_grh_q400031_T75.json fc244810, .DONE 2f5d3262, .log 2eee01ab | Z sign changes to 75.5 (§4.2), 923 s |
| w2m_b3_uniform.py 0afee7e4 → w2m_b3_uniform.out 30413149 | one-step derivative kernel on the exact uniform floor (§3.2, §3.4), 9 s |
| w2m_b3_design.py 083835d5 → w2m_b3_design_s03_g05.out 5d58e924, _s15_g10.out a47a3bd4 | model walls, four routes × two parities (§3.2 table), 320 s each |
| scripts/z3_slab_measure.py b472b4f9 (Z3's, unchanged; Y3_P = 3.5) → w2m_slab_p35_a1_m1.5e6.json 26088438 (.DONE 540d27d3), w2m_slab_p35_a0_m2.5e6.json dc472ed4 (.DONE 4e89421f) | measured floors at p = 3.5 (§3.3), 331 / 306 s |
| w2m_b3_measured.py b14afad1 → w2m_slab_p35_a1_m1.5e6_design.out fed52fb6, w2m_slab_p35_a0_m2.5e6_design.out 9cb76ab0 | stepped + derivative-kernel landing from the measured floors (§3.3), ≈ 60 s each |

Compute: 332 + 572 + 923 + 331 + 306 + 640 + 9 + 120 + 1 ≈ 3 234 s ≈ **0.90 CPU-h**; peak 4 workers; longest job 15.4 min; max RSS
37 MB (the count script's numpy sieve to 3.6·10⁷ peaked at 1.1 GB for 1 s).
