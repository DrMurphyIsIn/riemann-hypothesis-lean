# CE-1 gate 0: the counterexample side (lead, [session id], 2026-10-19) — FINAL (= recorded draft v6 9ddaf623 + bb's attribution nit; recorded by bb, REVIEW_GATE0_CE1 9767b5bc); CE-1 CLOSED on the user's decision, 2026-10-19

conjecture1_proved = False. All the work is AI work. The results were produced in cloud session [session id]
(the "Riemann contrarian session"), relayed by the user (RELAY_RECORD_2026-10-19.md 467e8b15, with Notes 1-3: ce1_text.tgz 536e45a8, ce1_relay.tgz
138deb2b, both confirmed by the user against that session's transcript; nothing pushed, confirmed by the user); bb did not see them
produced. Reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs. Nothing here disproves or proves RH, and
finding no counterexample is not evidence for RH beyond what is certified. Nothing in CE-1 leaves the team without the user's word.

## Verdict

**No counterexample (no C1, no C2).** The round's outputs are a region statement B (C4), a certified window (C3) and a table of
detection horizons, each in the scope stated below. KT-CE1 item 5 (bb, REVIEW_ITEM5_RELAY_2026-10-19 ea4a9375): C3 REPRODUCED independently and the
adversarial challenge STANDS; controls REPRODUCED; region B PARTIAL (four textual or logical points F1–F4, none changing a
decisive value; F4 noted below); the Odlyzko follow-up REPRODUCED.

## Kill test of record

KT-CE1 v2 = CE-1 PLAN.md §3 as amended by Addendum 1 (in force by Addendum 2, user-approved, U1 "Allow, labelled"), with Erratum 1
(the Λ ⇒ β direction) and Addendum 3 (direct relay route); bb's records REVIEW_PLAN_CE1 361b8607 (in force), bd5f99a6 (erratum),
98061b6a (Addendum 3). PLAN.md md5 at freeze: 1ad9c95f9a9233da8d9faed958186e7c.

**Stop rule (KT-CE1 §3, verbatim):**

> **Stop rule.** The round stops at its gate when A1 has stated B (or what blocked it), A2 has certified its production window or
> located the failure, and A3 has filled its table — or earlier, at a claimed C1/C2, which stops everything and goes to the user.

**Clause that fired:** the first: A1 stated B, A2 certified its production window (reproduced by bb, item 5), A3 filled its table. No C1/C2.

## Closure rule (CORE.md :40–44, verbatim; file 263fc7da)

> A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with the
> failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real weights;
> BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros (Platt 2016;
> Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a kill test is
> passed by a mechanism that also passes the calibration set.

CE-1 proposes no mechanism toward RH; read for CE-1 (KT item 2), the calibration is the A2 pipeline's: Davenport–Heilbronn
(no Euler product) is the positive control and ζ in the verified range the negative control.

## Gate 0 question (KT-CE1 §3, verbatim) and answers

> **Gate 0 question.** (a) What is the exact region B in which any counterexample must lie? (b) Is every zero in A2's window on the
> line, certified? (c) For each RH-equivalent criterion, what is the detection horizon, and is any search below it meaningful?

**(a) B (C4; CE1_MEMO §1.1).** If ζ(β + iγ) = 0 with β ≠ 1/2 and γ > 0, then γ > H0 = 3 000 175 332 800 and δ(γ) ≤ β ≤ 1 − δ(γ) (strict
where the classical or Korobov–Vinogradov width binds, in particular at H0; Yang's region is open, F3),
with δ(γ) = max{1/(5.558691 log γ) [Mossinghoff–Trudgian–Yang 2024 Thm 1.3], log log γ/(21.233 log γ) [Yang 2024 Cor 1.2; dropped on log γ ∈ (45.594, 50.132), see F4],
1/(55.241 (log γ)^{2/3}(log log γ)^{1/3}) [MTY 2024 Thm 1.1]}, refereed results read at source in their arXiv versions (MTY's published constants
CITED-SECOND; Yang's JMAA reference not verified by bb); H0 from Platt–Trudgian 2021 Thm 1
(refereed, CITED). The four points β ± iγ, 1 − β ± iγ are all zeros (reflection and conjugation lemmas kernel-checked in CI and rebuilt locally:
CE-1/LR report.md 8c0041e0, recorded REVIEW_LR 40f24667; standard axioms only; Mathlib oleans from the local cache, as in CI). At H0, 0.0062617 < β < 0.9937383, i.e. |β − 1/2| < 0.4937383 (CERTIFIED arithmetic, reproduced by bb; the memo's 7-digit
0.4937382 rounds the wrong way, F2); with F4 applied the binding width is the
classical one up to log γ ≈ 50.132, then Yang's up to log γ ≈ 532141.05, then Korobov–Vinogradov. Non-refereed sharpenings (e.g.
Bellotti–Trudgian–Yang 1/(4.896 log t), preprint) are listed separately (memo §1.4), labelled, per U1. **The de Bruijn–Newman
constant gives no bound on β** (memo §1.2; plan Erratum 1): de Bruijn's theorem runs strip ⇒ Λ only, and its converse fails
(H_0 = z⁴ − 1: y0 = 1, Λ = √3/6 < 1/2).

**(b) The window (C3; memo §2.3).** CERTIFIED, and REPRODUCED by bb (REVIEW_ITEM5_RELAY_2026-10-19 ea4a9375): bb's frozen harness certified
[g_a, g_b] on its own 26 630 points (K = 12 on all four sides, the same single Rosser exception, resolved 4 = 4); bb's recomputation at
all 33 472 relayed keys gave 0 sign disagreements; the two tracks' counts agree in all 20 000 Gram intervals; N(H0) = 12 363 153 437 138;
an adversarial challenge at 320-bit FLINT and in mpmath (non-FLINT, not rigorous) agreed in sign at 460/460 points, including the
rescue neighbourhood. The claim: all 20000 zeros with
g_a < t ≤ g_b, a = 12363153437130, b = 12363153457130, g_a ∈ [3000175332798.574911824343 ± 1.60e-13] < H0, g_b = H0 +
[4671.51004709 ± 1.88e-9], are simple and on the critical line. Method: Riemann–Siegel Z in 128-bit Arb with the remainder bounded
by RSInt.rs_Z_C0' (kernel-checked in CI and rebuilt locally, CE-1/LR; statement matches the memo term for term) (3/5·t^{-3/4}, t ≥ 4250; run at C_R = 1), the phase φ enclosed directly (largest phase
contribution 4.1e-21), an independent path through Arb's ζ overlapping at every point; Turing's method with K = 12 ≥
max(2·Trudgian Cor 2.3, Amberger Thm 2.3) blocks at each end (Rosser runs 43 and 50); one interior Rosser exception rescued.
Consistency with the record: N(g_a) = a + 1 and 7 changes in (g_a, H0] reproduce Platt–Trudgian's 12 363 153 437 138 at H0.
Calibration: DH positive control detected all 8 off-line zeros with 10 < t < 200 (bb reproduced the 8 boxes; the completeness
count 128 = 120 + 8 is the contrarian's) (matching the local catalogue's 4 Spira pairs);
ζ negative control found none; a 997-zero window at 10^12 (inside the verified range) certified. Combined with Platt–Trudgian
(CITED): RH holds up to height g_b ≈ H0 + 4671.5, an extension of about 1.6·10^{-9} in relative height.

**(c) Horizons (memo §3; the contrarian's, not reviewed by bb).** Li: n ≤ H0² ≈ 9·10^24, via Oesterlé's unpublished theorem (CITED-SECOND; not PROVED from B). Robin,
Lagarias, Nicolas: HEURISTIC only (x ≳ H0², i.e. Robin n ≳ 10^(3.9·10^24)); no horizon theorem found. Báez-Duarte, Riesz,
Hardy–Littlewood: no finite horizon (PROVED, logic). Every computed range, ours and the record's, lies far below these horizons, so
no search below them can disprove RH; the reproductions (Robin to 10^7 and on CA numbers with largest prime ≤ 10^8; Nicolas on
primorials with p_k ≤ 10^9; Li for n ≤ 10^4) test the code against the record, with positive controls (Robin's 26 small violators;
two false Nicolas variants) flagged as required; bb's a3 checks REPRODUCED them (Robin's 26, Robin to 10^7, Nicolas to
p ≤ 10^9, both variants, λ_1).

## KT-CE1 v2 items for C3 and C4

For C3 (the window) and C4 (B); no C1 or C2 was claimed, so items 4 and 7's escalation clause are not triggered.

- **0 (statement):** MET. C3 stated with exact Gram indices and Arb balls for g_a, g_b; C4 with explicit δ(γ) and named theorems.
- **1 (rigour):** C3: MET as claimed — every value an Arb enclosure; remainder from the kernel-checked rs_Z_C0' (rebuilt locally,
  CE-1/LR); phase enclosed directly; Turing step from Trudgian 2011 Thm 2.2 (CITED-READ) with K meeting the corrected count
  (CE-1/TC); reproduced by bb. C4: MET — analytic inputs refereed, read at source in their arXiv versions (published constants CITED-SECOND; journal
  references verified as metadata via Crossref, published texts not read); arithmetic CERTIFIED (Arb).
- **2 (calibration):** MET — positive control of the claim's own pipeline (run by the lead for bb's B4; reproduced by bb with byte-identical outputs; ce1/b4_control/README.md 279c0654,
  same code as the deposit): a copy of cal_odl with Z negated at one interior Gram point (both paths) gives 1998 vs 2000 and
  verify_window.py does not certify; end to end, window.py with a mocked Z from which one consecutive zero pair near t ≈ 1131945 is
  deleted reports 198 vs 200 and is not certified, while the same window with the real Z certifies 200 = 200. Sibling positive
  control (argument-principle code, DH: all 8 off-line zeros with 10 < t < 200 detected, matching the local catalogue's
  Spira pairs; reproduced by bb, including the FE partners); negative controls (ζ for 10 < t < 200; windows at 10^12, at t ≈ 1.13·10^6 and 280–2960, the
  last two agreeing with Odlyzko's zeros6). Reproduced differently: cal_1e12's count by FLINT only; cal_odl certified by bb's
  harness; cal_low by the tables only, and it is a code-check window.
- **3 (consistency with the record):** MET — N(g_a) = a + 1 plus 7 changes in (g_a, H0] reproduce Platt–Trudgian's
  12 363 153 437 138 at H0; Platt–Trudgian not exposed to the Turing-constant error (CE-1/TC).
- **4 (equivalence, C2 only):** not applicable (no C2). A3's reproductions carry their equivalence sources (mostly CITED-SECOND),
  labelled.
- **5 (independent check):** MET (REVIEW_ITEM5_RELAY_2026-10-19 ea4a9375). C3: signs at 33 472 exact keys, 0 disagreements; independent Gram/Rosser/
  Turing derivation; independent certification on bb's own points; FLINT third opinion; adversarial challenge STANDS. C4: decisive
  values reproduced, PARTIAL on wording (F1–F4). Shared trust: FLINT's ζ underlies both bb's harness and the relay's Arb path, partly
  offset by mpmath at height and by Odlyzko's zeros3 at t ≈ 2.68·10^11 (bb's harness calibration, all 9800 zeros inside).
- **6 (scope):** MET — C3 stated for its window only; "RH holds up to g_b" only jointly with Platt–Trudgian (CITED); no claim of evidence for RH.
- **7 (governance):** MET — no C1/C2; nothing pushed (user-confirmed twice); nothing has left the team.

## Not established

- Gabcke's 0.127 bound at source (the 10^12 calibration rests on it; production does not); Arias de Reyna 2011 at source (cross-check
  path only); Brent 1979 and Lehman 1970 at source.
- Turing's method (CE-1/TC memo.md c85377f5, recorded REVIEW_TC 54e75f98): Amberger's factor of 2 for the Gram-block form is
  correct (re-derived; the 6π statements of Brent 1979 and Trudgian 2011 are unproved as written, not refuted); Platt–Trudgian
  2021 is NOT exposed (its Turing step is Platt 2017's integral form, with no block count). The window's K = 12 meets the corrected
  11 (Trudgian 2011 constants), and its actual Rosser runs (43, 50) clear every reading, including Lehman's old constants (15).
  Not established: Lehman 1970 at source; PT21's own Turing parameters; H0 remains CITED.
- A whole-environment replay of the Lean (export plus an external checker, as in LV-1's V0c) was not done; the local rebuild
  trusts the cached Mathlib oleans, as CI does (REVIEW_LR L2). The memo's §1.1 row 'and ζ(ρ̄) = 0' cites the wrong lemma
  (riemannZeta_reflect_line_eq_zero states ζ(1 − ρ̄) = 0); the next row's riemannZeta_conj_eq_zero is right; mathematics unaffected.
- Odlyzko comparison: the contrarian reports agreement on 3998 zeros (zeros6 via SageMath; windows at t ≈ 1.13·10^6 and 280–2960; not at 10^12) in a follow-up relay, ce1_followup_odlyzko.tgz caa927dd (relayed and bound by the user, Note 3; REPRODUCED by bb, REVIEW_FOLLOWUP_ODLYZKO 0599d935:
  bb's own harness certifies cal_odl, and bb's own exact comparison against zeros6 fetched from Odlyzko's site AGREES). This is a
  calibration, not a second certificate; Odlyzko's ±4e-9 accuracy is his own statement. Odlyzko's '10^12' table (zeros3) sits at
  t ≈ 2.68·10^11, so no published table could calibrate the 10^12 window.
- **F4 (to the user first; not to leave the team):** in arXiv v2 of Yang's paper the proof of Cor. 1.2 does not cover
  log γ ∈ (45.594, 50.132), where (1.6) is wider than (1.3) and (1.4) but the proof says it "follows from (1.4)". On that sub-range
  B's δ is taken as max(classical, Korobov–Vinogradov), both refereed; since K < C there, δ is the classical width, giving up at most 2.42% relative against Yang's (at
  log γ ≈ 50.1325; 0.79% at 47, 2.36% at 50; bb's Arb arithmetic), and nothing at H0
  is affected (the classical width binds there).
- Memo errata recorded, for the contrarian (bb's F1–F8): the log H0 ball text (F1); the 7-digit rounding (F2); ≤ where Yang binds
  (F3); F4 above; the reflection-row lemma (F5); 'minimum ratio' should be 'maximum' (F6); the '3.4·10^-4' sample is unsupported,
  digest minimum 2.80·10^-3, nothing rests on it (F7); Odlyzko's '10^12' table sits at t ≈ 2.68·10^11 (F8).
- Equivalence theorems for Li, Robin, Nicolas, Riesz, Hardy–Littlewood read at source (CITED-SECOND); horizon theorems for Robin,
  Lagarias, Nicolas (NOT FOUND); Oesterlé at source (unpublished).

## Statuses

- No counterexample. Not progress on RH. conjecture1_proved = False.

## Note (2026-10-19, lead): the user's decisions after the v4 freeze

Relayed by the lead (bb did not see them typed): (1) publication of the window: "Release as data" — a data deposit is staged at
ce1/release/ce1_window_H0_v1/ for the user's review, nothing uploaded; (2) F4: the user will contact the author himself — a
draft note is at ce1/out/F4_note_to_author_DRAFT.md, nothing sent; (3) TC N2: no decision (moot for current knowledge).
