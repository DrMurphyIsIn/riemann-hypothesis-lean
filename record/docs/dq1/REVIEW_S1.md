# REVIEW_S1: bb's review of dive-2 direction S1 (Hurwitz / Laguerre–Pólya transfer)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, nothing was built,
and no S1 script was run. No team file other than this one was written.

**Object.** dq1/S1/memo.md, md5 **5197f92b6c84ef4ce1f98aa7d6929ede** (1229 lines, read to EOF). Items: the lead's review
request 7, items 1–7.

**Outputs inspected (md5).**
- s1_cosh_converse.out c96a338f;
- s1_arb_wave2.out d21ed90b;
- s1_arb_certs.out ace7beb0, s1_arb_certs2.out a180baf1, s1_arb_certs3.out a95c2592;
- s1_polya_homotopy.out and s1_polya_homotopy_chi5.out (summary lines).

**Sources.** I did not re-read Newman–Wu, Lagarias or the other literature at source. For S1's citations I check internal consistency
only. Every lemma below I re-derived by hand.

---

## 0. Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | Lemmas P1, P2: Pólya transfer is impossible for universal LP-preservers | **PASS.** Two small proof notes (N1) |
| 2 | Lemma S (β ≤ ½ + D ⇒ A_h on-line for h > D); h_\* ≤ 3/8 under 7/8; faithfulness; DH's exit | **PASS.** The certified brackets match the outputs. One normalisation fix (N2) |
| 3 | Lemma F, proved without Levin; h_\* = sup β − ½; the ξ(s + g(s)) generalisation | **PASS** for E_h = ξ(s + h): the proof is correct and elementary. The general-g "EXACTLY" needs a stated extra hypothesis (**R1**) |
| 4 | The three-level "no h-side mechanism" argument, and the pair variance law | **PASS with one correction.** Levels (1) and (2) stand as labelled. Level (3)'s "trichotomy … no fourth class" is not exhaustive (**R2**). The conclusion survives through level (2). The variance law is right for the isolated pair, and the measured t_c is honestly reported as configuration-dependent |
| 5 | Lemma H (Pólya homotopy); the ζ scan to 1500; DH's single point | **PASS.** Lemma H is correct. One intermediate claim of O1.2 is false as stated, but its conclusion holds (**R3**). The scan lines match the outputs |
| 6 | Arb Laguerre and Jensen calibrations on DH; Liu–Mao on DH (float) | **PASS.** They match s1_arb_wave2.out. A labelling note (N3) |
| 7 | Lean layer (9 hand-written statements, plus 2 Telperion-emitted ones) | **All TRUE as written.** None is false. Notes in §7 |

**No RH-facing claim. Nothing left the team.**

---

## 1. Lemmas P1 and P2 (PASS)

**P1.**
- For an even real universal factor, m(iz) = φ(z) ∈ LP gives m(u) = c′u^{2j}e^{αu²}∏(1 + u²/z_k²). Each factor is ≥ 1 and
  non-decreasing in |u|, so m is constant or unbounded ✓.
- Φ/Φ\* is bounded and non-constant: it → 1 at ±∞, while Φ(0)/Φ\*(0) = 0.8934/0.1474 ≈ 6.06. My check: the n = 1 term is
  20.63·e^{−π} = 0.8915, and n = 2 adds 0.0019 ✓. So Φ ≠ m·K ✓.
- The thin-base corollary is right: a Gaussian m means H_{−α} ∈ LP, i.e. Λ < 0, which contradicts Rodgers–Tao ✓.

**P2.**
- Pólya–Schur gives φ = c w^m e^{σw}g(w), with g of genus 0, positive coefficients and exponential type 0.
- λ_k → L gives φ(w)e^{−w} → L (Poisson averaging) ✓. That forces σ = 1 and then g bounded, hence constant ✓.

**N1 (non-blocking).**
- (a) P2's proof writes "σ = 1 and g(w) → L/c". It should also say **m = 0**, since c w^m g(w) → L forces it.
- (b) P1 needs no evenness. For any universal factor, |m(u)| = |c||u|^n e^{αu²}∏|1 + iu/z_k|, which is still constant or unbounded.

## 2. Lemma S, faithfulness and DH's exit (PASS; N2)

**The factor inequality.** Pair ρ (a zero of E = ξ(s + h)) with 1 − ρ̄ (a zero of E^# = ξ(s − h), same ordinate). Then
(β − h − σ)² − (β − h − 1 + σ)² = (2σ − 1)(1 + 2h − 2β) = 4pq, with p = σ − ½ and q = ½ + h − β ✓. With Re B\* = 0, |E^#| < |E| on
Re s > ½, so all A_θ are on-line ✓.

**h_\* ≤ 3/8** under the 7/8 input ✓.

**Certificates, from the outputs.**
- **s1_cosh_converse.out.** Count 1 at h = 0 and 0 at h = 2D, with brackets (0.0984, 0.1000], (0.1969, 0.2000], (0.2953, 0.3000] and
  (0.4430, 0.4500]. So h_c/D ∈ (0.984, 1] ✓.
- **s1_arb_wave2 (W3).** D = 0.35: (0.3445, 0.3500] ✓.
- **DH** (s1_arb_certs\*):
  - in the box [0.55, 1.5] × [83, 88], count 1 at h = 0, 0.2, 0.22, 0.24, 0.26, 0.28;
  - in the [0.501, 1.5] box, count 1 at 0.29 and 0 at 0.30 and 0.4;
  - in [0.55, 1.5], count 0 at 0.3 and 0.5;
  - A_{½} has count 0 on [0.55, 2] × [1, 100].
  - So h_c ∈ (0.29, 0.30], i.e. h_c/D ∈ (0.940, 0.973] with D = 0.3085 ✓.
- **Scope note.** "Count 0" certifies no zero with Re s ≥ 0.501 in the box. That is absorption at a resolution of 0.001, not proof that
  the zero is on the line. This is the correct reading for the faithfulness claim.

**N2 (normalisation, should be fixed).** R2.1 and N.1(a) say "the cosh twin of the published Λ_χ ≤ 9/32: h_\* ≤ D against
Λ ≤ D²/2". The two numbers are in different normalisations.
- In s-units (Newman–Wu's Ξ(z) ∝ ξ(½ + iz), the memo's own §1.1), de Bruijn's bound reads t ≤ D²/2. At D = 3/8 that is
  **9/128**.
- The published 9/32 is the standard (Polymath / de Bruijn) Λ, where H₀(z) = ξ(½ + iz/2)/8, the strip half-width is 2D, and
  **Λ ≤ 2D²**. That gives 9/32 at D = 3/8 and the classical ½ at D = ½.
- Say once that h, D and t are in s-units (t = Λ/4). The §N+1 data (t_c against (D² − h²)/2) are internally consistent in those units.
- R1.2's "H_t for t ≥ 0.2" uses the standard units, so label it.

## 3. Lemma F (PASS for ξ(s + h); R1)

**The proof is correct.**
- H∖Z is connected, so |R| = |E^#/E| ≠ 1 there: otherwise R = −e^{2iθ} gives A_θ = 0 off the line.
- By (i), |R| < 1.
- At a zero z of E: if E^#(z) = 0 then every A_θ vanishes at z; otherwise |R| → ∞. Either way there is a contradiction, so Z = ∅ ✓.

No growth class is needed. That is a real simplification over the Hermite–Biehler route.

**Application to E_h.**
- E^#(s) = ξ(s − h), by the FE and reality.
- (i) holds at real σ > ½, because ξ(½ + x) has positive even Taylor coefficients (Φ > 0) ✓.
- So {∀θ: A_{h,θ} on-line} ⇔ {ξ ≠ 0 on Re s > ½ + h}.
- The boundary case β = ½ + h is handled correctly: on the line E^#(s) = conj E(s), so a zero of E there is a zero of every A_θ.
- **h_\*^{family} = sup β − ½ exactly ✓.** This is the θ-family threshold. The single-member A_h threshold is only ≤ it (certified
  0.94–1.0 D), and the memo says so.

**R1 (required, a wording fix).** §1's Generalisation and §2's "trap" say: "with E(s) = ξ(s + g(s)) the family statement is EXACTLY
the zero-freeness of ξ on {s + g(s)}".
- What is proved is: given (i) at one point, family on-line ⇔ (E zero-free on H **and** |E^#| < |E| on H).
- For non-constant g, the second conjunct does not follow from zero-freeness, so "EXACTLY" overstates. For g ≡ h it does follow, by
  Lemma S.
- The trap argument uses only (⇒), which is valid given (i). Its conclusion stands.
- Restate it as "(⇒) for every entire g with (i); ⇔ when also |E^#| < |E| on H".

## 4. The three-level argument (PASS; R2)

- **(1) No large-height regime for a constant shift.** A_h(½ + ix) = Re ξ(½ + h + ix) exactly, and the shift stays h. The structural
  reading is fine.
- **(2) δ-conservation.** It is labelled PROVED-in-structure and HEURISTIC in its constants. That label is right. The HB-trap version
  rests on Lemma F (⇒) and is valid with R1's caveat.
- **(3) R2 (required, a correction). The "trichotomy … no fourth class" is not exhaustive.**
  - Universal factors with α = 0 include infinite products ∏(1 + u²/z_k²) of **order ρ ∈ (1, 2]**, or of order 1 with infinite type,
    since Σz_k^{−2} < ∞ allows z_k ~ k^{1/2+ε}.
  - These are neither finite-exponential-type nor Gaussian. With φ = e^{ψ}, the effective shift at height x is about ψ′(u\*) with
    u\* ≍ log x. That is ~ (log x)^{ρ−1}: unbounded but sub-logarithmic.
  - So the exhaustive statement is a **dichotomy by the induced shift**:
    - bounded shift (finite exponential type, polynomial type included): faithful, with no ease;
    - unbounded shift (everything else, Gaussian the fastest): eventually easy and blind.
  - The intermediate classes fall under (2), so the conclusion "no universal factor both eases and is faithful" survives. Rewrite (3)
    and its F.1 row that way.
  - The shift heuristic is mine: HEURISTIC, the same status as (2).
- **Pair variance law.** E[(w − Y)² − D²] = w² + Var Y − D², with Var Y = h² + 2t ✓. So t_c = (D² − h²)/2 holds for the isolated pair
  only.
  - The measured t_c of 0.59–0.93 × D²/2 at heights up to 10³, and 0.46 at 10⁶ (one planting), is the lossy-t behaviour that
    CE-1 Erratum 1 predicts.
  - It is reported honestly: FLOAT, CERT\* with a heuristic tail, and "law not established".

## 5. Lemma H (PASS; R3)

**Lemma H is correct.**
- The real zeros of H_t are the level set ρ = 1 − 1/t.
- A collision needs H_t = H_t′ = 0, i.e. ρ′(x_c) = 0 with ρ(x_c) ≤ 0, at t_c = 1/(1 − ρ(x_c)).
- Generic caveats: simple zeros, no common zeros of Ξ and Ξ\*, and the counting condition at ∞. All are noted.

**Scan lines** match the outputs:
- ζ: 138 against 138 sign changes on (0, 300], 0 negative critical points;
- χ₅: 54 against 54, 0 negative critical points;
- DH: 52 against 54, one negative critical point at x = 85.68, ρ = −0.18388, t_c = 0.84468 ✓.

The scan is float with a 0.02 grid, as labelled.

**R3 (required, a correction in O1.2).** The claim "under (NC), each interval between consecutive zeros of Ξ\* contains at most one
zero of Ξ" is **false as stated**.
- Counter-pattern, consistent with (NC): on (p₁, p₂), ρ → −∞ at both poles, with a positive bump between two zeros z₁ < z₂. The
  components of {ρ < 0} are (p₁, z₁) and (z₂, p₂), each monotone, with no critical point where ρ < 0.
- The correct statement: under (NC), each component of {ρ < 0} has exactly one pole end and one zero end. A component with two
  zero ends, or two pole ends, would contain a critical point with ρ < 0.
- So the zeros of Ξ and Ξ\* **pair off adjacently**, and |N_Ξ(x) − N_Ξ\*(x)| ≤ 1 still follows. "An interval with none has ρ > 0" is
  right.
- The obstruction O1.2 therefore stands with this corrected argument. N_Ξ\* = θ/π + O(1) I re-derived from Ξ\* = 8π² Re K_{9/4+ix/2}(2π)
  and K_ν(a) ~ ½Γ(ν)(a/2)^{−ν}. N_Ξ = θ/π + 1 + S, and S is unbounded (Selberg, FROM MEMORY).
- Notably, it is an **unconditional** reason that (NC) must fail somewhere.

## 6. DH calibrations (PASS; N3)

From s1_arb_wave2.out:
- ζ's degree-2 Turán quantity is −1.5227362 ± 3.4e−8 and its degree-3 discriminant is −19.756488. Both are CERTIFIED < 0, so both
  have non-real roots.
- DH's degree-2 quantity is +0.0079918831, so real roots. Its degree-3 discriminant is −0.00074712734, so non-real roots ✓.
- Pointwise Laguerre: DH is CERTIFIED negative at the 11 points of [85.45, 85.95], e.g. −7.7098e−57 at 85.6. For ξ there are 0
  negative and 0 undecided points on [85, 88] ✓.
- Liu–Mao on DH is FLOAT, as labelled.

**N3.**
- Like h_c, the Laguerre failure is **positional**: it is seen at the known zero's location. It detects; it does not exclude.
  "WORKS locally" is the right label, and the F.1 row might say "positional".
- The F.1 row C2/O2.1 says "CERT at γ = 60". The certificates exist for β = 1.6 (count 1) and β = 1.15 (count 0). β = 0.85 at γ = 60
  is float (§2.2).

## 7. The Lean layer: all true as written

| statement | check |
|---|---|
| `lagarias_factor_strict` | The difference is 4(σ−½)(½+h−β) > 0. TRUE, and the hint should let nlinarith close it |
| `hb_zero_on_line` | TRUE (no differentiability needed). Case Re s > ½: \|E s\| = \|E(1−s̄)\| < \|E s\|, a contradiction. Case Re s < ½: apply hE at 1 − s̄ |
| `family_online_implies_zero_free` | TRUE (Lemma F, ⇒). hlt forces E ≢ 0 |
| `universal_profile_bounded` | TRUE (each factor is ≥ 1; α > 0 or a factor makes it unbounded) |
| `multiplier_limit_const` | TRUE. σ > 1 gives λ_k ≥ g₀σ^k; σ ∈ (0, 1) gives λ_k ≤ C k^N σ^k → 0; σ = 0 gives λ_k = 0 for k > N; σ = 1 forces g_j = 0 for j ≥ 1. ℕ-subtraction is harmless because C(k, j) = 0 for j > k |
| `jensen_deg2_pos` | TRUE: l2·(…) = (l2x + l1)² + (l0l2 − l1²) |
| `cosh_quadratic_model`, `cosh_heat_quadratic`, `pair_variance_law` | TRUE ring identities |
| Telperion-emitted `lagariasshiftfactor` (0 ≤ 4pq) and `jensendeg2turan` (0 ≤ d + (b + cx)² on the orthant) | TRUE on the orthant |

Unlike P1's T6 and T9, none is false. The analytic content (the Hadamard product, the explicit kernels) is not formalised, as the
memo says.

## 8. Not checked

- The literature was not re-read at source: Newman–Wu, Lagarias, KKS, Suzuki, Liu–Mao, Murahara–Onozuka, Tomita and Shi.
- The float scans (s1_two_param, the homotopy beyond the summary lines, the Weng sweeps) and the CERT\* heat brackets were not re-run.
- C3's damped-measure heuristic and N.3's pairing proposal for X0 were not checked.

The R1.1 homotopy scan (§G) will come as a delta.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
