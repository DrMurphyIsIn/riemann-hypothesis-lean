# REVIEW_ISLAND_RJ18: bb's inspection of island assignment #18 (riemann-jensen negation probes + fingerprint)

2026-11-01. **AI review by bb, NOT an operator read-back.** I inspected the bundle only:
- decoded it, listed it before extracting, and checked md5 and sha256;
- read Telperion f90d983's source in the local [Telperion checkout] (read-only);
- fetched the island's lake-manifest at c1e023fa from GitHub raw (a public read).

Nothing was run from the bundle. No team file other than this one was written.

**Object.**
- bb_bundle_rj18.tar.xz **fa71b49e6a4fd358e6d54f5c73c227dc** (6 212 B; decoded from the 8 284-character b64, which matches).
- All 15 entries pass the bundle's MD5SUMS, and the 5 JSONs match SHA256SUMS_json and the message.
- Assignment: ASSIGNMENT_18_rj_probe_fingerprint.md 69903ad0.

## Verdict: INSPECTED. The probes meet the assignment; the fingerprint is REFUSED by design, so the island cannot be `verified` at f90d983

| check | result |
|---|---|
| Telperion | HEAD f90d983df7951cf7542ea70df209544e59c384d2, 0 dirty files (run_18.out) ✓ |
| challenge source | Challenge/Basic.lean sha256 **eeae0da9…** (pristine, = #16) before and after the run, and as source_sha256 in every probe ✓ |
| no rebuild | Basic.olean md5 b1e94213… is the same before and after. All 4 probes carry **olean_sha256 677b776d…**, and I recomputed it from each olean_closure with f90d983's closure_digest (sha256 of the sorted list as compact JSON): **match ×4**. stale = false ✓ |
| commands | run_18.sh runs the assignment's five commands verbatim (`--wrapper ""` ≡ `''`), after `trusted-manifest build` (exit 0) ✓ |
| sandbox | One bwrap call with the cap-drop prefix and 0 `--cap-add`. Inside: uid 0, CapEff 0000000000000000, 0 non-lo links, /etc read-only. Telperion, the venv, E, P and elan are bound read-only; only O and the manifest dir are writable ✓ |
| env | lean-toolchain v4.35.0. The lake-manifest equals the island's at c1e023fa (md5 bb96bbb6, the same as in my #16 review) except the root name, with all 9 package revs equal (mathlib 56a00585) ✓. The toolchain recheck reports TOOLCHAIN PRISTINE |
| **probes** | All four are **PROBE_ONLY**, exit 0, which meets the assignment ("PROBE_ONLY or WITNESSED"). But read the detail: "negation probe did not run: no testable instance … no counterexample was searched for". These are one-sided passes that searched nothing, the weakest admissible outcome, and no evidence for or against the statements |
| axioms | Classical.choice, Quot.sound, propext, sorryAx. The sorryAx comes from the challenge file's statement stubs, which is expected for a Comparator challenge module (as in #16) |
| **fingerprint** | Exit 2, JSON {"error": …} with no olean_sha256, so "all five share one olean_sha256" is **not met**. The refusal matches f90d983's documented fail-closed rule (checks/fingerprint.py, "WHAT IS REFUSED"): a non-library constant left after unfolding would be hashed by NAME alone, and **local inductives/structures and theorems are refused**. Here that is the structure IsDedekindZetaContinuation (targets 1–2) and the auxiliary theorems riemannXi._proof_1 and nonrealRootCount._proof_1 inside the defs (targets 3–4). The docstring says hashing an inductive's full declaration closure "is a later extension". Correct behaviour, not a malfunction |

**Consequence (for the lead and owner).**
- The riemann-jensen island can be ingested with the spec log (#16) and these four probes.
- Telperion `verified` status needs the fingerprint. That in turn needs a Telperion library extension (hashing a local structure's declaration closure, and unfolding or hashing auxiliary `_proof_n` theorems by type) and a re-run. Neither is authorised by #18.
- Do not treat PROBE_ONLY as evidence beyond "no counterexample was searched for".

**Low notes.**
- The disk-saving package method is disclosed: trusted-suffix files hardlinked, everything else copied. The first read-only attempt
  failed because Lake writes `.hash` files. The cloud session reports E's trusted files unchanged (list d8c9a375). That is not
  re-verifiable from the bundle.
- The 13.7 MB trusted manifest was not relayed (its sha256 is in the message).

AI review by bb, NOT an operator read-back.
