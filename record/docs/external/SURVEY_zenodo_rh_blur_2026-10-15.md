# Survey of two Zenodo communities (lead, session e4, 2026-10-15)

**Published copy, reworded for publication (2026-11-08; the auditor's ruling on the user's "Yes" of 2026-11-08 19:29:36Z for the external-claims audits):** statements that
characterised named people or their output are restated about the records and record sets. Bibliographic record ids and
titles are kept. The mathematical readings are unchanged.

Read: metadata of all records (API), full text of 3 papers (the PRH BP2 note; PIHR-RH LIII and LIV), abstracts
of ~10 more. Not read: 107 restricted PRH records. All AI reading. conjecture1_proved = False.

## 1. zenodo.org/communities/rh ("Riemann Hypotheses RH")
- 54 records, all in one numbered series, all dated 2026-08-23 to 2026-09-24 (54 records in 33 days): the series
  "PIHR-RH I … LIV" (Prime Integrator–Holonomy Recursion). All open access. No AI/LLM disclosure in any abstract
  (an earlier substring count of "AI" was a false hit on "contains" etc.).
- Self-description evolves from "proof programme, not claiming a proof" (I, 08-23) to "candidate proof" (LI–LIII,
  09-21..23, "referee-corrected", "end-to-end"), to "precise conditional reduction" (LIV, 09-24).
- **Core of LIV (read in full).** State: D(T) = Σ_{n≤e^T} Λ(n)/n − T → γ; E = γ − D; J(T) = ∫_0^T E(t)e^{t/2}dt.
  - Thm 1.1: J(T) ≥ −e^{o(T)} ⇒ RH, via the exact Laplace transform of J (contains −ζ'/ζ) and Landau's theorem on
    one-signed Laplace integrals (their §11). CORRECT and CLASSICAL: a one-sided x^{1/2+ε}-type bound on a weighted
    prime remainder excludes zeros right of 1/2+ε (Landau); the FE gives the rest.
  - Thm 1.2: the one-sided bound follows from "coefficientwise finite transfer estimates" (§6.5–6.9), a
    terminal-prime partition, a finite-tree energy identity, and Gaussian localisation. These are UNPROVED
    hypotheses, stated as such. The paper states that the RH implication is conditional on them.
- **Our reading.** The unproved step is a LOWER bound on a prime-sum remainder: exactly the lower-bound wall of
  WALL-2/3 (F1's (W); KT19–KT23). The mechanism described (finite Euler recursion, Möbius–von Mangoldt collapse,
  positivity of pieces, Haar energy, Gaussian localisation) uses the Euler product, positivity and growth. Calibration
  question (KT27, TW-list blindness): ζ_TW (under RH) has an Euler product over the ordinary primes with positive
  Λ-weights, (R), density, θ < 1/2, and a zero at 0.85 + 14.13i, so J_TW(T) has an e^{0.35T} oscillation and the
  one-sided bound FAILS for it. Any proof of (2.14) must therefore use something TW lacks: integer Λ-weights
  (multiples of log p), the FE, or ζ-strength (F). LIV mentions the FE only in the Landau endpoint (zeros ↦ 1−ρ),
  not in the mechanism. Where integrality enters the "finite transfer estimates" is the question to put to the
  series. Also KT20 (self-normalisation): the "transfer estimates" must not be equivalent to a zero-free region.
- Verdict: a correct classical reduction (Landau) plus an unproved attempt at the hard half, across 54 records. The
  later versions ("referee-corrected" every 1–2 days) add nothing checkable beyond Thm 1.1.

## 2. zenodo.org/communities/helson-blur-space (the "Helson–Blur / PRH" programme)
- 120 records in one numbered programme, 2025-09 to 2026-08. 107 RESTRICTED, 13 open. Numbered series
  PRH | {Main, Observ, Path, Aux, Inter, Educ, Essay, CS}. Scope: RH (Main 1.x), but also Collatz, Fermat, 3SAT,
  Poincaré 3D, Navier–Stokes, three-body, gravity/quanta, Church–Turing, chess fairness, "Theory of Everything",
  all via "blur".
- **The RH line, from abstracts (restricted bodies not read):**
  - Main 1.8 (2025-09): Gaussian explicit formula; "complete monotonicity criterion equivalent to RH" (plausible,
    classical-type: RH ⇔ CM of a heat-moment sequence). Restatement (ii).
  - Main 1.7 (2026-05): "honest conditional" Gaussian-blurred Montgomery law for a constructed Helson family, under
    a "finite-window agreement input FWZ⁺". Conditional.
  - Aux 4.8 (2025-09): "Assuming RH as obtained in the platform, Λ ≤ 0 … Λ = 0." So the platform treats RH as
    OBTAINED internally. Aux 4.4 similar ("BP2 ⇒ Hilbert–Pólya program").
  - "A Three-Semester Verification Program for the Helson–Blur Proof Architecture" (2026-05, restricted): states
    the architecture: Helson zetas as controllable Euler deformations; logarithmic Rouché guards transfer zero
    counts; blur converts phase data to detector data; four-flow budgets; Gevrey cutoffs; BP2 promotes the blurred
    phase to a Herglotz/Weyl datum; a one-pair removal test for simplicity.
  - Educ 1.9 (BP2 note, OPEN, read in full earlier): correct, modest, didactic; BP2 ⇔ positivity for fixed data;
    nontrivial only for varying families. No RH claim in that note.
- **Our reading of the architecture (inference from abstracts; the load-bearing papers are restricted).**
  - "Helson zetas supply controllable Euler deformations" = Euler products with free phases, i.e. the Beurling /
    twist territory of WALL-3/5. Our calibration says Euler-product deformations with positivity, (R), density and
    θ < 1/2 do NOT force zeros onto the line (TW under RH; BDR-deletion under QRH(0.6); N8/ζ_A unconditionally).
  - "Logarithmic Rouché guards transfer zero counts" from the deformation to ζ requires the deformation to be close
    to ζ on discs containing the zeros: finite-window agreement. That is F1's recurrence/(W) territory (Bagchi);
    its asymptotic, all-heights form is RH-equivalent (KT19). "FWZ⁺" looks like precisely this input.
  - BP2 is the Herglotz gate; by the BP2 note's own Prop 2.1 a fixed off-line zero cannot be blurred away, so for ζ
    the gate is positivity ⇔ RH. The burden sits in FWZ⁺ / the Rouché transfer. Category (ii) unless FWZ⁺ is
    proved by a new input; we cannot see the proof.
- Verdict: an extensive, mostly closed programme that internally regards RH as obtained; the one open technical
  note we could read is correct and claims nothing. Whether the restricted core proves FWZ⁺, and with what input,
  is unverifiable from outside.

## Common pattern (both communities)
Serial numbering and a conditional-on-a-named-step architecture where the named step is the
lower bound / finite-window agreement that our rounds locate as the wall. Neither shows the calibration step
(running the mechanism on a fake with an off-line zero), which is the cheapest test of either.

## 3. Zenodo search: keyword "Riemann Hypothesis", software + dataset, 2025–2026 (147 records; all.json in external/zenodo_rh_data/)
- 71 software, 76 datasets, 147 distinct concepts. The set has heavy tails: six record series (19, 14, 13, 9, 5 and 4
  records) account for a large share, and most of their records claim resolutions of RH or of other open problems (one
  series, "Opera Numerorum", claims Lean 4 unconditional proofs of GRH/RH/BSD with "0 sorry, 0 axiom"). About 70% of
  the set is of this kind.
- **Directly useful to our work (data/certificates to cross-check):**
  - 21910255, "Certified census of Davenport–Heilbronn zeros to height 20,000": 1,233 off-line pairs, winding
    certificates, closure below 1,000 (848 on + 56 off = 904 = RvM count), matched control via L(s, χ). Our certified DH
    inventory stops at T = 300 and float lists at 2,000. Cross-check against Q3/Q4 (84 pairs ≤ 2000) and extend the
    moiré/Turing statistics 10×. Also claims "integer moments are structurally blind to the violation": Q3's β-blindness.
  - 23356078 (2026-10-14), rational certificate + checker for the QRH boundary 0.874957020 built on OpenAI's 7/8
    and Liu arXiv:2610.12234: the same constant as our Liu replay (Λ ≤ 0.2811857). Compare their terminal inequality
    with ours; possible independent confirmation of the rational algebra.
  - 20629770, independent replication of Connes–Consani–Moscovici "Zeta Spectral Triples": first zero to 54
    digits from a 121×121 truncated Weil form with primes ≤ 14. Relevant to WALL-6 (Weil positivity/quasicrystal).
  - 21898513, Nyman–Beurling Gram matrix: exact diagonal law, fixed-index asymptotic, d_N for N ≤ 500 within
    0.08% of Bettin–Conrey–Farmer. Relevant to our Báez-Duarte/NB work (PR #740 fix).
  - 22871384, Weil positivity on a fixed window (−77/64, 77/64) via a cellwise Schur certificate: relevant to the
    Hodge engine; no files attached (restricted).
  - 21958630, conductor-21 L-function certified zeros, 9 MB deposit with SHA256SUMS and
    verify_deposit.py: a GRH calibration object for Q3's λ-fit.
  - 21936544, Volterra reductions for a Weyl-positive phase kernel; the record states: ("original application refuted as
    stated; no proof claimed"), with Lean sources and fail-closed audits. Methodologically close to ours.
  - 21774716, smallest singular value of a sparse Mertens matrix: a two-sided singular-value criterion ⇔ RH.
- **Claimed machine-verified proofs/architectures (Lean 4), auditable mechanically:** the "Opera Numerorum" records (multiple;
  "unconditional GRH for L(s, f_143a1)", "#print axioms = standard three"), "The Cathedral" (one axiom ⇔ RH;
  user asked for a look; audit running), the SIDE-kernel record (the record states: "Route 3 premise is RH restated"), a Bost–Connes record
  (the record states: "TRANSPARENT CONDITIONAL on a gate equivalent to RH"), Sigma-Boundary (σ-monotonicity of log|ξ| on a
  finite box τ ≤ 10.5: finite, fine), FLUXMath, TI Sigma, dyadic geometry, Euclid's
  path (the record states one quarantined axiom, one sorry, and no Millennium claim).
  - Pattern: the records that state a conditional result say "conditional on a gate equivalent to RH"; the proof claims ("Opera Numerorum") need `#print axioms`
    on the actual headline plus a check that the proved predicate IS RH over Mathlib's riemannZeta. That is a cheap
    AXLE-style audit per package.
- **Insight for us:** (i) the DH census at 21910255 is the single most useful artefact: a 10× extension of our DH data with
  certificates. (ii) The packages that state their result as conditional all terminate at the same gate (NB distance / Weil positivity /
  Li) and say so: our map of the wall is consistent with every such formalisation in the set. (iii) None of the records runs the
  calibration test on a fake; the census's control via L(s,χ) is the nearest thing.
