# REVIEW_REC1_PAPER: bb's review of the REC-1 paper draft (h ≤ 3500)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I read paper.tex and refs.bib to EOF.
- I checked against the record: REVIEW_REC1_R1CHECK a9d68aa7, REVIEW_REC1_A2 bde08405, KT_REC1_v2 6eaae52f, R2_HECKE
  d2665af5, RANGE2_MJ16 25048c19, PLAN, STATEMENTS, r1check/R1CHECK_REPORT, p1/certify_p27.out.
- I checked against the sources on disk: Kimura arXiv:2610.21511v2 text (4063498011…) and Jaswal's text (3d6cb3e8…).
- I checked Tao's challenge against memory reference_tao_siegel_challenge, recorded on 10-20 from the blog.
- No team file other than this one was written. Nothing leaves the team without the user's word.

**Object.** paper/paper.tex **52efd52cccf1af324477f504cb82db46**, refs.bib 8f6c1ecc, paper.pdf e7368dd6.

## Verdict: NOT YET. Four required edits (R1–R4); the numbers themselves are right

## (a) Numbers and status: all match the record

| claim | record |
|---|---|
| (K): log q ≥ 350131/10000 ⇒ (1 − β) log q ≥ 1193/200000 | Kimura Thm 1, second part (text :85–87); PLAN :15; R2_HECKE :66 ✓ |
| "Lean-checked according to its author, not replayed" | KT_REC1_v2 :7 and :130; Jaswal's abstract uses the same words ✓ (but see R3) |
| MJ16: min L(1, χ) ≈ 0.17070, so h > 7640 | RANGE2_MJ16: MJ16 §7.1 (mj16.txt:906–911), with Δ = −107 415 709 003 inside range (2), and √(1.98·10¹⁰)·0.1706/π > 7640 ✓ |
| 50 299 869 / 3 495 584 467 / h = 3477 (red, range-(1) values) | R1CHECK: sha cedfb7c4…, 50 299 869 lines, max 3 495 584 467 at h = 3477 ✓ |
| Jaswal 36 993 853 / 2 562 211 723; Kimura 16 453 493 / 1 062 350 083; digests equal | R1CHECK ✓; Jaswal's and Kimura's abstracts ✓ |
| 6 018 478 352 fundamentals; 1980 segments, no gaps | R1CHECK_REPORT :10, :12 ✓ |
| range (3) at N = 3000: n treated and step-(iii) counts = Jaswal; total 535 275 800 332 314 | REVIEW_REC1_A2 ✓ |
| (3)/(4) boundary ⌊e^{35.0131}⌋ = 1 606 926 912 624 720 | REVIEW_REC1_PLAN (e^{35.0131} = …720.6998) ✓ |
| range (4): h ≥ 3562; "reproduces Jaswal's value" | certify_p27: g(e^{35.0131}) ∈ [3561.2977850298…], > 3561 ✓ |
| sieve residues {3, 7, 11, 15, 4, 8} mod 16 and 9 ∤ n ⊇ fundamental | ✓ (D ≡ 1 mod 4 gives n ≡ 3 mod 4; D = −4m gives n ≡ 4, 8 mod 16) |
| PARI "unconditionally correct for \|D\| < 2·10¹⁰" | PLAN :31, quoting usersch3.tex ✓ |

**Precision nits (in the file).**
- **"Repeated runs give byte-identical output"** (§3, item 3). Only a2_00 and a2_01 were re-run (K2). Say "repeated runs of two
  intervals".
- **"The minimum … over 1.98·10¹⁰ ≤ |D| < 2⁴⁰ that they record."** MJ16 record the minimum over the whole tabulation. It is
  attained at Δ = −107 415 709 003, which lies in range (2). Word it that way.
- **"Our code reproduces Jaswal's value to every printed digit."** Fine as stated if Jaswal prints 3561.29…. If he prints only
  "h ≥ 3562", say "reproduces his bound".

## R1 (required): Tao's challenge is mischaracterised (§1)

- **What the draft says.** "Asked, among other things, how far one can push the classification of imaginary quadratic fields by
  class number with machine-checkable arguments."
- **What the challenge was.** Tao's 2026-10-20 post, "An experimental AI-math challenge: using tenth discriminant bounds to explore
  arguments ruling out Siegel zeroes", asked for an **effective upper bound on a hypothetical tenth class-number-one
  discriminant, without Heegner's methods**, as a test bed for the new arguments against Siegel zeros. AI use was allowed if
  disclosed; it was **not a race**; Lean was welcome.
- **Rewrite** along those lines. The honest link is that Kimura's and Jaswal's classifications, and this one, grow out of the
  same explicit Siegel-zero bounds the challenge was about. Fix the bib title to match. (The 10-19 post, "A sketch of the proof of
  non-existence of Siegel zeroes", is a natural companion citation.)

## R2 (required): "every component re-implemented" overclaims (abstract; §1)

Range (2) is cited (MJ16), not re-implemented, and (K) is cited. Say "every computational step of ranges (1), (3) and (4) was
re-implemented independently".

Likewise §5 says "Ranges (1) and (3) rest on agreement between independent programs". That holds for range (1), with range1.c
and PARI. **Range (3) at N = 3500 was run by our sieve alone.** Its evidence is the exact reproduction of Jaswal's N = 3000
counts, plus the coverage checks at 3500. State it that way. (§1's bullet, "against an independent second program *or*
against the published data", is fine.)

## R3 (required; an underclaim in §5 and around (K))

- **Kimura's own account is stronger** than the draft conveys. Theorems 1 and 10 are Lean-checked by "the Lean kernel, a replay
  of all declarations they depend on, and an independent kernel" (Kimura :92–96). He calls his h ≤ 2000 result
  *unconditional*. Say "Lean-checked, with two kernels, according to its author".
- **(K) also follows from OpenAI's half-plane Re s > 7/8,** as Jaswal notes. If β > 7/8 is excluded, then
  (1 − β) log q ≥ (log q)/8 ≫ 1193/200000 for log q ≥ 35.0131.
- **The team has kernel-replayed that formalization with two kernels.** `OAI.DirichletCharacter.LFunction_ne_zero_of_seven_eighths_lt_re`
  was replayed with both kernels on 2026-10-07 ([local path] replay tools]/REPLAY_REPORT.md), and that replay is already cited publicly via
  the QRH / Λ ≤ 9/32 release.
- **So the footing (K) rests on a kernel-checked statement we replayed ourselves.** The 7/8 proof is unrefereed, and its
  statement fidelity was checked at replay. Whether to say this, and how, is the **user's** call. As it stands, "We have not
  yet replayed that formalization" is true of Kimura's, but undersells the kernel status of (K).
- Optionally, for completeness, as Jaswal does: Cureton–Thorner's 31/32 half-plane for Dedekind zeta (with Lean) also implies
  (K).

## R4 (required wording): independence and title

- The review was "a separate, independent session". It was a separate **AI** session of the same model family under the same
  operator, not a human referee. Say so; the AI-disclosure paragraph is the place.
- The title's "built for kernel verification" claims more than the abstract ("a basis from which … can be carried to a fully
  kernel-checked one"). Suggest "… an independent extension, toward kernel verification".

## (b) Attribution: fair, with the R3 additions

Kimura (footing and reduction), OpenAI (the argument), Jaswal (method, parameters, data, "the method is his"), Watkins, MJ16,
PARI and Tao are all credited, and the acknowledgment is generous and precise ✓. Two additions would make it complete:
- the other routes to (K) (OpenAI 7/8 and Cureton–Thorner 31/32, per R3);
- Banks, Kerr and Green, who are named in Kimura and Jaswal as independent proofs of the Siegel-zero bound. They are optional,
  but in the spirit of the challenge.

## (c) §5 kernel status

- **Overclaim:** range (3) is not "independent programs" (R2).
- **Underclaim:** (K) (R3).
- Otherwise accurate ✓: (4) is a short argument plus an interval-certified constant, a natural first target. Kimura's analogous
  Theorem 10 is already Lean-checked per Kimura, which is worth one clause. (2) is a large cited tabulation. Kernel replay of (3)
  is impractical (hundreds of days).
- The CN1 and HCN DOIs match the tenth-discriminant record: 23563656 is v1.1.0, the determinant route, and 23578359 is v1.2.0.

## (d) Citations to verify at source before release

1. **Tao:** both post titles and dates (10-19 and 10-20) and the URL; quote "not a race" only if verbatim.
2. **OpenAI:** use Kimura's entries. [Ope26d] is "Uniform exclusion of Landau–Siegel zeros", OpenAI Math Release preprint,
   github.com/openai/math/blob/main/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/paper.pdf. [Ope26a] is
   "OpenAI math: model-generated manuscripts and Lean formalizations", github.com/openai/math, commit 3014888. Verify both at
   the repo. The local [local path] replay tools] has no preprints/ folder.
3. **Watkins:** Math. Comp. 73 (2004), no. 246, 907–938. This matches Kimura's [Wat04]; verify at source.
4. **MJ16:** add Math. Comp. **85 (2016), no. 300, 1983–2009** (per Kimura's [MJ16]; verify).
5. **Kimura arXiv:2610.21511v2:** the v2 date. **Jaswal:** Zenodo 23547020 (v5) and 23251366 (data). **PARI:** 2.17.4.

Range-(3)-dependent values stay red until `cover_check --runs p3/runs p35_ 3500` PASSES and bb confirms it.

No RH-facing claim. AI review by bb, NOT an operator read-back.
