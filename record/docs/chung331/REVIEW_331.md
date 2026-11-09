# CH-331: bb's review of Chung's "h(-D) = 1 ⇒ D ≤ 331" for soundness and for inspiration

*AI review by bb, NOT an operator read-back.* Wed 2026-10-28. This answers BRIEF.md (6f29236e).

**Source.** A read-only snapshot, dualverse-ai-tenth_discriminant @ 09420f9. bb checked it against MANIFEST_md5.txt
(ab5254cb): 67/67 files match. The repo has NO licence, so it is cited, never reused.

**Rules followed.** Their code was NOT run. Every number is labelled PROVED (bb's own proof read), CITED-READ (file:line),
COMPUTED (a bb script and its md5) or INFERRED. "Their claim" and "bb checked" are kept apart throughout.

## Verdict

**What bb checked of the 331 paper's NEW content holds.**
- **The exact-rank theorem (rank.tex, Thm thm:exact-rank) is correct as stated.** bb read the proof line by line and found no
  gap.
- **Its hypotheses hold in all three parameter families.** bb's own integer code reproduces the paper's least differences
  n·μ_e − B_e **to the integer**, over every prime of each window: 13,425,248,140 / 6,204,049,940 / 89,748,485,986.
- **The rest of the new finite inputs reproduce exactly:**
  - the prime-window counts, split-prime bounds and node diameters;
  - θ = M/(nJ);
  - q_cap;
  - the hypotheses of the imported Appendix-B estimate;
  - the closed-form hypotheses of the spectral estimate;
  - the completeness of the six-candidate list.

**What bb did NOT check.**
- **The six margins G (completion.tex Table tab:gaps).** They rest on the 498 paper's Appendices A-C evaluated at the new
  parameters, by their code. Re-deriving one margin independently is blocked by SCALE, not by the sources:
  - sums over 1.6e7-3.9e7 primes;
  - L_norm over roughly 1e7-4e7 primitive norm representatives;
  - the Meixner/Schur spectral bounds over (N_t, N_z, N_m) = (128, 256, 512) meshes.

  bb estimates 3-5 agent-days.
- **The inherited D ≤ 498 (the whole 498 paper).** It was not reviewed here.

So "D ≤ 331" remains THEIR CLAIM: AI-checked by them, and not independently reproduced. No gap was found in what bb read.

**Where it sits relative to us.**
- It is the same method class as ours: Green-Tao interpolation determinants, with Frobenius divisibility at inert primes and
  h = 1 entering through (R1) and (R3).
- Its architecture is different and evidently more efficient: one heavy determinant per D, with every prime up to P ≈ 3e8-8e8
  and a spectral size estimate.
- Its result is stronger than ours: 331 with no zero input, against our 548, which uses QRH above 652 (via CN-1, per the brief).
- **Our method does NOT avoid their h = 1 dependence** (Q4). Do not claim that axis.

**The best idea to probe** is the triangle support with a DECOUPLED auxiliary prime: their exact-rank route. It removes the
α·log κ that every one of our sieve rows pays, which averages 0.018 per row in the frozen [548, 550] band (COMPUTED). See the
ranked list at the end.

## Q1. Soundness spot-check

### (a) The exact-rank theorem (rank.tex:18-44, proof 53-218): correct (PROVED, bb's read)

**Setting.** Rows z^r w^s with r + Ks < R, R = KS. Hasse jets of orders j < J at n nodes. An inert p with K < p < R ≤ p², and
the nodes distinct mod p.

bb checked each step:
1. **The basis change.** g^m z^a w^s, with r = mp + a, is unitriangular. Each non-leading term lowers the weight by p − K > 0,
   so it stays in the triangle (rank.tex:54-63).
2. **The rescaling** (rows by p^{−m}, column j = lp + v by p^l) keeps entries integral, and only the q = l term survives mod p
   (66-77). The reduced entry is (scaled-entry). Full rank mod p implies full rank (85-88).
3. **The relation polynomial.** F = ∑ H_m u^m ≠ 0, because the exponents a + ps are distinct within a layer; e ≤ d < p, because
   R ≤ p². deg H_m ≤ D_m, by maximising s first (p > K). D_m − D_{m+1} ≥ p, by the s+1 shift (96-109).
4. **Local Hasse vanishing** (111-121), using (ξ + t)^{ps} ≡ ξ^{ps} mod t^p.
5. **The derivation.** 𝒟 = ∂_z + z^{p−1}∂_u, with u_i' = z^{p−1} − (z − ξ_i)^{p−1}. 𝒟^p is a derivation (char p), and
   𝒟^p(z) = 0 and 𝒟^p(u) = (p−1)! = −1 (Wilson), so 𝒟^p = −∂_u (124-139).
6. **Independence** of F, 𝒟F, …, 𝒟^e F over k(z). The first dependence gives a 𝒟-stable, hence ∂_u-stable, span containing
   ∂_u^i F for i ≤ e. These have distinct u-degrees, and e! ≠ 0 mod p (141-149). So W_F ≠ 0.
7. **The degree bound.** deg [u^m]𝒟^j F ≤ D_m − j, by induction using D_m − D_{m+1} ≥ p. Hence deg W_F ≤ B_e (151-168).
8. **The order bound.** 𝒟^j − 𝒟_i^j maps into (z − ξ_i)^{p−j}. 𝒟_i is the derivative along u = u_i(z), so
   ord T_{j,l} ≥ L_l − j (using L_l ≤ p). The rearrangement inequality for (·)_+ then gives ord_{ξ_i} W_F ≥ μ_e (170-211).
   With n distinct residues, nμ_e ≤ deg W_F ≤ B_e, a contradiction (212-218).

### (b) The hypotheses in primes.tex: all reproduced (COMPUTED)

bb_ch331_rank_windows.py (4d74b6cb), output 79fcb04e, 1.8 s, exact integers:

| Family | Parameters (S, R, J, M) | θ | q_cap | Window: π(B) − π(A) | Split bound E_D | 2ρ_n | min nμ_e − B_e |
|---|---|---|---|---|---|---|---|
| D = 419-491, K = 43 | 8706976, 374399968, 46799996, 1.6299e15 | 0.990690 | 46,799,995 | 2276 | 2181.456 | 22280.36 < 22281 | 13,425,248,140 (p = 200087, e = 1871) |
| D = 379, K = 17 | 22023529, 374399993, 47923199, 4.1228e15 | 0.997262 | 47,923,198 | 1135 | 990.602 (with the parity refinement) | 32707.60 | 6,204,049,940 (p = 500527, e = 748) |
| D = 347, K = 17, P = 7.56e8 | 53364705, 907199985, 116121598, 2.4206e16 | 0.997782 | 57,289,760 | 1465 | 1366.923 | 49784.41 | 89,748,485,986 (p = 800693, e = 1133) |

Every value equals the paper's (primes.tex:59-110; completion.tex:22-23).

**The other hypotheses checked:**
- K < A < B < R < A²;
- 2ρ_n < A, so the nodes are distinct mod p (cor:distinct-residues);
- E_D < π(B) − π(A), so an inert prime exists;
- the rank inequality holds for EVERY prime in the window, so it holds for whichever inert prime the count supplies.

**The prime-window lemma (primes.tex:8-41) is correct (PROVED, bb's read).** It is our auxiliary sieve with no sieve ideals.
Its "y even ⇒ x odd" refinement is the 2-part of our gcd(a, b, 210) = 1.

### (c) The import from the 498 appendices: its hypotheses hold at the new parameters

- **Appendix B, Prop prop:general-arithmetic** (appendix-norms.tex:170-185) needs R = KS, 1 ≤ J ≤ R, M ≤ nJ, 2 ≤ K < D/4 and
  P ≥ max(S, J − 1). These are exactly arithmetic-import.tex:12-17, and all hold (COMPUTED, same script).
- **Lemma lem:complete-factor-list** (appendix-norms.tex:56-79) needs Q < m_D⁴ and Q/m_D ≤ F < m_D⁴. Both hold with Q = q_cap
  and F = F_max = ⌊P/m_D⌋. q_cap ≤ m_D·F_max holds by its definition.
- **Appendix A** is stated for general positive K, S, J, n with θ ≤ 1 (appendix-local.tex:8-12, CITED-READ).
- **Appendix C's closed-form finite hypotheses** at (a, v, β) = (39/40, 19/50, −1) all hold (bb_ch331_misc.py e04feb39 / .out
  cc12ed36):
  - R > 3, aR > 1, 0 < a ≤ 1;
  - ε = 1/8 or 0.128 ≤ 1;
  - ε(a + 2ε) = 0.153 or 0.158 ≤ 1;
  - f(1) = −0.40122 < 0 (appendix-spectral.tex:226-233).

  The per-radius Schur conditions (z_* < 1 and concavity) are evaluated in their computation; bb did not reproduce them.

### (d) The candidate list is complete (COMPUTED)

The primes D ≡ 3 (mod 8) in (331, 498] are exactly {347, 379, 419, 443, 467, 491}. **331 itself is prime and ≡ 3 (mod 8)**,
which is why the theorem reads D ≤ 331 and not D < 331.

### (e) The margins: not reproduced

The G values (0.00146-0.178) are THEIR CLAIM (completion.tex Table tab:gaps):
- "directed rounding";
- "GPT-6 Astra recomputed the six numerical comparisons" (ai-use.tex);
- the 347 source calculation used a four-factor correction that this paper omits, which only weakens the bound.

**What an independent re-derivation would take:**
- Appendix A's small-prime "cut" weights w_keep(q) for q < K;
- A_0 over all primes up to P;
- L_norm over the primitive representatives of norm ≤ P;
- C₂ and C₃;
- σ, h_j and the capacity constant c;
- U_var from Appendix C.

bb read Appendix B in full and Appendix A §1-§2, plus the Appendix C hypotheses. Nothing seen blocks a reimplementation, but bb
has not verified that the text is complete. The smallest margin, 0.00146 at D = 347, is about 1e-4 of the size of the terms, so
an approximate re-derivation could not confirm its sign. Only an exact reimplementation would.

**No gap was found; this is not a refutation.**

## Q2. Inspiration: their devices, applied to our light-determinant method

| Device | Transfers? | What it would buy (INFERRED unless marked) | Cost |
|---|---|---|---|
| **Exact rank / fewer points** | **Not by itself** | Our S19 (van Dijk) is already necessary AND sufficient at θ = 1, because our auxiliary prime IS the z-degree R: rows z^{r+Rs} mod R fill 0..RS−1 exactly (PROVED, bb's KC-1a review). Their theorem is needed only because their p ≈ 2e5 is much smaller than their R ≈ 4e8. Its real value for us comes **with the triangle, as a decoupling device** (rank 1 below) | — |
| **Norm representations vs our R1-R3 sieve** | No | Their window count is our sieve with n = h = 0 (ours is stronger). Their L_norm (lattice count + unique factorization) is the combinatorial counterpart of our analytic U_q (Chowla-Selberg). Under h = 1 both use the same fact, (R3) | — |
| **D prime, D ≡ 3 (mod 8)** | Already ours | S4 and S5 of the KC-1a F0 (PROVED) | 0 |
| **Spectral size estimate** (negative-binomial row weights, Fischer by node blocks, Meixner/affine-composition and Schur-Cauchy bounds; metric.tex) vs our entrywise ψ/K(j) | Plausibly | Their own diagnosis (metric.tex:2): entrywise bounds "lose too much" at small D, because the derivative columns at one node "are far from orthogonal". Ours is entrywise | Probe 1-2 agent-days; adoption 3-5 (certificate); Lean very heavy (Fischer, Cauchy-Binet, Meixner, Schur) |
| **Correlated derivatives at disk nodes** | Same device as the row above | — | — |
| **Divided Frobenius** (rescaling rows by p^{−m} and columns by p^l) | Only inside the rank-1 package | It is a nonvanishing tool | — |
| **The triangle r + Ks < R** | **Yes, in principle** | Full Frobenius credit ⌊r/p⌋ for every p ≥ K, where ours is truncated at min(⌊r/p⌋, S−1−s) (our rowA) | See rank 1 |
| **The higher w-tower** T_a(w), all a (arithmetic.tex:26-56), and the w^q − z / z^{q²} − z small-prime combination (arithmetic.tex:70) | Yes | We use only ⌊s/p²⌋ (a = 1) and ⌊c/p⌋. The extra levels matter only for p = 2, 3; a small gain, ≲ 1e-3 | 0.5-1 agent-day |

## Q3. Where the two methods sit

**The same method class.** Both are Green-Tao interpolation determinants of z-jets at lattice nodes, with z^p ≡ z̄ mod p at
inert p. h = 1 enters through (R1) "p < D/4 inert" and (R3) "split ⇒ principal norm".

**Not a strict refinement in either direction; different architecture:**

| | Theirs | Ours |
|---|---|---|
| Determinant | one heavy determinant per D (or per D-interval for D ≥ 875) | many light ones (one per scale R) |
| Arithmetic side | every prime ≤ P ≈ 3e8-8e8 | the inert primes up to the auxiliary R |
| Non-inert primes | subtracted using the EXACT h = 1 split set: the prime values of N_D | each scale gives a LOWER bound on the non-inert mass T(R); 8 stages bootstrap it into an envelope; an ANALYTIC upper bound U_q (Chowla-Selberg/Epstein, R3) closes the argument |
| Size side | spectral | entrywise |
| Prime inputs | exact enumeration; RS-1962 for D ≥ 875 (appendix-global.tex:148-154, 403-405) | modern explicit θ bounds: RS-1962 passes 0/35 of our [548, 550] rows (KT-KC1a item 4) |
| Regime | per-integer D | field-free real-q bands |

The two prime-input entries are for different regimes, but they suggest their arithmetic side has far more slack.

**Could zero input (QRH / CN-1) push them below 331? Probably not, because their constraint is elsewhere** (INFERRED, from
appendix-norms.tex:154-168):
- Under h = 1, the split primes ≤ P are EXACTLY the prime values of N_D.
- Their L_norm − C₂ − C₃ therefore evaluates their per-prime loss bound on EXACTLY the split set, up to the omitted ≥ 4-factor
  composites (m_D⁴ < P at D = 347), which only weaken it.
- So a zero-free region adds no arithmetic information. What limits them is the determinant inequality itself (size against
  inert credit) at smaller D.
- CN-1's analytic bound (≤ 652) is weaker than 331, so it does not help as an outer input either.
- Improvements would come from the size estimate or the support shape, not from zeros.

## Q4. Siegel-zero relevance: our method does NOT avoid the h = 1 dependence

We use the same h = 1 consequences:
- (R1) gives P* = Q0/4;
- the auxiliary inert primes come from the sieve under R1-R3;
- the outer bound U_q needs R3 + q prime (ζ_K = Epstein of the principal form; KC-1 PLAN L5).

**The genuine difference is architectural, not one of kind.** Our per-scale bound T(R) ≥ α log R − β/4 log q − K (KC-1a S24) is
stated for EVERY q ≡ 3 (mod 4), given "primes < P* inert". The h = 1 input is confined to three places: P*, the auxiliary prime,
and U_q. That is the Green-Tao Siegel-zero template: the determinant gives a lower bound on the non-inert mass, and the
exceptional zero gives an upper bound. Their L_norm could be swapped for an exceptional-zero bound in the same way.

**So it is worth stating only as "our interface isolates the h = 1 inputs", NOT as "our 548/540 avoids their dependence".** Both
also need "all primes < D/4 inert", which an exceptional zero supplies only approximately.

## Q5. KC-1 pricing: a 331-style kernel check is NOT cheaper (INFERRED)

What it would need:
- **(i) The exact-rank theorem in Lean:** a char-p derivation and Wronskian argument; moderate, about 3-6 agent-days.
- **(ii) In-kernel arithmetic at P = 3e8-7.6e8:** every prime and about 1e7-4e7 norm representatives with composite lists. The
  pilot's kernel θ by trial division took 8.8 s at 1e4 and timed out at 1e5 (PILOT_K2). Int fixed point gives about 21×, which
  does not bridge 4-5 orders of magnitude in count. The alternative is to restate this arithmetic via explicit prime bounds,
  which would make it "conditional on prime bounds" like ours.
- **(iii) The spectral bounds:** Fischer's inequality, Cauchy-Binet, Meixner moments and the Schur-Cauchy identity. This is
  heavy new Lean.
- **(iv) The whole 498 proof:** the D ≥ 875 uniform estimate, 101 interval comparisons, 15 fixed comparisons and D = 499.

**A governance point (the user's call).** Their six comparisons use D-SPECIFIC norm enumeration under h = 1, so they are not
field-free in KT-KC1's A1 sense. A kernel check of them would need its own audit design. It does not compute h(−D), but it is
per-D field data.

Any formalisation would be an independent reimplementation, with credit, and needs the user's go.

## Ideas worth a probe, ranked

1. **The triangle support with a decoupled auxiliary prime** (their exact-rank route).
   - **What it buys.** T(X) at EVERY scale X, not only at an inert R in a short window. That removes the α·log κ_i every row
     pays in its affine intercept (assemble.build: D = α log κ + β/4 log Q0 + K). In the frozen [548, 550] band, α·log κ runs from
     0.098 (a = 18, κ = 1.262) to 0.005 (a = 52), with mean 0.018 over 35 rows (COMPUTED, bb_ch331_misc; α from row_constants).
     The auxiliary prime would only need to be inert somewhere in (2T, R) with R ≤ p², which is an easy, wide sieve. It would
     also restore full ⌊r/p⌋ credit for p ≥ K.
   - **The catch.** The rectangle is not closed under z^p ↦ w, so the package needs the TRIANGLE, and v7's L1/L2 (R0_NOTES'
     (V1)-(V3), the entry and size bounds, t/C/τ) must be re-derived for it. The net gain is unknown until the size side is
     redone.
   - **Cost.** Probe 2-3 agent-days (derive, then evaluate one band, e.g. [540, 543]); adoption 3-5 agent-days. Any KC use
     needs a NEW F0. **Do not let it delay the KC-1a read-back**, which certifies the existing 548.
2. **The spectral size estimate.**
   - **Probe:** at one v7 shape (rectangle, t = 3/64, J = R/9, disk nodes, moderate R), compare the Fischer/Gram bound per node
     with our entrywise ψ/K(j) bound.
   - **Cost.** 1-2 agent-days; adoption is heavy, and very heavy in Lean.
   - **Gain:** unknown. It is their stated key to small D.
3. **The higher w-tower levels and the w^q − z small-prime factors.** Cheap (0.5-1 agent-day), small (≲ 1e-3, INFERRED). That
   is not negligible at [540, 548), where margins are about 1e-3.
4. **Exact θ on our sieve windows** (Python certificate only; infeasible in the kernel at these sizes). Cheap (0.5 agent-day),
   but probably small, since the outer X1 term, not the sieve, binds below 548 (REVIEW_P547).

**Not worth a probe:**
- the exact-rank theorem without the triangle;
- the D-prime reduction (already ours);
- their norm-count L_norm (we have the sharper analytic counterpart);
- zero input added to their argument (Q3).

## Files ([auditor's tree]/review_cn1/ch331/; copies in chung331/bb/)

| File | md5 | Label |
|---|---|---|
| bb_ch331_rank_windows.py / .out | 4d74b6cb85ab2a30df40fb6210e5c96b / 79fcb04e32844964c3768c4ac6e28135 | COMPUTED: Q1(b), (c) |
| bb_ch331_misc.py / .out | e04feb3959e9fa74ee02a64eefae74b5 / cc12ed3663eb037dd4d16b9519aa2ed0 | COMPUTED: Q1(c), (d); idea 1 |
