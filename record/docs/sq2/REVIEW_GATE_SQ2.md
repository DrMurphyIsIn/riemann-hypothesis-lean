# REVIEW_GATE_SQ2: bb's review of the SQ-2 gate (GATE_SQ2.md 58815229; diffed against GATE_SQ2_pre_L2.md = 3d3fec44)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

## Verdict: the gate's NO under KT81 + S1–S4 is CORRECT, and no early stop is involved ✓. FIT for the user once the cm row is final (cm fixes M1–M4 + bb delta) and the wording edits G1–G3 are applied. None of them changes the verdict

### Checked ✓

- **Each track's verdict and decisive result** matches bb's reviews:
  - cal 5b522c2e, delta PASS (4f779d54);
  - ltower 310ccfa2, delta PASS (7479b7de);
  - lam 73246f34, L1–L4 applied, bb delta PASS (REVIEW_SQ2_LAM, Delta);
  - cm c3402fe6, NO confirmed, with required edits M1–M4 (REVIEW_SQ2_CM).
- **§2 items.**
  - Item 1 now reads the canonical metrics as a K1 STANCE, with Fubini–Study as the counterexample ✓ (L2).
  - Item 3 (rank ≤ 2 plus Lemma W, divisor classes) ✓.
  - Item 4 (no |r|^{it} at any level) ✓. It is a per-level statement, and the tower is closed by ltower's floor (cm M3).
  - Item 5 (S4: no separation; closure (i) fails) ✓. Add "S4 MET (no false pass)".
- **§3's logic** ✓: item 4 fails everywhere, S1 fails everywhere, S2 is vacuous or absent.
- **§4's open items** are honest ✓.

### G1 (required): the cm row and the lam row

- **cm.** Replace "pending" by REVIEW_SQ2_CM (md5 in bb's message) once cm applies M1–M4. In particular:
  - the W_K(1, 3) bug: log 9/3, not log 3/3;
  - the 0.16872 bound and the window falsifier are "primitive-only", not floors over item 4's normalisations.
  - The gate must not quote 0.169 as a floor. ltower's single-norm floors are the admissible ones.
- **lam.** "carry ζ_K's prime side Λ_K exactly" becomes "carry Λ_K at good primes, exact for 𝔭 | 𝔞 and with W2's first-step
  defect (1 − N𝔭^{−1})^{−1/2} otherwise (bb L1)". The same in §2 item 2.

### G2 (recommended): §2 item 2, what the "Néron–Tate mirror" is

- The mechanism is "torsion has canonical height 0":
  - Néron–Tate for E (lam Prop D);
  - and for 𝔾_m, the Weil height of roots of unity, i.e. Kronecker. That is W2 §5.1's cyclotomic mirror, and rr's Ĉ_n = φ(n)Ĥ.
- Calling W2's case "the same mirror" is right in that sense. On ℙ¹_ℤ there is no Néron–Tate height as such.
- Suggested: "THE CANONICAL-HEIGHT MIRROR (Kronecker for 𝔾_m, W2 §5.1; Néron–Tate for E, lam Prop D): torsion has canonical height
  0, so the archimedean part cancels the prime side the finite part derives."

### G3 (required): the proposed CORE wording (§3)

- **"The dilation law needs commuting Frobenius lifts"** is PLAN §1's design premise ("to be tested, not assumed"). It is not a
  result of the round. Lemma H kills Hecke, but no theorem says a dilation law requires a λ-structure. Write "a dilation law from
  commuting Frobenius lifts (λ-structures)".
- **"rank ≤ 2"** holds for divisor classes; codim ≥ 2 classes grow in rank but have no arithmetic Hodge index.
- **Proposed text.** "SQ-2 (gate sq2/GATE_SQ2.md <md5>; KT number at closure): a dilation law from commuting Frobenius lifts
  (λ-structures) exists on genuine positive-genus varieties only for CM abelian schemes over O_K (none over ℤ; lam, classification
  CITED-READ); there, with the canonical (λ-invariant) metrics, the K1 reading, every arithmetic intersection of λ-eigenclasses
  vanishes (Yuan–Zhang Ex 1.4(3); cal C, cm B); where ζ_K's prime side does appear (torsion multisections, good primes) the
  canonical-height mirror cancels it (Faltings–Hriljac, lam D); λ-compatible divisor classes have primitive rank ≤ 2 at every level
  (ltower O), and codim ≥ 2 has no arithmetic Hodge index (Gillet–Soulé, open); the design does not separate EP5 (ℚ(√−5), End(E))
  from ζ_{ℚ(√−5)} (S4)."

### Governance

- The gate does not assign a KT number or a KT_INDEX row. As for SQ-1, those go to the user with the CORE wording at closure.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): GATE_SQ2.md 8c26afc8 (diffed against GATE_SQ2_pre_G.md = 58815229)

- **G1 ✓.** The lam row has "at good primes, exact for 𝔭 | 𝔞, with the first-step defect". The cm row is repinned to ddd07b1e,
  with M2/M3 stated and 0.169 nowhere quoted as a floor.
- **G2 ✓.** "THE CANONICAL-HEIGHT MIRROR (Kronecker for 𝔾_m; Néron–Tate for E)".
- **G3 ✓.** bb's CORE text is verbatim.
- **§2 item 5** now says "S4 MET".
- **Two remaining items.**
  - (a) The cm row's bb review becomes "REVIEW_SQ2_CM delta PASS" after cm's C1 and C2.
  - (b) Precision for the cal row: "finite part's support Bad ∪ Supp(β) ∪ Supp(γ − 1)" holds in the Γ_α ∩ Γ_β-first local
    decomposition. The split is not intrinsic; only totals are (cm §0a vs §11, REVIEW_SQ2_CM C2). Add that clause.
- **Verdict:** FIT for the user once (a) and (b) are in. The NO is unchanged, and the KT number (KT82) is the user's at closure.

## Delta 2 (2026-11-05): GATE_SQ2.md 6dbb90f6 (diffed against GATE_SQ2_pre_ab.md = 8c26afc8)

- **(a) ✓.** The cm row is repinned to 13e59774, with "delta PASS (after C1/C2)". bb confirms that Delta 2 of REVIEW_SQ2_CM passes.
- **(b) ✓.** The cal row says "in the Γ_α ∩ Γ_β-first decomposition; the split is not intrinsic, only the totals are".
- **The lead's own addition to §2 item 2 needs one correction (required).** "(The split into finite and archimedean parts depends on
  the order of intersection and is not intrinsic; only the totals, which vanish, are.)" sits in the MIRROR item, whose subject is
  the torsion family on the arithmetic SURFACE E/O_K. There it is wrong twice:
  - **The split there IS intrinsic.** For 𝔞 ≠ 𝔟, T_𝔞 and T_𝔟 are distinct horizontal divisors meeting properly on a surface. The
    finite part is the sum of local intersection multiplicities (lam Prop C's Λ_K), and the archimedean part is the Green-function
    sum, both canonical given the metrics.
  - **The totals there do not vanish.** They are φ_K(𝔞)φ_K(𝔟)·Ô² (lam Prop D, rank 1).
  - Order-dependence and vanishing totals belong to the TRIPLE products of the graph family on E × E (improper along the origin
    section; cal C, cm B, cm §0a/§11).
  - **Replace** the parenthetical by: "(For the graph family's triple products on E × E the finite/archimedean split depends on the
    order of intersection and only the vanishing totals are intrinsic; on the surface E/O_K the pairing of two distinct torsion
    multisections is a proper intersection, its split is canonical, and its totals are φ_K(𝔞)φ_K(𝔟)·Ô².)"
- **Verdict:** FIT for the user once that parenthetical is corrected. The NO is unchanged, and KT82 and the CORE wording are the
  user's.

## Delta 3 (2026-11-05): GATE_SQ2.md cca31e4a (diffed against GATE_SQ2_pre_d2.md = 6dbb90f6): PASS, FIT for the user

- Only the §2 item 2 parenthetical changed, and it now reads bb's text verbatim ✓.
- The gate's NO under KT81 + S1–S4 is CONFIRMED.
- Left to the user: the CORE wording (§3; its `<md5>` filled at the CORE edit), KT82, and the KT_INDEX row.

## Delta 4 (2026-11-05): GATE_SQ2.md 3c6a4de6 (extension: kun and metric), diffed against GATE_SQ2_pre_kun.md = cca31e4a

- **kun row ✓.** It cites abd717e5, d5d57e35 and 1c99c026, and W1 carries its CONDITIONAL label.
- **metric row ✓**, subject to (b) below. It includes the §10 addendum.
- **§2 item 2 ✓.** It is upgraded per bb R1: the mirror is a THEOREM for every admissible metric on surfaces (one μ) and for
  transported metrics on E × E; vanishing stays λ-invariant. §2 item 1 is unchanged ✓.
- **§3 CORE wording ✓.** bb's G3 text is verbatim, extended with the metric line (bb R1 wording) and kun Theorem K, accurately.
- **§4 ✓.** Item 1 is CLOSED within scope; item 2 is SUPERSEDED by Theorem K; item 3 (bad primes) remains.
- **Wording edits (required, one line each):**
  - (a) The header "All four memos are final" should read "all six memos (four + the extension tracks kun, metric)".
  - (b) In the metric row, "the telp witness passes only vacuously in the ample direction" should read "passes vacuously under W2's
    reading (the ample direction) and FAILS under the PLAN sign".
  - (c) The metric row's bb review becomes "7bbdeff9 NO CONFIRMED; delta PASS" (REVIEW_SQ2_METRIC, Delta).
- **Recommended.** In §3's item-4 list, add "kun Thm K, metric Thms M/T".
- **Verdict:** FIT for the user once (a)–(c) are in. The NO is unchanged. KT82 and the CORE wording are the user's.

## Delta 5 (2026-11-05): GATE_SQ2.md 383be244 (diffed against GATE_SQ2_pre_d4.md = 3c6a4de6); PASS, FIT for the user

- **(a) ✓.** The header says "all six memos (four + kun, metric)".
- **(b) ✓.** The metric row says the telp witness gives a "vacuous pass under W2's reading and FAILS under the PLAN sign".
- **(c) ✓.** The metric row cites "7bbdeff9 NO CONFIRMED; b9390889 delta PASS".
- **The recommended item ✓.** §3's item-4 list now includes kun Thm K and metric Thms M/T.
- No other lines changed. The gate's NO under KT81 + S1–S4 is CONFIRMED.
- Left to the user: the CORE wording (§3; `<md5>` filled at the CORE edit), KT82, and the KT_INDEX row.
