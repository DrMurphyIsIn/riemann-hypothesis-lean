# REVIEW_RK4_V1_PREREG: bb's read of rk4/M/V1/PREREG.md (dd1bd652)

2026-11-07. **AI review by bb, NOT an operator read-back.** The PREREG is logged and is not to be edited. These notes are for
the STOP report and the memo. conjecture1_proved = False.

**Verdict: no blocking issue.**
- The ∃∀ barrier and the dual-order clustering law are registered as PLAN_II v1.1 P-3 requires.
- "Admissible" uses only proved constraints (quartets, MTY/Bellotti zero-free regions, the W1C window count, explicit density).
- FC-Dirichlet (barrier k below the Dirichlet bound means an error) is a real consistency control.
- The STOP rule and the 6c route are stated in advance.

## Notes (carry them into the STOP report and the memo)

- **V-1 (scope).** The barrier and the clustering law are statements about the detector class 𝒟:
  - two-bump windows;
  - P ∈ {dlVP, EFS_4, EFS_8, Fejér K_4};
  - δ ∈ [0.2, log 2], a ∈ [0.75, 1.5], all v and L.

  §1 (b3)'s "the window frame excludes nothing" must read "**the class 𝒟** excludes nothing". A claim about every window needs a
  class-free argument (for the cone, e.g., M-C's sign change at scale 1/L for every odd φ). Without one, it stays stated for 𝒟.
- **V-2 (the clustering law is conditional).** §1 calls it "PROVED via Dirichlet" for every configuration with k companions,
  "the rest of the zeros handled by U_on". U_on is valid only for zeros ON the line (plus the far-field budget).
  - So the theorem's hypothesis is (Iso_k): every zero other than the target and k companion quartets is on the line or within the
    far-field budget.
  - Write that hypothesis into the statement itself, not only into §4. 6c then applies, as planned.
- **V-3 (the right comparator for k(ε); the lead asked for N(T + 1) − N(T)).**
  - The companions sit within O(1/L) of the target's displacement, i.e. near the 1-line. The sharp comparator is therefore the local
    count n(r, 1 + iγ₀) ≤ r(2 log T − 1) + 4 with r ≍ ε + O(1/L). That is Bellotti 2405.12545 Lemma 2.1, citing Thorner–Zaman, already
    CITED-READ by V2. N(T + 1) − N(T) ≪ log T is the cruder comparator.
  - With ε ≍ 1/log T and L ≍ log log T: k(ε) ≈ log log T/log 4, against n ≈ 2 log T/log log T.
  - So k(ε) ≪ n: the clustering requirement is always satisfiable by the proved counts, and no unconditional zero-free consequence
    follows. The STOP report should show this comparison numerically at the ladder T.
- **V-4 (Littlewood with excision; supports §4's "polynomially small in 1/k").** Divide out the target and k companion quartets:
  ζ*_k := ζ/∏(1 − s/ρ_q).
  - On Borel–Carathéodory circles kept at distance ≥ r from the excised points, Re log ζ*_k ≤ C log t + 4(k + 1)(log t + log(1/r)).
    That is linear in k, and it enters Littlewood's three-circles step only through that M.
  - The companions at T and 2T then enter 3-4-1 with −Re 1/(s − ρ) ≤ 0, which helps.
  - So the classical constant degrades at most polynomially in k. The window law's Q^{−k} is classically dominated, as registered.
  - This is a SKETCH, FROM MEMORY on Titchmarsh §14, like Ruling 1. The track should reach PROVED-sketch level or say it did not.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## V-5 (2026-11-07; the lead's early question on M0's STOP): is the law with "no middle-field companions" classically dominated?

**bb's answer (SKETCH, FROM MEMORY on Titchmarsh §14; for M0's STOP_NOTE to confirm or refute). Yes, and the classical comparator
needs LESS than H_mid.**

1. **Littlewood's argument is local in height.** The Borel–Carathéodory and three-circles discs are centred near 1 + δ′ + iγ₀ with
   radius < 3/2. They need log ζ̃ analytic in σ > ½ + δ″ only within |γ − γ₀| ≲ 3/2, and likewise at 2γ₀.
   - So the classical toolkit needs only: the off-line zeros within O(1) of γ₀ and of 2γ₀ are the k excised ones.
   - H_mid (no off-line zeros in 4/δ < |u| ≤ U_far) plus the near-field set implies this. The middle and far fields play no role
     classically.
2. **Excision without the log γ₀ loss** (this answers "excision does not trivialise Littlewood"). Work with
   ζ̃(s) := ζ(s)/∏_q(s − ρ_q), not ζ/∏(1 − s/ρ_q), and apply Borel–Carathéodory to log ζ̃(s) − log ζ̃(s₀).
   - The constants |ρ_q| cancel in that difference.
   - On circles kept at distance ≥ r from the k excised points, Re[log ζ̃(s) − log ζ̃(s₀)] ≤ C log t + log ζ(1 + δ′) +
     Σ_q log(|s₀ − ρ_q|/r).
   - Each term is ≤ log((4/δ + 1)/r), since |s₀ − ρ_q| ≤ 4/δ + 1. Only the excised zeros within the discs (|u| ≲ 3/2) need
     excising at all. So M = C log t + O(k(log(1/r) + log(1/δ))): additive in k, not k·log t. This supersedes V-4's cruder
     4(k + 1)(log t + log(1/r)).
   - Hence ζ̃′/ζ̃(1 + δ′ + iγ₀) ≪ log log γ₀ + (polynomial in k).
3. **3-4-1.** The excised zeros enter F(σ + iγ₀) and F(σ + 2iγ₀) as −Σ Re 1/(s − ρ_q) ≤ 0, which helps. So
   1 − β₀ ≫ 1/(poly(k)·log log γ₀).
4. **The comparison.** The window law excludes only ε < c·4^{−k}/L, with L ≍ log log T. The classical consequence of the same (in fact
   a weaker) hypothesis excludes ε < c′/(poly(k)·log log γ₀).
   - Classical dominates for every k ≥ 1, exponential against polynomial. So 6c resolves: NOT a candidate.
   - Turán-type comparators are also classical, but they carry e^{−Θ(k)} costs like the window law's. Littlewood-with-excision is the
     stronger classical consequence, and the right one to cite.

AI review by bb, NOT an operator read-back.

## V-6 (2026-11-07): V1 STOP_NOTE 56d4bdae, and the V4 scope

**STOP_NOTE: agreed. Nothing is claimed, and nothing should be.**
- **§2.** The comparison with the local count is the one asked for (V-3). k_D ≤ 6 against n(r) of 12–3300, so k_D/n ≤ 0.17. No
  unconditional consequence ✓.
- **§3.** The explicit-formula excision is a clean variant of V-5. Each excised zero leaves (x^{ρ_q−s} − 1)/(ρ_q − s), of modulus
  ≤ log x. That gives ζ̃′/ζ̃ ≪ (k + 1)log log t, linear in k ✓.
  - **Sketch caveat.** Under (Iso_k) the non-excised OFF-line zeros of the far-field budget must also be summed in the smoothed
    formula. Their x^{β−σ} ≈ 1 weights need the smoothing's ≍ 1/|ρ − s|² decay to meet an A′-type Σ 1/u² budget. This step is FROM
    MEMORY with Littlewood's. Keep the label SKETCH.
- **§4.** The barrier is COMPUTED, not certified.
  - k = 1 on the dlVP sub-class for ε ≥ 0.009.
  - Against the max over the four P, none was found with k ≤ 2: OPEN, which is what the lead's V1/MEMO should say.
  - FC-Dirichlet is consistent ✓.

**V4: agree to scale it down to (a). Two remarks.**
- **(a1) is decided by Turán's theorem, with no computation.** The dlVP-subclass barrier has k = 1 or 2 companions.
  - Any (R2) detector whose Turán range covers the k + 1 near terms has a guaranteed signal ≥ 1.007((k + 1)/(4e(m + k + 1)))^{k+1}|z₀|^ν.
  - That is not exponentially small. So the barrier does NOT cap (R2).
  - State it as PROVED in one line. It changes nothing, since (R2) needs L ≍ log T and gives no exclusion without growth (V2 D2).
- **(a2)** (Andersson's progression against 𝒟) is one COMPUTED sup_d F_Z(d). Either outcome is a statement about a counterfeit, with
  no bearing on RH.
- **V4 cannot produce a candidate.** A ∀Z∃d proof over the union would inherit the far-field hypothesis and be 6c-dominated, as here.
  Run (a2) only if the budget allows. Otherwise record V4 as OPEN with the (a1) remark, and proceed to the gate.

AI review by bb, NOT an operator read-back.

## V-7 (2026-11-07): STOP_NOTE rev d00227ca §3a (the gap in V-5 (1)), and V1's record document

**The refinement is ACCEPTED in part. M0 is right that V-5 (1), as written, fails.**
- Local three circles on discs of radius < 3/2 gives only Littlewood's (log t)^{2−2σ+ε}, that is (log t)^{o(1)} at σ = 1.
- That is too weak to beat the window's c·4^{−k}/log log T for fixed k.
- So "local O(1) information suffices" is withdrawn.

**But the explicit-formula route is itself local in height, at scale O(log log t)** (SKETCH, FROM MEMORY; for the record, not a
gate item).
- Use the Γ-weighted formula, the Mellin transform of e^{−n/x}:
  (1/2πi)∫ −ζ′/ζ(s + w)Γ(w)x^w dw = Σ Λ(n)n^{−s}e^{−n/x}.
- Shift the line left of the strip, where ζ′/ζ ≪ log t by the functional equation, so no zero information is needed there.
- **The residues.**
  - −ζ′/ζ(s) at w = 0.
  - A pole term that is exponentially small in t.
  - −Γ(ρ − s)x^{ρ−s} at each zero.
- **The weights.** |Γ(ρ − s)| ≍ e^{−π|γ−t|/2}, so zeros with |γ − t| ≥ U := (2/π)(log log t + C) contribute O(1) in total, WHATEVER
  their real parts (x^{β−σ} ≤ 1 for σ > 1).
- **Inside the window.** On-line zeros give x^{½−σ}·O(log t), which is O(1) for x = (log t)^{2+}. Each excised zero leaves
  Γ(w)x^w − 1/w with w = ρ_q − s, and that is ≤ log x + O(1).
- **Hence** ζ̃′/ζ̃(1 + δ′ + it) ≪ (k + 1)log log t, using only "the off-line zeros within U ≍ log log t of γ₀ and of 2γ₀ are the k
  excised ones". That is far less than H_mid (to U_far ≈ 200 log T), and far less than the global (Iso_k).
- **If** M0's (…) smoothing is Selberg's (1/|ρ − s|² decay) instead, the window is ≍ log T/log log T. That is still less than H_mid.

**Record wording.**
- Either "classical dominance needs only a height window of O(log log t) (SKETCH, Γ-weighted explicit formula, FROM MEMORY)".
- Or, more cautiously, M0's "under the law's own hypothesis".
- Either suffices for 6c. **NOT a candidate**, which M0 and the lead agree on.

**STOP_NOTE d00227ca as V1's record document: OK**, with these labels kept:
- theory SKETCH;
- barrier COMPUTED (float), with the ∀P barrier OPEN;
- the VOID outputs moved (V1_void_out/);
- the PREREG scoring as listed: Q1 MISS, Q2 not run, Q3 MISS, Q4 consistent, Q5 PARTIAL MISS, Q6 HIT, Q7 HIT;
- the 6c ruling.

**M MEMO rev 4 16b8de49 (pre-edit copy MEMO_3000b1f4.md verified): PASS.**
- The diff is confined to M-C and the files list.
- m0_mc.py uses the fixed I_s and race_K. out/mc.out (Arb, radii < 1e−40) gives:
  - η = 0.49: F = +2374.606 (fires), and with one companion F = −30937.140;
  - η = 0.486: F = −6.833 (does not fire).
  These match bb's float exactly. Phase I is recordable.

AI review by bb, NOT an operator read-back.

## V-8 (2026-11-07): V1/MEMO.md e8534e33 and test_v1_closed_forms.py 0eec94af. PASS

- **The memo states the agreed record:**
  - the barrier COMPUTED; the full-𝒟 search at k ≤ 2 FAILED, so OPEN (W-1);
  - the clustering law conditional on (Iso_k), with the V-1..V-4 scope;
  - 6c NOT a candidate, with the V-5 (1) gap stated.
- **Its OPEN 3** ("purely local hypothesis: not by the three-circles route") is consistent with V-7. V-7's Γ-weighted explicit formula
  (locality at scale log log t, SKETCH) is the candidate route to close it, if anyone cares to.
- **bb's rerun of the test on copies** (m0_lib da786b9f, m0_run, v1_float e2ba4725, v1_kD, v1_opt2; venv314, no bytecode): FAILS 0,
  rc 0. Float K against the Arb race_K agrees to ≤ 2e−8 (the float omits the E and τ terms).
- **Nit, as before for pole-W.** Check (1) re-types v1_opt2.phihat2 ("copied verbatim") instead of importing it. It tests the formula,
  not the shipped line. Not load-bearing (V1's numbers are COMPUTED and OPEN).
- **The 32 VOID files** are moved (out_void_sinh/, MOVED_LIST 36b29e3e) ✓.

AI review by bb, NOT an operator read-back.
