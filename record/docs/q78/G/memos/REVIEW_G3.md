# bb review of G3, the hybrid scoping memo (G3_HYBRID.md v1.0.1, 2d408006)

*AI review by bb, NOT an operator read-back.* Wed 2026-10-28.

**Inputs.**
- G3_HYBRID.md v1.0.1 (2d408006), diffed against the v1.0 copy 4c17a5e7;
- g3/g3_gates.py 11e2e763, g3_gates.out 4a9ac2d6, g3_ladder_sigma0 46ed3ede / 4df04a17;
- the note intervals.tex @ 18a1d9b (a6eebdae), lines 140-200, read only;
- Kedlaya, *Analytic number theory*, ch. 11, fetched 2026-10-28 as raw HTML. bb's copy is ref_kedlaya_ch11_205e8a6e.html
  (md5 205e8a6e).

## Verdict

**PASS. "NAMES NO INPUT (Branch Z)" stands, and SG1 is triggered.**
- The load-bearing route constants, item (b), are now confirmed from a SOURCE plus a short proof (§2). The FROM MEMORY label can
  be upgraded.
- The Gate 1 table, item (a), is correct on every entry bb checked by hand.
- The IDEAL/REACHABLE split, item (c), is fair.
- bb knows of no other right-direction, field-general determinant input that could reach the windows, item (d). The known ones
  are all Page-shaped and 7× to 800× short.
- The v1.0.1 changes are correct and change no verdict.

## 1. (a) The Gate 1 table: CORRECT (bb checked by hand)

**First split prime** (quadratic residues of −d):
- 203: 3 splits;
- 211: 2 and 3 are inert, 5 splits;
- 235: 2, 3, 7 and 11 are inert, 13 splits (5 ramifies);
- 251: 3;
- 299: 3;
- 403: 2, 3, 5 and 7 are inert, 11 splits;
- 571: 5 splits;
- 1003: 2, 3, 5 and 7 are inert, 11 splits.

All agree with row 2/5. Each is below c = (q+1)/4, so none is a principal norm (any value with y ≠ 0 is ≥ q/4). So R3 is false
there.

**First composite primitive principal value:**
- 203: c = 51 = 3·17;
- 211: Q(1,1) = 55;
- 235: Q(2,1) = 65;
- 251: c = 63;
- 299: c = 75;
- 403: Q(4,1) = 121;
- 571: c = 143 = 11·13;
- 1003: Q(1,1) = 253 = 11·23.

All agree with row 4.

**The other rows:**
- **The control 163.** 41 = Q(0,1) is the first split prime, so P* = 500 fails even at h = 1. That is correct and consistent with
  v7's q ≥ 2000.
- **P* = 500 as an R1 instance.** Yes: for q ≥ 2000, P* < q/4, so P*-inertness is exactly what R1 supplies.
- **Row 7 (T(R)).** This is the one row where care is needed. KC-1a's S24 is stated for every q ≡ 3 (mod 4), but with "primes
  < P* inert" and an inert auxiliary R among its HYPOTHESES. Those hypotheses are false on most of the family, so as a family
  input it is killed exactly as the memo says.
  - Its field-general residue, without the small-prime gains, is the note's mechanism (row 9/11). That is correct.
  - Note that T(R) ≥ … is a LOWER bound on split mass, which is the RIGHT direction (§4.1). It dies on its hypotheses, not on
    direction. The memo's row 7 is right; one sentence saying so would prevent misreading next to §4.1.
- **One wording point in §0, item 1.** "Every determinant-side prime-distribution statement in our sources is derived only
  through them" should read "every h = 1-SIDE statement". The note's Theorem 1 (row 9) is a determinant-side statement that is
  not.

## 2. (b) The explicit-formula route: CONFIRMED from a source, and the label can be upgraded

**The source (CITED-READ, Kedlaya ch. 11, HTML lines 446-449).** For primitive χ of conductor N, with a = 0 or 1 for even or odd
χ:

L′/L(s,χ) = −½ log(N/π) − ½ Γ′/Γ(s/2 + a/2) + B(χ) + Σ_ρ (1/(s−ρ) + 1/ρ).

**The missing constant (PROVED, standard; Davenport ch. 12).** Re B(χ) = −Σ_ρ Re(1/ρ):
- Let ξ(s,χ) be the completed function. Its log-derivative is B(χ) + Σ_ρ(1/(s−ρ) + 1/ρ).
- The functional equation ξ(1−s, χ̄) = ε·ξ(s,χ) gives B(χ) + B(χ̄) = −Σ_ρ(1/(1−ρ̄) + 1/ρ̄).
- B(χ̄) is the conjugate of B(χ), and ρ ↦ 1 − ρ̄ permutes the zeros of L(s,χ).
- So 2 Re B = −2 Σ_ρ Re 1/ρ, with the usual symmetric summation.

**The result.** Re L′/L(s,χ) = −½ log(N/π) − ½ Re ψ((s+a)/2) + Σ_ρ Re 1/(s−ρ). At s = 1 and a = 1, ψ(1) = −γ, so

Σ_ρ Re 1/(1−ρ) = L′/L(1,χ) + ½ log(q/π) − γ/2.

This is exactly the memo's §4.2.

**The other steps are correct:**
- Every term (1−β)/((1−β)² + γ²) is positive.
- A real β has the partner 1 − β, contributing 1/β.
- Dropping the rest gives 1/x + 1/(1−x) ≤ E(q).
- σ = 1 is optimal: the left side decreases in σ while ψ increases.

**bb's recomputation:**

| q | E(q) | x_note | R(q) |
|---|---|---|---|
| 203 | 60.390 | 0.016843 | 2.2626 |
| 651 | 61.645 | 0.016494 | 6.7396 |

These match the memo's table. Part F's zero-sum check (3e-5 at q = 163) is now a consistency check, not the basis.

**The label.** Change "FROM MEMORY" in §4.2, §6 (1) and the reply to "CITED-READ (Kedlaya ch. 11, eq. at HTML:446-449) + PROVED
(Re B)". The quantification in §4.3-§4.4 then rests on a source. The memo is already right that the verdict NAMES NO INPUT does not
need it.

## 3. (c) The IDEAL/REACHABLE split: FAIR

- **IDEAL.** It uses exact per-χ L′/L(1), which is a finite check that U3 forbids as a proof. It is correctly offered for
  orientation only, and it shows the route is not the obstacle. Minimum margin 1.159 at q = 232.
- **REACHABLE** is the right test. With an input of the shape L′/L(1) ≤ t/2 + C:
  - t/2 alone exceeds R(q) at 12 conductors (deficit 0.394 at 203);
  - elsewhere C ≤ 3.50, against the note's ≈ 56.
- **The coefficient 1/2.** N:635-647 is the right citation, with the note's own scope (N:649-655). The memo's INFERRED label is
  correct.
- **A cleaner framing to add (INFERRED, standard).** Any input that bounds L′/L(1) by (½ + o(1)) log q plus a constant gives, by
  this route, only a Page-shaped width 1 − β ≳ 1/(log q + C′).
  - In G4's units the survivor delivers c = x·log q ≈ 0.09-0.11, against c_req(q) = 0.81-2.50 on [200, 652] (G4 table).
  - Reaching the windows needs L′/L(1) ≤ R(q) ≈ 2.3-6.7, which is an O(1) bound rather than an O(log q) one. No interval-mass
    input of the note's kind delivers that.

## 4. (d) Other right-direction determinant inputs: none that reach the windows (FROM MEMORY, not load-bearing)

The right direction is an upper bound for inert mass, or a lower bound for split mass, for every χ. Besides the note (row 9) and
Cairn (row 10), bb knows these:
- **The Siegel-zero determinant results** (Green; Tao's sketch; OAI; Banks). They are exactly this mechanism, "inert primes cannot
  dominate", and they are Page-shaped. Banks: (1 − β) log q ≥ 3.0e-3 for q ≥ 1e10 (G2 table; PAR-1 C, bb-reviewed). That is 270×
  to 830× below c_req, and outside the conductor range.
- **The field-general core of KC-1a and of Chung's method** (Frobenius divisibility, exact rank, size). These are nonvanishing
  and size tools. Their only prime inputs are the h = 1 ones that Gate 1 kills, or the note's mechanism.

So no candidate is named. This agrees with the memo's (d).

## 5. The v1.0.1 changes: CORRECT

- **The σ₀(q) table.** Spot-check: 0.983632 − 0.908341 = 0.07529 at 1003. Every σ₀ ≥ σ*(q). This is the harmless blind spot as
  bb defined it (REVIEW_G4 §4). The memo now says explicitly that the kill rests on §4's usefulness gap, not on Gate 2. Right.
- **The Prop 4′ note** is consistent and correctly marked as not relied on.
- **The SG1 paragraph** is accurate. G1 is confirmed (REVIEW_G1, with the v1.1 delta PASS). With this review, SG1 is triggered.

**Disposition.** Apply the label upgrade (§2) and the two wording points (§1) in a v1.0.2. No re-review is needed. The lead may
write the G programme's closing record.
