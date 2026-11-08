# PREREG_AMEND — heightpos (2026-11-05, written after the first run; PREREG.md 2afce905 unchanged)

One normalisation error in the SCRIPT, not in the predictions, discovered when the checker reported "T1 FAIL" on all ten
torsion-control pairs:

- PREREG §1 defines the torsion control as the resultant of the primitive m-division polynomials, i.e. of INTEGRAL polynomials
  (lam/MEMO.md:206–211 used gp resultants of integer polynomials, with its conversion factors). scripts/resultants.gp divided each
  primitive division polynomial by its leading coefficient (lead = m/∏(inert primes dividing m), e.g. 3 for m = 3, 7 for m = 7, 3 for
  m = 9, 1 for m = 21), making them monic but NON-integral, so the observed "part prime to 10" came out as
  Res_int / (lead(f)^{deg g} · lead(g)^{deg f}) — e.g. 1/(3^24·7^4) for (3, 7), 1/3^36 for (3, 9), 7^4/3^192 for (3, 21),
  3^24/7^192 for (7, 21). Multiplying back by the leading-coefficient powers gives exactly the pre-registered values
  (1, 3^4, 7^4, 3^24 and 1 for the other six pairs); this is re-run as a separate script (scripts/torsion_control_int.gp) on the
  integral polynomials, and that run is the T1 verdict of record.
- The non-torsion polynomials Ψ_m = A_m − x_P·B_m are monic with integer coefficients by construction (asserted in the script:
  degree m², integral content, squarefree), so P1/P2 are unaffected.

No prediction is changed. Added, labelled COMPUTED and NOT pre-registered: a comparison of ln R(m, n) with ĥ_PARI(P)·(m² + n²)
(scripts/gram_growth.py), reported in MEMO §5 as an illustration of the Gram's shape, not as a test.

## 2. Sub-class hypotheses for G-H (written 2026-11-05 after the lead's and bb's notes; timeline disclosed)

Timeline (file mtimes): PREREG_LEAD.md 17:06 (placed by the lead; read by me only at 17:49, after MEMO.md); scripts/probe_curve.gp
and ellxn_convention.gp 17:1x–17:3x (exploratory inputs, labelled so in PREREG §0); PREREG.md 17:38; resultant runs 17:39–17:43;
MEMO.md with the proofs (Theorem HP, Lemma D) 17:48; this section 17:5x after bb's note. Consequences, per bb's rule
("hypotheses written in PREREG.md BEFORE the proof, else it closes nothing"):
- Sub-class H-N (pre-registered in PREREG.md §0–§2 before the proof and the run): CM curve E/O_K with h_K = 1 (here ℚ(i)), P
  non-torsion with integral coordinates, the ℤ-label division-point family S_m = [m]^{-1}(P), the quantity R(m, n) and the
  dichotomy (A) ζ_K prime side at prime-power ratios / (B) EDS primes. Theorem HP and the P1/P2/T1 run decide (B) for this
  sub-class. This closure is supported.
- Sub-classes H-K (non-torsion α ∈ 𝔾_m(ℚ̄) from ζ-data: primes, cyclotomic units; Kronecker positivity; the Weil height, linear in
  the exponent), H-D (non-torsion algebraic integers; Dobrowolski's resultant divisibility by p^d; sums over p ≤ x), H-M (Dirichlet
  polynomials from ζ's or a character's coefficients; torus Mahler measure = Jessen function; positivity = m ≥ 0 and convexity in σ),
  H-Z (the record's arithmetic surfaces with semipositive adelic metrics; Zhang's inequality), H-B (equidistribution of small points;
  the variational Dirichlet-energy form): their hypotheses are written HERE, i.e. AFTER the memo's classification (MEMO §2, §6a).
  By bb's rule the memo's reading of these rows is exploratory and closes nothing; it stands as a labelled literature reading
  (CITED-READ where marked). The early stop (a) of G-H claimed in MEMO §0/§6a is therefore RESTRICTED to H-N; for H-K/D/M/Z/B the
  lead decides whether a fresh pass against the hypotheses above is wanted (nothing in those rows is a computation; a re-run is a
  re-reading by another agent).
No computation was started after the HOLD message was read; no prediction in PREREG.md is changed.

## 3. Nits from bb's review (7841948d), recorded here since PREREG.md is never edited

- PREREG §2's "PROVED in MEMO §3" was a forward reference: the proof was written at 17:48, after the run; the predictions were fixed
  at 17:38 (bb confirms the probes did not shape P1/P2 beyond the unnecessary p = 3 weakening).
- The p = 3 exclusion in P2 was unnecessary (bb S1): all 20 p = 3 cells are equalities. Non-coprime pairs: bb's d² formula
  (Theorem HP (ii′)) PROVED and checked 9/9; no longer OPEN.
- Pre-edit copies now kept: MEMO_5541b725.md, VERDICT_V2_34014037.md, PREREG_AMEND_62466a46.md (82ad01cd and e90bd984 were lost).
