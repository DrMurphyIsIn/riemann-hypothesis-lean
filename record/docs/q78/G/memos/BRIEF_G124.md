# Brief: G programme memos G1, G2 and G4 (lead, 2026-10-28)

The user approved proceeding (2026-10-28). The plan of record is G_PROGRAMME v1.6 (`q78/G_PROGRAMME.md`, md5
562e8f95acc5f05f39f1d21b617e5e06).
- KT-G0 v1.4 is APPROVED and IN FORCE.
- The budget stop SG2 applies to G1-G4 combined.
- These are planning-only memos, each ending in a written verdict. This is AI work, NOT an operator read-back.

Read G_PROGRAMME §0-§5 in full first. Your memo's definition in §3 is your requirement. Also read
`q78/G/G_VARIATIONS.md` v1.1 (32f21168) and bb's reviews (`q78/REVIEW_G_PROGRAMME.md` 2ed45011,
`q78/G/REVIEW_G_VARIATIONS.md` 9cddcc1a). Governance: `wed1/COMMON.md` applies in full.

## Context the documents predate (the lead's ruling, 2026-10-28)
Stephen Chung (DualverseAI) claims h(-D)=1 ⇒ D ≤ 331, by interpolation determinants, with no zero input (Tao thread comment
698892). His README adds that elementary small-prime checks then give D ≤ 163.
- bb's review is `chung331/REVIEW_331.md` (21771d7c). Its verdict: the new parts check out, and it is the SAME class as
  ours (h=1 via R1/R3). The six margins are not reproduced, so it is THEIR CLAIM.
- **Consequence:** every "h=1 ⇒ D < X" milestone above 331 (548, 400, 300) is superseded AS A CLASS-NUMBER BOUND, and Branch H
  (h=1-using) work has no target left.
- **Branch Z** keeps its full value: a uniform real-zero-free strip (S) for odd primitive real characters is a statement about
  L-functions, and any uniform strip below 0.8746 is a new theorem in its own right (G_PROGRAMME §0).
- **So:** all three memos are scoped to Branch Z. Note the supersession where your memo touches the milestone table, but do
  not re-scope beyond that.

## The three memos (each agent does ONLY its own)
- **G1: the k = 2 memo** (G_PROGRAMME §3, including the CUT).
  - It needs Q78 Track A's constraint table: `q78/A/WHY_7_8.md` v1.1 (f2f5f7f7, bb PASS).
  - Source: `[local path]`. It is read-only; check
    its md5 against Q78_SCOPE §0.
  - Target: the precise DEGENERATE step, per bb F3's NIL prior.
  - Output: `q78/G/memos/G1_K2.md`.
- **G2: the literature map at source** (G_PROGRAMME §3: all the listed works plus the G_VARIATIONS
  additions).
  - Add one row: Chung's 331 (a Branch-H determinant result; cite `chung331/REVIEW_331.md` and the snapshot at
    `chung331/src/`).
  - Read at source with WebFetch, alphaXiv or arXiv. Every theorem cited by number is CITED-READ with its location. Anything not
    read is FROM MEMORY and is not load-bearing.
  - One page: which statement each method can and cannot reach.
  - Output: `q78/G/memos/G2_LITMAP.md`.
- **G4: certify the requirement curve** (G_PROGRAMME §3 items (1)-(3)).
  - Use the pinned `cmp1/reduction/rcs_grh.py` (md5 bfcf5805) and `rcs_curve.py` (b7980f94). Copy them; never edit
    them.
  - Use Arb (python-flint) for every certified claim.
  - Order: (1) d_M increasing on (1/2, 1), with the expansion near 1/2 (this also closes rcs_grh's H4); (2) the certified
    sigma*(q) for every fundamental q in [200, 652]; (3) the c_req curve to 1e8, with the CLOSED-window convention
    beta < sigma*(q).
  - [internal operating detail omitted from this copy]
  - Output: `q78/G/memos/G4_CURVE.md`, plus code and outputs in `q78/G/memos/g4/`.

## Constraints
- [internal operating detail omitted from this copy]
- Read external sources only, and never run external code. No Lean.
- **KT-G0 is binding.** No "improvement" wording. Any candidate states its branch first. Any candidate that touches (S) faces
  Gates 1 and 2 and the ladder.
- [internal operating detail omitted from this copy]
