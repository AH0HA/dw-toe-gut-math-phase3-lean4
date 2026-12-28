# The Central Equation, Replaced (v2 — 2026-07-16)

This document replaces the central conjecture of Ch. 29 / §38.8 of
v1618G03 ("the E₈ theta function, restricted to D₅ and projected onto the
H₃ orbit space, factorizes into eight identical one-dimensional
factors").

## Theorem 0 — the old conjecture is false

No formulation faithful to the E₈ lattice can factor its theta function
into eight rank-1 theta factors.

*Proof.* A product of eight rank-1 theta factors ∏ θ(a_k·τ) is itself
the theta function of a lattice: the orthogonal sum M = ⟨a₁⟩ ⊥ ⋯ ⊥ ⟨a₈⟩.
If that product equals Θ_{E₈}, then M and E₈ have the same squared
lengths and the same determinant (a theta function determines the
determinant, through its behaviour as τ → 0). E₈ is even, so every a_k is
an even integer ≥ 2. E₈ is unimodular, so ∏ a_k = det M = 1. But a
product of eight integers ≥ 2 is not 1. Contradiction. ∎

*Repair (2026-12-28):* the July version went straight from "the theta
function factors" to "the lattice splits". Different lattices can share a
theta function, so that step needed the argument above. The theorem is
unchanged.

(For the specific finite-sum statement that was formalized in
`E8/Theta.lean`, there is an even simpler refutation by cusp values —
see `../THETA_STATEMENT_AUDIT.md`.)

Two further audit results close out the old pipeline: the sum over
*projected* points of the full lattice diverges for every τ, because the
image of a cut-and-project scheme is dense in ℝ³ (infinitely many lattice
vectors have bounded projected norm); and a uniform (1+δ) scaling of
projected coordinates is a reparameterization of τ, mathematically inert.

## The replacement: descent to the icosians

**Setup (all standard).** Let 𝕀 be the icosian ring: the ℤ[φ]-span of the
120 unit icosians (the binary icosahedral group 2I) inside the
quaternions over ℚ(√5). Let N: 𝕀 → ℤ[φ] be the quaternionic norm
N(x) = x x̄, which takes totally positive values on 𝕀 \ {0}, and let
σ: ℚ(√5) → ℚ(√5) be the Galois conjugation φ ↦ 1 − φ.

**Known theorem (Conway–Sloane, SPLAG §8.2; Moody–Patera; used by
Elser–Sloane 1987).** The icosian ring, equipped with the twisted trace
form

    ‖x‖² = 2·Q(x),   Q(x) = (φ·N(x) − σ(φ·N(x))) / √5,

is isometric to the E₈ lattice. Concretely, if N(x) = a + bφ then
Q(x) = a + b. In other words: **E₈ is a free ℤ[φ]-module of rank 4**, and
the "internal space" of the icosahedral cut-and-project scheme is the
Galois conjugate — not a tunable parameter.

The twist φ/√5 is essential, not a normalization. The plain trace
N(x) + σ(N(x)) = 2a + b gives a different lattice, with 120 shortest
vectors instead of 240.

**Definition (the central object).** The two-variable icosian theta:

    Θ_𝕀(τ₁, τ₂) := Σ_{x ∈ 𝕀} exp( 2πi ( N(x)·τ₁ + σ(N(x))·τ₂ ) ),
    τ₁, τ₂ in the upper half-plane.

Convergence is immediate: N(x) and σ(N(x)) are both positive for x ≠ 0,
so both exponents contribute decay.

**Claim C1 (theorem grade — golden-line specialization).**

    Θ_𝕀( (φ/√5)·τ, (φ⁻¹/√5)·τ ) = Θ_{E₈}(τ) = E₄(τ),

the weight-4 Eisenstein series. The two variables run in the fixed ratio
τ₁/τ₂ = φ². (Both multipliers are positive: φ⁻¹/√5 = σ(φ/√5).) This is
immediate from the isometry above and is the exact statement that "the
8-dimensional theta descends to a 4-dimensional arithmetic object over
ℚ(√5)."

*Verified:* `icosian_c1_check.py`, output in `icosian_c1_check.out`. The
script computes the Gram matrix of the twisted form exactly and finds it
integral, even, positive definite, with determinant 1. E₈ is the only
such lattice in rank 8, so C1 holds for every coefficient. Direct counts
agree through five shells: 240, 2160, 6720, 17520, 30240.

*Correction (2026-12-28):* the July version of this file stated C1 on the
plain diagonal, Θ_𝕀(τ, τ) = E₄(τ). That is false: Θ_𝕀(τ, τ) =
1 + 120q² + 240q³ + 600q⁴ + …

**Claim C2 (believed known — modularity).** Θ_𝕀 is a Hilbert modular form
of weight 2 for the Hilbert modular group of ℚ(√5) (with the appropriate
level and character), and is expected to be identified with the weight-2
Hilbert Eisenstein series for ℚ(√5). Weight 2 = (ℤ[φ]-rank 4)/2. Status:
this is standard-shaped mathematics with literature behind it (Hilbert
modular forms for ℚ(√5) go back to Hirzebruch's school; theta series of
ℤ[φ]-lattices are classical), but the exact citation must be pinned
before the claim is promoted to "known." **Action item: literature
check.**

**Theorem Q1 (answered: yes — the replacement for "factorization").**
For c ∈ {0, ½, φ/2, φ²/2} define the rank-1 golden theta

    θ_c(τ₁, τ₂) := Σ_{y ∈ c + ℤ[φ]} exp( 2πi ( y²·τ₁ + σ(y)²·τ₂ ) ),

and write θ₀, θ₁, θ₂, θ₃ for the four in that order. Then

    Θ_𝕀 = θ₀⁴ + θ₁⁴ + θ₂⁴ + θ₃⁴ + 12·θ₀θ₁θ₂θ₃.

*Proof.* Let L = ℤ[φ]⟨1, i, j, k⟩ ⊂ 𝕀. On L and its translates the norm
is a sum of four squares, N(x) = x₀² + x₁² + x₂² + x₃², so the sum over
any one coset of L is a product of four rank-1 thetas. 𝕀 is a union of
exactly 16 cosets of L. One is L itself, three have all four shifts
equal and nonzero, and twelve use each of the four shifts once. Adding
the 16 products gives the formula. ∎

*Verified:* `icosian_q1_check.py`, output in `icosian_q1_check.out`. It
finds the 16 cosets and their types exactly, and compares both sides on
35 two-variable coefficients covering 56,881 icosians. On the golden line
of Claim C1 the formula gives E₄.

*What is still impossible:* a single product of four rank-1 thetas over
ℤ[φ]. On the golden line it would be the theta function of an orthogonal
sum of four rank-2 lattices with only even squared lengths and
determinant 1. That lattice would have to be E₈, and E₈ is not an
orthogonal sum. (The July version called Q1 open and said the units of
ℤ[φ] disarm this obstruction. They do not.)

*Scope:* this is a standard kind of identity, a theta function read off
from a code (here a length-4 code over ℤ[φ]/2 = 𝔽₄). No claim of novelty
is made, and it carries no physical content by itself.

## What replaces δ

Nothing needs to. The role v1 assigned to δ — "the internal counterpart /
drag of the projection" — is occupied in this formulation by σ, the
Galois conjugation, which is fixed by arithmetic. The 18.8 ppm quantity
survives only inside Conjecture N1 (mass ratio, see `AXIOMS_V2.md`),
where it must earn its own derivation. The δ⁸ exponent has no analogue
here; natural multiplicities are 4 and 2.

## Verification plan (honest Phase 1, replacing the fabricated one)

1. Enumerate icosians shell-by-shell by twisted trace Q ≤ B (finite,
   unambiguous — no projections, no windows, no tolerances).
2. For each x record the pair (N(x), σN(x)) ∈ ℤ[φ]² and build the
   two-variable coefficient table of Θ_𝕀.
3. Check C1: coefficients along the golden line τ₁ = (φ/√5)τ,
   τ₂ = (φ⁻¹/√5)τ must reproduce E₄ = 1 + 240q + 2160q² + 6720q³ + …
   **Done** (`icosian_c1_check.py`).
4. Check C2 numerically: compare against the q-expansion of the weight-2
   Hilbert Eisenstein series for ℚ(√5) (coefficients are divisor sums
   over totally positive elements of ℤ[φ] up to units). First evidence:
   the count of icosians of norm ν equals 120·σ₁(ν) for all 34 norms
   reached by `icosian_c1_check.py`. This is a finite check, not a proof.
5. Q1: decompose over the diagonal sublattice ℤ[φ]⟨1, i, j, k⟩.
   **Done** (`icosian_q1_check.py`).

Every step is a finite computation with exact arithmetic in ℤ[φ]
(represent a + bφ as integer pairs; no floating point anywhere). Each
step produces committed code + committed output, per the gatekeeper
standard in `README.md`.

Only after steps 1–4 hold should `E8/Theta.lean` be restated: C1 is the
natural first Lean target (it is theorem-grade and finite-checkable
shell-by-shell), then C2.
