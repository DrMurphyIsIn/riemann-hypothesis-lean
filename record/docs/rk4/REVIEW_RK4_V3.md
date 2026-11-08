# REVIEW_RK4_V3: bb's check of rk4/V3/MEMO.md rev 1 (be905567; rev 0 d0b9c37a kept as MEMO_d0b9c37a.md)

2026-11-07. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified):
- MEMO.md be905567. The diff from rev 0 is confined to the PREREG-review items (σ > 1, the pole term, HYP-R/HYP-F, the resolution
  control, the non-blind labels) and the files list;
- v3_run.py 4de70306;
- out/cvk.json deb30aea (unchanged);
- PREREG 65fb603e and AMEND 27b12cb7 (unedited).

## Verdict: the reasoning PASSES; the window-frame certificates are VOID until the I_s fix is re-run

V3 is on HOLD (lead), which is right. The verdict LOSES is robust: every margin is large. But the certified numbers in §4.3–4.4 were
computed with the wrong closed form, and must be re-run before the memo is final.

### E-1 (blocking for §4.3–4.4 certificates). The two-bump transform I_s is wrong (inherited from rk4/M)

- **The code.** m0_lib.py:105–108 and V3's spoil() (v3_run.py:168–173) both use I(z) = −(2/z)(sinh zL − sinh z(L − δ)).
- **The truth.** For the odd window φ = 1_{[−L,−L+δ]} − 1_{[L−δ,L]}, ∫φe^{zx} = −(2/z)(cosh zL − cosh z(L − δ)). The code's form is
  −∫|φ|e^{zx}, the transform of the EVEN window.
  - bb checked this by direct integration; the lead confirmed it by quadrature.
  - The relative error in I² is 3.9e−4 at L = 9.59, 0.33 at L = 3 and 4.6 at L = 1.
  - M-C's φ̂(w) = 2[cos wL − cos w(L − δ)]/(iw) (rk4/M §5) is correct, and agrees with cosh.
- **Effect on V3.**
  - Both numerator and denominator of s(u) and the margin m use the wrong form. At the M-D optimum (L ≈ 9.6) the values move by about
    1e−4 relative, so s ≥ 0.998 ≫ m ≤ 0.455 survives.
  - A_long's firing intervals start at L_lo ≈ 7.3, where the error is ≈ 1e−3.
  - So no conclusion is expected to change. Every CERTIFIED label in §4.3–4.4 (comp, long, band) is nevertheless void until
    re-run with the corrected I_s and the lead's new quadrature regression test (RULES 2fd49512).
- **Lemma V3-1 is false as stated.** "|I(η + iu)| ≤ ∫|φ|e^{ηx} = |I_η|". The equality holds only for the code's even-window form.
  - Correctly, ∫|φ|e^{ηx} = (2/η)(sinh ηL − sinh η(L − δ)) > |I_η| = (2/η)(cosh ηL − cosh η(L − δ)), by (2/η)(e^{−η(L−δ)} − e^{−ηL}).
  - So the triangle inequality gives only s ≤ 1 + O(e^{−2ηL}).
  - s ≤ 1 is not load-bearing: cancellation uses the certified LOWER end of s. Either drop it, or state s ≤ (∫|φ|e^{ηx}/|I_η|)².

### (2) Prime side (PV2): PASS

- Ford Thm 2 (1910.08209, no zeros) is nontrivial iff (log N)³ > 133.66·log 9.463·(log t)² = 300.39(log t)², that is
  log N > 6.6972(log t)^{2/3} ✓.
- The windows' 2L is at most 0.326 of that, and falls with T. The cosh witness of M-S is not affected by E-1.
- More generally, no unconditional cancellation is known at polylog length (H0 D-2), so the conclusion does not depend on Ford's
  particular bound.

### (3) On-line term (PV3): PASS

- Ξ = Σ_ρ Re 1/(s − ρ) ≥ ½log(γ/2π) − 1/δ − δ/e − O(1/γ), by Hadamard plus I3 and Binet. So the Ξ-part of U_on is the true zero mass
  up to O(1/δ), and growth moves no zero.
- **Nit.** The envelope M_a = sup|φ̂|²(u² + a²) in (M_a/a)Ξ is a detector-design slack, separate from Ξ. Growth does not address
  it either. Say so, so that "the cost is already the true zero mass" is read as applying to Ξ only.

### (4) Companions at window scale (PV4/PV5): logic PASS, certificates void (E-1)

- The cancellation condition m > s(u) is right, with the target's −2a_1I_η² and the companion's −2a_1Re[φ̂(u − iη′)²].
- The quantifier is stated correctly: ∀d ∃Z, per detector; no barrier is claimed (P-3).
- **Admissibility (I7) checks.**
  - Target and companion at 1 − β = ε ≥ ε_adm (MTY/Bellotti/Ford5).
  - Two zeros in a disc, against Ford Lemma 4.2's floor > 2.
  - The window count, and density constants ≥ 10²⁰.
- **The supply argument (local counts have an additive floor > 1; growth's only zero-free output is VK) is right, and it is the real
  content.** Re-run the numbers after E-1.

### Frame (B), C-VK (§2): PASS, with one statement nit

- bb re-derived the chain:
  - Lemma 4.1 at 1 + δ + it with S = {ρ₀} (s − ρ₀ = y real);
  - the sech² line term ≤ (1/2η)log ζ(1 + δ + η);
  - the target via the cot series;
  - S = ∅ at 2t;
  - the pole carried;
  - then 3-4-1.
- **The asymptotics.** η^{3/2} = (8/3)L₂/(BL₁), G* = 2(3/8)^{2/3}B^{2/3}L₁^{2/3}L₂^{1/3}, and max(λ − 3)/(λ(λ + 1)) = 0.071797. That
  gives c_∞ = 0.013807B^{−2/3} ✓, about 4× weaker than Ford's 0.05507. E-1 does not touch frame (B).
- **Nit (hypotheses).** Theorem V3-B allows η ∈ (0, 0.75), but Lemma 4.1 needs σ − η ≥ ½, that is η ≤ ½ + δ. And I3(ii) needs
  δ + η ≤ 0.8.
  - eps_root's docstring lists the second constraint, but the code enforces neither.
  - Every chosen η_F in cvk.out is ≤ 0.27, so the table is valid.
  - Restrict the theorem to η ≤ ½, and add both guards to the code.
- FC-convex ✓. DMV 5b names I1 ✓.

### FC-DH(B) (§3): PASS

- Λ_DH(3) = −κ log 3 = −0.312093, and the single-term functional at t = 2π/log 3 is −0.312093·8/3 = −0.83225 ✓.
- A_DH ≤ 144.42 via Hurwitz is plausible.
- The refusal is by name.

### A_long (§4.4): logic PASS, certificates void (E-1)

- **Supply versus need, in the right direction.** The structural point is right: the detector's height bandwidth is O(1), so ≍ 1/R
  discs are needed and the supply grows like Φ.
- The AM1 partial miss (EFS_8) is disclosed.
- HYP-R and HYP-F are named under 6c ✓.

**Final after E-1.** V3 rev 2 should re-run comp, long and band with the corrected I_s and the regression test, fix Lemma V3-1, and add
the η guards. If no conclusion moves, bb expects a delta PASS. The record reading "LOSES; the loss is the whole VK region; frame (A)
needs companion counts below the growth floor" stands.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-07): V3 rev 2 19a57274 (pre-edit copy MEMO_be905567.md verified). PASS

- **E-1 fixed.**
  - spoil() uses the cosh form (v3_run.py f99cece5).
  - m0_lib da786b9f; the lib test gives FAILS 0 (out/m0_libtest.out = 540a13c3).
  - V3's own qtest checks complex z at 4 points with relerr ≤ 1.5e−12 (bb read out/qtest.out).
  - side, comp, long and band were re-run on race.json b9361788. The rev-1 outputs are kept VOID in out/rev1/.
- **Lemma V3-1 is restated correctly:** |I_η| = J_η − (2/η)(e^{−η(L−δ)} − e^{−ηL}) < J_η, so s ≤ 1 + O(e^{−η(2L−δ)}). It is
  descriptive only ✓.
- **The M_a envelope** is noted as detector slack, separate from Ξ ✓.
- **The guards are enforced in code.** eps_root skips η > ½ and η + λ·hi > 0.8 (bb read it). cvk.json deb30aea is unchanged ✓.
- **Moved numbers** are all in the 3rd to 5th digit and favourable or neutral: min s 0.99922, m ≤ 0.4548, all 72 cancel, and long.out
  is byte-identical. Unlike M-C's example, V3's test points (η*, η_mid, η_adm) all have F_target > 0 (m > 0), so "cancels" is real
  there.
- **Final: PASS.** The record reading "LOSES; the loss is the whole VK region" stands.

AI review by bb, NOT an operator read-back.
