# DQ-1 wave 5: reassorted combinations and new avenues (brief, lead, 2026-11-01)

**The user's decision (2026-11-01):** "Lets do another round of Dyson-quasicrystal research based off of our last round, with
reassortment of combinations of routes and new avenues to consider, under the same framework of keeping a positive mindset,
attempt a workaround for every obstruction, use Telperion, combine routes."

conjecture1_proved = False is a status, not a prediction. Nothing below is progress on RH until a gate says so.

## 0. What wave 4 left on the table (read before starting; quote file:line, re-derive anything load-bearing)

- **Y0 matrix_v2** (Y0/matrix_v2.md 05088ff2): the ranked Q1–Q8 (§6); the recurring obstructions O-I to O-XI (§4); the
  anti-combinations (§5).
- **Y1** (Y1/memo.md 0438fab0; bb PASS, REVIEW_Y1).
  - Assets:
    - A2–A4: zero-free full-class Weil positivity to L = 1.495, plus ζ+/DH− on V_192 at 1.75;
    - A5: the zero-free class-Gram engine for ζ, DH, EP5, H and Gdiv;
    - A7: a verified Cholesky at m ≈ 1850;
    - A8: Lemma B, which rules out band-local certificates;
    - A9: λ_max twist-invariance.
  - Blockers:
    - B3: the coupled multi-band certificate;
    - B4: the archimedean multiplier for the Γ_C / Γ_R(s+1) fake twins.
  - Y1 itself is now running the full-class L = 1.75 rung. **Do not duplicate it.**
- **Y2** (Y2/memo.md f4b0133c; bb PASS ×3).
  - NG1, the blind wall: below X = √(t/2π), positivity data, or equality data without far-field control, cannot see clusters.
  - bb N-1, the crack: a COMPACTLY supported change is visible at ANY band.
  - Lemma R: periodic rigidity of equality data.
  - Missing theorem (Level 3a): non-periodic, stable local rigidity.
  - The FLINT window: all 4471 zeros in [10¹³, 10¹³+1000] are on the line. **This is a ground-truth window above Platt–Trudgian.**
  - P2's batch holds Arb values of m_{10⁷} on that same window.
- **Y3** (Y3/memo.md 3779ce49; bb PASS; now published as v2.0.0).
  - Results: Λ_χ ≤ 0.27912 (OAI), ≤ 0.49330 (unconditional), < 9/32 unconditionally for m ≥ 1.6–3.6·10⁷.
  - Blockers:
    - K2: small conductor gives a gain ≲ 0.003;
    - K3: the one-step wall at 10^{7.03} / 10^{7.34}.
  - Y3's own "next" pairings: FGMPS barrier × Y3 contraction (direct composition); H-B derivative kernel × Y3 floor.
- **Y4** (Y4/memo.md 9d9dbd1b; bb PASS with corrections; KT76 = KT-LF).
  - Theorem NG; Lemma K (Krein index = #off-line zeros); Theorem HI (RH ⇔ ν₋(R) = 1; ν₋ ≥ 1 unconditional); Lemma J
    (Connes–Consani blocks); Lemma DS.
  - Blockers:
    - B2: HI needs ν₋ ≤ 1 from a Hodge index over ℤ, i.e. the sign source over Spec ℤ;
    - B3: the CCM-on-DH failure test, not run;
    - B4: no visibility-length law;
    - B5: the pilot is float only.
- **The calibrator facts:**
  - κ_DH(1.75) ≥ 2 is CERTIFIED (also zero-free, Y1);
  - windowed parity is OPEN;
  - windowed HI ⇒ κ ≤ 2 (REVIEW_Y4).

## 1. The loop (as in WAVE4.md §1, unchanged)

Run the WAVE4.md §1 loop: attack, obstruction → workaround → attempt (at least two levels), combine (check the ledger),
certify (pilot first, calibrate on the zoo), hand off (an obstruction | workaround | outcome | next table, NEW ASSETS and
NEW BLOCKERS with file:line, and a Lean statement layer).

**Reassortment rule (new this wave).** Every agent must try at least ONE pairing that crosses two wave-4 agents (Y_i asset ×
Y_j blocker, i ≠ j). It must also name one NEW AVENUE: an idea, object or literature not used by any earlier wave, read at source.

## 2. Soundness checklist: WAVE4.md §2 (R-round, R-box, R-cover, R-vac, R-prec, R-asrun, R-label), plus four new checks
- **R-ball** (the B1 lesson): every enclosure's input ball lies inside the function's domain, e.g. no Z_up < 0, no log of a
  ball containing 0.
- **R-dir** (B2): check every bound's direction, upper versus lower, at the point of use.
- **R-tail** (B3): a tail majorant must be integrable over the whole range claimed.
- **R-split** (B4): a domain split must cover with no gap at the seams. Check the seam values explicitly.

**Process rule:** before (re)starting any job, check for live copies with `ps -axo pid,command | grep <script name>`.

## 3. Wave-5 targets (one agent each)

- **Z0: matrix v3 and CORE-line drafts (bookkeeping, desk).**
  - Refresh Y0's matrix with every Y1–Y4 NEW ASSET and NEW BLOCKER and the FLINT ground-truth window.
  - Find THIRD-order combinations: a wave-4 asset meeting a wave-4 blocker from a different agent.
  - Draft CORE-line candidates for O-I to O-XI (with bb's REVIEW_Y4 corrections applied) for bb's review. Do not edit CORE.
  - Do Y0's Q7: the finite-resolution statement as a proved lemma with a Lean statement layer.
  - Rank a wave-6 top 6.
- **Z1: the Hodge-index ladder (Y4 HI × Y1 class-Gram engine × Y0 Q1).**
  - HI says RH ⇔ ν₋(R) = 1 for the pole-included Weil form. Y1's engine certifies Grams zero-free.
  - Target: certified ν₋(R|V_N(L)) = 1 exactly for ζ on a growing ladder of (N, L), against certified ν₋ ≥ 2 (or 3) for DH,
    EP5 and H at the same parameters. That is a zero-free, certified inertia staircase.
  - The monotonicity of ν₋ in N and L (Cauchy interlacing) turns each rung into a statement about all larger classes. State
    exactly what follows and what does not.
  - Emit the Lean side via Telperion's IntervalGramInertia / psd_form at n = 16 and 32 (Y0 Q6). The lead builds.
  - Workaround target: B4 (the visibility-length law) and Lemma K's SKETCH infinite case (Y4 B1).
- **Z2: local rigidity of exact values (Y2 Level 3a × bb N-1 × the FLINT ground-truth window × P2's batch).**
  - Prove a NON-periodic, quantitative local rigidity theorem: equality data at X = 10⁷, plus far-field control, determine a
    zero configuration in a window up to explicit stability constants.
  - Use bb's N-1, that compact changes are visible at any band, as the far-field mechanism.
  - Then test it on the FLINT window: the truth is known there, and P2's Arb m_{10⁷} values exist there. Are the data
    consistent with the verified configuration to the certified accuracy? Would they exclude a planted cluster?
  - Goal: a statement of a new kind, where prime-side exact values certify a local configuration. Or locate exactly what blocks
    it.
- **Z3: unconditional 9/32 for every conductor (Y3 × FGMPS barrier × S1/P5 ladder).**
  - Target: remove OpenAI's 7/8 from Theorem Y3, i.e. Λ_χ < 9/32 unconditionally for EVERY real primitive χ. At minimum, push
    the unconditional wall below 10^{7.03} and lower U1's 0.49330.
  - Attempts:
    - multi-step contraction from q₀ = 1, iterating the floor (K3);
    - composing the FGMPS barrier with Y3's contraction;
    - the H-B derivative kernel with Y3's floor;
    - for small conductor (K2), FGMPS's certified m ≤ 400 data plus a better small-m floor.
  - Calibrate on the χ with FGMPS bounds above 9/32.
  - Anything that would change the published record is reported to the lead first. No publication.
- **Z4: zero-free twist and precision (Y1 × X2 × Y0 Q3 + Q5).**
  - Rebuild X2's twist-tolerance brackets on Y1's zero-free chain, i.e. a certified phase precision with no zero input.
  - Run Q3, the four-prime twist spectrahedron at L = 1.15, now zero-free.
  - Fit Q5's certified precision law with an interval residual.
  - Attack Y1 B3: a COUPLED multi-band certificate, a block-diagonally dominant form that uses the positive band margins Lemma B
    forbids using one at a time.
- **Z5: new avenue: the sign source over Spec ℤ (Y4 B2/B3 × Lemma J × literature).**
  - Read at source:
    - Connes–Consani(–Moscovici) on prolate operators / zeta spectral triples and the semilocal trace formula (2023–26);
    - arithmetic Hodge index (Faltings–Hriljac; Moriwaki; Yuan–Zhang adelic line bundles) as the model for "ν₋ ≤ 1";
    - Deninger's foliated-space programme, for what a Hodge index would need.
  - Run Y4 B3, the CCM-on-DH failure test: build CCM's finite matrices with DH's coefficients and check whether their positivity
    fails for DH at the step their paper uses.
  - Output: a precise statement of which part of a Hodge index over ℤ is missing, with each candidate's failure on a zoo fake.
    Or a candidate that passes the zoo.

## 4. Rules (as earlier waves, plus this wave's compute envelope)
- **Telperion:** `cd [Telperion checkout] && PYTHONPATH=src python3 -m telperion.cli <verb>`; pure-Python verbs or
  imported pure-Python modules only. Never [Telperion checkout].
- **Lean** goes to the lead. Never run lean or lake.
- **Compute (the machine is shared):** REC-1 uses 16 cores and Y1 up to 6.
  - Each Z agent: AT MOST 2 workers, BLAS pinned to 1, jobs ≤ 30 min, DONE files, foreground waits, no pgrep.
  - A pilot first, then report the measured cost.
  - Cap 4 CPU-h per agent; more goes to the lead, then the user.
- **Scope:** read-only outside your own Z<k>/ directory. No git, no external code run, no subagents.
- **NEVER edit anything under [local path] (memory included). Scratch goes in Z<k>/, never /tmp.
- **Sources:** CITED-READ (alphaXiv, with page or section), PROVED or FROM MEMORY. Nothing FROM MEMORY may be load-bearing.
- **Reporting:** your final message is your report. Z<k>/memo.md is your working file. The lead writes any report files.

## Amendment 1 (lead, 2026-11-01, from bb REVIEW_WAVE5_BRIEF 2aa32112). It SUPERSEDES the text above where they conflict.
- **F1 (§0, Z1).** The correct form of HI: RH ⇒ ν₋(R) = 1; ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}; ν₋ ≥ 1 unconditionally. The converse ⇐
  needs Lemma K's infinite case, which is SKETCH (Y4 B1). "RH ⇔ ν₋ = 1" is NOT established.
- **F2 (Z2).** bb's N-1 is a UNIQUENESS statement, not a far-field mechanism and not stability. A compactly supported change is
  distinguishable at any band, but only with the far configuration held fixed, and the difference can be arbitrarily small.
  Use it as the uniqueness half. Get the far field and the constants elsewhere: explicit S(T)/N(T) bounds, zero density, or the
  window itself.
- **F3 (Z1).** Interlacing propagates LOWER bounds to larger classes. So the fakes' ν₋ ≥ 2 extends to every larger class, but
  a ζ rung ν₋(R|V_N(L)) = 1 gives only ν₋ ≥ 1, which is already unconditional. The ζ side is calibration evidence unless it is
  paired with a visibility-length law (Y4 B4). Windowed HI gives κ ≤ 2.
- **F4 (Z2).** The FLINT window is in the FLINT trust class and is local only. Label it so wherever it is used. The zero-side
  prediction for m_{10⁷} sums over ALL zeros, so comparing P2's values with the window needs a certified far-field tail bound
  (R-tail).
- **F5 (Z3).** Results built on Y3 or U1 inherit trust class T3. FGMPS 4.3/4.18 "for every N" is our reading, checked only by the
  auditor. State both labels wherever they are load-bearing.
- **F6 (Z5).** DH has no Euler product. The CCM-on-DH test must say what replaces CCM's local prime data, e.g. DH's
  log-derivative coefficients. Otherwise "fails for DH" may only mean "undefined for DH".
