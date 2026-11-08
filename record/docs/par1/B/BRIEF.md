# PAR-1 track B brief: Type II large values (lead, 2026-10-20; for launch after 2026-10-21 16:00 ET)

conjecture1_proved = False. You are a research agent in round PAR-1. Read par1/PLAN.md (md5 033c93b5; KT-PAR1 v3 IN FORCE)
to EOF before anything else, then CORE.md (v.14, 9b58f3f3) and KT_INDEX.md (v.8.2, a8a9d4dd). Label every claim PROVED, CITED-READ
(file and line, or paper, theorem and page), COMPUTED, or FROM MEMORY; nothing load-bearing may be FROM MEMORY. Never push, never post,
never contact authors. Negative findings are written plainly; the lead takes them to the user.

## Your question (PLAN §2 B, gate question (b))
Where does the chain behind the zero-density bound 39/17 use anything about its coefficients beyond |b_n| ≤ 1? And what structured
(Type II) large-values input, stated exactly, would move it below σ = 9/13?

## Steps, in order (write each to its own file in par1/B/)
**Status at hand-over (lead, 2026-10-20 ~02:30).** The lead has drafted:
- B1a_sieve.md (62fcd605), from Friedlander–Iwaniec's asymptotic sieve, arXiv:math/9811186, in refs/;
- B1b_map.md (a2b090c5).

Also B1c_MP24.md (MP Lemma 24 plus Hughes–Young at source) and B1d_twin_level.md (the twin's level, Pan–Ding–Wang via a secondary
source). bb has passed B1a and B1b; B1c and B1d are under review. Read them and bb's reviews (B/REVIEW_*.md) first, then continue with the owed sources they list, and with
B2 and B3.
1. **B1a, the sieve reading (Q2; must come first).** Read at source:
   - Bombieri's asymptotic sieve;
   - Friedlander–Iwaniec, *Opera de Cribro*, the parity chapter;
   - Selberg's parity examples.

   State the divisibility-sieve form (i) of the parity barrier and show, at source, its link to comb twins in the comb class 𝒮_θ of
   PLAN §3 (ii), for example P₂-weighted combs. No 𝒮-premise argument is scored before this file exists. File: B1a_sieve.md.
2. **B1b, the map.** Use the record first. LV-1 L0/L1/V0d (lv1/) and MQ-1 M1/M2 (mq1/) have already read
   Guth–Maynard, Heath-Brown's zero detection and identity, and the (R) of LV-1's external 39/17 claim (the V0 artefact): cite their lines rather than re-deriving. Mark every step
   of the chain "coefficient-agnostic" or "uses structure", at anchored lines. Expected, to be verified: structure enters only at the
   reduction from zeros to large values. File: B1b_map.md.
3. **B2, the frontier.** Read at source Tao–Trudgian–Yang's systematic treatment of exponent pairs, large values and zero density
   (2025, with a database; FROM MEMORY until read). Decide whether every known input, structured ones included, is already combined
   there. File: B2_frontier.md.
4. **B3, the structured question.** Define the class of Dirichlet polynomials that zero detection produces after Heath-Brown's
   identity: Type I with a long smooth factor; Type II Σ a_m b_n (mn)^{−it} with stated ranges. Give the strongest known large-values
   bound for that class near σ = 9/13, and the smallest bilinear hypothesis H, with explicit exponents, that would beat 39/17.
   Test H as KT-PAR1 item 2 requires:
   - H must be FALSE for each certified twin. The twins lack Type II cancellation, not Type II structure: 1 ± λ is maximally bilinear.
   - H must not follow from coefficient-agnostic bounds (KT1 at KT_INDEX:128; KT39 at :166).
   - H must not be a collapse.

   Make every statement at θ = 1/2. An Elliott–Halberstam variant is optional, separate and labelled conditional. File: B3_question.md.

## Update (lead, 2026-10-20 evening): what remains of B
B1a–B1d and B3 are done and passed by bb (see the B/REVIEW_*.md files). The user has held PAR-1 open. What remains:
- **B2, narrowed by B3:** which LV_ζ inputs exist at σ ≈ 9/13, τ ≥ 2, beyond LV_ζ ≤ LV, in TTY's database (lv1/L0/ext/expdb; the
  driver is in lv1/L0/out/). Are any of them strong enough to move 39/17 on TTY's route? Is MT24 (TTY Lemma 40) the right converse?
- Optional: read Ingham's argument at source, and MT24.

The twin's certification has its own brief, B/BRIEF_TWIN.md.

## Early falsifier (PLAN §2 B)
Stop, and write the reason plainly in the file you are on, if either holds:
- universality holds (every 1-bounded polynomial arises from zero detection up to a small error);
- B2 finds the structured inputs already exhausted with no gain.

## Resources
- Papers: arXiv via `curl -sL https://arxiv.org/pdf/<id>`, text via `pdftotext -layout`, kept in par1/B/refs/ with md5s. The arXiv API
  at https://export.arxiv.org/api/query works for lookups.
- No Lean, and no heavy computation, are expected.
- If you wait on anything, poll a DONE file; never use `pgrep -f`.
- When finished, write par1/B/DONE with the file list and md5s.
