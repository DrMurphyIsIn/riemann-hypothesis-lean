# PAR-1 track B1b: where the zero-density chain uses its coefficients (lead, 2026-10-20; rev 3)

conjecture1_proved = False. AI work. bb's REVIEW_B1b (a9e737ac): PASS after B1–B3, applied in rev 2 (pre-edit copy
B1b_map_pre_rev2_a2b090c5.md); Addendum 1 (d8005a9a): R1, N1 and N3, applied in this rev 3 (pre-edit copy B1b_map_pre_rev3_b0c5cadf.md). Nothing here is progress on RH. KT-PAR1 v3 IN FORCE (PLAN 033c93b5). This is
B1b, written by the lead from the record before the subagent reset. **B1a (B1a_sieve.md rev 2) is now done, which lets B3 state 𝒮-premise
arguments; scoring still needs the twin's level at source and Maynard–Pratt Lemma 24. This file only maps.** Labels: CITED-READ (file:line), RECORDED (anchored record), PROPOSED (the
lead's reading, for review), FROM MEMORY.

**Terminology warning.** In the zero-density papers "Type I" and "Type II" name two kinds of ZERO (by which part of the
zero-detecting sum is large). They are not the sieve's Type I and Type II SUMS (linear and bilinear forms). This file writes "Type I
zero" / "Type II zero" for the former, and "Type I sum" / "Type II sum" for the latter.

## 1. The chain, step by step

Sources:
- GM = Guth–Maynard, as read in LV-1 (lv1/L0/baseline.md, CITED-READ there, GM line numbers quoted).
- TTY = Tao–Trudgian–Yang, arXiv:2501.16779, text at lv1/L0/papers/2501.16779.txt (read this session at the lines given).
- M1/M2 = MQ-1 (mq1/M1/target.md; mq1/M2/attempt.md).

| step | what it uses about coefficients | anchor | label |
|---|---|---|---|
| (1) Approximation at a zero: Σ_{n≤T} n^{−ρ} ≪ T^{−1/2} | ζ's approximate functional equation; coefficients all 1 | TTY :1290–1294 | CITED-READ |
| (2) Split: Type I zero (a long smooth piece T^{δ₁} ≤ n ≤ T is large) or Type II zero (the short piece n ≤ T^{δ₁} is small) | none | TTY :1296–1312 | CITED-READ |
| (3) Type I zero → large values of a smooth ζ-piece Σ_{n∈I} n^{−it′} ≫ N^σ, handled by LV_ζ (ζ's moments and exponent pairs) | **structured: all coefficients 1 (ζ itself)** | TTY :1314–1398; baseline :81 (Lemma 34; (25) twelfth moment; (26) exponent pair) | CITED-READ |
| (4) Type II zero → multiply by the Möbius mollifier Σ_{m≤T^{δ₂/2}} μ(m)m^{−ρ}: 1 + Σ a_n n^{−ρ} = o(1) | **structured: the Euler product (Möbius inversion)**; a = (μ·1_{≤T^{δ₂/2}}) ⋆ 1_{≤T^{δ₁}} | TTY :1402–1407; baseline :65, :67 | CITED-READ, with a source typo: TTY p. 25 prints the mollifier as Σ 1/m^{σ+it} without μ(m) (bb checked the rendered PDF); the displayed identity 1 + Σ_{n≥T^{δ₂/2}} a_n n^{−ρ} requires μ(m) (PROVED: for 1 < n ≤ min(y, z) the coefficient is Σ_{m|n} μ(m) = 0) and agrees with GM (baseline :65) |
| (5) …then keep only a_n ≪ T^{o(1)} and apply the coefficient-agnostic large-values bound (Lemma 27) | **structure discarded**: only the size of a_n | TTY :1407–1431 | CITED-READ |
| (6) GM's version of (4)–(5): b_n = Σ_{d|n, d≤2T^{1/100}} μ(d) e^{−n/T^{1/2}}; Theorem 1.1 applied to D̃^k | GM's Theorem 1.1 uses only |b_n| ≤ 1, at one place (Lemma 11.4) | baseline :19, :53, :65 | RECORDED |
| (7) GM's own "Type II zero" count ≤ T^{2−2σ}(log T)^{O(1)} (Maynard–Pratt Lemma 24) | already at density-hypothesis strength | baseline :65 (MP Lemma 24 NOT read, :340) | RECORDED, source owed |
| (8) The bottleneck at σ = 9/13: 39/17 is Ingham's 3/(2 − σ); beating it needs a power saving N^{−κ}, κ ≤ 0.57δ, over the mean-value theorem in a τ-window | — | M1 :49–80 | RECORDED |
| (9) Every coefficient-agnostic route through GM's |R|-functional stays ≥ MVT; the only D-dependent inputs on record are GM's Lemma 4.1 and Prop. 11.1, and MQ-1's D-dependent attempt was circular | — | M2 :175–180, :229–232, :240 | RECORDED |

## 2. What the map shows (PROPOSED, for review)

- **(a) Arithmetic structure enters in two places, both through ζ's Euler product or ζ itself (N1):**
  - step (3), LV_ζ for smooth ζ-pieces (moments, exponent pairs);
  - step (4), the Möbius mollifier.

  Step (1), ζ's approximate functional equation, is ζ-specific too, but it uses only that every coefficient is 1.

  Everywhere else the chain is coefficient-agnostic. This confirms PLAN v3 §2 B1's expected answer, with one refinement: TTY's
  framework already carries the structured input of step (3) as LV_ζ, so "the frontier" in B2 must be read as the agnostic LV plus
  LV_ζ.
- **(b) The structure discarded at step (5) is a factorable one (B2).** The coefficients a_n are a short Möbius-weighted sum times a
  short smooth sum (a convolution μ_{≤y} ⋆ 1_{≤z}), and the full polynomial is exactly M_y(s)·Z_z(s). The pigeonholed dyadic piece
  n ∈ I is a product only after separating variables: O(log²T) boxes m ~ M, k ~ K with MK ≍ N, and Perron or Mellin inversion to
  remove the condition mk ∈ I at cost T^{o(1)}. That gives a T^{o(1)}-average of box products. TTY do not do this; they discard the
  structure. In
  sieve language, a_n is exactly Friedlander–Iwaniec's γ(n, y) for n ≤ z, a Type I sieve weight (B1a_sieve.md §3, CITED-READ there).
- **(c) Nothing in the chain is a Type II SUM.** No step uses a bilinear form Σ a_m b_n (mn)^{−it} with cancellation in both
  variables, the known parity-breaking input (Matomäki–Radziwiłł; FROM MEMORY). So the published chain uses only Type-I-level
  arithmetic information plus ζ's moments.
- **(d) The PLAN's early falsifier for B is not triggered by the map alone.**
  - Universality (every 1-bounded polynomial arises from zero detection) is false in the narrow sense: the Type II zero polynomials
    are factorable, step (b).
  - Whether factorability can be exploited near σ = 9/13 is the B3 question.
  - A caution, FROM MEMORY and to be checked at source: Ingham's 3/(2 − σ) is itself the mean-value theorem combined with ζ's fourth
    moment, i.e. it already uses the factor structure of mollified ζ. So the factorable structure is not unused in the classical
    chain; what is unused at the bottleneck is anything beyond fourth-moment information about the long factor.

## 3. Questions handed to B2 and B3

- **B2.** In TTY's database, is every structured input an LV_ζ entry (a moment or an exponent pair)? Does any entry use bilinear
  (Type II sum) structure? Does any entry use Type I product structure beyond LV_ζ (N3)? If none does, the optimisation frontier is
  "agnostic LV plus ζ's moments", and a gain needs a new input of one of those two kinds, or a new kind.
- **B3 (dichotomy restated per bb's B3).** For the polynomials of step (4), D = M_y·Z_z with y = T^{δ₂/2} and z = T^{δ₁}, a gain at
  the point (9/13, τ₀*) of M1:61–80 can come from one of two kinds of input:
  - **(A) Parity-blind:** LV_ζ for the smooth factor plus Type I product structure. For example, |M·Z| ≥ V forces M or Z to be large,
    with the mean-value theorem on M and LV_ζ on Z; Ingham's argument is of this kind. Cancellation of the Möbius factor against a
    factor with coefficients 1 is still Type I, however it is used. A gain from (A) alone makes the phase face REFUTED as parity by
    branch 1 only if the gate accepts ζ-moment information as parity-blind premises (R1). KT-PAR1 v3 §3's literal premise set is
    𝒮_θ plus ζ's archimedean and pole data; ζ's moments and exponent pairs are plausibly parity-blind (they are data on the integers
    that every twin shares, since twins change only Λ), but §3 does not say so. KT-PAR1 v3 is in force, so that clarification is the
    user's decision.
  - **(B) Genuine Type II:** two non-smooth factors of medium length. Only a Heath-Brown or Vaughan decomposition of the detector
    produces these, and only if y = T^θ with θ fixed; TTY's δ₂ → 0 leaves no room, while GM take y = T^{1/100}. A gain that needs (B)
    is parity-shaped, and must be calibrated on the certified twins.
- **Owed.** Maynard–Pratt Lemma 24 at source; the twin's level (Bombieri–Friedlander–Iwaniec or Motohashi) at source. Ingham's argument at source
  (Ivić, Theorem 11.1 or Titchmarsh §9.17; FROM MEMORY).
