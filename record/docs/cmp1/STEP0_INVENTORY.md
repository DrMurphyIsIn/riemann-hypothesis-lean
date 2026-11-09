# CMP-1 step 0: the thread inventory, read at source (lead, 2026-10-25)

Source: the raw HTML of Tao's challenge post, fetched 2026-10-25 19:44 ET (cn1/refs/tao_post_2026-10-25.html, md5
cc631586fbd14179efd8fa59d0798e5d). The text was rebuilt with the LaTeX image alt text restored:
cmp1/refs/thread_2026-10-25_alttext.txt (md5 45d755ed296152c7d74ad842ef339154). 74 comments. Each claim below is quoted or
closely paraphrased from that file, with its comment id. None of these values has been checked by us yet: every one is CITED
(as posted), not verified.

**Headline correction to the PLAN.** Many approaches already HAVE posted extractions. What is missing is:
- one normalised table;
- an independent check of each posted value (most were checked only by a second AI model, or not at all, by their authors' own
  description);
- the approaches nobody has extracted.

So CMP-1 is mostly a verify-normalise-and-fill job, built on the thread's work with credit. That is closer to Tao's "build upon
previous contributions" than the PLAN v2 framing ("nobody has done it systematically" was only half right).

## A. Posted extractions, by ingredient

| ingredient | author (comment id) | posted bound | inputs as described | verification the author describes |
|---|---|---|---|---|
| QRH 7/8 | Terence Tao (698471) | d < 655 | Chowla-Selberg zero + 7/8 | none stated (SAIR open model used) |
| QRH 7/8 | LemmaLab (698472) | d <= 653 | zeta_K(7/8) >= 1.39e-5 at d = 654, Arb | Arb; "AI-reviewed, not compiled" (CN-1 record) |
| QRH 7/8 | ours, CN-1 | d* = 653.98763, d <= 652 | CS at 7/8 | kernel-checked, both kernels; Olivier replay (v1.1.0) |
| QRH 11/12 | Terence Tao (698471) | d < 1475 | as for 7/8 | none stated |
| QRH 11/12 | LemmaLab (698473) | d <= 1151 | zeta_K evaluated at the edge | "that value not yet certified" |
| GRH (conditional) | twinheterodox (698514) | q <= 200, hence no tenth | Stopple's exposition of Chowla-Selberg (p. 868): d/a^2 > 200 contradicts GRH; then q prime = 19 mod 24 (Pratt 698460) | "probably well-known" |
| Banks Thm 1.1 ((1-beta) log q >= 0.003, q >= 1e10) | twinheterodox v1 (698456) | q < 1e10 above; a sieve below leaves the nine | theta-integral 1 - beta <= 10/sqrt q; sieve with primes <= 109 | Codex; two programs by the same assistant; cross-checked by a second model |
| Banks + Lu-Zaman-Zhao | Henric Larsson (698469; repo henlar1975/Tao-tenth-discriminent-bound) | \|D\| < 50,000 | Dirichlet hyperbola, positivity of zeta*L coefficients | a GPT-Pro audit; later Stage C (698595). Larsson notes Bennett-Martin-O'Bryant-Rechnitzer (2018) "already imply a smaller cutoff" |
| no-Siegel-zero form + inert primes | Lior Silberman (698449, corrected 698451) | q < 10^45 | Mertens plus an inert-mass inequality | by hand, with self-corrections |
| Kerr's polynomial lattice (2610.21099) | Bryce (698475; he writes "my polynomial-lattice argument, arXiv:2610.21099", so presumably the paper's author, Kerr) | q < 200,000; then \|Delta\| < 11,000 with Larsson's LZZ input and a sharper CS sign test | Masser kept as the nonvanishing input; "exact rational certificates" | ChatGPT assistance |
| Kimura (K) / Prop. 9 (2610.21511) | Rudolph (698480) | \|D\| < e^19.0591 < 189,348,540 | Prop 9 with c = 0.004401, T = 19.0591, A = 2e6, V = 17,550; CRT sieve, primes <= 89 | "not independently replayed Kimura's Lean certificates" |
| Green determinant + van Dijk auxiliary inert prime (light machinery) | twinheterodox v2-v6 (698461, 698467, 698474, 698479, 698500, 698536) | 5e7 -> 1e6 -> 4000 -> 2000 -> 570 (v6) | v6: "without QRH, a quadratic zero-free theorem, or Masser's theorem"; cites "the audited v5 result for the range above 2000" | v6 "independently verified (by a second model)" (698514) |
| elementary determinant | twinheterodox companion (698521) | q < 2^15 = 32,768 | ends at the rational comparison 846/575 < 143/96 | ours: formalised and kernel-checked (v1.1.0); Olivier replay |
| van Dijk, hexagon 2610.00409v2 | roelofvandijk (698529) | D < 8*10^9 | auxiliary inert prime p0 (Ben Green 698463: Pescador's paper has the same argument, not public) | the author's paper |
| Green/van Dijk via Kimi K3 | Kyle Pratt (698526, 698682) | Kimi claimed q < 54,000; ChatGPT repair q < 160,000; later van Dijk v1 -> < 1e6, "basically fine" | open-model experiment | ChatGPT audit; Pratt by hand |
| classical (Goldfeld; Gross-Zagier; Oesterle) | Tao's post; Kulikov (698454) | d <= e^7000; d <= e^55 (Brumer-Kramer curve, rank via Mestre-Oesterle-Serre) | elliptic-curve L-functions | published |
| finite-range lower bound (NOT a D0) | thread (Stark-Montgomery-Weinberger-Watkins) | q > exp(2.2*10^7) (Stark 1966, low-lying zeros) | | published |
| unclear | Anonymous / Tom Joel Roltsch (698759) | "I got 187" (ResearchGate DOI 10.13140/RG.2.2.11676.86407) | unknown | unknown. Note 187 = 11 x 17 is twinheterodox's GRH-route candidate |

## B. Approaches with NO posted extraction (the real gaps)

- **Green, hexagon:2610.00311v2, Theorem 1.1 as stated** (inert-mass inequality with O(1/C), O_C(1)). twinheterodox's chain uses
  Green's determinant with changes; nobody has made Green's own theorem explicit.
- **OpenAI, "Uniform exclusion of Landau-Siegel zeros" (1 Oct 2026)**, the original manuscript. Thm 1 has an absolute constant;
  its Lean theorem is existential.
- **Kimura's (K) itself at N = 1** (his Table 1). Rudolph used Prop 9; Kimura's own class-number-one corollary is not in the
  thread.
- **Cureton-Thorner's announced 31/32 half-plane for Dedekind zeta** (Jaswal, 698561): an approach in its own right if a text
  exists.
- **Bennett-Martin-O'Bryant-Rechnitzer (2018)**, cited by Larsson as giving a smaller cutoff: a classical baseline to read.

## C. Consequences for the plan (to apply as PLAN v3, for bb)

1. The rows become INGREDIENT groups (7/8, 11/12, Banks, Kerr, Kimura, light determinant, elementary, van Dijk, classical,
   GRH). Each posted extraction is a sub-row credited to its author.
2. For each sub-row: fetch the author's artefacts (repo, commit, md5); reproduce the posted value from them; check it
   independently; then put it in the normal form. Verification is our main contribution; each sub-row's status is one of
   REPRODUCED / DISCREPANCY / NOT REPRODUCIBLE (artefact missing).
3. New extractions only for section B's gaps.
4. **Discrepancies in others' work** go to the user first. Any contact with an author is the user's decision and in the user's
   own words, in the collaborative spirit (Tao: "build upon previous contributions ... with appropriate attribution").
   Nothing is posted that corrects someone in public without the user's word.
5. Rows A and H (ours) stay the calibration.
