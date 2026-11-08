# RK-5 track D2: PREREG (the ζ alignment read; RK-3 H0 OPEN 4)

Agent D2, 2026-11-07. Same-session AI work. Written BEFORE any deciding computation and before any source read for this track.
conjecture1_proved = False. Nothing here is progress on RH.

Binding: rk5/PLAN.md v1.1 ff1616ad (§1 D2, §1a, §3 DT-D2, §4); rk5/REVIEW_RK5_PLAN.md ad5fdbb2 (R-8, N-1, the weight ruling);
rk5/CONTRARIAN_OBJECTIONS_W_D2.md 2ef4577d; rk4/RULES.md 2fd49512 (mutatis mutandis). Record inputs: rk3/H/MEMO.md 59543d19
(Theorem O_T, Cor O′_T, Theorem R, §4); rk3/GATE_RK3.md e530b3ab; rk3/F/MEMO.md 56d4887a (F-5); rk4/M/MEMO.md 16b8de49 (:94).

Labels as rk4/RULES: PROVED, CITED-READ, CITED-RECORD, COMPUTED, CERTIFIED, FROM MEMORY (never load-bearing).

The only thing run so far is yreal.py (out/yreal.out): it fixes the STOP boundary below and decides nothing.

## 0. Objects (fixed here, from rk3/H; not changed afterwards)

- Frame (A), bb's ruling: the prime side of W_T is −Σ_n w_n cos(T log n), with w_n := Λ(n)n^{−1/2}·2C_φ(log n)
  (rk4/M/MEMO.md:94; rk3/H §1). The 1/p weighting (frame B) is not used.
- Witness: the ALIGNED member c ≡ Λ at φ = cosh(ηv)1_{[−L,L]}, η ∈ {0.45, 0.5, 0.55}, L on the grid j/16 (rk3/H Theorem O_T).
  C_φ ≥ 0, so every w_n ≥ 0. ρ(L) = Σ w_n/‖φ‖², n ≤ e^{2L}.
- L_ceil(T) := min{L = j/16 : max_η [ρ_lo(L) − E⁺_up(T, L, κ_w)] > log(T/2π)}, rk3/H's rule and code (E⁺ = Lemma H5 + Lemma H2).
  The η attaining it fixes φ for (a)–(c). y_ceil(T) := e^{2L_ceil(T)}.
- Range: n ≤ e¹⁶ (rk3/H sieve). Both heights need L_ceil ≤ 8; if L_ceil(1e1000) > 8, that height is OPEN (out of range), not run
  further.

## 1. The STOP boundary (COMPUTED, exact prime counts; Arb on ball ends; out/yreal.out)

y_real(T) := max{y ∈ ℤ : π(y)·log 20 ≤ log T} (rk3/H/MEMO.md:228–235; realised with log t ≤ 2 log T at δ = 1/20).

| T | log T / log 20 | π(y_real) | next prime | y_real | log T·log log T | (log T)² |
|---|---|---|---|---|---|---|
| 1e100 | 76.862 | 76 | 389 | **388** (reproduces the record) | 1252.4 | 53019.0 |
| 1e1000 | 768.622 | 768 | 5851 | **5850** | 17826.1 | 5301898.1 |

**STOP.** Any claimed forced misalignment on p ≤ y with y ≤ y_real(T) (388 at 1e100, 5850 at 1e1000) is a PRESUMPTIVE ERROR:
Dirichlet (GS Lemma 6.1) realises alignment there. Also, **a D2 PASS anywhere is a STOP**: report to the lead in ≤ 8 lines, claim
nothing, bb checks.

## 2. Step (1): the arithmetic pre-check (bb's weights; Arb, ctx.prec = 320 set AFTER imports and asserted, exact π)

At T ∈ {1e100, 1e1000}, at L = L_ceil(T) and its witness φ:
- **(a) Deficit.** D(T) := ρ(L_ceil) − log(T/2π) − E⁺, per Theorem O_T. Reported as a ball; also its upper end
  D⁺ := ρ_hi − log(T/2π) + E_lower(T, L, κ_w) (Lemma H3), i.e. the most the true margin −R_Λ(φ)/‖φ‖² can be.
- **(b) Maximum change from FULL misalignment** of all prime powers n ∈ (y_real, y_ceil]:
  M(T) := Σ_{y_real < n ≤ y_ceil} 2·w_n/‖φ‖² (full swing 1 − cos ≤ 2), lead's definition; deciding.
  Auxiliary (not deciding): M′(T), the same sum over n = p^k with p > y_real only (phases not fixed by realisable primes).
- **(c) What a single forced prime can buy** (so a PASS is not over-read): s_max(T) := max_{y_real < p ≤ y_ceil} Σ_k 2w_{p^k}/‖φ‖²,
  and K_min(T) := the least number of primes in (y_real, y_ceil] whose full swings (largest first) sum past D⁺.
  Also the uniform requirement δ_req: the least δ with (1 − cos 2πδ)·M(T)/2 ≥ D⁺, i.e. how misaligned every phase in the range
  must be, on average, to close the deficit.

**Decision rule.** CLOSED BY ARITHMETIC (FAIL, with the numbers) at a height iff M_hi(T) < D_lo(T), certified on ball ends.
Room left iff M_lo(T) > D⁺_hi(T). Otherwise that height is OPEN (pre-check undecided).

**Quadrature (rk4/RULES 2026-11-07).** C_φ(a) for the cosh witness (rk3/H Cfun/C0, a closed form) is tested against direct
numerical integration of ∫φ(x)φ(x + a)dx (Arb integrate) at ≥ 3 points, including small L (L = 0.5, 1, 5.4375; several a). The
summed ρ(L) is regressed against rk3/H out/ceil_even_*.json at L = 5, 5.4375, 8 (rk3/H ships no test file; the regression is the
substitute, stated). FAILS must be 0, or nothing is CERTIFIED.

**Registered predictions (pre-check).**
- P1. L_ceil(1e100) = 5.4375, y_ceil = 52839 (regression to rk3/H). L_ceil(1e1000) = 7.75 (allowed 7.6875–7.8125), y_ceil ≈ 5.4e6.
- P2. D(1e100) ∈ (0, 15]; D(1e1000) ∈ (0, 160] (one grid step of ρ is ≈ 6% of e^L).
- P3. M(1e100) ≥ 100 and M(1e1000) ≥ 1000; M/D⁺ ≥ 10 at both. **So the pre-check does NOT close D2; the read proceeds.**
  Probability 0.97. A CLOSED-BY-ARITHMETIC outcome would mean my reading of frame (A) is wrong, and I report it before reading.
- P4. s_max < D⁺ at both heights (one forced prime cannot close the deficit) and K_min ≥ 10. So even a DT-D2 PASS of the
  "some p" form would not by itself close the ceiling; any PASS is reported with s_max and K_min attached.

## 3. Step (2): the read, scored by DT-D2 (PLAN §3 with bb's N-1 wording)

- **PASS** = a CITED-READ unconditional theorem forcing, for every T in a stated region-B range, misalignment ‖T log p/2π‖ ≥ δ₀ on
  p ≤ y for some y with y_real(T) < y ≤ y_ceil(T), constants explicit; OR an alignment-HEIGHT lower bound (alignment δ on all
  p ≤ y forces log t ≥ f(y)) with f(y_ceil(T)) > log T. **What a success looks like, so G-6 can check it is passable:** e.g.
  "for t ≥ t₀, max_{p ≤ (log t)²}‖t log p/2π‖ ≥ 1/100", or "‖t log p/2π‖ ≤ 1/20 ∀p ≤ y ⇒ log t ≥ c·y^{1/2+ε}". Either would
  score PASS (then STOP).
- **FAIL** = nothing beyond the trivial VK bound at N = (log t)² (rk3/H/MEMO.md:243–245) in the sources read.
- **Calibration** = alignment-REALISATION results (Dirichlet/Kronecker/resonator constructions) pushing y_real up inside
  (y_real, y_ceil). Recorded, not PASS.
- **Presumptive error** = misalignment at y ≤ y_real (§1).
- **OPEN** = a needed source not read.

**Controls (scored with the same rubric BEFORE the sources; a control that mis-scores voids the rubric until fixed).**
- Positive 1: RH-conditional Cor O′_T (rk3/H/MEMO.md:176–184) must score **PASS-CONDITIONAL** (forces misalignment at every T on
  n ≤ e^{2L′}, explicit, but assumes RH).
- Positive 2: the F analogue, Theorem F-5 (rk3/F/MEMO.md:240–252; least split/non-split place at q^m ≍ (2g)², from Weil) must
  score **PASS** in its own frame (unconditional theorem, y_ceil-scale, explicit).
- Negative 1: H-R, Theorem R (rk3/H/MEMO.md:218–235) must score **calibration**, not PASS (it realises alignment; it forces none).
- Negative 2: DH by name (no Euler product; Λ_DH(3) = −0.31209, CITED-RECORD orth2/tensor/MEMO.md:182). Any candidate whose
  hypotheses DH also meets must score **FAIL (scope)**: DH has off-line zeros, so a PASS-shaped input valid for DH proves too much.
- DMV: generic Beurling primes are Kronecker-alignable on any finite set; a candidate using only Beurling-type axioms must score
  **FAIL (scope)**. A valid PASS must use the arithmetic of the integer primes.

**Sources.**
- Already read (CITED-RECORD from rk3/H §4, re-read at source where on disk): GS math/0501232 (rk4/M/refs/math_0501232.txt),
  Soundararajan 0708.3990 (wall3/R/refs), Bellotti 2306.10680 (wall3/P/refs), Chandee–Soundararajan 0908.2008 and
  Dong–Wang–Wang–Zhang 2608.31060 (not on disk; record only).
- Added by PLAN: wall3/R/refs/1507.05840, 1704.06158; rk4/M/refs/math_0501232.
- **Not on disk: LLS 1309.3595, Graham–Ringrose, Montgomery's GRH Ω, AMM. Fetched ONLY on the lead's word** (alphaXiv or
  arxiv.org). A source not read scores OPEN, not FAIL.

**Registered expectation (D2).** PLAN's: FAIL ~0.9, PASS ≤ 0.03, OPEN ~0.07. Mine: FAIL on the sources read 0.85, OPEN 0.13
(mostly unread sources), PASS 0.02. Expected reading: the on-disk sources are realisation (calibration) or RH-conditional results;
the χ-analogues (LLS, Graham–Ringrose, Montgomery) are conditional or realisation results too (FROM MEMORY, not load-bearing).

## 4. Budget and rules
≤ 0.5 CPU-h, ≤ 4 workers, OPENBLAS/OMP/MKL threads = 1, venv314 python-flint. Write only in rk5/D2/. No git, no Lean, no
subagents. Pre-edit copies of any memo revised after a report. (Derived sign lost) statement in the memo.
