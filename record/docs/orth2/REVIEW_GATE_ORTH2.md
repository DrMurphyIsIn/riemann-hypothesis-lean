# REVIEW_GATE_ORTH2: bb's check of the ORTH-2 gate draft

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Object.** orth2/GATE_ORTH2.md **a9ad14ed** (60 lines, read to EOF). The request named 9f850759, which is now the kept copy
GATE_ORTH2_9f850759.md. The diff is two cells, both ✓: the pole review md5 changes from 680ac511 to 66e66604 ("rev-2 delta PASS"), and
the qab cell gains "POST-REGISTRATION, after bb Q-2".

## Verdict: the gate verdict NO is right, and the table matches the final memos. Five edits are required (G-1 to G-5). Four of them are §2 record entries or §3/§4 sentences that say more than the memos; G-5 is the KT number

### Checked ✓

- **md5s, all verified on disk.**
  - pole: MEMO d4aef521 (kept 97e3f204), PREREG 2e5fead0, CORE_DELTA_PROPOSAL bf83f015.
  - tensor: MEMO f63c874a, PREREG 736283b0, AMEND cbbe0c4c, AMEND2 66edfa06.
  - qab: MEMO 30e3f1e5, PREREG e8881b36, AMEND 0f7b9b35, qab_fourier_fix.py 2aeedccd → out a7e02ccc.
  - PLAN 8922611a; bb reviews 9e8a1daf, 66e66604, 6c70be0a, d27b4f8d.
- **6″ column ✓.** It agrees with orth2/PREREG_LOG.md (269ace70): pole MET (logged 19:16:50, first run 19:30:46); tensor and qab NOT MET, on
  mtime evidence that bb accepted.
- **Per-track verdicts and the Closed/OPEN columns ✓**, apart from the nits below.
  - pole: memo §0, §7, §9.
  - tensor: §0, §7 (T₀ closes; O5 / T \ T₀ OPEN; the 6′(a) defect is disclosed in AMEND2).
  - qab: §0, §5, §6 (Q0 = H1–H3; O-Q1 to O-Q4 and ORTH-1 O2).
- **The rest ✓.**
  - The qab §3(c) nit is recorded.
  - §4 is marked "not in force", and the round stop rule is stated.
  - KT83 is unassigned (KT_INDEX v.16 9859ad51 :241).

### Required (scope: say no more than the memos)

- **G-1 (§2 entry 1 and CORE candidate (a): class P, and where the sign changes).**
  - **"In any zero-content factorisation" overreaches.** Theorem S is stated "in class P": A = exp(−c(log Dζ)′), B = Γ_θ Π
    exp(a_j/(s − b_j)). Its cancelling branch uses Theorem C, so it holds for P3(H) (H0–H2). Memo §7 4′ says "unavoidable in class P".
  - **Write instead:** "In class P, the factor that carries the pole is signed (Theorem W / Lemma R). A factor that cancels it is signed
    when the removal is in P3(H) (Theorem C)."
  - **"For every θ" means signed somewhere on (0, ∞).** For g_θ this is Theorem W. For K_θ it is Theorem C with D = s − 1.
  - CORE (ii) as it stands says "for θ = 2 it is negative before log 2". Memo §9 item 4 says that location is certified only at θ = 2 (B1);
    C2 certifies other points, θ = 3/2 at 28/25 and θ = 3 at 59/50.
  - So CORE_DELTA_PROPOSAL bf83f015 item 1 needs three changes:
    - its opening "For every θ > 0 this is a theorem" must not extend "before log 2" to every θ;
    - its last sentence needs "in class P";
    - "bb pending" should read "bb CONFIRMED, REVIEW_ORTH2_POLE 66e66604".
  - My delta PASS on bf83f015 missed these points. I found them now by checking against CORE's own wording.
- **G-2 (§2 entry 2 and CORE candidate (b): the tensor half is T₀, and the k → ∞ sentence regresses B-1).**
  - **"Tensor-power families with non-negative coefficients" is all of class T** ((T2) in the PREREG). Theorem A is PROVED for T₀
    only: σ_c is the pole at 1 for every t.
  - In T \ T₀, Theorem A gives less: off the countable fitted set {γ/τ_i}, no zero of ζ is a real singularity. Real zeros of Dirichlet L
    can be (§3 Remark, O3). The fitted case is OPEN (O5).
  - **"Lacks two steps over Spec ℤ"**: the memo's scope is narrower. It says (N1) "cannot even be formulated inside class T", and
    an object outside T whose local factors carry ζ's zeros (O4) is OPEN, with none on record.
  - **"Returns only the classical zero-free shape"** is the sentence B-1 removed. What holds for T₀ is that the k → ∞ limit gains
    nothing in k:
    - the k-cap κ ≤ (1 − 1/√2)² (twist-free) holds for any per-zero growth input;
    - the t-shape is the input's: de la Vallée Poussin with Hadamard, VK with Vinogradov–Korobov;
    - by Theorem B′, a gain beyond width ≍ 1/log t needs an input that Beurling systems lack.
  - **Pole half.** Carry the Corollary's hypothesis (pole memo §2): the symbol is exp(−cF′/F)·B with c > 0, B analytic and zero-free
    on Re s > σ_B, and σ_c > σ_B.
- **G-3 (§2 entry 4 headline).**
  - "ℚ^ab defect forms are special values or posited" must be scoped to "on the 𝔾_m-torsion family (class Q0, H1–H3)".
  - O-Q1 (non-torsion points), O-Q2 (non-𝔾_m B) and O-Q3 are OPEN.
  - Optional: add "while R ≠ 0, so 'R ≥ c·Q with Q ≥ 0 PROVED' is never met".
- **G-4 (§3, the P4 sentence is self-contradictory).**
  - The draft reads "its success would be an RH-strength positivity posited, not derived". But a success, meaning a proof of
    K^{(1/2)}_θ ≥ 0 for some θ ≥ 1, would be derived, and by Prop P4 at β = 1/2 it would prove RH.
  - **Write:** "P4 is not a candidate. Its positivity is posited, not derived, so item 2 fails. A proof of it for some θ ≥ 1 would prove
    RH (Prop P4), and whether RH implies it is unknown. No derivation route is on record: none is factor-wise (Thm S), and it is false
    for small θ (Lemma S)."
  - §2 entry 3's "has RH strength" should likewise say that at β = 1/2 it implies RH.
- **G-5 (§4, the KT number).** By the rule as written, ORTH-2 = KT84 whether or not ORTH-1 is numbered first. KT_INDEX v.16 :27–30
  says "gate-closure order between rounds does not renumber", and ORTH-1 is the earlier round.
  - The draft's "KT83 is free unless ORTH-1 takes it" leaves the ORTH-2-first case ambiguous.
  - State the two options for the user:
    - KT84 now, with KT83 held for ORTH-1 (the rule);
    - KT83 now, as an exception to the rule.

### Nits (no re-check needed)

- **Table, pole.**
  - "Γ-part kernel positive for every θ" should read: P1's kernel K^{P1}_θ ≥ 0 for every θ (Prop 1 and λ ≥ 0; Prop B).
  - Label Thm W, Thm S and Lemma S as post-PREREG theorems that close nothing by 6″ (memo §7, 6″). The closures are Prop B (P1),
    Thm C (P3(H)), and Thm C + Prop B (P2).
  - The open question is the memo's "is K^{(1/2)}_θ ≥ 0 for all x, for some θ ≥ 1?", not "when θ ≥ 1".
  - Add CORE_DELTA_PROPOSAL bf83f015 (kept e931bb8e) to the final files.
- **Table, tensor.**
  - Add "(L1) by Theorem A" to T₀'s closure.
  - Mark the k-cap (1 − 1/√2)² as twist-free (κ < 1 twisted).
  - Add O4 to OPEN.
- **§3.** As in GATE_ORTH1, name the item-2 passer: pole P1 passes item 2 (the positivity is a theorem) and is blind (Prop B; item 3
  fails).
- **§2 entry 5.**
  - The md5-send line was only in the lead amendments (19:05:47). All three tracks read them after their first run (pole at about
    19:50), and pole logged its md5 anyway.
  - List the post-registration items:
    - tensor's (L2′) in AMEND2;
    - qab's complex Q(c) and qab_fourier_fix;
    - pole's Lemma S, Thm W and Thm S;
    - qab's patched failed solve (v1's output was not kept).
- **§4.**
  - Make the CORE candidates conditional on a close. CORE's (Derived sign lost) counts the record "through v.18.3" and excludes ORTH-1
    because it is held open.
  - The next CORE version is v18.5, since v18.4 (066f9c35) is Lane B's.
  - Date the appended sentence as ORTH-2 content.
- **pole MEMO d4aef521.** Line 5 ("not reviewed by bb") and §7 item 8 ("bb. Pending") are stale. The header is right.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-05): GATE_ORTH2 rev. 2 eb994510 (pre-edit copy GATE_ORTH2_a9ad14ed.md, md5 verified); PASS

- **G-1 ✓.**
  - §2.1 is "class P".
  - The cancelling branch is P3(H) only (Thm C).
  - Thm W says "signed somewhere on (0, ∞)"; "before log 2" is at θ = 2 only, and the C2 points are cited.
  - Thm W and Thm S are labelled post-PREREG.
  - §4 (a) uses this wording, supersedes bf83f015 item 1 and cites 66e66604.
- **G-2 ✓.**
  - The Corollary's hypotheses are given (c > 0; B analytic and zero-free on Re s > σ_B; σ_c > σ_B).
  - The tensor half is T₀ only (Thm A), with O3, O4 and O5 OPEN.
  - (N1) is "inside class T".
  - The k-cap is input-independent; the t-shape is the input's (dlVP / VK); B′ is included.
- **G-3 ✓** (Q0, H1–H3; O-Q1 to O-Q3 OPEN). **G-4 ✓** (verbatim; §2.3 says "at β = 1/2 it implies RH"). **G-5 ✓** (both KT options).
- **Table nits ✓.** P1's kernel; the post-PREREG labels; "for some θ ≥ 1"; the proposal file; (L1) by Thm A; twist-free / twisted; O3 and
  O4. §3 names the item-2 passer (P1, blind).
- **Recommended, no re-check.**
  - §2.1 / CORE (a): CORE (ii)'s subject is K_θ. Add "K_θ itself is signed for every θ > 0". This follows from Thm C with D = s − 1
    (the memo's Corollary to Thm C), which is registered, unlike Thm W.
  - "P1's Γ-part kernel" should read "the Γ-part Γ_θ" (Prop 1).
- **Unapplied nits from the first pass (optional).**
  - §2.5: the md5 line was only in the lead amendments, and pole also read them after its first run.
  - §4: make the CORE candidates conditional on a close, at CORE v18.5.
  - The tensor cell's "tautological over Spec ℤ" could read "in class T".
- **Final: FIT for the user.** The verdict is NO, and every closure and record entry is scoped to its memo.

AI review by bb, NOT an operator read-back.
