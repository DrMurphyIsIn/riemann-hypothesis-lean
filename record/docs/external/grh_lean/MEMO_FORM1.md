# FORM-1: grh-lean's riemannHypothesis composed with our RH ⇒ Weil positivity, in one Lean environment

## Record line

FORM-1 (2026-11-30): in one Lean environment, one run on one machine (Lean 4.35.0, Mathlib 56a00585), Comparator
accepted grh-lean's `riemannHypothesis` (@72fead10) and `FORM1.weil_positivity : ∀ g, WeilExplicit.IsWeilTest g →
0 ≤ (WeilExplicit.weilForm (WeilExplicit.autocorr g)).re`, with the eight WeilExplicit definitions matched against a
Mathlib-only challenge and both theorems on the standard three axioms.

- The kernel set was REDUCED: Lean paranoid, con-leche, con-ron, nanoda and Lean default; lean4lean was not run; this
  is not the tool's --paranoid mode. No control yet makes a kernel reject (J-4 not yet).
- The tool's own sandbox was disabled: it printed "WARNING: Sandbox disabled, this run is not trustworthy." In its
  place stood our own outer sandbox profile, which is not the tool's sandbox; the judge read exports produced by code
  that ran under the same account.
- FORM1.weil_positivity is a classical consequence of RH: the forward half of Weil's criterion (RH implies
  positivity) for our test class IsWeilTest. The converse is not part of this composition, so nothing here is an
  equivalent of RH proved anew.
- It is obtained from our RH ⇒ Weil-positivity lemma, which sits on a PORT of zeta-23-lean to this toolchain: 6 files
  edited, 1 removed. No definition or theorem statement in the port's own files was changed; Mathlib underneath is a
  different commit, and the eight statement definitions were compared across the two only at the level of the named
  constants (not everything they unfold to).
- The theorem holds only as far as grh-lean's proof does. We have not audited that proof's mathematics, and our
  check of it was an automated (AI-run) replay on one machine.
- This is not new mathematics, not progress on RH, and it has no quasicrystal content.

## How it was checked

- The composition is one line: `FORM1.weil_positivity := RvMBridge5.rh_implies_weil_positivity riemannHypothesis`.
  Its statement and the eight WeilExplicit definitions sit in a challenge module that imports only Mathlib.
- Our side (E6Bridge4/5, and the part of zeta-23-lean they import) was written for Lean 4.33.0-rc2. It was ported to
  grh-lean's toolchain (Lean 4.35.0, Mathlib 56a00585). The port edits proofs, imports and lemma names only.
- Before the judged run, a separate check confirmed that the Mathlib-only challenge elaborates the eight definitions to
  the same constants as our files. That check was not a judgement.
- The judged run used the same outer sandbox, kernel set and binding accept rule as the grh-lean replay recorded in
  this entry. grh-lean, the port and the composition were built as three separate Lake packages, each under its own
  options.
  - One earlier attempt the same day stopped after about 80 seconds with no judgement, on a fault in our own script
    (the self-test export asked for the eight definitions); it was fixed before this run.
  - The challenge was exported before any grh-lean proof module or port module was compiled.
  - The run checked that grh-lean's statement module (Statements) was compiled inside grh-lean's own package with
    grh-lean's options (checked on that one module, from the build's verbose command line and its option file), that
    the judged environment held exactly one Mathlib, and that no module name occurs in two packages.
- The judge printed five accept lines (Lean paranoid, con-leche, con-ron, nanoda, Lean default; con-leche and
  con-ron each "accepted 217688 declarations (--verified)"), then "Your solution is okay!". `#print axioms` gives
  [propext, Classical.choice, Quot.sound] for both theorems.
