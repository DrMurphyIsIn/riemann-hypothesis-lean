# GATE_ORTH2 (lead, 2026-11-05): round ORTH-2 against KT-ORTH2 (orth2/PLAN.md §3, IN FORCE, 8922611a)

DRAFT rev. 2 (bb REVIEW_GATE_ORTH2 ccfe5fac G-1..G-5 + nits applied; pre-edit GATE_ORTH2_a9ad14ed.md); after bb's delta check (PASS, REVIEW_GATE_ORTH2 531bdc2b; two recommended wordings applied, pre-edit GATE_ORTH2_eb994510.md), USER DECISION 2026-11-05: HOLD OPEN (no CORE edit, no KT number; the OPEN items in §1 stay available). Nothing here is progress on
RH. conjecture1_proved = False. Gate default: NO.

**The kill test, by reference.** KT-ORTH2 = KT-ORTH1 v2 (orth1/PLAN.md 3952943d §3) plus:
- 4′, which discharges (Derived sign lost) by proof;
- 6′(a)/(b), the failable-by-success rule and a failing control;
- 6″, which checks PREREG by mtime and a pre-run md5 logged by the lead;
- the full closure-rule zoo, including BDR / Beurling systems.

bb PASS: REVIEW_ORTH2_KT 9e8a1daf. The user approved it on 2026-11-05. The PREREG timing log is orth2/PREREG_LOG.md.

## 1. Verdict per track

| Track | Final files (md5) | bb review | 6″ | Verdict | Closed | OPEN (no candidate) |
|---|---|---|---|---|---|---|
| pole (full) | MEMO d4aef521 (pre MEMO_97e3f204); PREREG 2e5fead0; CORE_DELTA_PROPOSAL bf83f015 (pre e931bb8e) | REVIEW_ORTH2_POLE 66e66604 (NO CONFIRMED; rev-2 delta PASS) | MET (md5 logged 19:16:50; first run 19:30:46) | NO | (a) P1 (pole dropped: P1's kernel K^{P1}_θ ≥ 0 for every θ, Prop 1 + λ ≥ 0; positive for every Λ ≥ 0 system incl. BDR, Prop B; Landau point s = 1; fails (b)); P2 (pole as correction; Thm C + Prop B; fails (b); log level reduces to R); P3(H) (every registered pole removal H0–H2, (s−1)ζ, η, (1 − p^{1−s})ζ, has sign-changing coefficients, Thm C, first negatives CERTIFIED; fails (a)). Post-PREREG theorems, closing nothing by 6″: Thm W (g_θ changes sign somewhere on (0, ∞) for every θ; "before log 2" CERTIFIED at θ = 2 only), Thm S (in class P the factor carrying the pole is signed; one cancelling it is signed for P3(H)), Lemma S. | P4 (pole moved to β): (b) PROVED (positivity ⇒ ζ ≠ 0 on Re s > β), but its hypothesis is an RH-strength posited positivity (NIP-1 bin (B), Suzuki (ω,ν)-type, an (iii) zero-detector; item 2 fails); false at small θ (Lemma S); on DH window-positive on (0, 9) and forced negative somewhere by (b), so it fails (c)/(i) only through the zero. Open: is K^{(1/2)}_θ ≥ 0 for all x, for some θ ≥ 1? EP5 beyond n = 2000; G calibration not run |
| tensor (gate) | MEMO f63c874a (pre 8125887c, 410c96f9); PREREG 736283b0; AMEND cbbe0c4c; AMEND2 66edfa06 | REVIEW_ORTH2_TENSOR 6c70be0a (NO CONFIRMED; deltas PASS) | NOT MET (mtime only; bb accepts) | NO | (a) T₀: (L1) by Thm A; Thm B (zero-free width ≤ κ/(C_H log t), κ < 1, uniform in k AND γ; k-cap κ ≤ (1 − 1/√2)² twist-free, κ < 1 twisted, for any per-zero growth input) and Thm B′ (T₀ positivity holds for DMV Beurling, RH-false). Weil I steps without analogue: (N1) Landau's local-vs-global pole bound (tautological over Spec ℤ), (N2) rationality with known poles. The registered (L2) was unpassable by a success (6′(a) defect, disclosed in AMEND2); the closure rests on registered P2. | T \ T₀ (shifts at a zero's ordinate, O5; non-T₀ families for the k → ∞ test); real zeros of Dirichlet L (O3); an object outside T whose local factors carry ζ's zeros (O4); keeping the other zeros (circular) |
| qab (gate) | MEMO 30e3f1e5 (pre bb843f03, 5bd9cc2a); PREREG e8881b36; AMEND 0f7b9b35; qab_fourier_fix 2aeedccd → a7e02ccc | REVIEW_ORTH2_QAB d27b4f8d (NO CONFIRMED; delta PASS) | NOT MET (mtime only; bb accepts; the AMEND changed no prediction) | NO | (a) Q0: on the G_m-torsion family every case-(iii) Gram is an integral of log|cyclotomic unit| against a posited μ_∞ (complex L(1, χ) values; formula corrected and re-certified POST-REGISTRATION, after bb Q-2) plus a re-weighted prime side; Galois-closed classes reduce to orth1 Thm S. Thm Z: Q ≡ 0 on infinitely many pairs while R ≠ 0; Q ≥ 0 is never proved, so "R ≥ c·Q" is never met. Chen–Moriwaki + Sédillot Thm A(2) (read at source): the canonical extension is the Galois-invariant one, so non-Haar μ_∞ is KT1. Floors ≥ 0.81224 (CERTIFIED). | non-torsion points on ℚ̄; non-G_m B (Siegel / elliptic units, where S4 enters); point-dependent weights; the diagonal; ORTH-1 O2 |

Nit recorded (no re-check): qab MEMO §3(c) says "four" imprimitive complex instances, the output has three (§9 correct).

## 2. What the round established (proposed record entries; bb, then the user for CORE)

1. **The pole is where the sign goes (class P).** For every θ > 0, Suzuki's g_θ changes sign somewhere on (0, ∞), through
   exp(−2θ/(s−1)) (Thm W), and K_θ itself is signed for every θ > 0 (Thm C with D = s − 1, registered), while the Γ-part Γ_θ is a positive measure (Prop 1); "negative before log 2" is CERTIFIED at θ = 2
   only (B1; C2 certifies θ = 3/2 at 28/25 and θ = 3 at 59/50). In class P, the factor that carries the pole is signed (Thm W /
   Lemma R); a factor that cancels it is signed when the removal is in P3(H) (Thm C). (Thm W and Thm S are post-PREREG: results,
   not closures.)
2. **A Landau line (pole: the Corollary's hypotheses; tensor: T₀ only).** For a symbol exp(−cF′/F)·B with c > 0, B analytic and
   zero-free on Re s > σ_B and σ_c > σ_B, Landau's first real singularity is a real pole of F; for ζ it is s = 1, so such positivity
   carries no zero content. For tensor-power families in T₀ the same holds (Thm A), and the k → ∞ limit gains nothing in k: the
   k-cap κ ≤ (1 − 1/√2)² (twist-free) holds for any per-zero growth input, the t-shape is the input's (de la Vallée Poussin with
   Hadamard, VK with Vinogradov–Korobov), and by Thm B′ a gain beyond width ≍ 1/log t needs an input Beurling systems lack. Inside
   class T, Weil I's local-vs-global pole comparison (N1) cannot be formulated; an object outside T whose local factors carry ζ's
   zeros (O4) is OPEN, none on record. T \ T₀ (O5) and real zeros of Dirichlet L (O3) are OPEN.
3. **Moving the pole gives a zero-detector, not a sign source.** Relocating the pole to β gives "positivity ⇒ no zeros right of
   β"; at β = 1/2 it implies RH. That positivity is posited, not derived; false at small θ (Lemma S); window-positive on DH, which
   (b) forces negative somewhere, so it fails only through the zero.
4. **On the 𝔾_m-torsion family (class Q0, H1–H3), ℚ^ab defect forms are special values or posited:** log|cyclotomic unit|
   integrals (complex L(1, χ) values) against a chosen measure, vanishing exactly on infinitely many pairs while R ≠ 0, so
   "R ≥ c·Q with Q ≥ 0 PROVED" is never met. Non-torsion points (O-Q1), non-𝔾_m B (O-Q2) and O-Q3 are OPEN.
5. **Governance.**
   - Two of three tracks missed the pre-run md5 log, because the lead amendment reached them after they had finished; bb accepted
     the mtime evidence for both.
   - Post-registration corrections: tensor's (L2′), disclosed in AMEND2, does not close anything; qab's complex L(1, χ) check was
     re-certified after bb Q-2.
   - Tensor's registered k → ∞ test was unpassable by a success, a 6′(a) defect caught by bb.
   - Lesson: send lead amendments BEFORE launching agents, and have bb pre-check each PREREG test for passability.

## 3. Proposed gate verdict

NO under KT-ORTH2. No construction passes items 2, 3 and 4 together (pole P1 passes item 2, since its positivity is a theorem, and is
blind: Prop B, item 3). Every closure is scoped to its pre-registered class; the OPEN items in §1 have no candidate on record. P4 is
not a candidate: its positivity is posited, not derived, so item 2 fails. A proof of it for some θ ≥ 1 would prove RH (Prop P4),
and whether RH implies it is unknown. No derivation route is on record: none is factor-wise (Thm S), and it is false for small θ
(Lemma S).

## 4. For the user's decision (not in force)

- Close ORTH-2 NO, or hold it open, as was done for ORTH-1.
- If closed, the KT number (KT_INDEX v.16 :27–30: numbering is by round order; gate-closure order does not renumber):
  - KT84 now, with KT83 held for ORTH-1, which is held open (the rule);
  - or KT83 now, as an exception to the rule.
- CORE note candidates, scoped by bb:
  - (a) append to (Derived sign lost) (ii): §2 entry 1 as worded above (class P; the cancelling branch for P3(H) only; "before
    log 2" at θ = 2 only; bb CONFIRMED REVIEW_ORTH2_POLE 66e66604); pole's CORE_DELTA_PROPOSAL bf83f015 item 1 is superseded by
    this wording;
  - (b) the Landau line, as §2 entry 2 (pole's Corollary hypotheses; tensor T₀ only).
- Round stop rule: no automatic next sweep.
