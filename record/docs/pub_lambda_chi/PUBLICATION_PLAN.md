# Publication plan: Λ_χ ≤ 9/32 for every real primitive Dirichlet character, kernel-checked (lead, 2026-10-29)

**The user's decisions (2026-10-29):**
- "Venue I think should be hexagon and Zenodo."
- "Certainly we should credit carefully and present accurately and pair the lean with a very well written and readable
  paper."
- Earlier: "This seems worth preparing for publication."

**Defaults chosen by the lead (the user may override any of them):**
- **Working repo name:** `real-dirichlet-dbn-lean`. Local only, at [local path]. Its layout mirrors
  [local path] (the 10-10 release pattern).
- **Author:** Peter W. Murphy (as in the Newman CITATION.cff). Git identity: the GitHub noreply address, as for
  telperion, with Co-Authored-By trailers only and NO Claude-Session trailer.
- **Licence:** Lean code Apache-2.0; the paper CC-BY-4.0 (the math-licensing split).
- **Working title:** "Every real primitive Dirichlet L-function has de Bruijn–Newman constant at most 9/32: a kernel-checked
  proof in Lean 4".
- **Scope:** the main theorem (bb_real_primitive_meaning_oai), plus a short clearly separated section on the OAI-free
  companion results for ζ (Λ ≤ 225/512 via Cureton–Thorner; Ingham's ψ bound at 31/32+ε). The user may cut that section.

## Accuracy rules for the paper (binding)
- **Credit:**
  - de Bruijn (1950, Thm 13) for the engine;
  - Freire–González-Riquelme–Muñoz–Poblete–Salinas (arXiv 2610.27343, Remarks 3.1/3.4) for the conditional statement
    Λ_L ≤ D²/2 = 9/32 under the 3/4 strip;
  - OpenAI for the Dirichlet 7/8 theorem (cite the preprint and the Lean repo at adc7f124);
  - Gauss for the sign theorem;
  - Mathlib for the L-function API;
  - Cureton–Thorner for the 31/32 half-plane in the companion section;
  - Polymath 15 and Rodgers–Tao for the ζ context.
- **The contribution is stated exactly:** the end-to-end KERNEL PROOF, plus reusable formal components (the generic de
  Bruijn theorem; Gauss's sign theorem for real primitive characters; the bridge from the theta kernel to completedLFunction).
  NOT a new analytic bound. Explicitly not progress on RH or GRH (those correspond to Λ ≤ 0).
- **The trust base is stated plainly:**
  - the Lean kernel plus the independent checkers that ran;
  - OpenAI's Lean proof (kernel-checked; its manuscript unrefereed);
  - Mathlib's definitions;
  - our ChallengeDefs (Hchi);
  - the sandboxed Comparator run (when done) versus the earlier unsandboxed replays.
- **AI-use statement:** honest and specific. Name which parts were produced by AI agent sessions (proof engineering, the
  audits) and what the human author did.
- **Readability:** a literate exposition. Every Lean statement appears next to its mathematical reading, with a guide for
  reading the formal statement, and the mathematics is self-contained enough for a number theorist who doesn't read Lean.

## Workstreams
1. **The sandboxed Comparator run** (bb authors the challenge, the contrarian runs it, bb verifies), per
   COMPARATOR_RUN_SPEC.md (3fc6b5d6).
2. **The paper** (agent pub_writer), LaTeX in [local path]. Then bb's mathematical and fidelity review,
   then the user's read. An outside human read is recommended before publishing.
3. **The release repo** (agent pub_assembler): the Lean sources from bb's VERIFIED local copies, with an md5 manifest
   cross-checked against bb's reviews; OpenAI's dependency pinned; reproduction instructions; a CI verify workflow; README
   (verbose and conversational), LICENSE, LICENSING.md, CITATION.cff, .zenodo.json (no token anywhere).
4. **Gates, the USER's word at each:** create and push the public GitHub repo; publish the Zenodo deposition (token
   handling as for Newman: scratch directory only, used once, deleted); submit to Hexagon (the user's account).
