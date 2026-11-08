# GATE_RK5 (lead, FINAL rev 1, 2026-11-08, bb FIT REVIEW_GATE_RK5 144951eb → 1e84bc48; after bb REVIEW_GATE_RK5 144951eb G-1..G-4 + nits; pre-edit copy GATE_RK5_d2fb3078.md): round RK-5 against KT-RK5

KT-RK5 is PLAN.md §3 (ff1616ad). It is IN FORCE on bb's FIT (REVIEW_RK5_PLAN ad5fdbb2) and the user's "Approve RK-5" of 2026-11-07.
The plan was built from a blind three-way exchange; the record is rk5/LOG.md. Nothing here is progress on RH.
conjecture1_proved = False. Gate default: NO. This draft goes to bb before anything enters the record.

## 0. The reading in brief

**Result: NO, as expected.** RK-5 consolidated RK-4's open cluster question. It added:
- one proved, scoped barrier (W Arm 1);
- one closed read (D2).

Nothing is excluded and no candidate survives. No STOP was triggered in either track.

## 1. Verdict per track

| Track | Record document (md5) | bb review | Verdict |
|---|---|---|---|
| D2, ζ alignment read | D2/MEMO.md rev 1 8de692c1 (PREREG 92023f0f) | REVIEW_RK5_D2_PREREG b6f8355c (G-6 GO); REVIEW_RK5_D2_MEMO 1b62441a (CONFIRMED, rev 1 PASS) | **FAIL** on the seven sources read; 2 OPEN (not on arXiv/alphaXiv, the fetch rule's hosts); no PASS, no STOP |
| W, band ∃∀ barrier, Arm 1 | W/MEMO.md rev 1 70373c15 (PREREG 1e2e96ea + AMEND 27134d54) | REVIEW_RK5_W_PREREG ad89fc4a (G-6 GO); REVIEW_RK5_W_MEMO 2c242dd7 (standing condition MET) | **BARRIER** (Turán excluded; trimmed class); calibration at two heights; method scope only |
| W, Arm 2 (with Turán) | same | same | **OPEN** (as registered); the ν ≤ 2·10⁴ part is calibration only, unaudited |
| U′ | not run (optional; no slot, and the user did not ask for RK tidying) | — | NOT RUN |

### D2
- **Pre-check (CERTIFIED, Arb prec 320; quadrature and regression FAILS 0).** It is NOT closed by arithmetic at either height.

  | | T = 1e100 | T = 1e1000 |
  |---|---|---|
  | L_ceil | 5.4375 | 7.75 |
  | D | 8.947 | 33.14 |
  | M′ | 431.7 | 4592.5 |
  | δ_req (cycles) | 0.0460 | 0.0271 |
  | K_min (primes) | 31 | 611 |

  bb recomputed these independently by Arb integration, without the closed form.
- **The read.**
  - Calibration only (realisation, almost-all-t, or RH-conditional): GS, Soundararajan, Bondarenko–Seip ×2, AMM.
  - GRH-only: LLS (PASS-CONDITIONAL in form).
  - CERTIFIED trivial at N = y_ceil: Bellotti Thm 1.5.
  - OPEN (no open copy): Graham–Ringrose, Montgomery's GRH Ω.
  - Scored FAIL from the record: CS, DWWZ.
- **Controls.** 5/5 behaved as registered. Predictions P1–P4 were HIT; P2 and P1 at 1e1000 carry no independent weight, because a
  pre-GO look at five rows of the record was disclosed late.

### W Arm 1: the barrier
- **The class.**
  - 𝒟: the multi-height two-bump detectors, 4 nonnegative cosine polynomials (dlVP, Fejér4, EFS4, EFS8), at heights jT;
  - the N-cone;
  - S_L(κ) members off the cone, for L ≤ 29.17 only (PT Cor 1).
  - Turán detectors are EXCLUDED.
- **Where it holds:** T = 1e100 and 1e1000, depths {1, 2, 4}·ε₁ (Littlewood (2.3) rounded up), both profile members.
- **The certificate.** One explicit admissible Gaussian-profile pair lattice Z_ε satisfies 2P(0)(E_prof + ρ) < κ in all 144 cells
  (CERTIFIED in Arb). The minimum slack is 3.10, at the cone under dlVP.
- **The target fires alone** (CERTIFIED) under all four P, both as a 𝒟 member and as a cone member.
- **Admissibility (v3b) passes every clause:** KLN, Bellotti T2 / Thm 1.2 / Lemma 2.1 chain / 2.2, HSW, and the zero-free region.
- **The ∀d half is analytic** (Poisson plus contour shift), uniform in φ, in every centre v, in P and in a. bb audited every load-bearing
  lemma line by line: W-1, W-2, W-3, W-R, W-J, W-P0 (c_pole = 9.5824 < c_crit = 11.2), W-N, W-S and the HSW junction.
- **bb's reproduction.** A re-run copy is byte-identical, with all 458 JSON values equal. bb's own E_prof is 0.05560, below W's
  certified 0.05585.
- **Controls.**
  - (ii) the planted abrupt patch fires 6/6;
  - (iii) passes;
  - WR-2(a) toy test: max ratio 0.71;
  - WR-2(b): 288/288 within the bound (worst 0.967, structural);
  - quadrature FAILS 0;
  - M-C, V-lat and DH reproduce;
  - the Révész shape check passes at 1e1000.
- **Rulings (bb).**
  - The 1e100 named-Beurling DMV check was NOT performed: its registered λ_R range was empty. This is a registration defect, and it
    neither holds nor voids the barrier.
  - The direct cone certificate (in place of the inexact registered reduction) is ACCEPTED, and so is the ρ factor fix.
  - The mid-run code fixes are not a forking path: the window-family results are identical across revisions.
- **Independence.** The audit was bb-only, because the Fable verifier panel hit its usage limit. An independent re-audit is possible
  after Nov 11 if the user wants one.

### W Arm 2
- The barrier inequality is certified for Turán exponents ν ≤ 2·10⁴. Above that the jT′ pole-term bound does not close.
- The registered box had no ν cap, which is a registration defect.
- (R2) is not vacuous: (i′) fires.
- OPEN. The partial result is calibration only.

## 2. What the round established (proposed record entries; method-relative; each scoped)

1. **A band-restricted ∃∀ barrier in the RK window frame at two heights (bb G-1).**
   - **The class.** Every detector in 𝒟 (two-bump, δ ∈ [0.2, log 2]) ∪ N-cone with L ≤ L₁, and S_L(4) off the cone with
     L ≤ 29.17; P ∈ {dlVP, Fejér K₄, EFS₄, EFS₈}; a ∈ [0.75, 1.5]; every base height T′ ≥ 3·10¹² and every centre. Turán detectors
     are excluded (the trimmed class).
   - **The barrier.** One explicit companion configuration (a Gaussian-profile pair lattice) is non-firing on (F ≤ 0 for) every
     detector of that class, at T = 10¹⁰⁰ and 10¹⁰⁰⁰, in the band L ≤ min(8 log log T, 0.95·¼ log(T/2π)), at all registered depths.
   - **Admissibility** is against the stated explicit theorems: KLN, Bellotti, Lemma 2.1/2.2, HSW and Littlewood (2.3).
     - Révész Thm 3 is only shape-checked at 10¹⁰⁰⁰ (implied constant 1).
     - The 10¹⁰⁰ DMV check was not performed.
     - The ε₁ depth sits 4·10⁻⁴ relative above Littlewood's region, whose constant is "communicated by the author".
   - **Novelty.** It is the first ∃∀ barrier in the RK window frame that is certified over the whole detector continuum (every
     centre), with explicit admissibility at the actual depth. NG1 (Y2, PROVED) is an earlier band-limited ∃∀ invisibility for an
     idealised constant-η lattice, and V2-B (GATE_RK4) is a scoped (R2) barrier ("caps").
   - **Meaning.** At these two heights and in this band, no detector of this class can exclude the target zero against companions
     admissible under the stated theorems. It is calibration, not T-uniform. It is method scope, and says nothing about ζ's actual
     zeros.
   - **Relation to RK-4.** It settles the ∃∀ half of RK-4's cluster question for the trimmed class in band. RK-4 V4's joint
     𝒟 ∪ (R2) item stays OPEN (W Arm 2).
2. **Arm 2 is OPEN (bb G-2).** The decider closes only for ν ≤ 2·10⁴ (calibration only, unaudited), and the registered box was
   uncapped. Whether Turán detectors in window currency fire on every admissible Z in band (the contrarian's objection) is NOT
   decided.
3. **D2: no unconditional misalignment theorem in the seven sources read (two OPEN, not on arXiv/alphaXiv) reaches the ceiling's
   range (y_real, y_ceil]** (bb G-3). Moving the ceiling would need both of the following:
   - forced misalignment on at least K_min = 31 (10¹⁰⁰) / 611 (10¹⁰⁰⁰) primes;
   - AND a w-weighted mean of (1 − cos) over (y_real, y_ceil] of at least 2D⁺/M′ = 0.041 / 0.014. A uniform δ ≥ δ_req =
     0.046 / 0.027 cycles on every prime would give that.
4. **The process record.**
   - The blind three-way exchange worked. Its breaches are disclosed in LOG.md.
   - The contrarian's objections changed both tracks before pre-registration.
   - W's post-observation fixes are all disclosed, and none changes a verdict.
   - Two first versions of W's files (w_lib.py, the float-floor version; w_quad.py, the sign-error test) were overwritten without
     copies (disclosed in W §1). The process lesson: keep pre-edit copies of every file that has run.
5. **KT-RK5 per-item scoring.** See W/MEMO.md §8 and the D2 memo's KT table. In particular, 0c: the ∃∀ quantifier is in the result's
   name. And 5e: the in-space controls are (ii), (iii), WR-2(a) and WR-2(b).

## 3. Proposed gate verdict

NO under KT-RK5. There is no exclusion and no candidate. §2.1 is the early-stop (a) form (bb G-4): a proved barrier AT THE TWO HEIGHTS
T = 10¹⁰⁰ and 10¹⁰⁰⁰ (calibration, not T-uniform: KT-RK3 item 2 / PLAN R-4), for the trimmed class. PROVED means W's lemmas, audited by
bb as the single auditor.

## 4. Decisions (the user's)

- **Hold or close.** Hold RK-5 open with RK-2..4, or close it. The user decides.
- **CORE / KT number.** None while held. By round order, KT88.
- **Phase 2** (a Lean statement of W's barrier under 0f) requires the user's word. Its gates are bb's R-9 (freeze first, mirror the
  code, non-vacuity, two kernels, honest seams).
- **Re-audit.** An independent re-audit of W after Nov 11 is optional, on the user's word.
- **Public.** Nothing.
