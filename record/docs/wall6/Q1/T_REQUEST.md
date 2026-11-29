# T_REQUEST from WALL-6 / Q1 (2026-10-15)

From track Q1 (the quasicrystal dictionary, `dictionary.md` §4.2), for wall3-T-telperion. The lead asked for this
request. conjecture1_proved = False. Nothing here is progress on RH.

The analytic claims are PROVED in dictionary.md §4.2; the numbers are COMPUTED in `q1_dictionary.py` part 3 (mpmath,
30 digits). Certification would upgrade G's zero from "certified root of P (E's ARB moduli) + float bound on ζ(s0)" to
ARB.

## R1. The object G = ζ(s)·Z_fake(3^{−s})

**Closed form.**

    G(s) = ζ(s) · P(T) / ((1 − T)(1 − 3T)),   T = 3^{−s},   P(T) = 1 − 2T + 9T² − 6T³ + 9T⁴.

- P is WALL-3 E's bb-verified, T-certified genus-2 fake (`wall3/T/certs/E_ff_fake.cert.json`).
- The same P is in fakes_library as `P_FAKE`, used by the entries `FF` (= Z_fake(3^{−s})) and `H` (= ζ·P(3^{−s})).
- So G = ζ × the `FF` entry: `s.zeta() * _ff(s)` in fakes_library's conventions.

**Poles, all simple unless stated. Please declare them.**
- s = 1, **double**: the pole of ζ together with Z's pole at T = 1/3.
- s = 1 + 2πik/log 3, k ≠ 0: from T = 1/3.
- s = 2πik/log 3, every k ∈ ℤ, k = 0 included: from T = 1. ζ(0) = −1/2 ≠ 0, so s = 0 is a genuine pole.
- None of these lies in the strip 3/5 ≤ Re s ≤ 19/20. A region like the `FF` entry's, [3/5, 19/20] × [−10^6, 10^6],
  is pole-free, and the declared-pole list there is empty.

**Requests.**
- **(a) Winding-1 boxes, prec 128 with a recheck at 192.**
  - B+ = [0.8747, 0.8749] × [1.1848, 1.1850], around s0 = 0.8747916038425236 + 1.184895153117147i.
  - B− = its conjugate, [0.8747, 0.8749] × [−1.1850, −1.1848].
  - COMPUTED: |G(s0)| = 4e−32; |G(s0 + 1e−8)|/1e−8 = 1.16454, so the zero is simple; |ζ(s0)| = 0.890945.
  - B+ is the box already registered for `FF` and `H`.
- **(b) Zero count (optional cross-check).** Count zeros of G in [3/5, 19/20] × [1/20, 13]. The expected count is **5**:
  - the periodic rows Re = 0.874792, Im = ±1.184895 + 5.719202k, give Im 1.1849, 4.5343, 6.9041, 10.2535 and 12.6233;
  - ζ has no zeros with |t| < 14 (classical).
- **(c) FE ball check (optional).** Check Λ_G(s) = π^{−s/2}Γ(s/2)·3^{s}·G(s) against Λ_G(1 − s) at a few points.
  COMPUTED: ≤ 2.7e−30 at 0.3 + 7.1i, 0.71 + 23.4i and −0.4 + 51i.
- **(d) Weights (EXACT, no Arb needed).** c(3^k)/log 3 = 1 + N_k, with N_k = 3^k + 1 − p_k, where p_k are the power sums
  of P's inverse roots. These are 3, 25, 57, 37, 3, 703, 3783, …. Positivity for every k is PROVED in dictionary.md
  §4.2, Lemma G0, from E's ARB root moduli (m ≥ 6) and exact integers (m ≤ 10). If T wants to upgrade it, the only
  real-number input is the pair of moduli bounds r1 < 2.6145 and r2 < 1.1475. Off the prime 3 the weight is
  c(p^k)/log p = 1.

**Relation to D2's H = ζ·P_fake(3^{−s}) (lead's note; recorded in dictionary.md §4.2).**
- The local factors at 3 differ:
  - G keeps the fake's full local zeta, P(T)/((1 − T)(1 − 3T)), so its local factor at 3 is
    P(T)/((1 − T)²(1 − 3T));
  - H keeps only the numerator P(T), so its local factor is P(T)/(1 − T).
- The weights at 3 differ: H has 1 − p_k, which is sign-indefinite (−1 at k = 1); G has 1 + (3^k + 1 − p_k), which is
  a positive integer.
- The difference is exactly the denominator's 1 + 3^k. That is the price: the 3^k term is the pole row on Re s = 1,
  and the 1 is the row on Re s = 0.
- So **G gains positive integer Λ-weights and loses the single pole**, while H keeps the single pole and loses
  positivity. dictionary.md §4.2, Lemma G1, shows this trade-off is forced for single-prime rational grafts.

**Suggestion, the library's call:** register G in fakes_library next to `H`, with region [3/5, 19/20] × (±10^6),
zero_box B+, and ingredients:
- EP: partial (ϑ = 1);
- positivity: has;
- integer_coefficients: has;
- FE and Gamma: has (Γ_ℝ, q_F = 9);
- density: lacks;
- R: lacks.
