# KF-1 / K1: Krein theory and the kick derivation (literature and derivation; scores nothing)

**v3, 2026-10-18** (pre-edit copy `out/theory_pre_v3.md`, md5 da5b16b5): applies bb's REVIEW_K1.md (7f255cbe, read to EOF) —
K1-B1 (the orthonormal-step κ's and ε are a relaxation and are withdrawn as evidence about flow coordinates: §0 item 8, §8 item 2,
table rows #3–#4, §9), K1-B2 (K2 re-derived by dilation to [−1, 1]), the three label/wording items (1/log(1/h) shrinkage COMPUTED
with a heuristic; "preserves nothing" is the prime-free flow; N1 as κ_L ≤ N_off with equality for large L; row #10 fails item 0),
and bb's row → KT-KF1 v2 item mapping (§7, with rows 12–14 added), so the gate can cite it. The user has ruled that KF-1 stops on K1
(option A of bb's §4). The h = 0.01 refinement windows at L = 0.75, 0.80 are entered in §2f.
**v2, 2026-10-18** (pre-edit copy `out/theory_pre_v2.md`, md5 5f5d059a): adds §2f, the answer to K1(f) ("the precision law in flow
coordinates", bb's REVIEW_KTKF1.md 78130fdec Q3 / KF-B4, read to EOF), the frame corrections of KF-B1/B2/B7 (Q1), the reading
bb asked for (X3's ledger 35088d8b Table 2 and Lemma P; krein_filter 866a6eba; gate5 §1.3; Connes–van Suijlekom; Connes–Consani
§6.2), the look-ahead/"any coordinates" clause in §7, and the offset-against-excess framing of the crossing pattern. KT-KF1 v2
(PLAN.md Addendum 1, b527e998) is now the kill test of record, with clause (d) in force; this memo still scores nothing.

2026-10-18. Round KF-1 (lead: [session id]; brief `kf1/PLAN.md` §2 K1, read to EOF).
One agent (kf1-K1, Fable 5.1), one session, **unreviewed** until bb records it. **conjecture1_proved = False. Nothing here
is progress on RH.** This track reads and derives; it proposes no candidate, passes no kill test, and KT-KF1 (PLAN §3) is a
draft. CORE.md v2026-10-15.11 (md5 263fc7da) is the frame of record (quoted in PLAN §3 and gate0.md). Read this session, to
EOF: PLAN.md; `ww1/W1/crossings.md` (542 lines, version of record dbdd71d9 per gate0.md); `W1/out/wf64.py`,
`W1/out/wobjects.py`; `ww1/W2/hecke_step.md` (484 lines); `ww1/gates/gate0.md`; `ww1/W3/margin.md`
§0; `cx1/PLAN.md` Addendum 1 §B; `[auditor's tree]/krein_filter/KREIN_POSITIONS_FILTER_2026-10-12.md`.

**Labels.** PROVED (argued here, elementary unless said otherwise) / CITED-READ (paper read this session, location given;
PDFs fetched from arXiv and converted with pdftotext into the session scratch directory `lit/`) / CITED-SECOND (statement taken from
a READ paper that attributes it to a source I did not read) / CITED-ABS (only the abstract or a summary page read) /
COMPUTED (float64, script named, `K1/out/`) / FROM MEMORY (not read this session; do not quote onward as read).

**Scripts** (`K1/out/`, BLAS pinned to one thread): `k1_toeplitz.py` → `k1_toeplitz.txt` (md5 43313010; 2 s): orthonormal-indicator
Toeplitz discretisation of W1's seven window forms, Levinson recursion, direct eigenvalue self-checks (a relaxation, kept for the kick
identity K3 only; bb's Q1 says why it does not converge to the window form); `k1_precision.py` → `k1_precision.txt` (first run, dps
50, h = 0.02), `k1_precision_v2.txt` (same plus the L²-normalised pencil and the chain profile) and `k1_precision_refine.txt` (dps 60,
h = 0.01): the K1(f) measurement on hodge1's h-scaled B-spline Toeplitz Gram (`weil_form.spline_gram`, imported read-only);
`k1_small_checks.txt`: the archimedean density zero and Suzuki's small-window law against W1 §10. `k1_toeplitz.py` imports W1's
`wobjects.py` read-only (Gamma data, prime lists) so that every object is W1's object.

---

## 0. One screen

0. **K1(f), answered first (§2f): the flow does not change the precision bookkeeping; it is S_K's tolerance law in new
   coordinates, and stop clauses (b) and (d) fire.** In the h-scaled B-spline Toeplitz flow (hodge1's exactly-Toeplitz Gram,
   mpmath 50 digits) the state at step n is the Levinson predictor and the Carathéodory–Fejér radius ε_{n−1}; the radius is NOT
   small (COMPUTED: 2.3e−3 at L = 0.54, 1.0e−3 at 0.60, 1.9e−4 at 0.70 in coordinate units, decreasing slowly; the reflection
   coefficients κ_m/h stay O(10)) while λ_min collapses (5.9e−9, 1.0e−10, 3.0e−14 in the same units). What carries the margin law
   is the SENSITIVITY of the radius to the data: PROVED, dε_n/dt = −ãᵀΣã for a data perturbation Σ, with ã the prediction-error
   filter and ‖ã‖² ≤ ε_n/λ_min, so the relative sensitivity of the room is ≲ ‖Σ‖/λ_min; COMPUTED, it is attained within a factor
   2–4 (ãᵀΣã/vᵀΣv = 1.5e5, 5.2e6, 3.4e9 against ε/λ_min = 3.8e5, 1.0e7, 6.2e9). Hence the tolerance of an interior atom in flow
   coordinates, room/sensitivity, reproduces the λ_min law exactly (exact class tolerance 1.4028e−5, 1.6365e−7, 3.4572e−11 relative
   to the weight 2.02e−5, 2.36e−7, 4.99e−11 at L = 0.54, 0.60, 0.70, against X3's CERTIFIED 6.3e−6, 7.1e−8, 1.3e−11 on the Legendre
   N = 96 class — the spline class is less sensitive, as a class upper bound may be). bb's second branch has a true premise and a
   false conclusion: the flow's coefficient IS tame for ζ (it does not blow up anywhere computed), but tameness cannot be proved
   from data at any precision coarser than τ(L): X3's certified combs Λ + tδ_{log n}, t just above tol_n(L), satisfy every O(1)
   property (Λ ≥ 0, prime-power support, exact positions, Lemma P's PNT bounds) and their flow runs with κ ≈ 0.5–0.6 up to the
   penultimate step and blows up (κ = 1.001–1.008) at the last one — the blow-up has NO precursor in flow coordinates. Any
   invariant R that ejects these controls at their own kick step (KT-KF1 v2 items 5 and 7) must have a margin ≤ τ(L_fail) at the
   atom's onset, a future window's margin: a look-ahead, which item 3 excludes, and the number WW-1 could not produce without
   the zeros. Round KF-1 is S_K restated.
1. **Convention (fixed here).** Window half-width L (supp g ⊂ [−L, L]) = de Branges / canonical-system variable t
   (exponential type; Romanov Thm 11: type = ∫₀ᵗ √det H). The kernel is then known on lags (−2L, 2L) = Krein's accelerant
   variable r = 2L (Denisov §3: the operator I + H_r acts on L²(0, r)). An atom of W at log m enters at **r = log m, i.e.
   L = (log m)/2**, which is the scale of bb's pattern (PLAN §1, KT-CX1 v2 §B). Suzuki's operator K[t] (1606.05726 Thm 2.1)
   uses the kernel on [0, 2t): same convention, t = L.
2. **The Weil distribution is not an accelerant.** Its screw function g_ζ(t) = −Ψ(t) behaves like (1/2)|t| log|t| at 0
   (Suzuki 2606.09096 eq. (2.2), CITED-READ), so W = −g_ζ'' has a 1/|t| finite-part singularity on the diagonal, not
   δ + (continuous or L²_loc) as Krein's accelerant theory requires (Denisov Def. 3.1, Thms 3.1, 4.2, 5.3). COMPUTED: the
   Toeplitz diagonal of W in an orthonormal step basis is c₀(h) = log(1/h) − 1.40 (slope 0.98–0.99 per e-fold). Consequence
   (§4): the Toeplitz discretisation of W is NOT a discretised Krein system in Denisov's sense (Thm 9.3 needs a continuous
   accelerant with unit diagonal), and no h-independent Verblunsky kick exists: the normalised kick is Λ(m)m^{−1/2}/ε_{m−1}(h)
   with ε ≤ c₀ (PROVED) and ε ~ log(1/h) COMPUTED at three h (a heuristic beyond that). The applicable continuous framework is
   Krein's class of **screw functions on an interval** (Denisov Notation 2 / Thm 1.2; Suzuki 2206.03682 Thm 1.3 + Prop. 3.1) and
   de Branges chains.
3. **(a) The equivalence.** POS(L) ⇔ W|_{(−2L,2L)} positive-definite distribution ⇔ the screw kernel G_g(t,u) =
   g(t−u) − g(t) − g(−u) + g(0), g = g_ζ, is a non-negative operator on L²(−L, L) ⇔ g_ζ|_{(−2L,2L)} ∈ G_L (Krein's class)
   ⇔ λ_L ≥ 0 for Connes–Consani's self-adjoint A_L (Suzuki 2606 Thm 1.1) ⇔ the unshifted de Branges chain {ĝ : supp g ⊂
   [−t, t]}_{t ≤ L} with norm Q exists (a positive-definite norm). Every link is PROVED here or CITED-READ (§3). The chain
   up to L depends only on W on (−2L, 2L) (PROVED, trivial), so the "flow to length L" is a function of the window data alone.
4. **(b) The kick is a kink, not a boost.** λ_min(L) is continuous in L across L = (log m)/2 (Suzuki 2606 Thm 1.3,
   CITED-READ; Bombieri 2000 Thm 5 per parity, CITED-READ, with Suzuki's caveat on its proof). PROVED (first-order
   perturbation, simple eigenvalue, minimiser continuous to the edge): the left/right derivatives of λ_min at the entry
   differ by **Δ(dλ_min/dL) = −4 Λ(m) m^{−1/2} g(L) g(−L)/‖g‖²**, i.e. −4Λ(m)m^{−1/2}|g(L)|²/‖g‖² on the even sector and
   **+**4Λ(m)m^{−1/2}|g(L)|²/‖g‖² on the odd sector: a kick on the slope, with the parity sign of W2's pole structure. In the
   Toeplitz discretisation the exact identity is Δκ_m = Λ(m) m^{−1/2} hat_h(log m − mh)/ε_{m−1} at the first touched entry
   (PROVED; COMPUTED to all printed digits at h = 0.02, 0.01, 0.005), which is Verblunsky's formula c_{n+1} = α_n ∏(1 − |α_j|²)
   + polynomial(past) (Simon, OPUC on one foot, (3.12)) and hence W2's Carathéodory–Fejér interval (S_K) in other words.
5. **(c) The archimedean evolution** has no closed form in the literature (the only explicit canonical systems near this
   setting are Burnol's Dirac system for the Hankel/Fourier scattering, math/0602425 Thm 13, and Lagarias's Morse "toy model",
   0712.3238 §1.3; both have spectral measures that are not the Weil archimedean density). What is known: near ℓ = 0,
   λ_a = log(1/a) + μ₁ − log 2π + ψ(2) − 1 + O(a) (Suzuki 2606 Thm 1.4, CITED-READ; COMPUTED against W1 §10: μ₁ ≈ 0.23 > 0 ✓);
   the archimedean density Re ψ(1/4 + it/2) − log π is negative for |t| < 6.29 (COMPUTED) and is rescued by the pole's two
   imaginary evaluations; arch + pole alone is positive exactly to L_A = 0.3716 (W3, CERTIFIED negative at 0.377; my step-class
   reproduces the crossing at 2L = 0.740 at all three h). So **the PRIME-FREE flow preserves nothing: left alone it exits
   positivity 0.05 past the entry of p = 2**, and it is the kick at log 2 (positive on the odd sector by item 4) that keeps ζ's
   flow alive — W1's "p = 2 rescues the arch-only form", now with the sign explained. With the kicks already received, ζ's
   positivity persists between kicks at every computed window (A4): a region R can only be defined relative to the kicks received.
6. **(d) Negative squares = off-line pairs the window resolves.** For an object with a functional equation each off-line
   quadruple contributes one (1,1) form on real test functions, two on complex ones (PROVED from W1's zero-side formula), so
   κ_L ≤ #quadruples, nondecreasing in L, with equality for L large when the number is finite (Bombieri 2000 Thm 8 and the
   §10–11 limiting process, CITED-READ). The first jump of κ_L is L*_F. There is no formula for the jump heights beyond the
   resolution heuristic 2L ≈ log(qγ/2π) (DH: 12–17 % below). For ζ, κ_L ≡ 0 is RH (Yoshida; Suzuki Thm 1.3). The count is
   the conclusion in new words, as the e9 Krein-filter memo found for the function-field family (its item 3).
7. **(e) Every natural invariant is a relabelling, automatic, false for ζ, or RH-strength** (table in §7). The one case where
   the whole flow is explicit — the flat direction, Ψ(t) = W(triangle_t) — is Suzuki's Thm 1.7 (RH ⇔ Ψ ≥ 0 pointwise), and
   Ψ(t) = ∫₀ᵗ E_W2(u) du + archimedean terms with E_W2 = 4 sinh(u/2) − Σ_{n≤e^u}Λ(n)n^{−1/2} the Chebyshev remainder of W2
   Lemma 3 (PROVED, one line): the invariant question for the explicit direction is a one-sided integrated PNT bound at the
   √x scale, equivalent to RH.
8. **Verdict on the premise (§8).** The derivation undercuts it. (i) There is no instantaneous kick: the state is continuous
   across log m, the atom acts on the slope, and bb's "just past (log n₀)/2" is margin-before-entry divided by the slope jump —
   W2's tolerance law, explained but not new. (ii) In the continuum the state space of Krein's theory has no boundary: every
   locally integrable coefficient is admissible (Denisov Thm 4.2/5.3; Lemma 3.6 makes "P_* zero-free in C_+" automatic), and
   positivity failure is a blow-up of the coefficient at r = 2L*, not a boundary crossing; the discrete |α| < 1 is an artefact
   of the step h. Where the margin sits in flow coordinates is answered analytically in §2f (F1–F2: in the prediction-error
   filter, not in the radius) and COMPUTED on the h-scaled B-spline class within a factor 2–4 of X3's certified values for
   L ≤ 0.75; the orthonormal-step κ's of `k1_toeplitz.txt` are a relaxation 7–12 orders from ζ's margin and are NOT evidence
   about flow coordinates (bb's K1-B1). The fakes' κ jumps (0.6 → 1.6–3.8, O(1e−2) negativity) are resolved by that class and
   stand. (iii) Stop-rule clause (b) of PLAN §3 is met on paper for the item-3 rows of §7, clause (d) in substance (§2f);
   clause (a) does NOT fire (K3 shows the kick localised at the touched entries); what a K0 would measure is in §9.

---

## 1. W1's normalisation of W, and Suzuki's

Quoted from `wobjects.py` :9–13 (W1's convention, validated by W1's explicit-formula closure to 3.9e−13, crossings.md §2):

```
W_F(f) := sum_{zeros rho} Phi_f(rho) - sum_{poles in the strip} m Phi_f(pole),   Phi_f(s) = int f(u) e^{(s - 1/2) u} du
        = r_F [Phi_f(0) + Phi_f(1)]
        + f(0) [2 log Q + sum_j 2 lam_j psi(a_j)] + int_0^oo (f(0) - f(u)) K_F(u) du
        - sum_lambda c(lambda) e^{-lambda/2} (f(lambda) + f(-lambda)),
a_j = lam_j/2 + mu_j,  K_F(u) = sum_j 2 e^{-a_j u/lam_j} / (1 - e^{-u/lam_j}).
```

and `wf64.py` :10–13: `ARCH = [const + int_{2L}^oo K] I + int_0^{2L} (I - E(u)) K(u) du; POLE = r * 4 int_0^{2L} E(u) cosh(u/2) du;
PRIME = sum_lambda c(lambda) e^{-lambda/2} 2 E(lambda); Q = ARCH + POLE - PRIME`, with f_e(u) = cᵀE(u)c the even part of
f = g ⋆ g̃. For ζ: C := ψ(1/4) − log π = −5.3722, K(u) = 2e^{−u/2}/(1 − e^{−2u}) ~ 1/u, r = 1, c(λ) = Λ(n) at λ = log n.

As a distribution in the lag variable u (PROVED, by reading the lines above):

    W = C δ₀ + FP[−K(|u|)/2] + 2 cosh(u/2) − Σ_n Λ(n) n^{−1/2} (δ_{log n} + δ_{−log n}),        ⟨FP[−K/2], f⟩ := ½∫_ℝ (f(0) − f(u)) K(|u|) du,

and Q_L(g) = ⟨W, g ⋆ g̃⟩ for real g supported in [−L, L]. The pole term is 2∫ f cosh(u/2) = (∫g e^{v/2})(∫g e^{−v/2}) · 2 =
2(∫g cosh)² − 2(∫g sinh)² (W2 (1)): positive rank one on even g, negative rank one on odd g. On the spectral side (PROVED,
standard; the derivation is W1's :91) the archimedean part is (1/2π)∫|ĝ(t)|² [Re ψ(1/4 + it/2) − log π] dt (Bombieri 2000,
proof of Thm 12, has the same expression, CITED-READ), the pole part is |ĝ(i/2)|² + |ĝ(−i/2)|² for real g.

Suzuki's W (2606.09096 §1.1, CITED-READ) is W(f) = ∫f(x)(e^{x/2} + e^{−x/2})dx − Σ Λ(n)n^{−1/2}[f(log n) + f(−log n)] −
(log 4π + C₀)f(0) − ∫₀^∞ (f(x) + f(−x) − 2e^{−x/2}f(0)) e^{x/2}/(e^x − e^{−x}) dx. Since e^{x/2}/(e^x − e^{−x}) = K(x)/2, the
kernel part agrees with W1's FP[−K/2] up to the regularisation at 0 (Suzuki subtracts 2e^{−x/2}f(0), W1 subtracts f(0)), and the
constants differ accordingly (−log 4π − C₀ against ψ(1/4) − log π = −C₀ − log 8π, i.e. by log 2 = the integral of the difference
of the two regularisers against K/2). Both are the Weil explicit formula; I use W1's throughout and quote Suzuki's objects
(g_ζ, Ψ, λ_a) in his normalisation, noting that his a is W1's L (supp v ⊂ [−a, a]).

## 2. What was read, with locations

CITED-READ this session (text extracted from the arXiv PDFs; file names in `lit/` in parentheses):

- **Denisov, "Continuous analogs of polynomials orthogonal on the unit circle. Krein systems", arXiv:0908.4049** (IMRS 2006;
  `denisov_0908.4049.txt`). §1: Def. 1.3 (positive definite kernel), remark after it (for a continuous Hermitian kernel,
  pointwise positive definiteness ⇔ K ≥ 0 as an operator), Notation 2 (class G_∞: g continuous Hermitian, g(0) = 0, kernel
  g(x) + g(−y) − g(x − y) positive definite on every [0, r]), Thm 1.2 (G_∞ ⇔ g(x) = iβx + ∫(1 + iλx/(1+λ²) − e^{iλx}) dσ/λ² with
  ∫dσ/(1+λ²) < ∞, β and σ unique). §3: Def. 3.1 (g has an accelerant H iff g(x) = |x|/2 + ∫₀ˣ(x − s)H(s)ds), Thm 3.1 (H
  generates g ∈ G_∞ iff I + H_r ≥ 0 for all r, H_r f = ∫₀ʳ H(x − t)f(t)dt on L²(0, r); the proof writes ∫∫K φ'φ' = ((1 + H_r)φ, φ)),
  eq. (27) "∫e^{iλx}dσ = δ(x) + H(x)" (H = moments of σ − dλ/2π), eqs. (34)–(37) resolvent Γ_r and the continuous polynomials
  P(r, λ) = e^{iλr} − ∫₀ʳ Γ_r(r, s)e^{iλs}ds, P_*(r, λ) = 1 − ∫₀ʳ Γ_r(s, r)e^{iλ(r−s)}ds (exponential type r), Lemma 3.4,
  (55)–(56), **Thm 3.3 (Krein system P' = iλP − ĀP_*, P_*' = −AP, P(0) = P_*(0) = 1, with A(r) = Γ_r(0, r), eq. (58))**,
  Lemma 3.5 (A continuous, A(0) = H(±0)), Lemma 3.6 (Christoffel–Darboux (59); P(r, λ) = e^{iλr} conj P_*(r, λ̄); **P_* has no
  zeros in C_+ and P has zeros only in C_+ — for any Krein system**). §4: (65)–(66) transfer matrix X' = VX, V = [[iλ, −Ā],
  [−A, 0]], Lemma 4.1 det X = e^{iλr}, Thm 4.1 (X is J-contractive for λ ∈ C_+, J-unitary for real λ — for any A ∈ L¹_loc),
  **Thm 4.2 (any A ∈ C[0, ∞) ↔ a unique continuous accelerant; every continuous A is admissible)**, Remark 4.2 (A on [0, R]
  depends only on H on [0, R]). §5: formula A(r) = H(r) − ∫₀ʳ H(r − u)Γ_r(u, 0)du (p. 31), Thm 5.3 (A ∈ L²_loc ↔ H ∈ L²_loc, a
  homeomorphism). §8: Thm 8.2 (Szegő case: ∫ln σ'/(1+λ²) > −∞ ⇔ P(r, λ₀) ∈ L²(ℝ₊) ⇔ …). §9: (155)–(161) Schur algorithm,
  Lemma 9.1 (Riccati equation for the Schur function f_r), **Thm 9.3 (Toeplitz matrices T_j with unit diagonal and entries
  hH(kh): Schur parameters a_j^{(h)} satisfy sup_{δ<jh<R}|A(jh) − h^{−1}a_j^{(h)}| → 0; proof via (185) det T_{j−1}/det T_j ·
  (−a_{j−1}) = T_j^{−1}(j, 0) and the discretised resolvent equation)**, Thm 9.4. §11: Thm 11.1 (A ∈ L²(ℝ₊) ⇒ Szegő).
- **Suzuki, "Aspects of the screw function corresponding to the Riemann zeta function", arXiv:2206.03682v4** (J. LMS 2023;
  `suzuki_2206.03682.txt`). (1.1) Ψ(t) := 4(e^{t/2} + e^{−t/2} − 2) − Σ_{n≤e^t}Λ(n)n^{−1/2}(t − log n) + (t/2)((Γ'/Γ)(1/4) − log π)
  + (1/4)(C − e^{−t/2}Φ(e^{−2t}, 2, 1/4)); Thm 1.1 (∫₀^∞Ψ(t)e^{izt}dt = −z^{−2}(ξ'/ξ)(1/2 − iz) for Im z > 1/2; Ψ(t) =
  Σ_γ(1 − cos γt)/γ²); Krein's class G_a defined for 0 < a ≤ ∞ as continuous Hermitian g on (−2a, 2a) with G_g non-negative
  definite on (−a, a) (eq. (1.4)–(1.5)); Krein–Langer [14, Satz 5.9] bijection G_∞ ∩ {g(0) = 0} ↔ Nevanlinna Q with Q(iy)/y → 0
  via ∫₀^∞ g e^{izt} = −(i/z²)Q(z) (CITED-SECOND); Lagarias [18, (1.5)]: RH ⇔ Im i(ξ'/ξ)(1/2 − iz) > 0 on C_+ (CITED-SECOND);
  (1.8) g := −Ψ; **Thm 1.2 (RH ⇔ g is a screw function on ℝ)**; (1.9) G_g(t, u) = Σ_γ(e^{iγt} − 1)(e^{−iγu} − 1)/γ²; (1.10)–(1.11)
  the form ⟨·,·⟩_{G_g,a} and C₀(a) (mean-zero test functions supported in [−a, a]); **Thm 1.3 (RH ⇔ ⟨φ,φ⟩_{G_g,a} ≥ 0 on C₀(a)
  for every a; under RH positive definite on L²(−a, a))**; **Thm 1.4 (RH ⇔ G_g[a] has no zero eigenvalue for every a)**; Thm 1.5
  (G_g[a] trace class unconditionally); Thm 1.6 (RH ⇔ Ψ bounded); **Thm 1.7 (RH ⇔ Ψ(t) ≥ 0 pointwise)**; Thm 1.8 (Hankel
  determinants of the moments of e^{−t/2}Ψ). §3: (3.1) ⟨φ₁,φ₂⟩_{G_g,a} = Σ_γ (φ̂₁(−γ) − φ̂₁(0))(φ̂₂(γ) − φ̂₂(0))‾/γ²;
  **Prop. 3.1: ⟨Dψ₁, Dψ₂⟩_{G_g,a} = W(ψ₁ ⋆ ψ̃₂) for ψ_i ∈ C(a), D = d/dt, with D: C(a) → C₀(a) bijective (3.7)**; §3.4
  W(Δ_t) = Ψ(t) for the triangle Δ_t = R_t ⋆ R̃_t (3.9)–(3.10). §4: **Thm 4.1 (Ψ > 0 on (0, t₀) for some t₀ > log 2; proof by
  explicit Ψ' on [0, log 2) where "there is no contribution from the primes")**; Yoshida's Lemma 2 (⟨·,·⟩_W positive definite on
  K(a) for small a) and Lemma 3 (CITED-SECOND); Thm 4.2 (G_g positive definite on L²(−a, a) for 0 < a < a₀, unconditionally);
  Thm 4.3. §6: the expansion C − e^{−t/2}Φ(e^{−2t}, 2, 1/4) = 2t log(1/t) + At − …; Thm 6.1 (if RH fails, a non-trivial
  relation Σ w_γ(e^{iγt} − 1)/γ² = 0 on some (−a₀, a₀)). §7.1: under RH 0 ≤ Ψ ≤ 2Σγ^{−2} < 0.094.
- **Suzuki, "Weil's quadratic form via the screw function", arXiv:2606.09096v3** (Sept 2026, 33 pp.; `suzuki_or_other_2606.09096.txt`).
  §1.1: Yoshida [17] Prop. 1 (Q_W ≥ 0 on non-zero odd v ∈ C_c^∞ implies RH; on even v implies RH except possible real zeros),
  Yoshida Lemma 2 (positivity on K(a) for small a), Thm 2 (non-degeneracy ⇔ RH) (all CITED-SECOND); Bombieri's Problems 1–2 and
  Thm 3/5 with the remark that the continuity claim of [1, Thm 5] "calls for a more careful analysis"; Connes–Consani [3] §2
  (Q_W^a lower bounded, lower semicontinuous) and Connes–Consani–Moscovici [4] §3 (self-adjoint A_a with Q_W^a(v) = ⟨A_a v, v⟩,
  discrete spectrum bounded below, Thm 3.6; Thm 5.10 reality of zeros on finite-dimensional restrictions) (CITED-SECOND).
  (1.3) g(t) = −4(e^{t/2} + e^{−t/2} − 2) + Σ_{n≤e^{|t|}}Λ(n)n^{−1/2}(|t| − log n) − (|t|/2)(ψ(1/4) − log π) − (1/4)(Φ(1,2,1/4) −
  e^{−|t|/2}Φ(e^{−2|t|}, 2, 1/4)); (1.4)–(1.6) G, G_a = P_a G P_a on L²₀(−a, a), B_a = D*G_a D; **Thm 1.1 (A_a is the Friedrichs
  extension of B_a)**; Cor. 1.2; **Thm 1.3 (λ_a continuous in a)** and the remark that this re-proves Yoshida's "RH ⇔
  non-degeneracy for every a"; **Thm 1.4 (λ_a = log(1/a) + μ₁ − log(2π) + ψ(2) − 1 + O(a), λ_a simple, eigenfunction even, for
  small a; μ₁ > 0 a constant)**; **Thm 1.5 (for λ < λ_a the completion H(T_a) of C_c^∞(−a, a) under Q_W^a − λ‖·‖² carries
  D_a = i d/dx with deficiency indices (1,1); W(a, θ; z) of (1.11) is entire with only real zeros, its zeros the eigenvalues of
  the self-adjoint extensions)**; Cor. 1.6 (a conjectural limit formula implying RH, with the author's own caveat that proving it
  "will require λ = 0 for all sufficiently large a, which is equivalent to RH by Weil's criterion", and "does not appear to
  provide a simple route to a proof of RH"); **§2.2 eq. (2.2): g(t) = (1/2)|t| log|t| + A|t| + Σ_{n≤e^{|t|}}Λ(n)n^{−1/2}(|t| −
  log n) + r(t), r even C², r = O(t²), A = (log 2π + C₀ − 1)/2 = 0.707546…; the prime sum is zero for |t| < log 2** (the text
  says "(1/2) log 2", a slip: the first atom is at |t| = log 2); (2.5) the quadratic form of the prime terms as shifted inner
  products ∫_{−a}^{a−log n} v(x + log n)v(x)dx; §8.1 Q_W(v) = Q_G̃(Dv) = Q_G(Dv) (the screw-kernel operator G̃ of Krein–Langer
  [8, §5] versus the simpler G); §8.4 Bombieri's Problem 1 is the eigenvalue problem of G_a on L²₀(−a, a).
- **Suzuki, "Hamiltonians arising from L-functions in the Selberg class", arXiv:1606.05726v3** (JFA 281 (2021);
  `suzuki_or_other_1606.05726.txt`). (1.1)–(1.2) ξ(1/2 − iz) = (E + E^♯)/2 with E_ξ = ξ + ξ' at s = 1/2 − iz; E_ξ ∈ HB under RH +
  simplicity (CITED-SECOND, [26] = Lagarias); (1.5) canonical system −d/dt (A, B)ᵀ = z [[0, −1],[1, 0]] H(t)(A, B)ᵀ; the strategy
  (1-1)–(1-3) and its "serious obstacle": the inverse problem "is difficult in general" and the known methods "are usually not
  applicable if it is not known whether E ∈ HB". §2: E_L^{ω,ν}(z) = ξ_L(1/2 + ω − iz)^ν; Prop. 2.2 (E^{ω,ν} ∈ HB for ω > 1/2
  unconditionally, for 0 < ω ≤ 1/2 under GRH); (2.5)–(2.7) Θ = E^♯/E and **K_L^{ω,ν}(x) = ε^ν Σ_{n≤e^x} q^{ω,ν}(n) n^{−1/2}
  G^{ω,ν}_L(x − log n)** for x > 0 (q from the Dirichlet coefficients, G from the Gamma factor), continuous iff νωd_L > 1 (2.8);
  (2.9) K[t] on L²(−∞, t) with kernel K(x + y); **Thm 2.1 (K[t] Hilbert–Schmidt with continuous kernel; ±1 not eigenvalues on
  [0, τ)); "to understand K[t] we need only the values of K on [0, 2t)"; (2.10) H(t) = diag(1/γ(t), γ(t)), γ(t) = (det(1 +
  K[t])/det(1 − K[t]))²**; Thm 2.2 (the solution (A(t,z), B(t,z)) via the integral equations (1 ± K[t])φ_t^± = K(x + t), (2.12));
  Thm 2.3; **Thm 2.4 (GRH(L) ⇔ there is a sequence (ω_n, ν_n), ω_n ↓ 0, ν_nω_nd_L > 1, with det(1 ± K[t]) ≠ 0 for all t ≥ 0 and
  lim_{t→∞}J(t; z, z) = 0)**; §3 conditions (K1)–(K5), in particular (K4): K is C¹ outside a discrete set Λ with |K'| locally
  integrable. The introduction states that for small ω "K_L^ω is far from continuous functions and L²-functions … a serious
  obstacle": the construction does not reach ω = 0 (the Weil form itself).
- **Suzuki, "On the Hilbert space derived from the Weil distribution", arXiv:2301.00421v3** (`suzuki_2301.00421.txt`): the Weil
  distribution as W(ψ) = Σ m_γ ψ̂(−γ); E_ξ(z) := ξ(1/2 − iz) + ξ'(1/2 − iz) ∈ HB under RH ([8, Thm 1] = Lagarias, CITED-SECOND);
  **Thm 1.1 (under RH the completion H_W of C_c^∞(ℝ) under ⟨·,·⟩_W is isomorphic to the model space K(Θ_ξ) ≅ H(E_ξ) via the
  Fourier transform, ‖E_ξF‖² = π⟨ψ_F, ψ_F⟩_W)**. Yoshida's method "does not extend to the whole line".
- **Suzuki, "Screw functions of Dirichlet series in the extended Selberg class", arXiv:2209.12832v2** (`…_2209.12832.txt`):
  (1.1) g_F(t) := −iB_F t − (m₀/2)t² + Σ_{γ∈Γ_F∖{0}} m_γ(e^{−iγt} − 1)/γ²; **Thm 1.1 (F ∈ S^♯ without real zeros except possibly
  1/2: GRH(F) ⇔ Re(−g_F(t)) ≥ 0 for all t ≥ t₀, some t₀)**; Cor. 1.1 (zero-free right half-plane from the pointwise condition);
  g_F has a zero-free representation on the semi-extended class S^{♯♭} (§4). Relevant to the fakes: the screw-function
  formalism exists for every object with a functional equation (DH, EP5, EPQ2, Gdiv, H), not for TW.
- **Suzuki, "The screw line of the Riemann zeta-function and its applications", arXiv:2209.04658** (CITED-ABS: three equivalent
  conditions for RH from the screw line; "one of them explains the non-negativity of the Weil distribution by means of the norm").
- **Simon, "OPUC on one foot", arXiv:math/0502485** (`simon_0502485.txt`). (2.2)–(2.5) Carathéodory F and Schur f, F = (1 +
  zf)/(1 − zf); (2.17) Szegő recursion Φ_{n+1} = zΦ_n − ᾱ_nΦ_n^*, "called the Levinson algorithm" in engineering; (2.18) α_n =
  −Φ_{n+1}(0)‾; **Thm 2.1: ‖Φ_{n+1}‖² = (1 − |α_n|²)‖Φ_n‖², ‖Φ_n‖² = ∏_{j<n}(1 − |α_j|²); α_j ∈ D for nontrivial μ, and for a
  trivial μ with n points α_{n−1} ∈ ∂D**; Thm 2.3 Verblunsky (the map μ ↦ (α_j) is onto D^∞); (2.28)–(2.30) matrix recursion
  A(z, α) = ρ^{−1}[[z, −ᾱ],[−zα, 1]] and the inverse recursion; Thm 2.4 Geronimus; §3 Schur algorithm (3.1), **Thm 3.1
  (Geronimus: Schur parameters = Verblunsky coefficients)**, (3.10)–(3.12): ⟨zΦ_n, 1⟩ = α_n∏_{j<n}(1 − |α_j|²) and **c_{n+1} =
  α_n ∏_{j<n}(1 − |α_j|²) + polynomial(α₀, ᾱ₀, …, α_{n−1}, ᾱ_{n−1})** (Verblunsky's formula; the proof identifies the set of
  admissible c_{n+1} as a disk of radius ∏(1 − |α_j|²)); §4 "zeros of OPUC lie in D"; §8: D_n(dμ) = ∏_{j<n}‖Φ_j‖² (8.1),
  **Thm 8.1 Szegő: ∏(1 − |α_j|²) = exp∫log w dθ/2π, independent of the singular part (Verblunsky)**.
- **Romanov, "Canonical systems and de Branges spaces", arXiv:1408.6022** (`romanov_1408.6022.txt`): Thm 11 (exponential type
  of E = ∫₀^L √det H), Thm 13 (uniqueness of the canonical system with given E), Thm 15–16 (Weyl function convergence; the
  canonical system is isometric to L²(ℝ, dμ)), §9 Thm 17 (inverse problem for a measure with ∫dμ/(1 + t²) < ∞ on the
  semi-axis, by finite approximation). The survey's framing: "Unlike many other 1D inverse spectral theories (transformators,
  Krein systems), it …" — canonical systems are the general framework, Krein systems the accelerant special case.
- **Bombieri, "Remarks on Weil's quadratic functional in the theory of prime numbers, I", Rend. Lincei (9) 11 (2000) 183–233**
  (`bombieri2000.txt`, W2's Wayback copy): abstract (if RH fails with finitely many exceptions, "the number of negative eigenvalues
  is precisely one-half of the number of zeros failing to satisfy the Riemann Hypothesis, provided the truncation is big
  enough"); introduction: Yoshida "verifies this positivity for t = (log 2)/2"; Thm 3 (infimum attained on L²(E)); **Thm 5
  (μ_±(M), the even/odd infima on L²([M^{−1}, M]), are continuous decreasing functions of M; Suzuki 2606 §1.1 says the proof
  "calls for a more careful analysis")**; §8 the matrix H(Γ; t) on V = span{Φe^{±x/2}, Φe^{−iγx}}; **Thm 8 (the number of
  negative eigenvalues of H(Γ; t) equals the number of distinct complex conjugate pairs (γ, γ̄) in Γ)**; Thm 10 (finitely many
  off-line zeros ⇒ a linear relation among x^{−ρ} on [1, M₀] with half the ℓ² mass on off-line zeros); Thm 12 (for supp F in an
  interval of length < log 2, T[F ⋆ F̃] ≥ (log(1/|I|) − log log(1/|I|) − O(1))·‖F‖² — no prime terms; the proof writes the
  archimedean side as −(log π)F(0) + (1/2π)∫Re(Γ'/Γ)(1/4 + iv/2)|F̂(v)|²dv).
- **Lagarias, "The Schrödinger operator with Morse potential on the right half line", arXiv:0712.3238v6** (`lagarias_0712.3238.txt`):
  abstract; §1.3 "if the Riemann hypothesis holds, there is a natural candidate for a Hilbert–Polya operator within the de
  Branges theory … the associated canonical systems must exist" and "there exists a de Branges space with explicitly known
  canonical system for which the nonlinear transform above can be carried out to give a toy model Morse potential Schrödinger
  operator with k = −1/2 ([43])"; the Hilbert–Pólya potential "may be highly singular, involve fractal features, and be
  describable only as a distribution".
- **Burnol, "Scattering, determinants, hyperfunctions in relation to Γ(1−s)/Γ(s)", arXiv:math/0602425v2** (`…_math_0602425.txt`):
  **Thm 13 and (135)–(138): the Dirac system −d/du(A, B) with coefficient μ(a) = (d/du) log[det(1 + H_a)/det(1 − H_a)], u = log a,
  H_a the Hankel kernel on (0, a); Schrödinger potentials V_± = μ² ∓ μ' = −2 d²log det(1 ± H_a)/du²; the completed Mellin
  transforms A_a(s), B_a(s) are entire with all zeros on the critical line.** The same determinant structure as Suzuki's γ(t).
- **Lagarias, math/0601653** turned out to be "Zero spacing distributions for differenced L-functions" (de Branges structure
  functions from sum/difference operators for |h| ≥ 1/2); the intended "Hilbert spaces of entire functions and Dirichlet
  L-functions" (Frontiers in Number Theory, Physics and Geometry I, 2006, 365–377) was not obtained (umich 403) — FROM MEMORY /
  CITED-SECOND via Suzuki 2301 (1.3) and 1606 §1: the construction E_ξ = ξ + ξ' takes RH (+ simplicity) as hypothesis.
- **Connes–Consani 2006.13771 §6.2, Connes–van Suijlekom 2511.23257 §1–2** (W2's scratch directory copies; CITED-READ for the lines
  used): the Toeplitz discretisation of the compressed Weil operator, Carathéodory–Fejér for positive Toeplitz matrices of
  co-rank 1 (CvS Cor. 1.1, Props 2.1–2.2), positivity as hypothesis (CvS, W2 S_K).
- **Krein–Langer, IEOT 78 (2014) 1–69** "Continuation of Hermitian positive definite functions and related questions"
  (CITED-ABS: the continuation problem from a finite interval and its relation to direct and inverse spectral problems for
  canonical systems and strings); **Krein–Langer, J. Operator Theory 13 (1985) 299–417** (part IV: continuous analogues of
  orthogonal polynomials on the unit circle with respect to an indefinite weight, screw functions) (CITED-ABS/title only, JSTOR);
  **Langer–Langer–Sasvári, Methods Funct. Anal. Topology 10 (2004) 39–53** (CITED-ABS: f(t) = 1 − |t| is positive definite on
  (−2a, 2a) for a ≤ 1 and has one negative square for a > 1; "Krein established a close connection between the continuation
  problem … and the inverse spectral problem for differential operators"); Sasvári's survey (Oper. Theory Adv. Appl. 163, 2005)
  and Krein, Dokl. 26 (1940) 17–22 (CITED-ABS via the search page: every continuous positive definite function on (−a, a) has a
  continuous positive definite extension to ℝ, not necessarily unique).
- **The e9 Krein-filter memo** (`[auditor's tree]/krein_filter/KREIN_POSITIONS_FILTER_2026-10-12.md`, 866a6eba, CITED-READ to EOF): the
  Krein form of the gate-5 family is eigenvalue-blind (signature (n(n+1)/2, n(n−1)/2) for every curve and fake); the time delay's
  sign is weaker than zero-freeness (a fake keeps a positive delay until its off-line zero is within 0.05–0.1 of the line; over ℚ,
  DH's delay is positive on lines 0.21–0.26 right of 0.8085 + 85.70i); the Krein–Langer negative squares of the Schur kernel equal
  the number of poles of B_d in the half-plane, "which IS the zero count right of σ" (30/30); the function-field index is 0 or ∞;
  Hecke stability automatic (kernels at zeros are eigenvectors of the adjoint Hecke multipliers).
- **gate5 `g5_dladder_structures.md` §1.3** (:95–128, CITED-READ): the Krein family Φ_κ(t) = φ(½ + κ + it)φ(½ − κ + it) = conj D/D,
  unimodular, with delay 4[Re ξ'/ξ(1 + 2κ + 2it) + Re ξ'/ξ(1 − 2κ + 2it)] observing the line 1 − 2κ; no G×G-invariant Hermitian form
  (Bargmann: complementary series meets Re ν = κ in one point); delay scan: ζ positive for κ = 0.1, 0.2, negative for κ = 0.3 (line
  below ½); DH −110.7 at τ = 85.70 (κ = 0.1).
- **Connes–van Suijlekom, arXiv:2511.23257** (`2511.23257.txt`, CITED-READ for the lines used): Carathéodory–Fejér 1911 for
  positive semidefinite Toeplitz matrices; **Cor. 1.1 (a Hermitian PSD Toeplitz T ∈ M_{n+1} of rank n has a kernel vector whose
  polynomial has all its zeros on the unit circle)**; Props 2.1–2.2 (the positive linear form on the Toeplitz operator system
  defines a positive measure on U(1)); Thm 1.2/6.1 (the continuous analogue for a real distribution D on [0, L], positivity as
  hypothesis; Remark 4.3). **Connes–Consani, arXiv:2006.13771 §6.2** (`2006.13771.txt`): the discrete approximation of the
  compressed operator on I = [−½ log 2, ½ log 2] by the Toeplitz matrix ½(1 + ω T_q); (107) the eigenvector of the largest
  eigenvalue has a polynomial with all roots of modulus 1; (110) the co-rank-1 decomposition of S = λ − ½(1 + ωT_q) into rank-one
  Toeplitz projections e(z_j) at the roots. Both are the CF structure of W2 S_K at the extremal (λ_min) direction — the
  minimiser's Fourier transform has unimodular/real zeros exactly when the section is PSD of co-rank 1, i.e. at the crossing.
- **X3's ledger, `cx1/X3/ledger.md`** (35088d8b, same-session, unreviewed; CITED-READ §0, §3.1–3.2, §5): Table 1 (U_L against
  W3's envelope), **Table 2 (CERTIFIED per-atom tolerances tol_n(L) = U_L/S_n(L), S_n = 2n^{−1/2}f_e(log n)/‖g‖² at gate-0's N = 96
  witness; Λ(2): 6.3e−6 (0.54), 3.2e−6 (0.549), 7.1e−8 (0.60), 1.3e−11 (0.70), 1.0e−13 (0.75), 4.2e−16 (0.80), 9.3e−22 (0.90),
  1.2e−28 (1.0) relative; Λ(3) unconstrained at 0.55 (82×), 1.0e−3 at 0.60, 4.2e−6 at 0.65; Λ(4) 0.92 at 0.70, 1.1e−5 at 0.75)**;
  **Lemma P (PROVED there, constant-free): every pointwise bound |ψ(x) − x| ≤ B(x) valid for ζ on [1, X), X ≤ 8, admits ψ + t·1_{[2,∞)}
  for 0 ≤ t ≤ 5 − log 60 = 0.9057**; the corollary that no pointwise PNT bound proves POS(L) at any L ≥ 0.4.
- **bb's REVIEW_KTKF1.md** (78130fdec, CITED-READ to EOF): Q1–Q3, KF-B1–B8, the recorded KT-KF1 v2 (PLAN.md Addendum 1 b527e998,
  in-force text 2c06229f, clause (d) included).

FROM MEMORY (flagged, not read): Krein–Langer's indefinite continuation theorem (a continuous Hermitian function on (−2a, 2a) with
κ negative squares has a continuation to ℝ with κ negative squares, the continuations parametrised by generalized Nevanlinna
functions of class N_κ; Math. Nachr. 77 (1977) and the 1985 part IV); the extension of Krein's 1940 theorem to positive-definite
distributions on an interval (I believe it is in Sasvári's 1994 book; I did not find a readable statement — it is not needed
below, see §3); de Branges's Theorem 40 / ordering theorem (uniqueness of the chain of de Branges subspaces of L²(μ)); the
Schur–Cohn stability test.

## 2f. (f) The precision law in flow coordinates (bb's Q3 / KF-B4; answered first)

**The question (bb, REVIEW_KTKF1 Q3).** The flow's state at step n is the Levinson predictor plus the CF radius r_n (the prediction
error). Does r_n track m(L), so that the inverse map from data to coefficients has condition number ~1/r_n and the step needs the data
at relative precision r_n (W2 §3's wall, hecke_step.md :187–192: E at relative precision 2√(m(L)m_D) ≈ exp(−9.1Le^{2L}), while
Euler-product inequalities give O(1))? Or does a continuum coefficient grow only exponentially while m(L) collapses doubly
exponentially, turning the wall into a growth-rate question?

**Setting (bb's KF-B2 convention, used throughout this section).** hodge1's h-scaled cubic B-splines φ_j = M₄((x − c_j)/h) on [−L, L],
h = 2L/(n + 3), n splines, c_j = −L + (j + 2)h (`weil_form.py` :155–190, CITED-READ); the Gram is exactly Toeplitz with column
c_m = W(hM₈((x − mh)/h)) (lags mh ± 4h), so **2L = (n + 3)h**; the atom at log m₀ enters the Gram exactly when 2L > log m₀ (the
autocorrelation of the two extreme splines is supported on [2L − 8h, 2L]) and is smeared over 8h = twice the spline support (bb's
4r with r = 2h). The flow is the Levinson recursion on c: κ_m, ε_m = det T_{m+1}/det T_m, the prediction-error filter ã (last
coefficient 1) with ε_n = ãᵀT_{n+1}ã, and T_{n+1} > 0 ⇔ T_n > 0 and |κ_n| < 1 (Simon Thm 2.1). The CF radius for the next lag entry is
ε_{n−1} (Verblunsky's formula, Simon (3.12)). Script `k1_precision.py` → `k1_precision.txt` (mpmath, dps 50, h = 0.02, n = 51–77) and
`k1_precision_refine.txt` (dps 60, h = 0.01, L = 0.70, 0.75, 0.80); a data perturbation is the comb Λ + tδ_{log n₀}, whose column is
c − tσ with σ_m = n₀^{−1/2}[g_m(log n₀) + g_m(−log n₀)], g_m = hM₈((· − mh)/h), i.e. T(t) = T − tΣ, Σ = Toeplitz(σ) (the form is linear
in the weights, exactly as X3 §3.1 uses).

**F1 (PROVED; the radius is a one-direction Schur complement).** ε_n = 1/(T_{n+1}^{−1})_{nn} = 1/Σ_k (v_n^{(k)})²/λ_k over the
eigenpairs of T_{n+1}. Hence ε_n ≥ λ_min(T_{n+1}) and, keeping only the bottom term, **(v_n^{(min)})² ≤ λ_min/ε_n**: the minimiser's
component on the newest (edge) spline is at most √(λ_min/ε). The radius is O(1) precisely because the minimiser has almost no weight
at the edge — W2 Lemma 4 ("an entering atom has no influence at entry") and X3's "unconstrained at entry" in flow coordinates.
COMPUTED: v_{n−1}² = 1.0e−6, 5.1e−8, 8.8e−11 against the bound λ_min/ε = 2.6e−6, 9.9e−8, 1.6e−10 at L = 0.54, 0.60, 0.70.

**F2 (PROVED; the radius's sensitivity is the resolvent).** ε_n(t) = min{xᵀT_{n+1}(t)x : x_n = 1}, so by the envelope theorem
dε_n/dt|₀ = −ãᵀΣã with ã the minimising filter at t = 0; and ãᵀT_{n+1}ã = ε_n ≥ λ_min‖ã‖², so ‖ã‖² ≤ ε_n/λ_min and
**|dε_n/dt| ≤ ‖Σ‖ ε_n/λ_min**: the RELATIVE sensitivity of the room is at most ‖Σ‖/λ_min(T_{n+1}). COMPUTED (coordinate units;
`k1_precision.txt`): ε_{n−1} = 2.27e−3, 1.01e−3, 1.89e−4 while λ_min = 5.94e−9, 1.00e−10, 3.03e−14 (L = 0.54, 0.60, 0.70);
ãᵀΣã = 64, 3.2e3, 3.0e6 against vᵀΣv = 4.2e−4, 6.1e−4, 8.8e−4 on the normalised minimiser, ratio 1.5e5, 5.2e6, 3.4e9 versus ε/λ_min =
3.8e5, 1.0e7, 6.2e9: the bound is attained within a factor 2.5–2.0. So the room is tame and its conditioning is 1/λ_min.

**F3 (the tolerance in flow coordinates equals the λ_min tolerance; PROVED to first order, COMPUTED exactly).** The comb's chain
fails when some ε_m(t) reaches 0; to first order at the last step t_flow = ε_{n−1}/ãᵀΣã, and the Rayleigh estimate is t_λ = λ_min/vᵀΣv;
the exact class tolerance t* (root of λ_min(T − tΣ) = 0, concave in t, secant iteration) is:

| L | 2L | atom | ε_{n−1} (room) | ãᵀΣã (sensitivity) | t_flow = room/sens | t_λ = λ_min/vᵀΣv | exact t* | t*/Λ(n₀) | X3 Table 2 rel tol (CERTIFIED, Legendre N = 96) | failing step at 1.001 t* |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.54 | 1.08 | 2 | 2.27e−3 | 64.0 | 3.54e−5 | 1.408e−5 | **1.4028e−5** | 2.02e−5 | 6.3e−6 | last (m = 50 of 50): κ 0.511 → 1.0018 |
| 0.60 | 1.20 | 2 | 1.01e−3 | 3.17e3 | 3.17e−7 | 1.638e−7 | **1.6365e−7** | 2.36e−7 | 7.1e−8 | last (56 of 56): 0.612 → 1.0013 |
| 0.70 | 1.40 | 2 | 1.89e−4 | 3.00e6 | 6.30e−11 | 3.458e−11 | **3.4572e−11** | 4.99e−11 | 1.3e−11 | last (66 of 66): 0.611 → 1.0012 |
| 0.75 | 1.50 | 2 | 1.52e−4 | 3.86e6 | 3.93e−11 | 3.607e−12 | **3.6004e−12** | 5.19e−12 | 1.0e−13 | last (71 of 71): 0.550 → 1.0076 |
| 0.80 | 1.60 | 2 | 9.59e−5 | 1.12e7 | 8.58e−12 | 1.901e−12 | **1.7457e−12** | 2.52e−12 | 4.2e−16 | last (76 of 76): 0.520 → 1.0019 |
| 0.55 | 1.10 | 3 | 2.04e−3 | 1.11e−14 | 1.84e11 | 1.36e11 | **8.78e10** | 8.0e10 | 82 (unconstrained) | last (51 of 51) |
| 0.60 | 1.20 | 3 | 1.01e−3 | — | — | 9.01e−3 (L² pencil) | **8.162e−3** | 7.43e−3 | 1.0e−3 | last (56 of 56): 0.547 → 1.0008 |
| 0.70 | 1.40 | 3 | 1.89e−4 | 1.25e3 | 1.51e−7 | 8.443e−8 | **8.386e−8** | 7.63e−8 | 1.7e−8 | last (66 of 66): 0.593 → 1.0011 |
| 0.70 | 1.40 | 2, **h = 0.01**, dps 60, n = 137 | 8.98e−4 | 1.86e7 | 4.82e−11 | 1.882e−11 | **1.8816e−11** | 2.71e−11 | 1.3e−11 | last (136 of 136): 0.507 → 1.0018 |

For n₀ = 3 at L = 0.70 the ratio ãᵀΣã/vᵀΣv = 3.5e9 against ε/λ_min = 6.2e9 (factor 1.8); for the h = 0.01 refinement at L = 0.70,
4.2e10 against 1.07e11 (factor 2.6), the L²-normalised class minimum is 8.39e−13 (a factor 2.0 above X3's certified 4.18e−13, down
from 3.6 at h = 0.02) and the class tolerance 2.71e−11 relative (down from 4.99e−11, toward X3's 1.3e−11): the spline class converges
toward the certified values as h halves, and the room/sensitivity structure is unchanged by the refinement. The h = 0.01 windows at
L = 0.75 and 0.80 (`k1_precision_refine.txt`, 85f840e8): at 0.75 (n = 147) ε = 5.35e−4, ãᵀΣã = 1.15e9, exact t* = 1.870e−13 (relative
2.70e−13 against X3's 1.0e−13, down from 5.2e−12 at h = 0.02), ratio 2.28e12 against ε/λ = 5.65e12 (factor 2.5), last step 0.532 → 1.0018;
at 0.80 (n = 157) the class is still unconverged (L² pencil 7.0e−16 against U_L 1.66e−17, ×42, down from ×8200), exact t* relative
1.81e−14 against 4.2e−16, and the structural ratio widens to 8.1e11 against 6.1e13 (factor 75) with the first-order flow estimate off by
the same factor: the range 1.8–2.6 for the ratio holds where the class is within ×4 of certified (L ≤ 0.75), and beyond that the class,
not the law, is what is being measured.

L²-normalised class minima (pencil T v = λMv, M the spline mass matrix; `k1_precision_v2.txt`): 2.98e−7, 5.01e−9, 1.52e−12, 1.81e−13,
1.36e−13 at L = 0.54, 0.60, 0.70, 0.75, 0.80 against X3/W1's CERTIFIED U_L (Legendre N = 96) 1.06e−7, 1.61e−9, 4.18e−13, 3.67e−15,
1.66e−17: factors 2.8, 3.1, 3.6, 49, 8200 — the h = 0.02 spline class is a coarser class than Legendre N = 96 and saturates past
2L = 1.5. The L²-normalised Rayleigh tolerance λ/S(v) equals the exact t* to four digits at every window (1.4082e−5, 1.6382e−7,
3.4578e−11, 3.6071e−12, 1.9013e−12; 9.01e−3 for n₀ = 3 at 0.60), so the coordinate and L² bottom vectors agree and the perturbation is in
the linear regime.

**Chain profile (COMPUTED, window-independent by nesting: the Toeplitz column depends only on h).** ε_m = 0.0123 (m = 10, 2L = 0.26),
0.0108 (20), 0.0076 (30), 0.0049 (40), 0.0023 (50, 2L = 1.06), 5.9e−4 (60, 1.26), 1.57e−4 (70, 1.46); κ_m/h = 5.0, 6.6, 11.4, 12.3,
11.4, 17.1, −3.2. The radius decays geometrically at an accelerating but modest rate (×3.3 over m = 30 → 50, ×14 over 50 → 70), while
λ_min over the same range falls from ~1e−3 (2L ≈ 0.7) to 1.5e−12 (2L = 1.4) in L² units and the true m(L) to 4.2e−13: **bb's
second premise holds literally — the flow's coefficient varies exponentially while the margin collapses doubly exponentially.**

Reading. (i) The exact class tolerance agrees with the Rayleigh estimate to 3–4 digits at every window and with the first-order flow
estimate to a factor 2 (the perturbation is tiny, so first order in λ_min is exact, while the last-step filter sees only part of
Σ). (ii) The class tolerances at L ≤ 0.70 are 3.2–3.8 times X3's certified values on the Legendre N = 96 class: two classes, two
Ritz upper bounds on the true tolerance; X3's is the tighter. (iii) At L = 0.75 and 0.80 the h = 0.02 spline class saturates
(λ_min stalls at 3.6e−15, 2.7e−15 in coordinate units while X3's U_L falls from 3.7e−15 to 1.7e−17), and its tolerance is 50–6000 times
X3's: the class, not the flow, is the limit there (bb's KF-B6 in another guise; the h = 0.01 refinement at L = 0.70 in the table above
halves the gap to X3's values and leaves every structural ratio where it was; its L = 0.75, 0.80 windows are in
`k1_precision_refine.txt`). (iv) **In every case the comb's chain runs normally — κ ≈ 0.5–0.6, ε unchanged to three digits — until
the very last step, where κ crosses 1 by 0.1–0.8 %.** Nothing in the state at the penultimate step announces the failure. The atom at
log 3 at L = 0.55 (one step past onset) has ãᵀΣã = 1.1e−14 and vᵀΣv = 2.5e−20: invisible, as X3 found (tolerance 82 × Λ(3) there).

**F4 (which branch; the answer).** Both of bb's branches are partly right and the second's conclusion is wrong:
- *Radius.* ε_{n−1} does not track m(L): it falls by ×24 from L = 0.54 to 0.80 while λ_min falls by ×2·10⁶ (class-saturated) and
  the true m(L) by ×6·10⁹ (X3 Table 1). κ_m/h stays between −10 and +23. So the flow's own coefficient is tame — bb's second premise.
- *Conditioning.* By F2 the map data → (predictor, radius) has relative condition number ‖Σ‖/λ_min(T), attained within a small factor
  (F3). The information that m(L) is small sits in the FILTER ã (‖ã‖² = 1.5e5 … 3.9e9), not in the radius. So any statement about the
  radius or the coefficient derived from the data needs the data at relative precision τ(L) = t*/w ≈ m(L)/(w·S): the wall of W2 §3,
  unchanged — bb's first branch in substance, with the 1/m(L) factor relocated from the margin to the sensitivity.
- *Why the growth-rate branch cannot open the round (PROVED, given X3's CERTIFIED combs).* An a-priori bound "the coefficient stays
  finite on [0, 2L]" is the conclusion POS(L) itself (E4/E5: existence of the chain). To prove it from properties of the data one
  needs properties that FAIL for every datum whose coefficient blows up. X3's combs Λ + tδ_{log n}, t > tol_n(L) (CERTIFIED indefinite
  at every L ≥ 0.4 in Table 2), keep Λ ≥ 0, prime-power support, exact positions, and — Lemma P, PROVED there — every pointwise PNT
  bound valid for ζ on [1, e^{2L}) for t ≤ 0.9057; their coefficient blows up at the last step with no precursor (F3 (iv)). Hence every
  property that excludes them pins the weight to within τ(L), i.e. uses the data at the precision of the wall. The growth of the
  coefficient is not the issue; its finiteness is, and finiteness is decided at precision τ.
- *The item-5/item-7 knock-out (PROVED as a structural statement; bb's "consequence" made explicit).* Let R satisfy KT-KF1 v2
  items 0–5 for ζ. Take a control C = Λ + tδ_{log n₀}, t = (1 + ε')tol_{n₀}(L_f) (X3 Table 2; L_f its first failing window). After
  the kick steps at 2L ≈ log n₀, C's data coincide with ζ's for every later lag, so C's later evolution and kicks are ζ's; by item 5
  (evolution preserves R for EVERY state in R) and the identical later kicks, R can eject C only at its own kick step (item 7's last
  sentence). At that step C's state differs from ζ's by O(t·overlap/ε), which tends to 0 at onset (F1, F3 (iv)): R's boundary must
  pass within τ(L_f)·O(overlap) of ζ's state in the kicked direction. So R's margin at the kick (item 3's "quantitative margin") is at
  most the tolerance of a FUTURE window — a look-ahead of exactly the kind item 3(i) excludes, and its value, τ(L_f) ≈ m(L_f)/S, is
  the margin WW-1 could not produce without the zeros. The only R that ejects every such C with no look-ahead is R = {the exact ζ
  data}: zero margin, S_sieve's "a ≡ 1", vacuous (W2 §2).

**Verdict for K1(f).** The precision law in flow coordinates is S_K's tolerance law: the kick step must know W's data (weights and,
by bb's KF-B8, positions) to relative precision τ(L) = m(L)/(w·S_n(L)), 6.3e−6 (L = 0.54) … 1.2e−28 (L = 1.0) by X3's certified table,
because that is the relative conditioning of the flow's own state (F2–F3); the flow's coefficient is tame but its tameness is decided
at that precision (F4). Stop clause (b) ("every natural invariant is a relabelling or banking", §7) and the user-included clause (d)
("the flow's radius tracks m(L)" — in the corrected form: the radius's conditioning tracks 1/m(L)) both fire. For item 7, the controls a
kick-step invariant must eject are X3's combs at (n, L) = (2, 0.54…1.0), (3, 0.60…1.0), (4, 0.75…1.0), (5, 0.90, 1.0), (7, 1.0), each at
the kick step of its own atom; by the knock-out above none can be ejected there by an R with a margin.

## 3. (a) The equivalence, in the fixed convention

Let POS(L) mean Q_L(g) ≥ 0 for all real g ∈ C_c^∞(−L, L) (W1's class; complex g adds nothing since W is real and even).

**E1 (PROVED, definition).** POS(L) ⇔ W restricted to the open interval (−2L, 2L) is a positive-definite distribution there
(⟨W, g ⋆ g̃⟩ ≥ 0 whenever supp g ⊂ (−L, L)). The lag range (−2L, 2L) is Krein's r = 2L.

**E2 (PROVED here from Suzuki Prop. 3.1 and one line).** POS(L) ⇔ the screw kernel G_g(t, u) = g(t − u) − g(t) − g(−u) + g(0)
with g = g_ζ (Suzuki (1.3) = −Ψ) is a non-negative operator on L²(−L, L) ⇔ g_ζ|_{(−2L, 2L)} ∈ G_L (Krein's class, Suzuki
(1.4)–(1.5)). Proof. Prop. 3.1 (3.8): for ψ ∈ C(a), ⟨Dψ, Dψ⟩_{G_g,a} = W(ψ ⋆ ψ̃), and D maps C(a) bijectively onto C₀(a) (mean-zero
smooth functions supported in [−a, a]) (3.7). So POS(a) ⇔ ⟨φ, φ⟩_{G_g,a} ≥ 0 for all φ ∈ C₀(a). For a general φ ∈ L²(−a, a) with
c := ∫φ, put μ := φ − cδ₀. Since g(0) = 0 and g is even, ⟨G_g φ, φ⟩ = ∫∫g(t − u)φ(u)φ(t) − 2c∫gφ + c²g(0) = ∫∫ g(t − u) dμ(u)dμ(t),
and the right side is the limit of the mean-zero form on mean-zero smooth approximants of μ (g continuous). Hence positivity
on C₀(a) ⇔ positivity of G_g[a] on all of L²(−a, a) ⇔ (continuous kernel) pointwise positive definiteness of G_g on (−a, a)
(Denisov, remark after Def. 1.3) ⇔ g|_{(−2a,2a)} ∈ G_a. ∎ The same identity shows why the base point drops out: G_g(t, 0) ≡ 0.

**E3 (CITED-READ).** POS(L) ⇔ λ_L ≥ 0, where λ_L is the bottom of the spectrum of the self-adjoint operator A_L with
Q_W^L(v) = ⟨A_L v, v⟩ (Connes–Consani–Moscovici, via Suzuki 2606 Thm 1.1/Cor. 1.2: A_L is the Friedrichs extension of
B_L = D*G_L D and λ_L is the infimum of the Rayleigh quotient over C_c^∞(−L, L)); λ_L is continuous in L (Suzuki Thm 1.3) and
λ_L = log(1/L) + μ₁ − log 2π + ψ(2) − 1 + O(L) as L → 0 (Thm 1.4). W1's λ_min(L) (crossings.md §10, certified upper bounds) is
a class Ritz value of λ_L.

**E4 (PROVED, standard; the de Branges reading).** Suppose POS(L) with Q positive definite on the window (W1's ζ data: every
computed window; for the fakes below L*_F this is Yoshida/Bombieri non-degeneracy, Suzuki Thm 1.4's direction "RH ⇒ non-
degenerate" per object). For t ≤ L let H_t := the completion of {ĝ : supp g ⊂ [−t, t]} under Q. These are nested Hilbert spaces
of entire functions of exponential type ≤ t, and H_t depends only on W|_{(−2t, 2t)} (trivial: Q_t(g) only reads lags < 2t). By
Krein's extension theorem (for the mollified data this is Krein 1940, CITED-ABS; for the distribution itself FROM MEMORY — but
NOT needed for the chain: the chain is built from the window data alone) there are positive measures μ on ℝ with μ̂ = W on
(−2L, 2L), and for every such μ, Q_t(g) = ∫|ĝ|²dμ for t ≤ L; the chain is the chain of Paley–Wiener-type subspaces of L²(μ),
hence a de Branges chain (axioms as in Suzuki 2606 §7 / 2301 §2, CITED-READ as framework), with a Hamiltonian H(t) on [0, L],
unique up to reparametrisation (Romanov Thm 13; de Branges ordering theorem FROM MEMORY), whose exponential-type
parametrisation is t = L itself (Romanov Thm 11). Conversely a positive-definite chain norm is a positive form: "the unshifted
canonical system exists on [0, L]" ⇔ POS(L) with non-degeneracy. The shifted chain (norm Q − λ‖·‖², λ < λ_L) exists for EVERY L
(Suzuki Thm 1.5, CITED-READ) — this is the flow analogue of W2's S_C(L): always available, content-free; the content is whether
λ = 0 is admissible.

**E5 (the Krein-system reading does not exist; PROVED, in W1's normalisation as bb asked).** Krein's Def. 3.1 requires g = |x|/2 +
∫₀ˣ(x − s)H(s)ds with H continuous or L²_loc (Denisov Thms 4.2, 5.3), i.e. the kernel W = g'' must be δ + H. In W1's normalisation
(§1) the archimedean kernel is Cδ₀ + FP[−K(|u|)/2] with K(u) = 2e^{−u/2}/(1 − e^{−2u}) = 1/u + 1/2 + O(u) as u → 0⁺ (expand
2e^{−u/2}/(2u − 2u² + …)), so ⟨FP[−K/2], f⟩ = ½∫(f(0) − f(u))K(|u|)du = −∫₀^∞ (f(0) − f(u))/(2u)·… : the kernel is −1/(2|u|) in the
finite-part sense plus a bounded function — a log-type singular distribution (its Fourier transform grows like log|t|, matching the
spectral density Re ψ(1/4 + it/2) ~ log(t/2), §1), not δ + L¹_loc. Integrating twice, g_ζ = −W (second antiderivative) has
g_ζ(t) = ½|t| log|t| + A|t| + (atoms) + O(t²): Suzuki 2606 eq. (2.2), coefficient ½ ✓ (CITED-READ, independent check of the
normalisation). The prime part is atoms, so the "accelerant" would be measure-valued with a non-integrable diagonal: formally
H = g_ζ'' − δ ∼ 1/(2|t|) near 0 — not locally integrable. Hence W has no accelerant and there is no Krein system (57) for the
Weil distribution; the Toeplitz data of W have a log-divergent diagonal (COMPUTED: c₀(h) − log(1/h) = −1.380, −1.398, −1.406 at
h = 0.02, 0.01, 0.005, `k1_small_checks.txt`; PROVED: ∫_h^1 K(u)du = log(1/h) + O(1) from K ∼ 1/u). Denisov's discretisation
theorem (Thm 9.3: a_j^{(h)} ≈ hA(jh) for Toeplitz matrices with unit diagonal and entries hH(kh)) does not apply, and K0
should not expect κ_m/h to converge to a coefficient function (§9).

So the statement the brief asks for reads: **window positivity on [−L, L] ⇔ the screw function g_ζ is in Krein's class G_L
(kernel positive on (−L, L)², lags up to 2L) ⇔ the (unshifted) de Branges chain / canonical system exists up to type L.** In
Krein's accelerant convention the "length" is ℓ = 2L (the lag range), in the de Branges convention it is L; PLAN §1 ("ℓ = 2L")
and §2 ("[0, 2L] or [0, L]") are both right once the convention is named, and the kicks sit at ℓ = log m, L = (log m)/2.

## 4. (b) The jump condition at a point mass

**K1 (continuity; CITED-READ + PROVED).** λ_L is continuous in L (Suzuki 2606 Thm 1.3; Bombieri Thm 5 for each parity with the
caveat noted). More directly (PROVED): for supp g ⊂ [−L, L] with 2L = log m + δ, the new atom contributes
−2Λ(m)m^{−1/2} f_e(log m) with f(log m) = ∫_{L−δ}^{L} g(v) g(v − log m) dv (the overlap of g with its shift has length δ), so
|f(log m)| ≤ ‖g 1_{[L−δ, L]}‖ ‖g 1_{[−L, −L+δ]}‖ → 0 as δ → 0 for every fixed g, uniformly on bounded sets of smooth g. W2 Lemma 4
is this bound. **There is no instantaneous transfer of the state at the entry of an atom.** The state of the flow in every
reading of §3 (λ_L; the chain norms; Suzuki's W(a, θ; z)) is continuous at L = (log m)/2.

**K2 (the kick on the slope; PROVED under two hypotheses; derivation by dilation, as bb's K1-B2 requires).** For a fixed g the form
value does not depend on L, so the L-derivative must be taken on a fixed space: dilate [−L, L] to [−1, 1] by G(t) := √L g(Lt), so
‖G‖ = ‖g‖ and the L-dependence moves into the kernel. The atom's term becomes −2Λ(m)m^{−1/2} F(s) with s := (log m)/L and
F(s) := ∫_{s−1}^{1} G(t)G(t − s)dt (the autocorrelation of G at lag s; F(s) = 0 for s ≥ 2, and f(log m) = L·F(s) in the original
variables). Near s = 2, F(s) = (2 − s)G(1)G(−1) + O((2 − s)²) for G continuous at the edges. Assume λ_L is a simple eigenvalue of
A_L near L₀ = (log m)/2 with real normalised eigenfunction G_L on [−1, 1] continuous to the edges and continuous in L (Suzuki Thm 1.4
gives simplicity and evenness for small L; in general an assumption). Hellmann–Feynman on the fixed space gives dλ/dL = ∂_L Q_L(G)|_{G = G_L},
and the new term's L-derivative at entry is −2Λ(m)m^{−1/2}·F'(s)·(ds/dL) with F'(2⁻) = −G(1)G(−1) and ds/dL = −log m/L² = −2/L₀ at
L = L₀ (log m = 2L₀): the product is −2Λ(m)m^{−1/2}·(−G(1)G(−1))·(−2/L₀) = −4Λ(m)m^{−1/2} G(1)G(−1)/L₀ = −4Λ(m)m^{−1/2} g(L₀)g(−L₀),
since G(±1) = √L₀ g(±L₀) gives G(1)G(−1) = L₀ g(L₀)g(−L₀) and the factors L₀ cancel. Hence

    Δ(dλ_L/dL) at L = (log m)/2  =  −4 Λ(m) m^{−1/2} g_{L₀}(L₀) g_{L₀}(−L₀) / ‖g_{L₀}‖²
                                 =  −4 Λ(m) m^{−1/2} |g_{L₀}(L₀)|²/‖g‖²   (even minimiser),
                                    +4 Λ(m) m^{−1/2} |g_{L₀}(L₀)|²/‖g‖²   (odd minimiser).

This is the jump condition: **the atom kicks the slope of the margin, by the mass Λ(m)m^{−1/2} times the squared boundary value of
the current minimiser, lowering the even sector and raising the odd sector** — the parity structure of the pole term (W2 §4,
S_c″) reappears at every atom, because f(log m) near entry is a product of the two edge values.

**K2′ (the crossing pattern as an offset-against-excess law; bb's KF-B7, PROVED in form, COMPUTED where the record has numbers).**
For a coefficient-driven fake F whose first wrong atom is n₀ with weight w_F = w_frame + x (x the excess over the frame's weight;
TW: Λ_TW(2) = 2.68Λ(2), x = 1.16; Gdiv: c(3)e^{−log3/2} with c(3) = 3 log 3 against log 3; H: c(9) = 15 log 3), the window form is
λ_F(L) = λ_frame-with-correct-atom(L) − 2x n₀^{−1/2} f_e(log n₀; L)/‖g‖² evaluated at the minimiser, and f_e(log n₀; L) grows from 0 at
onset L₀ = (log n₀)/2 (K1). The crossing offset Δ = L*_F − L₀ therefore solves margin(L₀ + Δ) = 2x n₀^{−1/2} S̃(L₀ + Δ), with S̃ the
overlap of the minimiser at lag log n₀ (X3's S_n(L)/2 in its notation): **the offset is set by the excess against the growth of
the overlap, not by a jump.** Record values (CERTIFIED crossings, exact onsets): TW crosses Δ = 0.0114 past onset with excess x = 1.16 (margin at onset
≈ 1.3e−3 in ζ's frame), Gdiv Δ = 0.0038 with x = 2 log 3 (margin at onset ≈ 2e−2, W1 Table 3), H Δ = 0.031 with x = 14 log 3
(margin ≈ 3.1 at onset): three (margin, excess, offset) triples for K0 to fit against the overlap growth S̃(L₀ + Δ); no fit is made
here. This is bb's "three points, unproved" pattern given the mechanism it did not need: W2 Lemma 4 plus continuity. K0 can test the law against X3's S_n(L) table (n = 3: S₃ = 5.9e−10 at 0.55, 1.4e−6 at 0.60, 8.6e−6 at 0.65) rather than
a jump. Consistency check (COMPUTED from
W1 §5): at L = 0.35 (δ = 2(0.35 − 0.3466) = 0.0069) W1's p = 2 term at the minimiser is −4.446e−5, so f_e(log 2)/‖g‖² = 4.5e−5
and g(L)g(−L)/‖g‖² ≈ 4.5e−5/0.0069 = 6.5e−3 — the window minimiser is small at the edges (the flat test would give 1/(2L) = 1.44),
which is why the slope kick (−4·0.49·6.5e−3 ≈ −0.013 per unit L) does not immediately kill a margin of 1.3e−3 that is itself
decaying at rate 35 per unit L (W1 §5: −d ln λ/dL ≈ 35 near 0.35, with the DIP at p = 2's entry, 35.2 → 31.4). The dip is K2's
odd-sector sign: W3 §0 shows the odd sector of arch + pole is the binding one past L_A = 0.3716, and the p = 2 atom raises it.

**K3 (Toeplitz discretisation; PROVED, COMPUTED).** In the orthonormal step basis φ_j = h^{−1/2}1_{[jh,(j+1)h)} the Gram sequence
is c_k = ∫W(u) hat_h(u − kh)du, hat_h = (1 − |u|/h)_+, and the atom at log m changes only the entries with |kh − log m| < h:
Δc_k = −Λ(m)m^{−1/2}hat_h(log m − kh). The Levinson reflection coefficient κ_m = −(c_m + Σ_{j<m}a_j^{(m−1)}c_{m−j})/ε_{m−1} depends
on c_m linearly with coefficient −1/ε_{m−1} and on the past through the filter a^{(m−1)} and ε_{m−1}. Hence, at the first entry
the atom touches (the past identical with and without the atom),

    κ_m^{ζ} − κ_m^{pf} = Λ(m) m^{−1/2} hat_h(log m − mh) / ε_{m−1},     ε_{m−1} = c₀ ∏_{j<m}(1 − κ_j²) = det T_m / det T_{m−1},

and Verblunsky's formula (Simon (3.12)) says the same thing in OPUC language: c_{n+1} lies in the disk of radius ∏(1 − |α_j|²)
about the Levinson predictor iff |α_n| < 1 — W2's Carathéodory–Fejér interval (S_K). COMPUTED (`k1_toeplitz.txt`, section A, p = 2):
the identity holds to all printed digits at h = 0.02 (0.1120), 0.01 (0.1492), 0.005 (0.0579); at the second touched entry the
pasts already differ (0.391 vs predicted 0.216 at h = 0.02). Summed over the touched entries the kick is Λ(m)m^{−1/2}(1 + O(h))/ε_{m−1}
(0.328, 0.218, 0.156 against 0.4901/ε = 0.327, 0.218, 0.156 ✓). PROVED: ε_{m−1} ≤ c₀ = log(1/h) + O(1) (E5); COMPUTED at three h:
ε_{m−1} = 1.50, 2.25, 3.13 at the p = 2 entry, growing like log(1/h) (a heuristic beyond these three points). So **the normalised
Verblunsky kick shrinks like 1/log(1/h) (COMPUTED, with the heuristic): there is no h-independent continuum kick**, in agreement with
K1–K2 (the continuum sees a kink, not a Dirac). For a genuine accelerant with an atom (unit diagonal) the same computation gives an O(1)
reflection coefficient, i.e. a Dirac in A(r) of weight Λ(m)m^{−1/2} and a hyperbolic-rotation ("boost") transfer matrix across
r = log m by Denisov (65)–(66); the Weil kernel is not in that class, and the boost picture of PLAN §1 does not survive h → 0.

**K4 (the canonical-system reading; FORMAL, with the explicit case cited).** In Suzuki's construction for E^{ω,ν} (1606 Thm 2.1,
(2.7), (2.10)) the arithmetic enters the Hamiltonian only through det(1 ± K[t]) with K(x) = Σ_{n≤e^x}q(n)n^{−1/2}G(x − log n), a
kernel that is continuous with derivative jumps at x = log n ((K4)), read on [0, 2t). The Fredholm determinants are C¹ in t with
derivative a boundary value of the resolvent (Denisov Lemma 2.1: ∂_rΓ_r(s, t) = −Γ_r(s, r)Γ_r(r, t); Burnol (135c): d/da log det(1 + H_a)
= φ_a^+(a)), so γ(t) and H(t) are continuous across t = (log n)/2 and the atom appears in H' — consistent with K1–K2. This is
CITED-READ for ω > 1/(νd_L) only (1606 (2.8)); for the Weil form itself (ω = 0) Suzuki states the construction fails (kernel "far
from continuous"), and Thm 2.4's equivalence needs ω_n ↓ 0 with ν_n → ∞ — the inverse problem at ω = 0 is open in his framework.

## 5. (c) The archimedean (plus pole) evolution between kicks

**A1 (what drives it; PROVED/CITED-READ).** Between kicks the kernel is W_arch+pole = Cδ₀ + FP[−K/2] + 2cosh(u/2). On the spectral
side: the signed density (1/2π)[Re ψ(1/4 + it/2) − log π]dt plus the two positive-on-even, negative-on-odd evaluations at t = ±i/2
(§1). COMPUTED (`k1_small_checks.txt`): the density is −5.372/2π at t = 0 and vanishes at |t| = t₀ = 6.2898; positive beyond (0.81
at t = 14.13). So the archimedean measure is a signed measure, negative on |t| < 6.29 — the "free" prime-free evolution is NOT
that of a positive measure, and K's form alone is indefinite from L = 0.107 (even) / 0.377 (odd) (W3 §0, COMPUTED there); the pole
evaluations rescue it to L_A = 0.3716 (odd sector binding; even to 0.4101), CERTIFIED negative at 0.377 (W3, bb re-ran). My
step-class flow reproduces the prime-free crossing at 2L = 0.740 at h = 0.02, 0.01, 0.005 (COMPUTED, eigh self-check OK), 0.003
below W3's 0.743 as a Ritz class must.

**A2 (no closed form; CITED-READ).** No explicit Hamiltonian or Krein coefficient for this kernel is in the literature read. The
explicit canonical systems nearby are Burnol's Dirac system for the Hankel/Fourier scattering (Thm 13: coefficient μ(a) =
(d/du) log[det(1 + H_a)/det(1 − H_a)], the same determinant structure as Suzuki's γ(t)) and Lagarias's Morse toy model (0712.3238
§1.3); their spectral measures are |Γ|^{−2}-type, not Re ψ. The archimedean inverse problem for the Weil form is, as far as read,
open, and Suzuki's framework reaches it only through ω > 0 (K4).

**A3 (behaviour near ℓ = 0; CITED-READ + COMPUTED).** λ_L = log(1/L) + μ₁ − log 2π + ψ(2) − 1 + O(L) (Suzuki 2606 Thm 1.4; the
minimiser is even and simple for small L). Against W1 §10's CERTIFIED upper bounds (`k1_small_checks.txt`): λ(L) − log(1/L) =
−2.013, −1.929, −1.846, −1.762, −1.679, −1.515 at L = 0.05, …, 0.2 — linear in L with slope ≈ 3.4; the extrapolated constant
−2.181 gives μ₁ ≈ 0.234 > 0, consistent with Suzuki's "μ₁ > 0". The log(1/L) is the diagonal divergence of E5 seen from the
form: the window's bottom eigenvalue is dominated by the log|t| growth of the archimedean density at frequencies ~ 1/L. In the
step discretisation c₀(h) = log(1/h) − 1.40: the same constant structure. So the start of the flow is universal and
Gamma-type-dependent only (the slope of c₀ is Σ_j 2λ_j·(1/2)… = 1 for Γ_R, 2 for Γ_C, where K ∼ 2/u: COMPUTED indirectly, the
Γ_C objects' step classes converge much more slowly, §9).

**A4 (what the evolution does to a state; PROVED consequence).** Because arch + pole alone is indefinite past L_A = 0.3716 while
the first atom enters at L = 0.3466, **no region R containing ζ's state at ℓ₀ ≤ log 2 is preserved by the archimedean evolution
for more than Δ(2L) = 0.05 beyond log 2** — positivity itself is not. KT-KF1 item 5 ("preservation of R between kicks by one
argument") can therefore hold only for a region defined relative to the kicks already received, i.e. for the post-kick state; and
the margin between kicks contracts violently (W1 §5: 1.33e−3 at log 2/2 → 5.6e−8 at log 3/2, a factor 2·10⁴ over Δ(2L) = 0.405,
with W3's law ln λ ≈ −9.1 L e^{2L}). The flow picture puts it this way: between kicks the archimedean evolution pushes the state
toward the boundary at a rate that grows like e^{2L}; each kick (K2) resets the slope by an amount proportional to the mass and
to |g(L)|²; for ζ the resets suffice forever (RH) and for the fakes they do not, by W1's certified amounts.

## 6. (d) When positivity fails: negative squares and off-line zeros

**N1 (PROVED from W1's zero-side identity, crossings.md §4.2b).** For an object F with a functional equation, W1 verified
Q_L^F(g) = Σ_ρ Φ_f(ρ) = 2Σ_{on-line}|ĝ(γ)|² + Σ_{off-line pairs} 2Re[ĝ(γ − iδ) conj ĝ(γ + iδ)] (real g; ρ = 1/2 + δ + iγ, both
ρ and 1 − ρ̄ counted). Each off-line pair {ρ, 1 − ρ̄} with γ > 0 contributes the Hermitian form 2Re(a b̄) = (|a + b|² − |a − b|²)/2 in
the two linear functionals a = ĝ(γ − iδ), b = ĝ(γ + iδ): signature (1, 1). Hence the number of negative squares of W_F on real test
functions supported in [−L, L] satisfies κ_L(F) ≤ N_off(F) := #{off-line pairs}, with κ_L nondecreasing in L (nested spaces), and
on complex test functions κ_L ≤ 2N_off (the pair's mirror at −γ gives an independent form). Bombieri Thm 8 (CITED-READ) is the
equality for the finite matrices H(Γ; t): the number of negative eigenvalues equals the number of distinct complex conjugate pairs
in Γ — two per off-line quadruple — and his §10–11 pass to the limit when N_off < ∞ ("one-half of the number of zeros failing RH,
provided the truncation is big enough", abstract). So **κ_L(F) ≤ N_off(F), nondecreasing in L, with equality for L large when
N_off < ∞** (Bombieri); "the pairs the window resolves" means exactly that equality, reached pair by pair as L grows — a step
function with first jump at L*_F.

**N1′ (bb's KF-B1 question: is the Weil-form index the same statement as the function-field one? Yes; PROVED modulo N2's
Krein–Langer input).** In the e9 memo (866a6eba, CITED-READ) the object is the Schur kernel (1 − B_d(w)conj B_d(v))/(w + conj v − 2σ)
of B_d = ξ(w − d)/ξ(w); its negative squares on Re w > σ equal the number of poles of B_d there = the number of zeros of ξ right of σ
(30/30 cases COMPUTED there; the Krein–Langer pole count is the FROM-MEMORY theorem of N2). For the Weil form the Krein–Langer
function is Q_ξ(z) = i(ξ'/ξ)(1/2 − iz) (Suzuki 2206 (1.7); Lagarias's criterion: Q_ξ ∈ N ⇔ RH), whose poles in C_+ are exactly the
zeros of ξ(1/2 − iz) with Im z > 0, i.e. the off-line zeros (one pole per quadruple member in C_+). N1 says the Weil form's negative
squares on real tests count the off-line pairs the window resolves, and on the whole line (Bombieri Thm 8 + §10) all of them. So the
two indices are the same kind of statement — "negative squares = zeros off the line/right of the line, counted by the window" — and
the e9 verdict ("passes the filter only by being the conclusion") transfers verbatim: the index is a relabelling of the zero count,
on the window of the zeros the window resolves. The one difference is scale: the function-field index is 0 or ∞ (periodicity), the
Weil index is a finite nondecreasing step function of L.

**N2 (Krein–Langer; CITED-ABS/FROM MEMORY + the e9 memo CITED-READ).** Krein–Langer's indefinite theory assigns to a Hermitian
function on (−2a, 2a) with κ negative squares a continuation with κ negative squares and a generalized Nevanlinna function of class
N_κ whose number of poles in C_+ is κ (FROM MEMORY; the e9 memo verified the pole count = zero count for the gate-5 Schur kernel,
30/30 cases, CITED-READ; Langer–Langer–Sasvári's f = 1 − |t| example, CITED-ABS, is the model: positive definite for a ≤ 1, one
negative square for a > 1). For the fakes this is N1 read on the zero side: the N_κ function is −(ξ_F'/ξ_F)-type and its poles in
C_+ are the off-line zeros. For ζ the statement "κ_L(ζ) = 0 for all L" is RH (Yoshida; Suzuki 2206 Thm 1.3/1.4; Bombieri Thm 10:
a finite nonzero κ_∞ forces a linear relation among x^{−ρ}). **The count does not detect anything the form does not already say;
it is the conclusion in Krein–Langer's words** (the e9 memo's item 3, now for the Weil form itself).

**N3 (heights; CITED-READ W1 §9(3)–(4), heuristic).** Which pair the window resolves at which L has no formula. gate0's heuristic
2L_c ≈ log(qγ/2π) (the window's frequency resolution 2π/2L matching the mean zero spacing at height γ) is 12–17 % above DH's
actual L*_DH ∈ (1.71, 1.75] (visibility-driven, one quadruple carries the whole negativity); for EP5/EPQ2 the crossing is far
below L_c (1.494 vs 1.96; 0.414 vs 1.59): growth-driven through e^{δu}, decided by the small-n weights. W1's rule N ≳ γL is about the
CLASS resolving the zero's frequency; the full-form statement is N1: κ_L jumps when the full window form first has a negative
direction, and the two regimes of W1 §9(4) say that this is sometimes a frequency statement (DH) and sometimes a coefficient-size
statement (EP5, EPQ2, TW, Gdiv, H). For ζ the Krein–Langer index is not a tool: a finite index for ζ would be new zero-density
information (e9 memo item 3, "Zeta"), and index 0 is RH.

## 7. (e) Invariant regions on offer, with verdicts

Scoring language: *relabelling* = equivalent, given the past, to positivity at the next window (KT-KF1 item 3 excludes it);
*automatic* = holds for every state the theory admits (carries nothing); *false for ζ* = refuted by W1 §10's certified margins or
by the structure of ζ's measure (item 6); *RH-strength* = equivalent to RH or to a bound of that strength (item 2); *banking* =
holds only by per-window certificate (item 6 of KT-WW1 v2).

| # | region / quantity | source | verdict | why |
|---|---|---|---|---|
| 1 | |α_n| < 1 at the next step; ε_n > 0; H(t) ≥ 0; E(t,·) ∈ HB; λ_L ≥ 0 | Simon Thm 2.1; de Branges; Suzuki Thm 1.1 | **relabelling** | T_{n+1} > 0 ⇔ T_n > 0 and |α_n| < 1 ((2.19)); the Hamiltonian/HB conditions are the definition of the chain's existence (E4) |
| 2 | zeros of the Szegő polynomial Φ_n in the open disk | Simon §4, (2.30) | **relabelling** | Schur–Cohn: Φ_n stable ⇔ |α_{n−1}| < 1 and Φ_{n−1} stable (inverse recursion (2.30)); given the past this is #1 |
| 2′ | continuous analogue: P_*(r, λ) zero-free in C_+ / X(r, λ) J-contractive | Denisov Lemma 3.6, Thm 4.1 | **automatic** | holds for EVERY Krein system, any A ∈ L¹_loc; every continuous A is admissible (Thm 4.2): the continuum state space has no boundary; failure of positivity is a blow-up of A at r = 2L*, not a crossing (COMPUTED: κ_pf → −2.44 at the crossing, h = 0.02; the fakes' κ jumps 0.6–0.8 → 1.6–3.8 at theirs) |
| 3 | fixed margin |α_n| ≤ 1 − η; zeros of Φ_n in |z| ≤ 1 − η; Schur iterates |f_n| ≤ 1 − η | OPUC/Schur algorithm (Simon §3, Denisov §9) | **fails item 0 at fixed h; relabelling in the limit (item 3(iv))** | "state ∈ R" does not imply positivity at any later window (item 0): the condition fails only at the step where positivity fails. In the spline flow (§2f, class within ×2–4 of certified for L ≤ 0.75) ζ's 1 − |κ| stays 0.55–0.81 at every window while λ_min collapses, and the fakes' κ jumps 0.6 → 1.6–3.8 (O(1e−2) negativity, resolved) — so a fixed η is never approached before the crossing. [The orthonormal-step values "ζ's κ ≤ 0.1 to 2L = 1.6" of v1 were a relaxation 7–12 orders from ζ's margin and are withdrawn as evidence; bb's K1-B1.] Preserving it across a kick needs ε_{m−1} bounded below, i.e. #4 |
| 4 | ε_n = c₀∏(1 − |α_k|²) ≥ c; log det T_n; the Szegő/Krein "entropy" | Simon (8.1), Thm 8.1; Denisov Thm 8.2 | **item 3(ii) at the kick (CF interval); item 6(c) as a uniform bound** | ε_n is the Schur complement in ONE direction, ε_n ≥ λ_min(T_n) (PROVED, F1), so a lower bound on ε gives none on λ_min (COMPUTED in the spline flow, §2f: ε_{n−1} = 1.9e−4 at L = 0.70 against the class λ_min 3.0e−14 and X3's U_L 4.2e−13; the v1 step-class value ε = 2.57 is withdrawn, K1-B1); a uniform ε ≥ c > 0 is false for ζ: at fixed h, ∏(1 − |α|²) → 0 (Szegő Thm 8.1: the wrapped zero measure is singular under RH), i.e. Σ|α_k|² = ∞, which KT-KF1 v2 item 6(c) requires R to allow. Preserving ε_m > 0 across the kick ⇔ c_m in the CF disk about the Levinson predictor (K3) ⇔ POS at the next window (W2 T14) |
| 5 | Carathéodory/Schur class of an extension (Re F > 0; |f| ≤ 1); "a positive extension exists" | Krein 1940; Simon (2.2)–(2.5) | **relabelling** (existence) / **RH-strength** (the ζ measure) | existence of a positive-definite extension of W|_{(−2L,2L)} ⇔ POS(L) (Krein); the specific extension Σδ_γ is RH |
| 6 | Krein–Langer κ = 0; finite κ | §6 | **the conclusion** | N1–N2 |
| 7 | HB with margin: zeros of E(t,·) in Im z ≤ −η(t) | de Branges (FROM MEMORY on the limit) | **false for ζ at fixed η; banking/relabelling for η(t)** | for a pure point spectral measure the zeros of E(t,·) approach the atoms (Im → 0) as t grows (FROM MEMORY); a decaying η(t) defined without the zeros and propagated across kicks is again the CF/tolerance statement |
| 8 | monotone quantities: det T_n ↓, ε_n ↓, λ_L ↓ in L | PROVED (nesting; W2 Lemma 1) | **automatic / the WW-1 problem** | any region {λ_L ≥ m(L)} is KT-WW1's m(L): must be ≤ W1 §10, → 0, zero-free, preserved by kicks: that is exactly what WW-1 failed to find (gate0 NO); the flow adds no new quantity |
| 9 | the shifted chain (λ < λ_L), W(a, θ; z) real zeros | Suzuki 2606 Thm 1.5 | **content-free** (W2 S_C(L)) | exists for every a; the least admissible shift IS λ_L |
| 10 | the flat direction: Ψ(t) ≥ 0 on [0, 2L], i.e. W(Δ_t) ≥ 0 | Suzuki Thm 1.7, §3.4; Thm 4.1 | **fails item 0 as an R (one direction); globally RH-strength** — the only fully explicit flow | POS(L) ⇒ Ψ ≥ 0 on [0, 2L] but not conversely at any fixed L (Ψ ≥ 0 tests the one indicator direction); the global statement Ψ ≥ 0 on ℝ is RH (Thm 1.7); see below |
| 11 | Hecke stability of a positive subspace | e9 memo (b); W2 route (a) | **automatic** | kernels at zeros are eigenvectors of every Hecke multiplier; W2: compressed shifts do not compose |
| 12 | CF-interval / Weyl-disc / Schur-function membership in ANY coordinates; "κ = 0" in any coordinates; membership at any finite set of future windows (k-step look-ahead) | KT-KF1 v2 item 3(i)–(ii), bb's Q2 points 1–2 | **the conclusion** | by F3 the CF interval at step n is POS(L_n) given the past (W2 T14); k-step membership is POS at k windows; the Krein–Langer count on any window is N1; none is admissible as R |
| 13 | "positivity with margin m(ℓ)" in flow coordinates (a radius or 1 − |κ| margin) | bb's Q2 point 5 | **WW-1's inductive step, KT-WW1 v2 applies** | by F2 a radius margin is a λ_min margin divided by the filter's size; propagating it across a kick is W2 §3's precision statement; a margin read off ζ's computed flow is banking (item 1) |
| 14 | the gate-5 Krein family Φ_κ (unimodular, delay observing ξ'/ξ on the line 1 − 2κ) and its swap form | gate5 §1.3 (CITED-READ) | **no positivity; delay sign weaker than zero-freeness** | the swap form has split signature (n(n+1)/2, n(n−1)/2) and never sees the zeros (e9 item 1); the delay is positive for ζ at κ < 1/4 (Lagarias's criterion) and fails for DH at 85.70 but its sign is only "if", not "iff" (e9 item 2 and addendum (a): DH's delay is positive on lines 0.21–0.26 right of its zero) |

**Row → KT-KF1 v2 item (bb's mapping, REVIEW_K1 §"The lead's questions" 2, adopted; rows 12–14 added by K1).** On paper every row
fails a named item:

| rows | item failed | how |
|---|---|---|
| #1, #2, #5 (existence), #6, #12 | item 3(i)/(ii) | relabelling, or the conclusion (CF/Weyl/Schur membership, κ = 0, k-step look-ahead) |
| #4 | item 3(ii) at the kick (CF interval); item 6(c) as a uniform bound | ε ≥ c > 0 is false for ζ |
| #7 | item 6 (fixed η); item 3(ii) for η(t) | zeros of E(t,·) approach the axis for a pure point measure |
| #8, #13 | item 3(iv) | WW-1's inductive step in flow coordinates; KT-WW1 v2 applies |
| #2′, #9, #11, #14 | item 0 | automatic or content-free: state ∈ R does not imply positivity |
| #3 | item 0 at fixed h; item 3(iv) in the limit | |
| #10 | item 0 | one direction; globally RH |

Hence stop clause (b) ("relabelling or banking") holds by its letter for the item-3 rows (#1, #2, #4, #5, #6, #7, #8, #12, #13) and
clause (c)'s content ("no candidate passes items 0–4 and 7 jointly on paper") for the item-0 rows (#2′, #3, #9, #10, #11, #14), if
this table is taken as the candidate list; clause (d) holds in substance by §2f; clause (a) does not fire (K3). The user has ruled
(option A) that KF-1 stops on K1 with this reading.

**The explicit case (#10; PROVED, one line).** Suzuki's Ψ(t) = W(Δ_t) with Δ_t = R_t ⋆ R̃_t the triangle (2206 (3.9)–(3.10)), i.e.
the Weil form of the indicator of [−t/2, t/2] (window half-width t/2, lag range t). Differentiating (1.1): (d/dt)[4(e^{t/2} +
e^{−t/2} − 2)] = 4 sinh(t/2) and (d/dt) Σ_{n≤e^t}Λ(n)n^{−1/2}(t − log n) = Σ_{n≤e^t}Λ(n)n^{−1/2} =: Ψ_{W2}(t), so

    Ψ_Suzuki(t) = ∫₀ᵗ E_{W2}(u) du + (t/2)(ψ(1/4) − log π) + ¼(C − e^{−t/2}Φ(e^{−2t}, 2, 1/4)),     E_{W2}(u) := 4 sinh(u/2) − Σ_{n≤e^u} Λ(n) n^{−1/2},

the integral of W2 Lemma 3's Chebyshev remainder plus explicit archimedean terms. In this direction the kick at log m is the kink
−Λ(m)m^{−1/2}(t − log m)_+, slope jump −Λ(m)m^{−1/2} in t; this is K2 for the fixed test function R_t (value 1/√2 on |x| < t/2,
half-width L = t/2): Δ(dQ/dL) = −4Λ(m)m^{−1/2} g(L)g(−L) = −2Λ(m)m^{−1/2}, and dL = dt/2 gives −Λ(m)m^{−1/2} per unit t ✓. The
archimedean evolution between kicks is explicit, Ψ > 0 on (0, t₀) for some t₀ > log 2 (Thm 4.1,
unconditional: KWin's prime-free window seen from the flat direction), and **RH ⇔ Ψ(t) ≥ 0 for all t (Thm 1.7)**. So the flow's one
explicit direction has invariant region {Ψ ≥ 0}, and proving that the kicks preserve it is proving Σ_{n≤x}Λ(n)n^{−1/2}(log x − log n)
≤ 4(√x + 1/√x − 2) + (archimedean terms of size log x) for all x: a one-sided, integrated prime number theorem with remainder
O(log x) at the √x scale — RH itself. The explicit flow is a relabelling of the Chebyshev remainder, exactly where gate0 item 4 and
W2 §7(5) locate the barrier.

## 8. Closing: does the derivation support or undercut the round's premise?

It undercuts it, in three ways, and I will be blunt as the brief asks.

1. **There is no localised kick in the continuum.** The state is continuous across 2L = log m (K1: Suzuki Thm 1.3, Bombieri Thm 5,
   W2 Lemma 4); the atom acts on the slope (K2), with the parity sign of the pole. PLAN §1's "an over-sized kick throws |α| past
   1 at once" is a feature of the Toeplitz step h: the touched entries change by Λ(m)m^{−1/2}hat/ε (K3), and the fakes' κ cross 1
   one to thirteen steps AFTER their atom's entry (TW: 2L = 0.715 vs log 2 = 0.693; Gdiv 1.105 vs 1.099; H 2.26 vs 2.197;
   `k1_toeplitz.txt` section B), never at it. bb's pattern "fakes cross just past (log n₀)/2" is explained — margin before entry
   divided by the slope kick 4Λ_F(n₀)n₀^{−1/2}|g(L)|²/‖g‖² — and the explanation is W2's tolerance law / Lemma 4 in flow
   coordinates: tol ≈ m(L)/(weight × overlap). Nothing new enters.
2. **The flow's natural state space has no boundary, and the margin sits in the filter, not in the coefficient.** Krein's continuous
   theory admits every locally integrable coefficient (Denisov Thm 4.2/5.3; Lemma 3.6 and Thm 4.1 make the "zeros in the half-plane"
   and "J-contraction" conditions automatic), so positivity failure is the coefficient leaving L¹_loc at r = 2L* — a blow-up, not a
   crossing of a boundary one could stay away from (this is analytic: E5, K1–K2, and the table). Where the margin sits is §2f's
   F1–F2 (PROVED): in the prediction-error filter, whose size is ε/λ_min, not in the radius or κ; COMPUTED on the h-scaled B-spline
   class (within a factor 2–4 of X3's certified values for L ≤ 0.75), ζ's 1 − |κ| stays 0.55–0.81 while λ_min collapses, and on X3's
   combs the chain blows up at the last step with no precursor. [v1's "κ ≤ 0.1 to 2L = 1.6, ε = 2.57" from the orthonormal-step
   class is a relaxation 7–12 orders from ζ's margin and is withdrawn as evidence: bb's K1-B1.] The quantity that does carry the
   margin, λ_L, is the thing itself (table #8), and the Weil kernel is not even an accelerant (E5), so the Krein system PLAN §1 wanted
   to flow does not exist for W; what exists is the screw-function chain, whose explicit direction is the Chebyshev remainder
   (table #10).
2′. **The precision bookkeeping is unchanged (§2f).** The flow's own quantities (predictor, CF radius, κ_m/h) are tame and vary
   slowly for ζ, but their relative conditioning with respect to the data is ‖Σ‖/λ_min(T) (F2, attained within a factor 2–4, F3), so
   every statement about them derived from the data costs the data at relative precision τ(L) = m(L)/(w·S_n(L)) — X3's certified
   6.3e−6 … 1.2e−28 — and X3's combs show the coefficient blowing up with no precursor for data that satisfy every O(1) property
   (F4). bb's growth-rate branch has a true premise and no conclusion; bb's conditioning branch holds with the 1/m(L) factor sitting in
   the sensitivity rather than the radius. Stop clauses (b) and (d) fire.
3. **Every natural invariant on offer is a relabelling, automatic, false for ζ, or RH-strength** (§7). The brief's question — a
   region defined without the zeros, preserved by the archimedean evolution and by every kick of ζ's kind, broken by the fakes at
   their axioms — meets A4 head on: the PRIME-FREE evolution preserves nothing for more than Δ(2L) = 0.05 past log 2 (it is itself
   indefinite from L_A = 0.3716), while ζ's positivity between kicks persists only because of the kicks already received, so any
   candidate region must already be a statement about how the kicks compensate the evolution,
   i.e. about Λ(m)m^{−1/2} against the Levinson predictor of the window data to precision ε_{m−1} ∝ the margin — W2's barrier
   (relative precision exp(−9.1 L e^{2L}), COMPUTED/CONJECTURED there) in new coordinates. PLAN §3's stop-rule clause (b) ("K1 shows
   every natural invariant region is a relabelling or banking") is met on paper by this reading; clause (a) is K0's to measure, but
   K1 predicts the outcome (§9).

What the flow does show, honestly (gate 0 question, second half): the kick map K2 with its parity sign; that arch + pole alone exits
at 2L = 0.743 and the p = 2 kick (positive on the odd sector) is what keeps ζ's flow alive past it (W1's dip, explained); that the
negative-square count is the number of resolved off-line pairs (N1, with Bombieri's Thm 8 as the exact finite statement); and that the
one explicit direction of the flow is Suzuki's Ψ = ∫E_{W2} + archimedean, whose positivity is RH. Yoshida's Prop. 1 (odd-sector
positivity alone implies RH; CITED-SECOND via Suzuki 2606 §1.1) and K2's sign say where the action is: the odd sector, which the pole
makes negative and only the atoms can rescue, atom by atom, by amounts the window data pin to the margin.

## 9. For K0 (if it runs at all after §2f), and what is not established

- **Predictions for K0 (now partly measured in §2f with bb's spline convention).** (i) No h-independent Verblunsky kick: with
  orthonormal steps the kick at log m is Λ(m)m^{−1/2}/ε_{m−1}(h) with ε ~ log(1/h) + O(1) (K3, E5); with h-scaled splines the Gram
  column itself is O(h) (c_m = W(hM₈)) and κ_m/h is O(10) and slowly varying (§2f chain profile), but no continuum coefficient
  function is claimed: the h → 0 normalisation of the spline flow is to be derived, not assumed (bb's KF-B2). (ii) The flow's
  "margin" ∏(1 − κ²) = ε_n/c₀ is NOT ζ's margin (F1–F2): in the spline flow ε_{n−1} falls ×24 over L = 0.54 → 0.80 while m(L) falls
  ×6·10⁹. **The orthonormal-step class of `k1_toeplitz.txt` is a relaxation, not a flow measurement (bb's K1-B1):** its λ_min is
  1.77e−4 at L = 0.5 against the CERTIFIED ≤ 9.33e−7 and 5.14e−5 at 0.8 against ≤ 1.66e−17, halving h lowers it only ×3.4, and the
  control Λ(2)(1 + 1e−4) crosses at 0.835 there against 0.500 in the full form; so its ζ values (κ ≤ 0.1, ε = 2.57) say nothing about
  flow coordinates and **it cannot run KT-KF1 v2 item 7's perturbed-ζ controls** (τ ≈ 1e−4 at L = 0.45 is below its resolution). Its
  use is the exact kick identity K3 and the fakes' O(1e−2) crossings only. (Γ_C objects pay twice the log-divergent diagonal there:
  EPQ2's step-class crossing reaches 0.4125 only at h = 0.005.) A K0 must use the h-scaled B-splines at fine h with mpmath (§2f) or
  W1's Legendre class. The spline class at h = 0.02 is within a factor 2.8 of X3's certified U_L at L = 0.54 (L²
  pencil 2.98e−7 vs 1.06e−7) and saturates at 2L ≥ 1.5 (λ_min stalls at 3.6e−15 → 2.7e−15 while U_L falls 3.7e−15 → 1.7e−17): beyond
  2L ≈ 1.5 one needs h ≤ 0.01 AND mpmath, as bb's KF-B6 says (the h = 0.01 refinement at dps 60 is in `k1_precision_refine.txt`).
  (iii) The fakes in the step class (h = 0.005, eigh-confirmed): TW 0.3575, EPQ2 0.4125, Gdiv 0.5525, H 1.130, EP5 1.500 against W1's
  certified 0.358008, 0.413867, 0.553125, 1.129493, 1.493945 — consistent within class effects (COMPUTED only; nothing here is a new
  certificate). (iv) If K0 runs to document clause (b)/(d): the decisive numbers are F2's ratio ãᵀΣã/vᵀΣv against ε/λ_min at each
  window, and the "no precursor" fact F3 (iv) on X3's combs — both Arb-certifiable from the exact Toeplitz column (the spline
  autocorrelation moments against K are the same integrals W1's `wcert2` encloses).
- **Not established, §2f.** The spline-class numbers are COMPUTED (mpmath, not Arb-enclosed); the comparison with X3's Table 2 is
  class against class (two Ritz upper bounds); X3's ledger is same-session and unreviewed (bb reviewing); F4's knock-out treats R as
  a region in the flow state built from the current window's data (KT-KF1 v2 item 3(iv)'s S) and uses X3's certified combs as the
  controls — the structural step "R can eject C only at its own kick step" is item 5 + item 7 read literally, not a theorem about
  arbitrary R; the h → 0 normalisation of the spline flow (κ_m/h) is not derived here.
- **Not established.** The de Branges reading E4 relies on Krein's extension theorem for mollified data (CITED-ABS) and on the
  de Branges axioms for the chain (framework CITED-READ, verification not written out); K2 assumes a simple bottom eigenvalue with a
  minimiser continuous to the edges at the entry (true for small L by Suzuki Thm 1.4; assumed in general); K4 is formal beyond
  Suzuki's ω-range; N2's Krein–Langer statements are FROM MEMORY except where the e9 memo computed them; table #7's limit statement
  is FROM MEMORY. The Krein–Langer 1985 paper (screw functions, indefinite continuous OPs), the IEOT 2014 paper and Lagarias 2006 were
  not read (paywalled / 403). No Lean, no git, nothing written outside `kf1/K1/`.
- **A found slip, for the record.** Suzuki 2606.09096 §2.2 says the prime sum in (2.2) vanishes for |t| < (1/2) log 2; by (1.3) it
  vanishes for |t| < log 2 (first atom at log 2). Harmless there; noted because the two conventions (L versus 2L) are exactly what
  this memo fixes.

## 10. Reproduce

```sh
cd kf1/K1/out
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
python3 k1_toeplitz.py 0.02,0.01,0.005 1.6 > k1_toeplitz.txt      # 2 s; imports ww1/W1/out/wobjects.py read-only
python3 k1_precision.py 50 0.02 > k1_precision_v2.txt             # ~3 min; imports hodge1/B/src/weil_form.py read-only
python3 k1_precision.py 60 0.01 refine > k1_precision_refine.txt  # ~15 min; L = 0.70, 0.75, 0.80 at h = 0.01
```
`k1_small_checks.txt` was produced by the inline snippet recorded in this session (digamma zero; Suzuki Thm 1.4 against W1 §10;
c₀(h) − log(1/h)). Literature texts: session scratch directory `lit/*.txt` (pdftotext of the arXiv PDFs named in §2).
