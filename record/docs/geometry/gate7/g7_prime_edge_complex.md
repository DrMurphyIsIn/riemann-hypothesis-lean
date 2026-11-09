# Gate 7b: the prime-edge complex as a home for Cartwright's stars

Date 2026-10-12. Agent g7-edges. `conjecture1_proved = False`. This is research, not progress on RH. AI work, not reviewed.
Code and logs are in `gate7/edges/`. Nothing else was modified, and no Lean was run.

## Verdict: REDUCES TO WEIL

The star condition is cheap. With one degree of freedom per vertex, every star has exactly one positive direction
(PROVED, rank argument). With N per vertex, every star has about N (PROVED for half-edges, COMPUTED otherwise). Any
single full-rank edge does this, p = 2 alone or an archimedean edge alone; it is not the prime symbols.

Even with perfect stars the bound is Σ k_j = (number of vertices) against a true count of 1. Cartwright closes the gap
with principal hats, but the test space has none: rad B = 0 (COMPUTED, 256 bits), and dim rad B ≤ 2 when W_full > 0
(PROVED). The Σ k_j − 1 relations must be positive directions of the star sum on the complement of the diagonal, and
counting them is Weil's criterion on the window.

Locality fails independently, **through the archimedean tail** once every prime is an edge. The residual is zero for
cells of length ≥ ½ and tends to the whole archimedean cross coupling as cells shrink. Dropping it raises the count from 1
to 3–111. e9's independent run (§6) reproduces all of this; its residual is mostly the primes outside its S-unit lattice.

## 0. Set-up

The orientation is B = −W_nopole = P − W_full, as in gate 7.

Vertices are n cells of length h on [−L, L], with Legendre degree < N (blocks from `../stars/cells.py`). Cells are
joined when some |log n − |c_j − c_k|| < h, i.e. Ψ(n) maps part of one onto the other. The prime part
Σ_n 2w_n ∫ g(u) g(u + log n), computed per (n, source, target) in float64, matches `cells.py` to 3e-15.

**Assignments.** Star j is cell j together with its prime neighbours.
- **half.** Star j gets the whole cell form B_jj plus half of each edge term touching j. Neighbours get no diagonal.
- **split.** Each B_kk is shared equally among the 1 + deg(k) stars containing k.
- **lap.** Prime edges are rewritten exactly as 2w g g′ = |w|(g² + g′²) − |w|(g − sgn(w) g′)², giving a vertex mass
  plus an NSD edge. The archimedean term is put in Dirichlet form, −C‖g‖² − ¼∬(g(u) − g(v))² K, and its edges are NSD
  because K > 0. Masses go to the vertex and NSD pieces are split half and half.
- **full.** As half, but in the −W_full orientation, with the pole cross blocks put on edges.

Cross terms between cells that are not prime-adjacent form the residual R = B − Σ M_j.

## 1. Star counts (task 1)

**One degree of freedom per vertex (PROVED).**
- *half.* [[a, c^T/2], [c/2, 0]] with c ≠ 0 has inertia (1, 1, 0^{m−1}), so k_j = 1.
- *lap.* The NSD edges vanish when the neighbour equals the centre, so k_j = 1 exactly when the vertex mass is positive.
- *Checked (COMPUTED).* At N = 1, k_j = 1 for every star, with margins 0.6 to 2.8.

**N dimensions per vertex: k_j = N for half (PROVED).** For [[A, C], [C^T, 0]] with dim A = N, rank C ≤ pos ≤ N. The
coupling blocks have full rank (COMPUTED).

**k_j for zeta (COMPUTED).**

| L, n, h, N | half | split | lap | full (true count 0) |
|---|---|---|---|---|
| 1, 4, ½, 4 | 4 | 5–6 | 4 | 4 |
| 1, 4, ½, 12 | 12 | 8–9 | 7–8 | 12 |
| 1, 8, ¼, 4 | 4 | 5–7 | 4 | 4 |
| 2, 8, ½, 4 | 4 | 10 | 4 | 4 |
| 2, 8, ½, 12 | 12 | 17 | 12 | 12 |
| 2, 16, ¼, 4 | 4 | 14–16 | 4 | 4 |

**Sources (COMPUTED, ablation at the middle vertex).** The bare cell form B_jj has one positive direction, as in gate 7.
- *half.* Adding the prime edges gives N, and so do the edges of p = 2 alone. Archimedean edges alone give N, or 10 of
  12 at N = 12.
- *lap.* Moving the in-window archimedean far mass (eigenvalues 1.7 to 4.8) off the diagonal already gives N, or 8 of
  12. Prime masses added to B_jj give 1 to 4 at L = 1 and the full N at L = 2.

So the count does not fail *through the prime symbols* in particular. In the lap rule I expect the count to stay finite as N → ∞, since
the in-cell Dirichlet energy grows with frequency (CONJECTURED). It is not one: 7–8 at L = 1, N = 12 (COMPUTED, not
converged).

**DH stars are better than zeta's (COMPUTED).** At L = 1, DH's lap stars have **exactly one** positive direction each,
for N = 4, 8, 12 (margins about 0.3); zeta's have 4 to 8. As in gate 7, the stars do not see the arithmetic.

## 2. Residual coupling (task 2)

Σ M_j + R = B to 1e-14 in every run. R has no prime part, by construction (checked).

**Archimedean tail (COMPUTED, N = 2).**

| zeta, L = 1: h | ½ | ¼ | ⅛ | 1/16 |
|---|---|---|---|---|
| prime-adjacent separations | 3/3 | 6/7 | 8/15 | 9/31 |
| ‖R‖/‖arch cross‖, half | 0 | 0.57 | 0.84 | 0.93 |
| pos(Σ M_j), half (true 1) | 1 | 4 | 5 | 3 |
| pos(Σ M_j), lap (true 1) | 1 | 13 | 29 | 61 |

At L = 2 and h = 1/16: 37/63 separations are adjacent, the ratio is 0.86, and pos(Σ M) is 19 (half) or 111 (lap).

**As h → 0 (PROVED).** Prime edges cover only separations within h of the finitely many log n < 2L, so R tends to the
whole archimedean off-diagonal kernel; |u − v| < log 2 − h is never prime-adjacent. Under lap R is NSD (K > 0), so
dropping it is legitimate in an upper bound, but the counts then rise to 13–111.

**Poles.** P is absent from B (it is the 2(D·H)(D·V) term). Under full it adds to R (0.28 relative at L = 1, h = ¼);
P = 2G(½)G(−½) couples every pair, so it is never local.

## 3. Count bound and relations (task 3)

Let Q = ⊕M_j on X = ⊕ R^{star j}, and let U be the image of the test space, so that Q|_U = Σ M_j. For nondegenerate Q
(PROVED, standard),

  pos(Q) = pos(Q|_U) + pos(Q|_{U⊥}) + dim(U ∩ U⊥).

Cartwright's mechanism is the last term: principal hats absorb Σ k_v − 1 directions there.

**Residual-free configurations (COMPUTED).**

| zeta config | rule | Σ k_j | pos(B) | pos(Q\|U⊥) | dim U ∩ U⊥ |
|---|---|---|---|---|---|
| L = 1, n = 4, N = 1 | half, lap | 4 | 1 | 3 | 0 |
| L = 1, n = 4, N = 4 | half | 16 | 1 | 15 | 0 |
| L = 2, n = 8, N = 4 | lap | 32 | 1 | 30 | 1* |
| L = 2, n = 8, N = 12 | lap | 96 | 1 | 73 | 22* |

\*Float64 artefacts. At 256 bits B has no radical; its smallest |eigenvalues| are 4.1e-9 (N = 4) and
7.7e-26, 8.2e-25, … (N = 12). The starred directions are exactly B's eigenvalues below 1e-9 relative: Weil's
near-kernel, gate 3's truncated-Φ ladder. Under half, Q's own radical (zero neighbour diagonals) lies outside U and is
not counted.

- **Needed.** Σ k_j − 1 relations: n − 1 at N = 1, and nN − 1 under half.
- **Principal relations in the test space.** None (COMPUTED). At most two (PROVED): B(h, ·) = 0 forces
  h = W_full^{−1} P h.
- **Hats.** Even if principal, one hat per vertex supplies at most n − 1 relations. That is exactly enough at N = 1 and
  short by n(N − 1) otherwise. The hats are not principal: Q(ιh, ιy) = B(h, y) for every residual-free assignment, so
  gate 7's defects (0.07 to 0.8) carry over unchanged (PROVED). The defect belongs to B, not to the decomposition.
- **What carries the count.** Every relation is a non-isotropic positive direction of Q on U⊥. Exactly Σ k_j − 1 of them
  means pos(B) = 1: Weil positivity on the window (Bombieri's form, tests with G(±½) = 0).

## 4. DH control (task 4)

- **Stars.** They pass where zeta's fail (lap, L = 1). Under half, both have k_j = N.
- **Global count.** At L = 2, n = 16, N = 12, pos(B_DH) = 2 (COMPUTED). This is gate 7's pair near r ≈ 85, and it is
  not resolved at N ≤ 4.
- **Where it shows.** DH needs one relation fewer than zeta, out of about 190, invisible in every star. The one local
  asymmetry: DH's mixed-sign b(n) make a signed edge graph, zeta's Λ(n) ≥ 0 an unsigned one (PROVED); its effect was
  not computed. Residuals behave as for zeta.

## 5. What a refinement would need

These are CONJECTURED necessary conditions. Whether a refinement meeting them exists is SPECULATIVE.

1. **Rank-one edges.** The half-edge count is the coupling rank, and Cartwright's edges have rank one, so vertices must
   be points. Subdividing by place does not help: p = 2 alone has full rank.
2. **An enlargement Ũ ↠ (test functions) whose kernel holds one hat per vertex, less one.** The test space has at most
   two principal elements, while point vertices need #vertices − 1.
3. **A local home for the archimedean tail.** Thick vertices of length at least log 2 remove the short-range residual
   but bring back N > 1. Complete archimedean edges lose the prime structure. 
4. **A finite-rank prime contribution per star.** For example, band-limited cell profiles, so that each Ψ(p^k) block
   has bounded rank. Untested.
5. **A local mechanism that fails for DH.** The only candidate seen is that DH's prime graph is signed and zeta's is not.

## 6. Independent cross-check: e9's `[auditor's tree]/stars/s1_stars.py`

e9's run is unreviewed. I ran it read-only (`edges/log_e9_s1_repro.txt`), re-implemented it with the terms kept
separate (`edges/e9_crosscheck.py`), and repeated the test with orthonormal cells (`edges/rstars.py`, L = 3,
h = ½, ¼, ⅛, N = 1, 2, 4).

**Reproduced.** Its numbers reproduce exactly.
- *Global count.* B has one positive direction at ε = 0.05 for every threshold from 1e-12 to 1e-3 (smallest
  |eigenvalue| 5.7e-6). Every cell model gives 1 as well.
- *Per-star count.* Every star has k = 1 for R ∈ {0, …, 3}.
- *Residual.* The norm left outside the stars is 93 to 69, against ‖B‖ = 126.
- *Conditioning.* e9's caveat stands. The bumps overlap up to 0.76 at ε = 0.05 and 0.97 at ε = 0.15. At ε = 0.15, B has
  numerical rank 8 out of 31, and its positive count depends on the threshold (3 at 1e-12, 1 at 1e-9). The "one large eigenvalue plus near-zero bulk" picture fits ε = 0.15 (median |eigenvalue| 1e-11), but not ε = 0.05 (median 0.29, upper quartile 3.8). So the normalisation dominates only at the wider bumps, and the ε = 0.05 results stand.

**But the per-star count is automatic.** e9's vertices have one degree of freedom, so §1's rank argument gives k = 1
for every star with an edge, whatever the values (an isolated vertex has k = 0, diagonal −0.74). In the cell class,
prime-only, archimedean-only and combined stars all give k_j = 1 at N = 1 and k_j = N at N = 2, 4 (COMPUTED). Prime
edges and the archimedean tail give **identical** per-star results, set by the vertex dimension.

**The residual is not mostly archimedean.** That half of e9's claim is refuted. Residual norms by term, with all three
star types sharing the same vertices:

| model | stars | arch | primes in S | primes outside S | pos(Σ M) |
|---|---|---|---|---|---|
| e9 bumps, ε = 0.05 | S-edges, R = 0 | 18.3 | 6.2 | **76.4** | 12 |
| e9 bumps, ε = 0.05 | S-edges, R = 3 | 0.9 | 1.5 | **67.6** | 10 |
| cells, h = ⅛, N = 2 | S-edges, R = 0 | 3.5 | 0 | **10.4** | 17 |
| cells, h = ⅛, N = 2 | all primes, R = 0 | 3.1 | 0 | n/a | 20 |
| cells, h = ⅛, N = 2 | all primes, R = 0.7 | 0.38 | 0 | n/a | 21 |

The S-unit lattice omits every prime ≥ 5, and those Ψ(p) terms dominate. With every prime an edge (§2) the residual is
purely archimedean; it shrinks with R but stays load-bearing: 1.5% of ‖B‖ at h = ⅛ moves the count from 1 to 21.

**Verdict on "per-star count holds, residual coupling fails, mostly archimedean".**
Per-star count holds: true but vacuous (a rank identity; k_j = N otherwise). Residual coupling fails: confirmed in
both models. Mostly archimedean: only once every prime is an edge; on the S-unit lattice it is the omitted primes.

## Reproduce

```
cd gate7/edges; PY=[local engine dir]/venv/bin/python
$PY t_check.py                                                    # pieces vs cells.py; NSD checks
$PY stars_run.py zeta "1:4:1,1:4:2,1:4:4,1:8:1,1:8:2,1:8:4" rel  # log_stars_zeta_L1.txt
$PY stars_run.py zeta "1:4:4,1:8:4,1:16:2,2:8:2,2:8:4,2:16:2,2:16:4,1:4:6" rel   # log_stars_zeta.txt
$PY stars_run.py dh "1:4:4,1:8:4,2:8:4,2:16:4,2:32:3" rel         # log_stars_dh.txt
$PY stars_run.py zeta "2:8:12" rel; $PY stars_run.py dh "2:16:12"; $PY stars_run.py dh "1:4:12,1:8:8"; $PY stars_run.py zeta "1:4:12"
$PY resid_scan.py zeta; $PY resid_scan.py dh; $PY t_radical.py
$PY [auditor's tree]/stars/s1_stars.py; $PY e9_crosscheck.py 0.05; $PY e9_crosscheck.py 0.15
$PY rstars.py 3 24 1; $PY rstars.py 3 12 1; $PY rstars.py 3 24 4; $PY rstars.py 3 48 2
```
