# W4 -- bank the next window (WW-1, 2026-10-17)

Track W4 of round WW-1 (PLAN.md md5 3bf25dc5 with Addendum 1; lead's redirect messages of 2026-10-17 and KT-WW1 v2's
"tighter minorant first"). conjecture1_proved = False.

**Framing (the lead's, adopted verbatim in spirit).** Everything in this memo is certification engineering. By the
recorded decision (gates/kwin2_one_prime_decision.md, 2026-10-11) rungs below L ~ 1.86 cannot separate zeta
from Davenport-Heilbronn, and per PR #604 a finite-window Weil positivity certificate samples the low zeros and
constrains none of them. Nothing W4 builds carries information about the zeros.

Labels: PROVED (kernel-checked in this worktree, axiom guard printed), COMPUTED (exact-rational mirror or mpmath, this
session), CITED-READ. Worktree [Arda checkout], branch lean/kwin3-window-log3 off main d612435cb. Nothing pushed.
No existing module edited; lakefile.toml carries one appended `[[lean_lib]] KWin3` entry (not in defaultTargets).

## 0. What was asked, in order

1. (Brief) extend KWin2's full-class window 2L <= 1 toward 2L <= log 3 = 1.0986; feasibility plan first.
2. (Addendum 1 / lead) the decision governs: no monolithic certificate at 2L <= 1.098; FIRST re-emit L = 1/2 in a split
   form and compare peak memory with the existing 19 GB / 50 CPU-min certificate; measure minorant and head cost apart.
3. (KT-WW1 v2 / lead) before any extension past L ~ 0.53, a tighter Psi_0 minorant with gap well below 5.6e-8; if chunked
   sums cannot deliver it, say so and stop.

Sections 1 (feasibility), 2 (probe), 3 (minorant), 4 (windows banked) answer these in that order.

## 1. Feasibility (COMPUTED; scripts and logs in out/)

Mirror: hodge1_gen.KPar (PR #710's exact-rational mirror of KWin2_Data) driven by out/kwin3_scan.py; logs out/scans/.
Sanity: at L = 1/2 it reproduces KWin2_Par12's even head eigenvalue 4.4972e-7 (header 4.50e-7) and odd 1.0677e-4.

**1a. The minorant gap** Psi_0(t) - wpoly_i(t) (Psi_0 from mpmath's digamma; 9 points per piece of Par12's 11 pieces):

| Nser | gap at t = 0 | gap at t = 40 | of which gamma bound |
|---|---|---|---|
| 400 | 9.80e-7 | 5.6e-6 | 7.9e-9 (gamUp32) |
| 1200 (KWin2_Par12) | 1.168e-7 | 2.5e-7 | 7.9e-9 |
| 4800 | 1.53e-8 | 1.9e-8 | 7.9e-9 |
| 9600 | 1.02e-8 | 1.2e-8 | 7.9e-9 |

Series part ~ 0.17 / Nser^1.93 (9.72e-7 -> 1.09e-7 -> 7.4e-9 -> 2.3e-9); the rest is the gamma bound. The gap enters
the floor one-to-one (a uniform lower shift of the symbol on [0, T]). Par12's header value 1.2e-7 is confirmed.

**1b. The second loss, the frequency cut T** (constant floor beta0 = betaStar(L, T) for t > T in KWin2_Split.Q_ge_Rb).
Even-sector head eigenvalue of the certificate's pencil (headMat with lam = 0 against piLo G), T = 40:

| L | truth (e9 Legendre, n -> inf; ONE_PRIME_WINDOW) | Nser = 1200 | Nser = 4800 |
|---|---|---|---|
| 0.500 | 9.37e-7 | 4.497e-7 | 5.523e-7 |
| 0.525 | 2.72e-7 | 4.885e-8 | 1.514e-7 |
| 0.530 | 2.08e-7 | -3.9e-9 | 9.87e-8 |
| 0.535 | 1.53e-7 | -5.0e-8 | 5.21e-8 (5.95e-8 with gamUp64) |
| 0.540 | 1.07e-7 | -8.5e-8 | 1.71e-8 |
| 0.549 | 5.65e-8 | -1.07e-7 | -4.7e-9 |

N (31 -> 39) changes nothing to 8 digits: the monomial head basis is converged. T does: at L = 0.549, Nser = 4800 the
even eigenvalue is -4.7e-9 (T = 40), +8.7e-9 (T = 50), +1.83e-8 (T = 60), +2.61e-8 (T = 80). The T-cut costs ~3e-7 of
the 9.37e-7 at L = 1/2 even at T = 50 (decaying slowly in T).

**1c. The kernel's sum depth** (out/leantest/DepthTest*.lean, .out; under the lock). `decide +kernel` on an exact ℚ
sum over `Finset.range n`: n = 1300 passes; 1500 and 2400 fail with "(kernel) deep recursion detected"; 4800 "got
stuck"; `List.foldl` and a structural-recursion helper fail likewise. A CHUNKED double sum of 16 x 300 = 4800 terms
PASSES; a 4800-term ℕ sum passes. So Par12's header ("Nser = 1500 gets decide stuck") is a hard limit, and chunking is
the remedy (section 3).

**1d. Verdict on 2L <= 1.098.** Not reachable with the minorant lever alone, even at Nser = 4800 (even eigenvalue
-4.7e-9 at T = 40). It needs BOTH the deep minorant AND T >= 60 (then N >= 48, Mt >= 54, 15 pieces, comb degree ~170):
a certificate several times the size of the L = 1/2 one, floor ~1e-8 to 2e-8, no information about the zeros. The
staged pipeline (section 2) makes its memory plausible (stages scale with the data), the CPU time is hours. This W4
did not start it; the decision's bar for it is the lead's call (section 5).

## 2. The probe: L = 1/2 re-proved by the staged pipeline (PROVED; cost measured)

**Statement reproduced.** `KWin3.windowFloor12S : WeilWindow.WindowFloor (1/2) (7/20000000)` and
`KWin3.weil_positivity_window12S` (the explicit-binder shape of weil_positivity_window_half), same types as KWin2's
`windowFloor12` / `weil_positivity_window_half`, proved by a new route in new files only.

**Route (the split).** The memory of KWin2_Cert12E is spent computing the head matrix (the minorant's moments and the
moment-transform matrix WB), not in the final LDL^T; HODGE-1 (PR #710, Hodge1_KPenM / KPenW) cut its 36 GB monolith to
<= 10 GB per declaration by passing exact rational DATA between kernel stages. KWin3_Staged is that split for KWin2's
own pole-bearing head matrix `headMat` (`headMat_eq_W` is `rfl`; `headPSD_of_staged` feeds KWin2_Window's
`windowFloor_of_cert` unchanged):
* stage 1, MINORANT: KWin3_Rows12 (data: 11 pieces x 72 moments per sector), Rows12E / Rows12O (one `decide +kernel`
  per piece re-derives `pieceRow P12 par i`);
* stage 2, HEAD: KWin3_WB12, KWin3_B12 (data: WB as 36 x N rationals; the rounded, shifted head matrices at R = 70
  and the negative control's), Cert12E / O (five 8-row blocks check WB against `WBmatM`, four blocks check
  `roundShift (headMatW ...)` against B), Cert12N (the control's B at lam = 46e-8);
* stage 3, LDL^T: Ldl12E / O (`psdCert B N = true` on the literal, then `certE12S : HeadPSD (headMat P12 0 31 lamE12) 31`),
  Ldl12N (`psdCert BN12 31 = false`, hence `psdCertR (headMat P12 0 31 (46/10^8)) 31 70 = false`, KWin2_Cert12N's control
  through the new route);
* KWin3_Window12S: structural checks, side conditions, `2L <= log 3` from the kernel-checked `expUp (1/2) 20 ^ 2 <= 3`.

**Cost** (this Mac, `lake build <module>` one module at a time under the lock, /usr/bin/time -l max RSS of the
process tree, wall clock; the import baseline is ~5.5 GB; out/probe12_costs.txt):

| stage | module | wall | max RSS |
|---|---|---|---|
| data | Rows12 / WB12 / B12 | 44 s / 24 s / 16 s | 5.4-5.5 GB |
| minorant | Rows12E (11 pieces, even) | 114 s | 8.21 GB |
| minorant | Rows12O (11 pieces, odd) | 154 s | 8.29 GB |
| head | Cert12E (5 WB blocks + 4 B blocks) | 447 s | 8.30 GB |
| head | Cert12O | 555 s | 8.07 GB |
| head | Cert12N (4 B blocks, control) | 44 s | 7.09 GB |
| LDL^T | Ldl12E / Ldl12O / Ldl12N | 30 s / 26 s / 8 s | 9.27 / 8.61 / 5.49 GB |
| window | Window12S | 40 s | 9.05 GB |
| total | (sequential) | ~24 min | peak 9.3 GB |

Reference: KWin2_Cert12E monolithic ~50 CPU-min, ~19 GB (Par12 header). So the staged route reproduces the L = 1/2
theorem at a peak of 9.3 GB (3.8 GB above the import baseline) against 19 GB, in about half the time. Minorant cost
and head cost separately: ~2.8 GB / 2-2.5 min per sector for the minorant rows; ~2.8 GB / 7-9 min per sector for the
head (WB + B blocks); LDL^T ~3.8 GB above baseline, 30 s.

**On the decision's own three-step form** (LDL^T of M on the pole hyperplane, tail, one Schur scalar): it changes only
the LDL^T stage (a comfortable 1e-3 margin would allow a shallower rounding than R = 70) and needs a new soundness
lemma (bordered-form Schur complement over ℝ with rational data); it cannot touch the moment / WB cost, which is where
the memory is. Measured, the LDL^T stage is 30 s and 3.8 GB above baseline, so that split is not worth building. The
staged data-passing is the split that matters; it is what section 2 delivers.

**Axiom guard** (KWin3_Guard, `lake build`): certE12S, certO12S, cert12S_negative_control, side12S, windowFloor12S,
weil_positivity_window12S all `[propext, Classical.choice, Quot.sound]`. No sorry, no native_decide, no new axiom.

## 3. The minorant (PROVED where marked; the lead's first deliverable)

* KWin3_Chunk (PROVED, light build): `sum_range_chunked` (chunks of 300, count N / 300, remainder N % 300, from
  `Nat.div_add_mod` and `Finset.sum_range_add`; no side condition), chunked `HNrC`, `gAltC`, `globListC`,
  `wpListC`, `momPieceC`, `pieceRowC`, each proved equal to KWin2_Data's (`pieceRowC_eq`). A deep-Nser certificate checks
  `pieceRowC P par i = rows_i` in the kernel and transports to `pieceRow`; nothing in KWin2 is edited.
* KWin3_Consts64 (PROVED, light build): `gamma_le64 : gamma <= gamUp64` = gamma + 5e-10 (a_64; KWin2's gamUp32 is
  gamma + 7.9e-9), same route as KWin2_Consts.gamma_le32.
* Gap achieved (COMPUTED, out/scans): Nser = 4800 with gamUp64: ~8e-9 at t = 0 (7.4e-9 series + 5e-10 gamma), i.e. a
  factor 7 below the L = 0.549 floor 5.6e-8 and 15 below Par12's 1.17e-7. Nser = 9600 would give ~3e-9.
* Kernel evidence that the deep minorant evaluates: section 4's Rows1072E / Rows1072O (Nser = 4800 through `pieceRowC`).

## 4. Windows banked (PROVED)

| window | module | floor | even head eig. (N) | odd (N) | control | minorant |
|---|---|---|---|---|---|---|
| 2L <= 1 (probe) | KWin3_Window12S | 3.5e-7 | 4.497e-7 (31) | 1.068e-4 (29) | lam 46e-8 false | Par12, Nser 1200 |
| 2L <= 1.05, L = 21/40 | KWin3_Window2140S | 4.2e-8 | 4.885e-8 (33) | 2.98e-5 (31) | lam 50e-9 false | Par12, Nser 1200 |
| 2L <= 1.07, L = 107/200 | KWin3_Window1072S | 4.9e-8 | 5.954e-8 (33) | 2.09e-5 (31) | lam 63e-9 false | Nser 4800 chunked + gamUp64 |

* `KWin3.windowFloor2140S : WindowFloor (21/40) (21/500000000)`, `weil_positivity_window2140S` (every L <= 21/40):
  KWin2_Par12's data with l = 21/40, Cp = 1.0351, Mt = 38, lamE = 44e-9, lamO = 25e-6, R = 70; `2L <= log 3` from the
  kernel-checked `expUp (21/40) 20 ^ 2 <= 3`. Guard lines all standard axioms. (Built as part of `lake build
  KWin3_Guard` in parallel with the probe, max RSS 10.2 GB; this preceded the lead's "minorant first" order, which
  arrived while it was building.)
* `KWin3.windowFloor1072S : WindowFloor (107/200) (49/10^9)`, `weil_positivity_window1072S` (every L <= 107/200): the
  deep minorant (Nser = 4800 through KWin3_Chunk, gamma_le64), l = 107/200, Cp = 1.0366, Mt = 38, lamE = 52e-9,
  lamO = 18e-6, R = 70. PROVED: chain finished 2026-10-17 16:52; guard lines certE1072S, certO1072S,
  cert1072S_negative_control, side1072S, windowFloor1072S, weil_positivity_window1072S all `[propext,
  Classical.choice, Quot.sound]` (out/guard_1072.txt). This is the minorant deliverable evaluated in the kernel: the
  even head eigenvalue at L = 0.535 is -5.0e-8 with Par12's Nser = 1200 minorant and +5.95e-8 with the deep one.
  Cost (out/w1072_costs.txt; sequential, max RSS incl. ~5.5 GB baseline): Rows1072E 278 s 10.9 GB, Rows1072O 244 s
  10.9 GB (the deep minorant costs 2.4x the time and +2.7 GB of the Nser = 1200 rows), WB/B data 17 s / 9 s,
  Cert1072E 197 s 8.8 GB, Cert1072O 185 s 8.7 GB, Cert1072N 63 s 7.4 GB, Ldl1072E/O/N 38 / 29 / 8 s (10.0 / 9.3 /
  5.5 GB), Window1072S 51 s 9.6 GB; peak 10.9 GB, ~22 min. (A first launch failed in 8 s on a missing
  `import KWin3_Chunk` in the generated Rows modules, out/w1072 attempt 1; fixed in the generator.)

Both new windows are numerically far below the truth (2.72e-7 at 0.525, 1.53e-7 at 0.535): the T = 40 cut takes the
rest (section 1b).

## 5. Does (c) clear the decision's bar, and what about 0.549?

The staged route reproduces the L = 1/2 theorem at 9.3 GB peak (well under 19 GB) and ~24 min; the minorant tightens to
~8e-9 by chunking and the kernel accepts it (section 4). So the decision's two preconditions for "the 0.549 extension
becomes cheap enough" are met for memory and for the minorant. What remains is the T-cut (section 1b): at T = 40 even
the deep minorant leaves L = 0.549 at -4.7e-9; T = 60 gives +1.8e-8, T = 80 gives +2.6e-8 before rounding and tail
losses. A 2L <= 1.098 certificate is therefore a T >= 60 certificate (N ~ 48, Mt ~ 54, 15 pieces, comb polynomial of
degree ~170, four or five more row-block lemmas in KWin3_Staged), estimated 3-5x the data of the L = 1/2 build per
stage: feasible in memory on this Mac by the staged route, hours of kernel time, floor ~1e-8. It carries no information
about the zeros. **The lead APPROVED it (message of 2026-10-17, after the 1072 result), at lower priority than the M0 and
edge-chunk probes under the same lock.**

**Design (COMPUTED, `kwin3_gen.py win1098`, all pre-check mirrors true: parCheck, brkCheck, pieceCheck, minCheck,
combCheck, sideCheck, tailCond both sectors).** l = 549/1000; T = 60 with beta0 = 1.2594 <= betaStar(0.549, 60) =
1.25953 and S0 = 7.65, xT = 3.4013 >= log 30; 15 pieces (Par12's 11 plus [40,45], [45,50], [50,55], [55,60]) with
Taylor degrees designed per (piece, Lorentzian) for a remainder <= 1e-13 (rhoR <= 1e-11 per piece; max degree 24 on
the first six pieces, 8-18 beyond); Nser = 4800 chunked, gamUp64; comb polynomial of degree < 140 (Mc = 70, combK =
1.26e-14); Mt = 60, Mp = 8, Econst = 1e-9; even sector N = 55 (head eigenvalue 3.009e-8; lam = 2.7e-8), odd N = 53
(1.02e-5; lam = 9e-6); control lam = 3.1e-8; certified floor 2.6e-8. Row blocks: 8 for WB (Mt = 60), 7 for B (N = 55),
assembled by a fold of KWin3_Blocks.rows_step (scratch-tested against the L = 1/2 blocks, out/leantest/FoldTest.*).
Rounding depth: at N = 55 the monomial Gram matrix is so ill-conditioned (~1e-80) that psdCertR's floor at 10^-70
destroys the Euclidean margin (the Python pre-check returns false for both sectors at R = 70); R is being scanned
upward (90-140) and the emission will use the smallest passing R. Status at the time of writing: see the addendum.

## 6. Files, costs, commits

Worktree [Arda checkout], branch lean/kwin3-window-log3 (off d612435cb). Commits (all local):
* c28a4b556 KWin3_Staged + lakefile entry
* 283af0c02 kwin3_gen.py (generator)
* 1aad59edb the L = 1/2 probe modules (Rows12*, WB12, B12, Cert12*, Ldl12*, Window12S)
* c0b81c14d the 2L <= 1.05 window (Par2140, Rows2140*, WB2140, B2140, Cert2140*, Ldl2140*, Window2140S), KWin3_Guard
* 362c4daa9 KWin3_Chunk (chunked sums) + KWin3_Consts64 (gamma_le64)
* 1f3a4f535 the 2L <= 1.07 window (Par1072, Rows1072*, WB1072, B1072, Cert1072*, Ldl1072*, Window1072S), KWin3_Blocks,
  the guard with all three windows, generator (pre-check mirrors, degTab designer, win1098 design)
* (pending) the 2L <= 1.098 modules once emitted and built; see the addendum.

Memo material: out/kwin3_scan.py (feasibility scans), out/scans/*.log, out/leantest/ (kernel depth tests),
out/build_seq.sh, out/probe12_costs.txt, out/w1072_costs.txt. Generator: telperion/examples/rvm_bridge/kwin3/kwin3_gen.py
(`probe12`, `win2140 --emit`, `win1072 --emit`, `guard --with1072`); design pre-checks (head eigenvalue, tailCond, Cp
side condition, psdCert true/true/false) are printed before any file is written.

Rules kept: builds only via ARDA_LEAN_SLOTS=1 leanlock.sh; df checked before each build (122 GB free throughout);
perl-alarm caps (20-90 min); no process killed; no push; no bare stash; no registry edits; no emoji in code.
