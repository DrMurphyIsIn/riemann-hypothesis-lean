# bb: the con-leche / con-ron provenance (resolves the paper's "con-* citation and authors" TODO)

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Sources were read this session, read-only.

## Primary sources

**1. https://github.com/leanprover/con-leche (README).**
- Repository description: "An external checker for the Lean theorem prover that is proven (in Lean) to be consistent in that
  it does not accept a proof of False."
- Authorship: "It was implemented and proven to be consistent by Claude (Fable and Opus), under heavy supervision by Joachim
  Breitner at the Lean FRO."
- Theorems named in the README:
  - `no_False_declaration`: an export file containing a `theorem … : False` declaration is not accepted;
  - `model_exists`: every accepted environment has a model in suitable set theory, following Mario Carneiro's model of Lean's
    type theory.
- "It uses its own term representation, so it does not rely on Lean's `Lean.Expr`."
- It has a `--trusted` mode that omits the extra certification checks.

**2. https://github.com/leanprover/con-ron (README).**
- Repository description: "A rust port of con-leche".
- Authorship: "This was written by AI under supervision from Joachim Breitner at the Lean FRO."
- Relation to con-leche:
  - It now "deviates from con-leche in term representation and its approach to caching and memoization, while still sticking
    close to con-leche's algorithm".
  - An Aeneas translation proves that the Rust code refines con-leche's checking algorithm.

**3. L. de Moura, "Lean Now Ships with Verified Kernels", 15 October 2026**
(https://leodemoura.github.io/blog/2026-10-15-lean-now-ships-with-verified-kernels/).
- Lean v4.35.0 ships nanoda, lean4lean, con-leche and con-ron, plus `leanchecker`, and runs them with `lake check --paranoid`.
- It confirms both authorships.
- Its caveat: con-leche "is not bulletproof, because there might be bugs in the compiler and runtime used to build it". This is
  why con-ron exists: a different compiler and runtime.

## Consistency with what bb saw in the binaries

- The `--help` of the con-leche bundled with **v4.35.0-rc3** names the soundness theorem `ConLeche.no_proof_of_False`. The
  README names `no_False_declaration` and `model_exists`.
- The names differ between versions. The paper quotes the bundled help text, which is accurate for the binary that was run.
  Both can be cited.
- The paper's description stands as accurate: con-leche is a separate implementation in Lean with its own term datatypes;
  con-ron is a Rust port; they are independent of Lean's C++ kernel, but not of each other.
- **Refinement:** "not of each other" means they share an algorithm, while differing in compiler, runtime and term
  representation.

## Proposed text (replaces the TODO at main.tex l. 538, "…we have not seen their own sources \todo{citation and authors…}")

> \lean{con-leche} \cite{conleche} was implemented, and proved consistent in Lean, by Claude under the supervision of Joachim
> Breitner at the Lean FRO; its README states the theorems \lean{no\_False\_declaration} and \lean{model\_exists} (every
> accepted environment has a model in set theory, following Carneiro's model of Lean's type theory). \lean{con-ron}
> \cite{conron} is a Rust port of it, written by AI under Breitner's supervision, with an Aeneas proof that it refines
> \lean{con-leche}'s checking algorithm; it differs in term representation, caching, compiler and runtime. Both ship with Lean
> \lean{v4.35.0} \cite{deMoura2026}.

Keep the existing sentences about the bundled help text and the three lineages.

## Proposed bib entries

```bibtex
@misc{conleche,
  author       = {{Lean FRO}},
  title        = {\texttt{con-leche}: an external checker for {L}ean, proven consistent},
  howpublished = {\url{https://github.com/leanprover/con-leche}},
  year         = {2026},
  note         = {Implemented and proven consistent by Claude under the supervision of J. Breitner (README)}
}
@misc{conron,
  author       = {{Lean FRO}},
  title        = {\texttt{con-ron}: a {R}ust port of \texttt{con-leche}},
  howpublished = {\url{https://github.com/leanprover/con-ron}},
  year         = {2026},
  note         = {Written by AI under the supervision of J. Breitner; refinement of con-leche proved with Aeneas (README)}
}
@misc{deMoura2026,
  author       = {de Moura, L.},
  title        = {Lean now ships with verified kernels},
  howpublished = {\url{https://leodemoura.github.io/blog/2026-10-15-lean-now-ships-with-verified-kernels/}},
  year         = {2026},
  note         = {15 October 2026}
}
```

## TODO 10 (Ingham's theorem number): still OPEN

- bb searched and read arXiv 2507.13780 (Broucke), which cites Ingham's tract without a theorem number for this implication.
- No source read this session gives the number. Leave it as "\cite{Ingham1932}" with no number, or keep the TODO.
