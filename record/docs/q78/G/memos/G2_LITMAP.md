# G2: literature map at source for Branch Z, the uniform real-zero-free strip (S) (agent G2, 2026-10-28; v1.1 applies bb REVIEW_G2 8b29aeb7, PASS; pre-edit copy G2_LITMAP_6bc48eca.md; no verdict changed)

*AI work, NOT an operator read-back.* Brief: BRIEF_G124.md (2125a14d), G part only. Requirement: G_PROGRAMME v1.6 §3 (562e8f95) plus
G_VARIATIONS v1.1 (32f21168). Governance: wed1/COMMON.md. KT-G0 v1.4 binds. Every candidate below is **Branch Z** unless it says
otherwise. There is no "improvement" wording. Labels: **CITED-READ** means read at source this session, located by .txt line
(`:n`) or, for scans, by page and equation; **CITED-SECOND** means a statement read only as quoted inside another source;
**FROM MEMORY** is never load-bearing; **PROVED** is two-line algebra written out here; **COMPUTED** is g2/g2_consts.py; **INFERRED**.
**Abbreviations (v1.1):** **ConSo** = Conrey-Soundararajan 2002; **ChS** = the Chowla-Selberg expansion, reduction and curve (CMP-1 rcs_curve). The bare two-letter form is not used. Sources are in `g2refs/` (md5s in §4). No external code was run, no author was contacted, and nothing is public.

## Verdict
No method read at source reaches (S) at any sigma0 < 7/8 uniformly over the odd primitive real characters of conductor 200 to 652.
Each one falls into one of four shapes:
- **per-conductor**: Low, Watkins, Platt-Trudgian, Fekete, Bateman-Grosswald;
- **positive proportion**: Conrey-Soundararajan;
- **conditional on an exceptional zero, and vacuous at small q**: Deuring-Heilbronn;
- **Siegel/Page width, which shrinks with q**: Page-Landau-Tatuzawa via Pintz, Haneke, and Goldfeld-Schinzel.

**Four corrections to the record:**
- **(F1) Conrey-Soundararajan's family is ODD.** It is chi_{-8d}, with chi_{-8d}(-1) = -1, not the even chi_{8d}.
- **(F2) "Low's criterion" is a sum over reduced forms.** It is not a theta-series positivity criterion. At h = 1 its first
  condition holds exactly when d <= 64 pi^2 e^{-2 gamma} = 199.12.
- **(F3) Bateman-Grosswald prove only the SIGN AT 1/2** below k = 7.0554. Negativity on all of (0, 1) is stated as "probable".
- **(F4) Goldfeld-Schinzel is an asymptotic** whose constant 6/pi is attained by the h = 1 configuration. That makes it circular for us.

The V3 sign question: no uniform sign result was found that is not a zero-free corollary or a per-d check (F5).

New framing point (F6, INFERRED): Platt-Trudgian Thm 3 already makes (S) true, as a FINITE fact, for every odd conductor <= 1e10.
So the open content of (S) as a statement lies entirely in q > 1e10. Under U3, the class-number application still needs a uniform
argument covering [200, 652].

## 1. The map (what each method can and cannot reach)

| Method | Read at source (location) | Can reach | Cannot reach | Label |
|---|---|---|---|---|
| **ChS: Chowla-Selberg / Epstein expansion** (Bateman-Grosswald 1964) | Thm 1 (p.366, (3)-(4)): a^s Z(s) = zeta(2s) + k^{1-2s} zeta(2s-1) Gamma(s-1/2)Gamma(1/2)/Gamma(s) + pi^s k^{1/2-s} H(s)/Gamma(s), with k^2 = abs(d)/(4a^2). Thm 2 (p.366-367, (7)-(8)): bound on H. Thm 3 (p.367, (9)-(11)): a^{1/2} Z(1/2) = gamma + log k - log 4 pi + 2 theta k^{-1/2} e^{-2 pi k}, so Z(1/2) > 0 if k >= 7.0556 (abs(d)/a^2 >= 199.2) and Z(1/2) < 0 if sqrt3/2 <= k <= 7.0554. p.367: "Z(s) vanishes in (1/2,1) if k >= 7.0556"; negativity on (0,1) for k <= 7.0554 is "probable" and "would require a more detailed numerical analysis" | The engine of our reduction. One form (h = 1, a = 1, k = sqrt(d)/2) with d >= 199.2 has a real zero in (1/2, 1). This is the 199 constant: 4 pi e^{-gamma} = 7.0555080 (COMPUTED) | Any statement about h > 1 fields, beyond giving each form's Z_Q. Not uniform in the zero LOCATION (that is G4's sigma*(d)). Negativity on (1/2, 1) for d <= 199 is NOT proved there (F3) | CITED-READ |
| **Low's criterion** (Low 1968) | Thm 2 (p.118): if (i) sum_Q a^{-1/2} alpha(a) >= 0, (ii) sum_Q a^{-1/2}(alpha(a) - H(s;a,b,c)) > 0 on (0,1), and (iii) sum_Q a^{-1/2}(b_{2n+1} + alpha^{2n+1}/(2n+1)!) >= 0 for all n >= 1, then L_{-d}(s) > 0 for s > 0. Here alpha(a) = log a + log(8 pi e^{-gamma}) - (1/2) log d. Thm 3 (p.118): d < 593000 and (i) imply (iii). Thm 4 (p.118): bound on H. Thm 5 (p.119): no real zero for d < 593000, except possibly 115147. p.118: "Theorems 2 and 3 essentially tell us that if L_{-d}(1/2) > 0, then L_{-d}(s) > 0 for all s > 0" | Per-d certificates, which are cheap and effective | (S) uniformly. Condition (i) is FALSE for specific d: 4507 moduli up to 3e8 (Watkins :154), handled by per-d perturbation (Watkins §3, :159-262). At h = 1 condition (i) reads alpha(1,d) >= 0, i.e. d <= 199.1208 (PROVED; COMPUTED: alpha(1,200) = -0.0022, alpha(1,652) = -0.593). So the criterion fails on exactly the hypothetical h = 1 fields, by design | CITED-READ |
| **Watkins 2004** (author's PDF) | Theorem (:52): no positive real zero for odd chi of modulus d <= 3e8. Low's (i)-(iii) restated (:99-115) with the BG expansion (:84-97); a perturbative repair when S0 < 0 (:159-262) | Finite range | Uniform statements: "a failure of (ii) would be very good evidence against GRH" (:152-153) | CITED-READ |
| **Platt-Trudgian 2610.29018** | Thm 1 (:74-75): no real zero s > 0 for real primitive chi with modulus <= 1e9 (odd: <= 1e10). Thm 3 (:353-354): odd, <= 1e10, no zero in [0,1]. Low's method is repeated (:196-280), with 28,593,004 sieve failures (:342) passed to Arb "lfunctions" | (S) at EVERY sigma0 > 0 for q <= 1e10, as a finite fact (F6) | Anything uniform. Under U3/U4 it does not count toward 199 (G_VARIATIONS V2) | CITED-READ |
| **ConSo: Conrey-Soundararajan 2002** (arXiv v1) | Thm 1 (:36-38): for at least 20% of the odd squarefree d, L(sigma, chi_{-8d}) > 0 for 0 <= sigma <= 1, with chi_{-8d}(-1) = -1 (:34-35). Density (:52-54): #{d <= x : zero in [sigma,1]} << x^{1-(1-eps)(sigma-1/2)}. Method: Selberg's argument principle plus mollified moments (:60-174, :505-560) | A positive proportion of ODD characters, in the right family shape (F1) | "All": U3 fails. Only the -8d progression is proved (:39-41 says the method extends to other progressions). Asymptotic only ("for all large x") | CITED-READ (published Invent. Math. version not read) |
| **Fekete / Chowla positivity** | CGPS 1999 :45-55: if f_p(t) = sum (a/p) t^a has no zero in (0,1), then L(s,(./p)) has no real zero s > 0. Baker-Montgomery: f_p has many zeros in (0,1) for almost all p (:73-76). The small-h primes 43, 67, 163 are where f_p does have zeros (:71-73) | Per-p certificates | Uniform: generically false (Baker-Montgomery) | CGPS CITED-READ; Baker-Montgomery CITED-SECOND |
| **Deuring-Heilbronn / Linnik** (Benli-Goel-Twiss-Zaman 2410.06082) | Cor 1.1 (:33-46): q > 400000 and a real zero beta1 > 1 - 1/(10 log q) imply that every OTHER zero satisfies beta < 1 - c4 log(c4/((1-beta1)(10 log q + log T + 107)))/(10 log q + log T + 107), with c4 = 1/16. Cor 1.2 (:55-62) is ineffective. The history (Linnik, Jutila, Graham, Heath-Brown) is at :66-77 | Repulsion GIVEN one exceptional zero; "at most one" | The first zero itself: it is (C)'s known wall. Vacuous for q in [200,652]: the window 1/(10 log q) = 0.0189 to 0.0154 (COMPUTED) is far inside w(q) = 0.47 to 0.125. The authors call it vacuous for q <= 4e5 (:46-47) | CITED-READ |
| **Page / Landau / Siegel / Tatuzawa** (Pintz VIII, 1977) | Thm 4 (Page, p.90): at most one simple zero in [1 - c/log D, 1], c = 1 + o(1) (2 + o(1) with Polya-Vinogradov). Thm 5 (Landau, p.90). Thm 6 (Tatuzawa, p.90, (2.1)-(2.2)). Thms 1 and 3 (Siegel, p.89) are ineffective | (1 - beta) log q >= c, "at most one" | Any fixed strip: the width shrinks like 1/log q | CITED-READ |
| **Haneke 1973** | Satz 2 (p.394, (1.21)): L(s,chi) != 0 for s > 1 - c6/sqrt(k) (d < 0), with c6 effective but unspecified. Satz 1 (1.19)-(1.20) bounds L'. The method is Page's: a lower bound for L(1) plus an upper bound for L' (p.393) | A Siegel-type width of order 1/sqrt(q) | A fixed strip. Defective per Pintz, and loses loglog abs(d) when corrected (GS p.572, Remark) | CITED-READ; defect CITED-SECOND |
| **Goldfeld-Schinzel 1975** | Thm 1 (p.571, (1)-(2)): 1 - beta = (6/pi^2) L(1,chi)/sum' (1/a) * [1 + O((loglog abs(d))^2/log abs(d)) + O((1-beta) log abs(d))], where sum' runs over forms with -a < b <= a < (1/4) sqrt(abs(d)) and the O-constants are effective. Thm 2 (p.571): bound on sum' per class. Corollary (p.572): 1 - beta >= (6/pi - eta)/sqrt(abs(d)) for abs(d) > c(eta) (d < 0). Proof (pp.576-577): a Perron integral of zeta_K(s+beta) over ideals of norm <= (1/4) sqrt(abs(d)) f(d) | Asymptotics for a Siegel zero at large abs(d) | See F4. Circular at h = 1. No numeric c(eta). No signed error | CITED-READ |
| **Siegel-zero determinant proofs** (OAI / Green / Banks / Kerr) | Held: PAR-1 C addendum (fc58dcb8) §1, bb-reviewed. Banks: (1 - beta) log q >= 3.0e-3 for q >= 1e10. The zero enters only through the classical L'/L inequality | Siegel shape, effective | A fixed strip; q < 1e10 | CITED-READ in PAR-1 C, not re-read here |
| **QRH 7/8** (OAI; leaderboard 0.8746075) | Held: Q78 (CITED-READ there) | The only uniform fixed half-plane: it gives D0 = 652 via the ChS curve | sigma0 < 0.8746 (G1's question) | held |
| **Chung 331** (Branch H, not Z) | Snapshot 09420f9, bound-331/latex/intro.tex:20-23, Thm thm:main: "-D fundamental, h(-D) = 1 implies D <= 331". bb's REVIEW_331 (21771d7c): the new parts check out, the six margins are THEIR CLAIM, and it is the same R1/R3 class as ours. bb finds no use for zero input (REVIEW_331 Q3) | A class-number bound of 331. README:9 says small-prime checks then give 163 | Any zero-free statement: it uses h = 1 (R1, R3). It supersedes every Branch-H milestone above 331 (548/400/300) AS CLASS-NUMBER BOUNDS. The Branch-Z sigma0-milestones (0.8564/0.8134/0.754) keep their value as L-function statements | CITED-READ (statement); margins THEIR CLAIM |

## 2. Findings

- **F1 (CITED-READ, two sources).** Conrey-Soundararajan's family is chi_{-8d}, "with chi_{-8d}(-1) = -1" (ConSo :34-35). Watkins agrees:
  "at least 20% of the primitive real odd Dirichlet characters chi with 8 dividing the modulus" (:22-24).
  - **What needs fixing:** G_PROGRAMME §0's "Even characters (for example the Conrey-Soundararajan family chi_{8d}, d > 0)", §1's "the
    wrong parity", and the recall behind bb F1 / REVIEW_G_PROGRAMME :110. The arXiv text has one stray "L(s, chi_{8d})" at :116, which is a
    typo against the rest of the paper.
  - **What this changes and what it does not.** ConSo is in the RIGHT parity, but two objections remain. The first is "a positive
    proportion, not all" (U3). The second is the progression (bb, REVIEW_G2 §1): the h = 1 candidates are chi_{-q} with q prime and
    q = 3 (mod 8), so their conductor is odd. ConSo's proved family has 8 | conductor and so contains NONE of them. Extension to
    other progressions is claimed (:39-41) but not done. KT-G0's scope, odd characters only, is unchanged and still correct.
- **F2 (CITED-READ plus PROVED).** Low's criterion is Thm 2's form sum (Low p.118). Neither Low's Thms 1-5 (pp.118-119) nor Watkins nor
  Platt-Trudgian contains the theta-positivity statement of G_PROGRAMME §2B. That statement stays FROM MEMORY and unattributed.
  - **The 199 constant is in Low (i).** Since k = sqrt(d)/(2a), alpha(a,d) = -(gamma + log k - log 4 pi) (PROVED). Comparing with BG
    Thm 3 (9): S0 = sum_Q a^{-1/2} alpha is, up to BG's theta e^{-2 pi k} terms, -sum_Q Z_Q(1/2) = -zeta_K(1/2). That is the sign of
    L(1/2) (Low p.118 says as much).
  - **At h = 1,** (i) is alpha(1,d) >= 0, which holds exactly when d <= 64 pi^2 e^{-2 gamma} = 199.1207700 (COMPUTED).
  - **Consequence: Programme B IS the ChS reduction read backwards.** No uniform proof of (i) can exist, because (i) is false for some
    d (Watkins :154). Prior: NIL as a uniform route. Recommendation: rename §2B "Low's form-sum criterion".
- **F3 (CITED-READ).** 7.0555 is Bateman-Grosswald's: Thm 3 brackets it as 7.0554 / 7.0556 (p.367 (10)-(11)), and the closed form is
  4 pi e^{-gamma} = 7.0555080.
  - **What BG actually proves:** Z(1/2) < 0 for k <= 7.0554, and a zero in (1/2, 1) for k >= 7.0556.
  - **What they leave open:** whole-interval negativity is "probable" only. Superposition to every field with -199 <= -d <= -3 is
    credited to Rosser "in another way" (p.367; Rosser CITED-SECOND).
  - **So V6** ("no real zero in (1/2,1) for d in (163,199]") is NOT a BG theorem. It rests on G4's d_M-monotonicity certificate.
- **F4 (CITED-READ): Goldfeld-Schinzel's three questions.**
  - **(1) Asymptotic or explicit?** Asymptotic: Thm 1 has effective but unstated O-constants, and the Corollary holds for abs(d) > c(eta)
    with no numeric value.
  - **(2) Circular?** YES. The proof is the ideal / Dedekind-zeta sum zeta(s)L(s,chi) = sum (Na)^{-s}, truncated at norm (1/4) sqrt(abs(d)) f(d)
    and evaluated by forms through Lemma 1 (pp.572, 576). At h = 1 we have sum' 1/a = 1 and L(1) = pi/sqrt(d). That gives
    1 - beta ~ 6/(pi sqrt d), which is exactly Lemma Z's forced zero (COMPUTED: 0.135 at d = 200, 0.075 at d = 652).
  - **(3) Is c > 6/pi^2, or is the error signed?** c = 6/pi^2 exactly, and both error terms are unsigned O's. At d <= 652,
    (loglog d)^2/log d is about 0.5 (INFERRED), so the estimate says nothing there.
  - **A loose end for bb.** GS's Remark (p.572) says 6/pi "could be improved by using the knowledge of all fields with class number
    <= 2". It also says Pintz proved 12/pi (Pintz II; CITED-SECOND, not read). By Thm 1, any constant > 6/pi valid for all large abs(d)
    excludes large h = 1 fields. It therefore uses (or implies) class-number information: a U4 collapse for our purposes (INFERRED).
  - **bb's ruling (REVIEW_G2 §4): Pintz is NOT load-bearing,** and Pintz II need not be fetched. Whatever its proof, 12/pi is a
    Siegel-type width c/sqrt(abs(d)), which shrinks with q and cannot give a fixed strip. bb finds the inference above well founded,
    supported by GS's Remark (gs_1975.txt :84-85) and GS Thm 1.
  - **Verdict on V4:** CLOSED, as bb predicted. It cannot move 199.
- **F5 (V3, the sign question).** Among the works read, every sign statement at a fixed sigma0 is one of three kinds:
  - per-d: Low Thm 2, Watkins, Platt-Trudgian, Fekete/CGPS, and BG Thm 3 per form;
  - positive-proportion: ConSo Thm 1, which proves positivity BY excluding zeros (:145-174);
  - Siegel-width.
  None is a uniform sign theorem in (1/2, 7/8). This is a statement about the works read, not a claim of non-existence.
  - **Structurally,** BG Thm 3 plus F2 show that P(1/2+) for all d >= 200 is literally Low (i) for h = 1. That is why V3 has the
    strength of the reduction (INFERRED).
- **F6 (INFERRED from PT Thm 3).** (S) restricted to odd conductors <= 1e10 is a known finite fact.
  - G_PROGRAMME §0's "any uniform strip below 0.8746 is a new theorem" holds as a STATEMENT only through its q > 1e10 part. That part
    is where the only proved inputs are Siegel-width (Banks 3e-3/log q).
  - As a PROOF that obeys U3, the [200, 652] part is still what 199 needs.
  - **Suggestion for the lead:** word the milestones as "uniform proof of (S) at sigma0" rather than "(S) at sigma0".
- **F7.** Deuring-Heilbronn (C) is confirmed at source as "repulsion given a zero". Its explicit window is vacuous below q = 4e5
  (BGTZ :46-47).

## 3. Not read at source (FROM MEMORY or CITED-SECOND, none load-bearing)
- **Not located:** Pintz, *Elementary methods II* (Acta Arith 31, 1976), which carries the 12/pi and the Haneke defect. bb rules it NOT load-bearing (REVIEW_G2 §4).
- **Not fetched:**
  - Baker-Montgomery 1990;
  - Rosser 1949-50;
  - Purdy 1972 (thesis);
  - Louboutin 2023;
  - Lu-Zaman-Zhao 2602.03626 (PT :445-449: no zero for sigma >= 1 - 1/(5 log q), q <= 1e10);
  - Morrill-Trudgian 2020 (PT :480-482: at most one real zero above 1 - 0.933/log q);
  - the Deuring, Heilbronn and Linnik originals;
  - the Invent. Math. version of ConSo;
  - Kimura and Guo (as in G_PROGRAMME §1).
- **Blocked:** AMS mcom pages return 403. Watkins was read from the author's own PDF instead.
- **Small discrepancies, noted only:**
  - PT's footnote 3 (:326-327) finds a factor-2 difference between Low's Thm 4 and Watkins p.421.
  - Watkins :159 cites "[2, Theorem 2]" (ConSo), but arXiv v1 of ConSo has only Theorem 1.

## 4. Files (all under q78/G/memos/)
- **Code (COMPUTED):** g2/g2_consts.py 27c2254548d0d3df2904d943aff73112, with output g2/g2_consts.out 37dc7f68c5baa980d979b273e2e931ea
  (python-flint Arb, 200 bits).
- **Sources** in g2refs/ (pdf md5, then txt md5 where there is one):

  | File | pdf md5 | txt md5 |
  |---|---|---|
  | pt_2610.29018 | 227594e435533d20345dbe6169c8a6ea | 3149a78ef6769ccbd1b6272aef399d38 |
  | cs_0111013 | 31d00540056a249fc75e8200de4d3b0a | 36334a5781e1e4addbdb1ef142395b5f |
  | cgps_9906214 | 31cb04443d1b19298d0be68334d2ac16 | 28be3e113eb836f6099d1fe85f5b7d4f |
  | dh_2410.06082 | d28d986174f028377a246ac038867013 | 213eb7f802eb1abb4a7db0390eeec760 |
  | watkins_realodd (magma.maths.usyd.edu.au/~watkins/papers/) | 1557f6f985679e4ada71f88a457ccb77 | e62971d189c0e442d28b6b2651d09753 |
  | gs_1975 (numdam ASNSP_1975_4_2_4_571_0) | 96d10b9fa772bc9be17d5d42374e98b3 | 6f39bcd22c9a5c0510fd249d7de7b9b8 |

  The scans below come from matwbn.icm.edu.pl and were read as page images:

  | File | Acta Arith location | pdf md5 |
  |---|---|---|
  | bg_1964_aa9136 | 9 (1964) 365-373 | bb54852f50232fc76b816275f971eed5 |
  | low_1968_aa14110 | 14 (1968) 117-140 | 82c9abc56cd9f965b5c63acbb6ee6032 |
  | haneke_1973_aa2243 | 22 (1973) 391-421 | 2940ff1acd13f10c28c66945b4ac4c26 |
  | pintz8_1977_aa3318 | 33 (1977) 89-98 | 73b8ff77cce004a5e8ad670f73a1f82b |
- **Held, not re-read:** par1/C/addendum_siegel.md fc58dcb8a0c21a061b5fb7ba7e264830; chung331/REVIEW_331.md 21771d7c46b88179251046dd5558b484.
