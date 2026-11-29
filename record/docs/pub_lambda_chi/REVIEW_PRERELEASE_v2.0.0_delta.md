# REVIEW_PRERELEASE_v2.0.0_delta: bb's check that the pre-release edits were applied

2026-11-01. **AI review by bb, NOT an operator read-back.** I read and grepped the files and compiled a scratch directory copy of the paper.
No team file other than this one was written. The v2/ inputs are pinned by BRIEF_ASSEMBLY, so they were left untouched.

**Object.**
- v2/paper/main.tex **fe679da82c63841f30a8f2965ffd4716**, main.pdf e415b066.
- certificates/README.md a9d04ab0, MANIFEST.md db7cae99.
- CHANGES_v2.md 75f68aee.
- provenance/REVIEW_PRERELEASE_v2.0.0.md d3a2e9eb, a byte-identical copy of the review.

## Verdict: all required edits are APPLIED correctly; one residual, in an internal file

| item | where | status |
|---|---|---|
| R1 "bit for bit" | abstract, T2, rows 4a/4b, §7.5, Use of AI, App. B | ✓ No "bit for bit" or "bit-identical" remains in main.tex, README or MANIFEST. Eight "except wall time" phrasings. T2 and App. B cite REVIEW_PRERELEASE_v2.0.0 for p2z_arb and rhi_monotone |
| R2 defect attribution | T2 | ✓ "four defects … three by a second agent session and one by the reviewer" |
| R3 Lean-rational labels | §7.5 (:850), Thm 7.3, CHANGES §2, README | ✓ Exact values 0.27831962506… / 0.27911134136… are given with rounded-up 0.2783197 / 0.2791114, and the :.7f displays are explicitly marked "not upper bounds". U1 even is now **0.4908346** (certificate value, rounded up) |
| R4 literature search | §7.6 | ✓ "by the Y3 session" |
| R5 Siegel clause | §7.2 Values | ✓ "consistent with the Siegel sanity check of §7.7" |
| R6 conductor dependence | §1.5, §7.1 | ✓ "explicitly only through ℓ/4, and otherwise only through the centre R …, which ℓ moves to the right" |
| R7 Lean content | §7.4 | ✓ "the unconditional arithmetic fact that T(ℓ) + b/2 < 9/32 for every N ≥ 10⁸; that this quantity bounds Λ_χ is Thm C2, in classes T2–T4" |
| N1 one core | §7.1 | ✓ "one core per worker; the G1 cover used six workers" |
| N2 Platt height | §7.6 | ✓ "to a height h_N ≥ 10⁸/N" |
| N3 "blind to ζ" | §7.7 | ✓ "gives nothing for the 'zoo' … because they violate its Euler-product inputs" |
| N4 README §4 | certificates/README:78 | ✓ "The auditor re-ran both …" |
| N5 TODOs | date, DOI, author confirmation | open by design (filled at release) |
| N6 "independent" | abstract | ✓ "a separate AI auditor session" |

**Compile.** A scratch directory copy of main.tex fe679da8, with refs.bib and main.bbl, gives pdflatex rc 0 on three passes, 0 errors, no
undefined or multiply defined references after pass 3, and **38 pages**.

**Residual (internal, not shipped).** CHANGES_v2.md:72, in the §2 C2 statement block, still reads "REVIEW_Y3_G1 4b4d8aab (bit-for-bit
reproductions)". §1 and the §4 Zenodo paragraph are clean. Because CHANGES_v2 75f68aee is pinned as the assembly input, I did not
edit it.
- **The lead should either fix it in a v2/ bump, or make sure the assembly's README, NOTICE and .zenodo.json text does not copy that
  phrase.**
- I will check for it in the release-repo delta. Its hygiene scan should also grep "bit for bit / bit-for-bit".

AI review by bb, NOT an operator read-back.
