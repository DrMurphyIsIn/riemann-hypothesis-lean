# RK-5 track D2 (one memo, read-only): the ζ alignment read (RK-3 H0 OPEN 4)

Agent D2, 2026-11-07. Same-session AI work. NOT an operator read-back. bb: CONFIRMED (REVIEW_RK5_D2_MEMO.md d66d6814), with R-1,
R-2 and nits applied in this revision. **conjecture1_proved = False. Nothing here is progress on RH, and nothing here excludes any
zero.**

**Revision 1 (after bb d66d6814).** Pre-edit copy: MEMO_5a938989.md.
- R-1: "seven sources (1–7; 8–9 OPEN)".
- R-2: §3c is relabelled HEURISTIC; §3b's scores do not depend on it; the LLS-under-RH line is borderline HEURISTIC; §6.3 now says
  "at least as strong as (HEURISTIC)".
- Nits applied:
  - the inline δ_req and mutation code shipped as files;
  - full sha256s and licence lines;
  - the every-t long Euler product (GS, AMM);
  - CS and DWWZ scored from the record;
  - the expectation restated;
  - the pre-GO look marked as disclosed late;
  - the DH test input stated precisely;
  - the δ_req definition and mean form;
  - the exact ceiling-moving test;
  - the FC-ζ scope.
- No new computation: no certified number changed. The two shipped scripts are the inline code as run, saved verbatim and not
  re-run.

Binding: rk5/PLAN.md v1.1 ff1616ad (§1 D2, §1a, §3 DT-D2, §4); REVIEW_RK5_PLAN.md ad5fdbb2 (R-8, N-1, the weight ruling);
CONTRARIAN_OBJECTIONS_W_D2.md 2ef4577d; rk4/RULES.md 2fd49512. **PREREG.md 92023f0f** (15:41:43, md5 sent to the lead before any
deciding run). Go: lead, after bb's G-6 PASS (REVIEW_RK5_D2_PREREG.md b6f8355c), with bb's memo nits (1)–(4) and the lead's fetch
rule (open access only).

Labels: PROVED (argued here, unaudited) · CITED-READ (read at source this session, location given) · CITED-RECORD (file:line) ·
CERTIFIED (python-flint 0.9.0 Arb, ctx.prec = 320 set after imports and asserted; every inequality on ball ends) · COMPUTED ·
HEURISTIC · FROM MEMORY (never load-bearing).

**Disclosures.**
- **The pre-GO record look, DISCLOSED LATE.** Before the GO I looked at five rows of rk3/H's CERTIFIED out/ceil_even_0.5.json
  (ρ at L = 5.375, 5.4375, 7.6875, 7.75, 7.8125).
  - Those rows fix L_ceil(1e1000), and D at both heights.
  - I disclosed the look only after the GO (rk5/LOG :11 at 15:44:01, against the GO at :10).
  - The PREREG text was written before the look, but that ordering is only asserted. So P1 (the 1e1000 part) and P2 carry NO
    independent weight: their outcomes were visible pre-GO from the record.
  - In future: disclose any record look before the GO, and timestamp the control scoring (CONTROLS_SCORED.md, md5 to the lead)
    before opening sources. Here the controls were scored in the memo, not in a separate timestamped file.
- **Fetch tool.** Fetches were downloaded with curl from arxiv.org, so that a sha256 exists, and read via pdftotext. This is the
  same open-access host the fetch rule names, but by a different tool. Keep refs/ out of any public bundle.

---

## 0. One screen

1. **Pre-check (CERTIFIED): D2 is NOT closed by arithmetic at either height.** Room is left with a wide margin (M′/D⁺ = 48.3 at
   1e100, 138.6 at 1e1000), so the read was done.
2. **What the ceiling needs (CERTIFIED).**
   - The deficit at L_ceil is small next to the range's weight.
   - In mean form: the w-weighted mean of (1 − cos(T log p)) over p ∈ (y_real, y_ceil] must be ≥ 2D⁺/M′ = 0.0414 (1e100) or 0.0144
     (1e1000).
   - Equivalently, a UNIFORM misalignment δ_req(M′) = 0.0460 or 0.0271 cycles on every prime of the range closes it. Both are below
     1/20.
   - No single prime can close it: s_max = 0.302 against D = 8.947 (1e100), and 0.0566 against 33.14 (1e1000).
   - It takes at least K_min = 31 (1e100) or 611 (1e1000) primes at full swing.
3. **The read: DT-D2 = FAIL on the seven sources read (1–7; 8–9 OPEN).** Each is one of:
   - a realisation result (calibration);
   - RH/GRH-conditional;
   - almost-all-t at polylog length;
   - trivial at the range.

   Bellotti's explicit VK bound is CERTIFIED trivial at N = y_ceil: bound/N = 8.796 (1e100), 8.798 (1e1000).
4. **OPEN residue.** Graham–Ringrose and Montgomery's GRH Ω are not on arXiv/alphaXiv (the fetch rule's hosts); other open hosts
   were not searched. Under the fetch rule they score OPEN.
5. **No PASS, no STOP, no presumptive error.** Nothing was claimed at y ≤ y_real.
6. **Controls: 5/5 score as registered** (§3a).
7. **Predictions.** P1–P4 are HITs; P1 (the 1e1000 part) and P2 carry no independent weight (disclosure above). The expectation:
   **HIT on FAIL-on-read, with an OPEN residue of 2 sources.** How mixed outcomes aggregate was not registered.
8. **Cost:** about 10 CPU-s (pre-check 8.8 s, quadrature 0.15 s, y_real and VK under 1 s). Disk 592 KB. No process left running.

---

## 1. Objects (PREREG §0, unchanged)

- **Frame (A), per bb's ruling.** W_T(φ) = POLE_T + (1/2π)∫|φ̂|²Ω(T + u)du − Σ_n w_n cos(T log n), with
  w_n = Λ(n)n^{−1/2}·2C_φ(log n) (CITED-RECORD rk4/M/MEMO.md:94; rk3/H/MEMO.md:88–102).
- **Witness.** φ = cosh(ηv)1_{[−L,L]}, η ∈ {0.45, 0.5, 0.55}, with the aligned member c ≡ Λ. C_φ ≥ 0, so w_n ≥ 0, and
  ρ(L) = Σ_{n<e^{2L}} w_n/‖φ‖².
- **Corollary O′_T** (CITED-RECORD rk3/H/MEMO.md:176–178). If W_T(φ) ≥ 0, then Σ w_n(1 − cos(T log n))/‖φ‖² ≥ m, where m is the
  aligned member's negativity.
  - Lemma H5 gives m ≥ D := ρ − log(T/2π) − E⁺.
  - Lemma H3 gives m ≤ D⁺ := ρ − log(T/2π) + E_lower.
  - The misalignment sum must therefore reach at least D, and reaching D⁺ suffices to cover the true margin.

## 2. Step (1): the arithmetic pre-check (CERTIFIED; d2_precheck.py 4a91b16d, out/pre.out f5ce21f3, out/pre.json 7c67a77d)

**Validation first.**
- **Quadrature (rk4/RULES rule).** C_φ(a) and C0 (rk3/H closed forms, copied verbatim) were tested against Arb rigorous integration
  of the defining ∫φ(x)φ(x + a)dx at 12 points: L = 0.5, 1, 5.4375 and 7.75, with a from 0 to 15.4. **FAILS 0** (out/quad.out
  6cf271f1).
- **Mutation check** (mutation_check.py a0f9f05b, the inline code as run). A 1e−40 relative perturbation of the closed form, and a
  1e−30 shift of a, are both rejected, so the test is not vacuous.
- **Regression against rk3/H.** ρ(5), ρ(5.4375) and ρ(8) at η = ½ match the CERTIFIED rk3/H values to within 1e−11 relative.
  **REG FAILS 0.** rk3/H ships no test file, so this regression is the substitute.
- **The "min" in L_ceil.**
  - The record ρ is nondecreasing on the grid for all three η.
  - At the grid point below L_ceil, no witness certifies (best margin upper end −5.09 at 1e100, −107.67 at 1e1000).
  - Every smaller grid L has ρ_hi below that point's ρ, which is below log(T/2π).

**Results** (y_real from out/yreal.out 1ae973d8; witness η = ½ at both heights).

| | T = 1e100 | T = 1e1000 |
|---|---|---|
| log(T/2π) | 228.42063 | 2300.74722 |
| L_ceil | 5.4375 | 7.75 |
| y_real (STOP boundary) | 388 | 5850 |
| y_ceil = max n < e^{2L_ceil} (the record's 52839 is e^{10.875} rounded) | 52,838 | 5,389,698 |
| ρ(L_ceil) | 237.367537239 | 2333.882903601 |
| **(a) D = ρ − ℓ − E⁺** (= D⁺ to 1e−11; E± < 1e−40) | **8.946905006** | **33.135687673** |
| **(b) M, all n ∈ (y_real, y_ceil]** (the conservative CLOSED rule) | 434.983420 | 4596.306304 |
| **(b′) M′, n = p^k with p > y_real** (the true maximum, bb nit 1; primes only, since no p^k, k ≥ 2, p > y_real lies below y_ceil) | **431.700825** | **4592.533739** |
| M′/D⁺ | 48.25 | 138.60 |
| (c) s_max (one prime at full swing) | 0.30208 at p = 389 | 0.056562 at p = 5851 |
| K_min (primes, largest swings first) | 31 | 611 |
| 2D⁺/M′ (required weighted mean of 1 − cos) | 0.0414 | 0.0144 |
| δ_req(M′), the headline (uniform ‖T log p/2π‖) | 0.0459840 | 0.0270705 |
| δ_req(M), PREREG §2(c)'s definition | 0.0458089 | 0.0270593 |
| **Decision** | **room left** (M_lo > D⁺_hi) | **room left** |

- **δ_req.** The headline uses M′ (bb's N-1). PREREG §2(c) defined δ_req with M, and both are given. Computed by dreq_mprime.py
  79d6cff4 (the inline code as run) into out/dreq_mprime.out 9410d306.
- **K_min.** d2_precheck counts K_min as the first certified crossing of D⁺, sorting the largest swings first. Strict minimality is
  CERTIFIED by bb's verifier: the top 30 sum to 8.722 < 8.947, and the top 610 to 33.096 < 33.136.

**Reading (PROVED from the table).**
- The contrarian's "Σ1/p ≈ 0.6 / 0.95" bound was set in frame (B). In frame (A), with bb's weights, a full misalignment of the
  range can move the form by 432 / 4593 against a deficit of 8.9 / 33. So the range is NOT too light to matter.
- The deficit is small: about 4% (1e100) or 1.4% (1e1000) of the form's archimedean level. Hence the small required mean.
- ζ's true phases at the record's cells are far from aligned (FC-ζ, rk3/H/MEMO.md:343, CITED-RECORD). FC-ζ was measured only at
  those cells, T ≤ 1e20 and L ≤ 4.25, not at 1e100 or 1e1000.
- The question D2 asks is whether any unconditional theorem forces the needed misalignment at EVERY T.

## 3. Step (2): the read, scored by DT-D2

### 3a. Controls, scored before the sources

Scored in this memo; no separate timestamped file (see the disclosures).

| control | statement | registered | scored |
|---|---|---|---|
| Positive 1 | Cor O′_T under RH (rk3/H :176–184). Misalignment Σ w(1 − cos) ≥ m at every T, explicit via Theorem O_T | PASS-CONDITIONAL | **PASS-CONDITIONAL** ✓ |
| Positive 2 | F-5 (rk3/F :240–252). Split and non-split places of degree dividing m at q^m ≍ (2g)², from Weil, unconditional | PASS | **PASS** ✓ in the FF frame |
| Negative 1 | H-R, Theorem R (rk3/H :218–235). Dirichlet realises alignment on p ≤ y at t ≤ t₀q^{π(y)} | calibration | **calibration** ✓ |
| Negative 2 | DH by name. The test input, precisely: "beyond-ceiling positivity derived from a functional equation of ζ-type plus a Dirichlet series with \|a(n)\| ≤ C·Λ-type size bounds, using no Euler product". DH meets that input (FE; \|a(n)\| ≤ 1, Λ_DH(3) = −0.31209, orth2/tensor/MEMO.md:182). It does NOT meet a literal \|c(n)\| ≤ Λ(n), since \|c_DH(4)\| = 1.442 > Λ(4) (rk3/H :338) | FAIL (scope) | **FAIL (scope)** ✓. DH has off-line zeros, so such an input proves too much |
| DMV | The test input: "misalignment from ℚ-linear independence of {log p} (Kronecker) alone". Generic Beurling primes are Kronecker-alignable on any finite set | FAIL (scope) | **FAIL (scope)** ✓. A valid input must use integer-prime arithmetic |

### 3b. Sources (URL or location, date, full sha256 of the file read)

**These scores rest only on the CITED-READ statements in this table. They do not depend on §3c.**

| # | source | where read | what it gives (CITED-READ) | DT-D2 |
|---|---|---|---|---|
| 1 | Granville–Soundararajan, math/0501232 | rk4/M/refs/math_0501232.txt (on disk) | **p. 1 (:16–21):** the best unconditional upper bound is Vinogradov's \|ζ(1 + it)\| ≪ (log t)^{2/3}; Littlewood's Euler product to log²t holds under RH. **Lemma 2.1 (:108–125):** the polylog Euler product, GIVEN a zero-free rectangle. **Lemma 2.2 (:155–166) and Prop 3.2 (:210–216):** the short products, for all t outside an exceptional set. **Proof of Thm 2 (:792–799):** an EVERY-t product for T^{1/10} ≤ \|t\| ≤ T, but with the long length exp((log T)^{10}). **Thm 1:** frequency (measure). **Thm 2 (:80–83), Lemmas 6.1 and 6.2 (:755–760):** realisation | **FAIL** for D2. The every-t product is far too long to say anything about p ≤ y_ceil; the short products are almost-all-t. Thm 2 and the lemmas are realisation (calibration = H-R) |
| 2 | Soundararajan, 0708.3990 | wall3/R/refs (on disk) | **Thm 1 (:13–20):** some t ∈ [T, 2T] with \|ζ(½ + it)\| ≥ exp((1 + o(1))(log T/log log T)^{1/2}), by resonance. **:33–40:** Montgomery's RH Ω, quoted | **calibration.** The resonator realises a weighted bias, not an alignment |
| 3 | Bondarenko–Seip, 1507.05840 | wall3/R/refs (on disk) | **Thm 1 (:31–40):** some t ∈ [T^β, T] with \|ζ(½ + it)\| ≥ exp(c(log T log₃T/log₂T)^{1/2}). **Thm 2:** GCD sums | **calibration** |
| 4 | Bondarenko–Seip, 1704.06158 | wall3/R/refs (on disk) | **Thm 1 (:32–40):** the same, with constant 1 + o(1). **Thm 2 (:127):** S(t) Ω-results assuming RH | **calibration**; Thm 2 conditional |
| 5 | Bellotti, 2306.10680 | wall3/P/refs (on disk) | **Thm 1.5 (:329–331):** S(N, t) ≤ 8.7979 N^{1−1/(132.94357λ²)}, λ = log t/log N, N ≤ t | **FAIL (trivial).** CERTIFIED at N = y_ceil, t = T: bound/N = 8.796295 / 8.797854 > 1, so there is no information (vk_check.py db7f41d5, out/vk_check.out cb68a157). HEURISTIC side note: with the constant set to 1, the relative saving would be 1.8e−4 / 5.3e−6, against a required mean of 0.041 / 0.014 |
| 6 | Lamzouri–Li–Soundararajan, 1309.3595v3 | https://arxiv.org/pdf/1309.3595, fetched 2026-11-07 20:46 UTC; licence http://arxiv.org/licenses/nonexclusive-distrib/1.0/ | **Abstract (:9–18):** everything is conditional on GRH. **Thm 1.1 / Cor 1.1 (:61–81):** least quadratic non-residue < (log q)² on GRH. **:180–189:** \|ζ(1 + it)\| ≤ 2e^γ(log log t − log 2 + ½ + 1/log log t), assuming RH. **Lemmas 3.1 (:579–590) and 5.1 (:1101):** unconditional, but they force nothing | **PASS-CONDITIONAL in form on the χ face only** (Thm 1.1 / Cor 1.1; that face is dropped from RK-5). The ζ-face conditional forcing on record is Cor O′_T. **Not a PASS** |
| 7 | Aistleitner–Mahatab–Munsch, 1703.08315v2 | https://arxiv.org/pdf/1703.08315, fetched 2026-11-07 20:47 UTC, found via the arXiv API (out/arxiv_api_queries.txt); licence http://arxiv.org/licenses/nonexclusive-distrib/1.0/ | **Lemma 1 (:143–150):** an EVERY-t product ζ(1 + it; Y) with Y = exp((log T)^{10}), for T^{1/10} ≤ \|t\| ≤ T. **Thm 1 (:84–88):** max over t ∈ [√T, T] of \|ζ(1 + it)\| ≥ e^γ(log₂T + log₃T − C). **:93–96:** the upper bound is still Vinogradov's (log t)^{2/3} | **calibration** (realisation) |
| 8 | Graham–Ringrose (1990) | not on arXiv/alphaXiv (the API query returned 0 entries; out/arxiv_api_queries.txt); other open hosts not searched | not read | **OPEN** |
| 9 | Montgomery's GRH Ω (1971 LNM 227; 1977 ζ Ω) | the same: 0 entries; other open hosts not searched | not read | **OPEN** |
| R1 | Chandee–Soundararajan, 0908.2008 | CITED-RECORD rk3/H/MEMO.md:208–210 (not re-read) | Under RH, log\|ζ(½ + it)\| ≤ (log 2/2 + o(1)) log t/log log t | **FAIL** (RH-conditional), scored from the record |
| R2 | Dong–Wang–Wang–Zhang, 2608.31060 | CITED-RECORD rk3/H/MEMO.md:214–216 (not re-read) | Inverse theorem for exp((log T)^{1/2}) ≤ x ≤ T^{1/2} | **FAIL.** Its range starts above y_ceil; scored from the record |

**Full sha256 of the files read.**
- 1: math_0501232.txt 8bbd659b06c46134df736462610c8c5f24200d508d408d2a6e22d6787534810f
- 2: 0708.3990.txt fe691ac1849fd7be4a3d8d2f94da3f9bbbb5af3c3b2540ddbd513a13b8b4d579
- 3: 1507.05840.txt c1ce50b74326915064143680735195a1e07e22c4340ec88c6382f2fad51c8a9c
- 4: 1704.06158.txt e2905c682dc26455b65d503e992768f45d91171ca107ddd3e83c91e4697e0825
- 5: 2306.10680.txt f62d813cc17bd5c7db663050d9ea985abbe8c15ae5de4b1898708bdfd411d996
- 6:
  - pdf 692b7fe38d883cf3503e247b0ebcd0c092c7e7267b06488adb9f40d45095b5a8
  - txt d45e1ac61d95cb5433732eb6c77a2990761794afd0b7f8b521659f45cc8f43f7
- 7:
  - pdf a99d0f955a75d7618d6368f3700ba3c982bfff27a82aa0d48f54a53046b489f1
  - txt 465eb0e9ac5aaae4bd7613ac88fc8b9c432ebf25040af7b4be46f4fe69f814ce

**Discovery searches.** Three alphaXiv discover_papers queries (AMM by name; pretentious distance / short Euler product / alignment
of p^{it}; effective Kronecker lower bounds on alignment heights) surfaced no unconditional per-T misalignment or alignment-height
theorem in (y_real, y_ceil]. The hits were realisation results, large-value density estimates (GM 2405.20552, already in the
record), and 2412.00766 (abstract only; not read, not scored). Search hits are not CITED-READ.

### 3c. Why the read inputs miss the range (HEURISTIC; §3b's scores do not depend on this section)

The section argues why each read input misses the range. It does not claim that these routes are exhaustive.
- **(i) A pointwise bound on a Dirichlet polynomial over the range.**
  - A forcing bound must beat N in some block of length N ≤ y_ceil.
  - The best read bound (Bellotti 1.5) is 8.8N there, which is trivial (CERTIFIED).
  - Its form N^{−1/(cλ²)} with λ ≍ log T/log log T gives a ratio → 1, i.e. a saving → 0, of size exp(−O((log log T)³/(log T)²)).
    That is the VK gap of rk3/H/MEMO.md:243–245.
- **(ii) A |ζ(1 + it)| upper bound, plus an Euler-product approximation.**
  - The unconditional every-t products (GS :792–799; AMM Lemma 1) need length exp((log T)^{10}), far beyond y_ceil. The polylog
    products are almost-all-t (GS Lemma 2.2, Prop 3.2) or need a local zero-free rectangle (Lemma 2.1).
  - Full alignment to y_ceil gives a size ≈ e^γ log y_ceil (FROM MEMORY, Mertens). That is far below the unconditional
    (log t)^{2/3} (GS p. 1; AMM :95).
  - **Borderline (HEURISTIC):** under RH, full alignment on p ≤ y_ceil sits only 0.17% (1e100) / 0.94% (1e1000) above the LLS bound
    before tail and error terms (bb's verifier, Arb). So "the LLS bound bites" is NOT established here. The ζ-face RH-conditional
    forcing on record is Cor O′_T.
- **(iii) An alignment-height lower bound** (Baker-type, integer-specific). FROM MEMORY: Baker's bounds forbid alignment only to
  accuracy δ ≲ t^{−C}. No read source contains such a bound.
- **The resonance and Ω literature (sources 2, 3, 4, 7) runs the other way.** It realises large values: calibration by construction.
  - Soundararajan's resonator sits on primes in and beyond (y_real, y_ceil] and realises a weighted bias, not an alignment.
  - For AMM and GS only (HEURISTIC): the realised scale e^γ(log₂T + log₃T − C) corresponds to y ≍ log T·log₂T. That pushes y_real
    by constants at most.

### 3d. DT-D2 score

- **FAIL on the seven sources read (1–7).** Nothing goes beyond the trivial VK bound at N = (log T)², which is CERTIFIED trivial at
  y_ceil at both heights. CS and DWWZ score FAIL from the record.
- **OPEN residue:** sources 8 and 9.
  - FROM MEMORY, not load-bearing: both are realisation-direction results, so they would be calibration.
  - They are left OPEN as the rule requires.
- **No PASS** (so no STOP), and no claim at y ≤ y_real.
- **The ceiling-moving test (bb nit 2), stated exactly** for any future PASS that forces ‖T log p/2π‖ ≥ δ₀ on a prime set
  S ⊂ (y_real, y_ceil]. The PASS is ceiling-moving
  - if (1 − cos 2πδ₀)·Σ_{p∈S} w_p/‖φ‖² ≥ D⁺ (sufficient);
  - and only if the same sum is ≥ D (necessary).
  - Necessary consequences: |S| ≥ K_min (31 / 611) and δ₀ ≥ δ_req(M′) (0.0460 / 0.0271).
  - One forced prime buys at most s_max = 0.302 / 0.0566.

## 4. PREREG predictions against outcomes

| prediction (PREREG 92023f0f §2) | outcome |
|---|---|
| P1. L_ceil(1e100) = 5.4375, y_ceil = 52839; L_ceil(1e1000) = 7.75 (7.6875–7.8125), y_ceil ≈ 5.4e6 | **HIT.** 5.4375 and 7.75. The integer y_ceil is 52838; the record's 52839 is rounded. 5,389,698. **The 1e1000 part's outcome was visible pre-GO from the record; the order is asserted only; no independent weight** |
| P2. D(1e100) ∈ (0, 15]; D(1e1000) ∈ (0, 160] | **HIT** (8.947; 33.14). **Outcome visible pre-GO from the record; the order is asserted only; no independent weight** |
| P3. M ≥ 100 / ≥ 1000, M/D⁺ ≥ 10, pre-check does not close | **HIT** (435.0 / 4596.3; 48.6 / 138.7) |
| P4. s_max < D⁺ and K_min ≥ 10 | **HIT** (0.302 < 8.95, K = 31; 0.0566 < 33.1, K = 611) |
| D2: FAIL on the sources read 0.85 / OPEN 0.13 / PASS 0.02 | **HIT on FAIL-on-read; OPEN residue (2 sources).** How mixed outcomes aggregate was not registered |

## 5. KT-RK5 scoring (PLAN §3; KT-RK4 by reference)

| item | status |
|---|---|
| 0 Statement exact | No exclusion and no theorem about ζ claimed. Pre-check numbers are CERTIFIED at T = 1e100 and 1e1000 only (grid points, calibration; no all-T claim) |
| 1 Labels | Every step labelled. Load-bearing: rk3/H Theorem O_T / Lemmas H3, H5 (CITED-RECORD, bb ✓ there); the quadrature-tested closed forms; the CITED-READ statements in §3b. §3c is HEURISTIC and not load-bearing. FROM MEMORY only in §3c (ii)/(iii) and §3d's note on sources 8–9 |
| 3 No circularity | No input on ζ's phases is used. The pre-check is about the aligned member and the form's weights only |
| 5 Calibration | Five controls, all scored as registered (§3a) |
| 6 Known limits | Consistent with VK (trivial at polylog length), with the Ω/resonance literature (realisation), and with RH ⇒ Cor O′_T |
| 7 Governance | Written only in rk5/D2/. No git, no Lean, no subagents. bb CONFIRMED (d66d6814). Nothing leaves the team without the user's word |

**(Derived sign lost), CORE :104–127.**
- (i) is avoided: no multiplicative-weight form appears.
- (ii) The only sign is the archimedean completion log(T/2π). The pole is negligible (E± < 1e−40 here).
- D2 measures how much prime-side MISALIGNMENT would be needed to keep the sign past L_ceil (D = 8.9 / 33.1). It finds no
  unconditional source of it in the literature read.
- No prime-derived sign is constructed.

## 6. OPEN

1. **Graham–Ringrose and Montgomery's GRH Ω.** Unread: not on arXiv/alphaXiv, and other open hosts not searched. The lead may
   authorise another route.
2. **Alignment-height lower bounds of Baker / effective-Kronecker type** at δ ≈ 0.03–0.05 and y ∈ (y_real, y_ceil]. None was found.
   Whether any exists beyond the δ ≲ t^{−C} regime is not settled by this read.
3. **A weighted-mean statement.** The ceiling needs only a weighted MEAN misalignment (2D⁺/M′ = 0.041 / 0.014), not a forced
   prime. An unconditional lower bound for Σ_{p∈(y_real,y_ceil]} w_p(1 − cos(T log p)) at every T is the precise target.
   - It is open in the read sources.
   - It is at least as strong as a non-trivial pointwise saving over that range (HEURISTIC, §3c (i)).
4. **The pre-check is at L_ceil only.** Beyond L_ceil, both D and M grow like ρ(L) ~ e^L (SKETCH, not computed).
   - M ≈ 2(ρ − ρ_≤y_real), with ρ_≤y_real bounded by about Σ_{n≤y_real} 2Λ(n)n^{−1/2} < log(T/2π) at both heights.
   - So M > D should persist, with M/D → 2, and arithmetic would not close D2 at larger L either.
   - δ_req rises towards ¼ there.
5. **The 1e1000 L_ceil uses the sieve to e¹⁶.** Heights with L_ceil > 8 (log(T/2π) ≳ 3000) are out of range (rk3/H OPEN 5).

## 7. Files (rk5/D2/; md5 first 8)

- **Pre-registration.** PREREG.md 92023f0f.
- **Memo.** MEMO.md (this revision). Pre-edit copy MEMO_5a938989.md.
- **Code.**
  - yreal.py be5a2a11;
  - d2_precheck.py 4a91b16d, with as-run copy d2_precheck_4a91b16d.py. Verbatim rk3/H functions from h0_run.py b00d5394;
  - vk_check.py db7f41d5.
- **Code shipped in rev 1** (the inline code as run, saved verbatim, not re-run): dreq_mprime.py 79d6cff4; mutation_check.py
  a0f9f05b.
- **Outputs.**
  - out/yreal.out 1ae973d8;
  - out/quad.out 6cf271f1;
  - out/pre.out f5ce21f3;
  - out/pre.json 7c67a77d;
  - out/dreq_mprime.out 9410d306;
  - out/vk_check.out cb68a157;
  - out/arxiv_api_queries.txt 8d9841ac (rev 1: the transcribed API queries and licence lines; WebFetch summaries, not raw XML).
- **Fetched (full sha256 in §3b).** refs/1309.3595.{pdf,txt}; refs/1703.08315.{pdf,txt}. Keep these out of any public bundle.
- **Environment.** python-flint 0.9.0 ([local venv]), prec 320, BLAS/OMP/MKL threads 1, one worker.
