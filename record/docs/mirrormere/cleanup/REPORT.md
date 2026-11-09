# MIRRORMERE cleanup: MM_speiser_box_probe kernel-checked (2026-10-17)

conjecture1_proved = False. Nothing here proves, advances, or bears on RH.

Author: agent mm-cleanup-2 (lead session e4). Filed by the lead, because the harness blocks report files written by subagents.
The lead re-ran the axiom guard independently and diffed the statement against the registry; see "Lead's checks" at the end.

Branch mirrormere/cleanup-2026-10-15 in [Arda checkout], local only, never pushed. Three commits on top of main 7e8b70fbc:
d2bbff1cc (Core + lakefile), 1b4bfa7a3 (generator + generated Box), 427c0a93d (axiom guard). Working tree clean.

## 1. Exact statement and checks

telperion/examples/zeta_reflection/lean/SpeiserDerivBox.lean:288-290, outside every namespace/section:

    theorem speiser_box_probe :
        ∀ s : ℂ, 1 / 4 ≤ s.re → s.re ≤ 3 / 8 → 6 ≤ s.im → s.im ≤ 10 →
          deriv riemannZeta s ≠ 0

Byte-identical to telperion/missions/mirrormere/lean/Statements/MM_speiser_box_probe.lean:9-11 (modulo the registry's `by sorry`).
`#check @riemannZeta` under pp.fullNames gives the root Mathlib `riemannZeta : ℂ → ℂ`; no `riemannZeta` is defined on the island.
The only option set is `maxHeartbeats 4000000` on `cell_deriv_ne_zero`, which is an elaboration budget, not a trust seam.

## 2. Route

Eight closed discs, centres 5/16 + i·tc for tc = 25/4 … 39/4, radius r = 13/50 (row half-diagonal √17/16 < 13/50, `dist_le_of_row`).
For each disc, the existing off-line EM evaluator `ArbEcon.Off.runO` (N = 10, 11 accumulators, two `decide +kernel` chunks) produces a
model polynomial M(h) with exact Gaussian-rational coefficients. SpeiserDerivCore supplies the exact correction-factor expansion
`emCorr_expand` (J = 7), the Taylor model `model_err` (p = 10) and the EM remainder `em_remainder_region0` (K = 3). One Boolean
`checkD` (`decide +kernel`) certifies sup over |z − c| ≤ r + ρ of |ζ(z) − M(z − c)| ≤ Fρ (F = 1/100, ρ = 1/20), and |M'(h)| > F on
|h| ≤ r. Then `cell_deriv_ne_zero` applies Mathlib's Cauchy estimate to get |ζ'(s) − M'(s − c)| ≤ F, hence ζ'(s) ≠ 0.
Margins per disc run from 0.160 to 0.277.

Negative controls (`decide +kernel`, `= false`): F = 1e-9 on all 8 discs (`check*_neg`), and a forged accumulator centre on disc 0
that cancels M'(0) (`check0_corrupt`). The Python mirror asserts the same before emitting. `gen_speiser_box.py --check` reports
"no drift" (byte-identical regeneration).

## 3. Axioms

`lake env lean AxiomGuardSpeiserDeriv.lean` prints 11 lines, all `[propext, Classical.choice, Quot.sound]`: emCorr_expand,
model_err, em_remainder_region0, derivTest_sound, cell_deriv_ne_zero, check0, check0_neg, check0_corrupt, disc0, disc7,
speiser_box_probe. There is no sorry, axiom, native_decide or unsafe in the new files, and no emoji.

## 4. Build cost (`ARDA_LEAN_SLOTS=1 leanlock lake build <lib>`, `/usr/bin/time -l`)

| target | wall | user / sys | peak RSS | note |
|---|---|---|---|---|
| SpeiserDerivCore | 22.11 s | 13.06 / 6.00 | 3.20 GB | 3222 upstream jobs replayed; module itself 16 s |
| SpeiserDerivBox (attempt 1) | 18.76 s | 7.60 / 8.19 | 3.56 GB | FAILED: 7 type mismatches in the assembly; all 43 `decide +kernel` had passed |
| SpeiserDerivBox (after fix) | 18.03 s | 8.21 / 7.83 | 3.64 GB | module 15 s; 20 linter warnings, 0 errors |
| AxiomGuardSpeiserDeriv | 3.50 s | 2.28 / 2.27 | 2.88 GB | module 1.6 s |

Disk had 129 GB free before every build (floor 40 GB). The kernel load is small because the evaluator runs only N = 10 terms at
t ≤ 10; nothing here is a heavy certificate.

The one fix was in the generator, not the generated file. For each row split it emitted `exact disc_i s (dist_le_of_row s tc h1 h2
(by linarith) g_i)` with `g_i : s.im ≤ 13/2`, where `dist_le_of_row` expects `s.im ≤ 25/4 + 1/4` (a syntactic mismatch, rows 0-6).
That argument is now `(by linarith)` too, and the deprecated `push_neg at g_i` became `rw [not_le] at g_i`. The regenerated file
differs from the previous one in exactly those 14 lines.

## 5. What it is NOT

- **Not the Speiser wall.** Speiser (1935): ζ' zero-free on the whole open strip 0 < Re s < 1/2 is equivalent to RH. One closed box,
  or any finite union of boxes, decides nothing.
- **Nothing about zeros of ζ.** The theorem is about deriv riemannZeta only. No zero of ζ is located, counted or excluded.
- **Not a winding certificate, and not N1 / N2.** The node's 2026-09-20 conditional artifact (examples/speiser_box_probe, theorem
  speiser_box_probe_of_numeric, with obligations N1 |ζ''| ≤ 3/10 on the box and N2 eight grid floors |ζ'| ≥ 1/10) is untouched.
  The new route does not discharge N1 or N2 and does not use that island. The registry node's [proof].artifact still points at the
  conditional artifact (PROPOSED.md §1).
- **Not granted, not audited.** No read-back of this artifact exists; the 2026-09-16 read-back is of the statement. No registry
  field was changed.
- **Trust seams, named.** The proof rests on already-governed zeta_reflection island lemmas (EMOff.em_zeta_orderK_enclosure_odd_ext,
  chunkO_sound / initO_sound, OrderK.valid64, CK_le, OrderK.betaN_spec) and Mathlib. Those were not re-audited; the axiom print shows
  they introduce no axiom or sorry.

## 6. Satake / window_tenth linking status

Not linked in any registry file, by design. The node schema has no cross-reference field, and depends_on means logical dependency;
none of the three nodes depends on another. A doc-level link is proposed in PROPOSED.md §5.

- MM_satake_degree_two_rejects_delta: draft. Island artifact quasicrystal/lean/SatakeDegreeTwo.lean + AxiomGuardQC.lean exist. The
  2026-09-20 blind read-back's seven findings are still open, notably (5), the axiom claim "probably wrong as stated", and "NOT
  SETTLED WITHOUT A BUILD". Not built here.
- MM_weil_positivity_window_tenth: draft. [proof] artifact rvm_bridge/lean/E6Bridge34.lean exists; statement regenerated 2026-09-24
  (import fix, text byte-identical); no grant. Not built here.

## 7. September AxiomGuardLiPositivity CI floor (report only, not fixed)

.github/workflows/telperion-lean-e2e.yml lines 481-485 (job li-positivity-compiles) fail only when n < 146. The comment above says
"163 anchors as of 2026-09-20" (floor added in ba668fce0, 2026-09-20). telperion/examples/li_positivity/lean/AxiomGuardLiPositivity.lean
now has 264 `#print axioms` anchors (last touched 8a396a2f0, 2026-09-22). A guard that silently lost up to 118 anchors (45%) would
still pass. The fix is to raise the floor toward 264 or compute it from the file; left for the lead.

## 8. Housekeeping notes

- The agent ran as root. Build artefacts under zeta_reflection/lean/.lake/build were chowned back to [owner]:staff. 28 git
  objects/refs from the three commits under [the shared Arda checkout]/.git are still root-owned (lead's count, 2026-10-17); the chown was denied
  as a shared resource. Fix with `sudo chown -R [owner]:staff [the shared Arda checkout]/.git`, or let the ownership hook handle it.
- The branch is 6 commits behind origin/main (#751, the sharper RS C0). Both sides append [[lean_lib]] blocks at the tail of the
  same lakefile.toml, so a rebase hits one trivial keep-both conflict there. There is no other overlap under zeta_reflection/.
- **CI (corrected by the lead).** The agent reported that no CI job builds zeta_reflection/lean. That is wrong:
  .github/workflows/telperion-zeta-reflection.yml on origin/main builds the island and axiom-guards it, but from explicit target
  lists (the anduril step, and #751's additive RSC0 step with per-guard anchor floors). SpeiserDerivCore, SpeiserDerivBox and
  AxiomGuardSpeiserDeriv are on none of those lists, so the conclusion stands: AxiomGuardSpeiserDeriv is not enforced in CI until
  an additive step adds it (floor 11). Options in PROPOSED.md §3.

## Open items

1. Re-point the node's [proof] and append to attempts.jsonl (PROPOSED.md §§1-2).
2. A read-back and grant of the new artifact.
3. A CI step for the guard (additive, floor 11).
4. The AxiomGuardLiPositivity floor, 146 vs 264.
5. The root-owned git objects.
6. A rebase onto origin/main, with the one lakefile keep-both conflict.

## Lead's checks (2026-10-17)

- Re-ran `ARDA_LEAN_SLOTS=1 leanlock lake env lean AxiomGuardSpeiserDeriv.lean` independently: the same 11 lines,
  all [propext, Classical.choice, Quot.sound].
- grep-diffed the theorem against the registry statement: identical lines 288-290 vs 9-11.
- Scanned the three commits (1573 insertions, five files) for sorry / native_decide / axiom / unsafe / implemented_by / extern: none.
- The registry node MM_speiser_box_probe is status "open"; its title already says "NOT the Speiser wall".
These are same-session checks. They are not an independent read-back.
