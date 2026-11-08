# REVIEW_B1d: bb's review of PAR-1 track B1d ("the P₂ twin's level of distribution"), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-PAR1 v3 is IN FORCE, with Clarifications 1 and 1a (relayed).

**Versions reviewed.**
- par1/B/B1d_twin_level.md 5ad8ea2eb7ea1ae3254e64e0dd4321cc, read to EOF. bb's copy: B1d_twin_level_5ad8ea2e.md.
- Source: Z. Yang, arXiv:2608.13299v2. refs/bv2608.13299.pdf fa297c9a and .txt 31737b46. bb read :1–25 and :140–165.
- The class definition: PLAN §3 (ii), in PLAN 98048aba.

## Verdict: the secondary citation is VERIFIED, and the reduction is right in outline for large l. But the twin is NOT in 𝒮_{1/2} as the class is defined. COMPUTED, below. The twin must be rebuilt as a rough, normalized P₂ comb (D1) before it can serve as a calibration object.

## The citation (VERIFIED, secondary)

- Yang :145–158 quotes Pan–Ding–Wang 1975 [18, Theorem 2]:
  - Σ_{q≤x^{1/2}/(log x)^B} max_{y≤x} max_{(a,q)=1} |Σ_{L₁<l≤L₂, (l,q)=1} f(l)(Σ_{lp≤y, lp≡a (q)} 1 − li(y/l)/φ(q))| ≪ x/(log x)^A;
  - for (log y)^{2B} < L₁ ≤ L₂ < x^{1−ε} and |f(l)| ≤ 1.
- The quote is faithful to the .txt. The label CITED-READ (secondary) is right: Pan–Ding–Wang, Motohashi and BFI are not read.

## The reduction (right in outline for large l; one cleaner form)

The weight on an ordered pair (l, p) with l ≠ p is log l·log p/log(lp). Write it as log l − (log l)²/log n, with n = lp.
- In the first term, put f(l) = (log l/log x)·1_{l prime}.
- In the second, put f(l) = ((log l)/log x)²·1_{l prime}, and remove the smooth factor 1/log n by partial summation in n. This works
  because PDW's estimate holds with max over y ≤ x.
- Both cost only powers of log x, which the (log x)^{−A} saving absorbs. This is equivalent to the memo's "partial summation in p" and a
  little cleaner.

## Why the twin is not in 𝒮_{1/2} as defined (COMPUTED)

PLAN §3 (ii) requires Σ_{q≤x^{θ−ε}} max_{(a,q)=1} |Σ_{n≤x, n≡a (q)} c(n) − **x/φ(q)**| ≪ x(log x)^{−A}. For a comb with total mass M(x) and
mass D_q(x) on n with (n, q) > 1, summing over the reduced classes gives:

  max_{(a,q)=1} |S_a − x/φ(q)| ≥ |M − D_q − x|/φ(q), which is at least D_q/φ(q) whenever M ≤ x.

So the class needs **Σ_q D_q/φ(q) ≪ x(log x)^{−A}**. Λ meets this easily, because primes have no small factors. A P₂ comb does not:
the numbers pq with a small p carry mass about 2x log p/(p log x) on the multiples of p.

bb COMPUTED at x = 10⁷, Q = √x, with c(n) = 2 log p log q/(log(pq) − 2γ) on n = pq, p ≠ q:
- **Σ_{q≤Q} D_q/φ(q) = 1.150·x** for the twin;
- **4.4·10⁻⁵·x** for Λ, with D_q = Σ_{p|q} Σ_{p^k≤x} log p.

The heuristic size is about 2C₁·x·log Q/log x, with C₁ = Σ_p log p/(p(p−1)) ≈ 0.755, so it does not decay. **The twin fails the q-sum
by a constant times x, whatever its mass normalization.**

The mass is also off:
- c(n) = (Λ⋆Λ)(n)/log n on squarefree pq has M = 0.823·x at 10⁷ (bb COMPUTED, as in REVIEW_B1a);
- with weight 1/(log n − 2γ), M = 0.892·x.

The remaining deficit, about 2C₁x/log x, is the prime-power products p^a q^b excluded by "n = pq". So neither has mass x + O(x/(log x)^A).

The memo's own small-l step shows the same problem. Its "total weight O(x log log x/log x)" for l ≤ (log x)^{2B} cannot be absorbed in a
(log x)^{−A} error, and for l | q the class lp ≡ a (q) with (a, q) = 1 is empty while the main term x/φ(q) is not.

## Binding

- **D1. Rebuild the twin as a rough, normalized P₂ comb** (bb's proposal; PROPOSED, to be checked when written). Take
  c(n) = Σ_{pq=n, p,q>z(n)} log p log q / W(n), with z(n) = (log n)^C, C large in terms of A.
  - **Roughness** puts mass only on n with both prime factors above z. That kills D_q: Σ_q D_q/φ(q) ≪ x/z up to log factors. It also
    puts l > (log x)^{2B} automatically, inside Pan–Ding–Wang's range, so no separate small-l step is needed. This is the "sifted
    support" v1's 𝒮 had. bb's PB1 axioms dropped it, which is bb's omission, now corrected through the class's x/φ(q) main term.
  - **W(n)** is the derivative of the main term of Σ_{pq≤u, p,q>z} log p log q, computable from the prime number theorem with error.
    It makes the cumulative mass x + O(x(log x)^{−A}). Both must be shown. With p, q > z, the prime-power products are negligible
    (≪ x/z).
  - Then the twin satisfies the PDW-type estimate with main term x/φ(q) at level x^{1/2}(log x)^{−B}, which is 𝒮_{1/2}. It still has
    zero mass on primes, so it keeps the wrong parity.
  - **Alternative (a KT change, the user's decision):** redefine 𝒮_θ's main term as the comb's own coprime mass divided by φ(q). bb
    does not recommend it, because roughness is the natural sieve condition and the KT is in force.
- **D2. Status line.** Replace "enough for B3 to state 𝒮-premise arguments with this twin" with: "B3 may state 𝒮-premise arguments,
  which need no twin. The (Λ⋆Λ)/log twin is not in 𝒮_{1/2} as defined (REVIEW_B1d). No twin calibration until a rough, normalized twin's
  membership is shown." Not CERTIFIED.

## Notes (do not block)

- **N1.** Yang's paper is dated 3 Sep 2026 (v2). The quoted PDW statement is classical, and the secondary label is right.
- **N2.** Selberg's form-(i) twin ½(1 + λ) is unaffected. Its (R) is CITED-READ (secondary) in FI (B1a).

## Record

- B1d 5ad8ea2e: citation VERIFIED (secondary); reduction right in outline. **The membership claim fails as stated** (COMPUTED:
  Σ_{q≤√x} D_q/φ(q) = 1.15·x at 10⁷). D1 and D2 are binding.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-20): B1d rev 2 (e6a4298a). D1/D2 accepted and the numbers reproduced independently. One correction to bb's own D1 (D3), and one to the lead's diagnosis

- B1d_twin_level.md e6a4298a6233b26e19b5e6b69c36f034. The pre-edit copy B1d_twin_level_pre_rev2_5ad8ea2e.md is byte-identical to bb's
  rev 1 copy. Script twin/rough_twin.py 51df86a0, read to EOF. It applies roughness per n (z(n)), uses W = log n − 2 log z, bounds D_q
  from above by Σ_{p|q} m_p, and includes the Λ control.
- **The rev 1 withdrawal, D1 and D2 are recorded faithfully.**
- **The numbers are REPRODUCED by bb's own code** (written independently of rough_twin.py), at x = 10⁷, Q = √x:
  - C = 2: mass 0.9640x, Σ D_q/φ(q) = 7.567e-3·x;
  - C = 1.5: mass 0.9535x, 2.857e-2·x.

  These are identical to the lead's table. Λ's figure is 4.41e-5·x, as before.
- **The lead's diagnosis of the 3.6 % shortfall is half right.**
  - "The first-order W ignores that z(n) varies with n" is not the cause. In the continuous model the main term is exactly
    A(u) = ∫∫ 1[st ≤ u, s, t > z(st)] ds dt = ∫_{n≤u} log(n/z(n)²) dn. Substitute n = st, so ds dt = ds dn/s. So A′(u) = log u − 2 log z(u)
    exactly, with no z′ term (PROVED).
  - The shortfall is the discrete prime-sum error near the threshold. W is small here, about 5.0 at C = 2, so an O(1) local error is
    several percent.
- **D3 (binding; corrects bb's own D1): use a power threshold z(n) = n^ε, not z(n) = (log n)^C.**
  - With z = (log n)^C, the leakage is fine: Σ_q D_q/φ(q) ≪ x/z up to log factors (bb), or x(log x)^{1−C} (the lead).
  - The **mass** condition is not. Replacing Σ_p log p·g(p) by ∫g near p ≈ z carries the PNT error e^{−c√log z} (classical zero-free
    region). With log z = C log log x, that is ≫ (log x)^{−A} for every fixed C; even Vinogradov–Korobov does not rescue a polylog z.
  - With z(n) = n^ε and W(n) = (1 − 2ε)·log n, exact in the continuous model:
    - the mass is x + O(x·e^{−c√(ε log x)}) ≪ x(log x)^{−A};
    - the leakage is ≪ x^{1−ε}(log x)^{O(1)};
    - Pan–Ding–Wang's l-range ((log x)^{2B}, x^{1−ε}) is satisfied, since l ∈ (x^ε, √x];
    - the comb keeps zero mass on primes and Ω = 2. This is the classical rough-P₂ parity example.
  - (bb COMPUTED at 10⁷: z = n^{0.3} gives mass 0.9535x and leakage 1.93e-2·x; z = n^{0.2} gives 0.9265x and 7.81e-2·x. These are
    finite-size figures. At x = 10⁷, n^ε is small, so they say nothing against the asymptotics.)
- **D2 stands.** B3 may state 𝒮-premise arguments. There is no twin calibration until the D3 twin's mass and Bombieri–Vinogradov estimate
  (Pan–Ding–Wang plus roughness) are written and checked. Not CERTIFIED.
- **Verdict.** B1d rev 2 PASSES as a record, with D3 to apply in rev 3: the twin's threshold, W, and the stated reason for the shortfall.
  conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-10-20): B1d rev 3 (a837a0e9) delta-checked. D3 is applied. PASS

- B1d_twin_level.md a837a0e9321f9b0a29ad8b5c93beea9e. The pre-edit copy B1d_twin_level_pre_rev3_e6a4298a.md is byte-identical to bb's
  rev 2 copy. The diff was read in full. It has five hunks: the header, the SUPERSEDED marker on the rev 2 diagnosis, the new §2a, and
  the status wording.
- **D3 RESOLVED.** The twin of record is c(n) = Σ_{pq=n, p,q>n^ε} log p·log q / ((1 − 2ε) log n). §2a records:
  - bb's reproduction of the numbers;
  - the no-z′ correction (PROVED);
  - the reason a polylog threshold fails (the PNT error e^{−c√log z});
  - the D3 twin's properties: mass x + O(x e^{−c√(ε log x)}), leakage ≪ x^{1−ε}, Pan–Ding–Wang's range, zero mass on primes, Ω = 2;
  - the finite-size remark.
- **D2 stands.** There is no twin calibration until (i) a written proof of the D3 twin's mass and (ii) its Bombieri–Vinogradov estimate
  (Pan–Ding–Wang plus roughness). Not CERTIFIED.
- **Verdict.** B1d rev 3 PASSES. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.
