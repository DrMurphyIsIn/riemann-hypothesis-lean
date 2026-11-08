# RK-4 Phase II track V3: pre-registration (growth input in the multi-height window frame, against Vinogradov–Korobov)

Agent V3, 2026-11-07. Written after the source reads and BEFORE any proof write-up or deciding run. Never edited after its md5 is
sent to the lead; changes go to PREREG_AMEND.md. conjecture1_proved = False. Nothing here is progress on RH.

Binding: rk4/RULES.md; rk4/PLAN.md §4 (KT-RK4 IN FORCE); rk4/PLAN_II.md v1.1 e1bdfd13 (§1 V3; §3 0b, 5c, 6b, 6c IN FORCE);
rk4/REVIEW_RK4_PLAN_II.md cfcbddf4 (P-1 binds: growth for ζ ITSELF only; P-3 quantifiers); rk4/REVIEW_RK4_PHASE_I.md (Ruling 1);
rk4/M/MEMO.md 467d4acf (M-S, M-N, M-C, M-X, M-D functional in MEMO_6f7166bf.md §5); dq1/W1/W1C_memo.md (Thm A, A′, (Iso));
CORE.md v18.4 (Derived sign lost).

Disclosure: while reading Ford's two papers I did the leading-order bookkeeping of §2 PV1 and the band estimate of PV5 in my head.
Those two numbers are therefore not blind. Nothing has been written up or run.

## 0. Frames and the question (fixed now)

- **Frame (A)** = rk4/M's class: W^P_T(φ) = Σ_j a_j W_{jT}(φ), φ the two-bump on [−L, L] (cone N_L(κ)), P ∈ {dlVP, EFS_4, EFS_8,
  Fejér K_4}, certification by the M-N pole law, detection by the M-D functional F(η) = 2a_1 I_η² − K (M0 rev 0 §5), with (Iso)
  REMOVED. Window scale: L ≤ L_cap(T), where L_cap is the largest L at which the pole law certifies (e^L ≍ (A_1/a_0) log T).
- **Frame (B)** = the classical σ > 1 frame: 3-4-1 positivity at s = 1 + δ + ijt, with the growth input entering through Ford's
  zero detector (Lemma 4.1 below), which drops every zero but the target by Re cot ≥ 0.
- **Question.** With growth input in place of (Iso), does frame (A) reproduce VK (up to constants), lose to it (by how much, why), or
  beat it (PRESUMPTIVE ERROR: STOP, report ≤ 8 lines, claim nothing)?

## 1. Every input, and why none is a consequence of the conclusion

The conclusion in question is a zero-free region of VK shape, 1 − β ≥ c/((log t)^{2/3}(log log t)^{1/3}), or anything stronger.

| id | input | where | why it is not a consequence of the conclusion |
|---|---|---|---|
| I1 | Ford 2002 Thm 1: \|ζ(σ+it)\| ≤ A t^{B(1−σ)^{3/2}} log^{2/3} t, t ≥ 3, ½ ≤ σ ≤ 1, A = 76.2, B = 4.45; same bound for \|ζ(s,u) − u^{−s}\|, 0 < u ≤ 1 | CITED-READ wall3/P/refs/1910.08209.txt :36–42 | proved from Vinogradov's integral (Ford Thms 2–3, Diophantine counting) and the Hurwitz approximate sums; no zero enters |
| I1′ | Ford 2002 Thm 2: S(N,t) ≤ 9.463 N^{1−1/(133.66λ²)}, λ = log t/log N, N ≤ t | CITED-READ 1910.08209.txt :162–172 | exponential-sum bound, no zeros |
| I2 | Ford 2002b Lemma 4.1 (zero detector): for 0 < η < π/4, σ − η ≥ ½, 1 ≤ σ ≤ 1 + η, t ≥ 100, S any set of zeros in σ − η ≤ Re ≤ 1: −Re ζ′/ζ(s) ≤ −Σ_S Re (π/2η)cot(π(s−ρ)/2η) + (1/2η)[(2/3)log log t + B(1−σ+η)^{3/2}log t + log A] − (1/4η)∫ log\|ζ(s+η+2ηiu/π)\| sech²u du | CITED-READ 1910.08205.txt :554–580, proof via Lemma 2.2 (:240–330, contour + Hadamard, any finite-order f), Lemma 3.4 (:383–470, from I1 and ζ's integral representation) | complex analysis plus I1; the only zero fact used is "zeros have Re < σ" for σ > 1, which is I3 (Euler product), not a zero-free region inside the strip |
| I3 | Ford 2002b Lemma 3.1: for σ > 1, 1/ζ(σ) ≤ \|ζ(σ+it)\| ≤ ζ(σ); −ζ′/ζ(σ) < 1/(σ−1); ζ(σ) ≤ 0.64 + 1/(σ−1) for σ ≤ 1.8 | CITED-READ 1910.08205.txt :333–372 | Dirichlet series and Euler product (\|μ\| ≤ 1) at σ > 1 only |
| I4 | cot x − 1/x ≥ −0.348x on (0, π/4] | used by Ford (7.11) :1150; I re-CERTIFY it | elementary |
| I5 | Λ ≥ 0 and 3 + 4cos θ + cos 2θ ≥ 0; P ≥ 0 for the frame-(A) family | PROVED | elementary |
| I6 | Frame (A) objects: Weil explicit formula per height, H0 Lemmas H1–H5, the M-N pole law, the M-D functional F, Ξ̄ (W1C Lemma 3.3), two-bump closed forms | CITED-RECORD rk4/M/MEMO.md §2–§5, MEMO_6f7166bf.md §5, m0_lib.py / m0_run.py race_K (imported read-only) | identities plus Hadamard/Binet; no zero-free region |
| I7 | Admissibility constraints for companion configurations (0b), used ONLY to check that a counterfeit configuration is not one ζ provably cannot have: Ford 2002b Thm 5 region 1/(57.54(log t)^{2/3}(log log t)^{1/3}) (:150–155); Bellotti 2306.10680 Thm 1.2 (1/54.004, CITED-RECORD M/MEMO.md :294); MTY 1/(5.558691 log t) (CITED-RECORD M/MEMO.md :291); Ford Lemma 4.2 local count N(t,R) ≤ 1.3478R^{3/2}B log t + 3.752 + (log A − log R + (2/3)log log t)/1.879 (CITED-READ :582–600); W1C window count (CITED-RECORD); explicit density constants ≥ 10²⁰ (CITED-RECORD N/V2_SOURCES.md :30–38) | as listed | these ARE consequences of VK-type theorems, which is legitimate: they constrain the counterfeit, they are never used to derive an exclusion |

**Excluded inputs (P-1, KT 3a, KT39):** every bound for ζ′/ζ, 1/ζ or log ζ inside the strip that rests on a zero-free region; Ford
2002b Thms 1, 2, 5 and Lemma 7.1 as inputs (Thm 2's proof uses "by the Korobov–Vinogradov theorem, M > 0", :1270, and (6.1));
Littlewood-type conditional bounds. Ford's Thm 5, Bellotti and MTY appear only as comparators and in I7.

## 2. Registered predictions (failable)

| id | claim | prediction | falsified by |
|---|---|---|---|
| PV1 | **C-VK (calibration, the standard route).** Frame (B) with I1–I5 only: Lemma 4.1 at s = 1+δ+it with S = {target}, at s = 1+δ+2it with S = ∅, I3 at s = 1+δ, then 3-4-1, excludes 1 − β < ε_V3(t) with ε_V3·(log t)^{2/3}(log log t)^{1/3} → c_∞·B^{−2/3} | c_∞ ∈ [0.012, 0.016] (PROVED asymptotic); certified c(T) := ε_V3(T)(log T)^{2/3}(log log T)^{1/3} ∈ [1/400, 1/150] at T ∈ {3·10¹², 10²⁰, 10⁵⁰, 10¹⁰⁰, 10¹⁰⁰⁰, 10^{10⁴}}; weaker than Ford Thm 5 (1/57.54), Bellotti (1/54.004) and Ford's asymptotic 0.05507B^{−2/3}; weaker than MTY's classical region at every ladder T | c_∞ outside the band; any ladder c(T) ≥ 1/57.54 (→ presumptive error in my chain: STOP) |
| PV2 | **Prime side: growth's exponential-sum source is vacuous at window scale.** Ford Thm 2 is ≥ N (trivial) whenever log N ≤ 6.70(log t)^{2/3}; frame (A) uses log N ≤ 2L_cap(T) | 2L_cap(T)/(6.70(log T)^{2/3}) ≤ 0.35 at T = 3·10¹² and decreasing on the ladder; PROVED for all T ≥ 3·10¹² | ratio ≥ 1 at some ladder T |
| PV3 | **On-line term: growth cannot lower it.** Ξ(a, γ) ≥ ½ log(γ/2π) − 1/δ − δ/e − 1 for a = ½ + δ, γ ≥ 100 (from the Hadamard identity and I3), so the (Iso)-route on-line cost is within O(1/δ) of the true zero mass | PROVED | — |
| PV4 | **Companion need (per detector; NOT a barrier in the P-3 sense).** At the M-D optimum detector of each P at each ladder T, and at targets η ∈ {η*, (η* + ½)/2, ½}: the margin fraction m := F(η)/(2a_1 I_η²) ≤ 0.5, while one companion pair at the SAME displacement η, height offset u* ∈ (0, π/L], has contribution ratio r(u*) := −Re[φ̂(u* − iη)²]/I_η² ∈ [0.98, 1.02] (CERTIFIED). So one admissible companion cancels each such detector. The ∃∀ statement over 𝒟 is V1(a)'s and is not claimed here | m ≤ 0.5 and r_max ∈ [0.98, 1.02] at every entry; the cancelling band in displacement Δ := log(r/m)/(2L) satisfies Δ/ε_Ford(T) ≥ 10 at every ladder T | m ≥ r somewhere (then that detector is companion-robust: report it) |
| PV5 | **Growth supply.** Every growth-derived local count read (Ford Lemma 4.2) is ≥ 3.752 + (2/3)log log t/1.879 > 1 for every R ∈ (0, ¼]: growth never certifies "no companion within R". The only zero-free set growth supplies is the VK region, which lies inside 1 − β < ε_Ford(T) ≪ Δ. The M-C companion (same displacement as a target with ε ≥ ε_Ford, offset u*) satisfies all of I7 (CERTIFIED at the ladder) | PASS at every ladder T | an I7 constraint violated by the companion |
| PV6 | **Scale.** C-VK's optimal Jensen width η_F ≍ ((8/3)log log T/(B log T))^{2/3} and its resolution 1/ε_V3 ≍ Φ(T) := B^{2/3}(log T)^{2/3}(log log T)^{1/3}; frame (A) has L ≤ L_cap = log log T + O(1) | 1/(ε_V3·L_cap) ≥ 100 at 3·10¹², increasing | ratio < 10 |
| V | **Verdict.** LOSES (P = 0.9): with growth in place of (Iso), frame (A)'s detection inequality cannot be closed by any growth input read (PV2 prime side vacuous, PV3 on-line unchanged, PV4/PV5 companions uncontrolled), so frame (A) contributes no exclusion of its own; VK is recovered only in frame (B), at scale Φ(T) ≫ L_cap. The loss is the whole VK region. Reproduces VK in frame (A): P = 0.09. Beats VK: P < 0.01, and that is the STOP rule | — | a frame-(A) detection that survives every I7-admissible companion (then CANDIDATE: STOP) |

## 3. Controls

- **FC-DH(B) (must be refused at the Euler-product input).** DH satisfies I1 (via I1's Hurwitz clause: L(s,χ) = 5^{−s}Σ_m χ(m)ζ(s, m/5),
  so DH obeys (1.2) with A_DH ≤ 150, B = 4.45; PROVED), Lemma 2.2's complex analysis and the functional equation. It FAILS I5 and
  I3: Λ_DH(3) = −κ log 3 < 0 (κ = 0.284079…, CERTIFIED), so the term-wise 3-4-1 positivity is false for DH; named failure: a kernel
  f ≥ 0 supported in (log 2, log 4) makes Σ Λ_DH(n)n^{−1}f(log n)P(t log n) = Λ_DH(3)f(log 3)P(t log 3)/3 < 0 whenever
  P(t log 3) > 0 (CERTIFIED). Predicted: REFUSED, at I5/I3 by name. Also FC-DH(A) = M0's FC-DH (pole law fails for DH), CITED-RECORD.
- **FC-Iso (positive control for my frame-(A) code).** With the companions removed, my evaluation of F reproduces M0's race.json
  widths ε_P(T) to 1e−6 at every ladder entry. Failure means my code is wrong, and PV4 is void.
- **FC-convex (growth is what does the work in C-VK).** Replacing I1's exponent B(1−σ)^{3/2} by a linear one θ(1−σ) in the same
  chain gives only 1 − β ≫ 1/log t (classical shape), PROVED; so the VK shape comes from the 3/2 power.
- **FC-cot.** I4 CERTIFIED on (0, π/4] by Arb subdivision.

## 4. STOP rules

- Any frame-(A) detection that survives an I7-admissible companion, any region beyond VK (c(T) ≥ 1/57.54 in my chain, or a frame-(A)
  width ≥ ε_Ford(T) without companion control), or any unconditional exclusion from frame (A): STOP, report ≤ 8 lines, claim
  nothing.

## 5. Runs and budget

v3_run.py stages: cvk (PV1, PV6, FC-cot), side (PV2, PV3), comp (PV4, PV5, FC-Iso), dh (FC-DH(B)). python-flint 0.9.0,
BLAS/OMP/MKL threads 1, ≤ 2 workers, DONE files in V3/out/. Budget 1 CPU-h; expected < 5 CPU-min. M0's code is imported read-only
with bytecode writing disabled.
