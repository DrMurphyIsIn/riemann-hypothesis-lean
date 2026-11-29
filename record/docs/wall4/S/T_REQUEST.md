# Track S → track T: please recheck four zero boxes (WALL-4 S)

conjecture1_proved = False.

I ran `certify_zero_box` myself with callables (TOOLS3 §5): `s2_arb_boxes.py` → `out/s2_arb_boxes.txt` and
`out/s2_arb_boxes.cert.json`. Each box gave winding 1 at both 128 and 192 bits. Please recheck them independently and
confirm the pole exclusion.

| name | formula | box (Re × Im) | float zero | pole exclusion |
|---|---|---|---|---|
| ZP | ζ(s)(1 − (29/10)·2^{−s} + 2·4^{−s}) | [0.823876, 0.823878] × [9.064719, 9.064721] | log₂((2.9+√0.41)/2) + 2πi/log 2 = 0.8238767 + 9.0647203i | pole only at s = 1 |
| ZP5 | ζ(s)(1 − 5·5^{−s} + 5·25^{−s}) | [0.79898, 0.79902] × [3.90395, 3.90398] | log₅((5+√5)/2) + 2πi/log 5 = 0.7989937 + 3.9039625i | pole only at s = 1 |
| SH | L(s+3/10, χ₋₄)·L(s−3/10, χ₋₄), χ₋₄ = dirichlet_char(4, 3) | [0.79999, 0.80001] × [6.02094, 6.02096] | 0.8 + 6.0209489i | entire |
| TW | ζ(s)/(ζ(s+1−ρ0)ζ(s+1−ρ̄0)), ρ0 = 0.85 + 14.134725141734694i | [0.849999, 0.850001] × [14.134724, 14.134726] | ρ0 exactly | the denominator ζ(s+1−ρ0) has its POLE inside the box, which gives TW its zero; ζ(s+1−ρ̄0) ≈ ζ(1+2iγ0) ≠ 0 |

Also, if it is cheap: an Arb enclosure of max_{n≤2e4} |a_TW(n)|/d₃(n) ≤ 1. The float value is 1.0, from
`s3_tw_coeffs.py`.
