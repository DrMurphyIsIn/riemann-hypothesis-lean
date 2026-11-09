# Notes for E6 (assembly, audit, Comparator, controls) -- collected by the lead

- bb REVIEW_ELEM_KT6_E0 (83a80800), item (a): the final theorem must be NAMED CN1.classNumber_eq_one_iff (in a module such as
  ELEM.Main), proved from ELEM.classNumber_eq_one_iff_of_hyps applied to the 8 proved hypotheses.
- bb note: E5's spare finite-side theorems (ELEM/Sieve/Bridge.lean, exists_isWitness_of_dOf_lt) duplicate the glue's. Drop them
  or mark them unused before the KT (3) audit, so that the reviewed surface is the used one.
- KT (1a) / K-a: the axiom check must be closure-based, cross-checked against collectAxioms, with no re-declaring module in the
  audit environment (see the memory note on #print axioms caching).
- Caveat for the replay: packagesDir is the shared [local path] replay tools] tree, so the dependency .oleans are shared (as for KT-5).
- Controls: DropSquarefree and Nine167 (statement side); No31 and 167 (E5, already rejected); the postulated-axiom bound.
