# DQ-1 repair wave: a creative way around every obstruction in the earlier quasicrystal rounds (brief, 2026-10-31)

**Decision (the user, 2026-10-31):** "Let's also apply the same framework of trying a creative workaround for each obstruction they hit
for all our prior attempts and obstructions in our other Dyson quasicrystal research attempt rounds."

**Framework (the user, 2026-10-31):**
- "Let's have a positive mindset. Do not fall prey to the limiting belief that RH cannot be proven just because this is a notoriously
  hard problem to solve."
- "if you find obstructions then the next step should always be to attempt a creative way around the obstruction. Also we should
  utilize Telperion as much as possible where appropriate."

conjecture1_proved = False is a status, not a prediction. A gate verdict of NO on an earlier round closed that round's *mechanism as
posed*. It did not close the idea. This wave re-opens each obstruction and ATTEMPTS a way around it.

## Rounds and agents (one each)

| Agent | Round | Read first (verdict, then memos) | Reviews on record |
|---|---|---|---|
| P1 | WALL-6 (quasicrystal lens; F0; moiré; Turing) | wall6/gates/gate0.md; Q1/dictionary.md, Q2/literature.md, Q3/moire.md, Q4/turing_moire.md | [auditor's tree]/review_wall6_{Q1,Q2,Q3} |
| P2 | LY-1 (torus-wide Lee–Yang; heat = Curie–Weiss) | ly1/gates/gate0.md; A/map.md, B/torus.md, E/novelty.md, E/THEOREM.md | (in gate) |
| P3 | QC-1 (toric smooth-number model; Kurasov–Sarnak) | qc1/gates/gate0.md; Q1/screen.md, Q2/toric.md, Q3/theory.md, Q4/density_product.md | [auditor's tree]/review_qc1 |
| P4 | MQ-1 (quasicrystal / structured large values) | mq1/gates/gate0.md; M1/target.md, M2/attempt.md, M0/calibration.md, M0b/evolve.md | [auditor's tree]/review_mq1 |
| P5 | DQ-1 plan + dive 1, plus E3 (heat-flow diffraction; Burgers) | dq1/REVIEW_PLAN_DQ1.md, SYNTHESIS.md, R1–R4/memo.md, RESEARCH_DIVE.md (F9) | [auditor's tree]/review_dq1 |

All paths are under the internal tree unless absolute. Also read CORE.md, KT_INDEX.md and dq1/RESEARCH_DIVE_2.md (the
three-way reason (a)/(b)/(c) and filters F1–F12).

## What each agent does
1. **Obstruction ledger.** List EVERY obstruction the round recorded, numbered O1, O2, …, each with a verbatim quote and file:line.
   Include:
   - the kill tests the round created (e.g. WALL-6's KT38–KT52, QC-1's QL1–QL4, MQ-1's two excesses);
   - each round's own "What would change the verdict", "Not addressed" and "What survives" lines. These are the round's own
     pointers to the way around.
2. **For each obstruction, a workaround attempt.**
   - (i) State a creative way around it as an exact statement: what extra structure, what different object, what changed
     hypothesis, what second scale.
   - (ii) Say which of (a)/(b)/(c) it escapes, and how. Say how each zoo fake fails it (DH, EP5/EPQ2, TW, G, N8/ζ_A, BDR-deletion,
     PT2; Epstein where relevant; L(s, χ₅) as the twist control).
   - (iii) ACTUALLY ATTEMPT it within budget: a derivation, a small computation or a Telperion certificate. Record the outcome:
     WORKS / PARTIAL / FAILS (and why), with every step labelled.
   - (iv) If it hits a new obstruction, attempt a way around THAT, at least two levels deep where the budget allows.
   - Prioritise obstructions in this order:
     1. the round's own "what would change the verdict" or survivor lines;
     2. the obstructions that are unproved or scoped narrowly (e.g. MQ-1's phase-keeping and D-dependent methods; LY-1's line-level
        survivor and the small theorem for E_X + X·E_X(1−s); QC-1's same-regime model; WALL-6 Q3's OPEN Goldston + MV item);
     3. the PROVED obstructions. A proved obstruction is attacked by changing its hypotheses, not its proof.
3. **Telperion wherever a step is certificate-shaped.**
   - Run it from the detached main worktree only: `cd [Telperion checkout] && PYTHONPATH=src python3 -m telperion.cli
     <verb>`. NEVER run it in [Telperion checkout].
   - Allowed: the pure-Python verbs (prove, probe, hunt, relax, sharpen, margins, certify, sonc, psd) and the Arb winding-box zero
     counts.
   - Relevant emitters: PolyaZeros, Interlacing, SturmPositive, LehmerPair, BraggAmplitude, SelfInversiveRigidity, BaezDuarte,
     RobinGrowth, ZeroSumMajorant, ZeroFreeRegion, AlgebraicBracket and WindingBoxZero.
   - Anything that runs lean or lake goes to the lead. Write it as an exact Lean statement under "Telperion statement layer" in the
     memo. If a verb starts lean or lake, stop it. No island or mission writes.
   - Earlier rounds' Arb certificates exist (WALL-6 Q4/certs, arb_fakes); reuse them rather than recompute.

## Rules (unchanged from dives 1 and 2)
- **Sources:** read at source with the alphaXiv tools. Mark each claim CITED-READ (with page or section), PROVED or FROM MEMORY.
  Nothing FROM MEMORY may be load-bearing. Earlier memos are records, not sources: re-derive or re-read anything load-bearing.
- **Computation:** mpmath, python-flint or Arb, small and local: at most 2 cores, under 30 minutes per job, BLAS threads pinned to 1.
  No Lean or lake. No external code run. No git operations in any repo.
- **Calibration:** every workaround that claims to separate ζ is run against the fakes, or the memo states exactly why it was not.
- Nothing is called progress on RH until a gate passes. A workaround that PARTIALLY works is OPEN, not dead.
- **Output:** dq1/P<k>/memo.md, containing:
  - the obstruction ledger;
  - per obstruction: the workaround, the attempt and the outcome (recursing where it fails);
  - a table: obstruction | workaround | outcome | next step;
  - the single most promising open workaround, with its next concrete step;
  - the Telperion statement layer;
  - what is not new.
