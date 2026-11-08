# Combination wave: one route's blocker, another route's solution (brief, 2026-10-31)

**Decision (the user, 2026-10-31):** "Let's also try combinations of all the prior rounds in creative ways, maybe one routes blocker
shows another a solution."

The framework is the same as the repair wave (REPAIR_WAVE.md):
- a positive mindset;
- for every obstruction, ATTEMPT a creative way around it;
- Telperion wherever a step is certificate-shaped.

conjecture1_proved = False is a status, not a prediction.

## Idea
Every closed round recorded two things:
- **what it LACKS:** its blocker. Examples: a second scale; a sign on the phases; lower bounds on primes (parity); precision; a
  non-translation-invariant positivity; ζ-specificity beyond t = 0.
- **what it HAS:** its assets. These are proved lemmas, certified objects, survivors, calibrators, and structural facts.
  Examples: G and Lemma G1; HODGE-1's p = 2 pole-free L ≤ 9/20; the prime-free window 2L ≤ log 2; Kronecker–Hurwitz; the
  instant-de-crystallisation; the Λ_χ ≤ 9/32 machinery; FF-1's function-field window; CX-1's barrier method; Conrey–Iwaniec's two
  scales; LY-1's line-level survivor; MQ-1's random-energy fact; PAR-1's parity twins.

A combination is a mechanism where round B's asset supplies exactly what round A's blocker says is missing, or where A's blocker is
itself a usable fact for B. SYN-1 conjectured that the walls are four faces of one gap: precision, sign source, phase and direction.
A combination that covers two faces at once, from two different rounds, is the target.

## Phase A: the matrix (agent X0, now)
- **Base.** Start from synthesis/ATLAS.md v2 (every gate up to 10-19) and synthesis/SYNTHESIS.md v5 §1–5 (with KT73 = KT-SYN at
  §5). Extend the base to the later rounds: par1, the G programme (memory note: project_g_programme_closed), dq1 (PLAN, the
  REVIEW_PLAN_DQ1, SYNTHESIS), and any RH-relevant gate dated after 10-19.
- **Build two tables:**
  - BLOCKERS: round, the blocker verbatim with file:line, and its SYN-1 face.
  - ASSETS: round, the asset verbatim, its status (PROVED / CITED-READ / CERTIFIED / CONJECTURED), and file:line.
- **Then the MATCH.** For each (blocker of A, asset of B) pair with a plausible fit, write:
  - the exact combined mechanism;
  - which of (a)/(b)/(c) and which SYN-1 faces it addresses;
  - why it is not already covered by SYN-1's twenty-mechanism classification (SYNTHESIS v5), or what is new relative to it;
  - a first sanity check: does it survive KT-SYN (KT73) on paper, and does each zoo fake fail it at its own axiom?
- **Also look for TRIPLES**, and for "anti-combinations": two blockers that are the same object seen twice, so that solving one
  solves both.
- **Rank the top 8–12 combinations** by plausibility × payoff. For each, give the cheapest first attempt.
- **Output:** dq1/X0/matrix.md.

## Phase B: attempts (agents X1–X4, launched after X0, and after the repair-wave / dive-2 memos land so their new workarounds feed in)
- Each attempt agent takes 2–3 of the top combinations and ACTUALLY attempts them: a derivation, a computation or a Telperion
  certificate.
- The rules are the same as the repair wave: where an attempt fails, attempt a way around the new obstruction, at least two levels
  deep.

## Rules (as dives 1–2 and the repair wave)
- **Sources:** CITED-READ (read at source with the alphaXiv tools, with page or section), PROVED or FROM MEMORY. Nothing FROM MEMORY is
  load-bearing. Earlier memos are records: quote them with file:line, and re-derive anything load-bearing.
- **Computation:** small and local, at most 2 cores, under 30 minutes per job, BLAS threads pinned to 1. No Lean or lake, no external
  code run, no git.
- **Telperion:** `cd [Telperion checkout] && PYTHONPATH=src python3 -m telperion.cli <verb>`, pure-Python verbs only;
  never [Telperion checkout]. Lean statements go under "Telperion statement layer" for the lead.
- **Read-only** everywhere except the agent's own output directory.
- Nothing is called progress on RH until a gate passes.

## Phase B launch (lead, 2026-10-31)
X0's matrix: X0/matrix.md (114581a5). Split, as X0 suggested:
- **X1:** M1 + T1, with M7 as its level-2.
- **X2:** M2 + M9 (T2, T5).
- **X3:** M3 + M4. Coordinate with S4, which owns φ_θ: X3 does M3's dominance law and M4 only after S4 fixes κ.
- **X4:** M5 + M6. Coordinate with P4, which owns route B's DFP terms: X4 does the spectral (Motohashi/Kuznetsov) literature only.

For each: attempt the cheapest first step in §6, then go on, recursing around obstructions at least two levels deep. Output
X<k>/memo.md.
