# PAR-1 track B1d: the P₂ twin's level of distribution (lead, 2026-10-20; rev 3)

conjecture1_proved = False. AI work. bb's REVIEW_B1d (803ece03) verified the citation. It found that the rev 1 twin is NOT in 𝒮_{1/2}
as defined (D1, D2), and proposed a rough, normalised twin. Rev 2 recorded that and checked the proposal numerically (pre-edit copy
B1d_twin_level_pre_rev2_5ad8ea2e.md); rev 3 applies bb's D3 (pre-edit copy B1d_twin_level_pre_rev3_e6a4298a.md).

**Source (unchanged).** Zhiyuan Yang, arXiv:2608.13299v2 (refs/bv2608.13299.pdf md5 fa297c9a, txt 31737b46). It quotes Pan–Ding–Wang
1975, Theorem 2 (:145–158): a Bombieri–Vinogradov estimate at level x^{1/2}(log x)^{−B} for Σ_{L₁<l≤L₂} f(l) Σ_{lp≤y, lp≡a (q)} 1,
valid for |f| ≤ 1 and (log y)^{2B} < L₁ ≤ L₂ < x^{1−ε}. CITED-READ (secondary); bb VERIFIED the quote.

## 1. Why the rev 1 twin fails (bb's D1, accepted)

𝒮_{1/2} (PLAN §3 (ii)) measures each reduced class against x/φ(q). Let D_q be the comb's mass on n with (n, q) > 1. Then
max_a |S_a − x/φ(q)| ≥ D_q/φ(q) whenever the comb's total mass is at most x (bb). Λ has negligible D_q; a P₂ comb does not, because
its numbers pq may have a small prime factor. bb COMPUTED, at x = 10⁷ and Q = √x: Σ_q D_q/φ(q) = 1.15x for the rev 1 twin, against
4.4·10⁻⁵x for Λ. The rev 1 twin's mass was also short: 0.823x. So the rev 1 twin is withdrawn as a calibration object.

## 2. bb's rough, normalised twin, checked (COMPUTED)

Definition (bb's D1): c(n) = Σ_{pq=n, p,q>z(n)} log p·log q / W(n), with z(n) = (log n)^C. W(n) is the density of the main term of
Σ_{pq≤u, p,q>z} log p·log q. The lead used the first-order density W(n) = log n − 2 log z(n), obtained from θ(t) ≈ t. The comb has
zero mass on primes, and requiring both factors to exceed z restores the sifted support that the PB1 axioms dropped.

Script twin/rough_twin.py (51df86a0), sieve to x = 10⁷:

| C | z(x) | mass / x | Σ_{q≤√x} D_q/φ(q) / x (twin) | same for Λ |
|---|---|---|---|---|
| 2 | 259.8 | 0.9640 | 7.57e-3 | 4.41e-5 |
| 1.5 | 64.7 | 0.9535 | 2.86e-2 | 4.41e-5 |

Reading (PROPOSED):
- **Roughness works as intended.** The small-factor leakage falls by two orders of magnitude from rev 1 (1.15x down to 7.6e-3x at
  C = 2). Heuristically it is ≪ x·log Q/z(x) = x(log x)^{1−C}, so C > A + 1 gives the (log x)^{−A} saving 𝒮_{1/2} needs. At x = 10⁷ it
  is still about 170 times Λ's.
- **The normalisation is only first-order (diagnosis below SUPERSEDED by §2a).** The mass is 3.6 % short at C = 2. The first-order W ignores that z(n) varies with n and
  ignores the PNT error at small scales. A mass of x + O(x(log x)^{−A}) needs W from the exact main term, e.g. W(n) defined as the
  local density of Σ_{pq≤u, p,q>z(u)} log p log q including the z′(u) term, or normalised numerically and then proved.
- **Pan–Ding–Wang's range is satisfied automatically.** Both prime factors exceed (log x)^C > (log x)^{2B} once C > 2B.

## 2a. bb's D3 (rev 3; REVIEW_B1d 6875e0e5): use z(n) = n^ε, not (log n)^C

- bb REPRODUCED the table above with independent code.
- bb corrected the lead's diagnosis (PROVED): in the continuous model the main term is ∫_{n≤u} log(n/z(n)²) dn, so its density is
  exactly log u − 2 log z(u), with no z′ term. The shortfall comes from the discrete prime-sum error near the threshold, which is
  large in relative terms because W ≈ 5 at 10⁷.
- **The binding change.** A polylog threshold z = (log n)^C cannot give mass x + O(x(log x)^{−A}). The PNT error near p ≈ z is
  e^{−c√log z}, which with log z = C log log x is larger than (log x)^{−A} for every fixed C.
- **The twin of record is therefore** c(n) = Σ_{pq=n, p,q>n^ε} log p·log q / ((1 − 2ε) log n), the classical rough-P₂ parity example.
  It has:
  - mass x + O(x e^{−c√(ε log x)}) (continuous model exact);
  - leakage ≪ x^{1−ε};
  - Pan–Ding–Wang's l-range satisfied, since l ∈ (x^ε, √x];
  - zero mass on primes, and Ω = 2.
- At 10⁷ the power threshold looks no better (n^{0.3}: 0.9535x, 1.93e-2x). bb notes this is a finite-size effect.

## 3. Status (bb's D2)

- B3 may state 𝒮-premise arguments; they need no twin.
- **There is no twin calibration yet.** It needs, for the D3 twin, (i) a written proof of its mass x + O(x(log x)^{−A}), and (ii) the
  Bombieri–Vinogradov estimate for this comb from Pan–Ding–Wang plus the roughness bound on D_q. Not CERTIFIED.
- Redefining 𝒮_θ's main term instead would be a KT change for the user. bb does not recommend it, and neither does the lead.
