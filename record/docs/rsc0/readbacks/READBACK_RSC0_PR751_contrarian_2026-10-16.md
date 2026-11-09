# Read-back of RSC0 (PR #751, merge d612435cb), contrarian session, 2026-10-16
Author: the Riemann contrarian session ([session id]); saved verbatim by the lead from its cross-session message.
Requested by the user ("You do the readback"). Independent second reading after bb's READBACK_PHASE2-4.
TEXTUAL + ARITHMETIC + CI-LOG only: no Lean toolchain in this container; kernel acceptance rests on the merged CI job
zeta-reflection-compiles (job 116685733632, success), whose log I read. conjecture1_proved = False.

VERDICT: PASS. No blocking finding. Four non-blocking nits.

## Checks and results
1. Scope of change (git diff --name-status d612435cb^1 d612435cb): 24 files. Every Lean file under zeta_reflection is ADDED (9 modules).
   MODIFIED files are only lakefile.toml (additions only), the CI workflow (one added step), Statements.lean (3 added imports), and 4
   Python emitters. No existing Lean module, certificate, node, or registry record changed.
2. ANDDefs.lean: byte-identical to pre-merge (git diff --quiet). The 7 proved nodes importing it are untouched. The RS vocabulary lives
   in a new ANDDefsRS.lean, imported only by the two new statements.
3. ANDDefsRS.lean mirror: all 9 definitions (lineUp, rsD, rsG, rsAlpha, rsNn, rsFrac, rsThetaMain, rsPsi, rsRem) are VERBATIM copies
   of the cited island lines (whitespace-normalised compare). Namespace RSInt and the open / open scoped Real context match wherever
   pi or I occur.
4. Statement faithfulness: telperion's own gate, run here. mission verify anduril: OK. verify.statement_matches(RS_B3Sharp.lean,
   normalized statement) = True for BOTH draft nodes. artifact_incompleteness_markers = [] for all 9 new modules. Both statements read
   |2 Re(e^{i phi} rsRem t) - (-1)^(N+1) (t/2pi)^(-1/4) Psi(p)| <= c t^(-3/4), with c = 3/5 for t >= 4250 and c = 21/25 for t >= 509,
   under hypotheses 0 < p, cos(2 pi p) != 0, |phi - thetaMain t| <= 1/t. They match the proved theorems RSInt.rs_remainder_C0'
   (RS_B3Sharp :1045) and RSSeam.rs_remainder_C0_seam' (:1153).
5. Forbidden tokens in the 9 new proof modules: only in comments (no sorry, native_decide or axiom in code). The two `by sorry` hits are
   the statement stubs, the registry's standard convention (cf. h8000).
6. t -> a step: rsAlpha_ge_26 (RS_B3Sharp :976-979) uses nlinarith [Real.pi_lt_d4], and 2 x 3.1416 x 676 = 4247.44 <= 4250. Correct;
   pi_lt_d2 would not suffice (it needs 4258.8).
7. No shadowing: the new defs (gaussMom, rsEone, cMain, cEtwo, cS) are fresh names; any clash would fail the build.
8. Tier 0 mechanics (RS5_EvalSharp): HeightOK is decided per sample (4250 * 2^tq <= tn, i.e. t >= 4250). PosOK'/NegOK' are
   3*E*one < 5*zlo and 5*zhi < -(3*E*one). sampleOK' = HeightOK && check5 && MarginOK && PosOK'/NegOK'. bandOK' sits beside bandOK.
   The sign lemmas rs5_Z_enclosure', posOK'_real and negOK'_real (RS5_ZSharp) cast the integer test against rs_Z_C0' (3/5). The
   existing RS5_Eval is untouched.
9. Controls (RS5_DemoSharp, RS5_HardPairsSharp; all decide +kernel): knife edge (old rejected, PosOK fails, new accepted, band, sign);
   E-decrement rejected; low sample old accepted / new refused; at4250 accepted, below4250 refused; PosOK' threshold pair (E35 / E35m);
   negative sign; hard pairs p87761 and p95248 old REJECTED / new ACCEPTED with signs. Since sampleOK' implies check5 && MarginOK, each
   old rejection is attributable to the margin test alone (load-bearing). The sample heights lie inside the zero gaps
   (66678.07586 < 66678.078125 < 66678.09534; 71732.90121 < 71732.90625 < 71732.91591).
10. CI: the new step builds all 9 modules and fails on any lean error, any `sorryAx`, any axiom outside {propext, Classical.choice,
    Quot.sound}, fewer than 71 / 49 axiom lines, or a missing anchor. From the job log: the step RAN (not skipped); "Build completed
    successfully (8790 jobs)"; every printed axiom list is within the standard three (the decide-controls show [propext] or none); the
    final line reads "OK: RSC0 guards clean (71 + 49 anchors ...)". 135 checks on the PR, none failed.

## Non-blocking nits
N1. The lakefile.toml comment says RS5_AxiomGuardSharp guards "39 theorems"; the file has 49 #print axioms and CI enforces 49.
N2. Both node TOML titles still say "DRAFT: kernel-checked artifact on lean/rs-c0-sharper (local), no read-back, no grant"; update
    before any audit or grant.
N3. Scope wording: the node statements bound the contour-integral remainder rsRem (mirrored defs). The link to zeta (Hardy Z / Re
    Lambda) is RSInt.rs_Z_C0' in RS_BridgeSharp, which is NOT a registry node. Any public summary should not call these "a bound on
    zeta" unless the bridge is registered too.
N4. Mirror drift: ANDDefsRS duplicates island definitions; a cheap CI check (whitespace-normalised compare) would catch drift earlier.

Not checked (no toolchain): kernel replay; Comparator second-kernel runs on the draft nodes; the Phase 3b hw measurement data.
Recording this read-back into the nodes' [readback] blocks needs the user's word in the lead's session.
