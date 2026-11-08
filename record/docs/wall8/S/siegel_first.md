# WALL-8 track S: "Siegel first". The Conrey–Iwaniec chain on synthetic objects with a real zero; KT-S1; Deuring–Heilbronn in the Beurling class

Track S (session 016MHXfy), 2026-10-15. AI work. **conjecture1_proved = False. Nothing here is progress on RH.**
Labels: PROVED / COMPUTED (float, one seed unless stated) / CITED-READ (I read the text at the lines named) /
CITED-ABS / CITED-SECOND (read in a citing paper or a team memo) / FROM MEMORY / HEURISTIC. Scripts and outputs under
`out/` (BLAS pinned to one thread in every script). Written only under `wall8/S/`. bb's scope notes S1–S4
(`[auditor's tree]/review_wall8/CHECKLIST.md`) are applied throughout and marked where they bite.

What I read: `wall8/PLAN.md`; `wall7/gates/gate0.md`; `tagteam/SYNTHESIS_2026-10-15.md` §2–3; `wall7/W/coincidence.md`
§2 and §5 (CI's statements quoted there, CITED-READ by W); Conrey–Iwaniec arXiv math/0111012 pp. 1–8 myself
(`out/refs/ci_p1_8.txt`, pdftotext of the arXiv PDF: the lacunarity paragraph p. 4 = l.163–168 of the extraction,
(1.17) p. 5 = l.265); `wall7/R/rigidity.md` §4.3, §6, §7 (KT53, KT54); Benli–Goel–Twiss–Zaman arXiv 2410.06082v3
(`wall7/R/refs/bgtz_deuring_heilbronn_2410.06082.txt`: §1 l.16–140, Lemma 2.8 with proof l.228–262, §4 opening
l.301–330, the positivity step (5.4) l.820–870); `wall2/gates/gate0.md` row H; `wall2/H/harness.py` (`get()` at
l.270–276 builds only zeta/EP5/EPQ2/DH; BZ is `wall2/H/beurling.py` class `BZ`, read in full); `wall2/H/README.md` §3
(BZ, l.163–245) and `out/bz_audit.txt`; `wall5/D1/frontier.md` §D.4; `wall5/D1/bdr_deletion_d1.py` in full;
`wall5/D1/position_twist.md` "Exact tuning (PT2)" l.137–151 and the KT58 dated note l.312–324; `wall6/Q1/dictionary.md`
§3–4.1; `[auditor's tree]/review_wall8/CHECKLIST.md`.

Revision 1 (2026-10-15, after bb's PASS at md5 ced0db893af4db00c579c40bf47809da, `[auditor's tree]/review_wall8/REVIEW_S.md`):
wording nits S-N1–S-N5 applied (S5 "refuted" wording on BDR-deletion; the x/log x lacunary-range claim labelled
HEURISTIC+COMPUTED; q > 400,000 noted wherever BGTZ Lemma 2.8's band is quoted; "(F) CONJECTURED" for BZ-real kept and
stated next to the decade sups; §5.1 attributions stay FROM MEMORY) and the INFL point carried into §0.3 explicitly.
No numbers changed. Pre-edit copy: `out/siegel_first_pre_bbnits.md` (md5 ced0db893af4db00c579c40bf47809da).

Revision 2 (2026-10-15, auditor's optional S nits, `[auditor's tree]/review_wall8/REVIEW_GATE.md`): Lemma S1's identity
A = (1−β)g(β) "to all printed digits" is now stated as a consistency check by construction (ζ_P vanishes at the planted
β by its factorisation), with the inequality A ≤ (1−β)C_θ/(β−θ) named as the only non-trivial numerical check (§0.3,
§3); §0.4's "satisfied by those objects" now excludes INFL, as §4 step 3 does. No numbers changed. Pre-edit copy:
`out/siegel_first_pre_rev2.md` (md5 4920925e81a30ea03decb7d005e56a8e).

---

## 0. Summary (one screen)

1. **BZ has no real zero (bb S1).** Its off-line zeros are the pair 0.85 ± 14.1347i. The CI chain is UNDEFINED at its
   first step on BZ: a complex zero imposes no relation between 1 − Re ρ and the residue (COMPUTED: residue 1.229
   against 1 − β = 0.15; the pair's pole-cancellation factor |1−ρ|²/|2−ρ|² = 0.9935, i.e. none; ψ_P(x)/x = 1.09 … 0.99,
   no prime depletion). This is a finding, not a failure of lacunarity. The real-zero objects used instead: (a)
   **BDR-deletion(α)**, real zero at α (α = 0.75 inside the proved window (0.7192, 0.8); α = 0.90, 0.95, 0.99
   EXTRAPOLATED, with a new caveat, item 7); (b) **BZ-real(β)**, built here: the DMV mechanism of BZ with a SIMPLE real
   zero, prime density (1 − 1/x)(1 − x^{β−1})/log x ≥ 0 (no switch-on), continuous zeta s(s−β)/((s−1)(s−β+1)), zero set
   in Re s > 1/2 exactly {β} for every realisation (PROVED, the WALL-2 reviewer's argument), β = 0.85, 0.95, 0.98, 0.99.
   Why both: BDR-deletion has ℕ-support and integer multiplicities (the brick) but its on-line zeros are ζ's; BZ-real
   has no critical line at all; the chain's later steps need both views.
2. **The chain step by step (§2).** On both objects the proved first half goes through: real zero ⇒ small residue ⇒
   depleted primes ⇒ few integers (COMPUTED: BZ-real A/(1−β) = 0.914, 0.960, 0.976, 0.984 at β = 0.85, 0.95, 0.98,
   0.99; ψ_P(x)/x = 1 − x^{β−1}/β to three digits; BDR-deletion A = 0.258, 0.134, 0.083, 0.014 at α = 0.75, 0.90,
   0.95, 0.99; ψ_{P′}(x)/x = 1 − x^{α−1}/α + (double-hit term) to 3–4 digits; N_{P′}(x) ≍ x/log x in the lacunary range
   x ≪ exp(1/(1−α)) and → Ax beyond it). Both FAIL at step S4, "lacunary coefficients ⇒ L nearly constant in the
   strip": clause **FE** (the approximate functional equation of conductor q turns a lacunary Dirichlet polynomial of
   length t√q into L(1/2 + it); without it the strip values are not determined by the coefficients). S5 (root-number
   progression) is UNDEFINED on BZ-real (no FE, no critical line), and the chain's prediction at S5 is refuted on
   BDR-deletion, whose on-line zeros are
   exactly ζ's (PROVED: ζ_{P′} = ζ × an analytic zero-free factor in the window), GUE-like with Lehmer pairs at every
   height, independent of α. S6 (the q-versus-T window (10.4)) is UNDEFINED on both: no second conductor.
   (The x/log x description of N_{P′} in the lacunary range is HEURISTIC+COMPUTED: at α = 0.99 the observed
   N_{P′}(x) log x/x = 0.32–0.39 over 10²–10⁷ supports "x/log x up to a bounded factor" on the computed range only.)
3. **The lead's hypothesis, derived (bb S2) and corrected (§3).** Zeros enter ψ_P, not N_P. What pole + positivity +
   continuation give is **Lemma S1 (PROVED)**: with N_P = Ax + E(x), |E(x)| ≤ C_θ x^θ, one has ζ_P(s) = A/(s−1) + g(s),
   g(s) = A + s∫_1^∞ E(x)x^{−s−1}dx, so at a real zero β: A = (1−β) g(β) and **A ≤ (1−β) C_θ/(β − θ)**, the Beurling
   analogue of BGTZ Lemma 2.8's L(1, χ₁) ≤ 0.18 (1−β₁)(log q)². COMPUTED on BZ-real with θ = 1/2 and C_θ measured to
   10⁶: the identity A = (1−β)g(β) holds to all printed digits (g(β) = 0.9136, 0.9595, 0.9842), a consistency check by
   construction (ζ_P vanishes at the planted β by its factorisation, so g(β) = A/(1−β) identically); the only
   non-trivial numerical check is the inequality, and it holds with room (A = 0.137 ≤ 0.370; 0.048 ≤ 0.106;
   0.0098 ≤ 0.0202). **No range statement comes out of it**: N_P ≍ Ax for
   all x; the range x ≤ exp(c/(1−β)) is a PRIME-side statement, ψ_P(x) = x(1 − x^{β−1}/β) + O(1) (exact for the
   continuous object, PROVED; COMPUTED to three digits for the discrete one), and the saving there is the factor
   (1−β) log x, never a power of x. So "N_P(x) ≪ x^{1−δ} on x ≤ exp(c/(1−β₁))" is dropped. **"Few integers" is
   relative to C_θ, and C_θ is free in the Beurling class**: the INFL object (same simple zero at 0.95, extra uniform
   prime density on (1, e], everything non-negative, single pole in Re s > 0) has residue 12.1, N_P(x)/x ≈ 12.6 at 10⁶,
   winding +1 at 0.95, and C_θ ≥ 675: the inequality holds (12.1 ≤ 75) because a prime at 1.092 made C_θ huge. (BZ-real's
   own (F) at θ = 1/2 stays CONJECTURED: its decade sups of |N − Ax|/√x, 0.35 → 0.07, are consistent with it and do
   not establish it.) The H README's heavy-tailed BZ residues across seeds are the same mechanism. **The INFL point, for the gate: C_θ is free
   in the Beurling class (a bounded number of tiny primes inflates the residue and C_θ together), so "small residue"
   is not generic as an absolute statement; for ζ_K the growth constant is Pólya–Vinogradov's log² q (BGTZ Lemma 2.8,
   q > 400,000), so the conductor enters CI's chain at step S1, before the FE and before the window.** The lead's
   placement of the failure (FE, second conductor) is CONFIRMED; the genericity claim is true only relative to C_θ.
4. **KT-S1 (§4) is a restatement of KT53(b) as a pre-run declaration (bb S3), not new content.** Its calibration list is
   KT53(b)'s (R §4.3). What it adds operationally: the Siegel claim is written BEFORE the ζ-run, with four outcome
   types (nothing / no β₁ / repulsion / ordinate), and the mechanism's Siegel-excluding step is run on BZ-real,
   BDR-deletion and INFL, where it must fail at a named clause; "L(1, χ) small ⇒ lacunary" alone is inadmissible content
   (it is generic by Lemma S1 and satisfied by BZ-real and BDR-deletion; INFL is excluded, as in §4 step 3: it shows
   that "small residue" itself needs a growth clause). KT58 (the Dedekind instance test, position_twist.md l.322)
   is the conjecture-side companion.
5. **Deuring–Heilbronn in the Beurling class is NOT a theorem (bb S4, §5).** Clauses of the classical argument: (i)
   positivity of the local data of ζ·L(χ₁)·L(χ)·L(χχ₁) (Λ_F ≥ 0), or of a(n) = Σ_{d|n} χ₁(d) ≥ 0 (BGTZ (4.2), (5.4),
   CITED-READ); (ii) the Hadamard zero-sum identity −F′/F(σ) = 1/(σ−1) − Σ_ρ Re 1/(σ−ρ) + O(log q): FE + finite order +
   no other singularity, with the conductor as the scale; (iii) for the log(1/(1−β₁)) gain, a character-sum / sieve
   estimate mod q (BGTZ Thm 4.3/5.1; Linnik's power sums classically, FROM MEMORY). Zoo counterexamples (COMPUTED;
   structure PROVED): a Beurling system with a DOUBLE real zero at 0.9 (winding +2.0000, residue 1.33); one with
   simple real zeros at 0.95 and 0.90 (windings +1.0000, +1.0000; box count 2 − 1 = +1.0000); one with 0.95 real plus a
   pair 0.85 ± 2i (§5.2). Positivity (i) holds for every Beurling system; clause (ii) is what fails. In the ζ-strength
   class (F)_θ, θ < 1/2, no object with any real zero is known, so the question is untestable there (the wall).
6. **Calibration across the zoo (§6):** the chain can start only on an object with a real zero in (1/2, 1); DH,
   EP5/EPQ2, TW, G, N8/ζ_A, PT2, BZ die at S1 for a named clause (no pole / no Euler product / complex zero / double
   pole). G's periodic zero rows are a "root-number progression" of a degree-0 FE, not a Siegel effect.
7. **Caveats:** one seed per object; BZ-real's (F) exponent CONJECTURED at θ = 1/2 as for BZ; BDR-deletion at α ≥ 4/5 is
   EXTRAPOLATED and acquires a second singularity in the strip: the double-hit factor ζ_D has a branch point at 3α − 2
   (HEURISTIC law P(double) = ℓ³/6, COMPUTED to 0.1–1 %: 1289/1303, 11823/11780, 70574/70580 double hits), in Re s > 1/2
   for α > 5/6; only its real-axis facts are PROVED. No new mechanism; the Siegel-zero problem is untouched.

---

## 1. The chain, with the clause each step uses

Objects: K = ℚ(√−q), χ = χ_{−q}, ζ_K = ζ·L(s, χ), L(s, ψ) a class-group Hecke L-function, λ(n) = Σ_{Nα=n} ψ(α)
(CI (1.17)). The "proved half" is CI Proposition 10.1 (W §2, verbatim there; CITED-READ p. 58 by W), whose mechanism
CI describe on pp. 4–5 and 8 (CITED-READ by me: p. 4 = l.163–168 of `out/refs/ci_p1_8.txt`: "Assuming the class
number h is small (or equivalently that L(s, χ) has an exceptional zero) we find that χ(p) = −1 and a_f(p) = 0 quite
often if p ≪ √q. In other words χ(m) pretends to be the Möbius function µ(m) on squarefree numbers … Lan(s, f) behaves
like a constant (no matter what s and f are!)"; p. 5 = l.263–266: "the crucial feature - the lacunarity of the
coefficients (1.17)"). The proved direction is Siegel zero ⇒ few small gaps (W §2, §5(a)).

| step | statement | clause(s) it uses | status on ζ_K |
|---|---|---|---|
| S1 | real zero β₁ near 1 ⇔ L(1, χ) small: 0.72 ≤ L(1, χ₁)/(1 − β₁) ≤ 0.18 (log q)² for q > 4·10⁵ (BGTZ Lemma 2.8, CITED-READ l.233–262) | pole (residue = L(1, χ)); **real** zero (mean value on [β₁, 1]); upper bound: growth L′ ≪ log² q (Bordignon; Pólya–Vinogradov: the conductor scale); lower bound: positivity a(n) ≥ 0, a(1) = 1, and a contour shift to Re s = 1/2 − β₁ using convexity (BGTZ Thms 2.3–2.4: FE + conductor) | PROVED |
| S2 | L(1, χ) small ⇒ χ(p) = −1 for most p ≪ √q (CI p. 4) | positivity + Euler product (λ ≥ 0 multiplicative: ∏_{p≤z}(1 + (1+χ(p))/p) ≲ Σ_{n≤x} λ(n)/n); pole (Σ_{n≤x} λ(n)/n = L(1, χ) log x + c + error); the error term of N_K (hyperbola method + Pólya–Vinogradov: conductor) | PROVED (standard; CITED-READ at the level of CI's p. 4) |
| S3 | ⇒ λ(n) lacunary: supported on integers built from split primes and squares, ≍ x(log x)^{−1+o(1)} of them up to x in the range | support exactly ℕ (a "coefficient" is a value at n ∈ ℕ); integrality/positivity (λ(n) ∈ ℤ_{≥0}) | PROVED |
| S4 | lacunary ⇒ L(s, ψ) "behaves like a constant" in the strip: mean value Thm 6.1, principal estimate (9.12) (W §2, CITED-READ by W) | **FE**: the approximate functional equation of conductor q (length t√q) expresses L(1/2 + it, ψ) through the coefficients; mean value on the critical line | PROVED |
| S5 | nearly constant + FE ⇒ zeros near the root-number progression (7.26), Lemma 7.5 / Cor. 7.6 | **FE** (root number X(1/2 + it) = (e/(tQ))^{2it}(1 + ε(t)), Q = √q/2π) | PROVED |
| S6 | ⇒ few small gaps among ζ's zeros in the window (log q)^{A+6} ≤ log T ≤ L(1, χ)^{−1/2}(log q)^{−A−3} (10.4), count ≪ α^{−1}T(log q)^{−A} (10.9) | **second conductor**: q against T; the L(1, χ)^{1/2} term of (9.12) | PROVED |

Reading: S1–S3 are "pole + real zero + positivity + a growth bound at the conductor scale"; S4–S5 are "FE"; S6 is
"two scales". The conductor already enters S1 (the log² q bound) and S2 (the error term); §3 makes this precise.

## 2. Running the chain on the synthetic objects

### 2.1 The objects

**BZ (wall2/H, as built).** Prime density (1 − 1/x)[1 − 2x^{−0.15}cos(14.1347 log x)·1{x ≥ 205}]/log x, continuous
zeta s/(s−1)·(s−ρ)(s−ρ̄)/((s−ρ+1)(s−ρ̄+1))·e^{E(s)}, ρ = 0.85 + 14.1347i, one prime per unit of density mass, seed
20261014; zero set in Re s > 1/2 exactly {ρ, ρ̄} for every realisation (PROVED, H README §3). **Its planted zero is a
complex pair** (bb S1). `harness.get()` does not build it; `beurling.BZ` does.

**BZ-real(β) (this track, `out/bzreal.py`).** Same mechanism with a SIMPLE real zero: w(x) = (1 − 1/x)(1 − x^{β−1})/log x
≥ 0 for all x > 1 with no switch-on, so E ≡ 0 and ζ_C(s) = s(s−β)/((s−1)(s−β+1)) exactly: simple pole at 1, simple
zero at β, a pole at β − 1 < 0, nothing else. Discrete primes as in BZ (seed 20261015, X = 10⁷). ζ_P = ζ_C e^{Z} with Z
analytic and zero-free on Re s > 1/2 (the reviewer's argument in H README applies verbatim), so the zero set of ζ_P
in Re s > 1/2 is exactly {β} (PROVED; COMPUTED windings +1.0000 at all four β, radius (1−β)/2 for β ≥ 0.98 since a
radius 0.02 circle touches the pole; box counts zeros − poles = 0.0000 on [0.55, 1.3] × [−2, 40]; sign change across β
on the real axis). Residue of ζ_C: (1−β)/(2−β). The first prime sits where ∫_1^x w = 1, i.e. near 1/(1−β) up to logs:
COMPUTED first primes 4.54, 9.05, 18.3, 33.0 at β = 0.85, 0.95, 0.98, 0.99; no prime at all below that.
Variants for §3 and §5: INFL (extra uniform prime density v on (1, e]), DBL (double real zero), 2REAL (two simple real
zeros), MIX2 (real zero + complex pair), with switch-on points chosen so that the density bracket stays ≥ 0.1 beyond
them (min w on the grid > 0 in every case).

**BDR-deletion(α) (wall5/D1 §D.4; sampler re-implemented line for line in `out/bdr_near1.py`).** F(x) = Σ_{p≤x} p^{α−1};
U_j ~ Unif(j−1, j]; P_j the prime with F(p−) < U_j ≤ F(p); S the multiset {P_j}; P′ = ℙ \ supp S.
ζ_{P′}(s) = ζ(s)∏_{p∈supp S}(1 − p^{−s}): support ⊆ ℕ, multiplicities 0/1, residue A = ∏_{p∈supp S}(1 − 1/p).
Deterministic facts (PROVED): |#{P_j ≤ x} − F(x)| ≤ 2 (COMPUTED max deviation 0.999–1.000 at all four α);
Σ_{p∈supp S} p^{−σ} = log ζ(σ + 1 − α) + O(1) for real σ > α (partial summation); hence ζ_{P′}(σ) is defined on (α, 1]
by the absolutely convergent product, is < 0 on (α, 1) (ζ(σ) < 0 there, the product positive), → −∞ as σ → 1⁻ and → 0
as σ → α⁺ (COMPUTED: α = 0.95: −0.74, −2.55, −15.0 at σ = 0.965, 0.98, 0.995; +3.14 at 1.05): the sign pattern of ζ_K
with a Siegel zero. Analytic status: α ∈ (0.7192, 0.8) is the proved window (D1 §D.4, under QRH(1 − α/2); BDR Rem. 5.2
needs α < 4/5). α = 0.75 is IN the window; α = 0.90, 0.95, 0.99 are EXTRAPOLATED, with a specific new feature: the
double-hit set P_D = {p hit twice} has P(p ∈ P_D) ≈ ℓ³/6, ℓ = p^{α−1} (HEURISTIC: the interval of length ℓ straddles a
unit boundary with probability ℓ, pieces ℓ₁ + ℓ₂ = ℓ, P = ℓ₁ℓ₂, mean ℓ²/6; COMPUTED predicted/observed double hits
3/2, 1303/1289, 11780/11823, 70580/70574), so π_D(x) ≍ x^{3α−2}/log x and the factor ζ_D = ∏_{P_D}(1 − p^{−s})^{−1} of
ζ_{P′} = ζ·ζ_D/ζ_S has a branch point at s = 3α − 2 (0.70, 0.85, 0.97 at α = 0.9, 0.95, 0.99): in Re s > 1/2 for
α > 5/6, above α/2 for α > 4/5, which is exactly BDR's Rem. 5.2 limit. The extrapolated objects therefore carry a second
singularity in the strip below the real zero, and only their real-axis statements are PROVED.

### 2.2 Step-by-step verdicts

| step | BZ (complex pair) | BZ-real(β), β = 0.85 … 0.99 | BDR-deletion, α = 0.75 (window) | BDR-deletion, α = 0.90 / 0.95 / 0.99 (extrapolated) |
|---|---|---|---|---|
| S1 real zero ⇒ small residue | **UNDEFINED, clause "real zero"** (bb S1): no mean-value relation; residue 1.229 (1.48, 2.81, 7.70 on other seeds, H README) vs 1 − β = 0.15; \|1−ρ\|²/\|2−ρ\|² = 0.9935 (COMPUTED) | **goes through** by Lemma S1: A = (1−β) g(β); A/(1−β) = 0.914, 0.960, 0.976, 0.984 (COMPUTED) | **goes through** (PROVED by the product): A = 0.258, 1/ζ(2−α) = 0.218, A/(1−α) = 1.03 | **goes through**: A = 0.134, 0.083, 0.014; A/(1−α) = 1.35, 1.66, 1.41 (the double-hit term slows the decay below (1−α), HEURISTIC ≈ (1−α)^{5/6}) |
| S2 ⇒ χ(p) = −1 for most small p (prime depletion for log x ≪ 1/(1−β)) | not applicable (no depletion: ψ_P/x = 1.09, 1.05, 1.05, 1.02, 0.99 at 10²…10⁶) | **goes through**: ψ_P(x)/x = 1 − x^{β−1}/β to three digits at every β (table §2.3); no prime below ≈ 1/(1−β) | **goes through**: ψ_{P′}/x vs 1 − x^{α−1}/α: 0.9572/0.9578 (10⁶), 0.9761/0.9763 (10⁷); fraction of primes ≤ x deleted 0.40 → 0.024 | **goes through** with the double-hit correction + x^{3α−3}/(6(3α−2)): α = 0.99 at 10⁷: 0.2462 observed vs 0.2462 (0.1403 without it); supp S is 75–80 % of the primes to 10⁷ (the straddle caps P(deleted) at ℓ − ℓ³/6, not ≈ 1) |
| S3 ⇒ lacunary coefficients / few integers | not applicable (N_P ≈ 1.23x) | **goes through** in the Beurling sense: N_P(x)/x → A (0.1400 → 0.13707 over 10²…10⁶ at β = 0.85; 0.0700 → 0.04800 at 0.95; 0.0300 → 0.01954 at 0.98; 0.0200 → 0.00985 at 0.99); "coefficient at n ∈ ℕ" is UNDEFINED (random real support) | **goes through**, and the support IS ℕ with 0/1 multiplicities: N_{P′}(x)/x → 0.258 | **goes through**, lacunary regime visible: α = 0.99: N_{P′}(x) log x/x = 0.32–0.39 for 10² ≤ x ≤ 10⁷ (x/log x up to a bounded factor on the computed range, HEURISTIC+COMPUTED; CI's "χ pretends to be µ" count), far above A = 0.014, reached only beyond exp(1/(1−α)) = 10^{43} |
| S4 lacunary ⇒ nearly constant in the strip | — | **FAILS, clause FE/AFE**: no finite Dirichlet polynomial represents ζ_P(1/2 + it); ζ_P = ζ_C e^{Z}, \|ζ_C(1/2+it)\| → 1 but e^{Z} is the random part, not constant; the divisor is undefined for Re s ≤ 1/2 (dictionary §3.1) | **FAILS, clause FE**: ζ_{P′}(1/2 + it) = ζ(1/2 + it)·ζ_D/ζ_S with ζ_D/ζ_S ≈ e^{O(√log t)}/ζ(3/2 − α + it) (BDR (5.5)): the strip values are ζ's times a bounded-on-average factor, NOT nearly constant, although the coefficients are lacunary | same, with the branch point of ζ_D at 3α − 2 inside the strip |
| S5 ⇒ zeros near the root-number progression | — | UNDEFINED: no root number, no critical line; the only zero in Re s > 1/2 is β | **the chain's prediction at S5 is refuted**: the zeros of ζ_{P′} in Re s > max(α/2, 3α − 2) are {α} ∪ Z(ζ) (PROVED, algebraic: ζ_D/ζ_S analytic and zero-free there, a.s., in the window); the ordinates are ζ's, GUE-like with Lehmer pairs (W §6, T), for every α | same |
| S6 few small gaps in the q-vs-T window (10.4) | — | UNDEFINED: no second conductor, nothing selects a height | UNDEFINED as a window; the chain's conclusion is false: the small-gap statistics of ζ_{P′}'s on-line zeros are ζ's at every height, independent of α | same |

**Verdict.** On every synthetic object with a real zero the proved half runs through S1–S3 and stops at S4 (FE) and
S6 (second conductor), as the lead predicted; on the only object with a critical line (BDR-deletion) the chain's
prediction at S5–S6 is refuted outright: a real zero at α, however close to 1, does nothing to the ordinates, because
they are ζ's. Lacunarity is present (even over ℕ with integer multiplicities, in BDR-deletion) and carries no ordinate
information without the functional equation that CI's §6–7 use.

### 2.3 COMPUTED tables (`out/bzreal_results.txt`, `out/bdr_near1.txt`, `out/winding_fix.txt`, `out/sup_check.txt`;
JSON alongside)

BZ-real (X = 10⁷, seed 20261015; primes 594 193 / 350 969 / 172 604 / 92 809; min w on the grid 1.2·10⁻⁶ / 4.0·10⁻⁷ /
1.6·10⁻⁷ / 8.1·10⁻⁸ > 0; residues A = 0.137033 / 0.047977 / 0.019528 / 0.009842 = (1−β)/(2−β) × e^{Z(1)} with
e^{Z(1)} = 1.051 / 1.008 / 0.996 / 0.994; generalized integers ≤ 10⁶: 137 067 / 47 998 / 19 538 / 9 849):

| β | x | N_P(x)/x | ψ_P(x)/x | 1 − x^{β−1}/β | π_P(x) log x / x | (1−β) log x |
|---|---|---|---|---|---|---|
| 0.85 | 10² / 10⁴ / 10⁶ / 10⁷ | 0.1400 / 0.1375 / 0.1371 / — | 0.3874 / 0.7078 / 0.8525 / 0.8954 | 0.4104 / 0.7045 / 0.8519 / 0.8952 | 0.461 / 0.795 / 0.922 / 0.958 | 0.69 / 1.38 / 2.07 / 2.42 |
| 0.95 | 10² / 10⁴ / 10⁶ / 10⁷ | 0.0700 / 0.0482 / 0.0480 / — | 0.2105 / 0.3382 / 0.4727 / 0.5299 | 0.1639 / 0.3358 / 0.4724 / 0.5298 | 0.230 / 0.378 / 0.510 / 0.566 | 0.23 / 0.46 / 0.69 / 0.81 |
| 0.98 | 10² / 10⁴ / 10⁶ / 10⁷ | 0.0300 / 0.0198 / 0.0195 / — | 0.0738 / 0.1529 / 0.2261 / 0.2608 | 0.0694 / 0.1513 / 0.2259 / 0.2608 | 0.092 / 0.170 / 0.244 / 0.278 | 0.09 / 0.18 / 0.28 / 0.32 |
| 0.99 | 10² / 10⁴ / 10⁶ / 10⁷ | 0.0200 / 0.0100 / 0.0099 / — | 0.0350 / 0.0792 / 0.1203 / 0.1403 | 0.0354 / 0.0788 / 0.1202 / 0.1403 | 0.046 / 0.088 / 0.130 / 0.150 | 0.05 / 0.09 / 0.14 / 0.16 |

(The last column is the small-x expansion of the prime deficit, 1 − x^{β−1}/β ≈ (1−β) log x for (1−β) log x ≪ 1.)

BDR-deletion (sieve to 10⁷, seed 1):

| α | supp S | double hits obs/pred | A | 1/ζ(2−α) | A/(1−α) | N_{P′}/x at 10³, 10⁵, 10⁷ | N log x/x at 10⁷ | ψ_{P′}/x at 10⁷: obs / 1 − x^{α−1}/α / with D-term |
|---|---|---|---|---|---|---|---|---|
| 0.75 | 16 195 | 2 / 3 | 0.25794 | 0.2176 | 1.03 | 0.2570, 0.2579, 0.2579 | 4.16 | 0.9761 / 0.9763 / 0.9763 |
| 0.90 | 147 353 | 1289 / 1303 | 0.13449 | 0.0945 | 1.35 | 0.1400, 0.1352, 0.1347 | 2.17 | 0.7800 / 0.7783 / 0.7802 |
| 0.95 | 301 957 | 11 823 / 11 780 | 0.08288 | 0.0486 | 1.66 | 0.1020, 0.0886, 0.0851 | 1.37 | 0.5472 / 0.5298 / 0.5473 |
| 0.99 | 501 240 | 70 574 / 70 580 | 0.01413 | 0.0099 | 1.41 | 0.0400, 0.0287, 0.0240 | 0.39 | 0.2462 / 0.1403 / 0.2462 |

## 3. The lead's hypothesis: derivation (bb S2), numerical test, and correction

**Hypothesis (HEURISTIC, PLAN.md):** in a Beurling system a real zero β₁ near 1 cancels the pole's mass and forces
N_P(x) ≪ x^{1−δ} on x ≤ exp(c/(1−β₁)) from pole + positivity alone; so lacunarity is generic and the chain fails at
the root-number step or at the two-scale window.

**Lemma S1 (PROVED).** Let N_P be the integer-counting function of a Beurling system (N_P non-decreasing, N_P(1) = 1,
dN_P ≥ 0), and suppose N_P(x) = Ax + E(x) with |E(x)| ≤ C_θ x^θ for x ≥ 1 and some θ < 1. Then for Re s > 1,
ζ_P(s) = s∫_1^∞ N_P(x)x^{−s−1}dx = A/(s−1) + g(s), g(s) := A + s∫_1^∞ E(x)x^{−s−1}dx, and g continues analytically to
Re s > θ with |g(σ)| ≤ A + σC_θ/(σ − θ) for real σ ∈ (θ, 1]. If ζ_P(β) = 0 for some real β ∈ (θ, 1) then
A = (1 − β) g(β), hence A(1 − (1−β)) ≤ (1−β)βC_θ/(β − θ), i.e. **A ≤ (1 − β) C_θ/(β − θ)**.
(Positivity is used in "N_P non-decreasing" only through the meaning of A ≥ 0 and E; the inequality is the real-axis
identity bb stated. It is the Beurling form of BGTZ Lemma 2.8's upper bound L(1, χ₁)/(1−β₁) ≤ 0.18 (log q)² (q > 400,000), where
C_θ is Bordignon's L′ ≪ log² q, i.e. Pólya–Vinogradov at conductor q.) The pole at β − 1 of ζ_C does not interfere:
it lies in Re s < 0 < θ.

**COMPUTED test (`out/sup_check.py`, θ = 1/2, C_θ measured as sup_{x≤Y}|N_P − Ax|/x^{1/2} on the generated integers, a
finite-range lower bound for the true constant):**

| object | A | 1−β | C_θ (Y) | (1−β)C_θ/(β−θ) | A ≤ bound | g(β) = ζ_P(β) − A/(β−1) | A/(1−β) | decade sups of \|N−Ax\|/√x, 10¹…10⁶ |
|---|---|---|---|---|---|---|---|---|
| BZ-real 0.85 | 0.13703 | 0.15 | 0.863 (10⁶) | 0.370 | yes | 0.91355 | 0.91355 | 0.355, 0.209, 0.114, 0.100, 0.072 |
| BZ-real 0.95 | 0.047977 | 0.05 | 0.952 (10⁶) | 0.106 | yes | 0.95953 | 0.95953 | 0.262, 0.198, 0.089, 0.056, 0.039 |
| BZ-real 0.99 | 0.0098417 | 0.01 | 0.990 (10⁶) | 0.0202 | yes | 0.98417 | 0.98417 | 0.292, 0.104, 0.063, 0.027, 0.017 |
| INFL 0.95 | 12.118 | 0.05 | 674.6 (10⁵) | 74.96 | yes | 242.37 | 242.37 | 344, 596, 675, 674 (10¹…10⁵) |

The identity A = (1−β)g(β) holds to all printed digits in every case, but this is a consistency check by
construction: ζ_P vanishes at the planted β by its factorisation, so the column g(β) = ζ_P(β) − A/(β−1) equals
A/(1−β) identically. The only non-trivial numerical check is the inequality A ≤ (1−β)C_θ/(β−θ); it holds with room; and the
quantity g(σ) stays far below the bound A + σC_θ/(σ−θ) on (0.55, 1) (e.g. BZ-real 0.95: g = 1.08 … 0.96 against
10.5 … 2.0). The C_θ needed to make the inequality tight is 0.32, 0.43, 0.48 for BZ-real and 109 for INFL.

**What comes out, and what does not.**
- The residue is small RELATIVE TO C_θ: A ≤ (1−β)C_θ/(β−θ). N_P(x) ≍ Ax for all x ≥ (C_θ/A)^{1/(1−θ)}; no range
  statement about N_P follows, and none is true: in BZ-real N_P(x)/x is within 3 % of A from x = 10³ on. **The lead's
  "N_P(x) ≪ x^{1−δ} on x ≤ exp(c/(1−β₁))" is dropped.**
- The range phenomenon is on the PRIME side and comes from the explicit formula, not from Lemma S1: for the continuous
  object, −ζ_C′/ζ_C(s) = −1/s + 1/(s−1) − 1/(s−β) + 1/(s−β+1) gives EXACTLY (PROVED, inverse Mellin)
  ψ_C(x) = (x − 1) − (x^β − 1)/β + (x^{β−1} − 1)/(β − 1) − log x, so ψ_C(x)/x = 1 − x^{β−1}/β + O(log x / x), which is
  (1−β) log x·(1 + o(1)) for (1−β) log x ≪ 1, i.e. for x ≪ exp(c/(1−β)); the discrete ψ_P tracks it to three digits
  (§2.3, COMPUTED; analytically the discrete version needs the explicit formula with the e^{Z} contribution, which is
  CONJECTURED at the x^{1/2+ε} level, as BZ's (F) is). The saving is the factor (1−β) log x, never a power of x.
- What positivity adds (PROVED, one line each): π_P(x) ≤ N_P(x) − 1, so "few integers" ⇒ "few primes"; and
  Σ_{n≤x} 1/n ≥ ∏_{p≤z}(1 − 1/p)^{−1} − (z-smooth tail), so A log x + O(1) ≳ exp(Σ_{p≤z} 1/p): a small residue forces few
  small primes in Mertens' sense on z ≤ exp(c(1−β)^{−1/2}), weaker than the explicit-formula range.

**The growth clause is not generic: INFL.** Same simple zero at 0.95; density w + v·1{1 < x ≤ e} with
v = log((2−β)/(1−β)) = 3.0445 (designed so that the CONTINUOUS residue is exactly 1; 5.23 extra primes in (1, e] in
expectation); everything non-negative (min w on the grid 0.031), single pole in Re s > 0; COMPUTED: winding +1.0000 at
0.95, box count 0.0000 (zero and pole), first prime 1.092, discrete residue A = 12.118 (= 1 × e^{Z(1)} = 12.12: the
discretisation put a prime at 1.092, whose powers inflate everything), N_P(x)/x = 46.5, 30.9, 18.9, 14.0, 12.6 at
10², …, 10⁶ (12 583 703 generalized integers ≤ 10⁶), while ψ_P(x)/x = 0.3631, 0.3423, 0.4094, 0.4728, 0.5299 at 10², 10⁴,
…, 10⁷ against 1 − x^{β−1}/β = 0.1639, 0.3358, 0.4081, 0.4724, 0.5298: the primes beyond e are depleted exactly as in
BZ-real(0.95), the integers are not lacunary at all, and the real zero is unchanged. Lemma S1 is satisfied through
C_θ ≥ 675 and F′ on (β, 1) of size 294 (against 0.96 for BZ-real 0.95): in the Beurling class there is no lower bound on
prime size and no conductor to measure C_θ against, so a bounded number of tiny primes buys any residue. The same
mechanism is the H README's "a first prime near 1 inflates A" (BZ residues 1.23, 1.48, 2.81, 7.70 across seeds). For
ζ_K the clause is supplied by the conductor (no prime below 2; L′ ≪ log² q): the second scale enters at S1, before the
FE and before the window.

**Verdict on the hypothesis.** (a) Failure placement: CONFIRMED (S4 = FE, S6 = second conductor; §2.2). (b)
"Lacunarity is generic from pole + positivity": TRUE on the prime side via the explicit formula (continuation + growth,
not positivity) and TRUE on the integer side relative to C_θ (Lemma S1); FALSE as an absolute statement (INFL).
(c) The quantitative form "N_P ≪ x^{1−δ} on x ≤ exp(c/(1−β₁))" is replaced by: N_P ≍ Ax with A ≤ (1−β)C_θ/(β−θ) at all x;
ψ_P(x)/x = 1 − x^{β−1}/β + O(1/x) on the prime side. (d) Consequence for "Siegel first": since S1–S3 are generic
relative to C_θ, a mechanism's Siegel content cannot consist of "L(1, χ) small ⇒ lacunary ⇒ …" alone; KT-S1 step 3
makes that a test.

## 4. KT-S1 ("Siegel first"), provisional: a restatement of KT53(b) as a pre-run declaration (bb S3)

KT-S1 adds no content to KT53 (R §7): KT53 step 4 already says that a P\*-mechanism going through on every ζ_K
proves "no Siegel zero" and must exhibit the step and survive the literature list of R §4.3. KT-S1 only fixes the
ORDER (the Siegel claim is written before the ζ-run), the four outcome types, and the synthetic-object test of
step 3 (which uses this memo's objects). Number to be assigned by the Riemann researcher at closure.

*Scope.* As KT53: any mechanism M claimed to derive the empty step (no off-line zeros), RH, or a zero-free region
beyond the classical one, from P\* or from a subset of its clauses plus inputs every quadratic ζ_K also has (density for
d = 2; Landau–Page; convexity). Conjectures stated over ℕ-support systems with integer multiplicities go to KT58 (the
Dedekind instance test, position_twist.md l.322–324, provisional) first; if KT58 sends them to KT53(b), KT-S1 applies.
Hypothesis-scope rule as KT53: QRH(0.6)/RH may be assumed for ζ only, never for ζ_K.

*Protocol.*
1. **Declare the Siegel claim before the ζ-run.** Fix a hypothetical fundamental discriminant D and a real zero
   β₁ ∈ (1 − c/log|D|, 1) of L(s, χ_D), c ≤ 1/10 (McCurley's region, BGTZ (1.2), CITED-READ). Feed M the object
   ζ_K = ζ·L(s, χ_D) (P\*, degree 2, conductor |D|, Λ-weights (1 + χ_D(p)) log p). Write, with quantifiers, what M
   concludes about β₁. One of:
   - (α) **nothing** (M's steps are insensitive to β₁: FE-rigidity inputs only, KT54; density inputs only; inputs
     invariant under the DMV discretisation). Record: **dead for RH via P\*** (KT53(b)). Route to KT53(a) only if M
     names its d = 1 step.
   - (β) **"β₁ does not exist"**, or L(1, χ_D) ≫ (log|D|)^{−B} / h(D) ≫ √|D|(log|D|)^{−B} effectively (equivalent by BGTZ
     Lemma 2.8 and the class number formula). Go to step 2.
   - (γ) **a repulsion statement** ("if β₁ exists then every other zero ρ of ζ_K satisfies …"). Go to step 4.
   - (δ) **an ordinate statement** ("if β₁ exists then ζ's (or ζ_K's) zeros up to height T satisfy …"). Go to step 5.
2. **Check (β) against the KT53(b) list (R §4.3; all CITED-READ there unless marked):** Siegel 1935 (ineffective:
   M must be effective and must not use Siegel, GRH, or density below the Landau region); Landau–Page (at most one
   zero of ∏_{χ mod q} L(s, χ) in σ > 1 − 1/(10 log max(q, q|t|, 10)), real, simple, quadratic: BGTZ l.20–31; Page's
   all-moduli form FROM MEMORY); Deuring–Heilbronn explicit (BGTZ Cor. 1.1: c₁ = 10, c₂ = 1, c₃ = 107, c₄ = 1/16);
   BGTZ Lemma 2.8 (0.72 ≤ L(1, χ₁)/(1−β₁) ≤ 0.18 (log q)² for q > 400,000: any claimed β₁–L(1, χ₁) relation outside this
   band is wrong);
   Goldfeld–Gross–Zagier (effective only to (log|D|)^{1−ε}); Granville–Stark (no Siegel zeros for odd χ under uniform
   abc); Iwaniec–Sarnak (CITED-ABS: beyond 50 % ⇔ Siegel zeros); and the verified ranges: Platt 2016 (GRH, q ≤ 4·10⁵,
   height 10⁸/q), Watkins 2004 (no real zeros, odd χ, q ≤ 3·10⁸), Lu–Zaman–Zhao 2026 (none in [1 − 1/(5 log q), 1],
   quadratic χ, q ≤ 10¹⁰), Platt–Trudgian (RH to 3·10¹²): M must predict no off-line zero there and remove no on-line
   one, and must say whether its c is below 1/5 (then its claim is a theorem for q ≤ 10¹⁰ already).
3. **The synthetic-object test (what the pre-run order buys).** Run M's Siegel-excluding step on BZ-real(β₁),
   BDR-deletion(α = β₁) and INFL (§2.1), all of which HAVE the real zero. M must FAIL on each at a named clause.
   Admissible clauses: FE / approximate FE (S4); root number (S5); second conductor (S6); no other singularity in the
   strip (BDR at α > 5/6; the pole at β − 1 of the DMV objects if M uses Re s < 0); ℕ-support with its Poisson phase
   (BZ-real); a growth bound at s = 1 of conductor type (INFL); characters mod q / a group acting on the primes (BGTZ
   §4; track B). **Inadmissible as the only content: "L(1, χ) small ⇒ few small primes / lacunary coefficients"**:
   Lemma S1 and §2.2 show this holds verbatim on BZ-real and BDR-deletion, so a mechanism that stops there has excluded
   β₁ nowhere; INFL shows that "small residue" itself needs a growth clause.
4. **Check (γ)** against BGTZ Cor. 1.1 / Thm 1.3 (constants; uniformity in q, T, β), and against §5: a repulsion claim
   that uses neither the Hadamard zero-sum identity (FE + finite order) nor a character sum mod q is refuted by DBL /
   2REAL / MIX2, which have two real zeros near 1 (or a double one) with every P\* clause except the FE and "no other
   singularity left of 0".
5. **Check (δ)** against CI Prop. 10.1 (window (10.4), count (10.9)) and Bondarenko–Heap (W §2): the claim must state
   its window in log T against log q, and must FAIL on BDR-deletion (on-line zeros = ζ's, regardless of α) at a named
   clause (FE).
6. **Record.** PASS only if (β), (γ) or (δ) survives its check and step 3 names the clause for each synthetic object;
   otherwise FAIL. KT53's recording then applies to the ζ-run: KT53(a) if M names a d = 1 step, KT53(b) otherwise.

*Escape clause.* Mechanisms explicitly about ζ alone with the d = 1 step named at the outset skip KT-S1 and go to
KT53(a), KT1, KT11. Mechanisms assuming GRH for twists are KT1 (answer inserted), not KT-S1.

*Calibration (the KT53(b) list is the calibration; these are worked examples).* (i) CI Prop. 10.1: outcome (δ); window
(10.4) stated; fails on BDR-deletion at S4 (FE) and S6 (no q); consistent with the verified ranges (vacuous for
q ≤ 10¹⁰ by LZZ unless the exponent 90 is beaten): PASS in category (δ), as a theorem should. (ii) D-arith over
ℕ-support (SYNTHESIS §3.1, KT58): outcome (β) with "no zero of L(s, χ_D) in Re s > 2/3": step 2 fails every
effectiveness check (a conjecture with no step): FAIL = Siegel-hard, as KT58 says. (iii) Weil-positivity / Li-ladder
mechanisms: outcome (α) unless a twist is introduced: FAIL. (iv) FE-rigidity mechanisms (KT54's list): outcome (α):
FAIL. (v) D-arith strict ℙ-support: no Dedekind instance (SYNTHESIS §3.1, bb-confirmed), step 1 cannot be run: "not a
P\*-mechanism; KT53 does not apply", as KT53 step 1 provides.

*Kills no theorem.* Siegel, Landau–Page, Deuring–Heilbronn (BGTZ), GGZ, Granville–Stark, Iwaniec–Sarnak, CI and
Bondarenko–Heap are theorems and sit in the list; KT-S1 kills only the claim "P\* ⇒ no off-line zeros" when made without
an outcome (β)/(γ)/(δ) that survives the list and the synthetic-object test.

## 5. Deuring–Heilbronn: which P\* clauses, and the Beurling analogue (bb S4)

### 5.1 The classical argument and its clauses

Two layers. The textbook locations are FROM MEMORY (Davenport ch. 14 for Landau's uniqueness; Montgomery's *Topics*
ch. 11 and Bombieri's *Le grand crible* for Linnik's power-sum form; Iwaniec–Kowalski ch. 5 for the modern statement);
the mathematics of Layer 1 is written out below (standard, PROVED-level); Layer 2's clauses are read off BGTZ
(CITED-READ), whose §1 (l.66–100) gives the history Linnik 1944 – Jutila 1977 – Graham 1977 – Heath-Brown 1992 –
Thorner–Zaman 2024.

**Layer 1: Landau's uniqueness / weak repulsion.** For real primitive χ₁ ≠ χ mod q (for complex χ use ζ·L(χ₁)·L(χ)·L(χ̄χ₁)
with the same conclusion) put F = ζ·L(χ₁)·L(χ)·L(χχ₁). Then
(i) Λ_F(n) = Λ(n)(1 + χ₁(n))(1 + χ(n)) ≥ 0, so −F′/F(σ) ≥ 0 for σ > 1 [**positivity of local data: P1**];
(ii) the Hadamard product of the completed F gives, for σ > 1, −F′/F(σ) = 1/(σ−1) − Σ_ρ Re 1/(σ−ρ) + O(log q)
[**FE + finite order + no other singularity (P2, P3), with the conductor as the scale of the O-term**].
Keeping only β₁, ρ, ρ̄ (every Re 1/(σ−ρ) ≥ 0: the Hadamard positivity):
0 ≤ (1−β₁)/((σ−1)(σ−β₁)) − 2Re 1/(σ−ρ) + c log q. With σ − 1 ≍ 1/log q this gives Re ρ ≤ 1 − c′/log(q(|γ|+2)) for every
other zero (at most one exceptional zero, and it is simple: a double zero puts 2/(σ−β₁) on the right and contradicts
the same inequality). The factor 1 − β₁ is "the pole mass cancelled by the real zero", visible only because the zero
is REAL and SIMPLE and the identity (ii) is linear in the zeros.

**Layer 2: the log(1/(1−β₁)) gain (Deuring–Heilbronn proper).** Classically Linnik's power sums over zeros (FROM
MEMORY); in BGTZ, Graham's sieve: a(n) = Σ_{d|n} χ₁(d) ≥ 0 (BGTZ (4.2), l.311–314: "a non-negative multiplicative
function", Σ a(n)n^{−s} = ζ(s)L(s, χ₁)); Selberg-type weights (θ_d); the mollified sum S = Σ_{n≤N} a(n)(Σ_{d|n}θ_d)²
χ(n)n^{−ρ}(1 − n/N). The term n = 1 gives |S| ≥ 1 − 1/N − S₀ "by reverse triangle inequality and the non-negativity of
Σ_{d|n} χ₁(d)" (BGTZ (5.4), l.836–842), and S₀ is small because L(β₁, χ₁) = 0 bounds Σ a(n)n^{−β₁}(…)² by
2 − β₁ + (1−β₁)N^{1−β₁}/(β₁ − 1/2) (Thm 5.1, l.853–865): the Mellin transform of that sum is ζ(s+β₁)L(s+β₁, χ₁)/s(s+1),
whose pole at s = 1 − β₁ carries L(1, χ₁)/(1−β₁) ≤ 0.18 (log q)² (q > 400,000) [**pole + real zero + conductor growth:
Lemma 2.8**].
On the other side |S| is bounded through the growth of L(s, χ) on the critical line (subconvexity exponent θ,
Thm 1.3) and large-sieve estimates for Dirichlet polynomials twisted by χ(n)n^{−ρ} [**FE/convexity at conductor q;
orthogonality of the characters mod q, a GROUP acting on the primes**]. The two bounds conflict unless β is repelled:
(1.5). Clauses: P1 (a(n) ≥ 0), P3 (pole, residue L(1, χ₁)), P2 + conductor (growth on Re s = 1/2), support exactly ℕ
(Mellin inversion and the sieve run over n ∈ ℕ), the character group mod q.

### 5.2 The Beurling analogue is not a theorem: zoo counterexamples (COMPUTED; structure PROVED)

Statement tested: "if ζ_P (dN ≥ 0, Euler product over Beurling primes, simple pole at 1 and no other singularity in
Re s > 0, continuation to Re s > 1/2) has a real zero β₁ near 1, then every other zero ρ of ζ_P in Re s > 1/2 satisfies
Re ρ ≤ 1 − c·log(1/(1−β₁))/log(|Im ρ| + 2)", or any repulsion/uniqueness statement with absolute constants.

| object (`out/run_bzreal.py` §3, `out/run_mix2.py`; seed 20261015, X = 10⁷) | planted divisor in Re s > 1/2 | switch-on x_k | primes | min w on grid | residue A | windings / box counts (COMPUTED) |
|---|---|---|---|---|---|---|
| DBL: double real zero at 0.9 (coefficient 2) | pole 1; zero 0.9 of order 2 | 2 937 | 367 905 | 0.0125 | 1.3303 | winding +2.0000 on \|s − 0.9\| = 0.02; box [0.55, 1.3]×[−2, 40]: +1.0000 (= 2 − 1); box ×[40, 120]: 0.0000; ζ_P(0.85) = −20.97, ζ_P(0.95) = −12.21: no sign change (double zero) |
| 2REAL: simple real zeros 0.95 and 0.90 | pole 1; zeros 0.95, 0.90 | 1, 70 194 | 204 830 | 4.0·10⁻⁷ | 0.0400 | windings +1.0000 at 0.95 and +1.0000 at 0.90; box [0.55, 1.3]×[−2, 40]: +1.0000 (= 2 − 1); ζ_P(0.85, 0.925, 0.975) = −1.220, +0.123, −0.718: sign pattern −, +, − (two simple zeros, then → −∞ at 1⁻) |
| MIX2: 0.95 real + pair 0.85 ± 2i | pole 1; 0.95, 0.85 ± 2i | 1, 125 080 | 301 498 | 4.0·10⁻⁷ | 0.0473 | windings +1.0000 at 0.95 and +1.0000 at 0.85 + 2i; box [0.55, 1.3]×[−4, 40]: +2.0000 (= 3 − 1); box ×[40, 120]: 0.0000; ζ_P(0.80, 0.90, 0.975) = +0.624, +0.459, −0.942: one simple real zero on the axis |

(A first MIX with the pair at 0.93 ± 2i had its switch-on at 2.4·10⁸, beyond the prime range 10⁷, and its box count
was numerically unreliable (+3.0000 for an expected +2: cancellation in the tail integral); it is kept in
`out/run_bzreal.log` as a record and replaced by MIX2.)

Each is a genuine Beurling system (positive prime measure on the grid, Euler product, μ_P ∈ {0, ±1}), with the zero set
in Re s > 1/2 EXACTLY as planted for every realisation (the H README argument), and (F) at θ = 1/2 CONJECTURED as for
BZ. Landau's "at most one exceptional zero, and it is simple" fails (DBL), and so does every scale-free repulsion
statement (2REAL: 1 − β₂ = 0.10 against 1 − β₁ = 0.05 at height 0; MIX2: a pair at height 2 with real part 0.85).
DBL's residue 1.33 is also a reminder that a double zero near 1 and an O(1) residue coexist: Lemma S1 is satisfied
through the switch-on's entire factor (large C_θ), as in INFL.

**Which clause fails (PROVED by the counterexamples).** Clause (ii) of §5.1: there is no Hadamard zero-sum identity
for ζ_P. Positivity (i) holds for every Beurling system (−ζ_P′/ζ_P(σ) = Σ Λ_P(n)n^{−σ} ≥ 0 for σ > 1) and is therefore
compatible with every zero configuration the DMV construction can plant, which is any finite set in Re s > 1/2 with
any multiplicities (switch-on points large enough). Without a functional equation the completed function is not of
finite order (for entire-except-s = 1 variants the compensating entire factor grows super-exponentially along the
negative axis: no Hadamard product), and for the DMV objects the continuation stops at Re s = 1/2 anyway, so the zeros
never enter an identity. The group clause (iii) has no Beurling counterpart either (track B's question), but (ii) alone
kills the statement. HEURISTIC remains HEURISTIC: the DMV analogy ("a Beurling system behaves like ζ_K with a Siegel
zero") is a resemblance of the prime side only (§2–3), not of the zero side.

**What survives in the Beurling class (PROVED, trivial):** Lemma S1 (a real zero at β forces A ≤ (1−β)C_θ/(β−θ)) and the
explicit-formula depletion ψ_P(x) = x − Σ_{planted} x^ρ/ρ + ·. Both are repulsion of MASS, neither is repulsion of
zeros.

**Scope remark.** The counterexamples live at θ = 1/2 (random discretisation). In the ζ-strength class (F)_θ with
θ < 1/2 no Beurling system with ANY zero beyond its line is known (WALL-2 H, WALL-5), in particular none with a real
zero; "Deuring–Heilbronn with (F) at θ < 1/2" cannot be tested on an object and is, like everything at θ < 1/2, the wall.

## 6. Calibration: the two mechanisms on the zoo

| object | real zero in (1/2, 1)? | CI chain stops at | clause | DH-repulsion test |
|---|---|---|---|---|
| DH | no (≫ T complex off-line zeros) | S1 | no pole (P3); no Euler product (P1) | n/a |
| EP5 / EPQ2 | no (complex; EPQ2's real zero at σ ≈ 2.08 is outside the strip) | S1 | zero not real; no Euler product (P1) for S2 | n/a |
| TW_raw / TW_fix | no (ρ₀ complex) | S1 | zero not real; no FE for S4 | n/a |
| G | no (ζ's zeros + periodic rows at Re 0.8748) | S1 | double pole (P3): no simple residue; rows complex | n/a; its rows are the root-number progression of the degree-0 factor (KT30), not a Siegel effect |
| N8 / ζ_A | no (complex pair) | S1 | zero not real; real weights (P1); no FE | n/a |
| PT2 | no (complex pair) | S1 | zero not real; support ∉ ℕ (P1); no FE | n/a |
| BZ | no (complex pair) | S1 | zero not real (COMPUTED: residue 1.229, no depletion) | n/a |
| BZ-real(β) (new) | yes | S4 | FE (S5, S6 undefined) | single zero: vacuous |
| INFL (new) | yes | S1 on the integer side (growth clause) / S4 on the prime side | conductor-type growth bound / FE | vacuous |
| BDR-deletion(α) | yes | S4; S5–S6 refuted | FE; no conductor; (α > 5/6: second singularity at 3α − 2) | one real zero + ζ's on-line zeros: vacuous |
| DBL / 2REAL / MIX2 (new) | yes, two (or a double one) | S4 | FE | **REFUTED** (§5.2) |

Every verdict is "fails at the axiom the fake breaks, step named" in the WALL-7 operational sense; the quadratic ζ_K in
the verified ranges are untouched (no zero predicted or removed).

## 7. What is not established

- BZ-real, INFL, DBL, 2REAL, MIX2: one seed each; (F) at θ = 1/2 CONJECTURED (not re-measured beyond the decade sups of
  §3); zero sets PROVED by the WALL-2 reviewer's argument and confirmed by float windings only; no ARB certification.
- BDR-deletion beyond α < 4/5 is EXTRAPOLATED: the ℓ³/6 double-hit law is HEURISTIC with a COMPUTED check; the branch
  point of ζ_D at 3α − 2 follows from it; the real-axis statements are PROVED, the strip statements (zero set =
  {α} ∪ Z(ζ)) PROVED only in the window and under QRH(1 − α/2).
- The discrete explicit formula ψ_P(x) = x − x^β/β + O(x^{1/2+ε}) for BZ-real is CONJECTURED (exact for ζ_C, COMPUTED to
  three digits for ζ_P).
- CI's S4–S6 are CITED-READ through W's reading of §6–10 and my reading of pp. 1–8; I did not re-read §6–9.
- Textbook attributions in §5.1 FROM MEMORY; Layer 1's mathematics is standard and written out; Layer 2's clauses are
  read off BGTZ (CITED-READ). Page's all-moduli statement FROM MEMORY.
- KT-S1 is provisional and is a restatement of KT53(b) (bb S3); its number and whether KT58 is merged into it are the
  lead's and the researcher's calls.
- No new mechanism; no progress on RH; the Siegel-zero problem is untouched.

## 8. Files and reproduce

`out/bzreal.py` (class BZReal, winding, box_count); `out/run_bzreal.py` → `out/bzreal_results.txt`,
`out/bzreal_results.json`, `out/run_bzreal.log` (1022 s, mostly contour evaluations over 10⁵–6·10⁵ primes);
`out/winding_fix.py` → `out/winding_fix.txt` (windings at β = 0.98, 0.99 with radius (1−β)/2);
`out/sup_check.py` → `out/sup_check.txt` (Lemma S1 test); `out/run_mix2.py` → `out/mix2.txt`, `out/mix2.json`;
`out/bdr_near1.py` → `out/bdr_near1.txt`, `out/bdr_near1.json` (`python3 bdr_near1.py 1e7`, 2 s);
`out/refs/conrey_iwaniec_math0111012.pdf`, `out/refs/ci_p1_8.txt` (pdftotext pp. 1–8); `out/draft_siegel_first.md`
(the pre-run draft with placeholders, kept for the record); `out/siegel_first_pre_rev2.md` (pre-edit copy of
revision 2). All scripts pin BLAS to one thread. Python 3.9 with numpy
1.23.5, scipy 1.13.1, mpmath.

conjecture1_proved = False.
