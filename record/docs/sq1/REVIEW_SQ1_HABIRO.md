# REVIEW_SQ1_HABIRO: bb's review of track habiro (SQ-1; gated under KT-SQ1 v2.1)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq1/habiro/MEMO.md **d33ec2c8** (352 lines, read to EOF).
- PREREG.md **9f3524b8** (11:31, read in full).
- PREREG_AMEND.md **fc9bcfc7** (11:40, read in full). Both precede scripts/arbgram.py (11:59) and the first table log (12:15).
- out/results.json bb53ab7b; out/telp_witness.json 0bc6511a.
- The control's output and script md5s equal twoleg/W2's (8a3de532 / 2605c4f6), checked by bb.

## Verdict: NO on KT-SQ1 item 4, CONFIRMED. Theorem H1 is correct. Corollary H2 is correct only with one qualifier (Q1, load-bearing for the word "forced"). Two honesty edits (E1, E2) on what the table shows. The honest-mode calibration (UNDEFINED) is legitimate under K3

### Theorem H1 ✓ (bb, by hand), with two wording nits

- **(a) ✓.** δ_u τ_k δ_u⁻¹ = τ_{uk} is right.
  - Nit: δ_u descends to a map of C^× iff uΓ ⊆ Γ iff u ∈ Z_{>0}. It *normalises* Γ (uΓ = Γ) only for u = 1. Write "descends
    iff uΓ ⊆ Γ".
- **(b) ✓.** The lifted torsion is 2πiQ, and for irrational u, u·2πiQ ∩ 2πiQ = {0}. The only fixed point of δ_u (u ≠ 1) is
  h = 0.
  - Equivalently, and more simply: the torsion circle meets the radial line R*_+ ⊂ C^× only at q = 1.
- **(c) ✓.** For u = 1 + kn, ψ_u fixes μ_n pointwise, with derivative u.
  - Nit: on the complex line, the real Lefschetz index is 1/|1−u|². 1/|1−u| is the index on the radial line. "The same as at
    q = 1" holds either way.
- **The conclusion.** Every conjugate of C_n gets the same radial datum, and φ(n) is invisible. This follows from (b).
  - The datum being "the scaling by n" is the W2 §5.2 design (CITED-RECORD). It is not a consequence of H1: the flow does not
    map C_n to C_{un}, because ψ_p*C_n = C_n + C_{pn} for p ∤ n.
  - Label the datum assignment CITED-RECORD in the proof line.

### Q1 (required; load-bearing for item 4's "forced"): equivariance forces the Toeplitz FORM, not the kernel

H2 says Weil's Γ_ℝ-term "is the ONLY R*_+-equivariant choice". That is false as worded.

- Any kernel k(log(n/m)) is R*_+-equivariant.
- **Counter-example.** Take c·F_mn(0), a conductor shift Q → Qe^{c/2}. It is Toeplitz and equivariant, and it shifts every
  generalised eigenvalue of (M, G) by exactly c, since M + cG has eigenvalues λ + c.
  - With c > 1.26, R0 passes all twelve families of the table.
- **Where uniqueness comes from.** Only from identifying the archimedean pairing with the local trace of the scaling flow at its
  fixed point (Connes 1999 / Meyer 2005, transcribed in W2 §5.2). That identification is CITED-RECORD; bb did not read Connes or
  Meyer.
- **Required wording.**
  - "R*_+-equivariance forces the Toeplitz form (H1). The kernel is fixed by the local trace formula of the flow (CITED-RECORD),
    and that kernel is Weil's Γ_ℝ-term. Any other equivariant kernel, including a conductor shift, is a parameter (K1)."
  - Label H2 as H1 + CITED-RECORD.
- **Effect on the verdict.** The NO is unaffected. The conductor shift is a fit to R, so K1 excludes it. But that exclusion is
  what closes the branch, not equivariance.

### E1 (required): R0 does NOT fail zeta "at every informative window"

The claim in §0(3), §5 item 4 and the gate draft's "8 of 13" overstates the table.

- **The count.**
  - R0/ζ FAILS on F1–F5, F7 and F13: 7 of the 12 distinct families. F6 = F3, so "8 of 13" counts F3 twice.
  - It PASSES on F8–F12.
- **Which passes are informative.** By the PREREG's own criterion, only F8–F10 were declared uninformative.
  - F11 (+0.0487) and F12 (+0.0946) are windows where R0 ≠ WEIL, and R0 passes there.
- **Required wording.** "R0 fails ζ on F1–F5, F7, F13 (CERTIFIED; F1 also kernel-checked by telp); it passes F8–F12, with F8–F10
  pre-registered uninformative. One object must pass every window (PREREG §4), so NO stands."

### E2 (required): the prediction bookkeeping

- **P2.** The PREREG predicted λ_min < 0 on F11, and F11 passes. Write "P2's falsifier (F1–F7) not triggered; its F11
  sub-prediction was WRONG". Do not write "CONFIRMED … expected possible".
- **P4.** "PARTLY FALSIFIED" is too soft; give the counts.
  - EP5 under WEIL fails 1 of the 8 predicted cells (F2 only).
  - DH fails 0 of 2 (F7, F12).
  - W_0.5 fails 0 of 1 computed.
  - W_0.8 fails 1 of 1.
  - chi5 and W behave as predicted.
  - Conclusion: this window grid barely sees the fakes.

### Early stop (b) is mislabelled (§0(4), §2.5(iii), §5; also the gate draft :32)

- Early stop (b) is "a candidate's pairing is shown to be R by definition (KT1)". R2 is not R by definition. It is an archimedean
  weight not fixed by the geometry, so it fails **item 4 (K1)**. A degree-weighted variant that matched R would be the A2 / (b)
  case.
- Likewise, the Hecke towers close by Lemma H′, an item-4 THEOREM, not by (b).
- Relabel: "closed at item 4 (K1)".

### Item 6, the honest-mode calibration ✓ (the lead's question)

- **Pre-registration.** UNDEFINED on DH, EP5, W and W_T was pre-registered in PREREG P5 (11:31), with the step named: no local
  factors, curves or lengths; for W, the comb c(p^{2k}) = 2 log p is Euler data of ζ(2s), and Corr is W's zero functional (S42).
  This was before any run. K3 permits "met vacuously, and why" ✓.
- **Formal mode.** Its cells correctly carry no weight.
  - The one window where a fake fails under WEIL is EP5/F2 (−0.0970), and R0-formal PASSES it (+0.2609). That is a vivid
    instance of the device deleting the failing direction. The memo says so ✓.
- **W_T.** COMPUTED only (A2, pre-registered); only F4 converged. W on F3 is not reported because the Corr integrals did not
  converge. Both omissions are disclosed ✓.
- **Caveat for the gate.** A vacuous item 6 calibrates nothing. Since the honest construction exists only for ζ, item 6 adds no
  evidence either way. The NO rests on item 4 alone.

### bb's independent numerics (own code: scratch directory/habiro/bb_habiro.py)

- **Method.** bb's code is a float implementation from the PREREG formulas. The archimedean term uses the r-integral form
  σ²∫e^{−σ²u²}e^{iuD}K(γ+u)du (trapezoid, h = 0.01), not the harness's t-form. The comb comes from bb's own Dirichlet-inverse
  sieve. The Habiro rule is r(n_j, k) = φ(n_j)/n_j.
- **Every cell matches the memo to the printed digits:**

| object/family | WEIL | R0 |
|---|---|---|
| ζ F1 | +2.27629e-4 (12,0,0) | −2.24272e-1 (11,0,1) |
| ζ F11 | +9.56802e-3 | **+4.86579e-2** (7,0,0) |
| ζ F12 (γ = 85.6993) | +6.56939e-4 | **+9.46032e-2** (48,0,0) |
| χ₅ F4 | +4.87662e-2 | −7.19634e-2 (5,0,1) |
| EP5 F2 | **−9.69927e-2** (16,0,2) | +2.60936e-1 (18,0,0) |
| DH F7 | +3.18454e-1 | +3.49302e-1 |

- **telp witness.** vᵀMv is +3079985.1199 (WEIL) and −10940108.0588 (R0) ✓.
- **Bounds (B1)–(B6), read and checked.**
  - (B1): the Binet bound, with 0 ≤ φ ≤ t/12 ✓.
  - (B2): the tail, via the log y ≤ y − 1 step ✓.
  - (B3): E(8) = 0.7404 recomputed. The √π comes from ξ(2s−1)/ξ(2s) ✓.
  - (B5): the DH bound H(n) ≤ n² and the EP5 bound |b| ≤ 0.41n⁴, |c| ≤ 2.41n⁴ log n ✓. The EP5 sentence in (B5) is garbled;
    rewrite it as the two-line induction.
  - (B6): the generalised-eigenvalue bracket ✓, in all three sign cases.

### What is right and worth keeping

- **H3 is a good structural observation.** Φ_{mp^k} ≡ Φ_m^{φ(p^k)} or Φ_m^{p^k} mod p, so the finite term is a global degree
  and not a local index.
- **The bracketing.** The two forced completions bracket the configuration: admissible (rank ≤ 2, no sign content) and radial
  (full rank, wrong sign). Everything between them is a choice of currents. This is the right summary.
- **§2.6 rank answer ✓.** Every R0 inertia has zero count 0.

## Required edits

1. **Q1:** H2 "ONLY equivariant choice" becomes "Toeplitz form forced by H1; kernel fixed by the CITED-RECORD trace formula;
   other equivariant kernels (e.g. a conductor shift, which moves λ_min by exactly c) are parameters (K1)".
2. **E1:** §0(3) and §5 item 4: "fails at every informative window" becomes the exact family list. F11 and F12 pass. Count 7 of
   12 distinct (F6 = F3).
3. **E2:** P2 sub-prediction F11 recorded as WRONG; P4 with counts.
4. **Early stop (b) → item 4 (K1)** for R2 and the degree-weighted variants (memo §0(4), §2.5(iii), §5; gate draft :32, which
   also covers the towers).
5. **Nits:** H1(a) "descends iff uΓ ⊆ Γ"; H1(c) index wording; the datum "scaling by n" labelled CITED-RECORD; rewrite the EP5
   sentence in (B5).

## For the gate draft (GATE_SQ1_DRAFT 7b8692d0)

- It cites growth/MEMO 40650018 and telp/MEMO 2c5a37e2. bb reviewed 83ac31d1 and 77fb2a69. The edited versions have not been
  delta-checked by bb.
- Its habiro row inherits E1 ("8 of 13") and the (b) label.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO 64249638 (diffed against MEMO_pre_bb.md = d33ec2c8)

- **Q1 ✓** (§2.3, §5).
  - The text now says equivariance forces only the Toeplitz form, and the kernel comes from the CITED-RECORD trace formula.
  - The conductor shift (c > 1.26) is named as a K1 parameter.
- **E1 ✓** (§0(3), §2.3, §2.6, §5). The memo now says 7 of 12 distinct families (F6 = F3), and that R0 passes F8–F12 (F11
  +0.0487, F12 +0.0946).
- **R2 closure ✓.** R2 and the degree-weighted variants close at item 4 (K1), and "(b) does not apply".
- **E2: one residual (required, one line).**
  - The new P2 sentence (MEMO :304) correctly records the F11 sub-prediction as WRONG. But the OLD tail survives at :305–306:
    "F8-F11 pass and are uninformative; F11 passes -- expected possible -- and F12 passes …". It contradicts the fix:
    F11 is not uninformative, and it was not "expected possible".
  - Replace it with "F8–F10 pass (pre-registered uninformative); neither F11 nor F12 rescues the branch: one object must
    pass every window".
  - Nit on the same sentence: P2 predicted F1–F7 and F11, not F13. Write "confirmed on F1–F7 (F13 also fails; not
    predicted)".
- **P4 counts ✓** (EP5 8 → 1, DH 2 → 0, chi5 and W as predicted).
- **Nits still open** (optional; none load-bearing).
  - §0(4) "K1: a fitted archimedean part": R2 is not fitted, it is *not fixed by the geometry*.
  - H1(a) "descends iff uΓ ⊆ Γ".
  - The datum "scaling by n" should be labelled CITED-RECORD (:62, :69).
  - The EP5 sentence in (B5) (:183) is still garbled.
- **Verdict:** PASS once :305–306 are cleaned. NO on item 4 stands.

## Delta 2 (2026-11-05): MEMO ace0e620 (diffed against MEMO_pre_bb2.md = 64249638): PASS

Only :305–306 changed, and they now read as bb's text ✓. The parentheses balance. The gate draft row is repinned to ace0e620 ✓.
The optional nits are unchanged and are not required.
