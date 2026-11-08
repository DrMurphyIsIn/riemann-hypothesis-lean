# WALL-7 Gate 0 (lead, session e4), 2026-10-15. Tracks W, R, I, T reviewed by bb (all PASS); gate wording per bb's notes; CLOSED on bb's record of the final md5

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Round opened on the user's word
"Launch another attack at the newly defined wall"; plan wall7/PLAN.md.

- **Tracks (final md5s; bb-reviewed versions and pre-edit copies in each track's out/).** R (degree rigidity)
  wall7/R/rigidity.md, md5 0a9734ecde9ddd823f25c0c8a2c6b780 (815 lines), bb PASS twice; I (integrality)
  wall7/I/integrality.md, md5 76c86fc92130c963021a24d6ad9782da (446 lines; bb PASS at c497e27e, then I1 added), W
  (near-coincidences) wall7/W/coincidence.md, md5 471f9d106b0b376f65cbba2fef6b7b48 (615 lines; bb PASS at 440abd86,
  then W1/W2 added); T (gap statistics, Telperion) wall7/T/gaps.md, md5 06256a7435956c1f6a558d7f3ee91042 (548 lines;
  bb PASS at b8cb4301, then T1/T2/T-N1/N2/N5 added = 9f192e2f, then T-N4 = 06256a74; pre-edit copies out/gaps_pre_t1.md and
  out/gaps_pre_tn4.md), bb PASS (every proportion recomputed by bb from T's data
  with independent code, numbers reproduced exactly; the 30 new DH pairs re-certified by bb on independent, wider boxes
  σ ± 0.025 × t ± 0.035, winding 1, zeros_in_box 1, poles 0, prec 96/144; [auditor's tree]/review_wall7/T_recert/).
  Reviews [auditor's tree]/review_wall7/.
- **Hypothesis scope (binding, contrarian C4 / bb).** The inherited "under QRH(0.6)" is a hypothesis on ζ ONLY, the base object of
  every fake. It is never assumed for ζ_K: doing so would exclude a Siegel zero (Re s = 1 − c/log|D| > 0.6) by hypothesis and
  void KT53.
- **"Passes the calibration set" (operational, contrarian C5 / R §6–7).** A mechanism passes iff (i) run on each zoo fake it FAILS
  at exactly the axiom that fake breaks, with the failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G:
  single pole + Ramanujan; N8/ζ_A: real weights; BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is
  consistent with the verified zeros (Platt 2016: q ≤ 400000 to height ≈ 10^8/q; Watkins 2004: no real zeros for odd real χ,
  q ≤ 3·10^8; Lu–Zaman–Zhao 2026: none in (1 − 1/(5 log q), 1) for quadratic χ, q ≤ 10^10). The P* calibration set itself is
  EMPTY (below), so an empty set is never "passed".

## Verdict: NO on R, I and W; T is calibration. The wall is theorem-shaped, and the integers alone do not reach it

**The question.** P* := Euler product over the actual primes with non-negative integer local data + Γ-type functional equation
+ simple pole at s = 1 and no other singularity + Ramanujan. Every fake breaks one axiom; nothing using all four has ever been
tested. What IS P*, what can its arithmetic clause give by itself, and where does the literature realise the lower bound on
near-coincidences (F1's (W)) that RH needs?

**What WALL-7 found.**
1. **P* is the Selberg class with a pole, and in degree 1 it is {ζ}** (R). Non-negative local data + Ramanujan give the
   Selberg growth bound b(p^k) ≪ p^{kε} (every coefficient of exp(Σ m_j T^j/j) is non-negative, so m_k/k ≤ a(p^k); PROVED, bb),
   so P* ⊆ S. Kaczorowski–Perelli's degree-1 classification S_1 = {ζ, L(s+iθ, χ)} (KP 1999, CITED-SECOND via Perelli 2016 Thm 3.6
   and KP VII; Soundararajan 2003's full proof CITED-READ) with the pole gives P* ∩ S_1 = {ζ}. Hamburger 1921 is the conductor-1
   ancestor. **The degree-1 calibration set is empty by theorem, not by our failure to build a fake.** 1 < d < 2 is empty in S#
   (KP VII, CITED-READ); d = 0 is excluded by the pole.
2. **In degree 2 the nameable P* objects are the quadratic ζ_K** (R, Lemma R1, PROVED, bb re-derived): ζ(s)L(s+iθ, χ) has
   non-negative integer local data iff θ = 0 and χ is real. S_2 is NOT classified (conductor 1 only: KP 2012 Thm 4, KP 2022 Thm 1.1,
   CITED-READ; KP's conjecture open). Candidate off-line zeros of ζ_K are any GRH-violating zeros of L(s, χ_D); the exceptional
   (Siegel) zero, real and near 1, is the one surviving the classical zero-free region and the only one with a theory. None has
   ever been found (numerics above). A Siegel zero is never a zero of ζ: ζ(σ) < 0 on (0, 1) by the η-series (classical, PROVED;
   the registry node RH.no_real_zero_unit_interval is parenthetical and carries no weight: its read-back independence reads
   "unverified"). **P* has NO known calibration object in any degree.**
3. **Functional-equation rigidity is maximally zero-blind** (R, KT54). In S#_1 (KP 1999 Thm 2 + Kaczorowski–Kulas 2007,
   Monatsh. Math. 150, via the zbMATH review) every element is (A) P(s)L(s+iθ, χ*) with one character or (B) a combination of
   N ≥ 2 pairwise-inequivalent elements with non-zero Dirichlet-polynomial coefficients, which has ≫ T off-line zeros in every
   strip; the FE data (q, ξ, ω*, θ) do not see the difference. DH is case (B); EP5/EPQ2 are the degree-2 analogue with
   non-negative integer Dirichlet coefficients, Γ-FE, simple pole and Ramanujan, lacking only multiplicativity. Separating ζ
   from DH must use the Euler product or the pole, nothing from the FE.
4. **The integers alone are capped, and the cap is the zeros** (I). "Integrality-only" is defined (level 0: Z[x] and the moment
   identities; |nonzero element of (1/D)Z| ≥ 1/D with D = lcm(1..N) = e^{ψ(N)}, the only place primes enter; elementary real
   estimation; monotonicity of ψ). The one-variable Gelfond–Schnirelman–Nair method gives ψ(x) ≥ c₁x with
   c₁ = −log t_Z([0,1]) ∈ [0.8611, 0.8644] (Pritsker, J. Anal. Math. 96 (2005) Thm 3.1, READ; Flammang 2014; Gorshkov 1956 for
   c₁ < 1); Sanna (JTNB 29 (2017), READ): "cannot lead to a lower bound better than ψ(x) ≥ 0.86441·x", and the exact identity
   ∫_0^1 P = exp(−ψ(N)) for minimal-integral P shows the denominator step is LOSSLESS: the whole cap is the real-analysis step.
   Several variables (Nair, Chudnovsky, Pritsker): ∫_1^x ψ ≥ B(w)x²/2 + O(x log² x) with B = 0.99035 (Cesàro; pointwise 0.812);
   B(w) < 1 for every fixed weight is PROVED only indirectly, because the O(x log² x) error would otherwise contradict
   Littlewood's Ω±(x^{3/2}) oscillation of ∫_1^x ψ − x²/2 (Pritsker Prop 1.3): **for the several-variable method the zeros
   themselves cap it**, so that ceiling is not integrality-internal (Pritsker asks for a direct potential-theoretic argument);
   the one-variable cap, by contrast, is approximation theory of integer polynomials and uses no zeros. sup_w B(w) = 1 is OPEN
   (Pritsker Problem 1.4), and even sup B = 1 would give PNT only in Cesàro form: monotonicity alone then yields
   lim inf ψ(x)/x ≥ 1/2 (sharp for monotone functions; PROVED, elementary, I §0), so the pointwise lower half of PNT needs the
   upper half as an input the method lacks: one-sidedness survives the open case in a stronger form. Honest
   statement: one-variable GS capped at 0.86441 (theorem); many-variable reach open; every elementary proof of PNT
   (Chebyshev, Erdős–Selberg) adds the pole clause N(x) = ⌊x⌋ plus multiplicativity (convolution identities, Möbius, a
   Tauberian step), not integrality alone; Beurling 1937 gets PNT at θ < 1 from pole + positivity with NO integrality, so every
   D-arith(0) system has PNT; Apéry/Beukers/Hermite–Padé consume an upper bound on lcm and produce none. Certificate (COMPUTED,
   exact; bb re-verified): P = x⁴(1−x)⁴(2x−1), ∫P² = 1/4157010, lcm(1..19) = 56 · 4157010, ψ(19) ≥ 0.802121 · 19.
   Calibration: GS runs on G through the ζ factor and returns the same inequality while G has off-line zero rows (zero-blind
   and pole-blind); it is undefined on BDR-deletion (sparse deletion: conclusion true, underivable), PT2, TW, N8/ζ_A, DH, EP5.
5. **The one realised "(W) ⇒ exclusion" is cross-object and one-directional** (W). Conrey–Iwaniec Thm 1.2 (arXiv math/0111012,
   CITED-READ; bb verified from the page images): if #{ρ on the line, 0 < γ ≤ T : |γ − γ'| ≤ (π/log γ)(1 − 1/√log γ)} ≫
   T (log T)^{4/5} for every T ≥ 2001, then L(1, χ_{−q}) ≫ (log q)^{−90} effectively, i.e. 1 − β ≫ (log q)^{−92} for a Siegel
   zero. A (log T)^{−1/5}-proportion COUNTING hypothesis on ζ's on-line gaps, implied by pair correlation (CI p. 7), excluding
   the real exceptional zero of a DIFFERENT, degree-2 P* object. The record misses it on fraction (μ < 0.50895 i.o. under RH,
   Inoue April 2026; positive proportion μ_D ≤ 0.6039 under RH; unconditional 1 − 10^{−10^13}) AND density. CI p. 7: "We doubt
   that the current technology is capable to reduce (1.24) down to θ = 1/2." Bondarenko–Heap (Aug 2026): RH + a strong Siegel
   sequence ⇒ μ < 0.4733, consistent with CI. Mechanism: Siegel zero ⇒ χ(p) = −1 for most p ≪ √q ⇒ lacunary coefficients ⇒
   zeros near a root-number progression ⇒ FEW small gaps; it trades TWO scales, the conductor q against the height T (Prop 10.1
   lives in the window (10.4), non-empty iff L(1, χ) ≤ (log q)^{−4A−18}; Cor. 10.2 takes log T = (log q)^{20}; VERIFIED). ζ alone
   has one scale and no second conductor, so there is no self-referential version; CI run backwards says a Siegel zero would
   show in ζ only as an ordinate anomaly (CI p. 8: "approximate periodicity in the distribution of most of the zeros of ζ(s)"),
   never as a zero of ζ. Direction asymmetry: Lehmer pairs give LOWER bounds on Λ (CSV via Newman–Wu Thm 12; 7005 pair ⇒
   Λ ≥ −7.1e−4, COMPUTED, bb recomputed); Rodgers–Tao's PROOF of Λ ≥ 0 is itself deduced from a near-coincidence lower bound
   (CGGGH-B's positive proportion of gaps ≤ 0.77·mean, their §9), whereas Arda's kernel-checked Λ ≥ 0 (node RH_dbn_newman)
   follows Dobner and uses no information about ζ's zeros; every upper bound on Λ is an absence-of-zeros input. Under RH,
   small gaps INFINITELY OFTEN are even implied by a strong Siegel sequence (Bondarenko–Heap), clustering near half-integers
   without reaching CI's density: the "infinitely often" form of KT56 would have been refuted, not just weak. Near-coincidences
   and off-line zeros push Λ the SAME way; (W) is the one near-coincidence statement with RH content, conditional on an off-line
   zero, hence KT19's.
6. **Numbers** (T; COMPUTED, calibration; bb reproduced every proportion from T's data with independent code). P(δ < ½), each object's own density: ζ 0.0958 ± 0.0009 (first 10^5 zeros,
   FLINT balls), DH 0.0808 ± 0.0017 (25,075 on-line gaps to 20000, 1,268 ARB-certified off-line pairs in range), EP5 0.2138 (a
   sum of two Euler products; data only), GUE 0.1131 (Gaudin via Fredholm determinant, validated). ζ's proportion rises
   monotonically with height toward GUE from below. Small gaps are abundant with or without off-line zeros and are not hole
   artefacts (DH enrichment near holes 0.83). Kernel ladders store one sign point per zero, so certified gap proportions are the
   interval [0, 1] (as the contrarian predicted); DH to 2000 has ARB collars ±1e−6 for all 1,861 zeros. **Of record: Berzai's
   census above 2000 (1,184 pairs) misses 36 (3.0%); 30 were found this round and ARB-certified twice, by T (boxes 0.04 × 0.06)
   and independently by bb (wider boxes); the catalogue is now 1,268 pairs, complete only relative to a float Backlund count
   pinned to Q4's ARB N(2000) = 2029; 3 of the 30 sit within 0.05 of an on-line zero, where Q4-shaped hole boxes miss them and
   t-bisection finds them.** RS5 1/64 Turing-band template refusal law (a model validated on three kernel samples; it explains
   the h11000 read-back's one-in-four, and #748 is merged and unchanged): ratio ≈ c δ² (slope 1.986), δ* = 0.053 (t < 10^4)
   falling to 0.021 (4–8·10^4), pooled 0.026; 3 refusals among the first 10^5 zeros, one (n = 95248, δ 0.0219) beyond any mesh
   refinement; mesh floor ρ/64 overtakes the margin near t ≈ 10^5; per-band refusal probability at H11K height ≈ 0.22. Refusal [per-band figures in this sentence SUPERSEDED: see the dated correction below; GUE-model, ×2 uncertain]
   = rejected band, never a false theorem.

## New kill tests (numbers final)
- **KT53** (R; degree / Siegel test): run the mechanism on a quadratic ζ_K under QRH(0.6) for ζ only. (a) It breaks at a named
  d = 1 step: Γ_R(s) alone (not Γ_R(s)Γ_R(s+1) or Γ_R(s)²), Λ_F = Λ (m_{p,k} ≡ 1), a(n) ≡ 1, or conductor 1 ⇒ a ζ-only proof,
  calibration empty by theorem. (b) It goes through ⇒ it proves GRH for L(s, χ_D) for every D, in particular no Siegel zero, so
  it must exhibit an effective step excluding a real zero in (1 − c/log|D|, 1), checked against Siegel (ineffective),
  Landau–Page, Deuring–Heilbronn (BGTZ explicit), Goldfeld–Gross–Zagier (log d only), Granville–Stark (uniform abc only),
  Iwaniec–Sarnak (50% barrier); consequence h(D) ≫ √|D|/log|D| effective. No outcome (c).
- **KT54** (R; rigidity blindness): any input valid throughout S# holds for DH and for every case-(B) combination; a proposal
  must name the non-S# input (Euler product or pole) and the line where it enters the zero argument; run the identification
  part on DH verbatim.
- **KT55** (I; one-variable GS ceiling): locate the integrality step (direction: lower bound on lcm only); locate the size step
  and its constant (one variable: c > 0.86441 is false, theorem; Vandermonde weights: B(w) < 1; any other family = a claimed
  solution of Pritsker's Problem 1.4, referred, not refuted); error-term test for any number of variables (o(x^{1/2}) pointwise
  or o(x^{3/2}) for ∫ψ is false by Littlewood; otherwise find the analytic input: continuation/Tauberian, an assumed upper bound
  on lcm, an explicit-formula step, an irrationality measure); mandatory calibration on G (same output as ζ), BDR-deletion and
  PT2 (step must fail), TW/N8/DH/EP5 (undefined).
- **KT56** (W; CI gap test): a mechanism yielding, for ζ, the quoted CI density of gaps below ½ the mean has excluded Siegel
  zeros with an effective power-of-log constant: mark SUSPECT, find the step beating 0.50895 i.o. / 0.6039 positive proportion /
  1 − 10^{−10^13} unconditional; "infinitely often" outputs do not trigger CI and are consistent with Siegel zeros
  (Bondarenko–Heap); calibrate on DH/EP5.
- **KT57** (W; direction, one line): a near-coincidence input yields Λ ≥ c (re-proves Rodgers–Tao / Dobner, not RH-relevant)
  unless the proposal exhibits the step turning attraction into absence of zeros at t > 0; none exists; (W) itself is KT19's.

## The uncalibrated core after WALL-7
Unchanged in content, now theorem-shaped: under QRH(0.6) for ζ, mechanisms using integer multiplicities with pointwise (F) at
θ ≤ 0.437 (in particular θ = 0), or beyond Prop D's controlled-ratio class, or a Γ-FE not covered by KT30 / Theorem A; jointly,
P*. Cross-reference (Research Partner §3.1, bb-checked, dated note in wall5/D1/position_twist.md §Q-C): over ℕ-support the
θ ≤ 0.437 clause contains the ideal systems of the quadratic ζ_K at θ_K = 1/3, whose relative divisor is L(s, χ_D), so the
ℕ-form of D-arith is Siegel-hard (KT53(b) content); the strict ℙ-form contains no Dedekind instance with θ < 1/2 (Selberg–Delange
tail gives θ = 1/2). The gate's verdict is unchanged. What WALL-7 adds: (i) P* ∩ {d = 1} = {ζ} by Kaczorowski–Perelli, so the fakes method, the programme's primary tool, provably
cannot reach P* in degree 1, and in degree ≥ 2 only a Siegel zero of a quadratic ζ_K could, which nobody can exhibit; (ii) any
proof of RH from P* is a proof about ζ alone (naming its d = 1 step) or a proof of GRH for every quadratic ζ_K that settles the
Siegel-zero problem on the way; (iii) the arithmetic clause by itself (integrality-only, θ = 0) is capped at 0.86441 in one
variable and by Littlewood's oscillation in any number, with the whole cap sitting in the real-analysis step; (iv) the one
literature instance of "(W)-type lower bound ⇒ off-line exclusion" needs two scales (q against T), excludes a zero of a
different object, and runs in the repulsion direction, which is the direction every near-coincidence statement runs: toward
Λ ≥ 0, never Λ ≤ 0.

## What this does NOT establish
- No mechanism toward RH survived; no new mechanism was proposed. The round sharpens the map; it does not move the wall.
- KP 1999 is CITED-SECOND (Soundararajan's full proof READ); Kaczorowski–Kulas 2007 via the zbMATH review only (whether its
  hypothesis admits the principal character, hence polar case-(B) objects, is not checkable from the review).
- T's proportions are finite-height calibration and say nothing about CI's asymptotic density; certified gap statistics are
  vacuous at the ladders' one-sign-point-per-zero resolution; EP5 is compared with no spacing law.
- "Many-variable GS cannot give PNT" is NOT a theorem (Pritsker Problem 1.4 open); only the error-term clause is.
- The DH census to 20000 is complete only at the float Backlund resolution of the scan (pinned to Q4's ARB N(2000) = 2029);
  the 1,268 pairs are ARB-certified individually, the completeness is COMPUTED.

## Hand-offs
- Telperion: 30 new DH pairs, ARB-certified by T (T/out/dh_offline_certified.json) and re-certified by bb
  ([auditor's tree]/review_wall7/T_recert/bb_dh_new30_recert.json), to merge into the DH reference (external/berzai_dh/
  and the memory note), the catalogue complete only relative to a float count; the near-on-line-zero hazard for Q4-shaped hole
  boxes; the RS5 1/64 refusal law (δ* ≈ 0.026 pooled, mesh floor at t ≈ 10^5) for the H11K planning note, with the contrarian's engineering
  reading to be verified by T: the refusal is a CONSTANT problem, not a mesh problem (n = 95248 is refused with true max |Z|
  below the margin); the margin (13/5) t^{−3/4} is the RS seam's C0 remainder bound (`rs_Z_C0_seam`, 13/5 from t ≥ 509,
  formalised; the RS4 kernel lemma `rs_remainder_C0` has constant 2 PROVED for t ≥ 10000; "2 at t ≥ 200" is the design
  proposition `RSRemainder 2 200`, unformalised; all confirmed by T from the Lean sources), and the team's own ledger records
  that it is deliberately loose, ~100× the measured size: Gabcke 1979's |R_0| < 0.127 t^{−3/4} (t ≥ 200; via Hiary arXiv:1507.01261 eq. (11)) is 20.5×
  tighter than the template's 13/5, and |R_1| < 0.053 t^{−5/4} (Bober–Hiary arXiv:1607.00709) tighter still; neither is
  formalised, and the ledger says nobody has checked these literature constants against Gabcke's thesis
  (ANDURIL_ARB_DISCHARGE_2026-09-23.md :313–315, :337, :546–548; ANDURIL_RIEMANN_SIEGEL_2026-09-24.md :15, :19, :117; line
  numbers confirmed by bb on origin/main and by T's grep; the seam and kernel constants confirmed by T from the Lean sources
  above). So (a) the
  refusal point is set by the provable C0 constant, not by ζ and not by the mesh; (b) since ratio ∝ δ²/margin, a Gabcke-level
  constant divides δ* by √20.5 ≈ 4.5 (pooled 0.026 → ≈ 0.006; t < 10^4: 0.053 → 0.012), which is BELOW the 1/64 mesh floor (0.018
  at t = 10^4, 0.024 at 10^5), so the sharper constant and local mesh refinement at close pairs are co-requisites, both together,
  not a sequence; the n = 95248 refusal and the 0.22 per-band rate are the measured price of the loose constant; (c) the task
  is to PROVE a sharper C0 remainder constant in the kernel (target Gabcke's 0.127, which RSC0 Phase 1 shows is essentially
  SHARP at K = 0: the exact coefficient has worst case 0.121 t^{−3/4}, the measured ~0.02 being the typical size; payoff δ* ∝
  √constant; anything below 0.127 needs K = 1, 0.053 t^{−5/4}), then K = 1; a kernel proof makes Gabcke a pointer, not a premise, exactly as the
  ledger already treats `RSRemainder 2 200`; only if 0.127 were USED as a literature input would the thesis have to be read
  first. **A formalisation task with a measured payoff; the user's call.**
  *Dated addendum 2026-10-15 (bb, from the Lean headers on origin/main; supersedes, does not reopen, the closed record):* the
  kernel ALREADY proves sharper constants above t = 10000: `rs_remainder_C0` |R| ≤ 2 t^{−3/4} and the a-form
  `rs_remainder_C0_alpha` ≤ (2/5) a^{−3/2} = (2/5)(2π)^{3/4} t^{−3/4} = 1.587 t^{−3/4} ((2π)^{3/4} = 3.9686; "2" is the rounding (2π)^{3/4} ≤ 4,
  RS_B3Bound.lean :819–824, rounding step :823, lemma two_pi_rpow_three_quarters_le proved at :806–807 from (2π)³ ≤ 6.3³ ≤ 4⁴); `RS_Bridge.rs_Z_C0` (:46) carries 2 t^{−3/4} (consumed by RS4_Z.lean :43, lane B4, margin 2/1000; the RS5 lane does not use it); the RS5 lane is glued to the SEAM bound and uses 13/5 at
  every height. So T's refusal figures describe the template AS EMITTED, not the provable constant above 10^4: a free tier
  (RSC0 Tier 0: emitter/glue switch to rs_Z_C0 above 10000, margin ÷1.3; or a one-line a-form bridge, ÷1.64) makes the template
  mesh-bound above ≈ 4·10^4 with no new proof and makes n = 95248 mesh-fixable with local 1/128 refinement (bb: true-max ratio
  0.92 → 1.51); Gabcke's 0.127 is 12.5× below the a-form constant, not 20×. The sentences "n = 95248 beyond any mesh refinement"
  and "capped near t ≈ 10^5" hold for the template as emitted only; T is re-running the figures with the per-height provable
  margin (dated addendum to T §6.1). Tier 0 execution waits for bb's read-back and the user's word (it changes the margin for new
  bands). *T's re-run (gaps.md §6.1 addendum, md5 7979da8b; rsc0/T_tier0_check.md; COMPUTED):* mesh-floor crossing (margin stops
  binding above) 5.1·10^4 as emitted (T corrects its own earlier "≈ 10^5"), 4.1·10^4 with constant 2, 3.4·10^4 with 1.587; refusals
  at 1/64 among the first 10^5 zeros: 3 as emitted, 2 under either sharper constant (n = 18859 passes); n = 95248 true-max ratio
  0.92 → 1.20 (k = 2) → 1.51 (k = 1.587), but a 1/128-refined certificate needs an enclosure half-width hw < 1.3e−4 there, and the
  recorded hw 1.84e−4 (at 10898) gives 0.85: mesh-fixable only conditionally on the kernel's enclosure width at t ≈ 7·10^4, which is
  unmeasured (chunks end at 11004); n = 87761 is a pure mesh refusal (1/128 passes under every constant). Per-band refusal [per-band figures in this sentence SUPERSEDED: see the dated correction below; GUE-model, ×2 uncertain]
  probability at H11K height with the law's lognormal scatter (calibrated: 2.9 predicted vs 3 observed refusals): 0.51 as emitted,
  0.50 / 0.49 with the per-height provable constant (67% of the band lies below 10^4 where only the seam is proved), 0.39 / 0.29 if
  the sharper constant held at all heights; the earlier "≈ 0.22" was a sharp-threshold estimate without scatter and is superseded.
  The H11K band itself has no refusable pair under any constant (ratio 4.27 / 5.55 / 7.0). The enclosure half-width hw (≈ 1.8e−4,
  many orders of magnitude above the certificate's integer resolution 2^{−128} at cfg64; bb) is a forge-side parameter (rational bounds on log n and the phase in trig_forge.py, Ψ(p) enclosure),
  hence a fourth lever needing no Lean change; the refusal law carries it as ratio = (max|Z| − hw)/margin (contrarian, to be
  verified by RSC0; per-tier payoff table in rsc0/TIER0_SKELETON_2026-10-15.md). *RSC0 Phase 1 (dated 2026-10-15;
  rsc0/PLAN.md; bb review pending):* the proved a-form constants are 2/5 (t ≥ 10000) and 13/20 (seam), i.e. 1.5874 and
  2.5796 t^{−3/4} exactly ((2π)^{3/4} = 3.9686); the budget's inflation (0.18 vs the exact 0.0606 inside the E1 chain) is a triangle
  inequality between the linear and cubic amplitude terms, which have OPPOSITE signs on the steepest-descent line (×1.75), Mathlib's
  2/3 for the cubic Taylor coefficient 1/3 (×1.25), the weakened Gaussian and prefactor (×1.26) and rounding (×1.08): elementary, no
  new mathematics. Floors (COMPUTED): any bound of the shape 2|rsE1| cannot beat 0.303 t^{−3/4} (the architecture floor; the
  contrarian's 0.30); the exact K = 0 coefficient reproduces Gabcke's −Ψ'''(p)/(96π²) to 5 digits with max 0.121 t^{−3/4} (the endpoint value C1(0) = −0.0306 a-form; bb), so
  Gabcke's 0.127 is essentially SHARP at K = 0 and "toward the measured 0.02" is impossible at K = 0 (0.02 is the typical remainder,
  0.121 the worst case). Tier 1 targets: 3/5 t^{−3/4} at t ≥ 10000 (3.3× below 2) and 21/25 at the seam (3.1× below 13/5); payoff per
  T's law: the 1/64 template margin-bound only below t ≈ 1.2·10^4, all three refusals pass at 1/64, per-band refusal probability at [per-band figures in this sentence SUPERSEDED: see the dated correction below; GUE-model, ×2 uncertain]
  H11K height ≈ 0.07 as a sharp-threshold figure; with T's scatter-calibrated law at the per-height Tier-1 constants (21/25 below
  10^4, 3/5 above; gaps.md second §6.1 addendum, md5 8bee0d56) the H11K-type band keeps ≈ 0.12 (0.119 margin + 0.006 mesh),
  almost all from the two thirds of the band below 10^4 where the seam's 21/25 applies, against 0.517 as emitted and 0.494 under
  Tier 0; a band at 1.2·10^4 gives 0.035 (as emitted 0.240), at 5·10^4 0.018 with mesh refusals outnumbering margin ones; the
  template is mesh-bound from ≈ 10^4 upward (crossing 1.0–1.5·10^4) and margin-bound only in the seam region; no refusal among the
  first 10^5 zeros under Tier 1 at the 1/64 mesh (87761 1.92, 95248 2.06, Lehmer 7005 3.28, 5229 3.39, 18859 3.92) and no refinement
  needed there. Floor coincidence (contrarian): the architecture
  floor 0.303 for any 2|rsE1|-shaped bound equals the constant at which δ* at 10^4 meets the 1/64 mesh floor (0.30), two independent
  numbers; so pushed to its floor the present architecture reaches mesh-bound at 10^4 and not one step further, and past Tier 1 the
  lever at 10^4 is the mesh or K = 1, not the constant. T's "n = 87761 is a pure mesh refusal under every constant" referred to the
  constants then considered (13/5, 2, 1.587: its own 1/64 ratios 0.44 → 0.58 → 0.73); under 3/5 its 1/64 ratio is 1.9 (T's model:
  1.92 at hw 2.1e−4, 2.10 at the recorded hw 1.84e−4; true-max 8.2), consistent with the ledger; n = 95248 under 3/5 passes at the 1/64
  mesh itself (ratio 2.25 at the recorded hw; true max minus hw 2.64, the contrarian's ≈ 2.6), so the enclosure-width caveat is live
  only for the 1.587 and 2 tiers, not for 3/5 (T, gaps.md md5 b70037ee).
  Phase 2 (new theorems alongside the old, old statements as corollaries, under leanlock, no push/PR/registry/
  emitter change) started on that basis; its artefacts go to bb for read-back.
  *Dated correction 2026-10-15, revised on bb's second review (REVIEW_T.md / REVIEW_GATE.md; supersedes every per-band refusal
  figure in this hand-off, which stay as written above but are NOT to be quoted as point values):* the per-band refusal probabilities
  (as emitted, Tier 0, Tier 1, at any height) are GUE-model, margin-mode estimates, uncertain by about ×2 either way and NOT validated by
  the data: the law was fitted on true-max ratios, so it predicts margin-mode refusals only, while 87761 and 18859 are grid + enclosure
  refusals no model here contains (like-for-like, 2.92 or 5.52 predicted vs 1 observed margin-mode refusal); the pooled σ = 0.68
  double-counts the height trend (within-bin σ ≈ 0.43). Three robust facts replace them: (a) under the Tier-1 constant 3/5 both
  t ≈ 7·10^4 pairs pass at the 1/64 mesh iff the certificate enclosure half-width hw < ≈ 3.4e−4 (87761: 3.43e−4; 95248: 3.54e−4);
  (b) under ANY constant, Gabcke's included, n = 95248 needs hw < 4.6e−4 at 1/64 and < 5.2e−4 refined, since its true max |Z| is
  5.456e−4, below the top of T's measured RS5 hw spread (1.7–5.7e−4), so no constant alone can pass it there; (c) therefore the
  enclosure half-width at t ≈ 7·10^4 is the FIRST number to measure, before more constant work (it is a computed-side, forge-set
  quantity: trig_forge.py :82–92; emit5h.py records it at :133/:139). Recorded as an RSC0 Phase 3 control in the lead's brief to the
  Phase 3 agent (2026-10-15) and to be written into rsc0/PLAN.md by that agent. The closed record stays on 04103724; this
  paragraph supersedes figures, not the verdict.
  *Dated correction 2026-10-15 (lead; mechanism of hw, from RSC0 Phase 3b, rsc0/PLAN.md §14, CONFIRMED independently by bb on the
  committed certificates, [auditor's tree]/review_rsc0/CHECK_PHASE3B_2026-10-15.md; supersedes the mechanism stated above, at the
  "forge-side parameter … trig_forge.py" sentence and at "a computed-side, forge-set quantity: trig_forge.py :82–92"):* the enclosure
  half-width hw is NOT forge-set and trig_forge.py is not on the RS4/RS5 path (it is the ANDÚRIL first-zero forge, imported only by
  forge_band22_zeta.py). hw is set by the Lean theorem's θ ball |φ − θMain| ≤ 1/t (RS4_Eval :15–16, :35), carried through RS4.mainBox's
  separate cos and sin balls: hw = 2(|Re S| + |Im S|)/t with S = Σ_{n≤N} n^{−1/2−it} (bb: to relative 9.7e−7 on all 297 samples of
  RS5_Band_T10000_C0 and 2e−10 on T510_C0); tightening it needs a Lean change (a sharper θ bracket; true offset ≈ 1/(48t)), not a
  generator change. Measured at the two hard pairs (COMPUTED; untrusted generator, boxes by Lean #reduce): hw 2.23e−5 / 2.12e−5
  (87761) and 1.16e−5 (95248), so under 3/5 both pass at 1/64 (ratios 3.37 / 2.48 and 3.55; under 13/5 0.78 / 0.57 and 0.82, refused);
  fact (a)'s condition hw < ≈ 3.4e−4 is met with a factor 15–30, and fact (b) holds with room. "No refusal among the first 10^5 zeros
  at 1/64 under Tier 1" is COMPUTED (T's census of at-risk pairs, which assumed a larger hw, plus hw measured at the two flagged pairs),
  not a statement checked at every pair. The verdict is unaffected.
  KT55's certificate as a candidate one-line kernel fact: the Lean-like sketch in I §1.5 uses non-Mathlib
  identifiers and would need rewriting before any build (not built, user's call).
- Process (bb): pre-edit copies out/<memo>_pre_<edit>.md before every revision, standing rule.
- No next round queued; nothing starts without the user's word.
