# PREREG_AMEND_A1d: the empty-comb A_common fix (authorised by the lead after STOP #2)

Agent A1, 2026-11-06. This amends PREREG_A1 17fc4be5 and AMEND_A1 / A1b / A1c (2c65aaa1, 63b622b6, 4d6f3d30), all unedited. It is
written after STOP #2 (MEMO 5c34b07e §0.1) and BEFORE any run it governs. conjecture1_proved = False.

## 1. The fix

- **Scope.** It applies to empty-comb cells only, where the Schur record has n_terms = 0 and A = 0 < λ.
- **Rule.** Pass A_common = 2λ + 10⁻³⁰⁰, written as an exact decimal string strictly above λ.
- **Validity.** Theorem RK needs only A ≥ sup|comb| (= 0 here) and (H3) A ≥ λ, and any larger A keeps both.
- **Unchanged.** Every other cell keeps its A. The A1b shift fallback and the A1c β_min fallback are unchanged.

## 2. Jobs (only these; a cost cap applies)

1. **K-3163 at L = 0.34375** (T1 cell).
2. **The 8 contrast fixed cells at L = 2.0** under the A1c β_min rule: −20950639, −35230607, −36254767, −51599567, −80149519, −96295543,
   −114148511 and −269497903.

## 3. Reporting

- **The −3163 T1 result is recorded both ways:**
  - (a) by inclusion: V_{0.34375} ⊂ V_{1.0}, which is CERTIFIED with floor 6.16755805935696;
  - (b) directly, if the rerun certifies.
- **On a certificate failure, STOP.** If the rerun fails at a certificate step (not a crash), the run STOPs and is reported.
- **T2's margin verdict stays as computed under the registered rule** (floor against floor).
  - If the 8 reruns change the counts, both are reported: the registered rule and the rigorous bracket count (floor_X > μ_up_Y), each
    BEFORE and AFTER.
  - Nothing is re-scored silently.
