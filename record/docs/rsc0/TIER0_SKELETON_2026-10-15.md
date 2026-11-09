# Tier 0 skeleton for the RSC0 one-pager (contrarian session, 2026-10-15; read from the repo, no edits, no builds)
Author: the Riemann contrarian session ([session id]); saved verbatim by the lead. Labelled MINE by the author;
the RSC0 agent must verify the bandOK site and the three line numbers against origin/main before quoting them. conjecture1_proved = False.

Arithmetic correction (author's own): (2 pi)^{3/4} = 3.9686, so the main theorem's exact t-constant is (2/5)(3.9686) = 1.587, not
1.585; ratios 2.6/2 = 1.30 (delta* / 1.14) and 2.6/1.587 = 1.64 (delta* / 1.28).

THE CONSTANT'S THREE SITES. (1) Emitter pre-check telperion/research/h11k/emit5h.py :127 `ok = (13*E*o < 5*lo) if pos else
(5*hi < -(13*E*o))`, E from margin_E :61-66 (E/o >= t^{-3/4} exactly, via E^4 tn^3 >= o^4 (2^tq)^3), margin records :130/:133.
(2) Kernel: RS5.bandOK in RS5_Band.lean, decided per Sample, encodes the same 13/5 test on (lo, hi, E). (3) Sign lemma: the lane
glues with RSSeam.rs_Z_C0_seam (t >= 509, 13/5); RS_Bridge.rs_Z_C0 (t >= 10000, margin 2) exists, is axiom-clean, and is unused.

TWO SUB-TIERS. (a) constant 2: new predicate bandOK2 (2*E*o < lo / hi < -(2*E*o)), new sign lemma via RS_Bridge.rs_Z_C0, new band
theorems alongside the old; emitter uses the 2-test at t >= 10000. (b) constant 159/100 (> 1.587): one numeric lemma
`(2 pi)^(3/4) <= 397/100` from `(2 pi)^3 <= (397/100)^4` (8 pi^3 = 248.05 <= 248.41, pi < 3.1416 via Real.pi_lt_d4) plus rpow
monotonicity; one bridge lemma `rs_Z_C0_alpha` = rs_Z_C0's statement with 159/100 t^{-3/4}, proved exactly as RS_B3Bound :819-823
does with 4 replaced by 397/100; predicate bandOK159 (159*E*o < 100*lo). (b) is (a) plus two short lemmas; do (b).

WHAT CHANGES / WHAT DOES NOT. New bands wholly above 10000: fewer dropped samples (T quantifies; bb: n = 95248 ratio 0.92 -> 1.51).
Straddling bands (H11K): keep 13/5 throughout, simplest, loses nothing. Existing committed certificates: untouched, still valid
proofs (looser margin remains sufficient), no re-emission, no sha or registry change. Soundness in one line: the sharper bound is
already a theorem on main for t >= 10000; the new predicate is the same inequality with a smaller proved constant.

CONTROLS FOR bb's READ-BACK. Positive knife-edge: a sample failing the 13/5 test and passing 159/100, kernel-decided under
bandOK159 and glued by rs_Z_C0_alpha. Negative: same sample with E decremented must be rejected by decide; a sample at t < 10000
must be refused by the hypothesis 10000 <= t. Regression: every existing chunk builds unchanged, AxiomGuard counts unchanged plus
the new lemmas at the standard axioms.

[Lead's governance note: Tier 0 changes the margin new bands are certified with; it is executed only on bb's read-back and the
user's word landing in the lead's session by name. Nothing here is built.]

## Addendum (contrarian, same day): the exact kernel site, line numbers against origin/main 3444b6114
The constant lives one level below bandOK. RS5_Eval.lean :114 `def PosOK (c : Cfg) (z : Cert) (E : Nat) : Prop := 13 * (E : Int) *
(c.one : Int) < 5 * z.zlo` and :117 `def NegOK ... := 5 * z.zhi < -(13 * (E : Int) * (c.one : Int))`; :140 `def sampleOK`, :154
`def bandOK` (bandOK = chain of sampleOK + ltH). The sign lemma turning the integer test into a real inequality against
RSSeam.rs_Z_C0_seam's (13/5) t^{-3/4} is RS5_Z.lean :100-104 (`13 * E * c.one < 5 * z.zlo` cast to R, then
`(5 * z.zlo - 13 * E * 2^P) / (5 * (2^P)^2)`). Complete Tier 0 Lean delta: in RS5_Eval, PosOK159/NegOK159 (`159 * E * one < 100 *
zlo`, `100 * zhi < -(159 * E * one)`), sampleOK159, bandOK159, kept beside the old; in RS5_Z, the sign-lemma variant with hypothesis
10000 <= t invoking rs_Z_C0_alpha (159/100 t^{-3/4}) instead of the seam; in RS_Bridge (or a new RS_BridgeAlpha), rs_Z_C0_alpha from
rs_remainder_C0_alpha plus `(2 pi)^(3/4) <= 397/100`; in RS5_Band, band_sound159 etc. as copies over the new predicate; emitter :127
switched at t >= 10000. Four Lean sites in three files plus two lemmas, no change to any existing definition. [Author's labels: MINE,
read from the repo; the RSC0 agent verifies before quoting.]

[Lead's note, after bb's read-back of the facts (origin/main 7e8b70fbc): bb's grep does not find "RS5.bandOK in RS5_Band.lean"; bb
locates the 13/5 checks PosOK/NegOK in RS5_Z.lean, while the contrarian's addendum places them in RS5_Eval.lean :114/:117 with
bandOK at :154. The RSC0 agent must resolve which file holds the definitions versus their uses before quoting either. bb confirms
RS_Bridge.rs_Z_C0 at :46 has no user outside RS_Bridge.lean, and endorses the read-back controls listed above.]

## Additions after T's validation (contrarian, same day; COMPUTED; T's calibrated-scatter figures supersede where they exist)
1. Payoff in the unit the user decides on: per-band refusal probability (3540-zero band, GUE small-gap CDF (pi^2/9) s^3, sharp
   threshold, delta* = 0.053 (t/1e4)^{-3/8} sqrt(const/2.6)):
   tier / height:                  1e4     1.2e4   5e4
   as emitted (13/5)               0.44    0.38    0.09     (T with scatter: 0.51 at H11K height)
   tier 0 (1.587, t >= 1e4 only)   0.24    0.20    0.04     (only the part of a band above 1e4 benefits; H11K is 67% below 1e4)
   tier 1 (~0.5)                   0.05    0.04    0.008
   tier 2 (Gabcke 0.127)           0.006   0.005   0.001
   mesh-floor refusal without local refinement: 0.024 / 0.025 / 0.042 (from tier 1 on the mesh refuses more bands than the margin
   unless refinement is in place: co-requisite). Clarification of the earlier "1 in 4": that was P(min gap < 0.042), Lehmer grade;
   the template's own threshold at 1e4 is 0.053, hence the as-emitted ~0.5; T's 0.51 and the sharp 0.44 agree once accounted for.
2. The enclosure half-width hw ~ 1.8e-4 (which makes "mesh-fixable" at n = 95248 conditional) is a FOURTH LEVER, not only a
   prerequisite: it is many orders of magnitude above the certificate's integer resolution (bb: the box integers are scaled by o² = 2^128 at cfg64, so the resolution in Z units is 2^-128 ≈ 3e-39; the author's '~1000x the 2^-64 resolution' does not reproduce), so it is not the kernel's arithmetic but the width
   of the RS4 certificate's interval enclosure of Z, set by the trig forge's rational bounds on log n and the phase (trig_forge.py's
   "1.5x margin, dyadic-rounded up") and the Psi(p) enclosure: a COMPUTED-side parameter. Tighter rational bounds at the close pair
   shrink hw with no Lean change (the kernel decides the same inequalities on larger integers). So the Tier 0 prerequisite reads
   "measure hw at t ~ 7e4 AND identify what sets it; if forge-set, tighten locally at close pairs", and the refusal law carries hw as
   its third term: ratio = (max|Z| - hw) / margin. [To be verified by the RSC0 agent against trig_forge.py and the RS4 certificate format.]

[Resolution (bb, origin/main): the PosOK/NegOK DEFINITIONS are in RS5_Eval.lean (def PosOK :114 `13 * E * one < 5 * zlo`, def NegOK
:117, def sampleOK :140, def bandOK :154); RS5_Z.lean :98 and :111 are the sign lemmas taking PosOK/NegOK as hypotheses (uses), with
the cast at :100–104. The contrarian's addendum is right; its first message named RS5_Band.lean wrongly; bb's grep pointed at the
uses. Not verified locally by bb: the Mathlib name Real.pi_lt_d4; the arithmetic needs a bound at least as good as π < 3.1416, since
π < 3.15 would NOT suffice (8·3.15³ = 250.05 > 3.97⁴ = 248.41); the RSC0 agent confirms the lemma name at build.]
