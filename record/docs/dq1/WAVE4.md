# DQ-1 wave 4: recursive combination (brief, 2026-11-01)

**Decision (the user, 2026-11-01).** "keep going. these patterns of thought are yielding abundantly. we must refine and expand
these approaches for better recursive exploration."

conjecture1_proved = False is a status, not a prediction. Nothing below is progress on RH until a gate says so.

## 1. The method, refined: the loop every agent runs
1. **Attack.**
   - State the target exactly.
   - Read the sources at source, labelling each claim CITED-READ, PROVED or FROM MEMORY. Nothing FROM MEMORY may be load-bearing.
2. **Obstruction → workaround → attempt, recursively.**
   - For EVERY obstruction, write a creative way around it and ATTEMPT it: a derivation, a pilot computation, or a Telperion or Arb
     certificate.
   - If the attempt meets a new obstruction, recurse at least two levels.
   - "Dead" is never an endpoint. "Located, with the next attempt named" is.
3. **Combine.** Before closing, check the asset ledger (§3) for an asset that supplies what your blocker lacks. Name every
   pairing you see, even ones you don't pursue.
4. **Certify.**
   - Certificate-shaped steps go through Telperion or Arb.
   - Run a cheap pilot first and measure the cost. Never extrapolate a cost from estimates alone.
   - Calibrate against the zoo fakes (DH, EP5/EPQ2, G/Gdiv, H, TW, the 2/5 function, Leech, Z1, Z2, F₃[T], the Knopp Z_{s0}).
5. **Hand off.** Close the memo with:
   - an obstruction | workaround | outcome | next table;
   - NEW ASSETS and NEW BLOCKERS, each one line with file:line, for the ledger;
   - a Lean statement layer.

## 2. Soundness checklist (bugs bb actually found; check every one before claiming "certified")
- **R-round.** Lower bounds round DOWN and upper bounds round UP, including every float() of an Arb endpoint, every quoted
  decimal, and every config string. Assert arb(string) ≥ sup (or ≤ inf).
- **R-box.** An enclosure must be valid over the WHOLE box, not just at its midpoint, in every variable.
- **R-cover.** Covering arguments: check that boundary curves are monotone between the grid endpoints, or split at their extrema.
  Check that excluded regions are excluded by an Arb test.
- **R-vac.** Telperion `prove` on a closed input emits a vacuous `0 ≤ c`; always read the emitted statement. In Lean, watch for
  unused variables, universal binders over ranges where the statement fails, and junk values (Γ at its poles, tsum of a
  non-summable series, integrals of non-integrable functions, deriv of a non-differentiable function).
- **R-prec.** In Lean, `∫ x, f x - c` parses as ∫(f − c), because the binder has precedence 60. Parenthesise.
- **R-asrun.** Archive the as-run code and its md5 next to every certificate. Mark superseded or void outputs in place.
- **R-label.** COMPUTED (float) is not CERTIFIED. A float "worst value" at a bisection stop is not a margin.

## 3. Asset ledger (new since wave 3; read the memo before using)
- **Certificates:**
  - X1: full-class Weil λ_min at L = 1.0 / 17/16 / 1.15 with matched upper bounds, plus the compressed prime-operator pipeline
    (memo 1a36b1d3).
  - X2: full-class twist brackets (194b3384).
  - P2: Arb m_X windows at 1e13 and 1e20, and M3-iso. The 1e13 1000-wide run is in progress (b6f9cfc7).
  - C2: unconditional large-conductor Λ_χ bound, plus Lemma Z′, the G1 Arb certifier, LX and STL (P5 e3676c4c).
  - X3 A1: Bessel-free Rouché (c75f2257).
- **Theorems:**
  - G3/P7.1 (P1), Theorem C (X2): degree-1 positivity collapses to ζ;
  - Theorem M + O28 (P2), Theorem A′ + Lemma C′ (P3);
  - P4's route-B reduction and its Atkinson-class closure;
  - W-B (X4);
  - Lemma F's converse plus faithfulness (S1, cosh flow), Lemma H′ (S1 homotopy);
  - Lemmas HC/CI (S2);
  - Lemma E = KT75 (S4), with BG per-operator coverage;
  - R2*/QGRH ladder (S3).
- **Fakes, all certified:** the 2/5 function, Leech, EP5 points, Z1 (Gaussian window), Z2 (ray class mod 7), F₃[T], plus the
  Knopp Z_{s0} (float, closest fake).
- **Lean:** 116 proved in dq1/LEAN (bb: about 23 content-free).

## 4. Wave-4 targets (one agent each)
- **Y0, matrix v2 (recursion bookkeeping).**
  - Refresh X0's blocker/asset matrix with the §3 ledger plus every closed memo's NEW ASSETS and NEW BLOCKERS.
  - Find second-order combinations: an asset produced in wave 3 meeting a blocker from wave 3 or earlier.
  - Rank them, and write the wave-5 split.
  - Also record the "located obstruction" families that now recur across several agents (the location-free eigenvector; the
    isolation/cluster clause; the h-side/faithful-vs-easy dichotomy). These are candidates for a CORE line.
- **Y1, X1's ladder toward a NON-banking separation.**
  - X1's certificates use RH up to 11000. Design the zero-FREE rung: prime-side plus operator bound only, with no zero input.
  - Push toward L where DH fails (onset 1.71–1.75). X1 estimates ~5e4 modes at 1.75.
  - Pilot the smallest L at which a zero-free certificate is possible, measure the cost, and find the bottleneck. Then attempt
    the way around it: better Schur weights, a smooth split, Legendre compression, a block structure.
  - A certified ζ-positive / DH-negative window with NO zero input would be a genuine separation statement. It would still
    not be RH, but it would be ζ-specific.
- **Y2, P2 × X1: the cluster clause.**
  - P2's M3-iso excludes only displacement-isolated zeros. X1's all-test-function window does not need isolation.
  - Combine them into a zero-free certificate type above 3e12 that excludes CLUSTERS of strongly off-line zeros in a window,
    or locate exactly what blocks it.
  - Calibrate on DH's certified off-line zeros.
  - If it works, it gives certified zero-free regions where RH has not been verified: a new kind of verification result.
- **Y3, C2 for all conductors.**
  - C2 gives Λ_χ < 9/32 unconditionally for m ≥ 1e8.
  - The published paper gives ≤ 9/32 for all m, via OpenAI's 7/8 (kernel-checked). FGMPS give 0.2978 for m ≤ 400.
  - Attack the middle range: can the contraction plus G1 machinery, with explicit small-m constants (or a different p, or a q₀
    from 7/8), give Λ_χ < 9/32 strictly for EVERY real primitive χ? Or a uniform improvement on 9/32?
  - Locate the worst conductor range and attempt it.
- **Y4, the location-free eigenvector requirement: the shared (c) obstruction.**
  - S4 §12.1, S2 (Knopp), S3 (R2*), S1 (excursion rule) and P2 (Theorem M) all end at the same place. A proof needs an object that
    sees EVERY zero whatever its location AND has a sign. Every candidate on record has one of the two, never both.
  - Attack that statement head-on. Is there a structural theorem that the two properties are incompatible for any construction
    from a given class (a no-go)? Or is there a candidate class that escapes, e.g. Krein spaces with a controlled negative index,
    or a de Branges chain with a monotone parameter?
  - Either outcome is valuable: a proved no-go is a CORE line, and an escaping class is the next wave's target.

## 5. Rules (as for the earlier waves)
- **Telperion:** `cd [Telperion checkout] && PYTHONPATH=src python3 -m telperion.cli <verb>`, pure-Python verbs or
  imported pure-Python modules only. Never [Telperion checkout].
- **Lean:** goes to the lead (who builds via leanlock and plain lean in [local tools]/lean-env). Never lake.
- **Compute:**
  - jobs ≤ 30 min, at most 4 workers unless the lead raises it, BLAS threads pinned to 1, DONE files, foreground waits, no pgrep;
  - a pilot first, then report the measured cost;
  - anything over ~4 CPU-h goes to the lead, then the user.
- **Scope:** read-only outside your own output directory. No git, no external code run, no subagents. Write to scratch directory,
  never /tmp.
- **Reporting:** your final message is your report (subagents return text; the lead writes any report files). The memo itself
  is your working file in Y<k>/.
