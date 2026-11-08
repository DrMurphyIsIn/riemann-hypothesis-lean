# REVIEW_GATE_RK5: bb's check of rk5/GATE_RK5.md draft rev 0 (d2fb3078)

2026-11-08. **AI review by bb, NOT an operator read-back.** It was done by bb directly; the Fable panel is unavailable until
2026-11-11.

## Verdict: the gate verdict NO is right, and §1 matches bb's reviews. §2/§3 are NOT FIT as worded: fix G-1 to G-4 (overclaims in the record entries). Then FIT

**Checked ✓**
- **The cited documents and reviews.** §1's md5s and review ids are right: D2 rev 1 8de692c1 (bb 1b62441a); W rev 1 70373c15 (bb
  2c242dd7); PREREG, AMEND and G-6 GO.
- **The numbers** are as reviewed: the D2 pre-check table; W's 144 cells; min slack 3.10; c_pole 9.5824; E_prof 0.05585 (bb's own
  0.05560); 288/288 at worst 0.967.
- **bb's rulings** are quoted correctly. So is the independence note (bb-only audit; re-audit optional after Nov 11).
- **§4.** Hold or close, the KT number (KT88 by round order, none while held), phase 2, the re-audit and anything public are left to
  the user ✓.

### Required (wording of the record entries)
- **G-1 (§2.1, "the first ∃∀ barrier … cancels EVERY detector …").**
  - **(a) Scope the class fully.** Name it: "every detector in 𝒟 (two-bump, δ ∈ [0.2, log 2]) ∪ N-cone, with L ≤ L₁, and S_L(4) off
    the cone with L ≤ 29.17; P ∈ {dlVP, Fejér K₄, EFS₄, EFS₈}; a ∈ [0.75, 1.5]; every base height T′ ≥ 3·10¹² and every centre".
    Write "is non-firing on (F ≤ 0 for)" in place of "cancels".
  - **(b) "Admissible" is relative.** Write "admissible against the stated explicit theorems (KLN, Bellotti, Lemma 2.1/2.2, HSW,
    Littlewood (2.3))". At 1e1000, Révész Thm 3 is only shape-checked (implied constant 1), and at 1e100 the DMV check was not
    performed. The ε₁ depth sits 4·10⁻⁴ relative above Littlewood, whose constant is "communicated by the author".
  - **(c) "First" needs its qualifier.** NG1 (Y2, PROVED) is already a band-limited ∃∀ invisibility for an idealised constant-η
    lattice, and GATE_RK4 :23 lists V2-B as a scoped (R2) barrier ("caps"). Say "the first ∃∀ barrier in the RK window frame that is
    certified over the whole detector continuum (every centre) with explicit admissibility at the actual depth".
  - **(d) "No RK window law in this class can exclude a zero at these depths" overstates it.** Write: "at these two heights and in this
    band, no detector of this class can exclude the target zero, against companions admissible under the stated theorems".
  - **(e) "It turns RK-4 V4's OPEN item into a proved, scoped barrier" is wrong.** V4's open item was the JOINT 𝒟 ∪ (R2) question
    (GATE_RK4 :38: "no joint barrier exhibited"), and W's barrier EXCLUDES (R2). Write: "It settles the ∃∀ half of RK-4's cluster
    question for the trimmed class in band. RK-4 V4's joint 𝒟 ∪ (R2) item stays OPEN (W Arm 2)." PLAN :78 already says there is no
    claim on V4 beyond the band.
- **G-2 (§2.2, "consistent with Turán's classical ∀Z∃d theorems").** Arm 2 is OPEN because W's bound on the j ≥ 1 pole and
  trivial-zero terms fails for ν > 2·10⁴. That is a bound failure, not a firing. No ∀Z∃d, classical or otherwise, was found.
  - Write: "Arm 2 is OPEN: the decider closes only for ν ≤ 2·10⁴ (calibration only, unaudited), and the registered box was uncapped.
    Whether Turán detectors in window currency fire on every admissible Z in band (the contrarian's objection) is NOT decided."
  - Drop "consistent with".
- **G-3 (§2.3, the ceiling requirement).** "≥ 31 / ≥ 611 primes at full swing, or a uniform δ_req" presents two sufficient extremes
  as an either/or (bb's D2 N-3, fixed in the memo). Write instead:
  - moving the ceiling needs forced misalignment on at least K_min = 31 / 611 primes;
  - AND a w-weighted mean of (1 − cos) over (y_real, y_ceil] of at least 2D⁺/M′ = 0.041 / 0.014, which a uniform δ ≥ δ_req =
    0.046 / 0.027 cycles on every prime would give;
  - scoped "on the seven sources read; two OPEN (not on arXiv/alphaXiv)", with y_ceil in place of (log T)².
- **G-4 (§3, the early-stop form).** "A proved barrier recorded as a theorem of method scope" must carry its height scope. Write: "a
  proved barrier AT THE TWO HEIGHTS T = 10¹⁰⁰ and 10¹⁰⁰⁰ (calibration, not T-uniform: KT-RK3 item 2 / PLAN R-4), for the trimmed class.
  PROVED: W's lemmas, audited by bb as single auditor."

### Nits
- §1 D2 row: "no open-access copy" should read "not on arXiv/alphaXiv (the fetch rule's hosts)".
- Add one line on per-item KT-RK5 scoring, citing W/MEMO §8 and the D2 memo's KT table. In particular 0c: the ∃∀ quantifier is in the
  result's name; and 5e: the in-space controls.
- §2.4: also record the two overwritten first versions (W: w_lib, w_quad), disclosed in W §1, and "keep copies" as the process
  lesson.

AI review by bb, NOT an operator read-back. Recording, CORE/KT text and anything public are the user's word.

## Delta (2026-11-08): GATE_RK5 rev 1 cdc662c1 (pre-edit copy GATE_RK5_d2fb3078.md). FIT

- **G-1 ✓.** §2.1 now has:
  - the class in full, "non-firing on (F ≤ 0 for)";
  - admissibility "against the stated explicit theorems", with the Révész shape-only, 1e100 DMV not performed and thin-ε₁/Littlewood
    caveats;
  - "first" qualified, with NG1 and V2-B named;
  - "Meaning" scoped to the two heights and the band, and "says nothing about ζ's actual zeros";
  - the RK-4 relation corrected: the ∃∀ half is settled for the trimmed class, and V4's joint 𝒟 ∪ (R2) stays OPEN.
- **G-2 ✓.** Arm 2 OPEN is now a bound failure: ν ≤ 2·10⁴ is calibration only, unaudited; the box was uncapped; the contrarian's
  objection is NOT decided.
- **G-3 ✓.** K_min AND the w-weighted mean 2D⁺/M′ = 0.041 / 0.014 are both required, and y_ceil is used.
- **G-4 ✓.** "A proved barrier AT THE TWO HEIGHTS … calibration, not T-uniform … bb as single auditor".
- **The nits ✓.** "Not on arXiv/alphaXiv"; a KT per-item pointer (0c, 5e); the keep-copies lesson.

**Verdict.** GATE_RK5 rev 1 is FIT: the gate is NO, with the record entries as worded. Holding or closing RK-5, KT88/CORE text,
phase 2, the optional re-audit and anything public are the user's word.

AI review by bb, NOT an operator read-back.
