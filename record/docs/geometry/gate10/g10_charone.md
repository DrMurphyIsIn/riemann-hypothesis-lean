# Gate 10, characteristic one: can an end term see the phases n^{−iγ}? (g10-charone, 2026-10-13)

AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH. Labels: PROVED (argument given or
standard), COMPUTED (`gate10/charone/g10c_checks.py`, output `g10c_checks_out.txt`), CITED-READ, FROM MEMORY,
CONJECTURED, SPECULATIVE. e9's Lemma S was read only and is not worked on.

## Verdicts (T1-T4)

| test | verdict | precise reason |
|---|---|---|
| **T1 dependence** | **NO** for every characteristic-one end term and for the Connes end term (PROVED). YES only for terms placed at the **corners** Z_∞ ∩ Z_p, where the end meets the closed orbits. | Phase twists are flat U(1) bundles L_θ on the class space. Their holonomy lives on loops of length log p. The end's isotropy R*₊ is connected, so it carries no holonomy. Tropicalisation kills U(1), so char one sees no twist at all. |
| **T2 origin** | **Explicit formula re-read** (PROVED for anything linear in the Weil distribution) | On the Bohr torus T^P, the θ-Fourier modes k ≠ 0 of the Weil functional are exactly the prime-power terms. The mode k = 0 is exactly arch + poles. A corner term equals (1 − χ(p)^m)·(the p^m prime term). |
| **T3 sign** | **NO** | The θ-dependent part has Haar mean 0, so it has no uniform sign. The twist average is the end term, and it is indefinite (COMPUTED: λ_min −0.75). A sign at θ = 0 alone is Weil positivity. |
| **T4 positions** (function field) | **NO** for the end/constant term; YES only for the θ ≠ 0 modes, which are the bulk prime/Frobenius-graph terms | The FF constant term is (2g − 2)·log q plus conductor degrees: counts of zeros per character (d_χ), never where they lie. Positions enter only via tr(F^m | H¹) = Σα_j^m. Over Q likewise, arch + poles is the smooth part of N(T). |
| **DH control** | End term exists, identical to that of L(s, χ mod 5, odd); does not distinguish | End terms depend only on (Γ-type, conductor). DH has no flat-line-bundle realisation (its coefficients are not multiplicative), but that is a bulk property. |

**The end sees exactly the Kronecker line** θ_p = τ log p, absorbed as Γ_R(s + iτ) (LY-1's "position of the line" as
a gauge statement). COMPUTED: Kronecker twists are PSD (1e−11) with the end shifted and negative (−0.65 to −1.67) with
Γ_R fixed; χ₄ and (·/5) are PSD (+3e−7) with their own end and negative (−0.84, −0.91) with ζ's.

## 1. The obstruction, stated and proved

**Setting.** Fix a finite set S ∋ ∞ and Connes's semilocal space X_S = A_S/Γ_S, with Γ_S the S-units, and its
C_S-action. The strata Z_v = {x_v = 0} are the fixed loci. Z_∞ is the archimedean end (isotropy R^×). For p ∈ S, Z_p is
the closed orbit of length log p (isotropy Q_p^×). A **prime-phase twist** θ ∈ T^{S_f} is the flat unitary line bundle
L_θ whose sections satisfy F(γx) = χ_θ(γ)F(x) for γ ∈ Γ_S, with χ_θ(p) = e^{iθ_p}. Every θ in the finite torus is such a
bundle, so the twists are geometric on X_S. They are not C_S-characters: C_S ≅ R*₊ × Π Z_p^× has unitary dual
{|·|^{iτ}} × (finite order). This is PROVED by the product formula: using the S-unit p to normalise the p-component
forces e^{iθ_p} = p^{−iτ}.

**Definition.** An *end term computed in characteristic one* is a functional of
- the R_max-valued data on the scaling site, i.e. convex piecewise-affine functions of log|x| with integral slopes
  (CC's structure sheaf);
- the periods {log p} (the monodromy e^t = p);
- the scaling action;
- R_max-coefficient local systems.

It is evaluated (possibly regularised) at Z_∞ / the cone point.

**Proposition O (PROVED, elementary).**
- (i) Every such term is invariant under z_p ↦ e^{iθ_p}z_p.
- (ii) The Connes end term 2 log′Λ·f(0) − W_∞(f) is invariant under every θ ∈ T^{S_f}, and it is independent of S.
- (iii) A term at Z_∞ can depend on θ only through holonomy of L_θ along loops that leave Z_∞. Every such loop passes a
  corner Z_∞ ∩ Z_p, and its holonomy is e^{imθ_p}.

**Proof.**
- (i) CC's tropicalisation is f ↦ −v_s(f) (2606.06604 §5, CITED-READ; Thm 5 is the splitting E_p ≅ C_p × X̃∞ that
  isolates the phase circle X̃∞). On coefficients it is the homomorphism C^× → R_max^× = (R, +), z ↦ −log|z|, whose
  kernel is U(1).
  - R_max-local systems have real holonomy (modulus twists p^{−δ_p}); L_θ tropicalises to the trivial one, and the
    scaling action, periods and R_max sections are unchanged since the twist fixes |z_p|.
- (ii) In the twisted version of Connes's Thm 4 (math/9811068, Thm 4 as checked by gate 3; the extension to flat L_θ is
  elementary and stated here, not found in print), write the class of the p-adic isotropy element as
  e_p(p^m) = p^m·(p^{−m} at ∞, units elsewhere). The test function, read in the fundamental domain R*₊ × Π Z_p^×, then
  picks up χ_θ(p^m) on the Z_p term, and nothing on the Z_∞ term (u ∈ R*₊ is already in the domain).
  - R_Λ = P̂_Λ P_Λ preserves L_θ-sections (F swaps L_θ and L_{−θ}, since |γ| = 1 on S-units; P_Λ preserves both).
  - So the ∞ term ∫′h(u^{−1})/|1−u| d*u, the 2 log′Λ coefficient, and the finite part ψ(¼) − log π are all θ-free.
    Connes's archimedean term contains no S.
- (iii) Gauge-invariant data of a flat bundle are holonomies. The isotropy of Z_∞ is connected and acts on fibres by a
  continuous character |·|^{iτ}, which here is fixed (τ = 0, Γ_R fixed).
  - At a corner Z_∞ ∩ Z_p the C_S-element p^{−m} has two lifts, (p^{−m}, 1) and (1, p^m). They differ by the S-unit p^m,
    so the fibre action there is defined only up to e^{imθ_p}.
  - The end can absorb this, by changing gauge so the phase sits at Z_∞, iff p^{−imτ} = e^{imθ_p} for all p, m, i.e.
    iff θ lies on the Kronecker line. ∎

**Moduli versus phases (PROVED).** The log p enter char one as orbit lengths and as the corner monodromy e^t = p, but
not the Connes end term (S-independent). Real twists p^{−δ_p} are seen at the closed orbits and absorbed by the end only
if δ_p ≡ δ (Γ_R(s + δ)). Phases appear only as τ·log p, functions of the moduli. So "the monodromy is the only
arithmetic input" holds sharply: char one plus scaling recovers R̂*₊ → (Q₊^×)^ = Bohr torus, whose image is the
Kronecker line, and nothing transverse.

**Global case (PROVED, elementary).**
- The generic end stratum A_f^×/Q^× ≅ Ẑ^×/±1 is Hausdorff (A_f^× = Q₊^× × Ẑ^×), so L_θ is trivial there; θ survives
  only where some y_p = 0, again the corners.
- That part is Morita equivalent to Bost-Connes (FROM MEMORY): KMS states are phase-blind; Tr(U_θ e^{−βH}) = Σχ(n)n^{−β}
  sees θ but is the Dirichlet series (T2).

## 2. What the angle factor adds

**The end of Π_p E_p is the Bohr torus (PROVED from CC's splitting).**
- Along the scaling family E_s, the factor C_p collapses at the cone-point end and X̃∞ survives (gate 9, A4). On
  Π_{p∈S} E_p the end is therefore Π X̃∞,p = T^S.
- The twist is translation there, and the flow is the Kronecker line t ↦ θ + tℓ, ℓ = (log p).
- Natural end terms: the Haar integral (θ-blind) or a flow-regularised integral of F ∈ C(T^S).

**Weyl lemma (PROVED; COMPUTED K2).** Since the log p are Q-independent:
- the divergent coefficient of ∫^T F(θ + tℓ) dt/t is ∫F dHaar, which is θ-free;
- the finite part is ∫F + Σ_{k≠0} F̂(k)e^{ik·θ}K(k·ℓ), and k·ℓ = log n.

So θ enters only through frequencies log n, i.e. Dirichlet coefficients χ(n). COMPUTED (F = 1 + cos x₂ + cos(x₂+x₃)):
finite parts −0.548, −0.360, −0.564 at three θ vs predicted −0.551, −0.361, −0.563 (tail O(1/T)).

**Constraints.** Hom(E_p, E_q) = 0 (CONJECTURED, gate 9) leaves only the end weight to couple phases across primes,
i.e. the Kronecker line. Lemma C's Deligne-type
scaling has phase e^{iωt}, ω free; matching it to the corner holonomies forces θ_p = ω log p, the line again, and its
Rosati positivity is translation-invariant. So for this end: T1 finite part only; T2 re-reading; T3 none.

**Exact Fourier split (PROVED; COMPUTED K1).** For the Weil functional with Γ_R fixed,
W_θ(f) = E₀(f) − Σ_{p^m} log p·p^{−m/2}[e^{imθ_p} f(m log p) + c.c.].
- The θ-mode k = m·e_p is exactly the p^m prime term. Mixed k never occurs, because Λ is supported on prime powers.
- E₀ = arch + poles is the Haar mean, i.e. **the end term is precisely the twist-invariant projection of the Weil
  distribution**, and the twist-dependent part is precisely the prime sum.

COMPUTED on 12 Gaussians (width 0.12, centres in [0, 2], all p^m ≤ 22):
- W₀ matches the zero sum over 200 zeros to 2.7e−11 and is PSD (λ_min +2.3e−11).
- E₀ is indefinite: λ_min −0.752; four negative directions; the archimedean part alone gives −1.357. This is gate 9's
  ψ(¼) − log π band.
- W_θ at 4000 Haar-random θ: λ_min < 0 at **every** sample (median −0.98, min −1.67).

Positivity holds at θ = 0 and nowhere in the sample; its twist average is the end, which is negative.

## 3. Function-field calibration

**The angle (PROVED, standard).**
The angle is the unitary dual of deg: C_K → Z (t mod 2π/log q). The phase torus is Div(X)^; the Hecke locus Pic(X)^
is a closed finite union of circles, since the Kronecker line **closes** (log N v ∈ Z·log q). Discrete lengths are
absorbed transversally, so A_K/K^× has **no end**.

**The constant term is phase-blind (PROVED, Grothendieck-Ogg-Shafarevich, FROM MEMORY).**
- The would-be end term is the (2g − 2)·log q constant, i.e. −Δ·Δ = −χ(X).
- For an unramified rank-one local system, χ(X, L) = χ(X) whatever the holonomy.
- Ramified χ change it only through conductor degrees, a modulus quantity.
- The local factor at a chosen place ∞ (e.g. for F_q[T]) is an ordinary closed orbit, (1 − e^{iθ_∞}q^{−s deg ∞})^{−1}.

**Where phases enter.**
- The Frobenius phases arg α_j = γ_j log q are the zero ordinates. They enter only through H¹ traces, i.e. the bulk
  intersections Γ_{F^m}·Δ.
- Weil's sign (Castelnuovo-Severi / Hodge index) constrains |α_j| = √q only. Over F_q, RH is a **modulus** statement,
  and the phases are left free.
- What separates genuine twists from fakes is geometric existence. A Hecke χ has a class-field cover Y_χ → X, and its
  RH is Hodge index on Y_χ × Y_χ. A non-Hecke θ (non-trivial on principal divisors) has no cover, no functional
  equation, and generically no RH.

**T4, positions (PROVED, standard; e9's filter).** Every phase-free term here is a count. By GOS,
χ(X, L) = rank·χ(X) − Σ_v deg v·(Swan + drop), which fixes d_χ = dim H¹_χ from ramification alone. The positions of the
α_j enter only through Σ_j α_j^m = −(degree-m prime sum), i.e. the θ ≠ 0 modes, which are bulk. e9's same-degree moduli P
(identical conductor data, distinct zero multisets, e.g. 4 of 8 at q = 3, d = 3; COMPUTED there, not here) are exactly
pairs that every end or constant term identifies. Over Q the same holds: arch + poles is the smooth term
(T/2π)log(T/2πe) + 7/8 of N(T), a count, and the zeros' positions come only from the prime sum. So the end fails T4,
and what passes T4 is what fails T2.

**Calibration.** When RH is known there is no phase-seeing end term: phase sensitivity is "which twists are
geometric" (the product formula in phase form), and the sign is modulus-only. Over Q the Hecke locus is the graph
{θ = τℓ} (plus finite-order translates), closed in (end weight τ) × T^P, but its θ-projection is dense in T^P, unlike
over F_q. So ζ-specificity over Q is a **corner** datum coupling the end weight to closed-orbit holonomies, never an end
or torus datum alone (SPECULATIVE: this is LY-1's "position of the line relative to χ").

## 4. DH

- DH = ½(1 − iξ)L(s, χ) + ½(1 + iξ)L(s, χ̄), χ mod 5 odd. Its end term (odd Γ_R(s + 1), log 5) equals L(s, χ)'s,
  so **the end cannot distinguish DH from a genuine L-function** (PROVED, trivially).
- DH is not a Bohr-torus point (coefficients not multiplicative), hence not a flat-line-bundle section; on
  L_χ ⊕ L_χ̄ the trace formula returns L(χ)L(χ̄). That separation is bulk (Euler product), as in gates 3-9. Every
  construction here is indexed by homomorphisms Q^× → U(1), so none is specific to DH.

## 5. What extra structure would let an end term see the phases

1. **Necessary (PROVED, from O(iii)).** The end needs a coefficient system with U(1) holonomy (not tropicalisable) on
   loops through the corners Z_∞ ∩ Z_p. Equivalently, its isotropy must meet the Q^× translations, with isotropy
   R*₊ × Q_p^× at the corners rather than R*₊ alone.
2. **Not sufficient for T2 (PROVED for linear functionals).** Every corner term is a combination of the modes
   e^{imθ_p}, i.e. (1 − χ(p)^m) times prime terms. Moving them to the end is relabelling.
3. **For T3 (CONJECTURED framing).** A sign must hold on the Hecke graph {θ = τℓ} ⊂ R × T^P and fail off it, and it
   must be proved by structure that exists only on the graph. Over F_q that structure is the class-field cover. Over Q
   it would be an object on which the end weight and the Q^× holonomies are independent coordinates, with a positivity
   tying them together.
   That is the two-leg square of gates 6, 8, 9 (scaling and Q^× as partial Frobenii), whose corners would be e9's
   Δ_B excess read with U(1), not R_max, coefficients. No such object is known; in char one it cannot exist (O(i)).

## Citations

- CITED-READ: CC arXiv:2606.06604 (Thm 5 and §5, the tropicalisation τ(f) = −v_s(f); checked in
  `gate9/charone/ff.txt`).
- CITED via gate 3 (full text checked there): Connes, Selecta Math. 5 (1999), math/9811068, Thm 4.
- FROM MEMORY: Bost-Connes (Selecta 1995); Laca's dilation/Morita equivalence; the Grothendieck-Ogg-Shafarevich
  formula; Castelnuovo-Severi; CCM's "Weil's proof and the geometry of the adeles class space" (math/0703392).

## Files

`gate10/charone/g10c_checks.py` (K1 twisted Weil forms and controls; K2 Weyl lemma; BLAS pinned, ~1 min),
`g10c_checks_out.txt`. An autocorrelation sign bug (invisible at θ = 0) was fixed before the reported run. No Lean, no
repository edits; [local path] auditor's tree and the internal tree read only.
