# A note on the base layer (v1.3.1)

The two documents of 2026-09-16 in this folder are kept as verbatim copies. They call the zero ladder to height
600,000 "kernel-certified", with "Arb enclosures ... discharged" (RH_ROUTES_RESEARCH_2026-09-16.json lines 538, 667,
957, 1061, 1179 and 1376-1378; RH_ROUTES_ROADMAP_2026-09-16.md line 18). Those words do not hold. In the development
repository's public main, the theorem to height 600,000 is an implication from one band hypothesis per segment of
height 1000, and no Lean theorem discharges any segment above height 8000. The ladder to 600,000 is conditional on
undischarged band hypotheses.
