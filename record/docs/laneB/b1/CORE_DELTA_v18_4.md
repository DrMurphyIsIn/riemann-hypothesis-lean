# CORE delta v18.4 (DRAFT rev. 2 after bb REVIEW_CORE_DELTA_v18_4 2097a6b0 P-1, P-2, nit; pre-edit copy CORE_DELTA_v18_4_fe9feddb.md; lead, 2026-11-05): promote SYNTHESIS note 2; witness fixes; Lemma H′ label

Applies to CORE.md v18.3 (md5 4e1e852a). Needs bb's check, then the user's word. A pre-edit copy (CORE_pre_v18_4.md) is kept.
Nothing here is progress on RH. conjecture1_proved = False. ORTH-1 is HELD OPEN by the user, so this delta adds no ORTH-1 text
and no KT number.

Justification: the note's own rule ("Promote to the list only when all three witnesses are bb-verified", CORE :121). All three
designated witnesses (bb REVIEW_NEXT1104_BATCH: EXOTIC #1, EXOTIC #2, DYSON #1) are now verified in
synthesis/REVIEW_SYN2_WITNESSES.md a35bc2de:
- (i) Brändén–Huh, verified with the normalisation fix W-1;
- (ii) Suzuki K_θ, CERTIFIED in laneB/b1/MEMO.md 494a75a1 and bb-reproduced on a second contour and by the Bessel series, with
  the attribution fix W-2 (the pole factor, not the Γ-part);
- (iii) Sra PF orders, read at source.

ESC-1 Thm A1 is also verified at source, over Spec ℤ.
Source inconsistencies fixed here: laneB/b2/BARRIER_MAP.md §6 items (2) and (3).

## D1. Version line
Prepend to the version history: "v.18.4: SYNTHESIS note 2 promoted to the obstruction list as (Derived sign lost), with bb's
witness fixes W-1 (normalisation in (i)) and W-2 (pole factor in (ii)) and the Lemma H′ label corrected to CITED-pending for
general odd N, on the user's approval 2026-11-05 (delta laneB/b1/CORE_DELTA_v18_4.md; bb REVIEW_SYN2_WITNESSES a35bc2de);".

## D2. Lemma H′ label (CORE :86–87)
OLD: "(Lemma H′; N squarefree, general odd N\n  CITED)"
NEW: "(Lemma H′; N squarefree PROVED, general odd N\n  CITED-pending)"
Source: sq1/GATE_SQ1.md:14 and sq1/tower/MEMO.md:14, :138, :317, which all say CITED-pending.

## D3. New obstruction, inserted after the (Reach) item (CORE :101–103)

- **(Derived sign lost)** (SYNTHESIS note 2, promoted v.18.4; witnesses bb-verified, synthesis/REVIEW_SYN2_WITNESSES a35bc2de):
  a SYNTHESIS pattern, not a theorem, over the record through v.18.3 (ORTH-1, held open by the user, is not counted): every
  construction on record that DERIVES a sign for Weil's form R (or for a ζ-indexed object) from the primes loses it in one of two
  ways, and every construction that sees the zeros carries no sign beyond what verification already gives. (Signs derived for other
  forms can survive, e.g. a non-torsion height; they fall outside this scope because they are not signs for R.) (Contrast: on
  arithmetic surfaces over O_K the product formula does supply the Hodge sign, next1104/he Theorem T, a re-derivation likely of
  Faltings 1984's route; for the square its preconditions (W1)–(W3) are what is missing.)
  (i) Trivialised by multiplicativity: on prime-indexed forms with a completely multiplicative positive weight, the generating form
  is a positive diagonal rescaling of a universal form. In Brändén–Huh's normalised (divided-power) form it is a pure power of a
  linear form (Lorentzian for every weight); in the Euler-product form it is the complete homogeneous h_d (Lorentzian for no weight, for d ≥ 2 and at least 2 primes).
  The Lorentzian / Hodge–Riemann condition is therefore weight-blind (Brändén–Huh Thm 2.10; review_1104/EXOTIC.md #2; bb-verified).
  (ii) Destroyed by the completion (the pole factor, or the archimedean place): Suzuki's kernel K_θ has Euler-product coefficients
  λ_θ(n) ≥ 0, but for θ = 2 it is negative before log 2 (K₂(3/5), K₂(13/20) < 0, CERTIFIED, laneB/b1/MEMO.md 494a75a1,
  bb-reproduced on a second contour). The sign is lost through the factor exp(−2θ/(s−1)) of γ(s), i.e. ζ's pole at s = 1; the
  Γ(s/2+1)-part alone stays positive there (bb CERTIFIED). Bost–Charles's derived signature-(1, ∞) pairing is archimedean in every
  term (GATE_ESC1 Thm A1; bb-verified at source, 2206.14242v2 §6.2 pp. 89–91 and (0.3.6), over Spec ℤ); the sign it keeps carries
  no prime.
  (iii) Zero-seeing objects without a sign: kernel Pólya-frequency orders are a sign, but order k forces only the first k + 1 zeros
  (Sra 2611.02944 Cor C.12), and it is implied by O(k) verified zeros (Thm 3.4); on the calibration zoo (DH, EP5, G, W_0.5, W_0.8) the first
  failing order is d_F + 1 (FAIL CERTIFIED; PASS below on the computed grid only; next1104/cal), as C.11's mechanism predicts. bb-verified at source. Further examples, scout-level and unaudited: Fourier interpolation nodes, the
  Farey transfer-operator eigenvalue 1, RZ determinantal representations (review_1104/EXOTIC.md #3–#5).
  A proposed sign source must say which of (i)/(ii) it avoids and why, in addition to the closure rule. Refuted by: a construction
  whose sign is derived from prime data, is not weight-blind on prime-indexed data in the sense of (i), survives the completion
  (the pole factor and the archimedean factor), and is not equivalent to Weil positivity by collapse (KT1/KT39).

## D4. Remove the SYNTHESIS note 2 block (CORE :108–121)
Replace it with one line: "SYNTHESIS note 2: promoted to the list as (Derived sign lost), v.18.4."
SYNTHESIS note 1 (:105–106) is unchanged.

## Not in this delta (flagged, no change)
- (Reach)'s constant: "3·10¹² + 4671" is the known-loose form, true and weaker than SYNTHESIS's g_b. It was left in v.13 on
  purpose (BARRIER_MAP §6 (4)).
- review_1104/SCOUT.md, AUDIT.md and DYSON.md hold stale statements (BARRIER_MAP §6 (1), (5); DYSON's ≈30 → 44). These are working
  files, not CORE; the plan is to amend them with dated notes, as housekeeping.
