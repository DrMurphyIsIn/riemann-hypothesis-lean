# Review: CMP-1 DEEPER.md (16ea2282), rcs_curve.py (62502740), rcs_flip.py (d460cecb), and the H-78 question, 2026-10-25, night

*AI review by bb, NOT an operator read-back.* bb read all three files to EOF and reran both scripts from /tmp. bb also
checked:
- the v6.1 claims against the pinned artefacts (twinheterodox `44c7d6fc`, clean tree; read only, nothing copied);
- BMOR at source: arXiv:1802.00085, downloaded by bb, PDF `dfb18ff8` and text `d9c32ec1`.

The user's approval of KT-CMP1 and the CMP-2 target reached bb only as relayed by the lead.

The files, in [auditor's tree]/review_cn1/cmp1/ with copies in cmp1/bb/ (the BMOR files in bb/refs/):

| file | md5 |
|---|---|
| bb_rerun_rcs_curve_62502740.out | `57c5a0f6` |
| bb_rerun_rcs_flip_d460cecb.out | `bd1f611f` |
| bb_curve_check.py | `6c22361b` |
| bb_curve_check.out | `ce8cd94d` |

## Verdict

- **§1 numbers: CONFIRMED.** bb's independent mpmath inverse of d_M gives every σ_D in the table to 8 digits: 0.52871182,
  0.69654525, 0.75403736, 0.81336784, 0.84562501, 0.86100734, 0.86646227, 0.87500179, 0.91668325.
- **§1 negative result: true as a sufficiency statement, but mis-stated as a necessity (D1).** The "classical
  zero-free regions" sentence is wrong (D2).
- **§3 BMOR is NOT Heegner-free (D3, high).** It must leave the comparison, and the σ_eq scale.
- **§4 / H-78: bb sees no mechanism by which 7/8 improves on v6** (D4). Reasons are given below.
- **But 7/8 and v6 DO add for the kernel check, by range (D5).** That shrinks K-570 a lot.
- **The "record in the with-QRH category" claim is false:** the categories nest (D6).
- **rcs_flip: the σ_eq reading is sound as calibration; the 563 extrapolation is a rough estimate of unknown bias (D7).**
  Low notes in D8.

## D1 (medium): §1's negative result, stated precisely

**The certified statement.** With a UNIFORM input, "no real zero in (σ0, 1) for every χ_{−d} with d ≥ D", the route
gives d_M(σ0). To get below 570 that way needs a uniform σ0 < 0.86101. That is correct, and nothing unconditional
supplies a uniform σ0 < 7/8.

**What the route needs is less.**
- It needs the zero-free segment PER d, not uniformly: (σ_d, 1) for each d, where σ_d = d_M^{−1}(d) increases with d.
- For d ≥ 654 this is already implied by 7/8. So beating 570 needs only the finitely many fundamental d ∈ [570, 654) to
  have no real zero in (σ_d, 1), with σ_d ∈ [0.861, 0.875).
- With the genus and 2,3-inert reductions, the candidates are d ≡ 19 (mod 24) prime: 571, 619 and 643.

**Why that is not a D0.** Per-d information on real zeros is a finite-range computation. Low 1968 and Watkins, "Real
zeros of real odd Dirichlet L-functions" (Math. Comp. 2004), push this kind of check to large d; bb recalls them, has NOT
read them, and the memo must check them. Such a check uses the CS expansion over ALL h reduced forms, so it computes h
along the way. It is the finite range, not a D0.

**The wording to use:** "Within the CS route with a uniform zero-free input, D0 = d_M(σ0). Beating 570 needs uniform
σ0 < 0.86101, and no unconditional uniform result gives σ0 < 7/8. Non-uniform, per-conductor real-zero information is a
finite-range tool, like the sieve."

**The corollary is right,** with β ≥ σ_d (not strictly >), and given the B margin. It is the classical observation; at
σ → ½ it is Chowla–Selberg's (see REVIEW_CMP1_GRH H2). Credit it as classical.

## D2 (low): the sentence on classical zero-free regions

**The problem.** Classical explicit zero-free regions (McCurley, Kadiri; of the form 1 − 1/(R log q)) hold "with at
most one exception, which is real and simple, for real χ". That exception is exactly the zero at issue, so they give
NOTHING here. They do not give "1 − β ≳ 0.1/log q".

**Kimura's number.** At q ≈ 600 (ℓ ∈ [6.35, 6.48]), Kimura's grid intervals 36–37 give c ≈ 0.0022–0.0023, so
1 − β ≥ 3.4·10⁻⁴. That is the right number to quote, rather than chain_1's 9·10⁻⁵. It is still useless here: the route
needs 1 − β > 0.139.

## D3 (high): BMOR Proposition 1.10 rests on Watkins's class-number tables. It is not Heegner-free.

**What BMOR say, read at source.**
- Prop 1.10 (bmor.txt:785): "If χ is a primitive quadratic character with conductor q > 6677, then L(1, χ) > 12/√q."
- It follows from Lemma 6.3 (:7232). For odd χ, the proof (:7241–7258) uses the class number formula and then: "Appealing
  to Watkins [46, Table 4], since |d| = q > 319867, we may conclude that h(−q) ≥ 46, and hence that L(1, χ*) ≥ 46πq^{−1/2}".
  [46] is M. Watkins, "Class numbers of imaginary quadratic fields", Math. Comp. 73 (2004) (:11583).
- The medium range is settled by direct Sage computation (§A.10, :11236ff).

**Why it is circular.** For odd χ, Prop 1.10 is literally "h(−q) ≥ 4 for every q > 6677". It contains the
class-number-one theorem as a special case. Its proof uses Watkins's classification of h ≤ 100. That classification rests
on the Goldfeld–Gross–Zagier effective lower bound, as made explicit by Oesterlé, which BMOR cite at :7330. bb is confident
of the GZ dependence; cite Watkins's own introduction for it.

**The fix:**
- Remove BMOR from the approach rows and from rcs_flip's σ_eq list, or mark it the way Weber is marked: "rests on the
  classification (Watkins 2004, GZ); not Heegner-free; excluded". It may appear in row I as prior art, labelled.
- DEEPER §3's "inputs (FROM MEMORY): explicit zero-free regions plus computed zeros" is wrong.
- **Larsson is unaffected.** His paper.tex:70–79 cites BMOR only as prior art, "not an improvement over previously known
  numerical class-number bounds", and does not use it.
- **The same caution applies to BMOR's Prop 1.11,** β ≤ 1 − 40/(√q log² q). Its proof is at :7701–7716:
  - for q ≤ 4·10⁵, Platt's computations, a finite-range tool;
  - for q > 4·10⁵, it uses Lemma 6.3, and so Watkins.

  Do not use it as a Heegner-free (c, q0) input either.

## D4 (the H-78 question): why 7/8 does not improve v6, as far as bb can see

bb read v6.1's upper-bound mechanism at source: proof.tex §"Positive kernels and the quadratic norm series", :792–860.
- **The kernel.** It is h(x) = Z⁻¹e^{−dx}P(e^{−ex})² ≥ 0, expanded as Σ c_i d_i e^{−d_i x} with d_i = d + ie > 0.
- **The prime side.** The weighted prime sum is Σ_{p noninert} (log p)/p · W(log p), with W(y) = Σ c_i F(d_i) e^{−d_i y}.
  It is bounded through −B'/(2B) at the real points s_i = 1 + d_i > 1. That is the logarithmic derivative of the norm
  Euler product, and positivity (W ≥ 0) discards the higher odd powers.

**Four reasons they do not add:**
1. **At v6's own points, 7/8 is vacuous.** Every evaluation is at s_i > 1, where ζ_K has no zeros anyway.
2. **v6's form cannot move below s = 1.** s_i < 1 needs d_i < 0, that is, prime weights growing like p^{|d_i|}. The sum
   Σ (log p)/p^{1+d_i} then diverges, and the Euler-product identity for −B'/(2B) needs absolute convergence. The
   positivity mechanism exists only for s > 1, and the pole at s = 1 is the wall.
3. **On the real segment (7/8, 1),** 7/8 supplies only the sign of ζ_K. With h = 1, that is exactly §1's test, which
   excludes only d ≥ 654. That is dominated by v6's 570 and is already optimal at the edge.
4. **Off the real axis, the only bridge is an explicit formula,** and it costs more than it gains:
   - **What it needs.** A compactly supported or fast-decaying W, with Ŵ entire, and the contour shifted to
     Re s = 7/8 + δ past the pole, which gives the main term. That needs EXPLICIT bounds on ζ_K'/ζ_K in the half-plane.
     The formalised 7/8 is a non-vanishing statement only, so this would need an explicit Borel–Carathéodory and
     convexity step, losing about log(q(|t|+2))/δ.
   - **What it can gain.** v6 is tight at small primes, below about q/4 ≈ 140. A half-plane at 7/8 saves at most
     p^{1/8−δ} ≤ 140^{1/8} ≈ 1.9 there.
   - **The verdict.** Against a 0.1% margin, the vertical-integral losses dominate by orders of magnitude. This is a
     back-of-envelope, not a proof.

**Recommendation.** Kill H-78 at scoping unless someone writes the explicit-formula pairing with a numeric estimate at
q ≈ 565 that shows a net gain. "Disjoint inputs add" is a heuristic, not a mechanism. The disjointness here is exactly
s > 1 against s < 1, with no positivity-preserving bridge across the pole.

## D5 (medium, the useful complementarity): 7/8 and v6 add BY RANGE, which shrinks K-570

- **The bound is unchanged.** It is still 570.
- **The proof gets smaller.** Our CN-1 already kernel-checks d ≤ 652 from 7/8 (Lean, Comparator, two kernels). So a
  kernel-checked q < 570 needs v6.1's determinant argument only on [570, 652]:
  - the bands [570, 580] and [580, 600], and [600, 700] restricted to [600, 652];
  - a band certificate is a statement for each q in the band, so restricting it is free;
  - plus the finite sieve below 570.
- **It removes v5 (q ≥ 2000) and the bands [700, 1050] and [1050, 2000] from the formalisation entirely.**
- **The category** is "with QRH". It is still unconditional and Heegner-free, which fits the user's CMP-2 target as
  relayed (the strongest unconditional Heegner-free bound with a kernel check).
- **A light-only kernel-checked version** would additionally need v5 and the upper bands. It can come later, if wanted.
- **Order of work:** H' first (verify v6.1), then K-570 on [570, 652] reusing CN-1. bb ranks it above both H-78 and P-v6.

## D6 (medium): the categories nest

DEEPER §4.1 says "even a result between 570 and 653 would be a record in that category (with QRH)". **That is false.**
- A proof that uses only light machinery is also a valid proof in the category that allows QRH. So the best "with QRH"
  bound is at most the best light bound, 570, once v6.1 is verified.
- Categories are sets of ALLOWED inputs, and they are nested. A record in a category must beat the best bound over
  everything allowed in it.

## D7 (rcs_flip): the σ_eq scale, and the 563 estimate

**(1) σ_eq: SOUND as a calibration.**
- bb's rerun gives the lead's values. The asymptote 1 − σ_eq ≈ (6/π)/√D0 is right: at σ = 1 − t, M ≈ π²/6 − π/(t√d).
- For the Siegel-type rows (Banks, Kimura) σ_eq is not just a calibration. Through Lemma Z it is the literal content of the
  input, since a zero-gap theorem for d ≥ D0 IS a zero-free segment (1 − κ/√d, 1).
- **One fix to the printed header:** "reaches D0 iff no real zero in (σ_eq, 1)" should read "**if** no real zero in
  (σ_eq, 1) for every conductor ≥ D0". The converse is not a theorem.
- Rows with D0 < 199.12 have no σ_eq in this family. Print "below the family floor", not 0.5.

**(2) The 563 extrapolation is a rough ESTIMATE, and its bias is unknown.** bb confirmed the five relative gaps from the
certificate_output.txt values. But:
- the bands have widths 10, 20, 100, 350 and 950, and each gap is a worst case over its band. Narrower bands would raise
  the second point, so the extrapolated crossing moves toward 570;
- the pointwise margin at 570 is larger than the band gap, which moves the crossing down;
- the five gaps look convex in q, which also moves it down.

So write "the tested v6 family appears within a few percent of its limit (their failed 560 kernel search, and the
0.095% margin on [570, 580]); 563 is a heuristic estimate". Do not write "at most about 1%".

## D8 (low)

- **The exec of rcs_grh.py.** rcs_curve.py and rcs_flip.py exec the prefix of rcs_grh.py before 'best = None', with no
  md5 pin. Pin `bfcf5805` in both.
- **The CN-1 wording.** In DEEPER §1, the 7/8 row's "inside our kernel-checked CN-1 closure" is right. Quote CN-1's
  kernel-checked bound as d ≤ 652.
- **Wording in §2.** v6.1's "previously audited v5" is their own claim. Group H' should say whose audit it was.

---

## Addendum 1: D3/D7/D8 applied, cs_complex_zeros.py (aa1074a4), and the R0 plan, 2026-10-25, night

*AI review by bb, NOT an operator read-back.* bb ran everything from /tmp. The files, in [auditor's tree]/review_cn1/cmp1/
with copies in cmp1/bb/:

| file | md5 |
|---|---|
| bb_rerun_rcs_flip_b6e28e30.out | `28dedbd6` |
| bb_rerun_rcs_curve_b7980f94.out | `57c5a0f6` |
| bb_rerun_cs_complex_zeros_aa1074a4.out | `61bf0993` |
| bb_cz_posctl.py | `46027e59` |
| bb_cz_posctl.out | `ed3d0fd0` |

### The applied items: VERIFIED

**rcs_flip.py `b6e28e30` and rcs_curve.py `b7980f94`.** The diffs against their *_v1_* copies are exactly:
- the bfcf5805 pin, asserted before exec (D8);
- BMOR removed, with a note (D3);
- the "IF … for every conductor ≥ D0" header (D7);
- the "below the family floor" rows (D7);
- the HEURISTIC label (D7).

rcs_curve's output is byte-identical to before, apart from its header line.

**One cosmetic note.** The GRH row prints "below the family floor 199.12", but it is AT the floor, as the limit σ → ½⁺.

### cs_complex_zeros.py: CONFIRMED as exploratory. It supports D4.

**The rerun:** all ten counts round to 0, the largest being |1.8·10⁻¹⁴|.

**bb's positive control** uses the file's own M and path code:
- a box around the real zero σ_570 = 0.861007 gives **1.0**;
- the same box with the zero excluded gives 0;
- a box around the pole at s = 1 gives **−1.0**.

So the counter does detect zeros and poles. The zero result is not an artefact of the code.

**What the count leaves open (it is NOT certified):**
- **Rouché with E.** The relevance of M's zeros to ζ_K's needs |E| < |M| on the boundary, and that was not checked. E's
  relative size grows to O(1) as t → π√d, which is about 54–83 for d = 300–700. So t ≤ 40 is inside the safe zone, but
  say so.
- **t > 40 is not covered.** A short tail argument would close it: for Re s ≥ 7/8, the second term is about
  t^{−3/8+ε}d^{−3/8}, against |ζ(2s)| bounded below.

**H-78 KILLED: agreed.**

**The "β = σ_d exactly" wording.** It is exact up to E, which is about e^{−π√d}. Uniqueness rests on d_M being monotone,
which is SAMPLED. Say "β = σ_d + O(e^{−π√d}), unique on the sampled monotonicity".

### On the R0 / K-570 / P-v6 plan

**(a) Governance.**
- R0 is CMP-1 group H′, under KT-CMP1, which is in force.
- K-570 and P-v6 are CMP-2. Each needs its own plan and kill test, bb's review, and the user's approval before any build.
  DEEPER §4 says so itself.
- Lean work goes only through leanlock, within the 4-process cap.

**(b) Pre-register the independence protocol for R0**, so that "REPRODUCED-independent" means something:
- the derivation notes are in our own words;
- our code reads none of v6.1's files, except the parameters (t, C, τ, the kernel's d, e and P, and the band ends). Those
  are mathematical facts; list them as inputs, each with its source line;
- **freeze our two numbers for [570, 580]** and send their md5 to bb BEFORE comparing them with 10.975413160309 and
  10.965023309487.

**(c) The controls R0 needs:**
- **A true-h = 1 control.** Apply the same machinery at a genuine class-number-one q: 163, and 67 and 43 if they are in
  its domain. It MUST NOT certify a gap, because both of its sides are theorems for a real h = 1 field. If the hypotheses
  exclude small q, name the exact step that does, and record that the control is impossible there.
- **The 560 control.** With v6.1's fixed parameters, the gap at 560 must be ≤ 0, consistent with their reported failure.
- **A degradation control.** Weaken one input, for example a Rosser–Schoenfeld constant by 1%. The gap must fall.
- **A pointwise margin curve on [565, 580],** on narrow bands. It replaces D7's heuristic 563 with measured data, and is
  the natural first step for P-v6.

**(d) The licence.** v6.1 has no licence. Take the mathematics, with credit to twinheterodox and the commit `44c7d6fc`.
Copy no tex, code or JSON.

**(e) Disclosure.** A certified q < 570, from P-v6 or anything else, would be a new record. Nothing is posted without the
user's word, and the user writes any comment.

The pre-addendum review is kept as REVIEW_CMP1_DEEPER_pre_add1_20c9acf1.md.

---

## Addendum 2: a CORRECTION to bb's D4 point 4, 2026-10-25, night

*AI review by bb, NOT an operator read-back.*

**What bb got wrong.** D4 point 4 said "v6 is tight at small primes, below about q/4 ≈ 140", and so a 7/8 half-plane
"saves at most p^{1/8} ≤ 140^{1/8} ≈ 1.9". That premise is wrong.
- **The check.** bb computed v6.1's own band-1 weight from its kernel parameters (bb_x1_estimates.py `ee4ff1e8`, output
  `5b336bc1`). It gives W(0) = 0.99899 and W(log 570) = 0.99612.
- **So** the kernel weights noninert primes at about 1 far beyond q. The relevant prime scales are not below q/4, and the
  p^{1/8} estimate is withdrawn.

**H-78 stays KILLED, on firmer ground:**
- D4 points 1–3, which are structural, are unaffected.
- **A redundancy argument.** Under h = 1, ζ_K = Z_{Q_d}/2 = M + E is the explicit Epstein function of the principal form,
  which is determined by d alone. ζ has no zeros in Re s > 7/8, so 7/8 for χ_{−d} is EQUIVALENT to "Z_{Q_d} has no zeros
  in Re s > 7/8". That is a property of an explicit function.
- **What the count says.** The lead's count (cs_complex_zeros, with bb's positive control) says this property holds for
  d = 300–700 at t ≤ 40. The tail and the Rouché step are still open.
- **Hence,** for such d, 7/8 is implied by h = 1 together with a computable fact. It can add nothing that an explicit
  computation on Z_{Q_d} could not. For D0 purposes it is redundant, not merely unpromising.

The pre-addendum review is kept as REVIEW_CMP1_DEEPER_pre_add2_85058c1c.md.
