# RK-3 track S: settling RK-2's O(1) race (comparison theorem, the 𝒟_0 detection floor, a certified barrier)

Agent S, 2026-11-06. Same-session AI work. Reviewed by bb: PASS (CONFIRMED), REVIEW_RK3_S d59277fa → 6fdf94db (status line updated by the lead). AI review, NOT an operator read-back. **conjecture1_proved = False.
Nothing here is progress on RH or on GRH, and nothing here excludes any zero.**

Binding: rk3/RULES.md; rk3/PLAN.md c3709403 §1 S and §4 (KT-RK3, IN FORCE); S/PREREG_LEAD.md 54cc4eb5 (not edited);
**PREREG.md 1a001fa3** (16:59:32; md5 sent to the lead before any proof write-up or deciding run);
**PREREG_AMEND.md 830b60a6** (17:18:10; post-observation and disclosed; md5 sent before the F4′ run).
**Revision 3** applies bb's REVIEW_RK3_S d59277fa (PASS, CONFIRMED). R-1 withdraws S-A3's midpoint claim; extremality over
ε ∈ {−1, 0, 1} is now reported from bb's post-review run. R-2 replaces "the primes only consume positivity". The nits add the
density remark, the super-Siegel scope of 1.48, V1 as a MISS and the float-rounding remark. No number changed. The pre-edit copy
is MEMO_52977570.md.
**Revision 2 (after the report).** It applies bb's RK-3 note (a3a419fb, relayed by the lead): A1 is no longer cited as evidence
for the comparison theorem; it is used as a check only, and the new §1.1 explains A1's L = 1 vs L = 2 margin reversal (COMPUTED).
Scoring is now against KT-RK3 IN FORCE (PLAN c3709403). No earlier number changed. The pre-edit copy is MEMO_f163de10.md.
Inputs, read to EOF: rk2/A/MEMO.md 8195263e + REVIEW_RK2_A0; rk2/A/a1/MEMO.md e3228dd4 + REVIEW_A1_FINAL + REVIEW_A1_STOP;
rk2/B/MEMO.md fad25f25 + REVIEW_RK2_B; CORE.md 066f9c35 (v18.4). rk1/rk2 scripts copied unedited to S/copies/ (ORIGIN_MD5.txt).

Labels: PROVED (argued here, unaudited) · CITED-RECORD (file:line) · CERTIFIED (python-flint 0.9.0 Arb, both ends of every
inequality) · COMPUTED (float Ritz / Arb midpoints, uncertified) · FROM MEMORY (never load-bearing).

Notation as rk2/A §1. ℓ = log|D|; V_L; R_c = pole + arch − P^c; Φ_c := R_c − ℓ‖·‖² (D-free); the member c is indefinite on
V_{L′}, L′ > L, iff ℓ < G_c(L) := −inf_{V_L} Φ_c/‖g‖². C = class of rk2/A; box B = {0 ≤ c ≤ 2Λ}. O_η(g) = ∫g sinh(ηv),
E_η(g) = ∫g cosh(ηv), O = O_{1/2}, E = E_{1/2}, s_η = sinh(ηv)·1_[−L,L], C_g(t) = ∫g(v)ḡ(v+t)dv.
arch_0 := arch − ℓ‖·‖² = κ₀‖·‖² + D(·), with κ₀ = −7.60277 and D ≥ 0 (Lemma A.0 below). pair_η(g) := ĥ(iη) + ĥ(−iη) =
2(|E_η(g_e)|² − |O_η(g_o)|²) is the contribution of the real pair ½ ± η.

---

## 0. One screen

1. **Verdict: a CERTIFIED barrier relative to a stated detector family. NO OVERLAP anywhere, so the STOP rule never fired.**
   - Let 𝒟_0 be every detector whose certificate has Theorem D's form (§2.1); Theorem D and D′ are members.
   - **Theorem B0 (PROVED + CERTIFIED).** For every ℓ ∈ [11.5467, 2995.455) and every η ∈ (0, ½): a 𝒟_0 detector can fire only
     on windows where some class-C member is already indefinite. Hence no class-uniform certification law can ever overlap any
     𝒟_0 detector there.
   - Below ℓ = 11.55 the same holds at COMPUTED (Ritz) level on [7.60, 11.55). For ℓ < 7.60 the theorem does not apply.
   - So the race is decided: on this range these window methods cannot reach Siegel zeros. It is a barrier theorem, not a candidate.
2. **(a) Comparison theorem (PROVED).**
   - **Theorem S-A1.** For combs 0 ≤ c ≤ c′ and every g: R♭_c(g) ≥ R♭_{c′}(|g|), where R♭ is the pole-free form. The archimedean
     term is a Markov (Beurling–Deny) form, and the prime kernel is entrywise ≥ 0.
     - Hence λ_min(R♭_c) is antitone in c on B.
     - So all-split (2Λ) is exactly extremal for R♭ over B ⊃ C.
   - **Where it fails (S-A2).**
     - The forms are NOT ordered. CERTIFIED counterexample: inert ≤ split, yet at L = 2, g = sinh(v/2):
       R_inert(g) − R_split(g) = P^split(g) − P^inert(g) = −16.2493 + 1.9831 < 0.
     - With the pole, the |g| step fails exactly by pole(|g|) − pole(g) ∈ [0, 2 pole(|g|)].
   - **Extremality for the full form (S-A3, COMPUTED).** Over random patterns and greedy local search in C at L ∈ {1, 1.5, …, 4},
     no pattern beats all-split. My search tried only ε_p = ±1. bb's post-review greedy run over ε ∈ {−1, 0, 1} (REVIEW_RK3_S
     d59277fa) also found nothing beating all-split. (The rev-2 "ramified = midpoint" argument was false, bb R-1; withdrawn.)
   - **The sharp ceiling.**
     - Ritz G_split(L) beats A0's cosh witnesses by only 0.0006% (L = 6) to 1.5% (L = 1), so A0's witnesses were near-optimal.
     - The CERTIFIED Ritz witnesses pin L_ceil(ℓ) from above; Ritz convergence (COMPUTED) is about 10⁻³.
     - L_ceil − log ℓ = −0.262, −0.076, −0.026 at ℓ = 10, 100, 400. So c_ceil → 1.
   - **A1 check (a check only, not evidence).** The p_ni ≥ 47 records sit 0.46–0.72 beyond the sharp ceiling; A0's grid gave
     0.25–0.625.
   - **A1's margin reversal is explained (§1.1).** Ritz margins have records ahead in 7/7 pairs at L = 1 and contrasts ahead in 5/7
     at L = 2. The records bind in the odd sector, where S-A2's failure mode applies (odd C_g < 0 inside the window from 2L ≳ 1.5).
   - **B check.** The Ritz all-inert crossing is 2.13760 at ℓ = log 403 and 2.14584 at log 427. Both lie inside B's certified
     brackets, within 7·10⁻⁴ of B's witnesses.
3. **(b) Detection.**
   - **Theorem X̃ (PROVED; values CERTIFIED): a floor for all of 𝒟_0.** Assume ℓ ≥ 7.60277. A 𝒟_0 detector fires on V_L only if
     ℓ < X̃_η(L) := 7.60277 + 2⟨s_η, (I − θT)^{−1}s_η⟩. Here T averages compressed shifts by t* ∈ 2L − [τ−1, τ+1] and θ < 1.
     - The extra 1/(1 − θT) comes from a dual certificate: any majorant F ≥ 0 with F̂ ≥ |ĝ|² has F(0) ≥ ‖g‖² − C_g(t*).
     - In Siegel form the floor is **κ_* := 2(sinh L − L)/(X̃ − 7.60277) ∈ [1.270, 1.315]** on L ∈ [2.25, 8], uniform in η.
       It is 1.308 at L = 8.
   - **Theorem D♮ (PROVED; constants CERTIFIED): a sharper super-Siegel detector.** It uses the majorant F = C_g + κ·tri_W with
     g = sinh(v/2).
     - For ½ − η ≤ 10⁻¹², c_♮ ≤ 1.48–1.66 on L ∈ [5, 8].
     - For ½ − η ≤ 10⁻⁶, c_♮ ≤ 1.67–1.69.
     - Theorem D's constant is about 2.1 in the same normalisation (§2.4).
   - **The 𝒟_0-sharp Siegel constant** therefore lies in [1.27–1.31, 1.48] (L ∈ [5, 8]; the upper end only for ½ − η ≤ 10⁻¹²;
     for general η the upper end is Theorem D's ≈ 2.1), against c_ceil ≈ 0.99. The margin in L
     is ≥ log(1.27/1.01) ≈ 0.23, and about 0.27 at L = 8.
4. **(c) The race (Theorem B0).**
   - It is a cover: X_j ≤ G_{j−1} on L_j = j/16, j = 36…128.
   - G_j are certified witnesses: Ritz cells for L ≤ 3.875, A0 cosh witnesses above.
   - X_j is X̃ certified uniformly in η, using an η-grid with a Lipschitz step plus the crude bound below η_c.
   - Minimum ratio G_{j−1}/X_j = 1.0086 at L = 2.25. Maximum 1.331.
   - **H-BC (class-aware, window-local detectors 𝒟_C^loc; PROVED reduction, COMPUTED check).** Such a detector cannot fire
     wherever every class member and the even "de-planted" inert form R_inert − 2|E_η|² are PSD. The latter holds below the
     ceiling for L ∈ [1.75, 6] (Ritz).
5. **Controls.**
   - V1 **MISS as registered** (tolerance ≤ 10⁻²⁰; bb N-2). The two evaluations agree within 5·10⁻¹³, the certified radius from
     the float-autocorrelation bound. This is harmless next to the minimum cover margin of 0.86%. It also caught a bug in the CHECK's own tail term; the evaluator itself was correct.
   - V2 PASS: A0's witness values reproduced to all printed digits at 132 grid points.
   - P4 (B) PASS. P5 (A1) PASS, 0/48 violations.
   - P11 PASS 22/22: Theorem D's law always satisfies ℓ < X̃(L_det).
   - P10 FC4 band as registered: MISS (its class-uniform upper end is vacuous; AMEND).
   - F4′ (AMEND): the theorem checks pass 17/17. The calibration places planted crossings inside [L_X̃, L_det] in 15/17 cells.
     The 2 misses are 1 of the 6 new fields (2 cells): the most inert-heavy record (−585811843), where the planted object crosses
     before any 𝒟_0 certificate can.
6. **Cost:** < 0.1 CPU-h of 4. Peak 4 workers. Outputs 2.6 MB. Disk 45 GB free. No process left running.

---

## 1. (a) The comparison theorem

**Lemma A.0 (Dirichlet form; PROVED from CITED-RECORD).**
- **The formula.** rk2/A §1 (MEMO 8195263e :106–112; V1-validated there) gives
  arch_0(g) = κ₀C(0) + 2∫_0^∞ (C(0) − Re C_g(t)) k(t) dt, with k(t) = 1/(2 sinh(t/2)) and C_g ≡ 0 beyond 2L. The tail
  ∫_{2L}^∞ is A0's −2C(0) log tanh(L/2). It holds for complex g by the same Gauss formula, with Re.
- **The form.** For g ∈ L²(ℝ) extended by 0, ∫|g(v+t) − g(v)|² dv = 2C(0) − 2Re C_g(t). Hence
  arch_0(g) = κ₀‖g‖² + D(g), with D(g) := ½∬_{ℝ²}|g(u) − g(w)|² k(u − w) du dw ≥ 0.
- **Markov property.** ||g(u)| − |g(w)|| ≤ |g(u) − g(w)|, so D(|g|) ≤ D(g).

**Theorem S-A1 (PROVED).** Let 0 ≤ c ≤ c′ on prime powers (any combs, not only C), and g ∈ L²[−L, L]. Then
R♭_c(g) ≥ R♭_{c′}(|g|), where R♭ := R − pole.
- *Proof.*
  - P^c(g) = Σ c(n)n^{−1/2}·2Re C_g(log n).
  - |C_g(t)| ≤ C_{|g|}(t), and C_{|g|} ≥ 0. So P^c(g) ≤ P^c(|g|) ≤ P^{c′}(|g|).
  - With Lemma A.0 and ‖|g|‖ = ‖g‖: R♭_c(g) = ℓ‖g‖² + κ₀‖g‖² + D(g) − P^c(g) ≥ R♭_{c′}(|g|). ∎
- *Corollary.* inf R♭_c/‖g‖² ≥ inf R♭_{c′}/‖g‖². Over the box B, the all-split comb 2Λ minimises the pole-free form, with a
  nonnegative minimising sequence. Density: |g| is Lipschitz (BV), not in V_L, but the inf over V_L equals the inf over the form
  domain (BV functions in L²[−L, L]) by the density step (CITED-RECORD W1C 2.2 / rk2/A :103–104). So the Corollary holds for
  inf over V_L. (bb, RK-3 review a3a419fb: A1's windows measure pipeline reach and are NOT evidence for this; the
  theorem stands on its proof alone. A1 is used only as a check, §1.1.)

**Proposition S-A2 (exactly where it fails; PROVED, example CERTIFIED).**
1. **Not as forms.** R_c − R_{c′} = P^{c′−c}, and that is not PSD.
   - Example: c = inert ≤ c′ = split, L = 2, g = sinh(v/2)·1_[−2,2]. A0's Arb evaluator (copied) gives
     P^split(g) = [−16.249291150…] and P^inert(g) = [−1.983094045…].
   - So R_inert(g) − R_split(g) = P^split(g) − P^inert(g) < 0, although inert ≤ split. (scratch/t3.py output.)
   - Cause: odd g has C_g(t) < 0 for t ≳ 1.5 < L, and the large-n primes sit there.
2. **The pole.** pole(g) = 2Re[ĝ(i/2)·conj ĝ(−i/2)], and |pole(g)| ≤ pole(|g|). The |g| step therefore gives only
   R_c(g) ≥ R_{c′}(|g|) − [pole(|g|) − pole(g)], where the bracket lies in [0, 2 pole(|g|)].
   - The bracket vanishes iff g has constant phase.
   - What survives per sector: even sector R_c(g) ≥ R♭_{2Λ}(|g|); odd sector R_c(g) ≥ R♭_{2Λ}(|g|) − 2|O(g)|².
   - These bounds are true but not sharp: Theorem C's F ≈ 3e^L is their Schur version.
3. **A side fact (COMPUTED).** The odd sector of the all-split member is asymptotically PSD: Ritz G_split,odd → 0⁻ (−0.0057,
   −0.0016, −0.0005 at h = 1/50, 1/100, 1/200, L = 2).
   - Its near-null vectors oscillate at the log 2 scale, where P^split cancels arch_0. This is the explicit formula of a
     ζ²-type object.
   - So the ceiling is set by the split member's EVEN sector (the over-cancelled pole; CORE (Derived sign lost)(ii)) and by
     the inert member's odd sector, never by split-odd.

**S-A3 (extremality for the full form; COMPUTED test only).**
- *Withdrawn (bb R-1).* Rev 2 claimed "the ramified pattern is the midpoint of split and inert at p, so ε_p ∈ {±1} suffices".
  This is FALSE at even powers: split and inert both give 2 log p there, ramified gives log p. Concavity of λ_min in c
  (which is true: λ_min is an infimum of affine functions) therefore does not exclude ε_p = 0, and my search never tried it.
- *COMPUTED, post-review (bb, REVIEW_RK3_S d59277fa).* Greedy search over ε ∈ {−1, 0, +1} on the first 40 primes, from the split
  start, both sectors, h = 1/32, L ∈ {1, 1.5, 2, 2.5, 3, 4}: no pattern beats all-split (excess 0). The best single ramified
  prime sits 0.03–0.46 below split. This is bb's run; I did not rerun it.
- *COMPUTED (out/ceiling.out C1b, ε_p ∈ {±1} only).* At L = 1.0, 1.5, …, 4.0 (cells h = 1/32), the following never exceeded G_split:
  - 40 random ±1 patterns;
  - greedy local search, flipping single primes (≤ 60 smallest primes, ≤ 4 sweeps), started from both split and inert.
- PREREG P3 (extremal, P = 0.6): **HIT** at COMPUTED level (both searches). A proof that all-split is extremal for the full form
  is OPEN. Theorem B0 does not use extremality (bb): it needs only all-split ∈ C plus certified lower bounds on G_split.

**The sharp ceiling (COMPUTED Ritz; certified witnesses in §3).** Cells: h = 1/64; the h/2 check agrees to ≤ 2·10⁻³.

| L | G_split,even (Ritz) | A0 witness | G_inert,odd (Ritz) | G/e^L |
|---|---|---|---|---|
| 1 | 3.3556 | 3.3055 | 1.7266 | 1.234 |
| 2 | 9.7058 | 9.6769 | 5.1172 | 1.313 |
| 3 | 24.2543 | 24.2172 | 16.3120 | 1.208 |
| 4 | 60.8285 | 60.8085 | 49.1809 | 1.114 |
| 5 | 156.6909 | 156.6750 | 141.2309 | 1.056 |
| 6 | 413.8521 | 413.8498 | 394.3827 | 1.026 |
| 8 (cert, A0 family) | 2995.455 | 2995.455 | 2968.03 | 1.0049 |

- **Continuous ceiling (out/small.out).** L_ceil(ℓ) = 2.0404, 2.7930, 3.7930, 4.5293 and 5.9653 at ℓ = 10, 20, 50, 100 and
  400. So c_O = L_ceil − log ℓ is −0.262 → −0.026, and e^{L_ceil} ≈ ℓ/c with c ↓ 1.
- **Against A0's grid ceiling.** A0's grid L_ceil exceeds the continuous one by δ ∈ [0.020, 0.238] (48 A1 fields).
- **PREREG scoring.** P1 (G^Ritz/e^L at L = 4 in [1.12, 1.35]): **MISS** at 1.114. P2 (δ ∈ [0, 0.2]): **MISS** (max 0.238; a
  grid effect).
- **A1 records (p_ni ≥ 47).** L_K − L_ceil^Ritz ∈ [0.461, 0.722], against A0's 0.25–0.625. This is consistent with
  Corollary O′, since every such window has e^{2L_K} > p_ni.
- **B check (out/ceiling.out C2).**
  - D = −403: Ritz all-inert crossing 2.137602 ∈ (2.088282, 2.138282]. G_inert(2.088282) = 5.669 < ℓ, consistent with B's
    certified positivity. G_inert(2.138282) = 6.0037 > ℓ.
  - D = −427: crossing 2.145838 ∈ (2.096094, 2.146094].
  - P4 **HIT**. B's W1 witnesses are within 7·10⁻⁴ of sharp.
- **A1 check (C3).** For all 48 large-ℓ A1 fields, the field's own Ritz G_{c_D}(L_K) ≤ ℓ at its certified window, with minimum
  margin 1.19 (D = −3163). P5 **HIT**: no float witness came near 0, so nothing needed certifying.

### 1.1 A1's margin reversal (bb a3a419fb): what the comparison theorem does and does not explain (COMPUTED check)

bb's point: A1's certified margins reverse between L = 1 (records ahead) and L = 2 (contrasts ahead at certified strength), so
"fewer split primes ⇒ larger form" is not a fact on record. It is false for the full form, and Theorem S-A1 does not claim it.
- **Sharp margins reproduce the reversal.** Ritz margins ℓ − G_{c_D}(L), h = 1/64, for 7 A1 pairs:
  - L = 1: R > C in 7/7.
  - L = 2: C > R in 5/7 (−35230603, −80149435, −96295483, −585811843, −77683). R > C remains for −2404147 and −261627.
  - So the reversal is a property of the forms, not only of A1's shift-fallback floors.
- **Which sector binds.**
  - The records' binding sector is ODD at both L (6/7 at L = 1, 7/7 at L = 2).
  - The contrasts' binding sector is EVEN at L = 1 (7/7) and mostly even at L = 2 (6/7).
- **Explanation (PROVED mechanism; COMPUTED magnitudes).** The reversal is exactly S-A2's failure mode, not S-A1's ordering.
  - S-A1 orders the POLE-FREE forms only.
  - In the odd sector the pole is −2|O|². An odd witness has C_g(t) < 0 for t ≳ 1.5, which lies inside the window once 2L > 1.5.
  - The split primes with log n in that range then RAISE the form. Removing them, as the inert-heavy records do, lowers it
    (S-A2(1): P^split(g) − P^inert(g) = −14.27 at L = 2).
  - At L = 1 (log n ≤ 2, so n ≤ 7) almost no prime lands where C_g < 0. The comb-monotone direction of S-A1 dominates, and
    records lead.
  - At L = 2 the records sit at the all-inert odd witness (A1 T1-O). The contrasts' extra split primes help their odd sector, and
    their binding sector stays even, away from the inert odd pole loss.
- **Status.** This is an explanation consistent with the theorems, not a theorem: no statement "records lead iff 2L < t₀" is
  proved. A1's data enter only as this check.

## 2. (b) Detection

### 2.1 The family 𝒟_0 (definition)
- **The certificate.** A 𝒟_0 detector for a real zero ½ + η of L(s, χ_D) proves R_K(g) < 0 for some g ∈ V_L through
  B(g, F) := pair_η(g) + pole_F + arch_F − (F̂(iη) + F̂(−iη)) < 0.
- **Conditions on F.** F is even with F ≥ 0 on ℝ, F̂ ≥ |ĝ|² on ℝ, and the explicit formula is valid for F (∫F cosh(t/2) < ∞).
- **Inputs (PROVED, as rk2/A D1–D3).**
  - The explicit formula for F.
  - Λ_K ≥ 0, so primes_F ≥ 0 is dropped.
  - (Iso_K), so Σ_on F̂(γ) ≥ Σ_on|ĝ(γ)|².
  - Other real pairs: their F̂(iη′) ≥ 0 terms are dropped, and their g-terms −2|O_{η′}(g_o)|² + 2|E_{η′}(g_e)|² are absorbed as
    in Theorem D.
- **Members.**
  - Theorem D: F Poisson, F̂ = K/(u² + a²), Ξ̄ = pole_F + arch_F per unit, the 1/(a ∓ η) terms = F̂(±iη).
  - Theorem D′: it adds nonnegative far-field terms.
  - D♮ (§2.3).

### 2.2 Theorem X̃ (the 𝒟_0 floor; PROVED, values CERTIFIED)
- **Statement.** Let ℓ ≥ 7.60277, L > 0, η ∈ (0, ½), θ ∈ [0, 1), t_j ∈ (0, 2L) and w_j ≥ 0 with Σw_j ≤ 1. Put
  T := Σ_j w_j·½(S_{t_j} + S_{−t_j}) compressed to L²[−L, L]. If some 𝒟_0 detector fires on V_L, then
  ℓ < X̃_η(L) := 7.60277 + 2⟨s_η, (I − θT)^{−1}s_η⟩.
- **Proof.**
  1. pole_F − F̂(iη) − F̂(−iη) = 2∫F(cosh(t/2) − cosh(ηt)) ≥ 0, since F ≥ 0 and η < ½.
  2. **Ω is monotone** (Lemma C2, CITED-RECORD rk1 :215): Ω(u) ≥ Ω(0) = ℓ − 7.60277 ≥ 0. With F̂ − |ĝ|² ≥ 0 this gives
     arch_F ≥ arch(g) + Ω(0)·m, with m := F(0) − ‖g‖².
  3. **Dual certificate.** F(0) − F(t) = (1/2π)∫F̂(1 − cos ut) ≥ (1/2π)∫|ĝ|²(1 − cos ut) = ‖g‖² − Re C_g(t).
     - F(t) ≥ 0, so m ≥ −Re C_g(t_j) for every j, and m ≥ 0.
     - Hence m ≥ θΣw_j(−Re C_g(t_j)).
  4. **Collect terms.** By Lemma A.0, arch_0(g) ≥ −7.60277‖g‖². So
     B ≥ pair_η(g) + (ℓ − 7.60277)⟨(I − θT)g, g⟩.
  5. **Reduce to the odd part.** C_g = C_{g_e} + C_{g_o} (the cross terms cancel by parity), and I − θT ≥ (1 − θ)I > 0. So
     B < 0 forces (ℓ − 7.60277)⟨(I − θT)g_o, g_o⟩ < 2|⟨s_η, g_o⟩|² ≤ 2⟨s_η, (I − θT)^{−1}s_η⟩·⟨(I − θT)g_o, g_o⟩. ∎
- **Crude case θ = 0.** X̄_η(L) = 7.60277 + 2C_η(0, L), which increases in η and is ≤ 2(sinh L − L) + 7.60277.
- **Monotone in L.** For g ∈ V_L ⊂ V_{L_j}, the L_j-parameters apply. So "ℓ ≥ X̃(L_j)" excludes 𝒟_0 detection on every
  V_L with L ≤ L_j.

**Certification (s_arb.Q_bound).**
- **Cells.** h = 1/32 and t_j = k_j h. Shifts by whole cells keep both the cell space P and its complement (cell-mean-zero
  functions) invariant, so M = I − θT commutes with P.
- **Cell part.** b′M^{−1}b = 2b′y − y′My + r′M^{−1}r, with y a float solve, r = b − My in Arb, and r′M^{−1}r ≤ |r|²/(1 − θ).
- **Complement.** The part orthogonal to cells is ≤ ‖s − Ps‖²/(1 − θ) in Arb.
- **Uniformity in η.** Walk an η-grid down from ½. On each step:
  - ‖M^{−1/2}s_{η′}‖ ≤ ‖M^{−1/2}s_η‖ + (η − η′)‖v cosh(ηv)‖/√(1 − θ);
  - the walk stops at η_c where X̄_{η_c} ≤ the running maximum, and X̄ is monotone in η.
- **Numbers (out/barrier.out).**
  - κ_* = 2(sinh L − L)/(X − 7.60277) runs 1.270 (L = 2.25) → 1.315 (L ≈ 3.4) → 1.308 (L = 8).
  - η_c ≈ 0.453–0.481.
  - Parameters: θ ∈ {0.98, 0.99}, τ ∈ {1, 1.5, 2}.
  - P6 (κ_* ∈ [1.05, 1.5] at L = 8; > 1.005 for L ≥ 3): **HIT** (1.308).
- **COMPUTED refinement.** Keeping D (out/small.out) lowers the floor further: X^D(2) = 6.42 against X̃ = 10.19. Converged:
  6.4218 / 6.4233 / 6.4239 / 6.4241 at h = 1/32 … 1/256.

### 2.3 Theorem D♮ (a sharper detector for super-Siegel zeros; PROVED, constants CERTIFIED)
- **Construction.** g = s_{1/2} and F = C_g + κ·tri_W, with tri_W = (1 − |t|/W)^+ = W^{−1}C_{1_[0,W]}, W > 2L.
  - κ ≥ sup_{[0,2L]}(−C_g)/tri_W. It is CERTIFIED on 4000 Arb cells, so F ≥ 0.
  - F̂ = |ĝ|² + κW sinc² ≥ |ĝ|².
- **The bound.** In the chain of §2.1, the C_g part of −F̂(±iη) cancels the target 2O_η(g)². What is left is
  B = −2O(g)² + arch_ℓ(g) + arch_ℓ(κ tri_W) + 4κ[(cosh(W/2) − 1)/(W/4) − (cosh(ηW) − 1)/(η²W)].
  - The target zero acts as an ANTI-POLE: detection is governed by the odd pole term −2O², up to majorant costs.
- **The law.** D♮ fires for ℓ < ℓ_♮ = [2C(0)² − arch_0(g) − κ a_W − mis]/(C(0) + κ). The theorem's hypotheses are (Iso_K),
  Λ_K ≥ 0 and ½ − η ≤ δ.
- **Certified constants** (out/det.out; best W per row; rows with ℓ_♮ < 7.6 are vacuous; that reporting fix is in the AMEND):

| L | c_♮ (δ = 10⁻⁶) | c_♮ (δ = 10⁻¹²) | κ/‖g‖² at the best W |
|---|---|---|---|
| 4 | 1.675 (W = 6L) | 1.603 (W = 8L) | 0.48–0.52 |
| 5 | 1.687 (W = 4L) | 1.511 (W = 8L) | 0.48 |
| 6 | 1.665 (W = 4L) | 1.485 (W = 8L) | 0.47 |
| 7 | 1.668 (W = 4L) | 1.484 (W = 8L) | 0.47 |
| 8 | 1.687 (W = 4L) | 1.525 (W = 6L) | 0.52 |

- **Scoring.** P8 (c_♮ ∈ [1.2, 1.7] at L ∈ [5, 8]): **HIT**.
- **Scope.** δ = 10⁻¹² is far smaller than any Siegel zero at ℓ ≤ 55 can be (FROM MEMORY: 1 − β ≫ |D|^{−1/2}(log|D|)^{−2}). D♮ is
  a constant check on the 𝒟_0 optimum, not a usable detector at small conductors.
- **The bracket.** In Siegel normalisation, and only under D♮'s hypothesis ½ − η ≤ 10⁻¹² (super-Siegel), the 𝒟_0-sharp
  constant lies in [κ_* ≈ 1.31, c_♮ ≈ 1.48]. For general η the best member on record is Theorem D (≈ 2.1), so the bracket is
  [κ_*, ≈ 2.1]. The LP heuristic (one
  dual delta, g = sinh) gives 1 + 1/e = 1.368 (COMPUTED reasoning, §6 item 5).

### 2.4 Theorem D relative to the bracket (P11) and FC4
- **P11 (CERTIFIED, 22/22 PASS).** At every a0_det cell with ℓ ≥ 7.6, ℓ < X̃_η(L_det) holds, with ratio 1.57–5.08.
  - Theorem D in Siegel normalisation is about 2.1 (ℓ = 1000, η = 0.499: 2(sinh L − L)/(ℓ − 7.6) = 2.13).
- **P10 (registered band): MISS.**
  - The registered upper end was "sup over C of R_c(g_η) < 2C_η(0)²". It never holds below 1.001·L_det in any of the 19 A0 cells.
  - A sup over formal patterns ignores the zero-side input that Theorem D uses, so it cannot certify. This is an ill-posed band,
    not a derivation error.
  - The lower end (Theorem C plus Cauchy–Schwarz) held in the 5 cells where it is non-vacuous (ℓ ≥ 7.6).
- **F4′ (PREREG_AMEND; out/fc4b.out).**
  - **Theorem checks 17/17 PASS:** L_pl ≤ L_det^pl, and ℓ < X̃(L_det^pl).
  - **Calibration 15/17** (predicted ≥ 80%: HIT). The planted crossing lies in the certified 𝒟_0 bracket
    [L_X̃(ℓ, η), L_det^pl]. Examples:
    - D = −100000007, η = 0.45: [3.25, 5.00] ∋ 3.46;
    - D = −2404147, η = 0.49: [2.72, 4.45] ∋ 2.87.
  - **The 2 exceptions** (1 of the 6 new fields, 2 cells) are D = −585811843 (p_ni = 109): L_pl = 3.261 < 3.375 at η = 0.45, and 3.006 < 3.156 at η = 0.49.
    - The most inert-heavy record already sits near the inert ceiling. The planted pair tips it over before any 𝒟_0 certificate
      could prove it.
    - This is a finding, not an error, since crossings are not detector thresholds.
  - **A0's 14 cells with ℓ < 7.6** are outside Theorem X̃'s range (Ω(0) < 0). OPEN.

## 3. (c) The race: Theorem B0 (PROVED + CERTIFIED)

**Theorem B0.** Let ℓ ∈ [11.54667, 2995.45528), let η ∈ (0, ½), and suppose a 𝒟_0 detector certifies R_K(g) < 0 with
g ∈ V_L. Then ℓ < G_split(L), so the all-split member of C is indefinite on V_{L′} for every L′ > L. Hence no certification law
valid on all of C certifies V_{L′} for L′ > L: **no overlap.**
- *Proof (cover).*
  - **Grid.** Take L_j = j/16, j = 36…128. G_j ≤ G_split(L_j) are CERTIFIED witnesses:
    - Ritz cell vectors, Rayleigh quotients in Arb (s_arb.rayleigh_arb), for L ≤ 3.875;
    - A0's cosh(ηv)/sinh(ηv) families (copied evaluator; V2 exact) above.
  - **Detection side.** X_j ≥ sup_η X̃_η(L_j) (§2.2).
  - **Cover condition.** X_j ≤ G_{j−1} for every j ≥ 36 (out/barrier.out).
  - **The argument.** For ℓ ∈ [G_{j−1}, G_j): detection on V_L with L ≤ L_j needs ℓ < X_j ≤ G_{j−1} ≤ ℓ, which is impossible.
    So L > L_j, and ℓ < G_j ≤ G_split(L_j) ≤ G_split(L). ∎
- The cover comparisons use float() of Arb ball ends, which rounds to nearest (≤ 1 ulp, bb N-4). That is immaterial at the
  0.86% minimum margin.
- Minimum ratio G_{j−1}/X_j = 1.0086 (L = 2.25). Maximum 1.331. PREREG P7 (ℓ₀ ≤ 15): **HIT** (ℓ₀ = 11.547). P9 (no overlap):
  **HIT**.

**Below the cover (COMPUTED).** On L ∈ [1.5, 2.3125], X^D (D kept) and X^{D,m} (D plus the m term with μ = 0.999(ℓ − 7.6)) are
below G_split(L − 1/16) at every grid point. For example, at L = 2: X^D = 6.42 and X^{D,m} = 5.78, against 9.14. So the barrier
holds at Ritz level down to ℓ = 7.6.

**H-BC (class-aware, window-local detectors).**
- **The family.** 𝒟_C^loc uses F = C_g + Δ, with Δ in the closed cone of autocorrelations of V_L functions (plus nonnegative
  non-local parts), and primes bounded by sup over C.
- **Reduction (PROVED).** Take the formal all-inert member c* ∈ C. For g odd and Δ = ΣC_{g_k}:
  B ≥ R_inert(g) + Σ_k[R_inert − pair_η](g_k).
  - The odd part of R_inert − pair_η is R_inert + 2|O_η|² ≥ R_inert.
  - So B ≥ 0 whenever R_inert ≥ 0 on V_L and R_inert − 2|E_η|² ≥ 0 on even V_L.
  - A nonnegative non-local part only adds (ℓ − 7.6)Δ₊(0) ≥ 0, as in §2.2.
  - R_inert ≥ 0 holds wherever every class member is PSD, by the definition of the ceiling.
- **The check (COMPUTED, out/hbc.out).** max over η of G_dp(L) ≤ G_split(L − 1/16) for L ∈ [1.75, 6]; for example
  12.09 against 57.36 at L = 4. It fails only at L = 1.5, where ℓ < 7.6.
- P12: **HIT** (COMPUTED only).

**Reading (the O(1) race).**
- In the normalisation e^L ≈ c·ℓ the ladder is:
  - class ceiling c_ceil ≈ 0.99 → 1;
  - 𝒟_0 floor κ_* ≈ 1.27–1.31 (CERTIFIED);
  - sharpest 𝒟_0 detector found c_♮ ≈ 1.48 (super-Siegel);
  - Theorem D ≈ 2.1.
- **Where the gap comes from.**
  - At η → ½ the zero's contribution is an anti-pole: −2O_η² → −2O².
  - Every 𝒟_0 certificate must pay arch on a NONNEGATIVE majorant F of the oscillating |ĝ|².
  - F(0) ≥ ‖g‖² + max(−C_g): an odd g always has negative autocorrelation near |t| = 2L, since ∫C_g = |ĝ(0)|² = 0.
  - That forced excess is the certified 27–31%.
- **Why the ceiling sits lower.** Positivity is lost by the over-cancelled even pole of the all-split member, and that member
  pays no majorant.
- This is RK-2's "both sit at e^L ≈ log|D|" settled: **they do not meet**. The 𝒟_0 side carries a strict O(1) factor ≥ 1.27,
  CERTIFIED on ℓ ∈ [11.55, 2995].
- **Beyond L = 8 (COMPUTED trend only).** κ_* is flat at 1.308 for L ∈ [6, 8] and G/e^L → 1, so the margin tends to about
  log 1.31 ≈ 0.27.

## 4. Controls (registered: PREREG §3 and AMEND)

| control | result |
|---|---|
| V1: Toeplitz assembly vs direct Arb integration of the piecewise-linear C_g (4 cases) | **MISS as registered** (≤ 10⁻²⁰; bb N-2): agree within 5·10⁻¹³, the certified radius from the float autocorrelation; harmless at the 0.86% minimum cover margin. The first run disagreed by a constant 0.4714 (L = 2) / 0.7085 (L = 1.5): a bug in the CHECK's tail term (tanh(L) for tanh(L/2)), fixed. The evaluator itself was right; out/v1.out |
| V2: A0 witness replay | **PASS**: 132 grid values (105 inert, 27 split) equal a0_law.json to all printed digits |
| P4 (B brackets) | **PASS** (both) |
| P5 (A1 windows) | **PASS** 48/48 |
| P10 (FC4 band as registered) | **MISS** (upper end vacuous; AMEND) |
| P11 (Theorem D vs X̃) | **PASS** 22/22 |
| F4′ theorem checks | **PASS** 17/17; calibration 15/17 |
| Float vs Arb | Every deciding inequality (G_j, X_j) is Arb; float only proposes witnesses and parameters |

## 5. KT-RK3 scoring (PLAN c3709403 §4, IN FORCE) and CORE

| item | status |
|---|---|
| 0 Statement exact | No exclusion is claimed. The barrier (Theorem B0) is exact: ℓ ∈ [11.5467, 2995.455), every η ∈ (0, ½), the family 𝒟_0 as defined in §2.1, and the class C. COMPUTED extensions to [7.6, 11.55) and to 𝒟_C^loc are labelled |
| 1 Labels | Every step is labelled. Load-bearing CITED-RECORD inputs: Ω monotone (rk1 :215); A0's position-space arch formula (rk2/A :106–112) and evaluator (bb-reviewed); Weil's explicit formula for ζ_K (rk1 :149) |
| 2 Uniformity | Theorem B0 holds for every ℓ in the range, via a certified grid plus monotonicity in L (§3), and uniformly in η (Lipschitz grid plus monotone crude bound). This is not an extrapolation |
| 3 Circularity | (3a) No χ-sum or Σp^{−1/2−iT} input. (3b) Class C contains every ε-pattern by construction; realisability is not needed for a ceiling. (3c) Euler-product inputs are named: Λ_K ≥ 0 (𝒟_0), 0 ≤ c ≤ 2Λ (class C), and the pattern bounds per prime (𝒟_C^loc) |
| 4 Detection | Height 0. W1C Theorem A is not used. Detection is characterised as a family (𝒟_0) with a proved floor (Theorem X̃) and a proved sharper member (D♮), under (Iso_K) as in Theorem D (CONDITIONAL in the same sense). The far field is as in rk2/A D′ (not redone) |
| 5 Calibration | B's Siegel-pattern brackets (−403/−427) reproduced inside; A1's 48 certified windows consistent (as a check only); A1's L = 1 vs L = 2 margin reversal reproduced and explained (§1.1); FC4/F4′. DH and EP5 (including the in-force clause "refuses at the Euler-product input", bb P-3): not applicable to a height-0 race, since their certified zeros are complex; both sit outside class C at the Euler-product input (rk2/A §7, unchanged). The minimal pair: both laws fail EP5 at the prime side (rk2/A §7, unchanged) |
| 6 Known limits | Nothing is excluded, so the result is consistent with Siegel ineffectivity, Deuring–Heilbronn and Conrey–Iwaniec. The barrier says these window methods stay strictly short of the Siegel range, as expected |
| 7 Governance | Unreviewed. bb to check. Nothing leaves the team |

- **Gate (exclusion): NO.**
- **Early stop (a) (a proved barrier): REACHED**, relative to 𝒟_0 (CERTIFIED) and 𝒟_C^loc (COMPUTED).

**(Derived sign lost), CORE v18.4 :104–117.**
- (i) is avoided: there are no multiplicative weights.
- (ii) is the mechanism, not avoided.
  - On the certification side, the uniform sign dies at the all-split member's over-cancelled even pole.
  - On the detection side, the Siegel zero enters only as an anti-pole (−2O_η² ≈ −2O²). Detecting it costs a nonnegative-majorant
    excess that the completion never refunds.
- What Theorem S-A1 proves: the BOTTOM of the pole-free form is antitone in the comb, and its extremal direction is
  nonnegative (|g|). Pointwise, the prime term is indefinite: S-A2(1) has P^split(sinh(v/2)) = −16.25 at L = 2, where the primes
  ADD to the form. (The rev-2 phrase "the primes only consume positivity" is withdrawn, bb R-2.) Proved here, not inferred from A1.

**Proposed CORE sentence (for the lead; NOT applied).**
> RK-3 S: RK-2's O(1) race is settled against window methods. With Λ_K ≥ 0 detection (every Theorem-D-type majorant
> certificate), a real zero of L(s, χ_D) at any η is detected only on windows where an all-split class-C member is already
> indefinite, for log|D| ∈ [11.55, 2995] (Arb-certified). In the Siegel normalisation e^L = c·log|D| the detectors need
> c ≥ 1.27 (proved floor; Theorem D has ≈ 2.1, the sharpest found 1.48 (super-Siegel, ½ − η ≤ 10⁻¹²)), while the class ceiling
> sits at c → 1. The bottom of the pole-free RK form is antitone in the prime comb (Markov property); the full form is not
> ordered, exactly because of the pole.

## 6. OPEN

1. **Detectors outside 𝒟_0 ∪ 𝒟_C^loc** are not covered: non-window-local class information, zero-density or large-sieve input,
   Deuring–Heilbronn repulsion (track DH). Theorem B0 is a barrier for the stated family only.
2. **ℓ ∈ [7.6, 11.55)** is COMPUTED only. Certifying it needs rigorous enclosures of X^D (eigenvalue lower bounds for the
   arch Dirichlet form). For ℓ < 7.6, Theorem X̃ does not apply (Ω(0) < 0).
3. **ℓ > 2995 (L > 8)** is trend only (κ_* flat at 1.308, G/e^L → 1). It needs prime data and witnesses beyond e^16.
4. **Pinning the ceiling from below in L** (rigorous lower bounds on λ_min, i.e. upper bounds on G) is not done. The sharp ceiling
   is CERTIFIED from one side and Ritz-converged (about 10⁻³) on the other.
5. **The exact 𝒟_0-sharp constant** lies in [1.27–1.31, 1.48] for ½ − η ≤ 10⁻¹², and in [1.27–1.31, ≈ 2.1] for general η. The one-delta dual heuristic gives 1 + 1/e. Multi-delta duals
   or an LP are needed.
6. **H-BC** is COMPUTED (float Ritz, η-sampled). Certification is OPEN.
7. **Extremality of all-split for the full form** is only tested (COMPUTED). A proof is OPEN.
8. **D♮** requires ½ − η ≤ 10⁻⁶ or 10⁻¹². A sharper-than-D detector uniform in δ is OPEN.
9. **FC4 cells with ℓ < 7.6** (14 of A0's 19) are outside every theorem here.

## 7. Files (rk3/S/; md5, first 8 characters)

- **Pre-registration:** PREREG.md 1a001fa3; PREREG_AMEND.md 830b60a6; PREREG_LEAD.md 54cc4eb5 (unedited).
- **Library:** s_lib.py d2a774d0 (float cells); s_arb.py 0b1b43a9 (Arb certification).
- **Scripts:** s_v1.py 95927f1a; s_ceiling.py 894411f0; s_barrier.py 8c17334b; s_det.py 77e57705; s_fc4b.py f26a5bd2;
  s_small.py 0bdacf47; s_hbc.py 19909402. scratch/t1–t5.py are development probes.
- **Outputs (out/):** v1.out bb55ff66; ceiling.out 53152637 / .json 06ec04ac; barrier.out e1593b75 / .json b0f39090;
  det.out f51038df / .json ccddb7e3; fc4b.out a9d4f859 / .json 5baa804a; small.out 7a8f1a3b / .json c1fcca0c; hbc.out aaff879f.
- **Copies:** copies/ (rk1 scripts, rk2/A, rk2/A/a1, rk2/B) with ORIGIN_MD5.txt 7a9b19e5. The originals were never edited.
- **Environment:** python-flint 0.9.0 ([local venv]), prec 160 (s_arb) / 192 (a0_lib), BLAS threads 1, ≤ 4 workers.
