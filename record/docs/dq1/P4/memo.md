# DQ-1 repair wave, P4: MQ-1 (quasicrystal / structured large values below σ = 9/13). A way around every obstruction, attempted

2026-10-31. Agent P4, DQ-1 repair wave. Requirements: dq1/REPAIR_WAVE.md (md5 80372801). All AI work, by one agent,
same-session, **unreviewed by bb**. **conjecture1_proved = False. Nothing in this memo is progress on RH**, and nothing in it is
a new zero-density bound: no A(σ) moves anywhere. A workaround that partially works is recorded as OPEN, not as dead and not
as progress. A zero-density bound, however sharp, never gives N(σ, T) = 0 (CORE's (W)).

**Labels.**
- **CITED-READ**: read at source in this session with the alphaXiv tools, at the page given (GM = Guth–Maynard arXiv 2405.20552
  v2; TTY = Tao–Trudgian–Yang 2501.16779 v1; DFP = de Faveri–Pandey 2610.01035 v1; ANTEDB = the teorth/expdb blueprint via the
  alphaXiv GitHub reader). Where I also used the team's local text copies for line numbers, I say so.
- **PROVED**: argued here, argument written out; same-session, unaudited.
- **COMPUTED**: output of a script in `dq1/P4/out/` (exact Fractions unless stated float).
- **HEURISTIC**: a stationary-phase or level-set count, not a proof.
- **CONJECTURED**: a stated shape that is not proved.
- **FROM MEMORY**: not read at source. Never load-bearing.
- Earlier memos are cited as records (file:line). Every load-bearing fact from them was re-read at source or re-derived.

**Inputs (md5 prefix).** mq1/gates/gate0.md a50e3344; M1/target.md d587523b; M2/attempt.md 5dfa3034; M0/calibration.md
82600a4a; M0b/evolve.md 558756fe; reviews [auditor's tree]/review_mq1 (REVIEW_GATE0_MQ1, REVIEW_M2, REVIEW_M1, REVIEW_M0b); CORE.md
9b58f3f3; KT_INDEX.md 1e2aa4d2; dq1/RESEARCH_DIVE_2.md 5e06c5ba; par1/gates/gate0.md d483fa4a; par1/B/B2_frontier.md 731a4a4d;
par1/B/B3_reduction.md d01250b3; lv1/PLAN.md 6fa6d28b (KT-LV1 v2, §C density fakes).

**Sources read at source this session.**
- GM 2405.20552 v2 (alphaXiv): pp. 1, 6–9 (sketch, (2.1)–(2.2)), 20–26 (§7: Prop. 7.1 and proof, (7.6), Prop. 7.2; Lemmas 8.2–8.3),
  28–31 (Prop. 8.1 proof; §9: J(f), Prop. 9.1, its Remark, Lemma 9.2), 36–39 (Prop. 10.1 proof; Props. 11.1, 11.2; Lemma 11.4),
  42, 50 (critical-case Remark). Line numbers below are from the team's text copy lv1/L0/papers/2405.20552.txt (c81658f6).
- TTY 2501.16779 v1 (alphaXiv): pp. 17 (Thm 31, (13)–(16)), 19 (Lemma 33, Lemma 34), 22 ((25), Remark 35–36), 23–25 (Lemma 39 and
  proof, Lemma 40), 26–28 (Cors. 41–44, Thms 46–49), 32–34 (Heuristic 54 and its justification).
- DFP 2610.01035 v1, de Faveri–Pandey, "The sixth moment of the Riemann zeta function" (1 Oct 2026; **unrefereed preprint**; the
  authors state that part of the argument was produced with ChatGPT, p. 3–4) (alphaXiv): pp. 1–5 (Thms 1.1–1.3, Cor. 1.4, sketch),
  7, 9, 11, 15–19 (Thm 9.1, (30), proof of Thm 1.1). Found by an alphaXiv search this session; not on the team record before.
- ANTEDB blueprint (alphaXiv GitHub reader, teorth/expdb HEAD): chapter zeta_large_values.tex (Lemma zeta-from-exp = Ivić Thm 8.2;
  reflection; Halász–Montgomery Lemma hl-improv). Also read from the team's pinned local clone lv1/L0/ext/expdb (c8eda5e):
  zeta_moments.tex (Lemma mad; Theorem hb-12-aux and its truncation proof; Cor. ivic-split). The local reading is not alphaXiv;
  it is the same text, and I mark those items CITED-READ (ANTEDB local clone).
- Dong–Wang–Wang–Zhang 2608.31060 (alphaXiv, pp. 1–5): read and **not used** (it concerns |S(x, t)| ≥ x/(log x)^{1/100}, i.e.
  σ ≈ 1, far from the window).

**Scripts and outputs** (`dq1/P4/out/`; /usr/bin/python3 3.9.6; one process; BLAS pinned to 1 thread; each job < 2 min):
- `p4_exact.py` → `p4_exact.out` (636b1a80): every exact exponent claim below, asserted. "ALL ASSERTIONS PASSED".
- `p4_telperion_goals.py` → `p4_telperion_goals.out`: the certificate goals (sympy, exact).
- `telperion_runs.txt` (f4d4525e): six Telperion `prove` runs; `telperion_hunt_T6neg.txt`: one `hunt` run.
- `dfp_extend.py` → `dfp_extend.out` (e18cea29): DFP's bound (30) pushed formally to small V.
- `chirp_superpose.py` → `chirp_superpose.out` (d262635d): float64, N = 1024, 2048.

**Telperion.** Seven runs of `prove`/`hunt` from `[Telperion checkout]` only (`PYTHONPATH=src python3 -m
telperion.cli ...`), pure Python. They emitted Lean text to stdout; none started lean or lake; a `find -newer` after each batch
showed no file written in the worktree. Nothing was run in [Telperion checkout]. No island or mission writes.

**Process disclosure.** I ran two read-only `git log -1` commands before I noticed the "no git operations" rule: one in
[Telperion checkout] (it printed 49f930b), one in the expdb clone lv1/L0/ext/expdb (it printed c8eda5e…). Nothing was
written. No other git command was run. No external code was run (the expdb clone was only read).

---

## 0. Summary (labelled)

1. **Ledger.** 29 obstructions, O1–O29 (§1). The gate's own pointers are O19a–d ("not addressed": phases, D-dependent methods,
   non-r = 3 traces, the unaligned Farey configuration) and they are attacked first (§2).
2. **PROVED, sharpening M2's scoping (Lemma A1).** For every W, the GM chain through Prop. 10.1's Cauchy–Schwarz cannot certify
   S3 below c·T²|W|^{3/2}, because J(f) ≥ c M⁶‖f‖₁² for every f and ‖R̃‖₂² ≥ c|W| for every W. So the D-dependent loophole of
   M2-B2 ("show large-value sets cannot have flat |R|") **cannot act inside J at all**. It must act on the trilinear functional
   before Prop. 10.1's first Cauchy–Schwarz, or on phases.
3. **PROVED (Lemma A2).** Flat |R| is compatible with being a large-value set at MVT size in the window: the operator-norm
   consequence of large values only needs a phase coherence fraction N^{−(3−2s−t)/2} (N^{−2/13} at (9/13, 17/13)). So "anti-
   flatness" is itself a phase statement. Items (1) and (2) of the gate merge.
4. **PROVED, new (Lemma C1, cut-norm bound at Farey height B, B³ ≤ T).** For every 1-separated W ⊂ [0, T] and all 1-bounded
   α, β on (B, 2B]: |Σ_{r,s} ᾱ_r β_s R(r/s)| ≤ B^{o(1)} |W|^{2/3} T^{1/3} B. This extends M2 §3.3 (the case α = β = 1) to every
   bounded twist. Consequences: (C2) every Farey configuration whose phases are a "coboundary" ω_r ω̄′_s is impossible in the
   window; (C3) any remaining unaligned Farey configuration has a phase matrix whose cut norm is ≤ B^{−1/6} of the maximum.
5. **CONJECTURED transfer (C4), with exact consequence [WITHDRAWN in §16.6: T-C4 is false as stated; P3 now FAILS].** If GM's energy term could be run with phases kept on the Farey part,
   C1 would remove the energy (Farey) excess entirely for s > 11/16 (net (11 − 16s)/3; −1/39 at 9/13), at MVT size and at the
   target size (s ≥ 72096/104841 ≈ 0.68767). Telperion certified the inequality; `hunt` returned an exact counterexample at
   s = σ₂ (−57/3883), which confirms that the threshold is real.
6. **The affine excess (O6), attacked five ways (§3).** Lemma A1 floor; subdivision and powers; general r (the flat-|R| excess
   (r/2)(t + 1 − 2s) − t increases with r, so r = 3 is optimal and r = 4 is worse: 7/13 at (9/13, 17/13)); phase-keeping in m is
   exactly un-Poissoning (circular); phases at height N are MVT itself, and short heights cannot see flat profiles. **Outcome:
   the affine excess is the MVT-sharpness question for flat, phase-coherent W, i.e. the problem itself.** The way around is to
   change the object (route (B)).
7. **Route (B), the ζ-specific way around (§2.2.4).** This is PAR-1 B2/B3's reduction, made exact and joined to a new
   literature input:
   - (PROVED from the cited lemmas, COMPUTED) on TTY's Lemma 39 route, Ingham's A(σ) for σ ∈ (1/2, 7/10] is pinned at τ = 4 − 2σ.
     The bound beats Ingham as soon as ζ's large values on the critical line beat the fourth moment, N(T, V) ≪ T^{1−η}V^{−4},
     for V near T^{α(σ)}, α(σ) = (2σ − 1)/(8 − 4σ): 5/68 at σ = 9/13 and 1/13 at σ = 7/10.
   - The equivalent sixth-moment threshold is θ < 2α(σ): 5/34 at 9/13. It reproduces Iwaniec's 6/5 at σ = 3/4, as quoted by DFP.
   - DFP (CITED-READ, unrefereed) is, by its authors' (unrefereed) claim, the first improvement on the fourth moment since Hardy–Littlewood. It covers only
     V ∈ [T^{7/60}, T^{5/38}] and M₆ ≪ T^{37/30} (θ = 7/30), so it acts only for σ ≥ 29/37. There Table 2 is already at or below
     density hypothesis, and this route cannot improve Table 2 there.
   - (COMPUTED) DFP's bound (30), pushed formally below 7/60 with its range constraints ignored, beats the fourth moment only for
     α > 27/232 = 0.116379 (exact; bb). At α = 5/68 it gives 0.854 against 12/17 = 0.706; the binding terms are DFP's Υ-perturbation and energy terms.
   - (PROVED) Ivić Thm 8.2 (via ANTEDB) cannot reach either: its sixth-moment branch needs α ≥ h(k, ℓ) ≥ 1/8 for every exponent
     pair, even a conjectural one.
8. **Meyer/energy branch (§5).** PROVED E_k(W) ≤ |W|^{2k−4} E(W). So (E*) puts every additive energy E_k at the random floor
   |W|^{2k}/T: there is no Meyer structure at any order. The quasicrystal structure, where it exists, is on the frequency side
   (the Farey grid Λ_B − Λ_B). C1 is the tool that sees it.
9. **M0b (§6).** COMPUTED: superpositions of K log-chirps do not beat the single chirp (4.72× and 4.74× at N = 1024 and 2048,
   matching M0b). Unimodular K-superpositions sit at 2.6–4.0×, against the HEURISTIC π²/e = 3.63. HEURISTIC + Bessel: the chirp
   dictionary's count is capped at (4π/e)N^{2−2σ} because Σ_k a_k² ≤ 1. M0b's flat constant is an ℓ² invariant, not a sign of a
   gap example.
10. **Calibration (§8).** No workaround claims to separate ζ. All the large-values lemmas are coefficient-agnostic, and route
    (B)'s input holds verbatim for DH, H, F_z and L(s, χ₅). Each density fake fails at zero detection, at its own defect (KT-LV1
    v2 §C), which no workaround touches. (a) is escaped only by route (B), through Poisson in n. (b) is escaped only at zero
    detection. (c) is never escaped.
11. **Most promising (§10).** Route (B): push a DFP/GM-type large-values estimate for ζ(½ + it) from V = T^{7/60} down to
    V ≈ T^{5/68}. This would be the first improvement on Ingham at σ = 9/13 since 1940; reaching T^{1/13} would move the uniform
    30/13. The next step is in §10.

---

## 1. Obstruction ledger (every obstruction MQ-1 recorded)

Quotes are verbatim (whitespace normalised). "gate" = mq1/gates/gate0.md.

| # | obstruction | verbatim quote | file:line |
|---|---|---|---|
| O1 | the stop-rule clause that fired | "**Clause that fired:** the last, "no candidate passes KT-MQ1 v2 on paper"." | gate:28 |
| O2 | the quasicrystal branch is empty, (E*) | "Every MVT-size large-value set in the window has additive energy at the random floor, E(W) = N^{o(1)}\|W\|^4/T … High energy is excluded, not merely unforced." | gate:54–56; M1 target.md:147 |
| O3 | BSG is vacuous | "the trivial bound is better by N^{25/26} … Vacuous, not lossy." | M1:288–290 |
| O4 | Freiman/PFR losses | "Only PFR-strength losses are even of the same order N^{O(eta)} as a gain N^{kappa}, and this matters only in a regime … that (E*) shows is empty." | M1:291–296 |
| O5 | the Meyer theorems need relative density; Konieczny's loss | "Every condition presupposes relative density; a finite sparse W (density N^{1-2s} -> 0) satisfies none of them non-vacuously." / "its loss is in the internal dimension" | M1:200–201, :228–229 |
| O6 | the affine excess (the larger one) | "the affine (Prop. 9.1's random-U term) (t + 3 − 6s)/2 … The affine excess is the larger on the whole window … infimum 2995/42692, not attained" | gate:59–62; M2:55–58, :63–69 |
| O7 | the Farey/energy excess | "the Farey / energy term (7 − 10s)/2" | gate:60–61; M2:57 |
| O8 | the Farey dichotomy addresses only the smaller excess | "(R2a)/(R2b), in their strongest form, remove only the smaller excess, so every D-AGNOSTIC bound of the \|R\|-functional … stays at or above MVT: min(MVT, route) = MVT." | gate:62–63; M2:80–86 |
| O9 | Prop. 9.1 is sharp as a statement about f | "Prop. 9.1 itself cannot be improved as a statement about f (both terms are attained, GM l.1858-1875)" | M1:334–336 |
| O10 | subdivision cannot absorb the affine excess | "subdivision cannot absorb it (M1 1.3 and 1.4 above: GM's subdivided bound is N^{1/65} above MVT" | M2:87–89 |
| O11 | large sieve saturated | "FAILS: saturated to a constant" | M2:130–135 |
| O12 | Heath-Brown moments saturated; gcd split used | "FAILS: no tension." | M2:137–141 |
| O13 | P_B moments need the discarded phases | "Located failure: the information discarded at GM l.1351-1356 (the phases of R) is exactly the information this tool needs." | M2:152–156 |
| O14 | double large sieve = large sieve | "FAILS as 3.1." | M2:158–160 |
| O15 | amplification in m has no slack | "FAILS: nothing left to amplify." | M2:162–166 |
| O16 | divisor density gives a log saving only | "FAILS: the ⪅ notation absorbs it" | M2:168–172 |
| O17 | the D-dependent gain is circular | "FAILS: circular; … the same S3-type problem one scale down" | M2:174–181 |
| O18 | the unaligned Farey configuration is invisible to low moments | "its unaligned version is indistinguishable from a random set by every moment of \|R\| of order <= 4 and by the large sieve" | M2:204–209 |
| O19a | not addressed: phase-keeping | "methods that keep the phases of R that GM discard at Prop. 7.1 (l.1351–1356) and (7.6)" | gate:64–65 |
| O19b | not addressed: D-dependent | "methods that use D itself to bound the \|R\|-functional (as Prop. 11.1 uses D to bound E)" | gate:65–66 |
| O19c | not addressed: non-r = 3 | "methods not based on the r = 3 trace." | gate:66 |
| O19d | the unaligned Farey configuration | "The unaligned Farey configuration is neither exhibited nor excluded." | gate:66; :105 |
| O20 | no method known for (R1)/(R2) | "this is GM's own stated open end" / "I know no method for (R1), (R2a) or (R2b)." | M1:311–312, :354 |
| O21 | moments do not exclude MVT-sharp W | "The binding case is k = 2: t <= 3 - 2s …, satisfied throughout the window" | M1:132–134 |
| O22 | soft spectral tools permit the Farey configuration | "Soft tools do not exclude it." | M1:176–180 |
| O23 | the Kronecker scale | "At polynomial heights only the dependence of {log n : n ~ N} … is visible" | M1:271–277 |
| O24 | Cor. 43 is sufficiency only | "that (C_delta) is NECESSARY for A* rests on Heuristic 54 (TTY: "not fully rigorous")" | M1:400–401 |
| O25 | M0's nulls and tests | "The random 1-separated point set is the wrong null for large-value sets … the Bragg mass fraction does not … Separation thresholds \|z\|, \|d\| ≥ 3 are heuristic" | gate:81–86 |
| O26 | M0b's Montgomery-scale constant | "the best sets found count 5.4–6.9 × N^{2−2σ} in every run … Nothing enters the gap at any N tested … a stronger adversary could find a larger constant" | gate:89–97 |
| O27 | CORE (W) | "a zero-density bound, however sharp, never gives N(sigma, T) = 0 (CORE's (W))" | gate:7–8 |
| O28 | the critical configuration is unwitnessed | "the MVT-critical configuration in the window is unwitnessed on either side" | M1:186–188 |
| O29 | the targets are shapes only | "(R1), (R2a) and (R2b) remain CONJECTURED shapes; no method is known." / "M2's constants are not pinned" | gate:106–107 |

Priority used (REPAIR_WAVE §2): first the round's own pointers (O19a–d, O20, O29); then the narrowly scoped or unproved ones (O6,
O8, O13, O17, O18, O26); then the PROVED ones (O2–O5, O9, O21), which are attacked by changing their hypotheses.

---

## 2. Priority 1: the gate's "not addressed" list

Notation (GM §7–10, CITED-READ pp. 20–37):
- D(t) = Σ_{n∼N} b_n n^{it} with |b_n| ≤ 1; W ⊂ [0, T] is 1-separated; |D| ≥ N^s on W; T = N^t; |W| = N^ρ; M = T/N.
- R(v) = Σ_{t∈W} v^{it}. R̃ is GM's local L²-average (7.5). f = ψ₁|R̃|².
- J(f) is GM's affine functional (§9, p. 29).
- "Threshold": by GM Lemma 4.2, |W| = N^ρ is refuted iff S1 + S2 + S3 < N^{3ρ+6s−3}. At MVT size this is T³.

### 2.1 O19a, phase-keeping methods

**Attempt P1: keep the phases of the m-sum in Prop. 7.1.**
- (i) Workaround: do not apply the triangle inequality to Σ_m in (7.6). Keep Σ_m ŵ₂(N(m·v)) with its phases.
- (iii) PROVED, an identity. GM's inner integral is ∫ e(−N(m₁v₁ + m₂v₂ + m₃)u₃) w₂ du₃ = ŵ₂(N(m·(v, 1))) (p. 22). Summed over
  all m₃ ∈ ℤ with phases, Poisson summation gives Σ_{m₃} ŵ₂(N(y + m₃)) = N^{−1} Σ_k w₂(k/N) e(ky), with k ∼ N (supp w ⊂ [1, 2]).
  This is the original n₃-sum. Keeping the m-phases is therefore exactly un-Poissoning: the m-sum with phases is the trace
  Σ_{t₁,t₂,t₃} K(t₁−t₂)K(t₂−t₃)K(t₃−t₁), with K(t) = Σ_{n∼N} n^{it}.
- **Outcome: FAILS (circular).** GM's own sketch (p. 7) names the obstruction one level down. After stationary phase, the
  c_{t_i−t_j} weights "link the variables t₁, t₂ and t₃".
- (iv) Level 2: keep instead the phases of R inside the strip integral. Stationary phase along the curve
  v₂ = −(m₁v₁ + m₃)/m₂ again produces phases Σ (t_i − t_j) log(·) coupling the t's: the same obstruction. **FAILS.**

**Attempt P2: keep the phases where they are cheap, at a short Farey height (Lemma C1).**
- (i) Workaround: second scale. Do not look at R on the full ratio grid {n/n′ : n, n′ ∼ N}, where only MVT is available
  (N² > T). Look at R on the Farey grid of height B, {r/s : r, s ∼ B}, with B³ ≤ T. There the cube of a length-B polynomial still
  has length ≤ T, so the MVT for the cube is better than MVT³.
- (iii) **Lemma C1 (PROVED).** Let W ⊂ [0, T] be 1-separated (no large-value hypothesis), and let B ≥ 2 with 8B³ ≤ T. For all
  α, β : (B, 2B] → ℂ with |α_r|, |β_s| ≤ 1,
  > |Σ_{r,s∼B} ᾱ_r β_s R(r/s)| ≤ B^{o(1)} · |W|^{2/3} T^{1/3} B.

  *Proof.*
  1. (r/s)^{it} = r^{it}s^{−it}, so the sum equals Σ_{t∈W} conj(P_α(t)) P_β(t), with P_α(t) = Σ_r α_r r^{−it}.
  2. By Cauchy–Schwarz it is ≤ (Σ_W |P_α|²)^{1/2} (Σ_W |P_β|²)^{1/2}.
  3. By Hölder, Σ_W |P|² ≤ |W|^{2/3} (Σ_W |P|⁶)^{1/3}.
  4. P³ = Σ_{m∈(B³, 8B³]} c_m m^{−it} with |c_m| ≤ d₃(m) ≤ B^{o(1)}.
  5. The discrete mean value theorem for 1-separated points, in the 1-bounded form TTY use in the proof of Thm 31 (p. 17,
     CITED-READ, citing [IK04, Thm 9.4]), applied to c_m/B^{o(1)}, gives Σ_W |P³|² ≤ B^{o(1)} (T + 8B³) · 8B³ ≤ B^{o(1)} T B³.
  6. Combining: Σ_W |P|² ≤ B^{o(1)} |W|^{2/3} T^{1/3} B, and the lemma follows. ∎

  The case α = β = 1 is M2 §3.3 (bb verified, REVIEW_M2 §3.3). The lemma holds for every bounded twist, including Dirichlet
  characters and the phases of any fixed vector.
- **Corollary C2 (PROVED).** Take the energy-critical height B = T/|W| = N^{2s−1} of M2 §2.1, where B³ ≤ T ⟺ |W| ≥ T^{2/3}
  (window, p4_exact §E: 1 − 2s + t/3 ∈ [0.047, 0.065] > 0).
  - Suppose some bounded α, β give |Σ_{r≠s} ᾱ_r β_s R(r/s)| ≥ c·B²A_E, where A_E = |W|B^{−1/2} is M2's Farey level. This holds
    in particular if R(r/s) ≈ A_E ω_r ω̄′_s ("coboundary phases") on a positive proportion of pairs.
  - The diagonal costs only B|W| = B^{−1/2}·B²A_E. So c·B^{3/2}|W| ≤ B^{o(1)}|W|^{2/3}T^{1/3}B = B^{o(1)}·B^{4/3}|W|, using
    T = B|W|.
  - That is c ≤ B^{−1/6+o(1)}, a contradiction for large N. **Every coboundary-phase Farey configuration is impossible in the
    window.** This is the "aligned" exclusion of M2 §3.3, extended from ω = 1 to all bounded ω, ω′.
- **Corollary C3 (PROVED).** In any Farey-concentrated configuration that survives, with |R(r/s)| ≤ A_E for r ≠ s, the
  normalised cut norm sup_{α,β} |Σ_{r≠s} ᾱβR|/(B²A_E) is ≤ B^{−1/6+o(1)}. At random, a ±1 matrix would sit at B^{−1/2}. The
  survivors have pseudorandom phases.
- **Outcome: WORKS as a lemma (PROVED). PARTIAL as a workaround.** It constrains phases. GM's chain does not use phases, so
  nothing is yet gained in S3. See P3.

**Attempt P3: the phased energy term (C4).**
- (i) Workaround: run the energy term of Prop. 10.1 with the phases of R kept on its Farey part, and bound that part by the cut
  norm (C1) instead of by |R|.
- (iii) The computation, HEURISTIC in its set-up, with the transfer step CONJECTURED.
  - On the Farey configuration the m-weights are ≈ ŵ₂(0) > 0: the constraint m·v = O(1/T) ≪ 1/N puts ŵ₂ at the origin (GM
    p. 22). So the m-sum contributes no phase.
  - The three arguments (a, b, c) of R satisfy abc = 1 + O(1/T). With a, b, c Farey of height ≤ 2B and 8B³ ≤ T, this forces
    abc = 1 exactly (a denominator ≤ 8B³ separates abc from 1 by ≥ 1/(8B³) > O(1/T)). This is PROVED.
  - So the phased Farey part is a weighted triangle form Σ w(a, b, c) R(a)R(b)R(c) over multiplicative Farey triangles.
  - For the liftable family a = r₁/r₃, b = r₂/r₁, c = r₃/r₂ with r_i ∼ B and unit weights: fix r₁, normalise α_{r₂} = R(r₂/r₁)/A_E
    and β_{r₃} = R(r₁/r₃)/A_E, and apply C1. This gives |form| ≤ B · A_E² · B^{o(1)}|W|^{2/3}T^{1/3}B = B^{4/3+o(1)}|W|³.
  - GM's |R|-functional value of the same configuration is B³A_E³ = B^{3/2}|W|³. **Gain B^{1/6} = N^{(2s−1)/6}.**
- Exponents (COMPUTED, p4_exact §E; Telperion-certified §11):

  | size | energy excess | gain | net | sign |
  |---|---|---|---|---|
  | MVT size | (7 − 10s)/2 | (2s − 1)/6 | (11 − 16s)/3 | < 0 iff s > 11/16 |
  | at s = 9/13, MVT size | 1/26 | 5/78 | −1/39 | gain wins |
  | target size \|W\| = N^{3−3s}, t = τ₀* | t + 3/2 − 4s | (t − 3 + 3s)/6 | (5t + 12 − 27s)/6 | < 0 iff s > (5τ₀* + 12)/27 = 72096/104841 = 0.68767 |
  | at s = 9/13, target size | 0.04419 | 0.06506 | −0.02087 | gain wins |
  | at s = σ₂ = 2666/3883 | | | +19/3883 | gain loses (Telperion `hunt`: exact witness −57/3883 for 16s − 11) |

- **What is CONJECTURED (the transfer T-C4).** Two things are needed.
  - GM's actual Farey multiplicity weight w(a, b, c) (from the m-count of the Remark after Prop. 9.1, p. 30: s = de with d ∼ M,
    or s | m₃ with a gcd condition) must decompose into ≤ N^{o(1)} product weights in (r₂, r₃) for fixed r₁. Divisor indicators
    1_{d|s} are functions of one variable, which is why this is plausible.
  - The non-liftable multiplicative Farey triangles must be handled the same way.
  - The level decomposition must allow the normalisation |R| ≤ A_E off the diagonal; larger values are rarer by L⁴, which is
    not checked here.
- **Outcome: PARTIAL (OPEN)** **[WITHDRAWN §16.6: T-C4 is false as stated; the weak form misses by B^{5/6}/M (TC4a/b); P3 now FAILS]**. If T-C4 holds, the Farey/energy obstruction (O7) is removed on (11/16, 9/13], at MVT size and at
  the target size, and O8 becomes moot there. The affine excess O6 remains (§3), so A(σ) does not move from this alone.

**Attempt P4: phases at height N.**
- The same bilinear trick at height N needs P^k with N^k ≤ T, and only k = 1 qualifies (N > T^{1/2} in the window). So
  ‖(R(n/n′))‖_{cut} ≤ (T + N)N^{1+o(1)}: that is MVT, PROVED and with no gain.
- Height-B grids cannot constrain flat profiles. For |R| ≈ |W|^{1/2}, the k-version of C1 is nontrivial only if
  B > |W|^{1/2−1/k}T^{1/k}, which is incompatible with B^k ≤ T. PROVED.
- **FAILS (located):** flat profiles carry their phase information only on the height-N grid, where only MVT is available.

### 2.2 O19b, methods that use D itself

**D1. Lemma A1, the J-floor (PROVED).** This is a negative result that scopes the loophole.
- (a) For every W in an interval of length T, ‖R̃‖²_{L²(v≍1)} ≥ c|W|.
  - Choose GM's bump ψ₂ as an autocorrelation φ∗φ̃. Then ψ̂₂ = |φ̂|² ≥ 0.
  - So ∫ψ₁|R|² = Σ_{t₁,t₂} ψ̂₂(t₁ − t₂) ≥ |W|ψ̂₂(0): the off-diagonal terms are ≥ 0. Compare GM Lemma 8.2's computation, p. 25–26.
  - By Fubini, ∫|R̃|² ≍ ∫ψ̃₂|R|².
- (b) For every f ≥ 0 supported on u ≍ 1, J(f) ≥ c M⁶‖f‖₁².
  - Take M₁ = M₂ = M₃ = M/2 in GM's sup (p. 29).
  - Each of the ≍ M³ affine images contributes ∫ f((m₁u + m₃)/m₂) du = (m₂/|m₁|)‖f‖₁ ≍ ‖f‖₁.
  - The integrand is supported in |u| ≤ C′.
  - So Cauchy–Schwarz gives J ≥ (cM³‖f‖₁)²/(2C′). This is the reverse of GM's own "simple Cauchy–Schwarz" Remark, p. 29.
- (c) The same argument applies to S3,3 and S3,4 for the piece M₁ ≍ M ≍ T/N. So the Prop. 10.1 chain
  (N²/M) S3,1^{1/2}(S3,3 S3,4)^{1/4} (p. 36–37) evaluates to ≥ c T²|W|^{3/2} on that piece, for **every** W.
- **Consequence.** M2-B2's D-dependent class "takes |R| at Prop. 7.1, then uses D to bound the |R|-functional, e.g. by showing
  that large-value sets cannot have uniform square-root cancellation" cannot work if the functional is J. The first term of
  Prop. 9.1 is a lower bound for J given ‖f‖₁, not merely a term attained by random W. A D-dependent improvement must act on the
  trilinear Ĩ = Σ_m ∫|R(v)|R̃(φ_m v)R̃(ψ_m v) dv, before Prop. 10.1's first Cauchy–Schwarz.
- For Ĩ, HEURISTIC level-set count:
  - flat profile: M³|W|^{3/2};
  - Farey-closed profile: M²A_E³|U| = the energy term;
  - concentrated non-closed profile at level A: M³|W|³/A³. This is below threshold iff A > |W|T^{−1/3}, a range that is non-empty
    in the window, since A_E > |W|T^{−1/3} ⟺ |W| > T^{1/3}.
- So the needed D-dependent lemma pair is (F1) anti-flatness and (F2) a trilinear non-closure version of Prop. 9.1.
- **Outcome: PROVED negative + reformulation.**

**D2. Is anti-flatness (F1) forced by D? Lemma A2 (PROVED): no, at the operator-norm level.**
- Large values force λ₁(G_N) ≥ |W|N^{2s−1}, where G_N = (R(n′/n))_{n,n′∼N}. At MVT size this is T.
- If |R(v)| ≤ K|W|^{1/2} off the DC cell, then λ₁ ≤ |W| + KN|W|^{1/2}, compatible with T iff |W| ≲ K²N^{4−4s}. At MVT size
  this is t ≤ 3 − 2s, true on the window.
- Reaching λ₁ ≈ T needs the phases of R(n′/n) to align with ᾱ_n α_{n′} on only a fraction M/|W|^{1/2} = N^{−(3−2s−t)/2} of the
  ℓ¹ mass (N^{−2/13} at (9/13, 17/13)).
- **Outcome: FAILS** as an exclusion. Anti-flatness is a phase statement at height N. So O19b reduces to O19a (P4).

**D3. Use D's phases as a test vector instead of the trace.**
- (i) Workaround: replace s₁(M)⁶ ≤ tr((M*M)³) by the D-weighted ⟨A³u, u⟩ with u_t = D(t)/|D(t)|. This avoids the trace's
  multiplicity loss: tr can exceed λ₁³ by the number of near-top eigenvalues, which by Heath-Brown can be up to N^{3−4s} at MVT
  size.
- (iii) PROVED, structural. Two facts close this route.
  - Vertex phases cancel in traces: D_u A D_ū has the same spectrum as A.
  - The D-weighted object is a path, not a cycle. After Poisson its R-arguments are u₁, u₂/u₁, u₃/u₂, 1/u₃. They are not
    invariant under u ↦ λu, so GM's u₃-integral (Prop. 7.1, "a key observation", p. 22) is unavailable.
- **FAILS (located):** D enters the cyclic r = 3 trace only through W's statistics (Prop. 11.1), and (E*) already saturates
  those.

**D4. Change the object: D = ζ's own partial sums (route (B)). PROVED reduction + CITED-READ input + COMPUTED gap.**
- (i) Workaround: PAR-1 B3 (bb PASS) showed that on TTY's route the bottleneck at 9/13 is LV_ζ, the large values of ζ's own
  partial sums. B2 showed the sup is attained at τ = 34/13. Here I make the needed input exact and test the newest literature
  against it.
- (iii) Steps.
  1. CITED-READ. TTY Lemma 39 (p. 23): A(σ)(1−σ) ≤ max(sup_{τ≥2} LV_ζ/τ, limsup LV/τ). The limsup is ≤ 2 − 2σ (the argument
     of Thm 46, p. 27).
  2. COMPUTED (p4_exact §G). On TTY's inputs, the sup equals Ingham's 3(1−σ)/(2−σ) at σ ∈ {3/5, 2/3, 9/13, 7/10}, attained at
     τ = 4 − 2σ. The inputs used are the fourth and twelfth moments (Lemma 34(ii), (25)), LV_ζ ≤ LV, and raising to powers
     k ≤ 8 with MVT, Huxley (13), Heath-Brown (14) and GM (16). At 9/13 this reproduces B2 and bb's fuller run (B2:23–30).
  3. PROVED. At τ = 4 − 2σ the partial sums have length N = T^{1/(4−2σ)}. The threshold |Z_N| ≥ N^σ corresponds to
     |ζ(½ + it)| ≈ N^{σ−1/2} = T^{α(σ)}, with α(σ) = (2σ − 1)/(8 − 4σ). So α(9/13) = 5/68 and α(7/10) = 1/13.
  4. By ANTEDB's truncation argument (zeta_moments.tex, proof of Thm hb-12-aux, CITED-READ local clone), large Z_N-values force
     ζ-values ≥ T^{−o(1)}N^{−1/2}V nearby. So a fourth-moment-beating bound N(T, V) ≪ T^{1−η}V^{−4} for V ∈ [T^{α(σ)−ε}, T^{1/8}]
     gives LV_ζ(σ, τ) ≤ τ − 4(σ − ½) − η′τ on the needed τ-neighbourhood.
  5. COMPUTED (§G): with η = 1/200 on u/τ ∈ [α − 1/100, 1/8], the sup drops from 12/17 = 0.70588 to 0.70196 at σ = 9/13, and
     from 9/13 = 0.69231 to 0.68849 at σ = 7/10. Both are strictly below Ingham, so A(σ) < 3/(2 − σ) there.
  6. Sixth-moment form (PROVED): M₆(T) ≪ T^{1+θ} suffices iff θ < θ*(σ) = 2α(σ). So θ* = 5/34 at 9/13, 2/13 at 7/10, 1/5 at
     3/4. The value at 3/4 reproduces Iwaniec's remark "M₆(T) ≪ T^{6/5−δ} implies better zero density estimates at σ = 3/4 than
     Huxley's", as quoted by DFP p. 2 (CITED-READ in DFP; Iwaniec 2024 itself not read).
- The literature input (CITED-READ, DFP, **unrefereed**).
  - Thm 1.3 (p. 2): N(T, V) ≪ T^{24/17+ε}V^{−128/17} for V ∈ [T^{7/60}, T^{5/38}].
  - Thm 1.1 (p. 1): M₆(T) ≪ T^{5/4−1/60+ε} = T^{37/30+ε}.
  - DFP: "The Hardy–Littlewood bound N(T, V) ≪ T^{1+ε}V^{−4} is the best known (up to factors of T^ε) for V ≤ T^{1/8}" (p. 2),
    so Thm 1.3 is, by DFP's own (unrefereed) claim, the first break of it.
  - Method: Atkinson's formula turns large ζ-values into large values of D_η(w) = Σ a_n e(wϕ_η(n/N)) with square-root phases. GM's
    r = 3 trace plus an energy bound "where we make (crucial) use of the ℓ^∞ bound |a_n| ≤ 1" (p. 5) then beats the mean value
    bound.
  - This is a D-dependent method in exactly the gate's sense (2): the special phases are what make "it then suffices to beat
    their mean value estimate" true (p. 3).
- (iv) Where it reaches, and the new obstruction (COMPUTED/PROVED).
  - E₂(α) − (1 − 4α) = (7 − 60α)/17, so Thm 1.3 beats the fourth moment only for α > 7/60. α(σ) ≥ 7/60 ⟺ σ ≥ 29/37 = 0.7838
    (p4_exact §F, §H).
  - On σ ≥ 29/37 > 25/32, Table 2 already has A(σ) ≤ 2. This route gives at best max(·, 2 − 2σ), i.e. A ≤ 2. **So DFP improves
    no A(σ) via Lemma 39** (PROVED). The TTY Cor. 43 (33) route near σ ≈ 0.78 is not analysed here.
  - With the saving only on u/τ ∈ [7/60, 5/38], the sups at 9/13 and 7/10 are unchanged (§G, asserted).
  - Level 2: push DFP's exponent formula (30) (p. 18) to small σ, optimising their free parameter τ and **ignoring** their range
    constraints (27), i.e. N ≤ T^{3/5}, N ≤ W ≤ N^{4/3}, N^{1/2}W² ≤ T^{3/2} (dfp_extend.out). For k = 2 the bound beats 1 − 4α
    only for α > 27/232 = 0.116379 (exact: e₃ = e₄ = 1 − 4a at τ = 16a/3; bisection gave 0.11643), barely left of 7/60. At α = 5/68 the best is 0.854 against 12/17 = 0.706 (k = 2; worse
    for k = 3…8). At α = 1/13 the best is 0.829 against 0.692. The binding terms at α = 5/68 are e₃ = 1 − 8α + (3/4)τ (DFP's
    Υ-perturbation term, the third term of their (28)) and e₄ (their energy term), both 0.8543 at τ = 0.59.
  - The reduction itself also breaks at V < T^{1/10}: the Atkinson-dual length N ≍ T/V⁴ exceeds T^{3/5} (DFP (27)). At 5/68,
    N = T^{12/17}.
  - Level 3: Ivić Thm 8.2 (ANTEDB Lemma zeta-from-exp, CITED-READ) gives LV_ζ ≤ τ − 6(σ − ½) only when σ − ½ ≥ hτ, with
    h = ℓ/(2 + 4ℓ − 2k). For every exponent pair (0 ≤ k ≤ ½ ≤ ℓ ≤ 1), h ≥ 1/(8 − 4k) ≥ 1/8 > 5/68 (PROVED; Telperion-certified,
    §11). Even the exponent-pair conjecture (ε, ½ + ε) gives h → 1/8. **The sixth-moment branch of every known LV_ζ estimate
    starts at V = T^{1/8}, where the twelfth moment already wins.**
- **Outcome: PARTIAL (OPEN).** The reduction is exact. The method class (GM trace on Atkinson-dual sums) is known to beat the
  fourth moment, but only at V ≥ T^{27/232} = T^{0.116379}. The window needs T^{0.0735}. This is the most promising item (§10).

### 2.3 O19c, non-r = 3 traces

- (i) Workarounds: r = 4; a mixed trace; a "two-scale" r = 3 at a second length.
- (iii) Results.
  - **General r (PROVED as an exponent count of the r-fold analogue of GM's (2.1) at |R| ≡ |W|^{1/2}, under the sketch's
    normalisations, p. 7–8; there is no r ≠ 3 chain in GM).** Poisson on r kernels costs T^{r/2} and the scaling integral wins
    back T. The flat value is T^{r−1}|W|^{r/2}, against the threshold (|W|N^{2s−1})^r.
  - The excess at MVT size is (r/2)(t + 1 − 2s) − t, increasing in r because t + 1 − 2s > 0. At (9/13, 17/13): r = 2: −5/13;
    r = 3: 1/13; r = 4: 7/13; r = 5: 1; r = 6: 19/13 (p4_exact §D).
  - **r = 3 is optimal; r = 4 is strictly worse.** r = 2 has no excess, but it is Heath-Brown's bound (≈ MVT in the window).
  - The r-diagonal |W|N^r alone gives |W| ≤ N^{(2−2s)r/(r−1)}. For r = 3 this is exactly 3 − 3s, the M1 target (C_δ). PROVED:
    the target is "the r = 3 trace is diagonal-dominated at the target size". This is TTY Heuristic 54's "3/2 loss" (p. 32).
  - Mixed trace: |tr(A³)| ≤ ‖A‖_F ‖A²‖_F ≤ ‖A‖ tr(A²) gives s₁⁴ ≤ tr(A²), i.e. the r = 2 trace. **FAILS.**
  - Two-scale r = 3: the cube of a length-B polynomial with B³ ≤ T, at Farey height B. That is Lemma C1 (§2.1, P2). It is the one
    non-r = 3-at-length-N trace that gains: B^{1/6} on Farey phases. k = 4 (B⁴ ≤ T) is unusable on the whole window. The value
    1 − 2s + t/4 lies in [−0.0611, −0.0448] (p4_exact §E; Telperion T2).
- **Outcome:** general r FAILS (PROVED); the two-scale r = 3 is PARTIAL (it is C1).

### 2.4 O19d, the unaligned Farey configuration

- (i) Workaround: classify the configuration by the structure of its phase matrix Θ = (R(r/s)/A_E) instead of by |R|.
- (iii) Results.
  - **Excluded (C2, PROVED):** every configuration whose phases correlate with a bounded rank-one pattern ᾱ_r β_s at density
    ≥ B^{−1/6+o(1)}. This includes coboundaries ω_r ω̄_s for any unimodular ω (characters, smooth phases in r, phases depending on
    (r, s) mod q for bounded q).
  - **Not excluded:** pseudorandom phase matrices (C3).
  - Further attempt, the Gram/PSD constraint: G_B = (R(s/r)) is the Gram matrix of x_r = (r^{it})_{t∈W}, so it is PSD with trace
    B|W|.
    - A random-phase off-diagonal of modulus A_E has λ_min ≈ −2√B A_E = −2|W|, violating PSD by a factor 2.
    - PSD also forces λ_max ≥ tr(G²)/tr(G) = 2|W|.
    - Both are **constant-factor** constraints, invisible at the N^ε level. **FAILS** (as M2 §2.4 predicts for anything L²).
- **Outcome: PARTIAL.** The configuration is neither exhibited nor fully excluded. Its surviving form, pseudorandom phases, is
  harmless for any phased method satisfying T-C4: it is "excluded as an obstruction to phased methods", conditionally.

---

## 3. The affine excess (O6, O8, O10), attacked directly

The larger excess, (t + 3 − 6s)/2: 1/13 at (9/13, 17/13) and 8055/100958 = 0.0798 at (9/13, τ₀*). Its infimum on the window is
2995/42692, re-derived (p4_exact §B) and Telperion-certified (T5).

| attempt | (i) way around | (iii) outcome |
|---|---|---|
| A-1 | prove large-value sets are not flat, and feed that into J | **FAILS, PROVED (Lemma A1):** J ≥ cM⁶‖f‖₁² for every f, so the J-route is floored at cT²\|W\|^{3/2} for every W |
| A-2 | let D force non-flatness | **FAILS, PROVED (Lemma A2):** flat + weakly coherent (fraction N^{−2/13}) is D-compatible |
| A-3 | subdivide to t₁ = 6s − 3, where the affine term beats MVT (M2 §1.4), then Lemma 28 | **FAILS, PROVED:** the route's value at t₁ is MVT at t₁, and Lemma 28 adds t − t₁, giving MVT at t |
| A-4 | raise D to a power (Lemma 33) | **FAILS, PROVED:** k = 2 gives 2(2 − 2s) = 16/13 > 12/13 at τ/2 < 1 |
| A-5 | r ≠ 3 | **FAILS, PROVED (§2.3):** the flat excess increases with r |
| A-6 | keep m-phases | **FAILS, PROVED identity (§2.1 P1):** un-Poissoning |
| A-7 | keep phases at height N / at height B | **FAILS, PROVED (§2.1 P4):** height N = MVT; height B cannot see flat profiles |
| A-8 | change the object: ζ's own data (route (B), §2.2 D4) | **PARTIAL:** the affine term is bypassed, not fixed. DFP's Atkinson-dual reduction makes "beat the mean value" the whole problem, and GM's trace does it there, for V ≥ T^{27/232} = T^{0.116379} only |

**Synthesis (PROVED as the conjunction of A-1, A-2, A-6, A-7).** In the window the affine excess is exactly the cost of not
knowing whether flat, phase-coherent W of MVT size exist. Such W would make MVT sharp for the operator norm. This is the large
values problem itself, not a removable artefact of GM's chain. Any way around it changes the object (A-8) or proves a phase
statement at height N, for which no tool exists on the record.

---

## 4. The energy excess and M2's seven failed attempts (O7, O9, O11–O17, O20, O22)

- **O7 (energy excess).** Workaround: P3/C4, §2.1. PARTIAL: removed for s > 11/16, conditional on T-C4. **[WITHDRAWN §16.6: T-C4 fails; O7 stands.]**
- **O9 (Prop. 9.1 sharp about f).** Proved obstruction; attacked by changing its hypothesis. The input becomes the phased
  bilinear form of C1 instead of f = |R̃|². C1 is not a statement about f, so O9 does not apply. PARTIAL (as P3).
- **O11 / O14 (large sieve and double large sieve saturated).** Replace the ℓ² large sieve with the cubic one (Hölder + MVT on
  P³). It is not saturated by Farey configurations with coboundary phases: gain B^{1/6}. WORKS (C1/C2) for those; FAILS for
  pseudorandom phases (C3).
- **O12 (Heath-Brown moments saturated).** Same replacement. The fourth moment of R at height B is Σ_{t,t′}|P_B(t − t′)|⁴-type and
  stays an |R|-statistic; C1 needs the bilinear (phased) form. Same outcome as O11.
- **O13 (P_B moments need the discarded phases).** C1 is precisely the bilinear completion of M2 §3.3: it keeps the phases
  through the free vectors α, β. WORKS as a lemma, PARTIAL in S3 (needs T-C4).
- **O15 (no slack in m).** Workaround: amplify in the Farey height B instead (C1 holds for all B ≤ T^{1/3}/2). The binding height
  is the energy-critical B = T/|W|; other heights carry less L⁴ mass. FAILS to add anything beyond C1.
- **O16 (divisor density gives a log saving).** No power-saving version found. The divisor structure enters instead in T-C4, as
  the product-weight decomposition. Not attempted further: FAILS as before.
- **O17 (the D-dependent step is circular).** Route (B) replaces the circular "same problem one scale down" for a general D by
  ζ's Atkinson dual, where the one-scale-down problem is a different, special-phase problem (DFP). PARTIAL (§2.2 D4).
- **O20 / O29 ((R1)/(R2) have no method).** C1 gives a method for the coboundary part of (R2b). Route (B) gives a different
  sufficient target that bypasses (R1). PARTIAL.
- **O22 (Chang / large sieve permit the configuration).** C2 supersedes them in the coboundary case. WORKS there.

---

## 5. The Meyer/quasicrystal branch (O2–O5, O21, O23): proved obstructions, attacked by changing hypotheses

- **O2 / O3 / O4: try higher energies E_k, which might carry Meyer structure invisible to E = E₂.**
  - **Lemma E (PROVED).** For a finite W ⊂ ℤ (and up to constants c_k with unit tolerance for W ⊂ ℝ), E_k(W) ≤ |W|^{2k−4}E₂(W).
  - Proof: E_k = ‖r_k‖₂² with r_k the k-fold representation function, r_k = r_{k−2} ∗ r₂, and Young's inequality gives
    ‖r_{k−2} ∗ r₂‖₂ ≤ ‖r_{k−2}‖₁‖r₂‖₂ = |W|^{k−2}E₂^{1/2}. ∎
  - With (E*), every E_k is ≤ N^{o(1)}|W|^{2k}/T, the pigeonhole floor (and N^κ times it in the gap region). **FAILS: the whole
    additive-energy hierarchy is at the random floor.** Gowers-U³-type structure (quadratic Bohr sets) is not controlled by the
    E_k. Its relevance to GM's cyclic trilinear form is not established; not pursued.
- **O5 (relative density): change the object.** The quasicrystal is on the frequency side. Λ_B = {log n : n ∼ B} is uniformly
  discrete at scale 1/B, and the Farey configuration is R concentrated on Λ_B − Λ_B ("dual Meyer").
  - Konieczny's quantitative theorem would need D⁺(A − A) < K·D⁻(A) for a relatively dense A. Neither W (density N^{1−2s}) nor
    the level set U_A (measure ≪ 1) is relatively dense. FAILS (empty hypothesis).
  - The useful form of the dual-quasicrystal view is C1: a positive-definite kernel on Λ_B × Λ_B whose cut norm is controlled.
    PARTIAL (= C1).
- **O21 (moments of D^k).** Re-derived: the binding case is k = 2, t ≤ 3 − 2s, satisfied on the window. No change of hypothesis
  helps without ζ-structure. Route (B) is where moments of D^k bite (M₆ with θ < 5/34). PARTIAL via route (B).
- **O23 (Kronecker scale).** C1 uses exactly the visible dependence: r₁r₂r₃ = m, the multiplicative semigroup of ℕ, through
  MVT for P³ when B³ ≤ T. WORKS as the mechanism of C1. It is twist-invariant in α, β, so it is still an (a)-type statement (§8).

---

## 6. M0 and M0b (O25, O26)

**O26 (M0b's constant). Does a structured family beat the constant, and what does that say?**
- (i) Workaround: superpose K log-chirps with stationary windows tiling [0, T], each modulated by n^{−it_k}, with random relative
  phases. Normalise strictly (÷K), by unimodular projection, or by ÷√K with clipping.
- (iii) COMPUTED (chirp_superpose.out; σ = 0.69, τ = 1.3; counts by the L1/M0/M0b greedy rule on the ¼-grid).
  - K = 1 at f = 0.37 (β = 4πN^{2−2σ}/e): 4.72× at N = 1024 and 4.74× at N = 2048, matching M0b's 4.72 and 4.74.
  - K = 2, 4, 8, unimodular: 2.6–3.85× at N = 1024 and 2.6–3.96× at 2048. Clipped: 1.3–3.3×. Strict: ≤ 2.2× and 0 for K ≥ 4.
  - **No superposition exceeds the single chirp.**
- (iv) HEURISTIC + Bessel.
  - By M0b's stationary-phase count (re-derived by bb), a chirp carried with amplitude a reaches at most (4π/e)a²N^{2−2σ}.
  - Chirps on disjoint windows are nearly orthogonal in ℓ²(n): ⟨c^{(j)}, c^{(k)}⟩ = Σ_n n^{−i(t_j−t_k)} = o(N) for
    |t_j − t_k| ≥ the window length.
  - So Bessel gives Σ_k a_k² ≤ ‖b‖₂²/N ≤ 1, and the total is ≤ (4π/e)N^{2−2σ}.
  - For unimodular projections of K random-phase chirps, a_k² ≈ π/(4K), so the total is ≈ π²/e = 3.63. Observed: 2.6–4.0.
  - Coherent superposition would need equal stationary phases t²/(4β_k), i.e. equal β, i.e. one chirp.
- **Outcome: FAILS, with a reason.** Montgomery scale is an ℓ²/Bessel invariant of every stationary-phase dictionary. A
  power-larger count needs non-ℓ² coherence, which is exactly the phase-coherent flat configuration of §3. M0b's free champions
  (~6×) exploit more than chirps but remain at Montgomery scale (M0b §1), consistent with this.

**O25 (M0's tests).** Workaround: a phase test replacing the |R|-concentration (Farey) test. Take the normalised cut norm
κ_B(W) = sup_{α,β} |Σ_{r≠s} ᾱβR(r/s)| / Σ_{r≠s}|R(r/s)| at B = T/|W|; C1 predicts κ_B ≤ B^{−1/6} for coboundary-free sets.
**Designed, not run, for a stated reason:** at feasible N, B = T/|W| ≤ 10 (e.g. T = 8192, |W| ≈ 1000 at N = 1024), so
B^{1/6} ≤ 1.5. That is a constant, which finite-N cannot separate. (M0's "random null is wrong" lesson applies too: the test
would need M0's run-preserving null2.)

---

## 7. The remaining obstructions (O1, O18, O24, O27, O28)

- **O1 (no candidate).** Route (B) is a candidate *shape* with one missing input (the ζ large values at T^{5/68}). It is not a
  candidate under KT-MQ1 v2 until that input exists. OPEN.
- **O18.** Same as O19d (§2.4).
- **O24 (Cor. 43 is sufficiency only).** Route (B) uses TTY Lemma 39 directly, a different sufficient condition that bypasses
  (C_δ) and Heuristic 54. The sufficiency direction is all that is needed for an upper bound. The necessity question is moot for
  route (B). WORKS as a bypass (PROVED: §2.2 D4, steps 1–5).
- **O28 (unwitnessed critical configuration).** §6: chirps cannot witness it (Bessel). §2.4: no coboundary Farey set can. The
  remaining witness class is phase-pseudorandom Farey or flat phase-coherent sets. OPEN.
- **O27 (CORE (W)).** Not attacked: no workaround here produces a lower bound on near-coincidences, and none produces
  N(σ, T) = 0. RH-relevance is stated per item in §8.

---

## 8. Calibration on the zoo fakes; (a)/(b)/(c); RH-relevance

**Calibration rule used.** CORE's closure rule, restricted to the density fakes as KT-LV1 v2 §C (lv1/PLAN.md:127–144,
user-approved for LV-1 and adopted by KT-MQ1 v2 §F "Calibration"). DH/EP fail at the Euler product. H = ζ·P(3^{−s}) and F_z fail
at the local-root bound N. Gdiv fails at R. TW is not a density fake. L(s, χ₅) is the twist control.

**Why nothing was run against the fakes.** No workaround in this memo claims to separate ζ.
- Lemmas A1, A2, C1–C3 and E, the general-r count and the chirp result are statements about W, {n^{it}} and arbitrary 1-bounded
  coefficients. They apply verbatim to the large-value sets of every fake's partial sums, so each fake "passes" them. That is
  correct, because a large-values lemma is not a density mechanism.
- Route (B)'s input transfers to the fakes.
  - |DH| ≤ c(|L(½+it, χ)| + |L(½+it, χ̄)|) (χ mod 5), so DH's large values lie inside those of two Dirichlet L-functions.
  - |H(½+it)| ≤ C|ζ(½+it)|, so H's lie inside ζ's.
  - So any ζ large-values input also holds, with constants, for H and F_z, and for DH and L(s, χ₅) if its L-function analogue
    holds (Atkinson-type formulas exist for L-functions: FROM MEMORY, not load-bearing).
- In every case the density statement must fail at zero detection, TTY Lemma 39's mollifier step (Σ_{m ≤ T^{δ₂/2}} μ(m)m^{−s},
  with coefficients a_n ≪ T^{o(1)}; TTY p. 25, CITED-READ), at the fake's own defect:
  - DH and EP have no Möbius mollifier, since there is no Euler product (DH has ≫ T zeros in strips; KT-LV1 §C);
  - for H and F_z the mollifier of the extra factor has coefficients ≫ n^{0.87} (H's inverse root |α| = 0.38249 at p = 3 gives
    exponent log(1/0.38249)/log 3 = 0.875), so the local-root bound fails;
  - Gdiv fails at R.
- L(s, χ₅) passes and gets the same density, consistent with GRH.
- No workaround modifies zero detection, so the calibration is inherited unchanged from KT-LV1 v2 §C.

**(a)/(b)/(c) per workaround** (RESEARCH_DIVE_2 F10).
- C1–C4, A1, A2 and E are invariant under prime twists of the coefficients, because α, β and b are arbitrary 1-bounded vectors.
  They do **not** escape (a).
- Route (B) uses ζ's own coefficients (all ones), through Atkinson/Poisson in n, i.e. the additive structure n ↦ n + 1. That is
  the F10 example of escaping (a). It is covariant rather than ζ-specific: the χ-twisted analogue is L(s, χ).
- (b) is escaped only at zero detection (the Euler product in the mollifier), which is where DH breaks.
- (c) is never escaped: a density bound never yields ζ's t = 0 / N = 0 statement.

**RH-relevant feed.**
- None of these feeds Λ. De Bruijn strip contraction needs a zero-free strip (QRH(θ) ⇒ Λ ≤ (2θ − 1)²/2), and a density bound
  gives none (CORE (Reach), KT72: "the de Bruijn–Newman constant gives no bound on β").
- Route (B)'s input is a Lindelöf-direction statement about ζ on the critical line: large values and moments. RH implies it;
  it does not imply RH. It is the "ζ's own analytic data" pointer of PAR-1's gate (par1 gate0:126–131), now with an exact
  exponent target (T^{5/68}, or M₆ ≪ T^{1+5/34−δ}).
- A combination with another round that would be RH-relevant is not on the record. Honest status: zero-density progress at
  best, CORE (W) untouched.

---

## 9. Table: obstruction | workaround | outcome | next step

*(Superseded by the final table in §17.0: P3/T-C4 now FAILS, route B is closed below σ = 3/4 for the DFP class.)*

| obstruction | workaround | outcome | next step |
|---|---|---|---|
| O19a phases | P1 keep m-phases; P2 Lemma C1 at Farey height B; P3 phased energy term (T-C4); P4 height N | P1, P4 FAIL (identity / MVT); P2 WORKS (lemma, PROVED); P3 PARTIAL (removes O7 for s > 11/16 if T-C4) | prove T-C4: decompose GM's Farey multiplicity weight into product weights (Remark after Prop. 9.1) |
| O19b D-dependent | D1 J-floor; D2 anti-flatness; D3 test vector; D4 route (B) | D1 PROVED negative (scopes M2-B2); D2 FAILS (Lemma A2); D3 FAILS (scaling lost); D4 PARTIAL | §10 |
| O19c non-r = 3 | general r; mixed trace; two-scale r = 3 | general r FAILS (r = 3 optimal, PROVED); mixed FAILS; two-scale = C1 PARTIAL | none beyond C1 |
| O19d unaligned Farey | phase-matrix classification; PSD | coboundary EXCLUDED (C2, PROVED); pseudorandom survive (C3); PSD constants only | T-C4 would make the survivors harmless |
| O6 affine excess | A-1 … A-8 (§3) | A-1–A-7 FAIL (each PROVED); A-8 PARTIAL | §10 (route (B) bypasses it) |
| O7 energy excess | P3/C4 | PARTIAL (conditional) | T-C4 |
| O8 dichotomy addresses the smaller excess | P3 + §3 | O8 stands for \|R\|-methods; moot for phased methods if T-C4 | — |
| O9 Prop. 9.1 sharp | change input to the phased bilinear form | PARTIAL (= P3) | T-C4 |
| O10 subdivision | A-3 | FAILS (PROVED) | — |
| O11/O14 large sieves | cubic large sieve (C1) | WORKS for coboundary, FAILS for pseudorandom | — |
| O12 HB moments | same | as O11 | — |
| O13 P_B needs phases | bilinear completion (C1) | WORKS (lemma) | T-C4 |
| O15 m-amplification | amplify in B | FAILS (adds nothing beyond C1) | — |
| O16 divisor density | enters via T-C4 weights | not attempted further | part of T-C4 |
| O17 circular D-step | ζ's Atkinson dual (route (B)) | PARTIAL | §10 |
| O18 invisible to low moments | = O19d | PARTIAL | — |
| O20/O29 no method | C1; route (B) | PARTIAL | §10 |
| O21 moments of D^k | ζ-structured D (M₆) | PARTIAL: need θ < 5/34, have 7/30 (DFP) | §10 |
| O22 soft tools permit | C2 | WORKS (coboundary case) | — |
| O23 Kronecker scale | multiplicative semigroup via P³ | WORKS as C1's mechanism | — |
| O2–O4 Meyer/BSG/PFR | higher energies E_k | FAILS: E_k ≤ \|W\|^{2k−4}E (PROVED) | — |
| O5 relative density | dual (frequency-side) quasicrystal | Konieczny FAILS (empty hypothesis); dual view = C1 PARTIAL | — |
| O24 Cor. 43 sufficiency | Lemma 39 route (B) | WORKS as a bypass | — |
| O25 M0 tests | cut-norm statistic κ_B | designed, not run (B ≤ 10 at feasible N) | run only if N ≥ 10⁵ is ever feasible |
| O26 M0b constant | chirp superposition | FAILS: Bessel invariant (COMPUTED + HEURISTIC) | — |
| O28 unwitnessed | chirps / coboundary Farey | both excluded as witnesses | — |
| O1 no candidate | route (B) | candidate shape with one missing input | §10 |
| O27 CORE (W) | — | not attacked; nothing here touches (W) | — |

---

## 10. The single most promising open workaround, and its next step

*(Updated by §14–16: route (B) was pursued and is closed for the DFP class below σ = 3/4; its remaining door is PAR-1's H3 in kind, §16.5.)*

**Route (B): beat the fourth moment for large values of ζ(½ + it) at V ≈ T^{5/68}** (more precisely on
[T^{5/68−ε}, T^{1/8}]). It is the one item where:
- the reduction to a single, exact, ζ-specific input is complete (TTY Lemma 39 + ANTEDB truncation + the COMPUTED sup drop,
  §2.2 D4);
- it bypasses both GM excesses instead of fighting them (§3, A-8);
- a method in the right class has just broken the same barrier in an adjacent range (DFP, by its authors' unrefereed claim the first improvement on
  Hardy–Littlewood's N(T, V) ≪ TV^{−4} since 1923, at V ∈ [T^{7/60}, T^{5/38}]; unrefereed).

Payoffs, if the input were proved:
- A(9/13) < 39/17. That would be the first improvement on Ingham anywhere on (1/2, 7/10) since 1940, and it would match the
  external 39/17 point, which is not refereed.
- A version at V ≈ T^{1/13}, with a neighbourhood, would lower the uniform 30/13 at σ = 7/10.

**Next concrete step (small, exact, no new theory).**
1. bb (or the lead) re-reads DFP at source: Cor. 1.4 / Thm 5.1, Prop. 4.1 (the E_{2k} energy bound with the ℓ^∞ input), §7
   (Atkinson reduction, the constraint N ≤ T^{3/5}) and Thm 9.1's exponent list (30). Re-derive (30) by hand. DFP is unrefereed
   and partly AI-generated by its authors' account.
2. Re-run `dfp_extend.py` with each of DFP's four terms separately relaxed, to name which inequality in their proof fixes the
   floor at α = 27/232 = 0.116379. At α = 5/68 the two binding terms are e₃ (the Υ = 1 + |η|W perturbation term) and e₄ (the energy term).
3. Write the exact target as a statement about D_η, with N ≍ T/V⁴ = T^{12/17}, W₀ ≍ T^{29/34} and |η| ≍ 1/N. This is outside
   DFP's N ≤ T^{3/5}, where their Cor. 7.2 is not available. The target: beat |𝒲| ≪ W/√N by W^{−η} for 1-bounded a_n. Check
   whether DFP's sketch inequality R ≪ (W/√N)(W/N)^{−1/8} survives at this N; the sketch (p. 4–5) has no N ≤ T^{3/5} step.
4. Only after 1–3: a KT-MQ1-style plan for "route (B)" as its own round, with KT-LV1 v2 items 0–7 and the §C calibration
   unchanged (ζ still enters only at zero detection).

Telperion's part: certify each exponent comparison in steps 2–3 exactly (`prove`/`hunt`), as was done here for T2–T9.

---

## 11. Telperion statement layer

**Emitted by `prove` this session** (pure Python; Lean text only, **not built**; telperion_runs.txt f4d4525e). The symbols are
the nonnegative reparametrisations in p4_telperion_goals.py; each goal is the cleared numerator/denominator of the stated
inequality.

```lean
-- T5: affine excess > 2995/42692 on the M1 window (s = 9/13 − (289/50479)·r/(1+r), t = τ_fail(s) + q)
theorem p4_t5_affine_inf (q r : ℝ) (hq : 0 ≤ q) (hr : 0 ≤ r) :
    0 ≤ (544398650224 * q + 28726429779 * r + 1064843096746 * q * r + 27903580887 * r ^ 2 + 520444446522 * q * r ^ 2)
      / (165773036 * (6568 + 6279 * r) * (1 + r))
-- T3: Ivić Thm 8.2's threshold h(k,ℓ) = ℓ/(2+4ℓ−2k) exceeds 5/68 for every exponent pair (ℓ = 1/2 + p, k = (1/2)·r/(1+r))
theorem p4_t3_ivic_h (p r : ℝ) (hp : 0 ≤ p) (hr : 0 ≤ r) :
    0 ≤ (14 + 48 * p + 19 * r + 48 * p * r) / (68 * (4 + 4 * p + 3 * r + 4 * p * r))
-- T8: α(σ) = (2σ−1)/(8−4σ) ≤ 1/8 on [1/2, 4/5]
theorem p4_t8_alpha_le_1_8 (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (5 * r) / (8 * (4 + 5 * r))
-- T6: cut-norm gain ≥ energy excess at MVT size on [11/16, 9/13]
theorem p4_t6_cutnorm_beats_energy (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (r) / (39 * (1 + r))
-- T2: the k = 4 height lemma is unusable on the whole window: −(1 − 2s + t/4) ≥ 174/3883
theorem p4_t2_k4_infeasible (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) : 0 ≤ (8 * p + q) / (4)
-- T9: DFP's sixth moment θ = 7/30 does not reach θ* = 2α(σ) for σ ≤ 29/37
theorem p4_t9_dfp_short (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (259 * r) / (30 * (30 + 37 * r))
```

`hunt` (telperion_hunt_T6neg.txt): DISPROOF, exact witness −57/3883 at r = 0, for "16s − 11 ≥ 0 on [σ₂, 11/16]". The phased
energy gain does not cover the energy excess at s = σ₂, as stated in §2.1.

**Candidate lemmas ready to formalise (for the lead; not built by me).**

```lean
-- Lemma E (energy hierarchy), exact over ℤ.
open Finset BigOperators in
def addEnergy (k : ℕ) (A : Finset ℤ) : ℕ :=
  (((Fintype.piFinset fun _ : Fin k => A) ×ˢ (Fintype.piFinset fun _ : Fin k => A)).filter
    (fun p => ∑ i, p.1 i = ∑ i, p.2 i)).card

theorem addEnergy_le_pow_mul (A : Finset ℤ) (k : ℕ) (hk : 2 ≤ k) :
    addEnergy k A ≤ A.card ^ (2 * (k - 2)) * addEnergy 2 A

-- Lemma A1(b), the Cauchy–Schwarz core: a nonnegative g supported in a set S of finite measure.
theorem sq_integral_le_measure_mul (g : ℝ → ℝ) (hg : ∀ x, 0 ≤ g x) (S : Set ℝ) (hS : MeasurableSet S)
    (hsupp : Function.support g ⊆ S) (hfin : MeasureTheory.volume S < ⊤)
    (hint : MeasureTheory.Integrable (fun x => g x ^ 2)) :
    (∫ x, g x) ^ 2 ≤ (MeasureTheory.volume S).toReal * ∫ x, g x ^ 2
```

**Lemma C1** (statement only; NOT ready). It needs a discrete Montgomery–Vaughan/Gallagher mean value theorem for Dirichlet
polynomials at 1-separated points. I do not know it to be in Mathlib (FROM MEMORY), so it goes to the lead. Shape: for
`W : Finset ℝ` 1-separated in `[0,T]`, `B : ℕ` with `8*B^3 ≤ T`, and `α β : ℕ → ℂ` with `‖α r‖ ≤ 1`, `‖β s‖ ≤ 1`:
`‖∑ r in Ioc B (2B), ∑ s in Ioc B (2B), conj (α r) * β s * ∑ t in W, ((r:ℝ)/s : ℂ)^(I*t)‖ ≤ C ε B^ε * W.card^(2/3) * T^(1/3) * B`
(with the B^{o(1)} made explicit as `C ε * B^ε`).

---

## 12. What is not new

- The un-Poisson identity (§2.1 P1) is Poisson summation, and GM's sketch already names the c_{t_i−t_j} obstruction.
- Lemma A1's Cauchy–Schwarz is the reverse of GM's own Remark after Prop. 9.1. What is new is only the use: it shows that M2-B2's
  D-dependent class cannot act through J.
- The r-diagonal giving 3 − 3s is TTY Heuristic 54's "3/2 loss".
- That larger r is worse in GM's scheme is GM's own sketch remark (p. 6–7) in a sharper, flat-|R| form.
- Lemma C1's ingredients (Hölder + MVT for P³) are M2 §3.3's. The bilinear/cut-norm form and the B^{−1/6} conclusion are, as far
  as I know, new on the team record. I did not search the literature for it: a bilinear "cubic large sieve" over Farey fractions
  may well exist.
- Lemma E is a standard Young's-inequality fact.
- Route (B)'s reduction is PAR-1 B3/B2 (folklore in substance, as B3 says: Lemma 39, Ingham's fourth-moment proof). New here:
  - the exact V-exponent α(σ) = (2σ − 1)/(8 − 4σ);
  - the sixth-moment threshold θ*(σ) = 2α(σ), cross-checked against Iwaniec's remark;
  - the Ivić-8.2 obstruction (h ≥ 1/8 for every exponent pair);
  - the location of DFP's new estimate relative to the window: it acts only for σ ≥ 29/37, where it cannot improve Table 2 via
    Lemma 39;
  - its formal floor α = 27/232 = 0.116379.
- DFP's results are theirs (unrefereed). Nothing in this memo checks their proof.
- The chirp count is M0b's heuristic. The Bessel cap on superpositions is a one-line consequence.
- Nothing here improves any A(σ), any LV(σ, τ) or any moment of ζ. conjecture1_proved = False.

---

## 14. Addendum (2026-10-31, after the lead's follow-up): route (B) steps (b) and (c); governance answer

### 14.0 Governance: the expdb clone

- **Where it is.** lv1/L0/ext/expdb: a clone of teorth/expdb at c8eda5e4f1f51024b6cbf70c7bef6c33da74c691. The directory is
  dated 2026-10-18 08:51.
- **How it got there.** LV-1's track L0 made it, as recorded in lv1/L0/baseline.md:9 ("Clones: `ext/expdb` (teorth/expdb at
  c8eda5e…)") and :173. L0 also recorded that *L0* ran expdb's Python in a network-denied sandbox (baseline.md:173–189). That was
  L0's round, disclosed there. It was not me.
- **What I did with it.** I only read it, with `ls`, `grep` and `sed -n` on blueprint/src/chapter/*.tex (zeta_moments.tex,
  zeta_large_values.tex). I also ran the one read-only `git -C <clone> log -1` already disclosed in the header.
- **What I did not do.** I ran **no** code from it: no python import, no script, no lake or lean, no build. Nothing in it was
  modified. I read zeta_large_values.tex a second time through the alphaXiv GitHub reader (teorth/expdb HEAD).
- **Other execution this session.** My own scripts in P4/out/ and the Telperion pure-Python verbs. Nothing else.

### 14.1 Step (b): which term of DFP's (30) sets the floor at a = 27/232 = 0.116379 (COMPUTED, `p4_routeB2.py` → `p4_routeB2.out` b1222068)

I dropped each of the four exponents of DFP Thm 9.1's (30) (p. 18, CITED-READ; re-typed and sanity-checked against their stated
E₂(σ) on [7/60, 5/38]) and re-located where the formal bound beats the fourth moment 1 − 4a (V = T^a, k = 2, free τ, DFP's range
constraints ignored):

| dropped | floor (beats 1 − 4a for a >) | value at a = 5/68 |
|---|---|---|
| none | 27/232 = 0.116379 (exact; bisection 0.11643) | 0.8543 (target 12/17 = 0.7059) |
| e₁ = 2 − 8a − τ | 27/232 | unchanged |
| e₂ (second term of (28)) | 27/232 | unchanged |
| **e₃ = 1 − 8a + (3/4)τ (the Υ = 1 + \|η\|W perturbation term)** | **0 (no floor)** | 0.287, but the optimum runs to τ → 3 |
| e₄ (energy term) | 3/26 = 0.115385 (exact, e₂ = e₃ at τ = ½ + a; bisection 0.11542) | 0.8422 |
| e₂ and e₄ | 0.10750 | — |

**Answer (COMPUTED):** **e₃, the η-perturbation (Υ) term, sets the floor.** Removing it removes the floor, while removing the energy
term only moves it to 0.1154. e₃ is the one term that grows with the w-length W (it comes from N^{k+1/2}W^{(k+1)/2}(1 + NW/T)^{1/4}/Z^{2k+1}
in their (28)). Without it the optimiser sends W → ∞, so the term is what confines τ. That makes it the formal face of a real
constraint, which is step (c).

The constraint (re-derived, PROVED at exponent level; DFP (27)): DFP need W = T^τ in their admissible range, with N ≤ W ≤ N^{4/3}
and N^{1/2}W² ≤ T^{3/2}. Here N = T^{1−4a}.
- The interval is [1 − 4a, min((4/3)(1 − 4a), (1 + 2a)/2)].
- It is **non-empty iff a ≥ 1/10.**
- At a = 5/68 it is [0.7059, 0.5735], empty. At a = 1/13 it is [0.6923, 0.5769], empty. At a = 1/10 it is the single point 0.6.

### 14.2 Step (c): the target for D_η at N ≍ T^{12/17}, and whether the sketch survives

**The dictionary (re-derived from the Atkinson-type scaling; DFP p. 4 and (26)–(27) as the template).** Fix V = T^a and x = a/(1 − 4a).
- Heath-Brown's reduction rules out ≈ T/V⁴ points, V²-spaced.
- The Atkinson-dual sum has length N ≍ T/V⁴, and its large-value threshold is Z ≍ (TN)^{1/4} = N^{1/2}V = N^{1/2+x}.
- The dual variable w = √(2N/π)(√t − √t₀) is 1-spaced, and ranges up to W₀ ≍ √(TN) = NV².
- The perturbation is |η| ≍ N/T = V^{−4} = N^{−4x}: the first-order t-variation of the n^{3/2}/√t phase term (re-derived).
- The second-order variation is q_t ≍ N^{1/2}w²/T^{3/2} (re-derived). Freezing it needs N^{1/2}W² ≤ T^{3/2}.
- The fourth-moment-sharp configuration has w-density exactly V^{−2} = N/Z², i.e. it **saturates the mean value bound NW/Z² for
  D_η**. So beating V^{−4} for ζ means beating the mean value theorem for D_η. (PROVED; this is DFP's "it then suffices to beat their
  mean value estimate", p. 3, re-derived.)

| σ (route B) | a = α(σ) | D_η "σ_D" = ½ + x | τ_D ≤ 1 + 2x | \|η\| |
|---|---|---|---|---|
| 9/13 | 5/68 | **29/48 = 0.604** | 29/24 | N^{−5/12} |
| 7/10 | 1/13 | 11/18 = 0.611 | 11/9 | N^{−4/9} |
| 3/4 | 1/10 | 2/3 | 4/3 | N^{−2/3} |
| DFP left end | 7/60 | 23/32 = 0.719 | 23/16 | N^{−7/8} |
| DFP critical | 1/8 | **3/4** | 3/2 | N^{−1} |

So DFP's critical case is the D_η analogue of Guth–Maynard's σ = 3/4. Route B at 9/13 is the D_η analogue of σ_D = 29/48, which
is deep in the regime where, for ordinary Dirichlet polynomials, nothing beats MVT (MQ-1's own problem, transported).

**The exact target (route B at 9/13, stated for D_η).** Let N ≍ T^{12/17}. Let a_n be the specific 1-bounded coefficients of the
reduction, (−1)^n d(n)·e(√(2nt₀/π) + c n^{3/2}/√t₀) divided by the divisor bound (DFP p. 13), and let ϕ_η(x) = √x + ηx^{3/2} with
|η| ≍ N^{−5/12}. Then, for 1-separated 𝒲 ⊂ [0, W] with W ≤ N^{29/24} and |D_η| ≥ N^{29/48} on 𝒲, one needs
  |𝒲| ≪ N^{−δ} · W N^{−5/24}   (the mean value bound is N^{2−58/48} + W N^{−5/24}).

**Does the sketch inequality survive there? No, at three independent places** (PROVED at exponent level / COMPUTED):
1. **The hypotheses of Cor. 1.4 fail.**
   - |η| ≤ cW/N² needs W ≥ N^{19/12}, but Cor. 1.4 needs W ≤ N^{4/3}.
   - N = T^{12/17} > T^{3/5}.
2. **The w-freezing forces W < N.** N^{1/2}W² ≤ T^{3/2} gives W ≤ T^{39/68} = N^{13/16}.
   - On such short w-intervals the mean value bound is dominated by Montgomery's N²/Z² = N^{19/24}.
   - The configuration needs only W N^{−5/24} ≤ N^{29/48} per interval.
   - So per interval one would have to **beat Montgomery's bound at τ_D < 1** (by N^{−3/16}). That is impossible for general
     1-bounded coefficients (the block constructions; HEURISTIC transfer of TTY Lemma 29 to the phase ϕ_η). It would need the
     specific a_n above, a ζ-structural statement one scale down.
3. **Even idealised, the architecture stops at σ = 3/4 on route B.** I re-derived DFP's sketch (p. 4–5), generalised to threshold Z
   and Hölder exponent 2k:
   - duality + Cauchy–Schwarz;
   - Poisson in n with |m| ∼ W/N, so it needs W ≥ N;
   - stationary phase (factor N²/√W);
   - Hölder in w′;
   - the 2k-fold energy.

   R²Z² ≪ N²R + (N²/√W)(W/N)·R^{1−1/2k}(W·E_{2k}·Υ^{1/2})^{1/2k}.

   I put E_{2k} at its *random floor* max(R^k, R^{2k}/W) (an optimistic assumption, far better than DFP's Prop. 4.1 at small Z) and
   tested the MVT-sharp size R = W/V². The configuration is refuted only for:

   | k | with Υ = 1 + \|η\|W | Υ dropped |
   |---|---|---|
   | 2 | x > 0.189 (a > 0.108) | x > 1/6 exactly (a > 1/10) |
   | 3 | a > 0.114 | a > 0.112 |
   | 4 | a > 0.117 | a > 0.116 |

   The Υ-dropped k = 2 threshold is asserted exactly. The best case, x > 1/6, means a > 1/10, i.e. **σ ≥ 3/4** (α(3/4) = 1/10). This is
   the same threshold as the empty-τ-interval wall of 14.1.

**Outcome of (c): FAILS (located, three ways), for the whole "Atkinson-dual + Poisson in n + Hölder + energy" architecture below
V = T^{1/10}.** Route B at 9/13 needs T^{5/68} and at 7/10 needs T^{1/13}.

### 14.3 Ways around the binding term (attempted)

| attempt | (i) idea | (iii) outcome |
|---|---|---|
| B-1 different amplifier | resonate: \|ζA\|² with a short A(t) = Σ_{ℓ≤L} c_ℓ ℓ^{−it} that is large on 𝒲, through a twisted fourth moment (Hughes–Young form, FROM MEMORY, not load-bearing) | **FAILS (located), PROVED at exponent level.** A gain L^{−2β} needs \|A\| ≥ L^{1/2+β} on all of 𝒲. By MVT, Σ_𝒲\|A\|² ≤ (T + L)‖c‖², so on average \|A\|² ≤ V⁴L there. Achieving it means 𝒲 is a large-value set of a short polynomial, the *structured* branch. The critical configuration, as in MQ-1's (E*), is the pseudorandom branch, on which every short amplifier is flat. The amplifier handles the case that was never the problem. |
| B-2 mollified sixth moment | bound ∫\|ζ\|⁶\|M\|² instead of M₆ | **FAILS (direction):** a mollifier is small exactly where ζ is large, so it cannot lower-bound \|ζ\|⁶\|M\|² on 𝒲. The resonator version is B-1. |
| B-3 hybrid with Lemma C1 | bilinear (phase-keeping) control of DFP's energy sum Σ F(ξ_m − ξ_n) (Lemma 4.4), F = Ŵ at square-root frequencies ξ_n = ϕ(n/N) | **FAILS (located), PROVED at exponent level.** C1's gain came from the multiplicative semigroup: log r₁ + log r₂ + log r₃ = log(r₁r₂r₃), with d₃ ≤ B^{o(1)}. Square-root frequencies have no such closure, and locally they are an AP (ξ_m − ξ_n ≈ (m − n)/(2√(nN))). Their triple-sum representation function is then ≍ H² on blocks of length H, so the cubic MVT loses H² and gains nothing. C1 is a log-specific (Dirichlet-polynomial) tool. |
| B-4 keep the w-quadratic phase instead of freezing it (no subdivision, so W up to W₀ ≥ N is allowed) | the x-integral then has an x² coefficient ∝ (N/T)Δ₂/W, with Δ₂ = Σ±w_i². This adds a Vinogradov-type second constraint, \|Δ₂\| ≲ TW/N, that cuts E_4 | **OPEN (not finished).** HEURISTIC count: for quadruples with \|Δ₁\| ≲ 1 the extra decay is ≈ (T/(NW))^{1/2}, a large cut at a = 5/68. But then η = η(w) varies by O(1) relative across 𝒲, so DFP's Thm 5.1, which fixes η, does not apply as stated. A version of their stationary-phase step with a w-dependent ϕ_{η(w)} is needed, and I did not do it. This is the one level-3 way around that is not shown to fail. |
| B-5 (for X4) short-interval fourth moments with an exact spectral formula (X0's M5) | Motohashi/Iwaniec short fourth moments keep the phases | **FAILS as a large-values input at V = T^{5/68} (COMPUTED §(c5), PROVED at exponent level).** Take \|ζ\| ≈ V on T/V⁴ evenly spread unit intervals. This saturates Iwaniec's Σ_J∫_{I_j}\|ζ\|⁴ ≺ JL + T√(J/L) (DFP p. 14, CITED-READ) for every L ≥ √T, through its diagonal JL. JL is the true asymptotic size of short fourth moments, so no spectral refinement of the off-diagonal can exclude the configuration. Any successful input must carry distributional information beyond the fourth moment (sixth-moment type, θ < 5/34). This is relevant to X4's M5 and sent as a note. |

### 14.4 Status of route (B), and where it would feed something RH-facing

- **Route (B) overall: PARTIAL, still OPEN, but sharply located.**
  - **Exact.** The reduction (§2.2 D4), and the transport of the problem to D_η at σ_D = 29/48.
  - **Blocked.** The whole DFP architecture below V = T^{1/10}, i.e. σ < 3/4 on this route (§14.2). Also amplifiers, mollifiers and
    C1-hybrids (B-1–B-3), and short-interval fourth moments, spectral or not (B-5).
  - **Open.** B-4 (an un-frozen, Vinogradov-constrained energy). Separately: a ζ-specific (a_n = d(n)·phase) bound at τ_D < 1, which
    is Lindelöf-type, the same kind of statement as H3.
  - The honest reading: at σ ≤ 7/10, route B is as hard as MQ-1's own problem, transported to square-root phases. It is not easier.
- **RH-facing feed: none.**
  - (i) **Λ.** De Bruijn strip contraction needs a zero-free strip (X0 B41 = R4 Lemma L0: "strip contraction gives Λ ≤ 0 only from
    D = 0"), and a density bound supplies none. CORE (Reach)/KT72: the de Bruijn–Newman constant gives no bound on β.
  - (ii) **X0's T1 / AC1 (POS(L): certified zeros up to T₂(L) ≈ 2π exp(4e^L) plus a window large-values clause).** That clause concerns
    the short prime-supported polynomial m_L of fixed length e^{2L}. Route B concerns power-scale values of ζ on the line, so the
    scales do not meet. A density bound counts possible off-line zeros in CE-1's region B. POS(L) needs every zero up to T₂(L)
    certified, so a count does not shorten it.
  - (iii) Route B's input is Lindelöf-direction (RH ⇒ it), never RH-direction. CORE (W) is untouched.
  - Route B is zero-density work only. If ever completed it would be the first improvement on Ingham below 7/10 since 1940, which
    would be significant analytic number theory and not RH.

### 14.5 Next step

1. B-4, the only open level-3 item. Write DFP's stationary-phase integral (their I_m(w), p. 11) with the w-dependent phase
   w·ϕ_{η(w)}(x), keeping the x² term, and compute the Vinogradov-constrained energy E_4(𝒲; Δ₁ ≲ 1, Δ₂ ≲ TW/N) at the random floor
   at a = 5/68. Then check whether the generalised sketch inequality of 14.2 item 3 then refutes the MVT-sharp size for some
   W ∈ [N, N^{29/24}]. Exact exponent bookkeeping only; Telperion certifies the final comparison. If it fails, route B below
   σ = 3/4 is closed for every Atkinson-dual method, and the record says so.
2. Coordinate with X4: the B-5 note says that short-fourth-moment spectral inputs cannot reach T^{5/68}.
3. bb's re-read of DFP (step (a), scheduled by the lead). None of 14.1–14.3 depends on DFP being correct: all of it is about DFP's
   architecture as I re-derived it.

---

## 15. Addendum 2 (2026-10-31): B-4 attempted. Outcome FAILS (two levels), and route B's DFP class is closed below σ = 3/4

Script `p4_routeB4.py` → `p4_routeB4.out` (1f144bad); it extends `p4_routeB2.py` (c4).

**B-4, level 1: un-freeze the phase (PROVED at exponent level, re-derived).**
- Write t = t₀ + Δ with w = √(2N/π)(√t − √t₀) and expand Atkinson's n^{3/2}/√t term to second order in w. The phase is then
  2π[w√x + η₀ w x^{3/2} + κ w² x^{3/2}], with η₀ ≍ N/T and κ ≍ N^{1/2}T^{−3/2}.
- So κW₀ ≍ η₀ (W₀ = √(TN)). Not freezing means a w-dependent perturbation η(w) = η₀ + κw, varying by O(η₀) across [0, W₀].
- After Poisson in n, the pair (w, w′) sees DFP's stationary value with η replaced by η₀ + κ(w + w′).
- In the 4-fold x-integral (DFP p. 11, their I_m) the new κ-terms are, in size, at most the η-terms: x-coefficients ∝ κΔ₄/W²,
  κΔ₃/W, κΔ₂ and κWΔ₁, each against the matching η-term.
- **Consequence.** W may run over [N, W₀] without the N^{1/2}W² ≤ T^{3/2} freezing. That removes wall 2 of §14.2. The structure of the
  x-integral is unchanged.

**B-4, level 2: does the Vinogradov (Δ₂) decay remove the Υ loss? No (PROVED at exponent level).**
- DFP use only the decay in α (the x-linear coefficient). Lemma 3.1 also gives decay in β ≍ ηΔ₂/W, the x² coefficient.
- For quadruples with |Δ₁| ∼ D ≤ Υ the count is ∝ D·E₄(𝒲; 1). Generic quadruples have |β| ≍ Υ, so the weight is ≍ Υ^{−1/2} on every
  shell.
- The outer shell D ∼ Υ therefore dominates: Σ ≈ Υ·E₄·Υ^{−1/2} = Υ^{1/2}E₄. That is exactly DFP's α-decay total, so the β-decay
  gains nothing.
- The Vinogradov constraint |Δ₂| ≲ TW/N only thins the |Δ₁| ≲ 1 core, which is not the dominant part.

**B-4, level 3: even granting everything, the architecture fails at a = 5/68 (COMPUTED).** At σ = 9/13 (x = 5/48), W ∈ [N, W₀],
k = 2, with E₄ at its random floor:

| optimistic assumption granted | best LHS − RHS exponent of the sketch inequality | at W |
|---|---|---|
| Υ kept | −0.167 | ≈ N |
| Υ removed entirely | −0.094 | ≈ N |
| Υ removed + square-root cancellation in DFP's m-sum, a factor (W/N)^{1/2} | −0.042 | W₀ = N^{29/24} |

Negative means the MVT-sharp configuration is not refuted. A note on the m-sum: DFP p. 11, footnote 4, says putting absolute values
on the integral "forfeit[s] cancellation over the m-sum". Keeping that cancellation is the D_η twin of MQ-1's phase-keeping question,
and like §2.1 P1 it is circular as an identity: the m-sum's phase δ²/(4Nm) has m-derivative ≍ N, and Poisson in m returns the n-sum.
**Even with all three granted the deficit is N^{0.042}.**

**Outcome: B-4 FAILS.** Combined with §14.2, route B below σ = 3/4 is closed, at the sketch level, for the whole class
"Atkinson-dual sum + Poisson in n + stationary phase + Hölder in w′ + 2k-fold energy". This holds even with a random-floor energy,
no η loss, an un-frozen phase and square-root m-cancellation. The idealised threshold is a > 1/10, i.e. σ ≥ 3/4, from §14.2's exact
k = 2 computation.

Scope:
- This is a statement about that architecture as I re-derived it, not about DFP's paper (which needs bb's read) and not about route
  B itself.
- Route B at σ ≤ 7/10 remains a valid sufficient condition (§2.2 D4). It now needs an architecture outside this class: one that does
  not pass through Hölder + additive energy of the dual set, or one that uses the specific coefficients a_n = (−1)^n d(n)·e(…).
  The latter is a Lindelöf-type input at τ_D < 1, of the same kind as PAR-1's H3.

**Updated status.**
- Route B: OPEN as a reduction. CLOSED for the DFP class below σ = 3/4. No candidate.
- The most promising open item shifts from route B to the other OPEN item of this memo, T-C4 (§2.1 P3).
  - T-C4 is a pure Dirichlet-polynomial statement: decompose GM's Farey multiplicity weight into product weights. If it holds, it
    removes the Farey/energy excess for s > 11/16.
  - It still leaves the affine excess, so it is not a candidate either.
- **RH-facing feed: none.** CORE (W) is untouched.

**Next step (if the lead wants this line continued).** T-C4. Read GM's Remark after Prop. 9.1 (p. 30) and Lemmas 9.2 / 11.8–11.9 at
source. Write the Farey multiplicity weight w(a, b, c) explicitly. Test exactly, on the liftable family r_i ∼ B, whether it is a sum
of N^{o(1)} product weights in (r₂, r₃) for fixed r₁.

---

## 16. Addendum 3 (2026-10-31, lead's follow-up): the closure, certified; one non-dual way around, attempted

(§15 above already records B-4 itself. This section adds the lead's three requests: the Telperion-certified final comparison, the
exact closure statement with its scope, and a non-Atkinson-dual attempt.)

### 16.1 The final exponent comparison in closed form, Telperion-certified

Notation (N-units, §14.2):
- x = a/(1 − 4a), with V = T^a;
- the w-length is W = N^{1+w} with 0 ≤ w ≤ 2x (W ≤ W₀);
- the size tested is the MVT-sharp size R = W/V²;
- the energy E_{2k}(𝒲; 1) is at its random floor max(R^k, R^{2k}/W);
- the Υ loss is removed entirely (optimistic).

For every k ≥ 2 the generalised sketch inequality of §14.2 item 3 has LHS − RHS exponent
  **gap_k(x, w) = −½ + 2x − w/2 + (1 + w − 2x)/(2k)**
(PROVED, by expanding the exponents; the branch E_{2k} = R^{2k}/W holds since k(1 + w − 2x) ≥ 1 + w for k ≥ 2, x ≤ ¼). It agrees
exactly with the grid code of p4_routeB2.py on 45 test points. Facts about it:
- gap_k is decreasing in k, so k = 2 is optimal.
- gap₁ ≡ 0: k = 1 reproduces MVT exactly.
- gap₂ = −¼ − w/4 + 3x/2.

| claim | goal (all symbols ≥ 0) | Telperion `prove` (Lean text emitted, not built; telperion_closure.txt 0941d864) |
|---|---|---|
| **TC1** no refutation for x ≤ 1/6 (a ≤ 1/10), any w ≥ 0, any k ≥ 2 | −gap_k ≥ 0 with x = (1/6)r/(1+r), w = q, k = 2 + p | `theorem p4_tc1_no_refutation_below_a_1_10 (p q r : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) : 0 ≤ (3 + 3*p + 3*q + 3*p*q + p*r + 3*q*r + 3*p*q*r) / (6*(2+p)*(1+r))` |
| **TC2** even with square-root cancellation in DFP's m-sum (a gain W^{1/2}N^{−1/2}), no refutation for x ≤ 1/8 (a ≤ 1/12), w ≤ 2x, k ≥ 2 | −(gap_k + w/2) ≥ 0 with x = (1/8)r/(1+r), w = 2xq/(1+q), k = 2 + p | `theorem p4_tc2_msum_no_refutation_below_a_1_12 (p q r : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) : 0 ≤ (4 + 4*p + 4*q + r + 4*p*q + 2*p*r + 2*p*q*r) / (8*(2+p)*(1+q)*(1+r))` |

Thresholds (sympy, p4_closure_goals.out):
- x = 1/6 ⟺ a = 1/10 ⟺ σ = 3/4;
- x = 1/8 ⟺ a = 1/12 ⟺ σ = 5/7;
- route B needs x = 5/48 at σ = 9/13 and x = 1/9 at σ = 7/10. Both are ≤ 1/8, so both are covered by TC2 as well as TC1.

### 16.2 The closure statement, exact, with its scope

> **Closure (route B, DFP class).** Fix σ ∈ (1/2, 3/4], and let V = T^{α(σ)}, α(σ) = (2σ − 1)/(8 − 4σ), be the ζ-value size that
> route B requires (§2.2 D4). Consider every argument of the following shape:
> 1. Heath-Brown's reduction of ζ(½ + it) large values to an Atkinson-dual square-root-phase sum
>    D_η(w) = Σ_{n∼N} a_n e(wϕ_η(n/N)), with N ≍ T/V⁴ and threshold Z = N^{1/2}V;
> 2. duality and Cauchy–Schwarz using only |a_n| ≤ 1;
> 3. Poisson summation in n and stationary phase;
> 4. Hölder in the dual variable with any exponent 2k (k ≥ 1);
> 5. any bound on the 2k-fold additive energy of the dual set 𝒲 that is no better than its random floor.
>
> No such argument refutes the fourth-moment-sharp configuration (|𝒲| = W/V²) for any W ∈ [N, W₀], **even if** the η-perturbation
> loss Υ is removed and the phase is not frozen (§15). So route B below σ = 3/4 is closed for this class (TC1). If square-root
> cancellation in the dual m-sum is also granted, the class is still closed below σ = 5/7, which covers both 9/13 and 7/10 (TC2).
> For W < N the freezing wall of §14.2 applies: per interval one must beat Montgomery's N²/Z² at τ_D < 1.

**Scope: what this does NOT cover** (stated so that "closed for every Atkinson-dual method" is not over-read).
- (i) Arguments that use the specific coefficients a_n = (−1)^n d(n)·e(√(2nt₀/π) + c n^{3/2}/√t₀) (DFP p. 13) beyond |a_n| ≤ 1. Any
  such argument, at τ_D < 1, is a Lindelöf-type statement of the same kind as PAR-1's H3.
- (ii) **This is a strength, not an exclusion (bb).** The random floor max(R^k, R^{2k}/W) is a *lower* bound for the 2k-fold
  energy of every set (the diagonal and the pigeonhole bound). So "no better than its random floor" covers every energy bound
  whatsoever, and the closure needs no energy assumption at all.
- (iii) GM's r = 3 trace transported to D_η, which is a different Atkinson-dual pipeline. HEURISTIC, by the exponent analogy
  σ ↔ σ_D (GM's chain is log-specific, GM p. 22 Remark, so this transfer is not proved): at σ_D = 29/48, GM's affine excess
  (t + 3 − 6s)/2 needs τ_D < 6σ_D − 3 = 5/8 < 1, and the energy excess (7 − 10σ_D)/2 = 23/48 > 0. So it is expected to fail too, but
  that is not certified.
- (iv) Everything here is at the sketch level of the re-derived pipeline, with N^{o(1)} factors suppressed. DFP's actual Thm 5.1 is
  weaker than the sketch (its energy bound is above the floor), so the closure applies to it a fortiori.
- (v) None of it depends on DFP being correct.
- (vi) **The class is defined by its first step (bb):** Heath-Brown's reduction to ≈ T/V⁴ V²-spaced points followed by Atkinson's
  formula. Reductions of a different shape are outside it: Jutila/Iwaniec spectral large values, or a non-Atkinson approximate
  functional equation. B-5 (§14.3) covers only the short-fourth-moment spectral input, not every spectral method.

So the exact statement is: **"route B below σ = 3/4 is closed for every Atkinson-dual method of the duality–Poisson–stationary-
phase–Hölder–energy type with coefficient input |a_n| ≤ 1 only"**, PROVED at the exponent level and certified as TC1/TC2. It is not
closed for coefficient-specific methods (i), nor, as proved here, for the trace pipeline (iii).

### 16.3 A way around the closure that is not Atkinson-dual: Halász–Montgomery on ζ's partial sums, with Lemma C1 phases

Script p4_nondual.py → p4_nondual.out (8264ee0e). Point: σ = 9/13, τ = 34/13 (N = T^{13/34}). Target: |𝒲| ≤ N^{24/13−δ}.

**NB-1: Halász–Montgomery with absolute values. FAILS (PROVED from cited lemmas).**
- ANTEDB Lemma hl-improv (CITED-READ, alphaXiv GitHub reader): LV(σ, τ) ≤ max(2 − 2σ, 1 − 2σ + sup σ′ + min(LV(σ, τ), LV_ζ(σ′, τ′))).
- Lemma lvz-2 (CITED-READ): LV_ζ(½, τ′) = τ′. The kernel is of square-root size N^{1/2} on a T^{1−o(1)}-size set of heights.
- So the σ′ = ½ term gives ρ ≤ 3/2 − 2σ + ρ, which is vacuous iff σ ≤ 3/4 (3/2 − 2σ = 3/26 at 9/13).
- This is the same 3/4 wall, independent of any kernel bound. Even Lindelöf gives only σ > 3/4 here: ANTEDB Thm htlv, Halász–Turán,
  CITED-READ.

**NB-2: the ζ-specific Gram identity with C1 phases. FAILS (circular), with a located binding core (PROVED at exponent level).**
- Because ζ's coefficients are all 1, Cauchy–Schwarz is not needed:
  |𝒲|N^{2σ} ≤ Σ_{t∈𝒲}|Z_N(t)|² = Σ_{n,n′∼N} R(n′/n), with no b-weights.
- Split the pairs by g = gcd(n, n′): n = gr, n′ = gs with (r, s) = 1, r, s ∼ B = N/g. Remove the coprimality by Möbius: product
  weights 1_{d|r}1_{d|s}, admissible in C1. **Rescaling (bb's note):** the d-term is Σ_{r′,s′∼B/d} R(r′/s′), i.e. C1 applied to the
  length-B/d polynomial P_{B/d} (with α = 1_{d|·} the polynomial P_α(t) = d^{−it}P_{B/d}(t)), so its bound is |𝒲|^{2/3}T^{1/3}(B/d)·B^{o(1)},
  not |𝒲|^{2/3}T^{1/3}B. Summing over d ≤ B gives Σ_d B/d ≪ B log B, i.e. the stated bound up to B^{o(1)}. Applying C1 at length B for
  every d would lose a factor B.
- **Large gcd, g ≥ N^{5/39} (B³ ≤ T).** C1 gives a total ≤ N^{o(1)}·N|𝒲|^{2/3}T^{1/3}. This is harmless iff
  |𝒲| > N^{3(1−2σ)}T = N^{19/13}, true at the target size (margin 5/13). **C1 WORKS here**, with real gain.
- **Medium gcd, g ∼ N^γ with 0 < γ < 5/39.** The cubic MVT at height B (B³ > T) gives G·|𝒲|^{2/3}B² per range. This is harmless iff
  |𝒲| > N^{24/13−3γ}, i.e. γ > δ/3 at |𝒲| = N^{24/13−δ}.
- **The binding core, gcd ≤ N^{δ/3}, is circular.** Its Möbius expansion C(N/g) = Σ_d μ(d) S(N/(gd)) has as its g = d = 1 term
  S(N) = Σ_{𝒲}|Z_N|², the quantity being bounded. Summed over all g, the identity collapses to S(N) = S(N).
- Outcome: **FAILS (circular)**. C1's phase information controls exactly the high-gcd (low-Farey-height) part of ζ's Gram matrix.
  The large-value mass of a fourth-moment-sharp set must sit on the coprime core, at height ≈ N > T^{1/3}. There only k ≤ 2 Hölder +
  MVT is available, and that is the fourth-moment / cube-route tie itself.
- What is new and PROVED: route B at 9/13 reduces to a bound on the *coprime-core* Gram sum
  Σ_{(r,s)=1, r,s∼N/g, g ≤ N^{o(1)}} R(r/s) at height N = T^{13/34}. All other parts of ζ's Gram matrix are handled, by C1 and by the
  cubic MVT.

**Level 2, a non-dual hybrid.** Combine NB-2's core with the dual side: transport the coprime core to D_η.
- The coprime core is ζ's own Gram sum. Its natural dual is Atkinson's (Voronoi for d(n)), i.e. back into §16.2's class, where TC1
  closes it below 3/4.
- A hybrid that applies C1 to the high-gcd part and DFP to the core inherits the core's closure.
- **FAILS (located):** the core is exactly what both architectures cannot reach below σ = 3/4.

### 16.4 Outcome and next step

- **B-4: FAILS** (§15, now certified as TC1/TC2).
- **Closure: recorded exactly, with scope (16.2).**
- **Non-dual way around: FAILS**, at two levels:
  - NB-1 hits the Halász 3/4 wall (cited lemmas);
  - NB-2 is circular, but it **locates** the binding object: the coprime-core Gram sum at height N, everything else being handled by
    C1 and the cubic MVT;
  - the hybrid inherits the closure.
- Route B overall: **PARTIAL**. The reduction is exact and the binding object is located. Every architecture on the record is
  blocked below σ = 3/4. The remaining open door is coefficient-specific, Lindelöf-type (scope item (i)).
- **RH-facing feed: none**, as stated in §14.4. CORE (W) is untouched.
- **Next step.** The most promising OPEN item of this memo is now T-C4 (§2.1 P3), the product-weight decomposition of GM's Farey
  multiplicity weight. It is a pure Dirichlet-polynomial statement with an exact test. Route B's next step, if continued, is
  scope item (i): state the coprime-core bound with the actual a_n = d(n)·phase as a shifted-divisor (additive-divisor) problem, and
  hand it to X4's spectral line. X4 should know that B-5 already shows short fourth-moment information cannot suffice.

### 16.5 Final round, item 1: Halász–Montgomery with the divisor-twisted coefficients; is the input PAR-1's H3?

**One attempt: HM-d (Halász–Montgomery on Z_N³, i.e. on divisor-type coefficients d₃^{(N)}). FAILS (PROVED from the cited form).**
- Route B at σ = 9/13 needs |𝒲| < N^{24/13} for |Z_N| ≥ N^σ with N = T^{13/34}.
- For the cube D = Z_N³ (length L = N³ = T^{39/34} > T, coefficients ≤ d₃ ≤ N^{o(1)}, threshold L^σ) this is a large-values bound
  **below Montgomery's L^{2−2σ}**, at τ′ = log T / log L = 34/39 < 1.
- Every Halász–Montgomery bound has Montgomery's 2 − 2σ as its first term: ANTEDB Lemma hl-improv,
  LV ≤ max(2 − 2σ, …), CITED-READ. The underlying inequality is |𝒲|V² ≤ ‖c‖₂²(L + |𝒲| sup|K|), whose diagonal gives
  |𝒲| ≤ ‖c‖₂²L/V² = L^{2−2σ+o(1)} at ‖c‖₂² = L^{1+o(1)}.
- So no Halász-type argument can go below Montgomery, with any kernel bound or any phase information. That holds for the
  d₃-twisted coefficients as for all others.
- Going below Montgomery needs the coefficients' own cancellation (ζ-structure), not their size. This is PAR-1's observation that
  "for general 1-bounded polynomials this is impossible: random signs give LV ≥ min(2 − 2σ, τ) = 8/13 (TTY Lemma 29). So H3 is
  intrinsically ζ-structural" (par1/B/B2_frontier.md:54–56, recorded with bb PASS; par1/gates/gate0.md:95).

**Is the coefficient-specific input at τ_D < 1 (§16.2 scope (i)) the same as PAR-1's H3? Yes in kind, at the same binding point. It
is not proved equivalent.** The exact relation, PROVED from the reductions on the record:
- **(D_η-specific) ⇒ (ζ-LV) ⇒ (H3 at τ = 34/13).**
  - The first implication is §14.2's dictionary: a per-interval bound below N²/Z² for the specific a_n gives fourth-moment-beating
    ζ large values at V ≈ T^{5/68}.
  - The second is §2.2 D4 step 4 (the ANTEDB truncation). With |Z_N³| ≥ N^{3σ} ⟺ |Z_N| ≥ N^σ, it gives exactly PAR-1's H3 at
    τ = 34/13: a Z_N³ large-values bound below L^{2−2σ} = N^{24/13}.
- **Conversely, H3 on a one-sided τ-neighbourhood and a σ-neighbourhood suffices for the same goal** (par1 B2:46–49, 54–63). H3's
  moment form, a saving in ∫|Z_N|⁶ at N ≈ T^{13/34}, is our θ < 5/34 sixth-moment threshold localised to one length (§2.2 D4
  step 6).
- So route B's remaining door and PAR-1's H3 are the same Lindelöf-type, ζ-structural statement seen from two sides: the Atkinson
  dual (square-root phases, d(n)) and the cube (d₃). Neither has an unconditional method on the record.
- **CITE: par1/B/B2_frontier.md:54–63; par1/gates/gate0.md:93–96.**

### 16.6 Final round, item 2: T-C4, read at source and tested exactly

**Read at source (alphaXiv, GM 2405.20552 v2).**
- The Remark after Prop. 9.1 (p. 29–30): the Farey example, with s = de, d ∼ M, m₁ = d; for B ≤ M, "restrict the summand to s | m₃
  and gcd(m₁, rm₃/s + m₂) ∼ M/B".
- Lemma 9.2 and proof (p. 30–36): g(u) and Plancherel (9.2); Poisson in m₃, (9.3); the regions I, II, III (9.4)–(9.6); the
  (m₂, m₂′, j) count with |u′ − (m₂u + j)/m₂′| ≲ 1/T; the Cauchy–Schwarz (9.8) producing M⁴‖f‖₂².
- Lemmas 11.8 / 11.9 (p. 43–45): the gcd split d = gcd(n₁, n₂) at D = N²/T. Small d uses the 1/T-local constancy (Lemma 11.7) and
  the d²/N²-separation of n₁′/n₂′; large d uses Lemmas 11.5 / 11.6.

**The weight, written explicitly (PROVED).**
- The phased S3 is S3 = Σ_m I_m. By (7.3) and Prop. 7.1 (p. 21–22), I_m = N³∫∫ ŵ₂(N(m₁v₁ + m₂v₂ + m₃); v) R(v₁)R(v₂/v₁)R(1/v₂).
- Restrict v₁, v₂ to the 1/T-cells of a = r₁/r₃ and c = r₂/r₃ (the liftable family r_i ∼ B). The arguments are then exactly the
  cyclic triple (r₁/r₃, r₂/r₁, r₃/r₂).
- The constraint |m₁v₁ + m₂v₂ + m₃| ≲ 1/N becomes |m₁r₁ + m₂r₂ + m₃r₃|/r₃ ≲ 2/N. The left side lies in (1/r₃)ℤ, so for B < N/4 it
  forces **exact** vanishing.
- So, with ŵ₂(0) > 0 the cell weight:
  > **w(r₁, r₂, r₃) = #{m ∈ ℤ³ : |m₁| ∈ [M₁, 2M₁), |m₂|, |m₃| ∈ [M, 2M), m₁r₁ + m₂r₂ + m₃r₃ = 0}.**
- GM's Remark examples are the special lattices inside this count (m₁ = d with d | s, etc.).

**Exact decomposition (PROVED).** Fix r₁. Additive characters mod r₁, plus a smooth cutoff for |m₁| ∈ [M₁, 2M₁) expanded in
e(ξ(m₂r₂ + m₃r₃)/(r₁M₁)), give
  w(r₁, r₂, r₃) = ∫ψ̂(ξ) (1/r₁) Σ_{h mod r₁} φ_{h,ξ}(r₂) φ′_{h,ξ}(r₃) dξ,  with φ_{h,ξ}(r₂) = Σ_{|m₂|∼M} e(m₂r₂(h + ξ/M₁)/r₁).
So w **is** a sum of products, but of ≍ r₁ ≍ B products, not N^{o(1)}. **T-C4 as stated in §2.1 P3 (≤ N^{o(1)} product weights)
is FALSE.**

COMPUTED evidence (tc4_weight.out 9e292326; exact integer counts, exact rank over ℚ by sympy, SVD with numpy on 1 thread):

| B | M | exact rank of W_{r₁}(r₂, r₃) | effective rank (‖·‖_*²/‖·‖_F²) | Frobenius share in top ⌈log B⌉ | mean weight |
|---|---|---|---|---|---|
| 8 | 2 | 6 | 4.7 | 0.77 | 0.38 |
| 16 | 3 | 14 | 10.5 | 0.52 | 0.23 |
| 24 | 4 | **24 = B** | 15.9 | 0.49 | 0.33 |
| 32 | 5 | **32 = B** | 18.3 | 0.54 | 0.51 |
| 48 | 6 | **48 = B** | 27.7 | 0.48 | 0.38 |

Full rank and effective rank ≈ 0.58B: there is no low-rank (few-product) structure, at least at these sizes.

**What the exact decomposition does give: the weak T-C4 (PROVED at exponent level).**
- **h = 0 part (the lattice-volume main term ≈ M²/B, a smooth product).** C1 applies with constant weights. It gains B^{1/6} over the
  |R|-functional value, as in §2.1 P3.
- **h ≠ 0 parts.** φ_h is large only on S_h = {r₂ : ‖hr₂/r₁‖ ≤ 1/M}, of size ≍ B/M, with |φ_h| ≤ M. A sparse version of C1
  applies: Σ_𝒲|P_α|² ≤ |𝒲|^{2/3}(T·max|α|⁶·|supp α|³)^{1/3}B^{o(1)}, from Σ|c_m|² ≤ max|α|⁶·#{r₁r₂r₃ = r₁′r₂′r₃′ in S⁶} ≤ max|α|⁶|S|³B^{o(1)}.
  - Each h contributes ≤ A²|𝒲|^{2/3}T^{1/3}MB/r₁.
  - Summed over B values of h: A²|𝒲|^{2/3}T^{1/3}MB.
  - Against the |R|-value M²B·A³ (per r₁, A = A_E), the ratio is |𝒲|^{2/3}T^{1/3}/(MA_E) = **B^{5/6}/M**.
- **Net.** The phased Farey part is ≤ max(B^{−1/6}, B^{5/6}M^{−1}) × the |R|-functional value.
  - The h ≠ 0 part gains iff M > B^{5/6}.
  - It beats the energy excess iff t > (11 − 10s)/3 at MVT size, or t < 9s/5 at target size. Both conditions lie outside the window
    on all of s ∈ [σ₂, 9/13]. **Telperion-certified** (telperion_tc4.txt 5fec291b):
    - TC4a: (11 − 10s)/3 − t ≥ 6899/151437 > 0 for t ≤ τ₀*;
    - TC4b: τ_fail(s) − 9s/5 ≥ 5123/106730 > 0.
- **Outcome: T-C4 FAILS (located, PROVED + certified).** The main (equidistributed) part of the Farey multiplicity weight gains
  B^{1/6}. The arithmetic part, the h ≠ 0 characters, is what breaks it. Equivalently, it is the lattice-point error that lives on
  r with short vectors m of small height and m·r = 0, i.e. on **additive-relation lines** r₃ = −(m₁r₁ + m₂r₂)/m₃, a "diagonal",
  not product, structure. That error costs B^{5/6}/M, and in the window M < B^{5/6}. At (9/13, 17/13) the miss is N^{1/78}:
  M = N^{24/78} against B^{5/6} = N^{25/78}. These lines are GM's affine closure itself (Remark p. 30), so the cut norm cannot see
  them. Level 2, summing the h-characters with their phases, just resums to w: circular (the same identity as §2.1 P1).
- **What stays proved:** C1 (and C2/C3) as lemmas; the weak T-C4 above; the exact weight formula.
- **What is withdrawn:** the conditional claim of §2.1 P3 / §0 item 5 that a phased energy term removes the Farey excess for
  s > 11/16. It rested on T-C4, which is now FALSE as stated. The weak version does not suffice in the window. §2.1 P3's
  outcome is downgraded from PARTIAL (OPEN) to **FAILS (located)**.

## 17. Final summary: one table for the whole memo (obstruction | workaround | outcome | next), and the consolidated Telperion layer

(Moved here from §16.7/16.8 at the lead's request; T-C4 itself is done in §16.6.)

### 17.0 Final table

| obstruction | workaround(s) attempted | final outcome | next (if any) |
|---|---|---|---|
| O19a phase-keeping | P1 m-phases (un-Poisson); P2 Lemma C1 (Farey cut norm); P3 phased energy term via T-C4; P4 height-N phases | P1 FAILS (identity). **P2 WORKS (lemma, PROVED).** P3 **FAILS** (T-C4 false as stated; the weak form misses by B^{5/6}/M; certified TC4a/b). P4 FAILS (= MVT) | none on the record |
| O19b D-dependent | D1 J-floor; D2 anti-flatness; D3 test vector; D4 route B (ζ's own data) | **D1 PROVED negative (Lemma A1)**; D2 FAILS (Lemma A2); D3 FAILS (scaling lost); D4 PARTIAL: exact reduction, closed below σ = 3/4 for the DFP class | the Lindelöf-type ζ input (= PAR-1 H3 in kind, §16.5) |
| O19c non-r = 3 | general r; mixed trace; two-scale r = 3 | general r FAILS (r = 3 optimal, PROVED); mixed FAILS; two-scale = C1 | — |
| O19d unaligned Farey | phase-matrix classification; PSD | coboundary configurations EXCLUDED (C2, PROVED); pseudorandom ones survive (C3); PSD constants only | — |
| O6 affine excess | A-1 … A-8 | A-1–A-7 FAIL (PROVED); A-8 = route B: PARTIAL, closed below 3/4 for the DFP class | — |
| O7 energy excess | phased energy term (P3) | **FAILS** (§16.6) | — |
| O8, O9, O10 | P3; phased bilinear input; subdivision | O8 stands; O9 PARTIAL → FAILS with P3; O10 FAILS (PROVED) | — |
| O11–O14 sieves / moments / P_B | cubic large sieve (C1), bilinear completion | WORK as lemmas (coboundary case); no S3 gain (P3 fails) | — |
| O15, O16, O17 | amplify in B; divisor weights (now T-C4); ζ's Atkinson dual | FAILS; FAILS (§16.6); PARTIAL → closed below 3/4 | — |
| O18 = O19d | — | as O19d | — |
| O20, O29 no method | C1; route B | C1 a lemma only; route B a reduction only | — |
| O21 moments of D^k | ζ-structured M₆ | needs θ < 5/34 at 9/13; best known θ = 7/30 (DFP, unrefereed) | — |
| O22 soft tools | C2 | WORKS (coboundary case) | — |
| O23 Kronecker scale | multiplicative semigroup via P³ | WORKS (C1's mechanism) | — |
| O2–O5 Meyer/BSG/PFR/relative density | higher energies E_k; dual (frequency-side) quasicrystal | FAILS: E_k ≤ \|W\|^{2k−4}E (PROVED); the dual view = C1 | — |
| O24 Cor. 43 sufficiency | Lemma 39 route | WORKS as a bypass | — |
| O25 M0 tests | cut-norm statistic κ_B | designed, not run (B ≤ 10 at feasible N) | only at N ≳ 10⁵ |
| O26 M0b constant | chirp superposition | FAILS (Bessel cap; COMPUTED) | — |
| O27 CORE (W) | — | untouched; no workaround feeds RH or Λ | — |
| O28 unwitnessed | chirps; coboundary Farey | both excluded as witnesses | — |
| O1 no candidate | route B | no candidate; route B is a reduction with one missing ζ-structural input | — |
| route B, DFP class (§14–16) | (b) term location; (c) D_η target; B-1 … B-5; B-4; NB-1, NB-2, hybrid; HM-d | (b) WORKS (e₃/Υ, and the τ-range is empty iff a < 1/10). (c), B-1–B-5, B-4, NB-1, hybrid, HM-d FAIL. NB-2 FAILS but locates the coprime core. **Closure TC1/TC2 certified** | none on the record |

**Net result of the memo.**
- No candidate, no A(σ) change, nothing RH-facing.
- PROVED and new on the record: Lemma A1 (J-floor), Lemma A2, Lemma C1/C2/C3 (Farey cut-norm), Lemma E (energy hierarchy), the
  general-r flat count, the route-B reduction with α(σ) and θ*(σ), the DFP-class closure below σ = 3/4 (TC1/TC2), the coprime-core
  localisation (NB-2), the exact Farey multiplicity weight and the failure of T-C4 (TC4a/b).
- One literature finding: DFP 2610.01035 (unrefereed). bb should read it at source.

### 17.1 Telperion statement layer, consolidated (TC1, TC2, T2–T9, TC4a/b, and the C1 statement)

All of these come from `prove`/`hunt` in [Telperion checkout] (pure Python; Lean text emitted, **never built**; no
lean/lake started; no files written in the worktree, checked with `find -newer` after every batch). Nothing ran in [Telperion checkout].
The symbols are nonnegative reparametrisations; the generating scripts are in P4/out/.

| id | statement (meaning) | Lean theorem (as emitted) | file (md5) |
|---|---|---|---|
| T5 | affine excess > 2995/42692 on the M1 window | `p4_t5_affine_inf (q r : ℝ) (hq : 0 ≤ q) (hr : 0 ≤ r) : 0 ≤ (544398650224*q + 28726429779*r + 1064843096746*q*r + 27903580887*r^2 + 520444446522*q*r^2) / (165773036*(6568+6279*r)*(1+r))` | telperion_runs.txt (f4d4525e) |
| T3 | Ivić 8.2 threshold h(k, ℓ) > 5/68 for every exponent pair | `p4_t3_ivic_h (p r : ℝ) … : 0 ≤ (14 + 48*p + 19*r + 48*p*r) / (68*(4+4*p+3*r+4*p*r))` | same |
| T8 | α(σ) ≤ 1/8 on [1/2, 4/5] | `p4_t8_alpha_le_1_8 (r : ℝ) … : 0 ≤ (5*r) / (8*(4+5*r))` | same |
| T6 | cut-norm gain ≥ energy excess at MVT size on [11/16, 9/13] (superseded in use by §16.6, but the inequality stands) | `p4_t6_cutnorm_beats_energy (r : ℝ) … : 0 ≤ r / (39*(1+r))` | same |
| T2 | the k = 4 height lemma is unusable on the window | `p4_t2_k4_infeasible (p q : ℝ) … : 0 ≤ (8*p + q) / 4` | same |
| T9 | DFP's θ = 7/30 misses θ* = 2α(σ) for σ ≤ 29/37 | `p4_t9_dfp_short (r : ℝ) … : 0 ≤ (259*r) / (30*(30+37*r))` | same |
| H1 | (hunt) 16s − 11 < 0 at s = σ₂: exact witness −57/3883 | DISPROOF, r = 0 | telperion_hunt_T6neg.txt |
| TC1 | DFP-class sketch refutes nothing for a ≤ 1/10 (σ ≤ 3/4), any k ≥ 2, any w ≥ 0 | `p4_tc1_no_refutation_below_a_1_10 (p q r : ℝ) … : 0 ≤ (3 + 3*p + 3*q + 3*p*q + p*r + 3*q*r + 3*p*q*r) / (6*(2+p)*(1+r))` | telperion_closure.txt (0941d864) |
| TC2 | even with square-root m-cancellation, nothing for a ≤ 1/12 (σ ≤ 5/7) | `p4_tc2_msum_no_refutation_below_a_1_12 (p q r : ℝ) … : 0 ≤ (4 + 4*p + 4*q + r + 4*p*q + 2*p*r + 2*p*q*r) / (8*(2+p)*(1+q)*(1+r))` | same |
| TC4a | T-C4's h ≠ 0 part never beats the energy excess at MVT size on the window | `p4_tc4a_offpart_mvt (q r : ℝ) … : 0 ≤ (6899 + 151437*q + 9789*r + 151437*q*r) / (151437*(1+r))` | telperion_tc4.txt (5fec291b) |
| TC4b | same at target size (needs t < 9s/5 < τ_fail) | `p4_tc4b_offpart_target (r : ℝ) … : 0 ≤ (79570436 + 203252387*r + 122930262*r^2) / (252395*(6568+6279*r)*(1+r))` | same |

**Lemmas ready to formalise, for the lead (statements only, as in §11).**
- `addEnergy_le_pow_mul` (Lemma E, exact over ℤ).
- `sq_integral_le_measure_mul` (the Cauchy–Schwarz core of Lemma A1).

**Not ready (needs a discrete Dirichlet-polynomial mean value theorem in Lean).**
- **Lemma C1** (§2.1 P2) and its sparse variant (§16.6). Statement shape for the lead (B^{o(1)} made explicit as C ε·B^ε):
  `theorem farey_cutnorm : ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ (W : Finset ℝ) (T : ℝ) (B : ℕ) (α β : ℕ → ℂ),
     (∀ t ∈ W, 0 ≤ t ∧ t ≤ T) → (∀ t ∈ W, ∀ t' ∈ W, t ≠ t' → 1 ≤ |t - t'|) → 8 * (B:ℝ)^3 ≤ T →
     (∀ r, ‖α r‖ ≤ 1) → (∀ s, ‖β s‖ ≤ 1) →
     ‖∑ r in Finset.Ioc B (2*B), ∑ s in Finset.Ioc B (2*B), (starRingEnd ℂ) (α r) * β s * ∑ t in W, Complex.exp (Complex.I * t * Real.log ((r:ℝ)/s))‖
       ≤ C * (B:ℝ)^ε * (W.card:ℝ)^((2:ℝ)/3) * T^((1:ℝ)/3) * B`
  (C depends only on ε, uniformly in W, T, B, α, β, as bb required; the proof needs the discrete mean value theorem for Dirichlet
  polynomials at 1-separated points, not in Mathlib to my knowledge.)
  Sparse variant: replace `B` on the right by `(max |α|)^2 · |supp α|` (and similarly for β), from Σ|c_m|² ≤ max|α|⁶·|supp α|³·B^{o(1)}.
- The exact weight identity of §16.6 is elementary (a lattice count plus additive characters) and could be stated over ℤ:
  `w r₁ r₂ r₃ = (1/r₁) * ∑ h in range r₁, ∑ m₂ m₃ ∈ box, e(h*(m₂*r₂+m₃*r₃)/r₁) * [m₁-cutoff]`. Formalisation is optional; it is
  not load-bearing for any positive claim.

**Final status.** MQ-1 repair (P4): no candidate. Route B is closed for the DFP class below σ = 3/4. T-C4 FAILS. The open
door is one ζ-structural Lindelöf-type input, which is PAR-1's H3 in kind. **conjecture1_proved = False.** For bb review.
