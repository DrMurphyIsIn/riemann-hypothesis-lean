# The 199 programme (G1-G4): toward a uniform real-zero-free strip for quadratic L-functions (CLOSED 2026-10-28 under SG1 as a written negative: see G/G_CLOSE.md; v1.8. PLANNING TRACK v1.7 (fbb06402) corrected the Conrey-Soundararajan parity per bb REVIEW_G2; v1.6 was 562e8f95; KT-G0 v1.4 APPROVED by the user; SG2 = 3.5 agent-days by the user; G_VARIATIONS v1.1 folded in per bb REVIEW_G_VARIATIONS Add.1 9cddcc1a; applies bb REVIEW_G_PROGRAMME b1936b94 F1-F5 and Add.2 2ed45011)

Status: **ADOPTED as a planning track by the user (2026-10-27: "Yes for the 199 programme, write these up as a planning track")**,
after bb's review (REVIEW_G_PROGRAMME, closed at Add.2/v1.2). KT-G0 (section 4, branched as in v1.4) was APPROVED by the user on 2026-10-27
("Approved on the KT-G0 kill test"). It is IN FORCE once bb's delta-check of v1.4 (md5 084f116e) passes. It runs AFTER Wednesday's queued work. G1 needs Q78 Track A's constraint table first. It is not RH, not GRH, and no
schedule toward 199 is promised.

## 0. The target, honestly framed

**(S)** For every fundamental d >= 200, L(sigma, chi_{-d}) != 0 for every real sigma in (0.53, 1). Here chi_{-d} is ODD, primitive and
real; this is ALL the Chowla-Selberg reduction needs (bb F1).

- Through the Chowla-Selberg edge reduction (CMP-1 rcs_curve; rcs_grh bfcf5805 pinned), (S) gives h = 1 => d < about 200.
- Even (S) down to 1/2+ gives only 199.12 = 64 pi^2 e^{-2 gamma}; the true floor is 163.
- **Rules (Q78 §7.1, bb U3/U4):** uniform in d (a per-conductor check is a FINITE check and does not count); no hypothesis
  equivalent to h = 1 (by Rabinowitsch, "all p < d/4 inert" IS h = 1), so (S) must hold for ALL odd primitive real characters
of conductor >= D_min, not for a sub-family selected by h = 1-like conditions. Even characters are NOT required (bb F1;
the earlier example here was wrong and is dropped per bb REVIEW_G2 / REVIEW_G_PROGRAMME Add.3).
- **Scale** (sigma_0 -> D0): 0.8564073 -> 547 (the first new candidate); 0.8133678 -> 400; 0.75 -> 295.4; 0.7540374 -> 300;
  0.53 -> about 200.
- (S) at 0.53 is essentially the real-zero case of GRH for (odd) quadratic characters, a major open problem.
- **Named milestones (bb F2):** 0.8564 (beats 548; any uniform strip below the leaderboard's 0.8746075 is already a new theorem)
  -> 0.8134 (400) -> 0.754 (300) -> 0.53 (about 200). The value 199.12 = 64 pi^2 e^{-2 gamma} matches d_M(1/2+). Its
  sqrt(d)/2 = 7.0555 appears to be the Bateman-Grosswald constant; cite it at source in G2.

## 1. What is known (the shapes)

| Result | Shape | Why it falls short of (S) | Label |
|---|---|---|---|
| Siegel-type (OAI LS 10-01, existential; Kimura c = 5811e-7, Lean by the author; Guo c = 1/100) | (1 - beta) log q >= c | The strip shrinks with q | OAI CITED-READ via bb REVIEW_OAI_LS_PAPER; Kimura and Guo CITED-SECOND |
| Moments (Conrey-Soundararajan 2002) | a positive proportion of chi_{-8d} (ODD) have no real zero in (0,1) | ODD, the right parity; "most", not "all"; 8 divides the conductor, so it contains no h=1 candidate chi_{-q} | CITED-READ (cs:32-35; Watkins:21-23; G2_LITMAP 6bc48eca, bb REVIEW_G2 8b29aeb7) |
| Computation (Platt-Trudgian 2610.29018; Watkins) | no real zero for q <= 1e9 (1e10 odd) | per-conductor, i.e. a FINITE check | CITED-SECOND (contrarian) |
| OpenAI QRH, 7/8 (leaderboard best 0.8746075, 10-26) | a FIXED half-plane, uniform | the only known mechanism of the right SHAPE; its floor is far above 0.53 | CITED-READ (Q78) |

## 2. Programmes, with honest priors

- **A. OpenAI's architecture toward 1/2 (G1).**
  - Q78's MODEL floor is sigma_0 >= 1 - 1/k for the k-th order theta family: k = 6 gives 5/6 (the paper's architecture), and k = 4
    gives 3/4 (blocked: an explicit quartic theta-coefficient formula is open).
  - A k = 2 version would have floor 1/2, the right shape for (S).
  - Unknown: whether a k = 2 continuation principle can even be STATED. The twist family would be the quadratic characters
    themselves, so self-reference may make it degenerate.
  - The Track Q finding stands: the architecture is a half-plane (contour) argument, so the real-zero restriction does not help it.
    G1 CITES that finding and does not re-run it.
  - **bb F3: the prior is essentially NIL.** The architecture is a half-plane argument for EVERY Dirichlet L, so a k = 2 version with
    floor 1/2 would be a near-GRH for all Dirichlet L, far beyond (S). G1's realistic deliverable is the precise DEGENERATE step.
- **B. Uniform positivity of theta series (Low's criterion; FROM MEMORY).**
  - If sum_n chi(n) n e^{-pi n^2 x / q} > 0 for all x > 0, then L(s, chi) has no positive real zero.
  - A uniform proof meets exactly the characters that h = 1 produces, where the sum can turn negative. Low prior. The failure
    mode is instructive.
- **C. Density plus repulsion (Linnik / Deuring-Heilbronn).** Classically this gives "at most one exceptional character", not none.
  It is the known wall, tied to the PARITY problem (PAR-1).
- **D. A hybrid with the determinant method (G3).**
  - Tao's sketch identifies the polynomial (determinant) method as the parity-breaking input. Feeding its prime-distribution
    information (for example twinheterodox's uniform inert-mass interval bound, 18a1d9b) into a family zero-free argument is
    unexplored.
  - Speculative, but it is where our assets differ from everyone else's.

## 3. Proposed work (planning-only memos; each ends in a written verdict)

- **G1 (about 1 agent-day): the k = 2 memo.**
  - Can OpenAI's continuation principle (paper.tex:378-505) be STATED for a quadratic signal family?
  - Which of L1-L3 and H1-H3 survive, which degenerate, and what is the model floor?
  - Verdict: DEGENERATE (with the step named) / STATED (with the model floor) / UNKNOWN (with the precise obstacle).
  - CUT (G_VARIATIONS v1.1, bb-agreed): given bb F3's NIL prior, G1's target is the precise DEGENERATE step; the other verdicts
    are recorded only if met.
  - Depends on Q78 Track A's constraint table.
- **G2 (about 0.5 agent-day): a literature map at source.** It ADDS (from G_VARIATIONS v1.1):
  - Goldfeld-Schinzel, Haneke and Pintz, at MEDIUM priority, with three questions: asymptotic or explicit? derived from the same
    form expansion (circular)? if independent, is c > 6/pi^2, or does the error term have a usable sign?
  - Bateman-Grosswald at source (the 7.0555 threshold and V6's floor).
  - V3's sign question: is anything known about the sign of L(sigma_0, chi) at a fixed sigma_0 in (1/2, 7/8), uniformly, that is
    not a corollary of a zero-free region?
  The original G2 brief follows (Conrey-Soundararajan and Low are FROM MEMORY until read; check the
  Conrey-Soundararajan family's parity). Conrey-Soundararajan, Low, Platt-Trudgian 2610.29018, Watkins,
  Deuring-Heilbronn, and the parity material already held (PAR-1 C). One page: which statement each method can and cannot reach,
  with exact theorem numbers.
- **G4 (about 0.5 agent-day; NEW from G_VARIATIONS; bb: YES): certify the requirement curve.**
  - (1) FIRST, a certificate that d_M is INCREASING on (1/2, 1), with an analytic expansion near 1/2, where d_M is flat (it also
    closes rcs_grh's open H4). It makes I_d = (1/2, d_M^{-1}(d)) for every d > 199.12.
  - (2) The certified sigma*(q) for every fundamental q in [200, 652].
  - (3) The c_req curve to 1e8, with the CLOSED-window convention: beta < sigma*(q).
  - It becomes the yardstick against which any zero-input result is scored.
- **G3 (about 1 agent-day; speculative): the hybrid scoping memo.** It targets the V2 windows for q in [200, 652], and states its KT
  BRANCH (§4) at its top.
  - Could a determinant-method input (a lower bound for inert-prime mass in intervals; prime sparsity under character conditions)
    enter a family zero-free argument?
  - The calibration requirement is named up front: KT-G0 item (3). Gate 1 is no-collapse on h > 1 fields. Gate 2 is a named
    Euler-product break on EVERY ladder control above the claimed sigma0. The DH zoo applies to G3 only if a member with a
    certified real zero in the strip is exhibited (KT-G0 (3)).

## 4. Kill test (KT-G0, APPROVED by the user 2026-10-27; IN FORCE on bb's v1.4 delta-check; modelled on KT-Q78 and KT73)

- **(0)** The statement is reviewed first. Any claimed strip is stated on Mathlib objects (bb F1): chi an ODD PRIMITIVE real
  character of conductor >= D_min, and sigma in (sigma0, 1) -> L(chi, sigma) != 0.
- **(1)** Every step is PROVED or CITED-READ; nothing FROM MEMORY is load-bearing.
- **(2)** No collapse: no hypothesis equivalent to h = 1 (U4); uniform in d (U3).
- **BRANCH (NEW, bb REVIEW_G_VARIATIONS 24af2728 V5; G_VARIATIONS v1.1).** Each candidate declares its branch first.
  - **Branch Z, zero-input candidates** (Programmes A, B and C, V3, V4, and D as a zero-free argument) are judged by items (0)-(7)
    below, including the calibration gates in (3).
  - **Branch H, h = 1-using candidates** (V5, and D as a class-number argument). Their inputs (R1-R3) are FALSE at h > 1 BY DESIGN,
    so Gate 1 below does NOT apply. Instead they are judged under KT-KC1's A1-A3 discipline: real-q field-free bands; a bridge using
    R1-R3 with the deny-list on its closure; mechanical assembly; and A4's negative controls. Items (1), (4), (5), (6) and (7) also
    apply. Their bands reuse the p-/p+ structure of sieve.row_check.
- **(3)** Calibration (bb F5), IN THIS ORDER (Branch Z).
  - **Gate 1, NO-COLLAPSE:** a truth test of the candidate's INPUT on h > 1 fields. Determinant information (T(R), inert mass) is
    derived under R1-R3 (h = 1), and only KC-1a's field-general parts survive U4 a priori. An input FALSE at h > 1 is an h = 1 input:
    kill it.
  - **Gate 2:** if the input is true there, the argument run on that field's principal-form Epstein Z_Q must break at a NAMED
    Euler-product step.
  - **Coverage: bb's certified LADDER** of Z_Q real zeros at h > 1 (bb_epstein_ladder.py 3df1abdb; each zero in an interval about
    2e-4 wide): 203 (h 4) 0.5599, 211 (h 3) 0.6029, 235 (h 2) 0.6699, 251 (h 7) 0.6981, 299 (h 8) 0.7532, 403 (h 2) 0.8146,
    571 (h 5) 0.8612, 1003 (h 4) 0.9083. A candidate claiming sigma0 must fail on EVERY ladder control whose zero lies above
    sigma0; for (S) at 0.53 that is all eight.
  - The DH zoo has COMPLEX off-line zeros, so it calibrates only Programme A (the half-plane). It calibrates the real-zero
    programmes B-D only if a member with a certified real zero in the strip is exhibited.
- **(4)** No parity-blind argument is claimed to break parity (CORE (Phase), PAR-1).
- **(5)** bb's independent check.
- **(6)** Governance: nothing public without the user's word. The word "improvement" is used only after (0)-(5) and (7).
- **(7) Consequence audit (bb F4).** If a candidate implies something FALSE, kill it. If it implies a famous open problem, the
  extraordinary-claims rule applies: no "improvement" without external HUMAN review (the user's call).

**Stop rules:**
- SG1: G1 finds k = 2 DEGENERATE and G3 names no input. CLOSE with the memos, as a written negative.
- SG2: a budget of 3.5 agent-days for G1-G4 combined (the user, 2026-10-27: "3.5"; was 3 agent-days for G1-G3 before G4).
- SG3: any candidate failing (2) or (3) is killed.

## 5. Placement

After Wednesday's queued work (KC-1 pilot, probes, Q78 A and E-B, the survey refresh). G1 needs Q78 Track A's constraint table
first.
