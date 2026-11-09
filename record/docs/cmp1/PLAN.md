# CMP-1: tenth-discriminant bounds, approach by approach (v3.1; KT-CMP1 v1 (§4) IN FORCE on the user's approval (2026-10-25))

Follow-on (the user's decision, 2026-10-25): CMP-2, aiming at the strongest unconditional Heegner-free bound with a kernel check.

v3.1 applies bb's REVIEW_CMP1_STEP0 Add.1 (20563c58): S1 Silberman moved to E; L1 Larsson marked "Banks + LZZ".
v3 restructures after step 0 (STEP0_INVENTORY.md 7f43391e; bb REVIEW_CMP1_STEP0 e615b306). Most approaches already have
posted extractions, so CMP-1 is VERIFY, NORMALISE, FILL. Pre-edit copy: PLAN_v2_5cde0150.md.

v2 applies bb's REVIEW_CMP1_PLAN (c8bcc87e): F1 (normal-form column, one optimisation per normal form), F2 (R-inert domain,
all nine fields plus h > 1 controls, degradation test, per-row targets), F3 (row I additions; D0 is always an UPPER bound), and
the smaller points. Pre-edit copy: PLAN_v1_14d459f5.md.

## 0. Why, and the user's decision

Tao's challenge post (refs: cn1/refs/tao_post_2026-10-25.html, md5 cc631586) gives five purposes. The second is the
centre of it: "By performing this exercise on each of the different writeups, we obtain a way to compare the 'strength' of each
such writeup (after performing whatever optimizations are available for each writeup)". Tao adds: "'negative' results in which
the bounds obtained from a given method end up being rather large are still scientifically useful pieces of information that are
worth reporting". His 10-20 comment (698471) says the QRH routes are "using much more powerful machinery. I would definitely be
interested in seeing what other approaches give".

On the user's approval (2026-10-25), this became the next project. For each approach, extract the tenth-discriminant bound under
our usual checks, and report negative results too. Agents start after the Wed 2026-10-28 16:00 ET reset; until then the lead
plans and does step 0.

Framing:
- There is no tenth discriminant. Heegner (1952), Baker (1966) and Stark (1967) proved it. We have two kernel-checked,
  Heegner-free proofs (tenth-discriminant v1.0.0 and v1.1.0). Every bound in this project is a bound on a HYPOTHETICAL tenth
  discriminant: "if a tenth existed, then d ≤ D0". It measures how strong a method is.
- This is a collaborative contribution in Tao's sense, not a race. Every value someone has already posted is credited at source.
  Where we improve someone's extraction, the row says so and credits the starting point.
- **What we add.** The thread already holds about twenty posted extractions, mostly checked only by a second AI model by their
  authors' own account. We add:
  - (i) one normalised table, built on F1's normal forms;
  - (ii) an independent check of every posted value;
  - (iii) extractions for the approaches nobody has done (§3, gaps).
- **Scope.** Upper bounds D0 for h = 1 only. Out of scope, listed in COMPARISON.md as adjacent threads: idoneal numbers (698484,
  698494, 698545 Pace Nielsen); Ben Green's "earliest year" variant (698559, 698584, 698615, 698625, 698649); zeta zeros in Lean
  (698541, 698717, 698726).

## 1. The deliverable

COMPARISON.md: one row per approach, plus one memo per row (rows/<id>/MEMO.md).

| column | content |
|---|---|
| approach | the source, at a pinned version (arXiv/hexagon/OpenAI id, version, md5) |
| ingredient | the zero-free or zero-repulsion statement the bound uses, with its explicit constants, at source lines |
| ingredient, normal form (bb F1) | reduction-free: (c, q0) in (1 - beta) log q >= c for q >= q0 (rows C, F, G); sigma0 (rows A, B); E's explicit inequality |
| reduction | how class number one enters (§2: R-CS or R-inert), and why that one |
| D0, as extracted | the first explicit bound obtained by following the source as written |
| D0, optimised | after optimising the free parameters; the memo lists which parameters, and that the proof is unchanged |
| finite range | what is still needed below D0 and what covers it (e.g. 190 split-prime witnesses; Lu-Zaman-Zhao numerics) |
| prior values | values already posted (thread comment id, author), checked at source |
| status | for a posted value: REPRODUCED-artefacts (their code rerun by us, sandboxed, never as root) / REPRODUCED-independent (our own re-derivation, which is required for PASS) / DISCREPANCY / NOT REPRODUCIBLE (artefact or derivation missing) / NOT YET CHECKED. For our own new extractions: CERTIFIED (Arb) / COMPUTED / NOT EFFECTIVE AS WRITTEN (with the line) / OPEN |
| notes | the negative result, if that is what it is; what would improve it |

## 2. The shared reduction (one module, reviewed once, used by every row)

The same class-number-one input should feed every row, so that the rows compare the methods and not our choices.

- **R-CS (Chowla-Selberg).** h(-d) = 1 forces zeta_K(sigma) < 0 on an explicit sigma-range, hence a real zero beta of
  L(s, chi_d) with an explicit lower bound in terms of d. Used by Tao 10-20 (698471) and LemmaLab. Ours is CN-1's W-C/W-E,
  kernel-checked; the explicit form is PROVED there.
- **R-inert (Silberman 10-20, 698449/698451).** h(-d) = 1 forces chi(p) = -1 for every p < (d + 1)/4. That gives the inert
  primes their full Mertens mass up to d/4, which feeds methods phrased as inert-mass inequalities (Green Thm 1.1) directly.
- **Rule:** each row reports D0 under the reduction that suits its ingredient, and the memo says why. Where both apply, it
  reports both. R-CS suits the zero-free and zero-repulsion rows (A, B, C, F, G); R-inert suits inert-mass inequalities (E); H is
  self-contained.
- **One optimisation per normal form (bb F1).** R-CS is optimised ONCE as a function of each normal form, (c, q0) or sigma0, and
  not row by row. So equal normal forms give equal D0. Each memo states how much optimisation search it received.
- **R-inert's domain (bb F2).** The criterion "chi(p) = -1 for every p < (d + 1)/4" is FALSE at d = 8: p = 2 < 9/4, and
  chi_{-8}(2) = 0 (2 is ramified). The module states its domain: p not dividing d (equivalently, d odd for p = 2). That is
  harmless for a tenth discriminant: by genus theory, h = 1 with d > 8 forces d itself to be a prime = 3 (mod 8), so 2 is
  inert and does not divide d.

The module is written once (lead, before 10-28), with Arb-certified constants, and bb checks it before any row uses it.

## 3. The rows: the normal-form spine, with credited sub-rows

Each GROUP is one ingredient in normal form (F1). Its sub-rows are the extractions from that one input: posted ones, credited
by comment id, and ours. Comment ids and attributions are as in STEP0_INVENTORY.md, with bb's wording fixes. Artefacts and pins
are in artifacts/ARTIFACTS.md (b5e0e888).

| group (normal form) | sub-rows (posted; to verify) | our work |
|---|---|---|
| A. QRH 7/8, sigma0 = 7/8 (CALIBRATION) | Tao 698471 d < 655; LemmaLab 698472 d <= 653 (artefacts per 698490: github LemmaLabMath/qrh-class-numbers, not found 10-25); ours 698572/698576: d* = 653.98763, kernel-checked | reproduce 653.98763 by Arb (calibration) |
| B. QRH 11/12, sigma0 = 11/12 | Tao 698471 d < 1475; LemmaLab 698473 d <= 1151 ("not yet certified") | R-CS at the edge, certified; settle 1151 against 1475 |
| C. Banks Thm 1.1, (c, q0) = (3.0e-3, 1e10) | twinheterodox v1 698456: q < 1e10; michaelmross 698466: 1 - beta < 2/sqrt d for d >= 1e10, so d < 1e10 from Banks's first assertion alone, then a CRT sieve (repo michaelmross/tenth-discriminant); Larsson 698469, "Banks + LZZ": \|D\| < 50,000 with Lu-Zaman-Zhao (normal form Banks (3.0e-3, 1e10) plus LZZ below 1e10; Banks :1007 has not verified LZZ) | verify each; one R-CS optimisation for (3.0e-3, 1e10); flag the LZZ dependence (Banks :1007 has not verified it) |
| D. Kerr's polynomial lattice (2610.21099) | Bryce 698475, who self-identifies as the author ("my polynomial-lattice argument, arXiv:2610.21099"; the paper's author line is "Bryce Kerr", kerr_2610.21099.txt:2): q < 200,000, then \|Delta\| < 11,000 with Larsson's LZZ input and a sharper CS test | verify from the comment's stated changes (no artefact); the paper as written: D0 or NOT EFFECTIVE (Masser) |
| E. Inert-mass inequality (R-inert); Green, hexagon:2610.00311v2, Thm 1.1 as stated | Silberman 698449/698451 (moved here per bb S1): h = 1 gives chi(p) = -1 for p < d/4 (p not dividing d), plus Mertens, against "a no-Landau-Siegel zeroes upper bound of the form sum_{p<x, chi_d(p)=-1} (log p)/p <= alpha log x + beta log q + log log x + C_LS", giving q < 10^45 (698451). The comment does not say which theorem supplies alpha, beta and C_LS | find Silberman's source theorem. If it is Green's 1.1 with the O-terms made explicit, 1e45 is E's posted value, and E narrows to verifying and optimising it; otherwise make Green's Thm 1.1 explicit (GAP; possibly a NEGATIVE result) |
| F. OpenAI, "Uniform exclusion" (1 Oct) | none posted | GAP: is the paper effective? Quote both the paper's line and the Lean statement |
| G. Kimura (K), (c, q0) = (1193/200000, e^35.0131); provenance OpenAI SZ (same family as C and F) | Rudolph 698480: \|D\| < e^19.0591 < 189,348,540 via Prop 9 (note and verify.py in artifacts/rudolph) | verify; GAP: Kimura's own Table 1 at N = 1 |
| H. Elementary determinant (CALIBRATION) | twinheterodox companion 698521: q < 2^15; ours v1.1.0, kernel-checked (698632); Olivier 698668: external replay at 4386572b | none beyond calibration |
| H'. Light-machinery determinant (Green derivative determinant + van Dijk auxiliary inert prime) | twinheterodox v2-v6.1: 5e7 -> 1e6 -> 4000 -> 2000 -> 570 (repo 44c7d6fc; the README says v6 "Independent mathematical audit pending", while 698514 says "independently verified (by a second model)"); Larsson 698516/698595: a blind GPT-Pro audit of v0.6.0, first UNRESOLVED, then a Stage C | verify v6.1's q < 570, which is the strongest posted light-machinery bound |
| V. van Dijk, hexagon:2610.00409v2 | roelofvandijk 698529: D < 8*10^9 (pdf 040b088c); Pratt/Kimi 698526/698682: Kimi 54,000, repaired to 160,000; later < 1e6, "basically fine" | verify van Dijk v2; Kimi's values recorded as CITED (no artefact fetched) |
| GRH (CONDITIONAL; CITED) | twinheterodox 698514: q <= 200, so no tenth under GRH (Stopple p. 868; Stopple 698534 asks to "verify that the constant 200 suffices"; twinheterodox 698578: "d/a^2 >= 200 works") | check the 200 constant by Arb (cheap) |
| I. Classical baselines (CITED-READ) | Tao's post: e^7000 (Goldfeld + Gross-Zagier + Oesterle), e^55 (Brumer-Kramer; Mestre-Oesterle-Serre); Kulikov 698454 on attribution; Tatuzawa/Weinberger; Baker/Baker-Stark; Heegner/Stark (no D0) | read at source |
| J. Gaps without an extraction | Cureton-Thorner's announced 31/32 half-plane (cited in 698561, posted as Anonymous, with Jaswal's 698571 "Forgot my name" directly under it); Bennett-Martin-O'Bryant-Rechnitzer 2018 (Larsson 698469: "already imply a smaller cutoff") | GAP: extract if a text exists; BMOR read at source |
| X. Unclear | 698759, Anonymous, citing a ResearchGate item by T. J. Roltsch ("I got 187"); the commenter's identity is not established | NOT REPRODUCIBLE until its derivation is read. A D0 of 187 would be remarkable |

**Finite-range tools (NOT D0):** Stark's q > exp(2.2*10^7) (snapshot); the split-prime and CRT sieves (twinheterodox 698456,
michaelmross 698466, Rudolph 698480); MJ16's tabulation.

**Discrepancies in others' work** go to the user first. Any contact with an author is the user's decision, in the user's own
words, in the collaborative spirit. Nothing that corrects someone is posted without the user's word.

## 4. The checks (KT-CMP1 v1, DRAFT)

A row counts only if it meets all of items 0-7.
- **0. Statement.** The row's claim is stated exactly: the inputs, with their versions and lines, the reduction, D0, and what
  the finite range still needs.
  - Fixed conventions: d = |D| for a fundamental discriminant D < 0. A row states which residue classes its D0 covers.
  - D0 is always an UPPER bound ("if a tenth exists, then d <= D0"). Lower bounds on a tenth (Stark's low-lying zeros with
    Montgomery-Weinberger and Watkins: "q > exp(2.2*10^7)", quoted in the snapshot) are finite-range tools, recorded
    separately, never as D0.
- **1. Labels.** Every step is PROVED, CITED-READ, COMPUTED or CERTIFIED; FROM MEMORY is never load-bearing.
- **2. Calibration.**
  - Rows A and H reproduce their known values (653.98763 by Arb; q0 = 2^15 from our v1.1.0) before any other row counts.
  - Real-field controls (bb F2): each reduction module is run on ALL NINE class-number-one d. Its hypothesis must hold, or hold
    vacuously, inside its stated domain, and no contradiction may follow. By hand, R-inert holds at 11, 19, 43, 67 and 163,
    holds vacuously at 3, 4 and 7, and is outside its domain at 8.
  - Fields with h > 1 are run too, and there the criterion must FAIL.
  - Any D0 < 163 is an ERROR, not a result.
  - Degradation test (bb F2): weaken each row's ingredient (c/2, 10*q0, or sigma0 + 0.01); D0 must increase.
  - Per-row targets (bb F2): Tao's 10-20 value for B; the posted "Banks-only < 1e10" for C; Kimura's own Table 1 at N = 1 for G.
    A disagreement is investigated, never averaged away.
- **3. Certified numerics.** Every final constant is computed in interval arithmetic (Arb, or mpmath iv at stated precision),
  with no floats in a claim. Every optimisation states the parameters, the search, and that the proof is unchanged.
- **4. Independent check.** bb re-derives each final D0 with independent code, and reads every load-bearing source line.
- **5. Negative results, with the same rigour.** NOT EFFECTIVE AS WRITTEN cites the exact line and the missing constant. A large
  D0 is reported with the dominant term identified, i.e. what the bound would need to improve.
- **6. Attribution.** Every prior value is checked in the raw HTML (WebFetch misses nested comments and drops formulas), with
  comment id and author. Where a row builds on someone's extraction, it says so.
- **7. Governance.** Nothing leaves the team without the user's word. The user writes any comment in their own words (Tao asks
  for a human-generated summary in the comment, with large outputs linked). AI reviews are not operator read-backs. No 7/8 enters
  groups other than A (and B for 11/12), and GRH only in the GRH group, which is labelled CONDITIONAL throughout.

Lean is not required (Tao "will not insist on formal verification"). Kernel-checking a row is a later option, for any row whose
D0 is small enough to finish (purpose 1).

## 5. Sequencing and resources

1. **Now, lead only:**
   - step 0: the thread inventory at source (raw HTML, alt-text formulas), pinned source md5s, the R-CS/R-inert module;
   - this PLAN and KT to bb, then the user;
   - REC-1 stays PAUSED (the user's decision, 2026-10-25), with its PIDs SIGSTOPped.
2. **After 2026-10-28 16:00 ET**, one agent per group, within the < 10 guideline:
   - cmp-C: Banks, 4 sub-rows;
   - cmp-D: Kerr;
   - cmp-EF: the Green Thm 1.1 and OpenAI Uniform-exclusion gaps;
   - cmp-G: Kimura, Rudolph plus N = 1;
   - cmp-HV: twinheterodox v6.1 and van Dijk v2;
   - cmp-J: Cureton-Thorner, BMOR and X.

   The lead does A, B and GRH (short Arb checks) and assembles. bb reviews every group memo.
3. **Then:** COMPARISON.md is assembled and goes to bb. Our own posts (698572, 698576, 698632, 698692) are sub-rows under the same
   checks. The user decides whether and where to publish (e.g. a fourth entry in
   DrMurphyIsIn/tenth-discriminant, comparison/) and writes the comment.
- **Constraints:** Arb for every claim; BLAS threads pinned to 1; waiters poll DONE files, never pgrep; no lake on the shared
  packagesDir; md5s computed before quoting.
