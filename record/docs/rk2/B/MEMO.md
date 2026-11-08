# RK-2 track B: the minimal-pair calibration instrument

Track agent B, 2026-11-06. AI work, same session; reviewed by bb (REVIEW_RK2_B 20617d61: PASS, CONFIRMED; R-1, R-2 applied here,
pre-edit copy MEMO_81823bd9.md); NOT an operator read-back.
**conjecture1_proved = False. Nothing here is progress on RH or GRH.** Track B is infrastructure and calibration; KT-RK2 §4 scores it
as calibration, never as exclusion.

Binding files (md5): PREREG_LEAD c16a03e2 (lead); PREREG 62a6aadd (13:43:49, before any deciding run; md5 sent to the lead);
AMEND1 447770f8 (certifier method; before any deciding run); AMEND2 ca6f2e95 (real-zero extension; post-observation, disclosed);
AMEND3 2ed254b5 (witness precision; post-observation of uncertified balls, nothing decided); AMEND4 770eabf3 (window implementation
and cost rule; before any WINDOW run); AMEND5 ada39445 (design fallback after one crash; planning only). Every md5 was sent to the
lead by SendMessage; PREREG, AMEND1, AMEND2 and AMEND4 before the runs they govern, AMEND3 and AMEND5 seconds after launching the
re-runs (their mtimes precede the runs). Timing evidence is file mtime.

Labels: PROVED (argued here, unaudited); CITED-RECORD (file:line, md5); COMPUTED (float, uncertified); CERTIFIED (python-flint 0.9.0
Arb balls, both sides of every inequality); FROM MEMORY (never load-bearing). No Lean in this track, so nothing is KERNEL-CHECKED.

---

## 0. One screen

1. **pairs.json: 16 minimal pairs, every one with a CERTIFIED off-line zero of the Epstein member.** A pair is (ζ_K, E_Q): K = ℚ(√D),
   Q the principal reduced form of discriminant D (h(D) = 2, or 3 for D = −23), both normalised a(1) = 1. They share Γ_ℂ, the
   conductor |D|, the simple pole, the root number and the normalisation, and differ only in the coefficients (asserted by the
   harness on every run).
   - Complex off-line zeros for 14 of the 16: D = −15, −20 (EP5), −23, −24, −35, −40, −52, −88, −91, −115, −148, −187, −232, −235
     (Rouché discs of radius 1e−10 … 1e−38; the EP5 zero 0.932969697485 + 15.668249531278i reproduces the RECORD to 12 digits).
     For −403 no complex box was found below t = 60 in [0.55, 1.6], and −427's lowest box gave an ON-line zero (not used).
   - REAL off-line zeros (height 0, "Siegel-type"): D = −232 (β = 0.663664…), −235 (0.669934…), −403 (0.814600…), −427 (0.823748…),
     Arb IVT, enclosures of width ≤ 7.4e−43. None for Im τ ≤ 6.84; all for Im τ ≥ 7.62 in the set.
2. **Crossings (CERTIFIED, W1 method):** for 11 of the 16 E_Q an explicit g ∈ V_L with Arb Q(g)/‖g‖² < 0 at L_w ∈ [1.2836, 2.3922];
   none ≤ 2.5 for D = −88, −91, −115, −148, −187 (OPEN).
3. **minimal_pair.py** runs any mechanism on blinded data and labels each (pair, window). Reference mechanisms:
   - **NULL** is flagged "blind: passes both" on all 16 pairs (failing control PASSES).
   - **WINDOW** (RK-1's Theorem RK/RK′ certificate, copied): at L_w and above (20 run jobs: 10 w, 9 hi, EP5 at 2.0) ζ_K PASSES and
     E_Q is REFUSED at C9 (head certified indefinite) — **soundness control PASSES; no UNSOUND row**. Below the crossing (lo, 9 of the
     10 run jobs; D = −40 lo is INCOMPLETE at C4) E_Q is certified POSITIVE: the window certificate is blind there (as RK-1 E2).
     4 jobs NOT-RUN by the cost rule (N_cut 5839–46620). Clause (vi): FAIL (sound, not selective).
   - Clause controls: **ZERO** separates only at the zero side (vi FAIL); **EULER** separates at a re-checked Euler-product predicate
     on all 16 pairs (vi PASS): (vi) is necessary, not sufficient (EULER ignores the FE; CORE (i) catches it on TW).
4. **Finding (CERTIFIED + PROVED): window-local Euler-product data do not give window positivity.** For D = −403 and −427 the E_Q
   window prime side at L_w is EXACTLY the Siegel pattern (c(p^{2k}) = 2 log p, c = 0 otherwise: the coefficients of ζ(2s), i.e. of
   a ζ_K in which every p ≤ 73 is inert) — prime-power supported, ≥ 0, ≤ 2Λ, multiplicative on the window — and the form is CERTIFIED
   indefinite there (L = 2.138282, 2.146094), while the same data are CERTIFIED positive (Theorem RK, full class) 0.05 below. So the
   Siegel-pattern window crossing at conductor 403 (427) lies in (2.088282, 2.138282] ((2.096094, 2.146094]), and any window certificate
   whose prime input is local to the window (|Λ| ≤ 2Λ, Λ ≥ 0, multiplicativity on n ≤ e^{2L}) and uniform over patterns at conductor
   403/427 must stop below those upper ends. These are certified TWO-SIDED brackets for the crossing of ONE pattern member (all-inert)
   at ℓ = log|D| ≈ 6, not the pattern-min ceiling: A0's all-split witness is already indefinite by L ≈ 1.75 at ℓ ≈ 6 (bb
   REVIEW_RK2_B R-1), so the pattern-min L_cert(403) ≲ 1.75 (§5).
5. **Proposed clause (vi)** for the user's word: §6.
6. **Cost:** about 2.4 CPU-h of the 4 (§8). No track-B process left running; outputs about 7 MB.

---

## 1. Objects and inputs

- Normalisation (RK-1 §2.1, CITED-RECORD rk1/MEMO.md :137–153): Λ_F(s) = (√|D|/2π)^s Γ(s) F(s) = Λ_F(1 − s), −F′/F = Σ c(n) n^{−s},
  Weil's form R_F(g) = ĥ(i/2) + ĥ(−i/2) + (1/2π)∫|ĝ|²Ω_D − ⟨P^c_L g, g⟩, Ω_D(t) = log|D| − 2 log 2π + 2 Re ψ(½ + it). Window
  convention: L = half-support of g.
- a_K(n) = Σ_{classes} r_Q(n)/w, asserted = Σ_{d|n} χ_D(d) for every n ≤ 1200 (mp_core.aK). a_E(n) = r_Q(n)/2 for the principal Q.
- **R_F on V_L depends only on (Γ, conductor, pole, c(n) for log n < 2L)** (PROVED: P^c_L contains exactly the terms with
  log n ≤ 2L, RK-1 (C1); the other terms are Γ/conductor/pole data). This is what makes §0.4 a statement about window data.
- Code (all in rk2/B; rk1/ and ww1/ never edited; copies with origin md5s in scripts/ORIGIN_MD5.txt):

  | file | md5 | role |
  |---|---|---|
  | minimal_pair.py | cdea02bf | harness, NULL / EULER / ZERO / WINDOW mechanisms, predicates (the pre-AMEND5 version, used for the
  NULL, EULER, ZERO runs and WINDOW pass 2, is kept as out/minimal_pair_run1_8a60a7ca.py) |
  | scripts/mp_core.py | bdef8d2f | forms, a(n), Arb Λ_F (incomplete-gamma expansion), Chowla–Selberg (search), certifiers (Lam_L is dead code, unused) |
  | scripts/find_zeros.py | f58df466 | D1 search + certification (two bisection fixes during the run, §7) |
  | scripts/mp_witness.py | 2e88da30 | D2 (W1's wf64/wcert copies, generic objects registered at import) |
  | scripts/build_pairs.py | c428d237 | pairs.json (375c702d) |
  | scripts/lite_refuse.py | fb5c76de | AMEND4 refusal (float eigvec + Arb Rayleigh) |
  | scripts/win_cert.sh | c338ab7a | AMEND4 driver (copy of rk1 run_cert.sh, adapted) |
  | scripts/rk/rk_objects.py | 96463b37 | rk1 copy + "A:<datum file>" objects (diff: two hunks, §7) |

## 2. D1: certified off-line zeros (CERTIFIED)

**The evaluator (PROVED).** With θ_Q(t) = Σ e^{−2πtQ(m,n)/√|D|}, θ_Q(1/t) = tθ_Q(t) (Poisson; the dual form is in the inverse class,
same r_Q), Mellin splitting at t = 1 gives
Λ_F(s) = Σ_{n≥1} a(n)[a_n^{−s}Γ(s, a_n) + a_n^{s−1}Γ(1 − s, a_n)] − a₀(1/s + 1/(1 − s)), a_n = 2πn/√|D|, a₀ = 1/w (E) or h/w (K).
Tail: |a^{−s}Γ(s, a)| ≤ a^{−σ}Γ(σ, a) ≤ 2e^{−a}/a for a ≥ max(1, 2(σ − 1)), and |a(n)| ≤ d(n) ≤ 2√n. Point values agree with
next1104/cal calzoo.xi('EP5') (≥ 12 digits at four points) and with the Chowla–Selberg expansion for x² + 5y² and x² + xy + 6y²
(COMPUTED cross-checks).

**Certificates.** Real zeros: Arb sign change of Λ_E at β± (IVT). Complex zeros (AMEND1): point-evaluation Rouché against
p(s) = f(z₀) + (mid c)(s − z₀), with M ≥ sup_{|s−z₀|≤0.1}|f| (from a^{−σ}Γ(σ, a) at the largest σ of the disc), c the Arb central
difference with Cauchy error, r = |mid c|ρ²/(4M); certified iff |f(z₀)| + rE_c + M(r/ρ)²/(1 − r/ρ) < |mid c| r. Exactly one zero
in the disc; off-line iff Re z₀ − r > ½. (Ball evaluation over a disc is useless here: the terms are O(10²) while |Λ| ~ e^{−π|t|/2}.)

| D | Q | h | Im τ | certified off-line zero (CERTIFIED) | L_w (CERTIFIED crossing) | Q(g)/‖g‖² at L_w |
|---|---|---|---|---|---|---|
| −15 | x²+xy+4y² | 2 | 1.936 | 0.800010988172 + 12.038598628719i, r = 2.3e−10 | 1.283594 | −1.7789e−4 (even) |
| −20 | x²+5y² (EP5) | 2 | 2.236 | 0.932969697485 + 15.668249531278i, r = 1.6e−12 | 1.494531 (RECORD 1.493945) | −3.5463e−5 (even) |
| −23 | x²+xy+6y² | 3 | 2.398 | 0.953260474795 + 16.290215720390i, r = 6.2e−13 | 1.660157 | −3.9688e−5 (odd) |
| −24 | x²+6y² | 2 | 2.449 | 0.803749128556 + 15.117578533057i, r = 2.3e−12 | 1.730468 | −4.7624e−6 (even) |
| −35 | x²+xy+9y² | 2 | 2.958 | 0.795308357751 + 21.675446180030i, r = 1.0e−16 | 2.035156 | −6.8338e−4 (even) |
| −40 | x²+10y² | 2 | 3.162 | 0.760626100809 + 20.259247307727i, r = 6.5e−16 | 2.235156 | −9.3240e−9 (even) |
| −52 | x²+13y² | 2 | 3.606 | 0.776794344448 + 25.186977550200i, r = 3.3e−19 | 2.392187 | −5.2206e−9 (even) |
| −88 | x²+22y² | 2 | 4.690 | 0.698804311865 + 30.111269374800i, r = 9.3e−23 | none ≤ 2.5 | — |
| −91 | x²+xy+23y² | 2 | 4.770 | 0.690771850367 + 32.623326459207i, r = 2.1e−24 | none ≤ 2.5 | — |
| −115 | x²+xy+29y² | 2 | 5.362 | 0.603118684933 + 34.613810007734i, r = 4.2e−26 | none ≤ 2.5 | — |
| −148 | x²+37y² | 2 | 6.083 | 0.639848175382 + 38.756184477391i, r = 7.3e−29 | none ≤ 2.5 | — |
| −187 | x²+xy+47y² | 2 | 6.837 | 0.614792664875 + 44.026674270483i, r = 1.7e−32 | none ≤ 2.5 | — |
| −232 | x²+58y² | 2 | 7.616 | REAL β = 0.66366447193356858… (width 6e−49); also 0.585522078831 + 47.684079098833i | 2.063281 | −2.2496e−3 (odd) |
| −235 | x²+xy+59y² | 2 | 7.665 | REAL β = 0.66993447669594748… (width 7e−49); also 0.552773992917 + 52.273769422145i | 2.0625 | −1.4589e−3 (odd) |
| −403 | x²+xy+101y² | 2 | 10.037 | REAL β = 0.81460047130927723… (width 7e−43) | 2.138282 | −4.5720e−3 (odd) |
| −427 | x²+xy+107y² | 2 | 10.332 | REAL β = 0.82374823014600968… (width 7e−49) | 2.146094 | −1.6410e−3 (odd) |

Sources: out/zeros/z_*.json, out/zeros_ext/z_*.json (md5s in pairs.json), out/witness/w_*.json (+ _witness.npy). Every real-zero
witness is ODD, as a real pair β, 1 − β predicts (ĝ(−iη)ĝ(iη) < 0 needs a sign-changing g); every complex-zero witness but D = −23 is
even. The EP5 crossing replays W1: our N = 128 bracket (1.49375, 1.494531] contains RECORD 1.493945 (ww1/W1/crossings.md :50).

## 3. The instrument (minimal_pair.py)

- **Datum and blinding.** A member is passed as a view: id = sha256 of its content, Γ type, conductor, pole order, root number, a(1),
  D, the coefficient list a(n) (n ≤ 1200), the theta constant a₀ and the size bound |a(n)| ≤ d(n), and a file path with the same
  content. No label, no form, no zero data. The member order is shuffled (seeded) per job. The harness asserts that the two views of
  a pair agree on (Γ, conductor, pole, root number, a(1), D).
- **Mechanism interface.** prepare(views, L) (optional, e.g. a common design) and __call__(view, L) → {status PASS/FAIL/NOT-RUN, step,
  step_class ∈ {prime-structural:P, prime-numeric, gamma, conductor, pole, zero, none}, detail}.
- **Labels** per (pair, window): BLIND; UNSOUND (E_Q passes at L ≥ L_w); INCOMPLETE-ON-K; INVERTED; SEP@structural(P) (P re-checked by
  the harness: P(ζ_K) true and P(E_Q) false), else ATTRIBUTION-REFUTED; SEP@numeric-prime; SEP@zero; INCONSISTENT (a separation at a
  Γ/conductor/pole step, whose inputs are identical); NOT-RUN.
- **Predicates** (exact: c(n) as Q-combinations of log p by Fraction Dirichlet inversion, n ≤ 400): multiplicative a(n);
  prime-power support of c; c ≥ 0; |c(n)| ≤ 2Λ(n). Every ζ_K satisfies all four; every E_Q fails all four except c ≥ 0, which fails
  for D ≥ −52 and holds to n = 400 for the 9 larger |D| (first failures: out/report_euler.json; the window-restricted check is
  pairs.json E_window_prime_side).

## 4. Reference mechanisms and controls: results

**NULL**: 16/16 BLIND, flag "blind: passes both" (failing control as registered). **EULER**: 16/16 SEP@structural(multiplicative),
first violation a(6) = 2 ≠ a(2)a(3) = 0 (D = −20) … a(119) = 2 ≠ a(7)a(17) = 0 (D = −427); clause (vi) PASS. **ZERO** (float search
t ≤ 26, COMPUTED): 11 SEP@zero (all real zeros and the 7 complex zeros below 26), 5 BLIND (the zeros at t ≥ 30); (vi) FAIL.

**WINDOW** (CERTIFIED verdicts; common design, common λ = max of the two Arb Schur bounds, common A; margin parameter 1e−20):

| pair | window | L | N_cut | λ common | β | ζ_K: floor (CERTIFIED) | E_Q: verdict, Rayleigh (CERTIFIED) | label |
|---|---|---|---|---|---|---|---|---|
| D-88 | — | — | — | — | — | — | — | NOT-RUN (no certified crossing <= 2.5) |
| D-91 | — | — | — | — | — | — | — | NOT-RUN (no certified crossing <= 2.5) |
| D-115 | — | — | — | — | — | — | — | NOT-RUN (no certified crossing <= 2.5) |
| D-148 | — | — | — | — | — | — | — | NOT-RUN (no certified crossing <= 2.5) |
| D-187 | — | — | — | — | — | — | — | NOT-RUN (no certified crossing <= 2.5) |
| D-15 | w | 1.283594 | 521 | 5.335058 | [0.213502 +/- 2.56e-8] | [0.011240 +/- 3.79e-7] | C9 head certified indefinite [-0.0018341 +/- 2.60e-8] | SEP@numeric-prime |
| D-20 | w | 1.493945 | 614 | 6.761678 | [0.153385 +/- 9.13e-8] | [0.0043067 +/- 3.63e-8] | C9 head certified indefinite [-0.00025500 +/- 1.59e-9] | SEP@numeric-prime |
| D-23 | w | 1.660157 | 690 | 8.155855 | [0.158044 +/- 1.74e-7] | [0.00011050 +/- 1.96e-9] | C9 head certified indefinite [-0.00097636 +/- 3.74e-9] | SEP@numeric-prime |
| D-24 | w | 1.730468 | 725 | 8.775122 | [0.173031 +/- 2.28e-7] | [0.00012927 +/- 3.09e-9] | C9 head certified indefinite [-4.2174e-5 +/- 4.22e-10] | SEP@numeric-prime |
| D-35 | w | 2.035156 | 1398 | 11.473751 | [0.146207 +/- 1.60e-7] | [3.8285e-6 +/- 9.65e-12] | C9 head certified indefinite [-0.010597 +/- 2.77e-7] | SEP@numeric-prime |
| D-40 | w | 2.235156 | 2974 | 13.013989 | [0.00208814 +/- 2.19e-9] | [4.1653e-7 +/- 2.80e-12] | C9 head certified indefinite [-1.2711e-7 +/- 3.55e-12] | SEP@numeric-prime |
| D-52 | w | 2.392187 | N_cut 7729 > 4500 | — | — | — | — | NOT-RUN (cost) |
| D-232 | w | 2.063281 | 783 | 7.669510 | [0.348379 +/- 1.14e-8] | [0.17670 +/- 1.30e-6] | C9 head certified indefinite [-0.019660 +/- 3.32e-7] | SEP@numeric-prime |
| D-235 | w | 2.0625 | 800 | 8.524727 | [0.118877 +/- 3.29e-7] | [0.11770 +/- 1.59e-6] | C9 head certified indefinite [-0.024929 +/- 1.91e-7] | SEP@numeric-prime |
| D-403 | w | 2.138282 | 792 | 6.765538 | [0.225664 +/- 3.97e-7] | [0.22344 +/- 4.02e-6] | C9 head certified indefinite [-0.044655 +/- 4.00e-7] | SEP@numeric-prime |
| D-427 | w | 2.146094 | 781 | 6.297333 | [0.122287 +/- 3.73e-7] | [0.12108 +/- 4.57e-6] | C9 head certified indefinite [-0.047648 +/- 4.24e-7] | SEP@numeric-prime |
| D-15 | hi | 1.533594 | 639 | 7.322192 | [0.120817 +/- 1.71e-8] | [2.6065e-5 +/- 1.89e-11] | C9 head certified indefinite [-0.33608 +/- 8.34e-8] | SEP@numeric-prime |
| D-20 | hi | 1.743945 | 750 | 9.180372 | [0.148925 +/- 2.36e-7] | [3.7385e-6 +/- 1.18e-11] | C9 head certified indefinite [-0.48646 +/- 1.93e-7] | SEP@numeric-prime |
| D-23 | hi | 1.910157 | 1344 | 11.122832 | [0.140151 +/- 3.37e-7] | [1.3755e-7 +/- 2.85e-12] | C9 head certified indefinite [-0.89099 +/- 4.60e-6] | SEP@numeric-prime |
| D-24 | hi | 1.980468 | 1533 | 10.541102 | [0.196088 +/- 4.53e-7] | [1.5117e-7 +/- 1.62e-12] | C9 head certified indefinite [-0.094021 +/- 3.85e-7] | SEP@numeric-prime |
| D-35 | hi | 2.285156 | 3887 | 13.526722 | [0.184615 +/- 3.33e-7] | [2.1623e-9 +/- 4.77e-14] | C9 head certified indefinite [-1.0482 +/- 2.71e-5] | SEP@numeric-prime |
| D-40 | hi | 2.485156 | N_cut 17632 > 4500 | — | — | — | — | NOT-RUN (cost) |
| D-52 | hi | 2.642187 | N_cut 46620 > 4500 | — | — | — | — | NOT-RUN (cost) |
| D-232 | hi | 2.313281 | 922 | 10.649405 | [0.159838 +/- 1.65e-7] | [0.15827 +/- 3.73e-6] | C9 head certified indefinite [-0.36238 +/- 6.20e-7] | SEP@numeric-prime |
| D-235 | hi | 2.3125 | 1185 | 12.487668 | [0.158251 +/- 3.45e-7] | [0.15669 +/- 2.27e-6] | C9 head certified indefinite [-0.39352 +/- 9.3e-9] | SEP@numeric-prime |
| D-403 | hi | 2.388282 | 946 | 10.647007 | [0.269109 +/- 1.76e-8] | [0.26666 +/- 7.37e-7] | C9 head certified indefinite [-1.7673 +/- 3.34e-5] | SEP@numeric-prime |
| D-427 | hi | 2.396094 | 943 | 10.309464 | [0.253065 +/- 1.51e-7] | [0.25059 +/- 1.16e-6] | C9 head certified indefinite [-1.8965 +/- 2.74e-7] | SEP@numeric-prime |
| D-20 | x | 2.0 | 2006 | 11.508579 | [0.172075 +/- 7.26e-8] | [2.4665e-9 +/- 9.88e-15] | C9 head certified indefinite [-1.6422 +/- 3.39e-5] | SEP@numeric-prime |
| D-15 | lo | 1.233594 | 492 | 5.016311 | [0.174877 +/- 2.76e-7] | [0.026048 +/- 3.95e-7] | PASS [0.025429 +/- 1.60e-7] | BLIND |
| D-20 | lo | 1.443945 | 588 | 6.463935 | [0.125719 +/- 2.04e-7] | [0.011776 +/- 1.09e-7] | PASS [0.0072355 +/- 7.17e-9] | BLIND |
| D-23 | lo | 1.610157 | 662 | 7.614807 | [0.282596 +/- 3.02e-7] | [0.00038288 +/- 3.89e-9] | PASS [0.00066881 +/- 1.69e-9] | BLIND |
| D-24 | lo | 1.680468 | 700 | 8.375063 | [0.144705 +/- 9.58e-8] | [0.00049546 +/- 3.99e-9] | PASS [0.00077744 +/- 9.43e-10] | BLIND |
| D-35 | lo | 1.985156 | 1089 | 10.785388 | [0.129621 +/- 3.25e-7] | [2.0251e-5 +/- 6.79e-12] | PASS [2.2373e-5 +/- 4.48e-10] | BLIND |
| D-40 | lo | 2.185156 | — | — | — | C4 beta <= 0 for every candidate design (AMEND5) | C4 beta <= 0 for every candidate design (AMEND5) | INCOMPLETE-ON-K |
| D-52 | lo | 2.342187 | N_cut 5839 > 4500 | — | — | — | — | NOT-RUN (cost) |
| D-232 | lo | 2.013281 | 762 | 7.009553 | [0.438500 +/- 3.21e-7] | [0.23608 +/- 2.50e-6] | PASS [0.21377 +/- 1.78e-6] | BLIND |
| D-235 | lo | 2.0125 | 774 | 7.747474 | [0.369791 +/- 6.72e-8] | [0.36612 +/- 2.92e-6] | PASS [0.22764 +/- 4.50e-6] | BLIND |
| D-403 | lo | 2.088282 | 755 | 6.170365 | [0.465861 +/- 3.98e-7] | [0.46128 +/- 2.19e-6] | PASS [0.28548 +/- 7.94e-8] | BLIND |
| D-427 | lo | 2.096094 | 735 | 5.928244 | [0.282801 +/- 4.63e-7] | [0.28004 +/- 1.34e-6] | PASS [0.13618 +/- 1.54e-6] | BLIND |

{"mechanism": "window", "n_rows": 39, "clause_vi": "FAIL", "labels": {"BLIND": 9, "INCOMPLETE-ON-K": 1, "NOT-RUN (cost)": 4, "NOT-RUN (no certified crossing <= 2.5)": 5, "SEP@numeric-prime": 20}, "secs": 1714.3}

Reading:
- **Soundness (P5, the failing control): PASSES.** No E_Q passes at any window ≥ L_w that was run; every E refusal is at C9 with a
  certified negative Rayleigh quotient of the head, never at C4 (β is identical for both members and > 0).
- **RK-1 replay (validation).** RK-1's own E1 params through the copied pipeline: EP5 Rayleigh −3.09878585348903e−4 (RK-1:
  −3.0988e−4, 15 digits) and the ζ_{ℚ(√−5)} twin floor 4.15799494953199e−3 (RK-1 4.1580e−3) (out/replay).
- **Below the crossing the certificate is blind**: E_Q is certified POSITIVE at L_lo for every run lo job. The WINDOW mechanism
  separates the pair exactly where E_Q's form is already certified indefinite, i.e. by soundness. It is not an Euler-product detector
  (RK-1 §7 said so for EP5; this is now shown on every run pair).

## 5. Finding: the Siegel-pattern pairs (CERTIFIED + PROVED)

- **Fact 1 (exact).** For D = −403 and −427 the principal form x² + xy + Cy² (C = 101, 107) takes no value < C except squares, so
  a_E(n) = 1_{n = □} for n < C and E_Q = ζ(2s) + O(C^{−s}). Hence c_E(n) = 2 log p if n = p^{2k}, else 0, for n < C — checked exactly
  for n ≤ e^{2L_w} = 71, 73 (pairs.json E_window_prime_side.siegel_pattern_zeta_2s = true). This is Λ_K for a quadratic field in
  which every p ≤ 73 is inert: the Siegel pattern of KT-RK2 (3b).
- **Fact 2 (CERTIFIED).** The window form with Γ_ℂ, conductor 403 (427), the simple pole and these coefficients is indefinite at
  L = 2.138282 (2.146094): explicit odd witness, Q(g)/‖g‖² ≤ −4.57e−3 (−1.64e−3). It is POSITIVE on the whole class V_L at
  L = 2.088282 (2.096094): WINDOW's Theorem RK certificate on the E member, R ≥ 0.28548‖g‖² (0.13618‖g‖²); the window data there
  (n ≤ 65, 66) are still the Siegel pattern, and c ≥ 0, so Theorem RK's hypotheses hold as for a ζ_K. Hence the Siegel-pattern
  crossing at these conductors is pinned in an interval of width 0.05.
- **Consequence (PROVED from Facts 1–2 and §1's locality).** No certification law that uses, on the window, only the conductor, Γ_ℂ, the
  pole and pattern-uniform Euler-product inputs (Λ_F ≥ 0, |Λ_F| ≤ 2Λ, prime-power support, multiplicativity) can certify R ≥ 0 on V_L
  at conductor 403 (427) for L ≥ 2.138282 (2.146094). For track A (corrected after bb REVIEW_RK2_B 20617d61, R-1): the brackets
  (2.088282, 2.138282] and (2.096094, 2.146094] are certified two-sided brackets of the crossing of the Siegel-pattern (ALL-INERT)
  member at ℓ ≈ 6. They are sharper than A0's inert G (which fires at its grid point 2.1875), but they are NOT the class ceiling:
  A0's ALL-SPLIT witness is already indefinite by L ≈ 1.75 at ℓ ≈ 6, so the pattern-min L_cert(403) ≲ 1.75 (A0's figure, CITED via
  bb, not recomputed here). The all-inert pattern has no prime terms at p, so its crossing sits higher than the all-split one. These
  brackets do not bear on detection.
- D = −235 is Euler-clean on its window (n ≤ 61) but not the Siegel pattern (59, 61 split-like); D = −232's window already contains the
  violation c(58) (n = 2·29).

## 6. Proposed clause (vi) (for the user's word; not in CORE)

> (vi) [minimal pair] run on every pair of rk2/B/pairs.json — ζ_K and the Epstein zeta E_Q of the principal form of the same
> fundamental D < 0 (h(D) ≥ 2), with the same Γ_ℂ, conductor |D|, simple pole, root number and normalisation a(1) = 1, E_Q with an
> Arb-certified off-line zero — on blinded data (minimal_pair.py), it PASSES ζ_K and FAILS E_Q, and its failing step on E_Q is a named
> Euler-product input (a property of the coefficients that ζ_K has and E_Q lacks, re-checked by the harness on n ≤ 400, a range
> fixed in advance that extends beyond e^{2L_w} for every pair: on D = −427 the first violation is a(119) ≠ a(7)a(17), outside the
> window n ≤ 73), not a Γ, conductor, pole or zero-side step. A window-indexed mechanism must fail E_Q in this way also on windows below E_Q's certified crossing L_w; a
> refusal only at L ≥ L_w is soundness, which every sound certificate shows and which uses no Euler product. On the Siegel-pattern
> pairs (D = −403, −427) E_Q's window data satisfy every Euler-product input on n ≤ e^{2L_w}, so the input it names must reach beyond
> the window.

Calibration of the clause itself (it is failable both ways): NULL fails it (blind), WINDOW fails it (sound, not selective), ZERO fails
it (zero side), EULER passes it. So (vi) is a NECESSARY filter, not a sufficient one; with CORE (i) (EULER fails TW, which has an Euler
product and no FE) the rule as a whole rejects all four reference mechanisms, as it must. (Derived sign lost): the instrument derives
no sign, so (i)/(ii) do not apply to it; EULER is the (i)-type object (a multiplicativity check, weight-blind), and §5 is a case of
"local prime data do not survive the completion": the same window data are positive or negative depending on the conductor.

## 7. KT-RK2 scoring (as calibration, PLAN §4 "Other outcomes"; never as exclusion)

- Item 0 (statement): N/A (no exclusion claimed). Item 1 (labels): every step labelled; deciding numbers CERTIFIED. Item 2 (uniformity):
  N/A; §5's brackets are certified instances, i.e. calibration. Item 3: (3b) given a certified instance (§5); no χ-sum input used.
  Item 4: N/A. **Item 5 (calibration): delivered for track A** — the minimal pair (EP5 fails at the prime side via WINDOW at C9 and via
  EULER structurally, ζ_{ℚ(√−5)} passes) and 4 natural real-zero counterfeits at height 0 (the K-2 planted-zero role; x² + ky² /
  x² + xy + Cy² family; F_t not built here, OPEN). Item 6: consistent (nothing excluded). Item 7: bb checked it (REVIEW_RK2_B 20617d61, PASS).
- Predictions (PREREG §2): P1 HIT (r = 1.6e−12, 12 digits). P2: complex half HIT (all 7 admitted), real half MISS (no real zero for
  −35/−40/−52; my FROM MEMORY threshold was applied to the wrong variable: the data fit "Im τ > 7.0067", i.e. k > 49 for x² + ky²,
  not k > 7.0067 — still FROM MEMORY). AMEND2 E1: "≥ 1 real zero" HIT (4); "y* ∈ (3.6, 6.0)" MISS (y* ∈ (6.84, 7.62)); monotone HIT.
  P3: 11 of 16 in range (complex: −15 … −52 in [1.2, 2.5] HIT; real: all four in [0.5, 2.5] HIT); 5 MISS (no crossing ≤ 2.5).
  P4: HIT on all 10 run w jobs (ζ_K PASS, E_Q refused at C9, β > 0); D = −52 w NOT-RUN (cost). The "EP5 row replays RK-1 E1 to
  ±1e−6" part MISSES inside the instrument (Rayleigh −2.5500e−4, floor 4.3067e−3: our common design, margin 1e−20 and shift rule
  differ from RK-1's), and HITS in the explicit replay with RK-1's own params (out/replay: −3.09878585348903e−4, 4.15799494953199e−3).
  P5: PASS (20/20 run jobs at L ≥ L_w refuse E_Q; ζ_K passes all 20). P6: HIT (E_Q PASSES at L_lo in 9 of 10 run lo jobs; the 10th is
  INCOMPLETE at C4). P7: HIT for NULL, ZERO, EULER and WINDOW.
- Deviations, all disclosed: AMEND1–5; find_zeros.py bisection bugs fixed mid-run (a complex/float comparison; a float bisection to
  1e−15 below Chowla–Selberg accuracy that produced a same-sign bracket for D = −403, caught because the IVT certificate then FAILED,
  re-run). rk_objects copy: +"A:" datum objects (two hunks). Design grid reduced from job 3 on (planning only; AMEND5).
  Header-time nits (the files are not edited): AMEND2's "~13:58" and AMEND3's "~14:25" are wrong; by mtime the D1 run ended 13:50:10,
  AMEND2 13:50; the failed prec-512 witnesses ended 13:56, AMEND3 14:00, the re-run 14:01; AMEND4 14:03 precedes the first WINDOW
  design (14:04); AMEND5 15:05 precedes the re-run.

## 8. Cost

D1 zeros ≈ 0.1 CPU-h; D2 witnesses ≈ 0.26 CPU-h (incl. the failed prec-512 pass); ZERO 0.25 CPU-h (896 s); WINDOW ≈ 1.7 CPU-h
(three passes: ~0.15 h killed for the design grid, 3824 s, 1733 s user; designs and the AMEND5 re-preparation dominate); replay and
development checks ≈ 0.05 CPU-h. Total ≈ 2.4 CPU-h of 4 (from /usr/bin/time in out/*.log and job logs). Peak 4 worker processes. Disk: out/ ≈ 7 MB
(heads deleted after each run); free 47 GB at start and end.

## 9. OPEN

1. Crossings above 2.5 for D = −88, −91, −115, −148, −187 (their float λ_min at 2.5 is 2e−5 … small and falling; a scan to 3.0 is cheap,
   but WINDOW there costs N_cut ≫ 4500).
2. WINDOW jobs NOT-RUN by the cost rule (D = −52 w/hi, D = −40 hi): need N_cut > 4500 (T_op ~ 10³–10⁴ at small |D|).
3. Non-principal forms (a(1) = 0, the EPQ2-type semigroup prime side) are not in the instrument.
4. KT-RK2 K-2's planted counterfeit F_t = (1 − t)ζ_{Q₁} + tζ_{Q₂} (track A's control) is not built; §5's natural real-zero pairs may
   serve instead — for A to decide.
5. The pattern-min L_cert curve itself (A's (3b) optimisation): §5 gives two certified brackets for the all-inert member only; the
   class ceiling is set by the all-split pattern (A0, L ≲ 1.75 at ℓ ≈ 6).
6. bb review done (20617d61); nothing leaves the team without the user's word.

## 10. Files

pairs.json; minimal_pair.py; PREREG*.md; scripts/ (mp_core, find_zeros, mp_witness, build_pairs, lite_refuse, win_cert.sh, summ_window,
copies under rk/ and w1/, ORIGIN_MD5.txt); out/zeros*, out/witness, out/window/common_*/ (design, schur, R_<id>/certificate.json,
refuse_par*.json, prep.json), out/report_{null,euler,zero,window}.json, out/mech_*.log, out/replay, out/data/<id>.json (blinded data).
