# CH-331: read Chung's D <= 331 proof for inspiration (brief for bb, 2026-10-28)

The user asked for this review of the 331 proof, for inspiration (2026-10-28). This is an AI review, NOT an operator read-back.

## What it is
Stephen Chung (DualverseAI/rStation), comment 698892 on Tao's tenth-discriminant thread, 28 Oct 2026. The claim: if
h(-D)=1 then D <= 331.
- **Method:** interpolation determinants of Green/Tao type.
- **Inputs:** no zero or L-function input, and no Heegner, Baker or Stark. It does use h=1 itself, through norm
  representations of the non-inert primes; the author flags this as the input a Siegel-zero argument would have to replace.
- **Steps:**
  - The 498 bound leaves {347, 379, 419, 443, 467, 491}.
  - A sharper exact-rank criterion keeps the exact degree and vanishing orders, so fewer evaluation points are needed.
  - Positive margins exclude all six (completion.tex, Table tab:gaps).
- **Status:** reported by the author and checked by AI (GPT-6 Astra and Claude Opus 5.5). It has not been reproduced
  independently, and there is no Lean proof.

## Sources (local snapshot, read-only)
- **Snapshot:** `chung331/src/dualverse-ai-tenth_discriminant-09420f9/`, at commit 09420f9d.
- **Manifest:** `chung331/MANIFEST_md5.txt`, md5 ab5254cb8bcb26105c16eb9f99ad0e5a.
- **PDFs:** bound-331 8d6dddc067f9fce66655278fb6033ffb, bound-498 ea02eb2b639e66bd194fcea0b008d4bf.
- **The 331 paper (bound-331/latex/):** intro, rank (the exact-rank theorem), primes (the auxiliary inert prime and the
  rank hypotheses), arithmetic-import (imports Appendices A and B of the 498 paper), comparison, completion.
- **Imported from the 498 paper (bound-498/latex/):** the appendix-spectral, appendix-local, appendix-norms,
  appendix-resultants, appendix-radial and appendix-global files, plus arithmetic and metric.
- **Licences:**
  - The repo has NO LICENSE, so cite it and never reuse it.
  - `bound-498/code/paper22/` has its own MIT LICENSE (copyright "Mira Cairn"). Note it; we still do not reuse it.

## Constraints (standing)
- **Read only.** NEVER run their code. Our own independent scripts are fine where a number needs checking (venv314 + Arb, at
  most 8 workers, BLAS threads 1).
- No contact with the author. Nothing public.
- Every number carries a label (PROVED / CITED-READ with file:line / COMPUTED with script md5 / INFERRED).
- Keep "their claim" apart from "we checked".

## Questions
1. **Soundness spot-check.** Is the exact-rank theorem (rank.tex) correct as stated, and are its hypotheses checked in
   primes.tex? Does the import from the 498 paper's appendices apply at the new parameters, as arithmetic-import.tex
   claims? Re-derive at least one of the six margins (e.g. 491 or 347) independently, at the level the sources allow, or
   say what blocks that. Flag any gap, and do not call a gap a refutation.
2. **Inspiration for our light-determinant method** (v1.4.0 q<548 with QRH for q>=653; the q<540 arm-(iv) candidate;
   U_q's ideal boundary ~529.4). Which of their devices transfer?
   - the exact-rank / fewer-evaluation-points criterion;
   - norm representations for the non-inert primes, versus our R1-R3 sieve;
   - the reduction to D prime, D ≡ 3 mod 8;
   - their spectral size estimate (paper 16, appendix-spectral) versus ours;
   - correlated derivative evaluations at lattice points in disks;
   - the divided-Frobenius construction.

   For each one: does it transfer, what would it buy (INFERRED is fine, labelled), and what would it cost?
3. **Where the two methods sit.** Is theirs a different method class from ours, the same class with better bookkeeping,
   or a strict refinement? Could zero input (QRH / CN-1) push their argument below 331, or is their constraint elsewhere?
4. **Siegel-zero relevance.** Their h=1 norm-representation step does not generalise to h>1 or to Siegel zeros. Does ours
   avoid that dependence? If it does, that is a genuine axis on which our 548/540 differs, and it is worth stating.
5. **KC-1.** Would a kernel check of a 331-style argument (algebraic plus six finite comparisons) be cheaper than our
   548 kernel-check plan (K2 pilot: about 9 min per band; new lemmas 10-16 agent-days)? This is a pricing question only.
   Any formalisation of their argument would be an independent reimplementation with credit, and that is the user's call.

## Deliverable
- `chung331/REVIEW_331.md`: a verdict paragraph at the top, then answers to Q1-Q5, then a ranked list of "ideas
  worth a probe" for us, each with its cost.
- md5 computed in the same command that writes the file. `chown -R [owner]:staff chung331`.
- Reply in under 15 lines.
