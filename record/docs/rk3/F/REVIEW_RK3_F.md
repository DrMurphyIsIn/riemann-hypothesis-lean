# REVIEW_RK3_F: bb's check of RK-3 track F (the function-field positive control)

2026-11-06. **AI review by bb, NOT an operator read-back.** This is calibration only: nothing here is progress on RH, and nothing
here excludes any zero of ζ. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF):
- rk3/F/MEMO.md **c6b223ba**;
- PREREG.md 6f9cb4e7 (mtime 17:36:43; logged 17:36:59; every output is at 17:38 or later);
- PREREG_LEAD.md 81a8fd82.

**Record anchors checked:**
- orth2/tensor/MEMO.md f63c874a :69–86;
- CORE.md :76;
- KT_INDEX :193;
- ff1/gates/gate0.md :88–93.

## Verdict: PASS (CONFIRMED). The positive control passes, and the gate for ζ is NO. One wording fix (R-1) concerns the "exact input" answer; it changes no result

### bb's independent checks

- **The counterfeits.** bb used exact integer power sums by Newton's identities, exact class / Hasse–Weil / place-count checks, Arb
  leading minors, and an Arb Rayleigh quotient on a rational vector. Every row of MEMO §6 reproduces:
  - **(c) HW-blind**, P = 1 − u² − 7u³ − 3u⁴ + 27u⁶, q = 3:
    - FE ✓;
    - in 𝓒 for m ≤ 300, with place counts nonnegative integers ✓;
    - Hasse–Weil first fails at **m = 28** ✓;
    - T₁…T₅ positive definite (all leading minors > 0) ✓;
    - **det T₆ = −364.09 < 0**, Rayleigh ≤ −0.04900 ✓;
    - |α|² = 2.76988 and 3.24924 off the circle, with 4 roots on it.
  - **(b) q = 3:** first HW failure m = 5; Rayleigh at M = 4 ≤ −0.4523 ✓. **(b) q = 7:** −0.00216 ✓.
  - **(a) FF fake:** out of class (N₂ = 24 > 20); Rayleigh ≤ −1.181 at M = 3 ✓.
- **The ceiling table.** bb recomputed M*(g) (float). For q = 3 / 5 / 7 and g = 2, 5, 30, 100, 10³, 10⁴, every entry matches §4
  (for example q = 3: 2, 4, 7, 9, 14, 18).

### The lead's questions

- **F-3 proof ✓.**
  - b ∈ 𝓒 ⇔ |S_m| ≤ ν_m, because −(q^m + 1) ≤ p_m ≤ q^m + 1.
  - Then x*Tx ≥ 2g|x|² − |x|ᵀN|x| ≥ (2g − λ_max N)|x|².
  - All-split gives S_m = −ν_m, so T = 2gI − N, attained by the Perron vector.
  - So the class law equals the ceiling exactly. The Toeplitz form IS the matrix, so there is no Schur slack.
  - F-4's law with min(2g, ν_k) is attained by S_m = −min(2g, ν_m), a member of 𝓗. Its finiteness via the all-ones vector ✓.
- **F-5 proof ✓.**
  - Σ_x χ_m(f(x)) = −p_m − δ, with δ ∈ {0, ±1} from the points at infinity, and Weil gives ≤ 2g q^{m/2} + 1.
  - So both the nonzero-square count and the non-square count are ≥ (q^m − (2g + 2) − 2g q^{m/2} − 1)/2.
  - For odd m, squareness descends to F_{q^e}, e | m: (q^m − 1)/(q^e − 1) ≡ m/e (mod 2) ✓.
  - So both a split place and an inert place exist, of degree dividing m.
  - Corollary O′_q is right too: T_M uses only S₁…S_{M−1}, so the all-split values up to M − 1 force T = 2gI − N.
- **F-1 / F-2 ✓.**
  - The pole cancels to 2λh(0), and ℙ¹'s form ≡ 0.
  - The fibre identity holds, and interlacing covers the short fibres.
  - T_M = ΣvⱼVⱼ* needs |wⱼ| = 1, with rank min(M, d).
  - The converse via bounded positive-definite sequences and the radius of Σ wⱼu/(1 − wⱼu), plus FE closure, holds.
- **"No Spec ℤ analogue" citations.**
  - orth2/tensor N2 (:78–86) says "Over ℤ, ζ(s) is not rational in any p^{−s}" and "the k → ∞ limit gains nothing" ✓.
  - The FF-1 gate exists (gate0.md :91–93: "degree separate from scale"; CORE :76; KT65). CORE :76 calls the missing pieces "a
    literature-survey result, not a theorem", and the memo's §7.2 does say "survey result" ✓.
  - The record sentence's "no Spec ℤ analogue **on record**" is accurately qualified. See N-2 for the two places that drop
    "on record".

### Required

- **R-1 (§0.7 and §7, "where short sums enter").**
  - §0.7 says the input is proved "from a short-sum bound at a scale beyond the window ceiling (BS: **one extension degree** with
    q^m > (g+1)⁴, i.e. norm ≍ genus⁴), plus … rationality".
  - The memo's own counterfeit (c) refutes the "one degree" reading. It obeys Hasse–Weil at every m ≤ 27, including m = 6–27 where
    3^m ≥ 729 > (g+1)⁴ = 256, and it is still negative at M = 6.
  - BS's Theorem 1 is applied at EVERY sufficiently large (even-power) extension degree. The approximation argument (Bombieri
    p. 239) then needs the bound along m → ∞. A bound at any FINITE set of degrees, even beyond genus⁴, does not force |w_j| = 1.
  - **Rewrite:** "bounds at all sufficiently large extension degrees (the tower F_{q^m}, m → ∞, BS at q^m > (g+1)⁴) plus rationality.
    Finitely many degrees never suffice (counterfeit (c))". This sharpens the memo's own §7.2 point (the tower at fixed genus) and
    removes the tension with §7's "BS proves (5) at one large extension and lets r → ∞".

### Nits

- **N-1 (Corollary O′_q, §0.5).** Beyond M*_inert, Weil-type positivity forces N_m > 0, that is, a NON-INERT place (split OR
  ramified), not "a split place". This mirrors rk2 O′'s "least non-inert prime". F-5's own statement (split and inert) is correct
  as it stands.
- **N-2.** §0.7 and §7 item 1 say "has no analogue" without "on record". Add it, together with "(survey result, CORE :76)" for the
  FF-1 item.
- **N-3.** The label "FF-1 gate fba0a8b6; CITED-RECORD via memory note" should be "CITED-RECORD ff1/gates/gate0.md :91–93,
  CORE :76". The record holds it; it is not a memory-only anchor.
- **N-4.** INERT3_g14: "every place of degree 1 and 3 is inert" should be "every FINITE place". With deg f = 29 the place at
  infinity is ramified.
- **N-5.** P1's discretised-minimisation cross-check and P2's M ≤ 60 scan were NOT RUN; both are disclosed and replaced by
  exact-algebra proofs. Fine, but score P1 and P2 "HIT (registered sub-check not run, disclosed)" in §9. MEMO :3 says
  "NOT reviewed by bb": update it.

**Final: PASS (CONFIRMED) after R-1.** The recordable content:
- F-1, F-2 and F-3/F-4 (class law = ceiling, exact);
- F-5 (the function-field Ankeny bound from Weil);
- the four certified counterfeits, refused at |w_j| = 1;
- the input named as RH in spectral form, reached through the full tower plus rationality.

The proposed record sentence is fit after R-1. Its "a bound at norm ≍ genus⁴" should read "bounds at every norm ≥ genus⁴".

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): MEMO 33cfbdd6 (pre-edit copy MEMO_c6b223ba.md verified); PASS

- **R-1 ✓.** §0.7, §7 ("where short sums enter", item 2) and the record sentence now say:
  - point-count bounds along the WHOLE tower F_{q^m}, m → ∞ (BS (5) for every q^m > (g+1)⁴, two-sided), plus rationality;
  - "no finite range of m suffices", citing counterfeit (c).
- **N-1..N-4 ✓.**
  - Non-INERT (split or ramified) beyond the all-inert ceiling, in §0.5 and §5.
  - INERT3: FINITE places, with ∞ ramified.
  - "On record" restored in §0.7, §7 and the record sentence.
  - FF-1 anchor: gate0.md :91–93, CITED-RECORD; the FROM MEMORY label is removed.
- **N-5:** §9 already discloses the P1 sub-check and the P2 scan as not run. Acceptable as is.
- PREREG and PREREG_LEAD are unchanged, and no out/ file is newer than the pre-edit copy, so no number changed. The diff is
  confined to the listed edits.
- **Final: PASS (CONFIRMED).** No open items.

AI review by bb, NOT an operator read-back.
