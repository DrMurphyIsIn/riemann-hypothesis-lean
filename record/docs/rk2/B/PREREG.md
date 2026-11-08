# RK-2 track B PREREG: the minimal-pair calibration instrument

Track agent B, 2026-11-06, written BEFORE any deciding computation (nothing has been computed in rk2/B; only files were read).
Binding above this file: rk2/RULES.md, rk2/PLAN.md (KT-RK2 §4 IN FORCE), rk2/B/PREREG_LEAD.md (c16a03e2), CORE v18.4 closure rule
(i)–(v). conjecture1_proved = False. Nothing here is progress on RH or GRH. Track B is infrastructure and calibration: its outputs
are scored as calibration (KT-RK2 §4 "Other outcomes"), never as exclusion.

Labels as RULES.md (PROVED, CITED-READ, CITED-RECORD, COMPUTED, CERTIFIED, KERNEL-CHECKED, FROM MEMORY). No Lean in this track.

## 0. Objects and conventions

- A pair is (ζ_K, E_Q): K = ℚ(√D), D < 0 fundamental, h(D) ≥ 2; Q = the PRINCIPAL reduced form of discriminant D; both written as
  F(s) = Σ a(n) n^{-s} with a(1) = 1: a_K(n) = Σ_{d|n} χ_D(d), a_E(n) = r_Q(n)/w (w = 2). Both have Λ_F(s) = (√|D|/2π)^s Γ(s) F(s)
  = Λ_F(1 − s), one simple pole at s = 1 (and 0), root number 1, the same Ω_D(t) = log|D| − 2 log 2π + 2 Re ψ(½ + it). They differ
  only in the coefficient sequence. (Non-principal forms have a(1) = 0 and are out of scope: OPEN.)
- Window convention: RK-1's (= W1 §1 = Y1 §2): L is the half-support of g, g ∈ C_c^∞(−L, L), h = g∗g̃ on (−2L, 2L).
- Candidates (principal forms; Im τ = √|D|/(2A) for the reduced root τ):
  | D | Q | h | Im τ | expected kind of off-line zero (prediction, §2) |
  |---|---|---|---|---|
  | −20 | x² + 5y² (EP5) | 2 | 2.236 | complex, 0.932969697485 + 15.668249531278i (RECORD wall1/gates/gate0.md:62, "30 digits by bb", not Arb) |
  | −24 | x² + 6y² | 2 | 2.449 | complex |
  | −15 | x² + xy + 4y² | 2 | 1.936 | complex |
  | −23 | x² + xy + 6y² | 3 | 2.398 | complex |
  | −35 | x² + xy + 9y² | 2 | 2.958 | REAL, in (½, 1) |
  | −40 | x² + 10y² | 2 | 3.162 | REAL, in (½, 1) |
  | −52 | x² + 13y² | 2 | 3.606 | REAL, in (½, 1) |
  The real/complex split uses the Bateman–Grosswald threshold (x² + ky² has a zero in (½, 1) iff k > 7.0067, i.e. Im τ > 2.647):
  FROM MEMORY, never load-bearing; every zero used is certified here.

## 1. Deciding computations and procedures (fixed now)

D1. Off-line zero certification (admission to pairs.json). Λ_E is evaluated in Arb by the theta/incomplete-gamma expansion
    Λ_full(s) = Σ_{n≥1} r_Q(n)[a_n^{−s}Γ(s, a_n) + a_n^{s−1}Γ(1 − s, a_n)] − 1/s − 1/(1 − s), a_n = 2πn/√|D|, with an explicit tail
    bound (r_Q(n) ≤ w·d(n) ≤ 2w√n and |a^{−s}Γ(s, a)| ≤ 2e^{−a}/a for a ≥ max(1, 2(σ − 1))). For h = 2 the value is cross-checked
    (not load-bearing) against ½[ζ L(χ_D) + L(χ_{D₁})L(χ_{D₂})] (flint dirichlet_l).
    - Real zero: an Arb sign change Λ_E(β₋) · Λ_E(β₊) < 0 with ½ < β₋ < β₊ (IVT). Certified enclosure [β₋, β₊].
    - Complex zero: Rouché on the circle |s − z₀| = r against p(s) = f(z₀) + c(s − z₀) (c a dyadic float ≈ f′(z₀)): certify
      |f(z₀)| < |c| r and, on arcs covering the circle (Arb balls), sup|f − p| < inf|p|. Then f has exactly one zero in the disc.
      Off-line iff Re z₀ − r > ½.
    - Search (COMPUTED, float, not deciding by itself): real axis σ ∈ (0.5, 1); rectangle σ ∈ [0.55, 1.6], 0 < t ≤ 60, by float
      argument principle / minimisation of |Λ|. A candidate enters pairs.json only with a CERTIFIED zero.
D2. Crossing witness L_w(E) (W1 method, copied: ww1/W1/out wf64.py, crossings.py, wcert.py): float scan of λ_min of the window form
    on a Legendre class (N = 64, 128) over L = 0.30(0.05)2.50; first L with λ_min < −1e-10; bisection to 1e-3; Arb certification
    (prec 512) of the minimiser's Rayleigh quotient at the bracket's upper end; if not certified, L += 0.005, at most 5 tries.
    L_w := the certified window. For EP5 L_w = 1.493945 is RECORD (ww1/W1/crossings.md :50), re-certified here as a replay.
D3. Reference mechanism WINDOW (RK-1's Theorem RK / RK′ certificate, scripts COPIED from rk1/scripts, rk1/ never edited):
    run on both members at L_lo = L_w − 0.05, L_w and L_hi = L_w + 0.25 (EP5: also L = 2.0, RK-1 OPEN item 7), with a COMMON
    pair design (E-member design), common λ = max of the two Arb Schur bounds on P^{|c|}_{L′}, common A = max of the two A's
    (RK-1's twin construction; Theorem RK′ holds for any λ ≥ λ_max and A ≥ sup|comb|). Margin parameter 1e-20 for every run.
    The shift c of the verified Cholesky is chosen from the dense midpoint eigenvalue (y1_refuse), f = 0.99 (RK-1 AMEND3 rule,
    applied from the start; sound for any c). A head with a certified negative Rayleigh quotient is never re-run.
D4. Reference mechanism NULL (always PASS) and two clause controls:
    EULER (structural predicate check on the coefficients only: c(n) supported on prime powers, c(n) ≥ 0, |c(n)| ≤ 2Λ(n));
    ZERO (float search + the D1 certifier on the datum's own Λ_F; FAIL iff an off-line zero is certified).
    minimal_pair.py hands each mechanism a BLINDED datum (Γ type, conductor, pole, root number, coefficient oracle; random id,
    random member order). It asserts Γ, conductor, pole and normalisation identical within the pair, and re-evaluates any
    named structural predicate itself on both members.

## 2. Predictions (each falsifiable)

P1. EP5's zero is certified in a disc of radius ≤ 1e-8 about 0.932969697485 + 15.668249531278i.
P2. D = −35, −40, −52: a real zero in (½, 1) is certified. D = −24, −15, −23: no real sign change on (0.5, 1) (float), and an
    off-line complex zero with t ≤ 60 is certified for at least 2 of the 3. Overall at least 5 of the 7 candidates are admitted.
P3. L_w ∈ [1.2, 2.5] for the complex-zero pairs; L_w ∈ [0.5, 2.5] for the real-zero pairs. Any admitted pair with no crossing
    ≤ 2.5 keeps its pairs.json entry without window rows (OPEN), and this prediction is recorded as a miss for it.
P4. WINDOW at L_w: ζ_K PASSES (certified floor > 0) and E_Q is REFUSED at C9 (head certified indefinite), not at C4 (β > 0),
    on every pair with L_w ≤ 2.5. EP5's L_w row replays RK-1 E1 (Rayleigh −3.0988e−4 ± 1e−6, twin floor 4.1580e−3 ± 1e−6).
P5. FAILING CONTROL (soundness, KT 6′(b)): WINDOW on E_Q at L_hi (and EP5 at 2.0) is REFUSED on every pair. A PASS of any E_Q at
    L ≥ L_w falsifies the implementation: STOP, report, no further claims.
    ζ_K at L_hi: predicted PASS; a ζ_K refusal there is recorded as INCOMPLETE (certificate reach), not as unsoundness.
P6. WINDOW at L_lo: E_Q PASSES on a majority of the window-run pairs (blind below the crossing, as RK-1 E2).
P7. Harness labels: NULL = "blind: passes both" on every pair (failing control: if NULL is not flagged blind, the harness is
    broken). WINDOW = "separates at L ≥ L_w only, at a numeric prime-side step (C9 head, only comb differs); blind at L_lo":
    (vi) FAIL (sound, not selective). ZERO = "separates at the zero side": (vi) FAIL. EULER = "separates at a verified structural
    prime-side predicate on every pair": (vi) PASS, recorded as showing that (vi) is NECESSARY, NOT SUFFICIENT (EULER ignores the
    FE, so it fails CORE (i) on TW).

## 3. Proposed clause (vi) (text to be written in the memo for the user's word; the test it defines is fixed now)

(vi) [minimal pair] run on every pair of rk2/B/pairs.json — ζ_K and the Epstein zeta E_Q of the principal form of the same D, with
the same Γ, conductor, pole and normalisation, E_Q with a CERTIFIED off-line zero — on blinded data, it PASSES ζ_K and FAILS E_Q, and
its failing step is a named Euler-product input (a coefficient property ζ_K has and E_Q lacks, re-checked by the harness), not a Γ,
conductor, pole or zero-side step; a window-indexed mechanism must so fail E_Q also below E_Q's certified crossing L_w (a refusal
only at L ≥ L_w is soundness, which every sound certificate shows and which uses no Euler product).

## 4. Falsifiers and stops

- P5 PASS of E_Q at L ≥ L_w: STOP (implementation unsound).
- WINDOW refuses ζ_K at L_w on a pair: P4 miss; recorded; the pair's (vi) row is "incomplete", not "separates".
- NULL not labelled blind, or a structural predicate the harness re-check contradicts: harness bug; fix, re-run, disclose.
- Any change to these procedures after a deciding run goes into PREREG_AMEND*.md, never here.

## 5. Budget and hygiene

≤ 4 CPU-h Arb (OPENBLAS_NUM_THREADS=1, ≤ 4 workers); disk floor 40 GB (heads deleted after use; outputs small); DONE files and
sleep polling ≤ 10 min, never pgrep -f; write only in rk2/B; no git, no Lean, no subagents.
