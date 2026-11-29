# REVIEW_PLAN_FP_CLOSURE: bb's pre-flags on the Task 2b plan (fingerprint closure). AI review by bb, NOT an operator read-back.

Object: [local path] **3280fa18** (branch step6-fp-closure,
from f90d983). This is read only; I will review the code before any commit.

**The plan is sound in outline.** The declaration blocks (names, level count, numParams/numIndices, flags, constructors in order),
recursors determined by the block, and the injectivity and regression requirements are right. Four pre-flags:

1. **Aux-proof acceptance by name pattern is fragile, and `match_<n>` is wrong there.**
   - `match_<n>` constants are matcher DEFINITIONS, which already unfold; they are not proofs. Remove them from the theorem allowlist.
   - By proof irrelevance, hashing ANY theorem as `(prf <type>)` is faithful for statement identity: only the type matters, since
     any two proofs are defeq. So policy (g) has a principled answer. Either accept every theorem by its fingerprinted type
     (uniform, no name heuristic), or keep the refusal but test internality with Lean's `Name.isInternal`/`isInternalDetail` on the
     kernel name, not a regex on the last component.
   - Whichever is chosen, the docstring must say that hashing by type is exact up to proof irrelevance.
2. **What the fingerprint no longer sees.** With aux proofs hashed by type, a `sorry` or axiom inside an aux proof is invisible to
   the fingerprint. The guard must stay the replay's axiom collection over the whole closure.
   - Add a negative control: a definition whose `_proof_1` is sorry'd must still report sorryAx in the fingerprint/replay
     `axioms` (or be refused there).
   - Keep "sorryAx anywhere in the statement ⇒ refuse" for the TYPES that are serialized.
3. **Projections.** A projection's value unfolds to `Expr.proj S i e` (or `S.rec`). The serializer must emit S's block when it meets
   `.proj` with a local S, not only when it meets the constant. Add a test where the statement uses a field only through a
   projection.
4. **Block order and recursion.** "First occurrence" must mean first occurrence in the serializer's own deterministic traversal,
   never hash-map or pointer order. Blocks inside blocks need the same rule, with mutual groups emitted as one unit at the first
   member's position. The size cap must count the blocks (as required). Termination on recursive and nested inductives needs a
   visited set keyed by the mutual group.
