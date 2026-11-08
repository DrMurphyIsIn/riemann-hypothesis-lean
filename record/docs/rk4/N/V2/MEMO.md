# RK-4 Phase II track V2: Turán power sums in place of a fixed P, in the window frame

Agent N (track V2), 2026-11-07. Same-session AI work. Unreviewed: bb to check. NOT an operator read-back. **conjecture1_proved =
False. Nothing here is progress on RH, and nothing here excludes any zero.**

Binding:
- rk4/RULES.md; rk4/PLAN.md (KT-RK4 IN FORCE); rk4/PLAN_II.md v1.1 e1bdfd13 (0b, 5c, 6b, 6c IN FORCE); REVIEW_RK4_PLAN_II 1b8223cb;
- **V2/PREREG.md eedff720** (11:00:59) and **V2/PREREG_AMEND.md 1c3edf5e** (11:05:15). Both md5s were sent to the lead before any
  deciding run.
Sources read at source: N/V2_SOURCES.md 2b5d20b3 (items 1–11), plus Andersson thesis Prop. 2 and its Lemma (:1420–1500, pp. 43–44).

Labels: PROVED (argued here, unaudited) · CITED-READ · CITED-RECORD · CERTIFIED (python-flint 0.9.0 Arb) · COMPUTED · FROM MEMORY
(never load-bearing). Frame (KT 0a): (A) throughout. One-sided compact kernels on [0, X] (X = 2L); no σ > 1 kernel of infinite
support is used. Notation: η = 1 − β; B(η) = A(1 − η); s₀ = 1 + κ + iγ₀; z_ρ = 1/(s₀ − ρ); A := κ + η₀ = 1/|z_{ρ₀}|.


**Revision 1 (2026-11-07; pre-edit copy MEMO_83610f1b.md).** It applies the lead's admissibility point (KT 0b), bb's D-1..D-3
(REVIEW_RK4_V2_PREREG b36d852d) and the new RULES quadrature test.
- **Numbers that moved:** n_adm (rev 0's 0.84 A log T becomes 0.29–0.56 A log T, computed); V2-A's constant (L ≥ (1 − o(1)) log T
  becomes L ≥ 0.15–0.28 log T at the ladder); the barrier's scope (two-sided only at X ≲ 1.5–2.8 log T).
- No certified D1/D3/C-T/C-ζ number changed.
- **bb REVIEW_RK4_V2 8f633744 (Gate NO; early stop (a) PASS after B-1/B-2, wording only), folded in (rev 1b; pre-edit copy
  MEMO_a4e583a1.md).**
  - B-1, scope. Andersson cancels only for ν/n ∈ (0, 2π), i.e. X ≲ 5.3 log T. D1's κ₁-optimal designs sit at ν/n ≈ 26–31, outside
    that range. So "the cost is attained" holds ONLY for the (0, 2πn) subclass, and the rest is OPEN (§7 item 2).
  - B-2. The configuration CAPS the guaranteed zero-side signal at ≈ e^{−Cn}|z₀|^ν. It does not stop a detector from firing at Turán's
    threshold. "Defeats" and "cancels every detector" are replaced by "caps".
  - C-ζ at 10⁶ is scored as NOT COMPLETED.
- **STOP (lead's rule): the progression does NOT fit the detectors D1 certifies** (§R1.2). Nothing is claimed beyond the scoped
  statement.

### R1.1 Quadrature regression (RULES 2026-11-07; V2/test_quadrature.py a37011dc; out/test_quadrature.out a9c23aff)

- **Result:** ALL PASS, 28 checks.
- **V2 closed forms:**
  - Q1, Laplace ∫_0^∞x^ν e^{wx}/ν! = (−w)^{−ν−1}, at (ν, w) = (0, −0.3+0.2i), (2, −0.05+i), (5, −1+3i): diff ≤ 2.7e−24.
  - Q2, the truncation tail a^{−ν−1}e^{−aY}Σ_{j≤ν}(aY)^j/j!, at (ν, a, Y) = (0, ½, 1), (3, 0.2, 40), (10, 1, 30): diff ≤ 2.7e−35.
  - Q3, the Chernoff tail bound against the exact Γ tail, at (k, y) = (1, 2), (5, 12), (50, 80): bound ≥ exact at all three.
  - Q4, the D3 mapping z_k = A^{−1}(1 + ik/n)^{−1}: diff ≤ 4.3e−74. The first run (out/test_quadrature_run1.out 5ce3bfa7) FAILED at
    γ₀ = 10²⁰ at prec 128. That was cancellation in s₀ − ρ inside the TEST (≈ 66 bits lost), not in the formula: D3 never forms s₀ − ρ;
    it sums (1 + ik/n)^{−ν} directly. It passes at prec 320.
  - Q5, the zero power-sum identity (C-ζ) against 400 zero pairs, at s₀ = 1.5+20i (j = 2, 4) and 2+30i (j = 3): diff ≤ 1.0e−7, within
    the omitted-zero tolerance.
  - Q7, the log-domain Turán factor (D1/D2) against direct, at (n, m) = (1, 0), (8, 16), (934, 28020): diff ≤ 1.8e−34.
  - Q6, D2's coefficient-sum asymptotic (COMPUTED, not a gate): direct/asymptotic = 0.64, 0.86, 0.87 at (ν, κ) = (0, ½), (1, ½),
    (2, 1). The asymptotic over-estimates, so D2's counts are conservative, and its "trivial" verdict (exponent ≥ 94) does not move.
- **Phase I closed forms** (N/MEMO.md certified numbers; tested here, and the Phase I memo is unchanged):
  - P1, C_φ(u) for φ = 2 sinh(ηv) at (η, L, u) = (½, 0.3, 0.1), (0.3, 2, 1.5), (½, 5.2, 7): diff ≤ 1.3e−35.
  - P2, ‖φ‖² at three (η, L), the small L = 0.3 included: diff ≤ 6.9e−35.
  - P3, V1's F(w) = ¼[2SE − s(S² + E²)] against direct φ̂(w − iη)·conj φ̂(w + iη), at (0.3, 2, s = 1, w = 0.7),
    (0.3, 2, −1, 3.1) and (0.1, 0.25, 1, 0.05): diff ≤ 6.9e−37.

### R1.2 Admissibility of D3's progression (KT 0b; v2_admiss.py 6b38f742, out/admiss.json 9359dc01; v2_rest.py 13e5537d, out/rest.json 392ec5b5)

**The checks**, for each T ∈ {10²⁰, 10¹⁰⁰, 10¹⁰⁰⁰}, c ∈ {½, 1, 2} (η₀ = c/log log T < ½) and λ ∈ {½, 1, 2}:
- **(a) Local count, with quartet symmetry.** The cluster (2n + 1 at real part β₀), its FE partners (real part η₀) and ζ's on-line
  zeros (HSW upper count) together lie under r(2 log 2T − 1) + 4 for every r ∈ (0, 1] (2000-point grid). Source: Bellotti 2405.12545
  Lemma 2.1.
- **(b) HSW.** 2n + 1 ≤ (2A/2π)log(2T/2π) + 2E(2T): the cluster replaces the on-line zeros of its span.
- n_adm = min(a, b).
- **(c) Explicit density.** 2n_adm + 1 lies below KLN's N(σ₀, 2T) bound at the table σ₀ ≤ β₀.
- **(d) Zero-free regions.** η₀ exceeds all of MTY, Ford–HPY, Littlewood and VK (Bellotti 2311.05136 (2.1)–(2.4), CITED-READ).

| log₁₀T | c | λ | η₀ | n_adm (local / HSW) | n_adm/(A log T) | density σ₀ (log bound) | max zero-free width | X covered/log T | companions D1's designs need (κ₁-opt / L-opt) |
|---|---|---|---|---|---|---|---|---|---|
| 20 | ½ | ½ | 0.131 | 3 (3/16) | 0.33 | 0.85 (34) | 3.9e−3 | 1.66 | 143 / 114 |
| 20 | 1 | 2 | 0.261 | 12 (12/20) | 0.33 | 0.70 (53) | 3.9e−3 | 1.66 | 261 / 221 |
| 100 | ½ | 1 | 0.092 | 21 (21/40) | 0.50 | 0.90 (81) | 1.1e−3 | 2.48 | 441 / 771 |
| 100 | 1 | 1 | 0.184 | 38 (38/47) | 0.45 | 0.80 (144) | 1.1e−3 | 2.24 | 850 / 1113 |
| 100 | 2 | 2 | 0.368 | 74 (106/74) | 0.29 | 0.60 (268) | 1.1e−3 | 1.46 | 1668 / 2654 |
| 1000 | ½ | 1 | 0.065 | 165 (165/297) | 0.55 | 0.90 (641) | 1.6e−4 | 2.77 | 2908 / 4468 |
| 1000 | 1 | 1 | 0.129 | 302 (302/344) | 0.51 | 0.85 (949) | 1.6e−4 | 2.54 | 5791 / 5360 |
| 1000 | 2 | 2 | 0.258 | 533 (822/533) | 0.30 | 0.70 (1872) | 1.6e−4 | 1.49 | 11557 / 10322 |

(All 24 rows are in out/admiss.json. In every row (a)–(d) PASS for n = n_adm.)

- **D-2 (bb).** β₀ = 1 − c/log log T lies outside every zero-free region on record at every ladder point. η₀ ≥ 0.065, against
  widths ≤ 3.9e−3.
- **D3's own window: ADMISSIBLE.** With n = n_adm, D3 covers ν ∈ [μn_adm, (μ + 2)n_adm] (μ ≤ 3), i.e. detectors with
  X ≈ ν/A ≲ 1.5–2.8 log T. So the barrier is two-sided at window scale X ≲ 1.5–2.8 log T (bb D-1's wording, with numbers).
- **Caveats on the constants.** C_emp is certified at n ∈ {10, …, 160}. For n_adm > 160 (T = 10¹⁰⁰⁰) the decay is Andersson's
  theorem (CITED-READ) plus the certified trend; it is not certified at n_adm itself. For n_adm < 10 (T = 10²⁰) no certified C
  exists.
- **D-3 (bb): the whole zero side** (out/rest.json). On-line zeros in unit-height shells (HSW counts) plus the FE partners, against
  e^{−C(μ)n}A^{−ν} at the smallest ν of each range:
  - covered (log margin < 0) for μ = 3 at every ladder point (−4.0 … −839);
  - covered for all μ at T = 10¹⁰⁰⁰ with c ≤ 1;
  - NOT covered for μ ≤ 2 at T = 10²⁰, for μ ≤ 2 at (10¹⁰⁰, c = 2), and for μ ≤ 1 at (10¹⁰⁰⁰, c = 2, λ = 2).
  - So the "whole zero side" statement holds on the μ = 3 range (ν ∈ [3n, 5n]) everywhere, and on wider ranges only at large T.
- **THE NON-FIT, and the STOP.** D1's certified designs (L = 63–484 log T) use exponents up to ν_max = m + n_Turán. Covering them
  with this progression (ν ≤ 5n) needs 114–11557 companions, against n_adm = 3–533. **It does not fit at any ladder point.**
  - For the Turán detectors that D1 actually certifies (X ≥ 126 log T), the cost T^{−κ₁(1−σ)} is therefore NOT shown two-sided.
    Andersson's progression cannot be admissible there.
  - Per the lead's rule this is the interesting case. I STOP here: no claim that the cost is attained, or not attained, beyond
    X ≲ 1.5–2.8 log T.
  - What is open: whether long-window (R2) detectors (X between ~3 and ≥ 126 log T) are companion-robust at a cost below Turán's
    guarantee. Even if they were, D2 shows their integer-MVT density chain is trivial (lengths e^X ≥ T^{126}), so no density or
    exclusion follows without a growth input.

---

## 0. One screen

1. **Verdict: no gain. Early stop (a), a proved barrier.** Turán power sums are companion-robust only at the classical scale L ≍ log T,
   and there they cost T^{κ₁(1−σ)} with κ₁ ≈ 18–22 (CERTIFIED designs). An admissible companion configuration (Andersson's vertical
   progression) CAPS the guaranteed signal at e^{−Cn}|z₀|^ν = T^{−c(1−σ)}|z₀|^ν for every detector in the (0, 2πn) subclass, X ≲ 1.5–2.8 log T
   (rev 1, §R1.2; it does NOT fit D1's long-window designs, so beyond that scale the cost is not shown two-sided). The naive window-Turán density chain
   is trivial. Nothing is excluded and no density is improved, so no STOP.
2. **Q1, reading (R1), prime-phase power sums over the heights νT: PROVED no-go (§2).** Turán gives a LOWER bound on |prime term| at
   some νT, which is the certification-adverse direction. Its guaranteed size e^{−O(#prime powers)} sits far below the archimedean
   log T. (R1) is dominated by single-height laws. **P1 HIT.**
3. **Q2, reading (R2), zero-side Turán detectors, the deciding test (§3).**
   - **Theorem V2-A (necessity; PROVED).** At displacement η₀, any (R2) detector whose Turán range must cover the admissible companion
     count n_adm needs X ≥ n_adm/A, i.e. **L ≥ c_adm log T** with c_adm = n_adm/(2A log T) = 0.15–0.28 at the ladder (rev 1; rev 0 said
     (1 − o(1)) log T, which used the count upper bound in place of the admissible count), for every η₀.
     Window-scale (L ≍ log log T) Turán detection is impossible, consistent with M-X.
   - **D1 (CERTIFIED designs).** Over the registered grid, the best Turán factor is F = T^{−κ₁η₀}, with κ₁ = 18.2–22.3 (prediction
     [2, 60]: **HIT**). The certified sufficient windows have L_min/log T = 63–484 (prediction [0.05, 20]: **MISS**, too large; the
     qualitative claim L ≍ log T is a **HIT**).
   - **Theorem V2-B (barrier; PROVED from Andersson Prop. 2, values CERTIFIED (D3)).** ONE admissible configuration, the target plus
     2n companions at the same real part on a vertical segment of length 2A, has
     |Σ_cluster z^ν| ≤ e^{−C n}|z₀|^ν for every ν ∈ [μn + 1, μn + 2n + 1] (μ ≤ 3), with C ≥ 0.12 (n = 160, μ = 3) up to 0.46.
     - Admissibility caps n at n_adm = 0.29–0.56 A log T (computed in rev 1; rev 0's 0.84 was a rough estimate), so the cancellation is
       T^{−c(1−σ)}. Rev 1: the scope is X ≲ 1.5–2.8 log T only (bb D-1; §R1).
     - This is P-3's order: ∃ one configuration that CAPS the guaranteed signal of ∀ detectors with Turán range inside (0, 2πn)
       (bb B-2). The cost is attained only on that subclass (B-1); outside it, it is OPEN.
     - D3 prediction (C ∈ [0.05, 3], exponential decay): **HIT**.
4. **Q3, density (R2 + integer MVT; §4).** The naive chain gives count exponent ≥ 94 > 1 at every η ∈ {0.005, …, 0.2}, i.e. no density at
   all. The reason is that the window needs e^X ≥ T^{~100}, which the MVT pays as (T + e^X). P3's "B = 2 + c₂" is a **MISS**
   (the chain is weaker still); "B ≥ 2, no better than the best known" is a **HIT**.
   - The classical near-1-line results need a growth input that V2 does not have: Halász–Turán uses Vinogradov's μ(1 − η) ≪ η^{3/2};
     Montgomery/Pintz use Halász's duality with ζ-growth over INTEGER n. That is V3's domain.
5. **Where the non-DMV ingredient enters.**
   - The integer mean-value inequality (MR Lemma 7: well-spaced points, length e^X, |log m − log n| ≥ 1/max) in the count step.
   - In the classical upgrade, Halász's duality sums Σ_n n^{−w} over integers, bounded through ζ (Pintz §3, CITED-READ).
   - No DMV clause is needed (P-2), since nothing beyond the classical region is implied.
6. **Controls.**
   - C-T PASS: 10⁴ random configurations, 0 violations; the 50 tightest Arb-checked; worst ratio 207.6 ≥ 10 (prediction HIT).
   - C-ζ PASS at T = 10⁴: 20 heights, ν ≤ 415, exact zero power sums from Arb ζ-series; log(|Z_ν|/far bound) ≤ −228. The T = 10⁶ row was not
     completed within budget (killed after 45.8 CPU-min; §5).
   - C-DH PASS: the Turán step is generic (no Euler product), and DH is refused at the MVT coefficient input (37 certified
     violations, n ≤ 100).
   - C-reg: reported.
7. **Cost.** About 0.8 CPU-h in all (C-ζ 46 min of it; D1, D2, D3 and C-T under 1 min). Peak 3 workers. Outputs < 1 MB. No process is left running.

---

## 1. Objects (PREREG §0)

- **(R2) kernel.** h_ν(x) = x^ν/ν! · w(x/X), with w smooth, w = 1 on [0, 1 − θ] and 0 at 1 (θ = 0.1).
- **The explicit formula (Weil; CITED-RECORD rk1 :149).** The linear form of Weil's formula for h_ν gives
  Σ_n Λ(n)n^{−s₀}h_ν(log n) = Ĥ(1 − s₀) − Σ_ρ Ĥ(ρ − s₀) + (trivial zeros and Γ part), with Ĥ(w) := ∫ h_ν(x)e^{wx}dx.
- **The transform.** For Re w = −a < 0: Ĥ(w) = (−w)^{−ν−1} − E, |E| ≤ a^{−ν−1}·P(Γ(ν + 1) ≥ a(1 − θ)X) (PROVED: the omitted mass of
  x^ν e^{−ax}/ν! beyond (1 − θ)X). For ρ, Ĥ(ρ − s₀) ≈ z_ρ^{ν+1}.
- **The infinite-length identity (exact; used by C-ζ).** For j ≥ 1,
  Σ_ρ (s₀ − ρ)^{−(j+1)} = (−1)^j[(j + 1)c_{j+1} + (j + 1)g_{j+1}] + (s₀ − 1)^{−(j+1)}.
  Here log ζ(s₀ + x) = Σ c_k x^k and log Γ(s₀/2 + 1 + x/2) = Σ g_k x^k (Hadamard product, differentiated). PROVED; checked against 300
  zero pairs at s₀ = 1.5 + 20i, j = 2, 3, 4 (agreement to 1e−8, the truncation of the zero list).
- **The companion class (KT 0b; PREREG §0).** FE quartets; the local count n(r, σ + it) ≤ r(2 log T − 1) + 4 for σ ≥ 1, 0 < r ≤ 1,
  3·10¹² ≤ |t| ≤ T (Bellotti 2405.12545 Lemma 2.1, from Thorner–Zaman; CITED-READ); HSW's N(T) bound (Bellotti 2311.05136 Thm 2.2,
  CITED-READ); the zero-free regions on record. No isolation hypothesis.
- **Turán's second main theorem (CITED-READ, Andersson (7)).** If |z₁| = 1 ≥ |z₂| ≥ …, then
  max_{m+1 ≤ ν ≤ m+n} |Σ_{k≤n} b_k z_k^ν| ≥ 1.007(n/(4e(m+n)))^n·min_l |b_1 + … + b_l|. The constant 4e is best possible for weighted
  sums (Makai, as quoted there).

## 2. Q1: reading (R1) is a no-go (PROVED)

- **The prime term.** At height νT it is D_φ(νT) = Re Σ_n b_n z_n^ν, with z_n = n^{−iT} (|z_n| = 1) and b_n = 2Λ(n)n^{−1/2}C_φ(log n)
  (rk3/H Lemma H1).
- **What Turán gives.** max_{ν∈[M+1, M+N′]} |Σ b_n z_n^ν| ≥ 1.007(N′/(4e(M+N′)))^{N′}·min_l |b_1 + … + b_l|, with N′ = #prime powers
  ≤ e^{2L}.
- **Why it is useless.**
  - It is a LOWER bound on the prime term at some height. Certification of W_{νT} = POLE + ARCH − D needs UPPER bounds on D, so
    Turán's direction can only lower some W_{νT}.
  - Its sign is not fixed (it bounds |·|), so it does not make any W_{νT} provably negative either.
  - Its size is e^{−N′ log(4e(M+N′)/N′)} = exp(−Ω(e^{2L}/L)), against ARCH ≈ log(νT/2π)·‖φ‖².
- **Conclusion.** Every (R1) law is dominated by the single-height laws of rk3/H (ceiling L_ceil) and by M-S/M-N. ∎ **P1 HIT.**

## 3. Q2: the cost law and the barrier

**Lemma V2.1 (Turán window detector; PROVED from Andersson (7), the explicit formula, and the CITED-READ counts).**
- **Parameters.** ρ₀ = 1 − η₀ + iγ₀ with γ₀ ∈ [T, 2T] and T ≥ 3·10¹²; κ = λη₀, A = κ + η₀, R = A/q ≤ 1;
  n ≥ n(R) := R(2 log 2T − 1) + 4; m = ⌈μn⌉.
- **Suppose:**
  - (i) the far tail Σ_{|s₀−ρ|>R} |s₀ − ρ|^{−(m+1)} ≤ ¼F A^{−(m+1)}, with F := 1.007(n/(4e(m+n)))^n (dyadic shells, counted by the
    local lemma up to radius 1 and by HSW beyond, both signs of γ);
  - (ii) the truncation: n(1)·κ^{−(m+n)}·P(Γ(m+n) ≥ κ(1 − θ)X) ≤ ¼F A^{−(m+n)}, for the near-height zeros. Far-height zeros are
    handled by the smoothness of w; that part is asymptotic, not certified.
- **Then** for some ν + 1 ∈ [m + 1, m + n], |Σ_n Λ(n)n^{−s₀}h_ν(log n)| ≥ ½F A^{−ν−1} − (pole and Γ terms, O(T^{−ν−1})).
- *Proof.* Apply Turán to the near zeros, normalised by |z₁| ≥ |z₀| = 1/A. The far sum is controlled by (i), and the truncation
  errors are ≤ |z₁|^{ν+1} times (ii)'s probability, relative to the same normalisation. ∎

**Theorem V2-A (necessity of the classical scale; PROVED).**
- **The adversary.** An admissible configuration may place ≍ R·2 log T zeros in the disc. Section 3.2's configuration is one; it
  respects the local count. So the Turán range must have length n ≥ n_adm (rev 1: n_adm = 0.29–0.56 A log T at the ladder, §R1; rev 0's
  (2A − o(1)) log T was the count UPPER bound, not an admissible configuration), because R ≥ A (the disc must contain
  ρ₀).
- **The window bound.** For Ĥ(ρ₀ − s₀) to approximate z₀^{ν+1}, the window must carry the bulk of x^ν e^{−Ax}, which is at
  x ≈ ν/A. So X ≥ (1 − o(1))(m + n)/A ≥ n_adm/A, and L = X/2 ≥ c_adm log T with c_adm = 0.15–0.28 (rev 1).
- **Conclusion.** No (R2) detector is companion-robust at the window scale L ≍ log log T, at any η₀. ∎

**D1 (CERTIFIED: Arb, log domain; out/d1.json 77d2bae2).** Registered grid: λ ∈ {¼, ½, 1, 2, 4, 8}, q ∈ {0.3, …, 0.9},
μ ∈ {½, 1, 2, 3, 5, 8, 12, 20, 30}; θ = 0.1.

| log₁₀T | c | η₀ = c/log log T | min κ₁ (at λ, q, μ) | its L/log T | min L/log T (its κ₁) |
|---|---|---|---|---|---|
| 20 | 0.5 | 0.131 | 22.26 (¼, 0.8, 30) | 1121 | 87.1 (66.0) |
| 20 | 1 | 0.261 | 20.33 | 1022 | 166.5 (35.0) |
| 20 | 2 | 0.522 (invalid: η₀ > ½) | 19.36 | 973 | 484.0 (23.0) |
| 100 | 0.5 | 0.092 | 19.52 | 981 | 69.4 (92.7) |
| 100 | 1 | 0.184 | 18.84 | 946 | 103.2 (50.1) |
| 100 | 2 | 0.368 | 18.49 | 929 | 258.6 (29.4) |
| 1000 | 0.5 | 0.065 | 18.36 | 922 | 63.2 (104.6) |
| 1000 | 1 | 0.129 | 18.28 | 918 | 82.5 (62.7) |
| 1000 | 2 | 0.258 | 18.24 | 916 | 156.9 (33.0) |

- **The T^{c(1−σ)} cost, quantified (M0 OPEN 2).** At σ = 1 − c/log log T, the guaranteed Turán factor is
  F = T^{−κ₁(1−σ)} = exp(−κ₁c·log T/log log T), with κ₁ ≥ 18.2 on the grid. The asymptotic optimum without the far and truncation
  constraints is ≈ 14 (μ ≈ 25, PROVED by direct optimisation of 2 log(4e(1+μ))(4e(1+μ))^{1/μ}).
- **Predictions.** κ₁ ∈ [2, 60]: **HIT**. L_min/log T ∈ [0.05, 20]: **MISS**: the certified sufficient windows are 63–484 log T.
  The excess comes from the conservative truncation condition (ii) (worst case a_ρ = κ for every near zero) and from the far-tail
  condition. V2-A's necessary bound is 1·log T.
- **Disclosure.** The cell (10²⁰, c = 2) has η₀ = 0.52 > ½, which is impossible for a zero. It is reported but not used. For
  r ≥ ½ the HSW count is sometimes smaller than the local lemma (out/creg.out). Using the minimum of the two would shrink n slightly;
  it is not used, which is conservative.

**Theorem V2-B (barrier, P-3 quantifier order; PROVED from Andersson Prop. 2 (CITED-READ), values CERTIFIED).**
- **The configuration.** ρ_k := s₀ − A(1 + ik/n), k = −n…n. The target is k = 0. The companions share the real part β₀ = 1 − η₀ and
  lie on a vertical segment of length 2A with spacing A/n; FE reflections are added.
- **The cancellation.** z_k = A^{−1}(1 + ik/n)^{−1}, so Σ_cluster z^ν = A^{−ν}Σ_k(1 + ik/n)^{−ν}. Andersson: ≪ e^{−C(a,b)n} for
  ν/n ∈ [a, b] ⊂ (0, 2π).
- **Admissibility (PROVED, KT 0b).** A disc of radius r about 1 + it contains ≤ 2rn/A + 1 cluster zeros, plus ≤ r log T/π + O(1)
  on-line zeros. Both fit under r(2 log T − 1) + 4 when n ≤ n_adm. Rev 1 computes n_adm = min(local lemma, HSW) = 0.29–0.56 A log T
  (§R1); rev 0's ≈ 0.84 A log T was a rough estimate. Also:
  - N(T + 1) − N(T) ≪ log T holds;
  - β₀ = 1 − c/log log T lies far outside every zero-free region on record;
  - a single cluster of size ≍ log T is far below every density bound.
- **Consequence.** For every (R2) detector whose Turán range lies in [an, bn] ⊂ (0, 2πn), this ONE configuration reduces the zero-side
  signal to ≤ (e^{−Cn} + ¼F)A^{−ν} = T^{−c(1−σ)}A^{−ν}. Ranges beyond 2πn need X ≥ 2πn/A ≍ log T anyway (V2-A).
- **D3 (CERTIFIED; out/d3.json 25fbd0c0, out/d3w2.json fa8e3ceb).**
  - Registered ranges (width n): C_emp(μ) at n = 160 is 0.169 (μ = ½), 0.347 (1), 0.699 (2), 0.462 (3), 0.126 (4).
  - Turán-length ranges (width 2n + 1, an extension run, disclosed): 0.169, 0.347, 0.460, 0.124 for μ = ½, 1, 2, 3.
  - Exponential decay in n in every row (n = 10…160).
  - Turán's guarantee log F (≈ −5.2n) lies below log M_n everywhere (consistency **PASS**).
  - Prediction C ∈ [0.05, 3]: **HIT**.
- **Reading (rev 1: two-sided at window scale X ≲ 1.5–2.8 log T only, bb D-1; §R1).** The cost is two-sided there, on the (0, 2πn) subclass only (bb B-1). Turán guarantees e^{−5.2n}, and the configuration caps the signal
  at e^{−(0.12…0.70)n} (bb B-2), with
  n ≍ A log T ≍ (1 − σ)log T. So, on that subclass, T^{−c(1−σ)} is the true price of companion robustness, not an artefact of Turán's constant.
  For ν/n ≥ 2π (including D1's κ₁-optimal designs at ν/n ≈ 26–31) it is OPEN.

## 4. Q3: the density chain (D2; COMPUTED asymptotic exponents; out/d2.json 689fcb6f)

- **The chain.** Lemma V2.1 ⇒ |P_ν(γ₀)| ≥ G := ½F A^{−ν−1} for some ν, with P_ν a Dirichlet polynomial of length e^X (integer n).
  For 1-separated γ₀ (PROVED reduction, as in Phase I N3), MR Lemma 7 (CITED-READ) gives
  #γ₀ ≤ Σ_ν (T + e^X)·log(2e^X)·Σ_n |b_n|²/G².
- **The coefficient sum.** Σ|b_n|² ≈ Γ(2ν + 2)/((1 + 2κ)^{2ν+2}ν!²), the PNT-weighted integral (asymptotic, COMPUTED).
- **Output at T = 10¹⁰⁰⁰.** The best count exponent (log count/log T) is 94.3 / 94.3 / 112.4 / 145.7 / 252.3 at
  η = 0.005 / 0.01 / 0.05 / 0.1 / 0.2. It is ≥ 1 everywhere, so the chain is TRIVIAL.
- **Why (PROVED).** X ≥ (m + n)/κ·(1 + log((1 + λ)/λ) + …), so e^X ≥ T^{X/log T} with X/log T ≥ 2(1 + μ)/q > 2. The gain
  (2A)^{2ν} = exp(−2ν log(1/(2A))) is at most exp(−2κX log(1/(2A))) = T^{−o(X/log T)} as η → 0. So the length term dominates.
- **Predictions.** P3's "B = 2 + c₂" is a **MISS** (the chain gives nothing); "B ≥ 2, no better than Montgomery 2/(1 − η), Turán
  2 + η^{0.14}, Heath-Brown/Ford's (1−σ)^{3/2} exponents, Bellotti's log-free B": **HIT**. No STOP.
- **What the classical results add (CITED-READ, Pintz 2310.04544 §1–3).**
  - Halász–Turán: N(σ, T) < T^{1.2·10⁵η^{3/2}} log^C T, from Vinogradov μ(1 − η) ≪ η^{3/2}, Turán's method and Halász's idea.
  - Montgomery B(η) ≤ 2/(1 − η), via Halász's duality with Σ_n n^{−w} bounded through ζ over integers.
  - Pintz's §3 uses mean values only implicitly, with the zeros 1-separated.
  - Each needs a growth bound for ζ beyond the trivial one. V2 (Turán plus the trivial coefficient bound plus MVT) has none, hence the
    triviality. V3's admissible growth input (Ford/Richert, P-1) is the missing piece.
- **At σ = 1 − c/log log T.** Even the best known density (Ford: T^{58.05(1−σ)^{3/2}} = exp(O(log T/(log log T)^{3/2})); Bellotti
  2311.05136 explicit 57.8875) allows exp(c log T/(log log T)^{3/2}) zeros. That is no local control of companions near γ₀: Prop
  M-C's single companion remains admissible.

## 5. Controls (PREREG §3)

| control | result |
|---|---|
| C-T | **PASS.** 10⁴ configurations (n ≤ 8, m ∈ {n, 2n}), 0 float violations of Andersson (7). The 50 tightest were re-checked in Arb, and all hold. Minimum ratio max/F = 207.6 (prediction ≥ 10: HIT). out/ct.json 25e0201c |
| C-ζ | **PASS at T = 10⁴** (20 heights γ₀ = 10⁴ + 0.37 + 2.5i; admissible design with HSW counts, R < ½ + κ, so RH-verified heights have no near zeros; ν + 1 ≤ 415; prec 3376). Exact Z_ν from Arb ζ- and lnΓ-series: max log(\|Z_ν\|/far bound) = −228.3, max log(\|Z_ν\|/Turán threshold) = −268.7. The bound is valid but very loose (by e^{228}). T = 10⁶: NOT COMPLETED. It ran 45.8 CPU-min without finishing (design ν + 1 > 415 at higher precision), and I killed it at the 1 CPU-h budget. czeta.json was not written (it is dumped at the end); the T = 10⁴ result is in czeta.out. Scored as NOT COMPLETED (bb). Registered as a MISS of coverage, not a FAIL. out/czeta.out |
| C-DH | **PASS.** The Turán step holds for DH (power sums need no Euler product): named. DH is refused at the MVT coefficient input: c_DH not supported on prime powers and not ≤ Λ; 37 certified violations for n ≤ 100 (re-run of N/n_ctrl.py c1; out/cdh_c1.json 5589a216). FAIL condition (DH satisfies every input) not met |
| C-reg | out/creg.out 70c72360. Local lemma vs HSW-based disc counts at T = 10²⁰, 10¹⁰⁰ and r ∈ {0.1, 0.2, 0.5, 1}. The lemma is tighter for r ≤ 0.2 (13.2 vs 63.7 at 10²⁰, r = 0.1); HSW is tighter for r ≥ 0.5 at 10¹⁰⁰. Both are upper bounds; consistency only |
| Identity check | Z_j identity vs 300 zero pairs at s₀ = 1.5 + 20i: agreement to 1e−8 (j = 2, 3, 4) |

## 6. KT-RK4 scoring (PLAN §4 + PLAN_II §3, IN FORCE)

| item | status |
|---|---|
| 0 / 0a / 0b | No exclusion claimed. Frame (A), one-sided compact kernels. The companion class is stated in §1 (no isolation hypothesis). V2-B names its configuration and its admissibility checks. Its failable form is D3 |
| 1 Labels | All labelled. CITED-READ: Andersson (7) and Prop. 2; Bellotti Lemma 2.1 and Thm 2.2 (HSW); MR Lemma 7; Pintz §1–3; Ford §1; Bellotti/KLN statements |
| 2 Uniformity | V2-A and V2-B are asymptotic theorems for all T ≥ 3·10¹². D1 and D3 are certified at the stated points |
| 3 Circularity | No ζ′/ζ bound resting on a zero-free region is used. The only zero inputs are counts (local lemma, HSW) and the zero-free region as a fact about where zeros are not |
| 4 / 4a / 4b | Detection is not claimed. 4a: a single height. 4b: the pole term (s₀ − 1)^{−ν−1} is O(T^{−ν−1}), negligible, and carries nothing; there is no sign (linear detectors) |
| 5 / 5c | DH refused at the coefficient input; the Turán step is generic. Cluster calibration: V2-B's cluster is admissible, so DH-type clusters are not "excluded" by any input. DMV: not needed (P-2) |
| 6 / 6b / 6c | Density compared at source: the chain is trivial, weaker than Montgomery, Turán, HB/Ford, Bellotti, KLN. No conditional result is claimed (6c not engaged) |
| 7 | Unreviewed; bb to check |

- **Gate: NO.** Early stop (a) PROVED: V2-A (necessity of L ≍ log T) and V2-B (an admissible configuration capping the guaranteed signal at T^{−c(1−σ)}, on the (0, 2πn) subclass, X ≲ 5.3 log T; bb B-1/B-2).
- **(Derived sign lost).** (i) is avoided. (ii) does not arise: these detectors are linear and carry no sign. The operative
  obstruction is the cluster case itself, with Turán's loss necessary (Makai/Andersson) and admissible (V2-B).

**Proposed record sentence (for the lead; NOT applied).**
> RK-4 Phase II V2: Turán power sums make window detectors companion-robust only at the classical scale L ≍ log T (necessity, V2-A).
> There they cost T^{κ₁(1−σ)} with κ₁ ≈ 18 (certified designs), and, for detectors with Turán exponents ν/n ∈ (0, 2π) (X ≲ 5.3 log T),
> one admissible vertical progression of companions (Andersson's configuration) caps the guaranteed signal at e^{−Cn}|z₀|^ν,
> C ≈ 0.12–0.70 (certified): a barrier in P-3's order on that subclass. Longer-exponent detectors are OPEN. Without a growth
> input for ζ, the window-Turán density chain is trivial; the classical near-1-line results need Vinogradov-type growth (V3).

## 7. OPEN

1. C-ζ at T = 10⁶ was not completed within budget. A faster route would use a precomputed ζ-series at lower precision with ball control.
2. **(bb B-1) Ranges ν/n ≥ 2π, including D1's κ₁-optimal designs (ν/n ≈ 26–31): OPEN.** Andersson's bound does not apply there. They need X ≥ 2πn/A ≍ log T in any case, but a barrier configuration is
   not exhibited.
3. A sharp truncation lemma (using the oscillation e^{iux} rather than |·|) would lower D1's L_min from 63–484 log T towards
   V2-A's 1·log T. That does not change the scale.
4. V2 + growth input (Ford/Richert) is V3. Whether the window frame then reproduces Halász–Turán is not addressed here.

## 8. Files (rk4/N/V2/; md5 first 8)

- **Pre-registration.** PREREG.md eedff720; PREREG_AMEND.md 1c3edf5e. Sources log: ../V2_SOURCES.md 2b5d20b3.
- **Code.** v2_runs.py 531795ee (ct, d3, d1, d2, czeta); d3w2.py a84a079a (the D3 extension).
- **Rev 1 code.** test_quadrature.py a37011dc; v2_admiss.py 6b38f742; v2_rest.py 13e5537d. Outputs: test_quadrature.out a9c23aff /
  .json 4ff1674d / run1.out 5ce3bfa7; admiss.json 9359dc01 / .out ef3bc830; rest.json 392ec5b5 / .out 38f8157c.
- **Outputs (out/).** ct.json 25e0201c; d3.json 25fbd0c0 / d3.out 024bf982; d3w2.json fa8e3ceb / .out 005f1765; d1.json 77d2bae2 /
  .out bad49965; d2.json 689fcb6f / .out d6e808ed; czeta.out 7ea356c2 (the T = 10⁴ row only); cdh_c1.json 5589a216; creg.out 70c72360.
- **Environment.** python-flint 0.9.0, ≤ 3 workers, BLAS threads 1. No git, no Lean, no subagents.
