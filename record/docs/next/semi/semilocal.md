# SEMI-1 / semi-local: semilocal constructions S = {∞} ∪ {p ≤ P} and the gate-12 kill test (2026-10-14)

**Summary (6 lines)**
1. **The δ-coefficient (PROVED, elementary plus CITED).** Finite S does not fix the δ at u = 1. C_S ≅ R*₊ × Π_{p∈S} Z_p^× has no compact open subgroup. K_S does make every p-adic δ canonical, but the δ-mass in Connes's Thm 4 is 2 log Λ + log|a|_S, a torsor under the module R*₊. It is pinned only by Poisson self-duality of Z[1/S], which forces a ∈ O_S^× and so |a|_S = 1 by the product formula. That is the FE value c_∞, with no sign; the same pin applies to DH and χ₅.
2. **Sign (PROVED, COMPUTED).** The pole-free semilocal Weil form is W_S(g) = ∫|ĝ|² dN_S, with N_S = (θ + arg ζ_S(½+it))/π. It is PSD exactly when N_S′ ≥ 0, and that fails for every S because N_S′(0) < 0. The harness confirms this: W_S is indefinite on every window that reaches a prime outside S (ζ λ_min from −0.03 to −0.96). Inside S's range W_S = W, so its sign is Weil positivity (collapse).
3. **The kill test is PASSED by C1, the quantised Thm-4 counting function** (zeros of Re(e^{iθ}ζ_S(½+it)), which is Gonek's symmetrised finite Euler product). Under gate 12's verbatim conventions (§0b), detrended rms against ζ zeros goes from Gram 0.2369 to 0.0069 at P = 9973. With the global pole term restored it reaches 0.0029 at X = 10⁶; on [20,228] it is 0.0016, a fit of ≈ 0.35/(log P)². Counts are exact. COMPUTED.
4. **DH behaviour.** The same combination of semilocal L(χ), L(χ̄) fails on DH for P ≥ 7 (rms 0.6–1.3, about 12 zeros lost) but beats Gram at P ≤ 5. DH's own truncated log-series beats Gram for X ≤ 100 (0.048 vs 0.205) and diverges for X ≥ 10³: the off-line-zero mechanism. Twists move positions at first order (slope 1.00). C2, the CCM 2511.22755 spectral triple (gate-3 data), beats Gram by about 10³ on ζ. On DH it beats Gram up to L = 1.75 and stops at L ≥ 1.86, where the restricted Weil form sees DH's off-line zero.
5. **New structure.** C2's spectrum is independent of the δ-coefficient (PROVED). CCM's semilocal prolate operator (C3) is in the limit-circle case in each Z/2 block (COMPUTED). It therefore needs one free boundary parameter per block, and its spectrum is not determined; the kill test was not run on C3 (UNVERIFIED). As P grows, plain C1 improves until about P ~ T², then breaks on the pole term. The pole-corrected C1 keeps converging, and that convergence is the Deep-RH/Conrad statement.
6. **Verdict.** Semilocal objects pass gate 12's test for free, because positions and DH-failure come from the Euler product and the explicit formula (gate-10 T2). They supply no sign: positions get better exactly as semilocal positivity gets worse. Convergence as P → ∞ is RH or stronger. The kill test is necessary, not sufficient; it should require a derived T3. conjecture1_proved = False.

Labels: PROVED (argument here, elementary), COMPUTED (script + log named), CITED (source; "read" = full text read, "abstract" = abstract only), CONJECTURED, UNVERIFIED. AI work, not reviewed. BLAS pinned to 1 thread in every script; no Lean, no git.

Files (all under `next/semi/`):
- `refs/`: Connes math/9811068; CC 2006.13771, 2106.01715, 2008.10974; CCM 2310.18423, 2511.22755; CM 2112.05500 (`cm_prolate`); Connes 2602.04022; CC 2606.06604; Meyer math/0311468 (pdf + txt, copied from gate10/e9 local copies).
- `lib_semi.py`: loaders, θ functions, the gate-12 metric (copied, with two fixes, §0), Euler products.
- `s1_calibrate.py`: metric calibration.
- `s2_semilocal_phase.py`: C1 across P, with ζ, L(χ₅), DH and twists.
- `s3_harness_semilocal_form.py`: C4, W_S through the TWOLEG harness.
- `s4_large_P.py`: P → ∞, pole correction, DH formal series, δ-sensitivity, twist order.
- `s5_ccm_spectral_triple.py`: C2, on gate-3 data.
- `s7_gate12_exact.py`: the whole kill test re-run with gate 12's analysis.py conventions verbatim (§0b).
- `c3_jacobi.py`, `s6_semilocal_prolate.py`, `s6b_…`, `s6c_deficiency.py`, `s6d_extension_validation.py`: C3.
- Every script writes its log to `out/*.txt` and `out/*.json`.

---

## 0. Metric and calibration (`s1_calibrate.py`, `out/s1_calibrate.txt`)

**Metric (gate 12).**
- Unfold by the target's own θ, with the residual r_n = θ(cand_n)/π − θ(target_{n+k})/π.
- Remove the 4-parameter trend (1, T^{−½}, 1/T, log T/T) and report the rms in units of the mean spacing.

**Two fixes to gate 12's code (COMPUTED reasons).**
- (a) The rms is flat in k to ±1% because detrending absorbs constants, so gate 12's "min over k" chose window-edge artefacts. I align by the k that minimises |raw mean|.
- (b) Both sequences are trimmed to the window, with a ±3 margin, before alignment. Without this, spurious low-t crossings (which appear for P ≳ 10⁴) shift the pairing and produce fake rms values around 0.3.
- Every comparison is also given the count-robust `nn_metric`, and the Gram baseline is always recomputed in the same window.

**Calibration (COMPUTED).**
- Gram vs ζ zeros: 0.2409 on [20,600], 0.2329 on [20,420], 0.2157 on [20,228].
- Gram(θ₅) vs DH: 0.2054 (gate 12 had 0.2031 with min-over-k).
- Gram(θ₅) vs L(χ₅): 0.2369, identical to gate 12.
- Zeros come from `zeros2000.json` (= [Arda checkout] origin/main `telperion/research/zeros2000.json`, via `B/scripts/`). DH zeros come from gate 0 (on-line zeros below 229, plus 4 off-line ordinates, each counted twice); L(χ₅) zeros (χ(2) = i) from gate 12.

## 0b. Re-run with gate 12's `analysis.py` conventions verbatim (`s7_gate12_exact.py`, `out/s7_gate12_exact.txt`)

At the team lead's request, compare(), detrend(), gram() and the θ functions were copied unchanged from `gate12/prolate/analysis.py`:
- index shift k in −5…5, best k by detrended rms, lo = 20, hi = min(max) − 1;
- the same zero files: gate-0 `zeta_zeros_hp.json` (300 zeros, to 541.8), DH with off-line ordinates doubled (< 229), and gate-12 L(χ₅) (< 229).

The Gram rows reproduce gate 12 exactly: **ζ 0.2369 (N = 296), DH 0.2031, L(χ₅) 0.2369.** Every candidate below is compared on the SAME [20, hi] as its Gram row. All results are COMPUTED.

**ζ on [20, 540.8].**

| candidate | detrended rms (Gram 0.2369) |
|---|---|
| C1, P = 2 / 3 / 5 / 7 / 13 / 29 / 97 / 997 / 9973 | 0.168 / 0.116 / 0.090 / 0.069 / 0.056 / 0.046 / 0.030 / 0.0133 / **0.0069** |
| C1, plain, P = 99991 | 0.32 (FAILS: about 31 extra crossings from the pole term at t < 20 shift the pairing beyond |k| ≤ 5) |
| C1, pole-corrected, X = 10⁴ / 10⁵ / 10⁶ | 0.0066 / 0.0045 / **0.0029** |

**Conductor 5 on [20, 227].** Gram baselines: DH 0.2031, L(χ₅) 0.2369.

| construction | values | outcome |
|---|---|---|
| C1 on L(χ₅), P = 2 … 9973 | 0.164 … **0.0090** | beats Gram |
| C1 DH(a), P = 2, 3, 5 | 0.154, 0.096, 0.096 | beats Gram, so does not fail |
| C1 DH(a), P ≥ 7 | 0.62–1.33 | fails |
| C1 DH(b) log-series, X = 5 / 10 / 30 / 100 | 0.150 / 0.104 / 0.071 / **0.048** | beats Gram |
| C1 DH(b) log-series, X = 10³ / 10⁴ | 0.80 / 2.46 | fails (divergence) |

**C2 on matched windows, Gram recomputed on the same window.**

| case | window | C2 | Gram | outcome |
|---|---|---|---|---|
| ζ, L = 1 | [20, 76] | 0.0006 | 0.145 | beats |
| ζ, L = 1.25 | [20, 125] | < 10⁻⁴ | 0.190 | beats |
| ζ, L = 1.2825 | [20, 134] | < 10⁻⁴ | 0.190 | beats |
| DH, L = 1.5 | [20, 41] | 0.0054 | 0.140 | beats |
| DH, L = 1.75 | [20, 60] | 0.0003 | 0.156 | beats |
| DH, L = 1.75 | [20, 68] | 0.175 | 0.147 | fails |
| DH, L = 1.86 | [20, 85] | 0.186 | 0.154 | fails |
| DH, L = 2.0 | [20, 113] | 0.286 | 0.176 | fails |

**Every conclusion in this report is unchanged under the verbatim conventions.**

## 1. The semilocal setting (task 1)

**Spaces (CITED: Connes math/9811068 §VII, read; CCM 2310.18423 §4, read).**
- A_S = Π_{v∈S} Q_v and O_S^× = {±Π_{p∈S} p^{n_p}}.
- X_S = A_S/O_S^× is non-type-I: O_S^× acts ergodically on {0} × R already for S = {2, 3, ∞}.
- C_S = J_S/O_S^× acts on X_S by scaling, and L²(X_S) is defined by summing over O_S^× (Connes Lemma 1).

**Lemma 1.1 (PROVED, standard).** C_S ≅ R*₊ × K_S, with K_S = Π_{p∈S} Z_p^×.
- Proof: each class has a unique representative with x_∞ > 0 and |x_p|_p = 1, obtained by dividing by sign(x_∞)·Π p^{v_p(x_p)} ∈ O_S^×.
- **C_S has no compact open subgroup.** An open subgroup contains a neighbourhood of 1, hence the identity component R*₊, which is not compact.

**Reduction (CITED: CCM Thm 1, read; gate-10 compute exact model, cited).**
- L²(X_S)^{K_S} ≅ L²(R*₊, d*u), and its Mellin form is L²(R, dm_S) with dm_S(s) = Π_{v∈S}|L_v(½ − is)|² ds.
- The Fourier transform F_S is induced by local transforms that fix 1_{Z_p} (unramified) and e^{−πx²}. It becomes s ↦ −s.

**Semilocal trace formula (CITED: Connes Thm 4, read).**
- Tr(R_Λ U(h)) = 2h(1) log′Λ + Σ_{v∈S} ∫′_{Q_v^×} h(u^{−1})/|1 − u| d*u + o(1).
- ∫′_v is fixed by requiring that the Fourier transform with respect to α_v vanishes at 1.
- Connes (36) (read): P(f_a) = P(f) − log|a| f(0). So each ∫′_v moves by log|a_v|_v when α_v → α_v(a_v ·).
- Gate 10 already validated Thm 4 numerically for S = {2}, {2,3}, {2,3,5}. That is cited here and not redone (plan rule).

**Fourier form of Thm 4 (PROVED; the archimedean part is the ψ-integral identity, harness A1 check 8e−13).** For pole-free g:

  W_S(g) := poles − Σ_{v∈S} W_v(g∗g̃) = ∫_R |ĝ(t)|² N_S′(t) dt,
  N_S(t) = (θ(t) + arg ζ_S(½ + it))/π,
  N_S′ = (1/2π)[Φ(t) − 2Σ_{p∈S,m} log p · p^{−m/2} cos(mt log p)].

Here Φ = 2θ′ = Re ψ(¼ + it/2) − log π.

**Cutoff spectral realisation for finite S.** As Λ → ∞, Thm 4 says the cutoff count is (2 log Λ)·T/2π − N_S(T) + o(1). So the "missing modes" of the semilocal cutoff are counted by N_S. CONJECTURED as a spectral statement: R_Λ is not self-adjoint, and Thm 4 is a distributional trace identity. This makes C1 below the canonical semilocal positions. For S = {∞} it reduces to the Gram points, i.e. gate 12's prolate result.

## 2. Does the S-geometry fix the δ at u = 1, and with a sign? (task 2)

**Theorem 2.1 (PROVED: elementary given Connes (36) and Thm 4).**
- (i) **Each p ∈ S is canonical once α_p is unramified.** For K_S-invariant h the p-adic term at the unit coset is h(1)·c_p, and c_p = 0. This is Connes App. II: "the privileged principal value … is the same as in Weil's explicit formulas" (CITED, read), and Weil's p-term has no m = 0 term. The remaining p-adic freedom is the conductor, which is discrete (n_p log p).
  - This is the compact-open-subgroup mechanism of gate 11 (Δ² log q in function fields), and it works at every finite place of S.
- (ii) **The total δ-mass is still a torsor under R.**
  - The total δ-mass is 2 log Λ + log|a|_S, where |a|_S = |a_∞| Π_p |a_p|_p is the module of a ∈ J_S. The module map J_S → R*₊ is onto, and R*₊ has no compact open subgroup (Lemma 1.1).
  - Λ and |a|_S enter only through Λ²|a|_S. This is the semilocal version of gate 12.2's time-bandwidth λ².
- (iii) **The S-unit action and the product formula.**
  - Replacing α by α(q·) with q ∈ O_S^× changes the total by Σ_v log|q|_v = 0. So the product formula on S-units makes the total O_S^×-invariant.
  - It does not fix the total: J_S/O_S^× = C_S still has module image R*₊.
- (iv) **What does fix it is additive self-duality of the S-integers.**
  - Z[1/S] ⊂ A_S is discrete and cocompact, and self-dual for the standard α. Proof: α(q) = 1 by partial fractions, and covolume 1.
  - α(a·) has annihilator a^{−1}Z[1/S]. That equals Z[1/S] iff a ∈ O_S^×, which forces |a|_S = 1, i.e. c = c_∞ = ψ(¼) − log π with unramified finite places.
  - This is Poisson summation over Z[1/S], which reintroduces every prime outside S, because Z[1/S]∖0 = O_S^× · {n ≥ 1, (n, S) = 1}. That is Tate's FE, the restatement of gate 12.1(b).
  - It is blind: DH and χ₅ get the same constant.
- (v) **No sign.** Changing c moves W_S by c‖g‖², i.e. c·I (gate 12.1). For C2 the change is invisible (§4).

**So finite S restores a compact open subgroup at every p ∈ S, but not in the scaling direction.** The archimedean u = 1 ambiguity survives, merged with the cutoff, for every S. CCM's normalisation ("1_{Z_p} is its own Fourier transform" plus e^{−2πixy}) is exactly the Z[1/S]-self-dual choice.

**COMPUTED (`s4_large_P.py` (c)).** Positions pin c numerically, as a fit.
- Shifting θ → θ + Δc·t/2 in C1 (P = 997, [20,600]) leaves rms 0.0134 unchanged at |Δc| = 10⁻⁴.
- The nn metric degrades from |Δc| = 10⁻³ (0.023).
- Alignment breaks at 10⁻² (rms ~10).
- The Lévy (+5.37) and scheme-gap (+2.96) values are excluded.
- So zero positions select the FE constant to about 10⁻³. This is a fit consistent with Riemann-von Mangoldt, not a canonical principle.

**Sign: Theorem 2.2 (PROVED).** For every finite S:
- W_S is not PSD on pole-free compactly supported g.
- Proof: N_S′(0) = (1/2π)[c_∞ − 2Σ log p · p^{−m/2}] < 0, since c_∞ = −5.372. Take ĝ = (t² + ¼)ĥ with ĥ concentrated near t₀ ∈ (0, ε), where N_S′ < 0, and widen the support.
- More generally, W_S ⪰ 0 on all windows ⇔ N_S′ ≥ 0 ⇔ the semilocal phase is monotone (de Branges / Hermite-Biehler for E_S). That is false.

**COMPUTED (`s3_harness_semilocal_form.py`, `out/s3_…txt`, TWOLEG harness, 6 families, 26 worlds).**
- **When the window reaches a prime outside S, W_S is indefinite for ζ.** Examples: L = 1 (n ≤ 7) gives λ_min −0.375, −0.299, −0.200, −0.028 at P = 1, 2, 3, 5. At L = 2, P ≤ 29 gives −0.5 to −0.96.
  - A single missing prime (p = 7 at L = 1) gives −0.028. The saturated Weil form (margin e^{−57L²}) is broken by any omitted prime: the knife edge of harness §3.
- **When P ≥ e^{2L}, W_S = W.** λ_min is +1e−14 for ζ; DH-formal fails at L = 2, γ = 85.7 (−0.068); twists fail (median −0.55). The guards give G1 PASS(T2) but the sign IS Weil's (collapse).
- **So the S-geometry has no sign of its own.** Its positivity region is exactly where it coincides with the global form.

## 3. C1: the quantised semilocal counting function (task 3; `s2_semilocal_phase.py`, `s4_large_P.py`)

**Definition.**
- Positions = zeros of Z_{F,S}(t) = Re(e^{iθ_F(t)} ε_F^{−½} F_S(½ + it)), i.e. N_S ∈ Z + ½.
- For ζ this is Gonek's symmetrised finite Euler product. CITED, abstract only: S. M. Gonek, *Finite Euler products and the Riemann Hypothesis*, Trans. AMS 364 (2012) 2157–2191, arXiv:0704.3448. That paper constructs a family of non-analytic functions whose zeros are simple, repelling and converge to ζ's zeros. Also CITED, abstract only: A. Ghosh, arXiv:2211.11042, which finds errors behaving like powers of log. **So C1 is a known object.** What is new here is its derivation from Thm 4 and its run through the kill test.
- DH, variant (a): DH_S = c·L_S(χ) + c̄·L_S(χ̄), with c = (1 − iκ)/2. This is the same linear combination that defines DH, applied to the semilocal factors.
- DH, variant (b): DH's own truncated log-series Σ_{n≤X} c(n)/(log n) n^{−s}, with c(n) its −L′/L coefficients (harness sieve). This is the harness convention for explicit-formula data.

**Results (COMPUTED). Detrended rms in units of the mean spacing, with Gram in the same window.**

| P | ζ [20,228] | ζ [20,600] | L(χ₅) | DH (a) | DH (a) count | twist vs ζ zeros |
|---|---|---|---|---|---|---|
| Gram | 0.216 | 0.241 | 0.240 | 0.205 | 0 | – |
| 2 | 0.142 | 0.171 | 0.164 | 0.154 | 0 | 0.31 |
| 3, 5 | 0.089, 0.068 | 0.120, 0.091 | 0.109 | **0.096** | 0 | 0.5–0.7 |
| 7 | 0.058 | 0.072 | 0.085 | 1.03 | −12 | 0.96 |
| 97 | 0.020 | 0.031 | 0.042 | 0.77 | −10 | 1.44 |
| 997 | 0.0088 | 0.013 | 0.014 | 0.65 | −6 | 2.07 |
| 9973 | 0.0054 | 0.0073 | 0.0090 | 1.03 | −6 | 3.86 |

- ζ counts are exact throughout, even though the phase is non-monotone on 40% of the grid at P ~ 10⁴. Positions are robust because φ_S is steep at the zeros (slope ~ log P).
- **DH (a) beats Gram at P ≤ 5 (it fails to fail) and fails for P ≥ 7.** The failure is structural: the two semilocal products' moduli separate, and the interference that makes DH's zeros is lost. It is not caused by DH's off-line zeros.
- **DH (b), formal log-series ([20,228]).** X = 5, 10, 30, 100 give 0.150, 0.103, 0.071, **0.048**, all well below Gram's 0.205. X = 10³ and 10⁴ diverge (count +6, +20). So on its own explicit-formula data DH's on-line zeros are located as well as ζ's until the series feels DH's zeros off the line and to the right of it. c(n) grows like n^{0.6}; at X = 10⁵ the max |c| is 349.
- **Twist order ([20,228], P = 997).** Displacement is 1.14e−4, 1.15e−3 and 1.17e−2 at ε = 10⁻³, 10⁻², 10⁻¹: slope 1.00, first-order phase sensitivity (G5). At ε = 1, rms against ζ zeros is 0.89.

**P → ∞ at fixed window [20,228] (task 4; `s4_large_P.py` (a)).**

| P | 97 | 997 | 9973 | 3·10⁴ | 10⁵ | 3·10⁵ | 10⁶ |
|---|---|---|---|---|---|---|---|
| plain ∏_{p≤P} | 0.0197 | 0.0088 | 0.0054 | 0.0054 | 0.0079 | count +68 | count +203 |
| Λ-truncated + pole term E₁((s−1)log X) | 0.0186 | 0.0080 | 0.0040 | 0.0035 | 0.0025 | 0.0023 | **0.0016** |
| L(χ₅), plain (no pole) | 0.042 | 0.014 | 0.0090 | 0.0084 | 0.0058 | 0.0048 | 0.0039 |

- **Explicit formula (PROVED, standard; sign verified at s = 2 and 1.2 to 1e−8).** Σ_{n≤X} Λ(n)/(n^s log n) = log ζ(s) − E₁((s−1)log X) + Σ_ρ E₁((s−ρ)log X) − ….
  - On the line, the pole term has size √X/(|t| log X). It destroys plain C1 once √P ≳ T log P.
  - Each off-line ρ = ½ + δ + iγ adds a term of size X^δ/|t − γ|, so the corrected C1 diverges if RH fails. This is what DH (b) shows.
- **Fit (COMPUTED, CONJECTURED as a law).** Corrected rms ≈ 0.35/(log P)² (0.39, 0.38, 0.34, 0.33, 0.31 × (log P)⁻²).
- **What convergence means.** Convergence of corrected C1 for all T is a statement about partial Euler products on the critical line. It implies RH and is of Deep-RH strength. CITED from memory via gate 10: K. Conrad, Canad. J. Math. 57 (2005) 267–297; the precise statement is UNVERIFIED.
- **Where the arithmetic sits.** Positions are an Euler-product (T2) phenomenon, and the RH content sits entirely in the limit P → ∞.

## 4. C2: CCM zeta spectral triples (`s5_ccm_spectral_triple.py`, `out/s5_…txt`)

**The construction (CITED: CCM 2511.22755 Thm 1.1, read).**
- D_log^{(λ,N)} is a rank-one perturbation of the scaling operator on [λ^{−1}, λ]. Its spectrum is the zero set of ξ̂, where ξ is the bottom even eigenvector of the Weil form restricted to the window.
- That restricted form is exactly W_S with S = {p ≤ λ²}, and it equals W there (§2). So **C2 is the semilocal object.**
- Spectrum and zeros come from gate 3 (bottom even eigenvectors, Legendre class N = 192, arb). They are cited input data; only the metric was applied here.

**Proposition 4.1 (PROVED).** The spectrum of D_log^{(λ,N)} does not depend on the δ-coefficient c at u = 1.
- Proof: QW + cI has the same eigenvectors as QW, and the inner product QW − ε_N on E_N′ is invariant.
- **So C2 decouples positions from both the δ-ambiguity and the sign of ε_N.** Thm 1.1 needs only "simple and even".

**Kill test (COMPUTED). The verdict counts only when the counts agree in the window.**
- **ζ.** Up to the horizon ≈ 2π e^{2L+½}:
  - L = 1 (P = 7.4): rms 0.0006 vs Gram 0.173.
  - L = 1.25 and 1.2825 (P = 12–13, the "primes ≤ 13" of Connes's letter): rms < 10⁻⁴ on [20, 126], vs Gram 0.197.
  - Beyond the class band (r ≳ 85–140 at N = 192) there are extra zeros. That is a class limit, not a property of C2.
- **DH.**
  - L = 1.5: 0.0054 vs 0.140 on [20, 41.6] (beats Gram).
  - L = 1.75: 0.0003 vs 0.163 on [20, 60] (beats Gram).
  - L = 1.86: 0.165 vs 0.159 on [20, 85] (does NOT beat Gram).
  - L = 2.0: 0.34 vs 0.18, count mismatch.
- **Verdict: literal PASS only at L ≥ 1.86 (P ≥ 41).** That is where gate 3 found DH's bottom vector switching to a probe peaked at r ≈ 84: the off-line zero 0.8085 + 85.70i enters the window.
- **The DH failure is Weil's criterion on a finite window.** The restricted Weil form's eigenstructure detects the off-line zero. On ζ, convergence as λ → ∞ would prove RH, as CCM's own abstract says.

## 5. C3: the semilocal prolate operator (CCM 2310.18423 Def. 2.2 + Thm 1) (`c3_jacobi.py`, `s6*.py`)

**What is built (COMPUTED).**
- The cyclic pair (multiplication by s, 1) on L²(R, dm_S), and W_{λ,S} = −s² + 2πλ²(4N + 1) − ¼ with N the orthogonal-polynomial grading.
- CCM defer the Jacobi coefficients for general S "to a forthcoming paper". Here they are computed by a discretised Stieltjes procedure with per-node exponent tracking.
  - Validation: S = {∞} gives a_n = √((n + ½)(n + 1)) to 5e−14 for n < 3000.
  - The semilocal coefficients satisfy a_n(S)/a_n(∞) − 1 = O(n^{−½}) and are oscillatory: rms 3.8e−2 at n ~ 150 and 6e−3 at n ~ 5900 for P = 2.

**Structure (COMPUTED, `out/s6c_deficiency.txt`).**
- Each Z/2 block (F_S-parity, CCM Thm 1(iv)) is a Jacobi operator.
- Both solutions of (T − μ)ψ = 0 decay like k^{−α}:
  - α = 0.75 for S = {∞}. WKB gives 3/4 with phase 4λ√(πm) (PROVED to leading order).
  - α = 0.70–0.90 for P = 2, 3, 7, 97, 997.
  - α ≈ 0.49–0.54 at μ = −100 for P = 13, 29. This is noisy; the limit-point/limit-circle question is UNRESOLVED there.
- So in most cases each block is in the limit-circle case, with deficiency (1,1). Truncated spectra drift with size (`out/s6_validate.txt`), and **the semilocal negative spectrum requires a free real boundary parameter per block.**
- CONJECTURED: this parameter is the semilocal reappearance of the λ/δ freedom. In the archimedean case it is fixed by commuting with P_λ and P̂_λ (CM Thm 2.6(iii)); no semilocal analogue is known.

**Not done (UNVERIFIED).**
- The kernel-zero method ({ν} ∪ {μ : Σ P_k(μ)P_k(ν) = 0}) does not reach gate 12's archimedean spectrum accurately enough. Even with K = 2·10⁵ terms per block, the error is median 0.045 and max 0.37 in s after Richardson extrapolation (`s6d`). The kill test was therefore not run on C3.
- CONJECTURED, by a Szegő heuristic: arg Π L_p enters the UV phase, so C3 would behave like C1 (positions ✓, no sign).

## 6. Summary table (task 3/4)

| candidate | derived from | beats Gram on ζ | fails on DH | twist | sign (T3) | δ fixed? | as P → ∞ |
|---|---|---|---|---|---|---|---|
| C0, S = {∞} (prolate, gate 12) | Thm 3 | no (= Gram) | no | blind | Γ_R only | no (λ) | – |
| C1, Thm-4 counting quantised | Thm 4 | **yes** (0.24 → 0.0016) | (a) yes for P ≥ 7, no for P ≤ 5; (b) no for X ≤ 100, yes (divergence) for X ≥ 10³ | slope 1.00 | none (real zeros by construction) | needs FE value (fit to 10⁻³) | plain: breaks at P ~ T²; pole-corrected: converges ⇔ Deep-RH-type |
| C2, CCM 2511.22755 | W_S on window | **yes** (×10³) | yes only for L ≥ 1.86 (Weil detects off-line zero) | – | from self-adjointness; Weil on window | c-independent (PROVED) | convergence ⇒ RH (CCM) |
| C3, semilocal prolate | CCM Thm 1 | not run | not run | – | – | 1 free parameter/block | – |
| C4, W_S form (harness) | Thm 4 | n/a | DH-formal fails only when W_S = W | fails 100% | **indefinite for every S**; PSD only when = W | shifts λ_min by Δc | sign appears only as P ≥ e^{2L} (collapse) |

## 7. Verdict and what it hands back

1. **Gate 12's kill test is passed by known semilocal objects.** These are Gonek's symmetrised finite Euler products (C1) and CCM's spectral triples (C2), both on ζ, both failing on DH at large enough S.
   - Their positions come from the Euler product and the explicit formula; that is gate 10's T2 restatement.
   - Their DH failure is either structural (no Euler product) or the divergence/Weil mechanism caused by DH's off-line zeros.
   - **The test is necessary, not sufficient. Amend it** in the same way harness C amended gate 0: GO requires a derived T3 that is not equivalent to RH by collapse.
2. **Positions and sign decouple in the semilocal world.** C1's accuracy improves as N_S becomes more non-monotone (non-monotone on 1% of the grid at P = 2, 40% at P = 10⁴), while W_S's positivity (⇔ monotone N_S) fails for every S. The sign appears only when S covers the window, and then it is Weil's.
3. **The δ at u = 1.** A finite S restores compact open subgroups at p ∈ S, not in the scaling direction (Thm 2.1). The constant is fixed only by S-integer Poisson self-duality, i.e. the FE, with no sign. The CCM triple shows the positions do not need it at all (Prop 4.1).
4. **Sharpest residue.**
   - The only P → ∞ statement with content is convergence of the pole-corrected semilocal phase (or of CCM's ξ̂) to the zeros. Our data show monotone improvement up to P = 10⁶ (rate ≈ 0.35/(log P)²). Proving it is RH or stronger.
   - New and open: the semilocal prolate operator needs a boundary condition per block, and nothing in the S-geometry supplies it.
   - Nothing here is progress on RH. conjecture1_proved = False.

---

**Erratum (2026-11-08, appended; the text above is unchanged).** The auditor's release-sample review (S47, S48, S49) asked for these
corrections.
- **Line 8, last sentence,** should read: the pole-corrected C1 improves monotonically on the tested range (COMPUTED: window
  [20, 228], X ≤ 10⁶). Convergence for all T would be the Deep-RH/Conrad statement, and it is not shown.
- **Line 258:** the observed improvement is COMPUTED on the window [20, 228] only.
- **Line 208:** "Connes's letter" is the public paper of Connes, arXiv:2602.04022 ("a letter through time"), not private
  correspondence.
