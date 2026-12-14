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

Q5: [chapter 4 — Uncertainty, covariance, and geometric area](04-uncertainty.md) is developed with [six worked solutions](solutions/04-uncertainty-solutions.md). The symmetric and antisymmetric parts of an ordered fluctuation product give the full uncertainty relation. For a qubit, its exact gap factors into the squared area of the observable vectors and the state's mixedness. One spin example distinguishes a zero commutator expectation from compatible observables. Two contrasts separate saturation from minimum uncertainty and pure-qubit equality from larger state spaces. A final transfer recovers chapter 3's orbital magnetic energy floor. See the [internal audit](audits/04-uncertainty-audit.md).

Four of seven chapters and 24 of 42 exercise solutions are developed. The course endpoint remains the seven-chapter text, 42 solutions, integrated closing problem, final audit, and versioned assembly. Next: chapter 5, unitary evolution, conserved quantities, and the geometry of generators. Final integration and assembly are pending.

## Current reading path

| Chapter | Text | Worked solutions |
|---|---|---|
| 1 | [The geometry of a state](01-geometry-of-state.md) | [Six solutions](solutions/01-state-solutions.md) |
| 2 | [The meaning of quantum phase](02-meaning-of-phase.md) | [Six solutions](solutions/02-phase-solutions.md) |
| 3 | [Squaring quantum operators](03-squaring-operators.md) | [Six solutions](solutions/03-squaring-solutions.md) |
| 4 | [Uncertainty, covariance, and geometric area](04-uncertainty.md) | [Six solutions](solutions/04-uncertainty-solutions.md) |

Shared [conventions](conventions.md) and [teaching ledger](ledger.md). The [Q1 research seed](q1-state-phase-geometry.md) is preserved as background, separate from the main reading path.

Verification scripts: [Q1](check_q1.py), [Q2](check_q2.py), [Q3](check_q3.py), [Q4](check_q4.py), [Q5](check_q5.py). Run the current chapter's checks with the following command from the repository root; SymPy is required.

~~~sh
python quantum/check_q5.py
~~~

Q5 checks exact qubit identities, spectral ingredients and attaining states, and differential moments of explicit normalizable continuum states. It does not establish general self-adjoint domains, measurement-disturbance relations, experimental uncertainty, or teaching effectiveness.
