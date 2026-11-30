# CM58-1: a numerical check of the two-character identity behind Gonçalves's Remark 6 pair (χ5, χ8)

Date: 2026-11-29. A WALL-6 remark. Not a GRH test and not progress on RH.

## Record line (the auditor's wording)

CM58-1 (2026-11-29): the two-character explicit-formula identity behind Gonçalves's Remark 6 pair (χ5, χ8), in our
normalization, agrees with computed zeros to 1e-31 at three Gaussian widths (floating point; zero counts to height 120
in the Arb class). Checks the formula's constants only; the crystalline-pair reading stays conditional on GRH.

## What was checked

- Characters: χ5 = (·/5) and χ8 = (8/·), the real even primitive characters of conductors 5 and 8; control χ−4, the
  odd real primitive character of conductor 4.
- Test functions: h_σ(r) = exp(−r²/(2σ²)), g_σ(u) = (1/2π) ∫ h_σ(r) e^{−iru} dr, for σ = 2, 5, 10.
- The identity, for two even primitive real characters, summing over all nontrivial zeros ρ = 1/2 + iγ:

  Σ_{ρ1} h(γ1) − Σ_{ρ2} h(γ2) = log(q1/q2) g(0) − 2 Σ_{n≥2} Λ(n) (χ1(n) − χ2(n)) n^{−1/2} g(log n).

  It is the difference of the single-character explicit formulas

  Σ_ρ h(γ) = (1/2π) ∫ h(r) [ log(q/π) + Re ψ(1/4 + a/2 + ir/2) ] dr − 2 Σ_{n≥2} Λ(n) χ(n) n^{−1/2} g(log n)

  (a = 0 even, a = 1 odd), whose Γ-terms cancel for two even characters. The identity is unconditional; GRH adds only
  the reading of the left side as a signed measure on ℝ.
- Source for the normalization: Gonçalves, arXiv 2312.11185, §8.5 (the display for a primitive, real, even χ of
  modulus N). With h = φ̂, φ̂(t) = ∫ φ(x) e^{−2πixt} dx, one has φ(u/2π) = 2π g(u), and the display becomes the formula
  above for a = 0, except for a term −2∫φ(t) cosh(πt) dt. We read that term as a slip in the source (a non-principal
  χ gives no pole); the check below agrees with the formula without it.

## Result (one run; script md5 b807408df23608542d479389e1fd1676)

- Zero gates (Arb interval arithmetic, a segment-enclosure winding count; not a kernel proof):
  - L(1/2, χ) ≠ 0 for all three characters.
  - Up to height 120 the nontrivial zeros number 136 (χ5), 154 (χ8) and 128 (χ−4). Each count equals twice the
    number of certified sign changes of the Hardy-type function on (0, 120], so every nontrivial zero below that height
    is simple and on the critical line. These zeros are long known; this is not new.
- Identity checks (mpmath floating point, 40 digits; pass rule 1e−20):
  - C3, each single-character formula (χ5, χ8) at σ = 2, 5, 10: |difference| < 1e−31.
  - M1, the pair identity (χ5, χ8) at σ = 2, 5, 10: |difference| < 1e−31.
  - C1, detection: deleting the zeros ±γ1 (γ1 ≈ 6.64845334473 for χ5) moves the balance by −2h_σ(γ1), to within 1e−31.
  - C4, wrong pair: replacing χ8 by the odd χ−4 breaks the even–even identity by the registered amount
    (1/2π) ∫ h(r) [Re ψ(1/4 + ir/2) − Re ψ(3/4 + ir/2)] dr, to within 1e−31: −0.48546, −0.49753, −0.49938 at σ = 2, 5, 10.
  - Tail bounds: zero side about 9e−30, prime side at most 7e−32. The zero-counting constants (Trudgian, Math. Comp. 84
    (2015)) were used from memory with a factor-10 margin.

## Limits (part of the record)

- Not a GRH test: the identity holds whether or not GRH is true. Not progress on RH.
- The identity checks see only zeros whose weight exceeds 1e−20: γ up to about 19, 48 and 96 at σ = 2, 5, 10.
  Completeness and on-line status up to height 120 rest on the zero gates alone.
- Arb-class counts, floating-point sums, one run; no independent recomputation.
- M1 equals C3(χ5) − C3(χ8), and C1's error equals M1's, so the independent content is C3 and C4.
- The prime side is really exercised only at σ = 2 (34 to 38 terms above 1e−20; at σ = 10 the χ8 side has none).
- The cosh slip is our reading of the source, not the source's statement.

## Files (internal team tree; md5)

- PLAN_CM58.md 56aa08bb9e31e2ba8c61834472440bd9 (plan v0.3.2, reviewed by the auditor: FIT).
- cm58_check.py b807408df23608542d479389e1fd1676 (the frozen script, reviewed by the auditor).
- RESULT_A.txt 8d4fbf86c6073b029d5ffb8a5142af2b; RESULT_B.txt 0ac8bcdc85f81cf69d871d0c4f681f19.
- zeros_chi5.json e9c6a22af6af6aff5317caa4b98ce903; zeros_chi8.json a175049c11ba2d768fda6ee39bd83f12;
  zeros_chi-4.json 3bd31423798157d0f4098eee9f33c96f; zeros_chi5_A.json bee092aa7bd6b401c80c52c7e3570beb.
- Reviews: plan v0.1 74b766b8, v0.2 fb4eb841, script 672d8abb, result 40f78c3e.
