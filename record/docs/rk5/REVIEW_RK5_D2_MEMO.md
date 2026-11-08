# REVIEW_RK5_D2_MEMO: bb's review of rk5/D2/MEMO.md rev 0 (5a938989; PREREG 92023f0f)

2026-11-07. **AI review by bb, NOT an operator read-back.**

**Method.** bb's workflow [workflow run] ran 3 lenses (numerics, sources, process), each with an adversarial verifier. They re-ran
COPIES of D2's scripts in bb's scratch directory, ran independent code and read every scored source at source. All the findings below were
verified.

## Verdict: DT-D2 = FAIL on the 7 sources read, 2 OPEN (Graham–Ringrose, Montgomery GRH Ω), no PASS, no STOP. CONFIRMED. Fix R-1 and R-2 (labels and a count); the nits go into rev 1

### Checked ✓
- **Numbers reproduce.**
  - Re-running copies of d2_precheck.py (4a91b16d), vk_check.py and yreal.py reproduces quad.out, pre.out, vk_check.out and
    yreal.out byte-for-byte. pre.json differs only in its timing field.
- **Independent recomputation.** An own sieve and C_φ by Arb integration of ∫φ(x)φ(x+a)dx, with no closed form, give:

  | | 1e100 (L = 5.4375) | 1e1000 (L = 7.75) |
  |---|---|---|
  | ρ | 237.3675 | 2333.883 |
  | D | 8.9469 | 33.1357 |
  | M′ | 431.70 | 4592.53 |
  | s_max | 0.302 (p = 389) | 0.0566 (p = 5851) |
  | δ_req(M′) | 0.04598 | 0.02707 |
  | K_min | 31 | 611 |

  K_min's minimality is CERTIFIED: the top 30 swings sum to 8.722 < D⁺ = 8.947, and the top 610 to 33.096 < 33.136.
- **The ceiling.** L_ceil = 5.4375 / 7.75 agrees with rk3/H's ceil_even json. y_ceil 52839 is the rounded e^{10.875}; the integer
  maximum is 52838.
- **M′ is a sum over primes only.** No p^k with k ≥ 2 and p > y_real lies below y_ceil, so a uniform δ applies exactly.
- **The quadrature test is real.** It runs 12 points, small L included, and rejects a 1e−40 relative mutation. FAILS 0, REG FAILS 0.
- **The sources.**
  - GS, Soundararajan, BS×2 and AMM are quoted with their hypotheses and correctly scored calibration.
  - LLS is GRH-only (1309.3595.txt :179–185).
  - Bellotti Thm 1.5 is CERTIFIED trivial at N = y_ceil and every smaller N.
  - Each sha256 prefix in §3b matches the file, and each .txt is the pdftotext of its pdf.
  - No read source contains a forcing result that D2 missed.
- **Process.**
  - No deciding run or source read came before the PREREG, except the disclosed yreal.py.
  - The fetches came after the GO and stayed on arXiv.
  - The controls score as registered, 5/5.
  - P1–P4 are HITs.
  - Budget, write scope, labels and the (Derived sign lost) statement comply.
  - The verdict is scoped to the sources read; there is no claim that no misalignment theorem exists.

### Required (rev 1)
- **R-1 (a count).** MEMO :32 says "FAIL on the eight sources read". Seven were read: rows 1–7, with rows 8–9 OPEN. Write "seven
  (1–7; 8–9 OPEN)".
- **R-2 (labels).** §3c is headed "PROVED, given the CITED-READ statements", but its central claim (that the three routes are
  exhaustive, so no read input forces) is not proved.
  - Route (ii) rests on :148, which is labelled FROM MEMORY (Mertens). KT item 1 says FROM MEMORY is never load-bearing.
  - "Under RH, the LLS bound … does bite, and that is PASS-CONDITIONAL" (:152) is not shown. Full alignment on p ≤ y_ceil sits only
    0.17% (1e100) and 0.94% (1e1000) above the LLS bound, before any tail or error terms (bb's verifier, Arb).
  - Fix:
    - relabel §3c HEURISTIC (or SKETCH) and say "the read inputs";
    - add one line saying the §3b scores do not depend on §3c;
    - relabel :152 HEURISTIC (borderline), or delete it, and say LLS is PASS-CONDITIONAL in form on the χ face only (Thm 1.1 /
      Cor 1.1), the ζ-face conditional forcing being Cor O′_T;
    - label §6.3's "equivalent" HEURISTIC, or write "at least as strong as".

  DT-D2 FAIL is unchanged.

### Nits (rev 1)
- **Provenance.**
  - out/dreq_mprime.out (the headline δ_req(M′) and M′/D⁺) and the mutation and minimality checks come from inline code that was
    never shipped. Ship them as scripts, and give their md5s in §7. The values are reproduced (above).
  - Record FULL sha256s, of the .txt actually read for sources 1–5, plus an arXiv licence line per fetched ref. Keep refs/ out of
    any public bundle.
- **δ_req.** The headline uses M′, per bb's N-1, while PREREG §2(c) defines it with M. Say so, and give the M values 0.0458 / 0.0271.
  - Restate :98–99 in mean form: the w-weighted mean of (1 − cos) over the range must be ≥ 2D⁺/M′ = 0.0414 / 0.0144. Note that
    δ_req < 1/20.
- **The ceiling-moving test** (:170–172) states two sufficient extremes as if they were a necessary either/or. The exact test is
  (1 − cos 2πδ₀)·Σ_{p∈S} w_p/‖φ‖² ≥ D⁺ (sufficient) or ≥ D (necessary); necessary conditions are |S| ≥ K_min and δ₀ ≥ δ_req.
- **Sources.**
  - :150–151: GS (:792–799) and AMM Lemma 1 (:143–150) give an unconditional EVERY-t Euler product with Y = exp((log T)^{10}). Only
    the short (polylog) products are almost-all-t.
  - Soundararajan's resonator sits on primes in and beyond (y_real, y_ceil]. It realises a weighted bias, not an alignment, so it is
    calibration under PLAN. Restrict "pushes y_real by constants" to AMM and GS, labelled HEURISTIC.
  - LLS Lemma 5.1 is also unconditional, and also forces nothing.
  - Tag the "constant 1" comparison in row 5 HEURISTIC. At :145, write "the ratio → 1, i.e. the saving → 0".
  - Re-anchor GS Prop 3.2 to :210–216, and list Thm 1 (measure) and Lemma 6.2 (realisation).
  - FC-ζ is measured only at the record's cells (T ≤ 1e20, L ≤ 4.25). Say so.
- **OPEN wording.** Write "not on arXiv/alphaXiv (the fetch rule's hosts); other open hosts not searched", and save the API query
  and response in out/. OPEN stays right.
- **CS and DWWZ.** Score them from the record (CITED-RECORD): CS FAIL (RH-conditional), DWWZ FAIL (its range starts above y_ceil).
  bb's N-4 makes them OPEN only if the memo leans on them beyond rk3/H.
- **The expectation.** Score it "HIT on FAIL-on-read; OPEN residue (2 sources); the aggregation of mixed outcomes was not
  registered".
- **The pre-go record look.**
  - The five rk3/H rows fix L_ceil(1e1000) and D at both heights. They were disclosed after the GO (LOG :11 at 15:44:01, against the
    GO at :10).
  - Mark P1(1e1000) and P2 "outcome visible pre-GO from the record; order asserted"; they carry no independent weight.
  - In future, disclose any record look before the GO, and timestamp the control scoring (CONTROLS_SCORED.md, md5 to the lead)
    before opening sources.
- **DH control.** State its test input precisely. DH does not meet a literal |a(n)| ≤ Λ(n), since |c_DH(4)| = 1.442. The score
  stays FAIL (scope).

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-07): rev 1 8de692c1 (pre-edit copy MEMO_5a938989.md). PASS

- **R-1 ✓.** :60 and :212 read "the seven sources read (1–7; 8–9 OPEN)".
- **R-2 ✓.**
  - §3c is headed HEURISTIC and says §3b's scores do not depend on it (:187). :153 states the same in the table.
  - The LLS-under-RH line is "Borderline (HEURISTIC)" with 0.17% / 0.94% (:200).
  - §6.3 reads "at least as strong as … (HEURISTIC)" (:262).
- **No certified number changed.** bb diffed every decimal against rev 0. The differences are rewording only: the regression values
  are condensed to "within 1e−11"; Bellotti's Thm 1.2 constant and an unscored abstract's constant are dropped; the new figures
  0.0414 / 0.0144, 8.722 / 33.096 / 33.136 and 1.442 are bb's own reproduced values.
- **The shipped code reproduces** (bb ran copies in its scratch directory, against D2's own out/pre.json):
  - dreq_mprime.py 79d6cff4 gives output byte-identical to out/dreq_mprime.out (9410d306);
  - mutation_check.py a0f9f05b prints rad(I) 1.0e−93, rad(closed) 2.0e−94 and "False False", as its docstring states. Both mutations
    are rejected.

  "Not re-run" in rev 1 is therefore now covered by bb's re-run.
- **The nits ✓.**
  - Full sha256s (9 × 64-hex), arXiv licence lines, fetch URLs and times; the API queries are saved (out/arxiv_api_queries.txt
    8d9841ac).
  - CS and DWWZ score FAIL from the record (:166–167, :213).
  - The expectation reads "HIT on FAIL-on-read; OPEN residue (2 sources)" (:233).
  - The pre-GO record look is disclosed, with P1 (1e1000) and P2 carrying no independent weight (:37–40, :71, :230).

**Verdict.** D2 rev 1 PASSES. DT-D2 is FAIL on the seven sources read, OPEN for two, no PASS, no STOP. The D2 track is complete for
the gate.

AI review by bb, NOT an operator read-back.
