# AUDIT: the RH-approaches survey against the record (2026-11-04)

AI audit (auditor agent), NOT an operator read-back. Read-only: no code, Lean or git was run; the only file written is this one.
conjecture1_proved = False. Nothing here is progress on RH.

**Object.** survey.json **4521cf2ef5f9837fa2d4d71e8a06ecff** (compiled 2026-11-02; 59 entries, 10 families, 24 positive results,
20 open items), with s1.md and s2_*.md in the lead's scratch directory. bb's own spot-check is dq1/REVIEW_SURVEY.md (11-02). Per
dq1/REVIEW_M1_S27.md:17 the published doc (rev 21) already carries bb's three label fixes and "the survey is CLOSED"; the
scratch directory json/md are the pre-fix copy. Everything below is measured against the json/md, with the rev-21 fixes credited where
bb records them.

**Trees walked:** the internal tree (memos, gates, PLAN, REVIEW, RELEASE files; 108 top-level dirs), [Arda checkout], [local path] auditor's tree,
MEMORY.md and every memory file under "Pure-Math" (plus the RH-named project_/reference_ files not in that index section).

## 0. Counts

- **Omissions:** 9 (3 bear on the RH map; 6 adjacent or tooling). §1.
- **Stale or wrong rows:** 14 (1 wrong number in a positive-results row; 3 label drops already fixed in doc rev 21; 10 rows or
  open items superseded by 11-02..11-04 work or by earlier record). §2.
- **Threads completed or advanced after 2 November:** 11 rows. §3.
- **Named obstructions:** 10 in CORE.md; kill tests KT1–KT76 numbered, 4 draft KTs unnumbered. §4.
- **Parked items (add-on):** 5 re-examined; re-open NO for all five (3 desk updates, 2 complete); 3 engine barriers/controls
  uncovered by any current kill test (Weng control+/counterfeit-lift, residue degeneration, B24/S40 lemmas). §5.

## 1. Completeness: what is missing from the survey

**O1 (RH map). NIP-1, non-invariant positivity (11-03/04).** Not in the survey (post-dates it). Theorem N1 (nip1/SCOPE.md:245)
proves a state-type sign source on window L exists iff the window Weil form is PSD; "escape (2) in state form is the (Precision)
obstruction" (SCOPE.md:27–28); gate default NO (SCOPE.md:31). bb: conclusion STANDS, proof repaired (REVIEW_NIP1_N1.md:15; Add.1
PASS per memory project_nip1_bb_review.md:94). Must be added as a row (family: Connes/NCG or synthesis).

**O2 (RH map). HAR-1, Haran's arithmetic surface (11-03/04).** Not in the survey. H0: Haran's only surface pairing (0911.3522
(8.7.7)) is Weil's form by definition (H0_memo.md §8, "KT-HAR1 item 5"); H1: T3 NOT FOUND, T1 PARTIAL (H1_memo.md:8, :19),
recommendation gate default NO (:314). No H2 gate file yet.

**O3 (RH map). DHZ-1 build (11-02..11-04).** The survey's q78-dhz1 row says "DHZ-1 never left plans-only" (entries: q78-dhz1,
obstruction field). On the record all ten tracks are DONE and the frozen tree is ACCEPTED by both kernels (dhz1/progress.md:56–57;
X4/REPLAY_X4.md:49). Treated as stale in §2 (S4); listed here because the survey has no row for the built object (a kernel-checked
off-line zero of the EP5 fake, which turns KT12's calibration object into a theorem).

**O4 (adjacent). The closure-shape synthesis (10-11),** project_rh_closure_shape.md. bb's optional addition (REVIEW_SURVEY.md:74);
confirmed: the memory file is a pointer on the prime-free row only, and "closure shape" has no row or reductions entry.

**O5 (adjacent). External-claims audits other than Zhang.** external/SURVEY_zenodo_rh_blur_2026-10-15.md (Arneth's 54-paper PIHR-RH
series read as the WALL-2/3 lower-bound wall, :7, :33–40; Perišić), external/cathedral, external/berzai_dh (DH cross-check), and
papers/2610.00200/REPLAY_REPORT.md (Axiom/Cureton–Thorner 31/32: proof replays under both kernels; the shipped
Challenge/Solution pair FAILS Comparator on an instance path, :9–13). The survey carries only the Zhang audit and WALL-6's
Shaughnessy/Cathedral line. One "external claims audited" row under the calibration family would cover them.

**O6 (adjacent). zeta-23-lean / Palomar mining** (reference_palomar_zeta23_telperion.md; PRs #326/#327): bb's second optional
addition (REVIEW_SURVEY.md:77). Tooling plus an external positive-proportion result that is "blind to RH by construction".

**O7 (adjacent). P547 / Wednesday Day-1 sieve probe (10-28),** wed1/P547/P547.md: "No band below 548 certifies" (:67), arm (iv)
sub-octave rows "candidate, pending S5", EXPLORATORY, not frozen (:14, :182). The cmp1-3-kc1 row records "q < 540 TABLED" but not
this probe or its status.

**O8 (adjacent, planned-only). STP-1 "adelic Stepanov"** (next_rounds/PLANS_3_4_5.md:8, Round 3, PLANS ONLY, never run) and
GEN-H Theorem A (next_rounds/genh/THEOREM_A.md, the 10-23 paper-only ancestor of EHC-1, with the LemmaLab credit correction
:169–175). Neither has a row; the survey should say STP-1 was planned and superseded by M1 §8 (M1′ in characteristic one).

**O9 (tooling). Telperion rest / Speiser box probe / h11000 governance** (telperion_rest/STATUS.md; the auditor's tree/review_speiser;
governance/h11000). Engineering; a sentence in the calibration-zoo row suffices.

Checked and NOT missing: every the internal tree round directory (A, B, C, anduril, bridge, ce1, chung331, cmp1-3, cn1, contrarian, cx1,
dq1, ehc1, elem, ff1, hcn, hodge1, kc1, kf1, lefschetz, lv1, ly1, mori, mq1, next, obstruction, par1, q78, qc1, rec1, rsc0, scale1,
search2, synthesis, tagteam, thmN_gap, twoleg, wall1–9, ww1) maps to a survey row; [Arda checkout] gates 0–12 and followups
(OpenAI 7/8 dissection, Liu rebuild, solution shape, critical view) are covered by the phase0 / oai-method / liu-mori /
gate0-solution-shape / assessment rows; [local path] auditor's tree review_* dirs are bb/e9 review trails, not threads.

## 2. Stale or wrong rows

**S1 (wrong number; positive_results[2] and s1.md).** "Lambda <= 0.2811856". The exact composed bound is
(1867057 − 10888√921)/5464818 = 0.28118560838… > 0.2811856; the kernel-checked lemmas are `dbn_real_zeros_ge_2811857` and
`dbn_real_zeros_ge_2811856084` (REVIEW_SURVEY.md:22–28; project_liu_qrh_improvement.md:58). Fixed in doc rev 21
(REVIEW_M1_S27.md:14–17); still wrong in survey.json and s1.md. The same truncation appears in entries liu-mori and phase0.

**S2 (label; positive_results[13]).** LV-1 "VERIFIED (kernel-checked, not refereed)" drops the gate's "with an extraordinary-claim
caveat" (lv1/gates/gate0.md l.10 per REVIEW_SURVEY.md:30–32). Fixed in rev 21.

**S3 (label; positive_results[23]).** Structural lemmas "PROVED (paper, bb-reviewed)" omits trust class T3 (REVIEW_SURVEY.md:34–36).
Fixed in rev 21.

**S4 (stale verdict; entry q78-dhz1, outcome "Parked"; open item 19).** "DHZ-1 never left plans-only." Record: KT-DHZ1 v2 approved
by the user 11-02 (DHZ1_SCOPE.md:7–9); F0 PASS (REVIEW_DHZ1_F0.md:74); tracks A, G, B, V1, V2, Z, X1, X2, X3, X4 DONE 11-02..11-04
(progress.md:43–57); 22/22 theorems with standard axioms; lake-free Comparator ACCEPT by Lean kernel and nanoda 37cb87b7, three
must-reject controls REJECTED (REPLAY_X4.md:49–51). Owed: bb close review (KT item 6), user read-back, KT number. Outcome should
read "Positive result (calibration): kernel-checked off-line zero of EP5; bb close review pending".

**S5 (stale; entry rec1, outcome "Parked"; open item 18).** "N = 3500 production run IN PROGRESS." Record: bb CONFIRMED range (3)
at N = 3500 (rec1/REVIEW_REC1_P35.md:6, 11-03); paper finalised (Add.1); PUBLISHED as boundaries-of-class v2.0.0 entry 6, Zenodo
10.5281/zenodo.23924566 (RELEASE_2026-11-03.md:18), then v2.0.1 (reference fixes only, 23932214;
ehc1/REVIEW_PUBLIC_RECORD_BOC_v2.0.1.md). Public-record check PASS (REVIEW_PUBLIC_RECORD_BOC_v2.0.0.md). Headline: 50,299,869 fields
with h ≤ 3500 under (K), max |D| = 3,495,584,467 at h = 3477.

**S6 (wrong numbers + stale; entry ehc1-h1000 and positive_results[16]).** The survey states "h >= (9/50) sqrt d/log d and
h <= (6/5) sqrt d log d for d >= 2981" and "constants c1 = 9/50, c2 = 6/5". Those are the v1 statements. The counted run of
10-25 was already on BoundaryV2 fc55db12 with 28 statements (COUNTED1_RESULT.md:7–9), and the published entry 5 proves
(L′) h ≥ (1/3)√d/log d for d ≥ 2981, (P′) h ≥ d^{7/16}/17 for d ≥ 1000, (U′) h ≤ (1/π)√d(log d + 7/6), ten thresholds and
d ≥ 2^40 ⇒ h ≥ 17,450 (ehc1/README_draft.md:22–41). The paper itself says "The first version proved h ≤ (6/5)√d log d … superseded
by (U′)" (ehc1/paper/paper_pre_bbAdd1_fb17854f.tex:383). Also stale: "Not published (repo not created)". Record: published 11-03
as entry 5 of boundaries-of-class v2.0.0 (RELEASE_2026-11-03.md:9–18); bb's own fresh-build replay PASS under both kernels
(REVIEW_EHC1_RELEASE5.md:40).

**S7 (stale; entry lambda-chi, obstruction field; positive_results[19] "Z3-U … not published"; open item 16).** "Unconditional
all-conductor < 9/32 still has a middle range (wave-6 W2)" and "middle range between ~4e5 and 9.5e6". Record: W2M showed the
m ≤ 4·10^5 range is ALSO uncovered, because barrier (B) "is not verified for any character" (Z3/W2M_memo.md:31); W2B3-U then
certified Λ_χ < 9/32 for odd m ≥ 1.65·10^6 (≤ 0.2807226) and even m ≥ 3.7·10^6 (≤ 0.2808812), Arb class, T3 + FGMPS
(Z3/W2B3_memo.md:26–31); bb PASS after fix F1 (REVIEW_W2B3.md:23), ledgers re-issued (:53); PUBLISHED as real-dirichlet-dbn-lean
v2.1.0, Zenodo 10.5281/zenodo.23931764 (RELEASE_2026-11-03.md:27; pub_lambda_chi/REVIEW_PUBLIC_RECORD_v2.1.0.md PASS). Z3-U is
superseded, and the uncovered set is now ≈ 1.7·10^6 characters below the walls (W2B3_memo.md:30–32).

**S8 (stale; entry dq1-w1-visibility, obstruction field; open item 3).** "repair gives L_eff ~ eta^-1 (log gamma)^{3/2} loglog gamma".
W1C corrected the cluster exponent to 2 (W1/W1C_memo.md §0.4) and bb withdrew the 3/2: "I withdraw the (log γ₀)^{3/2} exponent of my
§12 repair" (REVIEW_W1C.md:18; W1C_memo.md:96). Also new: Theorem A with explicit constants ηL ≥ max{2, ½ log(4.7 log(γ₀/2π) + 33.1)}
(PROVED, bb R1 applied), W1-B1 CLOSED (30/30 CERTIFIED), and the certified 1.75 rung excludes nothing (W1C_memo.md:22).

**S9 (stale; entry dq1-m1-sign-source, obstruction field; open items 1, 13, 14).** The row stops at §26. §27–§30 (11-02, each bb
PASS) changed the open list: Bost–Connes β = ½ NEGATIVE, any σ-invariant positive functional gives a block-diagonal Gram, so a
state-type sign source must be non-invariant (M1/memo.md:939–981); Lemma S step 2 DONE, toric and ζ-blind: "The survey's
decidability item 2 is DONE" (:1017); escape 3 (non-Cartier theory on X_p) CLOSED (:1028–1062); theta-type sections on the toric
skeleton CLOSED, "Escape (1) survives only for a NON-TORIC theta-type ARITHMETIC SURFACE … No such construction is known"
(:1063–1108). Open item 1's "one live route: type-II crossed-product sections" is closed at {2,3} (§26) and |J| ≥ 3 "expected"
(REVIEW_M1_S29.md (c)); open item 13 (independent KMS-type construction of B) is closed by Lemma 27.1 and then by NIP-1 Theorem N1;
open item 14 (Lemma S step 2) is done.

**S10 (superseded claim; entry prime-free-kwin-windows, obstruction field).** "rungs below L ~ 1.86 cannot separate zeta from DH
(kwin2 decision :26-28)". L186 §2 records that this figure comes from gate0's modulated class and is superseded: the certified DH
crossing is L*_DH = 1.75 (ww1/W1/crossings.md), Y1 §13 certified ζ positive on the full class at 1.75 with DH refused, so "the
DH-discriminating rung is already reached, and KWin2's '1.86' is not a threshold for separation" (Y1/L186/L186_memo.md:76).

**S11 (stale; open item 15).** "next rung L ~ 1.86 an order of magnitude more cost". L186: DH refused at 1.86 CERTIFIED (Rayleigh
−0.0551 even / −0.0942 odd; L186_memo.md:19; REVIEW_L186.md (b)); the ζ-side rung costs 150 CPU-h as built, 55–65 optimised, with a
block-column memory split required, and an L = 1.81 fallback at 17–19 CPU-h; the run is the user's decision (REVIEW_L186.md (d)).
A Kaiser–Bessel ₀F₁ precision defect was found and fixed in the L186 copy; "The 1.75 certificate is UNAFFECTED" (REVIEW_L186.md:12).

**S12 (stale; entry cmp1-3-kc1 and positive_results[15]).** "Zenodo draft 23690870 (v1.4.0, publish = user)". The public version
list of the concept 23550257 now shows v1.4.0 = 23690870 as a published version among seven (REVIEW_PUBLIC_RECORD_BOC_v2.0.0.md:21),
and the repo was renamed to boundaries-of-class on 11-02 (project_boundaries_of_class_repo.md:33–36).

**S13 (stale; open item 18).** "Releases awaiting the user: X1 window certificates (internal), REC-1 h <= 3500 (run in progress),
EHC-1 paper/repo, CMP-3 v1.4.0 publish, Hexagon moderation". Three of five are done (S5, S6, S12). Remaining: X1 internal by the
user's decision; Hexagon 2610.00714 moderation status not on the record read here.

**S14 (stale; open item 4 "Precision face" and open item 5 "Sign source over Spec Z").** Both now have decidable first tests on
record: NIP-1 Theorem N1 reduces every state-type sign source to window positivity, i.e. (Precision) (SCOPE.md:27–28, :253–263), and
HAR-1 is the first test of the surviving geometric escape (har1/PLAN.md "Why this, why now"), interim NOT FOUND / PARTIAL.

Minor: entry core-kt-index says KT1–KT76; four draft kill tests now exist unnumbered (KT-DHZ1 v2 user-approved 11-02, DHZ1_SCOPE.md:7;
KT-NIP1 v1, nip1/SCOPE.md §5; KT-HAR1 v2.1 bb PASS, har1/PLAN.md "Kill test"; KT_REC1_v2 in force 11-01). CORE.md v16.2 and
KT_INDEX v.12.2 are both dated 11-01 and have not been bumped.

## 3. Since the survey (after 2 November)

| Thread | Tried | Result | Outcome class | bb status | Record | RH-relevant? |
|---|---|---|---|---|---|---|
| **M1 §27–§30** (11-02) | Close the last sign-source escapes: Bost–Connes β = ½ state; Lemma S step 2 (twisted/compactified orbit); non-Cartier theory on X_p; theta-type (BPS toric) sections | §27: σ-invariant positivity gives block-diagonal Grams, state-type source must be non-invariant (Lemma 27.1 PROVED); §28: single orbit is toric, B = mixed area, ζ-blind (Lemma 28.1); §29: X_p pairings are numerically degenerate, posited, or ζ-blind (periodised K_W has dense W_q masses); §30: toric theta-type closed (canonical 0 / archimedean-only / posited / rational-fan clash); survivor = a NON-TORIC arithmetic surface with forced heights at infinitely many places | Located, open (two escapes: non-toric surface → HAR-1; non-invariant positivity → NIP-1) | REVIEW_M1_S27 c05130ca PASS (R1, R2 applied); S28 2d9f3009 PASS; S29 3076606c PASS (R1, R2); S30 063728c4 PASS (R1 n³ vs n²; (e) finitely many places, (f) fan finiteness) | dq1/M1/memo.md:939–1108; dq1/REVIEW_M1_S27..S30.md | RH-relevant (sign-source map) |
| **W1C** (11-02/03) | Explicit constants for the visibility-length law; Arb-certify W1's 30-entry table; cluster law | Theorem A PROVED: ηL ≥ max{2, ½ log(4.7 log(γ₀/2π) + 33.1)} (isolated case); A′ far-field version PROVED (S_far the only extra input); W1-B1 CLOSED (30/30 CERTIFIED at 1.005 L, refused at 1.000 L); cluster exponent corrected to η⁻¹(log γ₀)² log log γ₀ (SKETCH), bb's 3/2 withdrawn; the certified 1.75 rung excludes nothing (needs L ≥ 5.07 at γ₀ = 3·10¹²) | Located, open (cluster law SKETCH; S_far needs a near-line/density split, bb R2) | REVIEW_W1C aee8db6e PASS with R1 (constants rounded outward) | dq1/W1/W1C_memo.md; dq1/REVIEW_W1C.md | RH-relevant (quantitative Weil criterion; exchange rate, not an exclusion tool) |
| **W2M** (11-02) | Cost the Λ_χ middle range; test per-character barrier (B) | Uncovered set 9,270,900 characters (m ≤ 4·10⁵ included, (B) verified for no character); per-character route ≥ 3·10⁶ CPU-h (no run); H-B Thm 12 on the uniform route identified as the one lever | Positive result (assessment) | not separately reviewed; folded into W2B3 | dq1/Z3/W2M_memo.md | Adjacent (Λ_χ, not GRH) |
| **W2B3** (11-02/03) | H-B Theorem 12 derivative kernel on the uniform route; new G certifier + Bernstein Φ certificates; 39 slab covers per parity | Theorem W2B3-U: Λ_χ ≤ 0.2807226 (odd m ≥ 1.65·10⁶), ≤ 0.2808812 (even m ≥ 3.7·10⁶), unconditional, Arb class (T3 + FGMPS); 0.75 decades past Z3-U, ≈ 1 decade past published U2 | Positive result; PUBLISHED real-dirichlet-dbn-lean v2.1.0, Zenodo 10.5281/zenodo.23931764 (11-03) | REVIEW_W2B3 63c7497a PASS after F1 (bound-direction bug in the G1 accumulator, ledgers re-issued, numbers stand); Add.1 9355f2db RESOLVED; Add.2 e195ebaa erratum; pre-release 36b654f8 PASS; public record PASS | dq1/Z3/W2B3_memo.md; dq1/REVIEW_W2B3.md; pub_lambda_chi/V210_REPORT.md; RELEASE_2026-11-03.md:22–27 | Adjacent |
| **L186** (11-02/03) | Design and cost the full-class zero-free rung at L = 1.86; DH twin | DH refused at 1.86 CERTIFIED and robust (−0.0551 / −0.0942, head radius 2.7e-64); ζ rung design N_cut 25,456, 832 bits, expected floor ≈ 2e-211 (COMPUTED); 150 CPU-h as built / 55–65 optimised; memory split required; L = 1.81 fallback 17–19 CPU-h; y1_kb ₀F₁ precision defect found and fixed in the copy, 1.75 unaffected | Positive result (calibration); ζ-side run = user decision (lead recommends none) | REVIEW_L186 29def0ed PASS: precision not soundness; REVIEW_Y1_L175 stands; port fix + R-prec guard before any run with T♯+T ≳ 9000 | dq1/Y1/L186/L186_memo.md; dq1/REVIEW_L186.md | Adjacent (a rung is a finite fragment of POS) |
| **DHZ-1** (11-02..11-04) | Lean proof of an off-line zero of EP5 = ζ·L(χ₋₂₀) + L(χ₋₄)L(χ₅) in the class ZetaLikeNoEP (ζ admitted; FE PROVED; no Euler product), by contraction + Hurwitz Euler–Maclaurin | 22/22 F0 theorems proved, standard axioms: F_offline_zero in (0.9328, 0.9331) × (15.668, 15.669), unique; barrier (the class is not RH-true); closure-walk audit PASS; nine negative controls PASS; lake-free Comparator ACCEPT by Lean kernel and nanoda 37cb87b7; ctl_skip / ctl_sorry / ctl_tamper REJECTED; not sandboxed on macOS | Positive result (calibration: the zoo barrier for EP5 is now a theorem relative to the class); owed bb close review, user read-back, KT number | REVIEW_DHZ1_SCOPE 078ded9c (U1–U4); REVIEW_DHZ1_F0 9838c5d5 PASS; close review NOT YET done | dhz1/progress.md:34–57; dhz1/X4/REPLAY_X4.md; dhz1/DHZ1_NOTES.md | Adjacent (a zero of a function that is not ζ); strengthens the calibration rule |
| **NIP-1** (11-03/04) | Survey every non-invariant positivity attached to ζ; decidable tests T1–T3 | Theorem N1 (PROVED, Lemma K self-contained Krein): state-type sign source on window L ⇔ window Weil positivity at L; content = a convex set of representing measures; "non-invariance buys nothing"; de Branges (3.1)/(3.3) FALSE for ζ (T2, Arb-CERTIFIED Conrey–Li witness, new closed row); Prop N3 (T3): NB-type families have the floor √(2β₀−1)/|ρ₀|, DH floor 0.0091655 CERTIFIED with its simple off-line zero; classes (A), (B), (C) all closed; Connes's global reduction remains located (RH content = Beurling outerness) | Closed, negative for escape (2) in state form (= Precision); Connes global family stays Located, open | REVIEW_NIP1_N1 9f5f0bce (NOT YET, R1–R5) → Add.1 PASS; REVIEW_NIP1_T2 PASS CERTIFIED; REVIEW_NIP1_T3 48831a26 PASS; KT-NIP1 v1 draft unnumbered | nip1/SCOPE.md; nip1/T2/MEMO.md; nip1/T3/MEMO.md; nip1/REVIEW_NIP1_*.md | RH-relevant (obstruction map) |
| **HAR-1** (11-03/04) | Haran's Z ⊗_F Z (CPrep) as the first decidable test of escape (1): read at source (H0); T3 FF calibration, T1 points over (p,q) (H1) | H0: non-collapse PROVED at source only for N ⊗_F N; the only surface pairing (8.7.7) is Weil's form by definition (KT1 posited); no divisors, Δ², or p-adic content. H1: Theorem A, the sum over F(F_q) is exactly C × C (no excess); over Haran's base F[F_q^*] the excess is NOT FOUND; dichotomy: KT items 2 and 3 cannot both be met; T1 fibre over (p,q) EMPTY when 2 ∈ {p,q}, otherwise NOT FOUND; T2/T4 not run | Located, open → recommended gate default NO (H2 synthesis not yet written) | REVIEW_KT_HAR1 8eea436b (K1–K6, E1–E3), Add.1, Add.2 PASS (KT-HAR1 v2.1 fit to run); H1 memo not yet reviewed | har1/PLAN.md; har1/H0/H0_memo.md; har1/H1/H1_memo.md; har1/REVIEW_KT_HAR1.md | RH-relevant (sign-source map) |
| **REC-1** (11-02/03) | Range (3) at N = 3500; paper; release as entry 6 | 920,101 / 12,528 / 5 step-(iii) certified, 0 leftover, tiling exact; classification complete under (K): 50,299,869 fields, max 3,495,584,467 (h = 3477); PUBLISHED boundaries-of-class v2.0.0 (Zenodo 23924566) with the 50M-line list (sha256 cedfb7c4…) and v2.0.1 (23932214, references only) | Positive result; PUBLISHED | REVIEW_REC1_PAPER (NOT YET R1–R4 → finalised, Add.1 PASS); REVIEW_REC1_P35 CONFIRMED (own re-run byte-identical); public record PASS v2.0.0 and v2.0.1 | rec1/REVIEW_REC1_P35.md; rec1/release6/REPORT.md; RELEASE_2026-11-03.md | Adjacent |
| **EHC-1 entry 5** (11-02/03) | Release the two-sided bounds (BoundaryV2, 28 statements) as entry 5 | (L′) h ≥ (1/3)√d/log d (d ≥ 2981); (P′) h ≥ d^{7/16}/17; (U′) h ≤ (1/π)√d(log d + 7/6); thresholds; d ≥ 2⁴⁰ ⇒ h ≥ 17,450; fresh clone build + Comparator PASS; PUBLISHED v2.0.0 | Positive result; PUBLISHED | REVIEW_EHC1_PAPER (NOT YET → fixed); REVIEW_EHC1_RELEASE5 PASS + Add.1 bb's own fresh-build replay PASS; public record PASS | ehc1/README_draft.md; ehc1/REVIEW_EHC1_RELEASE5.md; ehc1/REVIEW_PUBLIC_RECORD_BOC_v2.0.*.md | Adjacent |
| **Tao-thread comment draft** (11-03/04) | Draft a comment announcing entries 5 and 6 | Draft only; public step = user (feedback_tao_blog_only_if_beat_331 applies to the 331 question, not to these) | Governance | n/a | blog/tao_comment_boundaries_of_class_draft.md | Adjacent |

## 4. The obstruction map

**Named obstructions, CORE.md v2026-11-01.16.2 (file:line):** the core paragraph P* (CORE.md:8–36); closure rule (:38–44);
(W) lower bound on near-coincidences (:48–49); Alternative Hypothesis (:50–52); Deuring–Heilbronn direction (:53); Two scales (:54);
Theorem A / lattice support, finite rank (:55–57); Pole budget of D-arith gap (a) (:58–61); (Precision) (:63–65); (Sign source over Z)
(:66–68); (Phase) (:69–70); (Reach) (:71–73); SYNTHESIS "one gap" kept outside the list (:75–76).

**Kill tests, KT_INDEX.md v.12.2:** KT1–KT13 obstruction paper (:128–140); KT14–KT19 WALL-2 (:141–146); KT20–KT25 WALL-3 (:147–152);
KT26–KT29 WALL-4 (:153–156); KT30–KT37 WALL-5 (:157–164); KT38–KT52 WALL-6 (:165–179); KT53–KT57 WALL-7 (:180–184); KT58 Dedekind
instance (:185); KT59–KT61 WALL-8 (:186–188); KT62–KT64 WALL-9 (:189–191); KT65–KT72 FF-1, WW-1, QC-1, CX-1, KF-1, LV-1, MQ-1, CE-1
(:192–199); KT73 KT-SYN (:200); KT74 Kronecker–Hurwitz twist invariance, KT75 unitary axis = Euler edge, KT76 KT-LF location-free
eigenvector test (:201–203). Unnumbered drafts since: KT-DHZ1 v2 (user-approved), KT-NIP1 v1, KT-HAR1 v2.1 (bb PASS), KT_REC1_v2.

**The current frontier (what a proof must still supply, given everything closed):**

1. One positive-definite arithmetic form, positive on EVERY window, with a ζ-specific step named at degree 1 (Γ_ℝ, Λ_F = Λ, a(n) ≡ 1, conductor 1; KT53/KT73), failing each zoo fake at its broken axiom (CORE.md:40–44).
2. State-type sources are exhausted: by NIP-1 Theorem N1 any positive functional reproducing Weil on a window exists iff that window is already positive, so "non-invariant positivity" is the (Precision) obstruction (CORE.md:63–65) in a C*-coat; de Branges's conditions are false for ζ; NB/Burnol/Hankel families are zero-detectors with the floor √(2β₀−1)/|ρ₀| (KT39, KT63).
3. Geometric sources are reduced to one shape: a non-toric arithmetic SURFACE over Spec ℤ whose section modules grow in rank (n² term) and whose height pairing is FORCED at infinitely many places (M1 §30 + bb (e),(f)); toric, char-one, crossed-product ({2,3}), NC-torus and KMS routes are closed; Haran's surface, the one literature candidate, has only a posited (8.7.7) pairing and NOT FOUND excess (HAR-1 H1, gate default NO pending H2).
4. Connes's global reduction stays the only derived family-with-limit; finite S closes at 2L = log q (M1 Thm 20.4) and the global limit's RH content is Nyman–Beurling outerness (M1 §23), a reformulation.
5. Window certificates (zero-free full class to L = 1.75; DH refused at 1.75 and 1.86) are calibration, not exclusion: W1C shows any exclusion of an off-line zero above the verified height needs L ≥ 5.07 (isolated) and the cluster clause needs L ≥ ¼ log(γ/2π); Y1's cost law is doubly exponential in L.
6. The analytic faces are unchanged: (W)/AH (no lower bound on near-coincidences; statistics cannot exclude AH), (Phase) (MQ-1), (Reach) (CE-1 region B), two scales, and the degree-1 calibration set empty by theorem (CORE.md:18–20).
7. Adjacent closures since 11-02 (Λ_χ walls 1.65·10⁶ / 3.7·10⁶, h ≤ 3500, the two-sided class-number bounds, the kernel-checked EP5 off-line zero) add calibration and published records but do not move any item above.
8. Net: the frontier is the sign-source construction in item 3, or an inductive window step at ζ's margin (Precision); no round since SYN-1 has produced a mechanism that passes a kill test and the calibration set. conjecture1_proved = False.

## 5. Parked items (add-on, 2026-11-04): re-examination of the survey's four parked/held approaches

Sources read for this section: [local engine dir]/{hodge,hodge2,hodge3}/SYNTHESIS_WAVE*.md, efw/SUMMARY.md, frob/SYNTHESIS.md,
hengine/LEDGER_HISTORY.md (the "After wave 8" fold, :899–1048), hengine/PEER_VERDICTS.md, hengine/wave4..w8 REPORTS, ledger_w8.json
(157 tried keys), memory project_hodge_engine.md; par1/gates/gate0.md; q78/Q78_SCOPE.md, q78/progress.md, q78/A/WHY_7_8.md,
q78/B/REVIEW_E_B_PROTOCOL.md, q78/G/G_CLOSE.md, memory project_q78_bb_review.md; and §3 above for REC-1 and DHZ-1.

### 5.1 Hodge-index engine, waves 1–8 (2026-09-24..09-30)

**Scope correction.** The survey row says "waves 1–6"; the record holds eight waves (ledger_w8.json; LEDGER_HISTORY.md:899 "After
wave 8"), 157 tried keys, "tally 45/45 dead or non-mechanisms across waves 1-8" (LEDGER_HISTORY.md:3). Trust: PEER_VERDICTS.md
(a different session, [owner]-95) covers waves 4–5 only; "every w6/w7 grade is same-session" (project_hodge_engine.md), and
"every w8 grade is same-session or below" (LEDGER_HISTORY.md:3). Barriers B31–B32 never received a different-session skeptic.

**Mechanisms tried, by wave (names as recorded).**
- Wave 1: arakelov (Hecke Castelnuovo–Severi), squareroot (Bochner/log-cosh), amplify (tensor powers / Theorem A cone), flow
  (Krein/de Branges scale flow), reflection (Lee–Yang / Bost–Connes) — all dead (hodge/SYNTHESIS_WAVE1.md §1); left LEB, SB,
  Theorem A, the weight identity, the Markov form, and Conjecture EFW (§2–3).
- Wave 2: li (diagonal and Gram–Li), mobius (Halász/Matomäki–Radziwiłł; mollified Nyman–Beurling), dfi (family amplification),
  local (PSHR scalar gluing; Carathéodory–Toeplitz purity LP), jensen (GORZ) — all dead in three classes: linear/asymptotic,
  circular, lossy splitting (hodge2/SYNTHESIS_WAVE2.md §1); proposed KS-PSHR SDP and EFW-KS.
- Wave 3: converse (twisted-FE family), mollifier, sonine (S-adelic Sonine/Toeplitz), randomeuler (typicality), thetapf (total
  positivity of the theta kernel) — all dead; produced the RCI reformulation (RCI for all x ⇔ RH + GRH, hodge3/SYNTHESIS_WAVE3.md §3).
- EFW lane: "EFW … isolates no new positivity mechanism. The Hodge-index gap therefore moves entirely to 'why is the unique survivor
  positive', which is RH for zeta_K itself" (efw/SUMMARY.md:185).
- Wave 4: rci_gap_q20, odlyzko_unconditional_rci, class_group_amgm_defect, hodge_signature_barrier, ks_pshr_sdp (wave4_REPORTS.md:15–485).
- Wave 5: cascade_law_slepian, ihara_solved_model_calibration, maass_selberg_schur_barrier, strip_reach_xU_theorem, defect_balance_zoo.
- Wave 6: cascade_L1_guardband, period_height_positive_cone, ff_theta_char_counterfeit_lab, id_cumulant_pringsheim, siegel_segment_horizon.
- Wave 7: l1op_cascade_growth, beurling_hamburger_frequency_rigidity, ahk_epstein_real_c_walls, b8_pole_zero_cancellation, cspace_relaxed_hull_q21.
- Wave 8: q19_partial_arch_sigma_curve, q24_fixed_residue_fe_adversary, weng_dominance_positive_control, q27_composite_collision_discontinuity_locus,
  q2_rci_margin_readout_regression (w8/REPORTS.md:15–171).

**Every named barrier, mapped to today's record** (B-numbers and quotes from LEDGER_HISTORY.md:907–938; KT numbers from KT_INDEX.md:128–203):

| Barrier (engine) | Content | Covered today by |
|---|---|---|
| B1 linearity/converse (E passes every linear identity; only quadratic Hecke relations catch it) | :908 | KT12 (sums of Euler products, EP5 = E), KT14, KT18, KT40, KT74; obstruction-paper KT6 |
| B2 circularity / zero-readout (Li, Gram–Li, NB, Jensen, Theorem A, Krein/de Branges, Pontryagin, HP) | :909 | KT39, KT63; NIP-1 Prop N3 (class (C) closed with the floor √(2β₀−1)/ρ₀, T3/MEMO.md:74) |
| B3 near-null / lossy split; −ln λ₁(ζ,20) ≥ 220.99 | :910 | KT11 (exactness; margin e^{−57L²}), (Precision) CORE.md:63–65, KT66, KT68, KT69 |
| B4 LEB, local purity without FE fails at x = 5.0506 | :911 | KT27 (TW-list blindness), KT24; HODGE-1 gate (one-prime positivity by structure NO-GO) |
| B5 sign barrier (c ≥ 0 before the horizon ≠ positivity) | :912 | KT3 (FK5), KT27; CORE zoo N8/ζ_A (real weights) |
| B6 prime-power support alone insufficient (E_pp fails at 27.76) | :913 | KT27, KT52 (layer test), Lemma O |
| B7 pole block indefinite (H_{1/2}, hyperbolic across sectors) | :914 | KT5 (archimedean negative directions), HODGE-1 even-sector pole Schur scalar, X4 Lemma W-B (pole budget) |
| B8 pole-residue floor / discontinuity (E_w → L_G: x_h jumps ∞ → 5.0717; residue sensitivity ≡ exceptional-zero readout) | :915 | KT13 (ζ-specificity relative to s = 1), KT53(b)/KT60 (Siegel first), KT62; CORE pole-budget line :58–61 — PARTIAL, see gap (b) |
| B9 uniqueness collapse (EFW): Euler + FE + tail + residue floor pin the data to ζ_K | :916 | KT1 (collapse), KT73(2), CORE P* = {ζ} :18–20; X2 Theorem C (degree 1 + Λ ≥ 0 + Γ-FE + finitely many poles ⇒ ζ) |
| B10 finite-relaxation adversaries | :917 | methodological; KT-WW1 item 6 (banking), KT66 |
| B11 family averaging ⇒ GRH for the family | :918 | KT26, KT53(b); bridge/search2 "collapse to GRH"; DQ-1 Z4 twist reduction |
| B12 mollifier = subspace restriction, delays detection | :919 | KT39 (restatement on a subspace); KT63 |
| B13 Sonine outer multiplier: finite primes change only the metric; semilocal form = pole-free W(x) | :920 | M1 Theorem 20.4 (finite-S Connes route closes at 2L = log q, memo.md:607); NIP-1 §1.3 (Burnol Sonin = NB) |
| B14 theta-kernel total positivity (PF order tracks Γ and q) | :921 | KT38, KT39, KT40 (LY-1 twist invariance), KT74 |
| B15 GORZ moment/Hermite limit counterfeit-blind | :922 | KT39, KT41, KT48; search2/M2 approximants |
| B16 scale flow blind (Krein/de Branges/Suzuki) | :923 | KT69 (KF-1); NIP-1 §1.7 (screw line = Weil on triangle tests) |
| B17 four frameworks, one dictionary; none has a positivity source | :924 | obstruction paper KT7, KT9; CORE (Sign source over Z) :66–68; M1 §14 |
| B18 local temperance scale-blind | :925 | gate 7 "local tests are blind to RH"; KT27 |
| B19 random-Euler typicality (P(pos) → 0 as GRH + counting predicts) | :926 | KT53(b), KT58 (Dedekind instance) |
| B20 margin decay / Π⁰₁ compactness: no per-window certificate family is a mechanism | :927 | KT11, KT66; KT-WW1 item 6; CORE (Precision) |
| B21 Galerkin trap | :928 | WAVE5 §2 soundness checklist (R-ball/R-dir/R-tail/R-split); not a KT |
| B22 Euler without FE fails early | :929 | KT22 (FE transport), KT27 |
| B23 RCI binding set = tiny conductors; RCI ⇔ RH + GRH | :930 | KT39, KT53, KT58 (CORE :33–36 "ℕ-form of D-arith is Siegel-hard") |
| B24 no-comparison bump lemma (c-linear splits of L-forms with the same Γ, q have zero-mean symbol) | :931 | KT17(c) annotation + X2 twist tolerance ("precision = phase"), KT68 — the LEMMA itself has no index entry; see gap (c) |
| B25 Hodge-shape blindness + near-null cascade (off-line zeros ADD negative index on an unchanged cascade) | :932 | DQ-1 Z1 Theorem K∞ / Y4 Lemma K (ν₋ = #off-line zeros), KT76 (KT-LF) |
| B26 split-family complexity (KS-PSHR infeasible at x = 5) | :933 | M1 Theorem 20.4; HODGE-1 gate; KT5 |
| B27 no uniform counterfeit anatomy (DH fails on the reference's low modes, not near-null) | :934 | DQ-1 P2 Lemma D (isolated vs cluster), W1/W1C visibility law, KT76 |
| B28 a-space polynomial / cone blindness (E is a nonnegative mixture) | :935 | KT12, KT3, KT27 |
| B29 infinite divisibility is a converse-type gate | :936 | search2 gate (infinitely divisible positivity ζ-blind), KT39 |
| B30 solved-world FF transfer (class c ≠ 0 is a counterfeit on every hyperelliptic curve) | :937 | KT65 (FF-1), KT67 (QC-1); M1 Lemma 10.1 (graph effectivity + q-symmetry ≠ Hodge index) |
| B31 degree-1 frequency rigidity converse (u.d. Beurling semigroup + ζ's FE data ⇒ ζ) | :938 | WALL-5 Theorem A (KT30, KT61 lattice support); X2 Theorem C; the non-u.d. case is open item 8 (discrete Beurling-RH) |
| B32 c-space relaxed hull = conductor-slack lookup | :939 | CX-1 (KT68; Theorem T1 c(2) collapse onto log 2), KT17(c) |
| Conjecture EFW; RCI; KS-PSHR; Theorem A cone | wave 1–3 | all collapsed by their own later waves (B9, B23, B26) and by KT1/KT39/KT73(2); Theorem A = KT39 instance |

**Flagged: three items NO current kill test or CORE line covers (candidates for a desk update, not a re-opened loop).**
- (a) **The positive control without an Euler product.** Wave 8 established (two codes) that the Weng rank-2 zeta Z_{2,Q}(s) =
  ζ*(2s)/(s−1) − ζ*(2−2s)/s (Lagarias–Suzuki 2006) is "a proof-carrying W(x)-for-all-x control+ with NO Euler product of its own",
  positive by dominance |ξ(2s−1)/ξ(2s)| < 1 after s → 2s (LEDGER_HISTORY.md S42, :1011; R3 :944: "'Euler present' is neither a gate
  nor a mechanism"), with within-family counterfeits I(T < 1) carrying verified off-line zeros (S43, :1012) and requirement R25
  "COUNTERFEIT-LIFT TEST" (:966). CORE's closure rule (CORE.md:40–44) lists only NEGATIVE fakes that must fail at their axiom; it has
  no positive control that a mechanism must predict POSITIVE, and no counterfeit-lift clause. KT1–KT76 contain neither. HAR-1's
  KT item 6 and KT-NIP1 item 6 also inherit only the negative zoo.
- (b) **The residue discontinuity (B8/R21).** Along E_w = w ζ_K + (1−w) L_G every coefficient tends to L_G's while the horizon
  jumps from ∞ to 5.0717 (:915, :962); "a mechanism must say how it distinguishes L_G from E_{0.0005} … OTHER THAN by the exceptional
  zero near s = 1". No KT asks a candidate to state its behaviour under residue degeneration; KT13 and KT60 are adjacent but not this.
  The wave-8 adversary (e) (residue-pinned FE completions; Q24, S49) is proposer-only and UNREVIEWED (:1016, :1142).
- (c) **The no-comparison bump lemma B24** (S16, "elementary theorem, c-LINEAR splits only, Lean candidate", :985) and the
  hypercube lemma with conductor slack (S40) are certified elementary barriers with no KT_INDEX entry; CX-1/X2 cover their
  consequences but not the lemmas.
- Everything else (45/45 mechanisms, B1–B7, B9–B23, B25–B32, EFW, RCI, KS-PSHR, the cascade law c′, L1op) is covered by an existing
  KT, a CORE line, Theorem 20.4, Theorem C, Theorem K∞ or NIP-1 Theorem N1; NIP-1 N1 in particular subsumes the engine's
  Krein/de Branges/Sonine/Suzuki/Bost–Connes rows (B2, B13, B16) as state-type sources.

**Recommendation: NO re-open of the loop; DESK UPDATE.** Reason: every mechanism is dead and every barrier but three maps onto a
stronger, later, bb-reviewed statement; the engine's own last fold says "45/45 dead or non-mechanisms" and its wave 6–8 grades are
same-session. The desk update: (i) add the Weng Z_{2,Q} control+ and the I(T < 1) counterfeits to the calibration zoo, with a
counterfeit-lift clause (R25) in the closure rule or as a KT, after bb re-derives S42/S43 from source (Lagarias–Suzuki JNT 118);
(ii) annotate KT_INDEX with B8/R21 (residue degeneration) and B24/S40 (bump and hypercube lemmas) as calibration facts;
(iii) record that Q24's adversary (e) is unreviewed and either review it or mark NOT FOUND. Also correct the survey row to "waves 1–8".

### 5.2 PAR-1 (2026-10-20/21), HELD OPEN by the user

Gate of record: par1/gates/gate0.md rev 6, "NO candidate (no mechanism passes KT-PAR1) … 'the four faces of SYN-1's one wall are
Selberg's parity problem' is not supported" (:11–16). Face table (:108–114):
- **Precision: REFUTED at window scale** (branch 2): the obstruction persists for parity-breaking inputs, CERTIFIED failures in the
  class {c ≥ 0.997Λ} at L = 1/2 where ζ is PROVED positive (:63–68; bb re-certified nine witnesses). **In the light of NIP-1 N1:** the
  precision face is now theorem-shaped from the other side too. N1 says the window form's positivity content is a positive measure
  on ℝ and that any state-type sign source exists iff the window is already positive (nip1/SCOPE.md:245–263), so "prime data at ζ's
  margin" (CORE.md:63–65) is the whole content; parity (a sieve-side Type I/II distinction) does not enter. REFUTED stands and is
  sharpened.
- **Phase: UNDECIDED under §3; finding NOT parity-shaped.** The 39/17 bottleneck is large values of powers of ζ's partial sums, with
  no prime content (B3 rev 2, :81–98; H2/H3 at (9/13, 17/13)). Unchanged by N1 and HAR-1, which concern the sign source.
- **Sign source: UNDECIDED, leaning NOT parity** (:114). **In the light of HAR-1 and NIP-1:** both surviving escapes are
  parity-free. NIP-1 closes the state-type form (N1) and the de Branges / NB / Hankel families; HAR-1's object is a base WITHOUT
  addition (F{±1}; har1/H1/H1_memo.md §1, §5.3), where a Type II sum cannot even be formulated, and its one pairing is posited (KT1).
  The relative-Frobenius remark in the sign row (Banks, Green) is the Siegel-zero route, now closed for our purposes by the G programme
  (q78/G/G_CLOSE.md:3). "Leaning NOT" is strengthened; it stays formally UNDECIDED only because PAR-1's own criteria need an
  𝒮-premise argument or a twin (:50–57).
- **Direction (W): UNDECIDED**; blocked by AH (CORE.md:50–52) for any correlation route.

**Still undecided (gate :135–138):** the (W) face; the D3 rough-P₂ twin's certification (mass proof, Bombieri–Vinogradov input);
H2/H3 (an unconditional sixth-moment saving for T^{1/3} < N < T^{1/2}; ANTEDB not read); citations owed for A1 only (Rosser–Schoenfeld,
Montgomery–Vaughan at source). KT-PAR1 v3 was never numbered (the gate proposed "KT74", :134; KT74 went to Kronecker–Hurwitz).

**Recommendation: DESK UPDATE, not a re-open.** Reason: no face moved toward SUPPORTED since 10-21, and the two later rounds
(NIP-1, HAR-1) make the sign face parity-free. Record N1/HAR-1 in the sign row, number KT-PAR1 if the user wants it in the index, and
leave the round HELD OPEN only for the (W) face and the D3 twin, which are the user's open items.

### 5.3 Q78-1 (2026-10-23..10-28)

Scope v2.0 trimmed the round to Track A and Track B (B1 and E-B) (Q78_SCOPE.md:3). State of each item:
- **Track A, "why 7/8": DONE.** A/WHY_7_8.md v1.1, bb REVIEW_WHY_7_8 c72ca3f5 PASS with three corrections (A/WHY_7_8.md:1–6). Content:
  7/8 is the low-side boundary at the chosen geometry; every high-side improvement is capped at ≈ 0.870 (13/15 with a vanishing
  detector floor, MODEL, three independent models); below 0.870 the low side (dual-length wall, M + ℓ ≤ 1) must change; 5/6 is the
  architecture floor (Q78_SCOPE.md:56–100).
- **Track B, E-B: CLOSED, CANCELLATION** (finite-N, H ≤ 2^12, N/H ≤ 64; "not a certificate … weak evidence (F9)"; B/REVIEW_E_B_PROTOCOL.md
  tail). **B4 opens at CONJECTURE strength:** state DUAL-EXT (square-root cancellation on average beyond the row range) as an unproved
  hypothesis and price it; "E-B's CANCELLATION is not progress by itself". B3 (large-sieve literature for cubic-theta coefficients)
  needed a fresh web budget and is not on record as done.
- **Track Q (real-zero-free strip for quadratic characters): DEAD.** "Track Q therefore has no named method" (memory
  project_q78_bb_review.md; Q78_SCOPE.md:688–689), and the successor G programme (G1–G4) is "CLOSED as a written negative, under stop
  rule SG1" (q78/G/G_CLOSE.md:3).
- **T-565 target:** σ₀ < 0.8600403 gives d_M < 565 (bb reproduced); superseded as a class-number lever by Chung's D ≤ 331 and the
  user's TABLING of q < 540 (survey row cmp1-3-kc1).
- **Track C (high-side ceiling vs LV-1 inputs KT70/KT71), Track D (quartic Möbius absorption), Track R (Comparator replay of the
  leaderboard record, Collet #69 / ArviFoxy 0.8746075):** not run; R is the user's call (Q78_SCOPE.md:390–459).
- **KT-Q78 item (4b)** needs a kernel-checked zero with real part above σ₀ (scope risk 8, :448–449). DHZ-1 built EP5's zero at
  0.93297 > 7/8 (dhz1/progress.md:52), not the DH zero at 0.89775 that (4b) named; whether EP5 (a sum of two Euler products, not a
  Dirichlet L-function) satisfies (4b)'s control role is for bb/the user.
- **Barriers of record:** O1 counting-route ceiling (MODEL-PROVED within the model), H-DUAL (hypothesis; its falsifier E-B returned
  CANCELLATION), O2 sextic sparsity floor 1 − 1/k = 5/6 (Q78_SCOPE.md:338–389).
- Public-record note still owed (§2.3 of the scope): the programme's sentence "Liu's value is the optimum of the method" holds only
  for the paper's own lemmas; 22 leaderboard records lie below Liu (none replayed by us).

**Recommendation: NO re-open; DESK UPDATE.** Reason: the only live item (B4) is a priced conjecture whose proof would need an input
beyond the quadratic large sieve, and sub-7/8 gains are a leaderboard race capped at ≈ 0.870 by three models, with no RH content
(Λ ≤ 2(σ₀ − 1/2)², still above Platt–Trudgian's 0.2). Desk items: fold Track A's memo and E-B's verdict into the survey row (currently
"Parked", "E-B CLOSED"), record Track Q as dead via G_CLOSE, decide (4b) against the EP5 zero, and issue the §2.3 wording correction
to the public record if the user wishes.

### 5.4 REC-1 and DHZ-1: both complete

- **REC-1: COMPLETE and PUBLISHED.** Range (3) at N = 3500 CONFIRMED by bb (rec1/REVIEW_REC1_P35.md:6, re-run byte-identical);
  paper finalised (Add.1); boundaries-of-class v2.0.0 entry 6, Zenodo 10.5281/zenodo.23924566 (RELEASE_2026-11-03.md:18), v2.0.1
  23932214 (references only); public record PASS twice. **Corrected survey outcome: Positive result; PUBLISHED** (was Parked). Record
  the user's framing rule (Tao's challenge "not a race"; blog comment = user).
- **DHZ-1: COMPLETE on the build side.** 22/22 F0 theorems proved with standard axioms (dhz1/progress.md:54), closure-walk audit
  PASS, nine negative controls PASS (:55), lake-free Comparator ACCEPT by the Lean kernel and nanoda 37cb87b7 with ctl_skip / ctl_sorry /
  ctl_tamper REJECTED (:56–57; X4/REPLAY_X4.md:49–51); not sandboxed on macOS (recorded). **Owed:** bb's close review (KT-DHZ1 v2 item 6),
  the user's read-back (item 8), a KT number. **Corrected survey outcome: Positive result (calibration): kernel-checked off-line zero of
  the EP5 fake, with the barrier theorem for the class ZetaLikeNoEP; bb close review pending** (was Parked / "never left plans-only").
  DH (target 2, the zero above 7/8) remains deferred by the user's 11-02 decision (DHZ1_SCOPE.md:7–9).
- **Recommendation for both: NO re-open; survey rows to be updated** as above; DHZ-1 goes to bb for the close review before its KT is numbered.

### 5.5 One line per parked item

| Item | Re-open? | Reason |
|---|---|---|
| Hodge-index engine (8 waves, 157 keys) | NO; desk update | 45/45 mechanisms dead; 29 of 32 barriers map to a stronger bb-reviewed statement; three uncovered items (Weng control+/counterfeit-lift, residue degeneration, B24/S40 lemmas) are zoo/index additions, not a loop |
| PAR-1 | NO; desk update, keep HELD OPEN per user | no face moved toward SUPPORTED; N1 sharpens the precision refutation and HAR-1/N1 make the sign face parity-free; only (W) and the D3 twin remain |
| Q78-1 | NO; desk update | Track A done, E-B CANCELLATION, B4 at conjecture strength, Track Q dead (G_CLOSE), sub-7/8 capped ≈ 0.870 (MODEL) with no RH content |
| REC-1 | NO (complete) | published entry 6 v2.0.0/v2.0.1; outcome → Positive result, PUBLISHED |
| DHZ-1 | NO (complete) | 22/22 proved, Comparator ACCEPT both kernels; outcome → Positive result (calibration), bb close review owed |

AI audit, NOT an operator read-back.
