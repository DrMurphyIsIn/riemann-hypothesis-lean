# PREREG_AMEND3b (track cm): the 3x3 FINITE/ARCHIMEDEAN SPLIT in cal's convention (bb REVIEW_SQ2_LAM; cal rev 2 5b522c2e §10)

2026-11-05, written before running. PREREG_AMEND3.md (f325e672) is left unchanged because its predictions were already tested;
this file adds the pre-registration the lead asked for. PREREG.md, AMEND, AMEND2 unchanged.

## Convention (cal §10, adopted verbatim)

E: y² = x³ − x, K = ℚ(i), 𝔭 = (2+i), π = ψ_E(𝔭) = −1+2i (Frobenius lift), classes Γ_1, Γ_π, Γ_{π²}, canonical (rigidified)
metrics, H̄ = p_1^*O(0) ⊗ p_2^*O(0) = O(0 x E) ⊗ O(E x 0) (the two pole classes; no Δ). Model: the Néron model ℰ/O_K itself
(regular; (1+i): I_2^*, f = 6, c = 4; 𝔭, 𝔭̄: good), and ℰ x_{O_K} ℰ; the local terms are grouped by the primes of K ((1+i), 𝔭, 𝔭̄,
other, ∞), so the split is visible; local heights are computed over the fields of definition K(E[δ]) and are base-change
compatible (sum over w | 𝔮 of K(E[δ]), divided by [K(E[δ]):K]).
Decomposition (cal T2): for α ≠ β, Γ_α ∩ Γ_β = {(x, αx) : x ∈ E[α−β]} and G(α,β) := Γ̂_α·Γ̂_β·H̄ = Σ_{x ∈ E[α−β]∖0} [h(x) + h(αx)]
+ (origin term), where h(P) = Σ_v n_v λ_v(P) is the Néron height sum of the point (p_1 = x against O(0), p_2 = αx against O(0)),
h(0) := 0 for the improper sections (x, αx) with αx = 0 (they lie in E x 0; their contribution is a normal-bundle term of the
same kind as the origin's). Origin term: label-independent; 0 in the rigidified convention of PREREG A1 (e^*Ô(0) ≅ trivial),
and 2·d̂eg(e^*Ô(0)_cub) = a Faltings-height constant supported on Bad ∪ ∞ in the normal-bundle convention; reported as such.
Since x ↦ αx on E[α−β] has kernel E[gcd(α,β)], Σ_x h(αx) = #E[gcd(α,β)] · Σ_{y ∈ αE[α−β]∖0} h(y).

## Predictions (π = −1+2i), with the sets of PREREG_AMEND3 and one new set

S3 = E[(1+i)³]∖0 (7 pts), S5F = E[(1+i)^5]∖0 (31), S6 := E[π(π−1)]∖0 = E[−2−6i]∖0 (39 pts; N = 40), S1 = E[𝔭]∖0 (4).
- (1, π) and (π, 1): E[1−π] = E[(1+i)³]; α-image: the same set (π and 1 act bijectively on it). G = 2 Σ_{S3} h:
  archimedean −6 log 2, finite (1+i) +6 log 2, NO log 5, total 0. [cal T2 ✓ predicted]
- (1, π²) and (π², 1): E[1−π²] = E[(1+i)^5] (π² − 1 = −4−4i); G = 2 Σ_{S5F} h: archimedean −10 log 2, finite (1+i) +10 log 2,
  NO log 5 (π_F; bb's F1 log 5 at (1,π²) was for 2+i, where 𝔭̄ | π²−1), total 0.
- (π, π²) and (π², π): E[π−π²] = E[π(π−1)] = E[𝔭] ⊕ E[(1+i)³]; Σ_x h(x) over S6: archimedean −log 40, finite 𝔭: log 5 (only the
  4 points of E[𝔭]∖0 reduce to 0 at 𝔭), finite (1+i): 3 log 2 (only the 7 points of S3 reduce to 0 above 2); plus
  #E[𝔭]·Σ_{S3} h = 5·(−3 log 2 | +3 log 2). Entry: archimedean −18 log 2 − log 5; finite (1+i) 18 log 2; finite 𝔭 log 5; 𝔭̄: 0;
  total 0. [log 5 at (π, π²) ✓ as cal/bb expect]
- Diagonal (α, α): improper; Γ̂_α|_{Γ_α} = normal bundle = rigidified trivial ⇒ 0, label-independent, no decomposition content.
- Support, per entry: Bad ∪ Supp(α−β) ∪ Supp(gcd(α,β)) ⊂ Bad ∪ Supp(β) ∪ Supp(α/β − 1): Theorem S's support (cal) confirmed if the
  above holds; the dilation law fails for the split (the (1,π) and (π,π²) entries have the same ratio but different supports).
Falsifiers: a nonzero total (refutes Theorem B); a log 5 at (1, π) or (1, π²) (refutes cal's Theorem S support); an archimedean
sum for S6 ≠ −log 40 (refutes the distribution relation as used).

## What is computed (in order)
(1) Arb: A(S6) certified; A(S3), A(S5F) already certified (−3 log 2, −5 log 2).
(2) PARI: F_2(S3) recomputed on the GOOD model over L1 = K(E[𝔭]) (independent of the Néron-law route of AMEND3); F_𝔭(S6) = F_𝔭(S1)
    = log 5 (PROVED by the reduction argument) and F_2(S6) = F_2(S3) (same argument); F_2(S5F) independently over K(E[(1+i)^5])
    if nfinit of that field (degree ≤ 32) is feasible, else inferred as before.
(3) Arb: certified totals per entry.
