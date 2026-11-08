# ORTH-2: a second orthogonal assault on the sign source (round plan, v1.1, 2026-11-05; §3 after bb REVIEW_ORTH2_KT 4d58a781 O-1, O-2; v1 kept as PLAN_v1_2caa4717.md)

The lead's plan, on the user's word ("Launch another creative orthogonal assault at the wall", given after ORTH-1, which the user
holds open). The kill test KT-ORTH2 (§3) is IN FORCE: bb PASS (REVIEW_ORTH2_KT 9e8a1daf), approved by the user 2026-11-05. conjecture1_proved = False. Nothing here is progress on RH.

## 0. The lessons that set the direction

**CORE v18.4 (Derived sign lost).** Every sign on record that is derived from the primes is lost in one of two ways:
- (i) multiplicativity makes it weight-blind;
- (ii) the completion destroys it.

bb's W-2 sharpened (ii): for Suzuki's kernel K_θ, the Γ(s/2+1)-part alone stays positive (bb CERTIFIED at 3/5, 13/20 and 1). The
sign is lost through the POLE factor exp(−2θ/(s−1)), i.e. through ζ's pole at s = 1.

**ORTH-1 (held open).** Its findings:
- the product-formula defect is linear in the closed classes;
- LSV convexity is state-type;
- non-torsion heights carry their own primes.

So this round attacks at three places the record has not tried:
- **(A) The pole itself.** Is the loss at the pole forced, or can a K1-fixed treatment of the pole keep a sign that still carries
  ζ's zeros?
- **(B) Deligne's Weil I mechanism.** In the function-field case the sign comes from real coefficients, then Rankin squaring
  (non-negative coefficients), then Landau's first real singularity, then tensor powers k → ∞. Is there an analogue over Spec ℤ
  whose limit constrains Re ρ?
- **(C) ORTH-1 defect's open class O1.** Non-Galois-invariant archimedean weights on ℚ^ab: Theorem L's case (iii) beyond D-fam.

## 1. Tracks (Fable agents; RULES.md binds; at most 3 concurrent; each reports once)

- **pole (FULL track).** Lead file pole/PREREG_LEAD.md.
- **tensor (one-memo gate).** Lead file tensor/PREREG_LEAD.md.
- **qab (one-memo gate).** Lead file qab/PREREG_LEAD.md.

## 2. Common requirements

These are as in ORTH-1 (orth1/PLAN.md 3952943d §2), plus the RULES.md lessons:
- the first test must be one a successful source would pass;
- PREREG is checked by mtime;
- keep pre-edit copies;
- say which of (Derived sign lost) (i)/(ii) the construction avoids, and why.

## 3. Kill test KT-ORTH2 (IN FORCE)

KT-ORTH2 = KT-ORTH1 v2 (orth1/PLAN.md 3952943d §3, items 0–8, both early stops, bb PASS 10c73308), applied verbatim, with three
additions:
- **Item 4′.** The memo also discharges (Derived sign lost) (CORE v18.4). It must PROVE which of (i)/(ii) the construction avoids,
  or record that it does not. "Survives the completion" means both the pole factor and the archimedean factor.
- **Item 6′.** (a) Any construction meeting the track's goal passes the PREREG test, so the test's failure may close a class;
  (b) the PREREG names a control that fails the test. A test passed by every candidate decides nothing; a closure condition that a
  successful source would meet closes nothing (ORTH-1 lesson, bb G-6; wording bb O-1). A construction whose sign is for a form other
  than R or a ζ-indexed object records "out of scope" for item 4′, not "avoids (i)/(ii)".
- qab scoring (bb nit): "controls R" counts as success only as R ≥ c·Q (or R − Q ≥ 0) with Q ≥ 0 PROVED.
- **Item 6″.** Pre-registration timing is checked by file mtime AND by the PREREG md5, which each track sends to the lead before
  its first deciding run (the lead logs it with a timestamp). Hypotheses or tests written after the reasoning they decide close
  nothing (ORTH-1 stab and heightpos K/D/M/Z/B precedent).

Calibration addition (bb O-2): the full closure-rule zoo, INCLUDING BDR-deletion / Beurling systems (Euler product, Λ ≥ 0, possibly
RH-false). Any construction whose positivity uses only λ ≥ 0 plus a Γ-part positivity must say how it fails there.
Gate default: NO.

## 4. Resources and stop rule

- **Theory first.** Arb numerics with at most 4 workers per track; about 20 CPU-h for the round.
- **Agents.** At most 3 concurrent, all on Fable (the user's choice).
- **Disk guard.** Free disk is 41 GB (96% used). No Lean in this round; no output file over 50 MB; stop and report if free disk
  falls below 40 GB (the user's threshold, 2026-11-05).
- **At a NO close.** The lead reports and proposes the record entries for the user's word. It does not launch another sweep unless
  the user asks.
