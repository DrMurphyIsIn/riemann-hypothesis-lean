# PREREG_AMEND_A1: T2's predictor is the least NON-INERT prime (bb's correction, through the lead)

Agent A1, 2026-11-06. This amends PREREG_A1.md 17fc4be5, which stays unedited, and is filed on the lead's instruction.
conjecture1_proved = False.

**Timing disclosure.** The lead's message reached me after the run had stopped. Before this file was written, these cells ran:
- the controls K1–K3;
- six T1 cells (out/cells/*_t1, finished 15:19:36–15:19:46), four completed and two killed by the T1 STOP (MEMO.md).
No T2 cell (fixed L = 2.0, scan or probe) has run. T2 is therefore still undecided, and this amendment governs it fully on any
resume. The T1 cells do not enter T2 scoring.

## 1. Predictor

- p_ni(D) = min{p : χ_D(p) ≠ −1} is the least NON-INERT prime (ramified or split). It replaces p_s as T2's predictor.
- p_s(D) is listed alongside it and is not used for scoring.
- Reason (Corollary O′, bb R-3): R_K = R_inert on V_L exactly while every p ≤ e^{2L} is inert. A ramified prime breaks the pattern just
  as a split prime does.

## 2. Near-ceiling candidates (records)

- **T2 pair set P_ni.** These are the NONINERT_RECORDS of rk2/lsp/lsp_out.txt with |D| ≥ 10⁴:
  - 77683 (47), 1333963 (53), 2404147 (61), 20950603 (67), 36254563 (71), 51599563 (73), 96295483 (83), 114148483 (89), 269497867 (107);
  - **added: 585811843 (109)**, ℓ = 20.1885, with contrast −585811871 (prime, ≡ 7 mod 8, p_s = p_ni = 2).
  - That makes 10 pairs. Each contrast follows the PREREG_A1 §2 rule.
- **The split-only records** (45208, 85507, 121972, 261627, 424708, 656755, 35230603, 80149435, 154962808) have p_ni ∈ {2, 3, 5, 37, 41}.
  They are NOT near-ceiling candidates. They and their contrasts stay in the family as calibration and are scored only under H_A1
  as registered (§4).
- **The small-D extreme.** −163 (p_ni = 41) is in S; it is reported against H_lead descriptively (ℓ < 7.6, no matched contrast).
- −986339803 (p_s = 149, p_ni = 31, since 31 | D) is NOT a candidate, and it is outside the family.

## 3. H_lead, restated

Fields whose least NON-INERT prime is large sit near the class ceiling; fields with a small non-inert prime certify further. On the
pairs (R_i, C_i) ∈ P_ni:
- L_K(C_i) ≥ L_K(R_i);
- c_K(2.0; C_i) > c_K(2.0; R_i);
- L_K(R_i) is within 0.25 of L_ceil(ℓ).

**Falsifier.** H_lead is falsified if c_K(2.0; R_i) > c_K(2.0; C_i) in more than half of the run pairs of P_ni. L_K orderings are
scored the same way; ties count against both hypotheses.

## 4. H_A1: unchanged as registered

H_A1 is scored on all run pairs (PREREG_A1 §5), and also reported separately on P_ni. Its clause "L_K(R_i) > L_ceil(ℓ) for the
p_ni ≥ 47 records" is now read on P_ni, which adds 585811843.

## 5. Unchanged

T1, T1-O, T3, K1–K4, the fit and the cost rule are unchanged.
