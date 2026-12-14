# Geometric Algebra and Quantum Mechanics — bounded volume II

Independent investigation on the quantum-mechanics branch. The electromagnetism v1.0.0 edition is frozen; do not modify it or merge into Gedanken. The branch is a storage decision, not a new public-release claim.

## Objective

Teach readers with undergraduate quantum mechanics to select a geometric operation, derive its physical consequences, and identify the quantum assumptions still required. Begin with two-level spin, not with a general Dirac spinor polar decomposition. Establish a precise bridge to standard Hilbert-space notation before extending the algebra.

| Chapter | Question | Operation |
|---|---|---|
| 1. Geometry of a state | What is retained by the spin direction and what is discarded? | Rotor, right phase, projectors |
| 2. Meaning of phase | What can cyclic comparisons reveal that pairwise probabilities miss? | Ordered products, parallel transport, curvature |
| 3. Squaring operators | How do dispersion and spin-field coupling arise? | Factorization and operator squares |
| 4. Uncertainty | What prevents simultaneous sharp values? | Commutator and covariance |
| 5. Evolution | What is preserved by unitary dynamics? | Differentiation, conservation, rotation |
| 6. Combining systems | What does entanglement mean geometrically? | Tensor/product structure, reductions |
| 7. Local phase and EM coupling | Why is a connection required? | Covariant derivatives and curvature |

Required course: seven chapters with one central example, two contrasts, six worked exercises each (42 total), a convention sheet, and a closing integrated problem. Final audit and versioned assembly are the stop gate. Dirac theory and multipartite generalization require explicit bridges; no claim that ordinary GA alone derives Born probabilities, spin quantization, or quantum dynamics. Use established results freely for insight; new priority requires primary-source comparison and independent proof. Keep research separate from student-facing lessons.

## Status

Q4: [chapter 3 — Squaring quantum operators](03-squaring-operators.md) is developed with [six worked solutions](solutions/03-squaring-solutions.md). The ordered square exposes magnetic coupling; a uniform-field example connects the spin and orbital terms to a cancellation and a positivity bound. Two contrasts separate gauge choice from field strength and free dispersion from interaction choice. The Dirac bridge states the additional dynamics selecting the Pauli model. A final extension recovers the electric time–space commutator and shows what squaring an equation can lose. See the [internal audit](audits/03-squaring-audit.md).

Three of seven chapters and 18 of 42 exercise solutions are developed. The course endpoint remains the seven-chapter text, 42 solutions, integrated closing problem, final audit, and versioned assembly. Next: chapter 4, uncertainty from symmetric and antisymmetric operator products. Final integration and assembly are pending.

## Current reading path

| Chapter | Text | Worked solutions |
|---|---|---|
| 1 | [The geometry of a state](01-geometry-of-state.md) | [Six solutions](solutions/01-state-solutions.md) |
| 2 | [The meaning of quantum phase](02-meaning-of-phase.md) | [Six solutions](solutions/02-phase-solutions.md) |
| 3 | [Squaring quantum operators](03-squaring-operators.md) | [Six solutions](solutions/03-squaring-solutions.md) |

Shared [conventions](conventions.md) and [teaching ledger](ledger.md). The [Q1 research seed](q1-state-phase-geometry.md) is preserved as background, separate from the main reading path.

Verification scripts: [Q1](check_q1.py), [Q2](check_q2.py), [Q3](check_q3.py), [Q4](check_q4.py). Run the current chapter's checks with the following command from the repository root; SymPy is required.

~~~sh
python quantum/check_q4.py
~~~

Q4 checks formal identities and specific constructions, not self-adjointness, approximation error bounds, experimental values, or teaching effectiveness.
