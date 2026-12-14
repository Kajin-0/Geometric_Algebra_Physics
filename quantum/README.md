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

Q6: [chapter 5 — Evolution, generators, and conserved geometry](05-evolution.md) is developed with [six worked solutions](solutions/05-evolution-solutions.md). Differentiating a unitary identifies its Hermitian generator; the qubit generator becomes a rotation plane. The spin-precession anchor connects changing probabilities with conserved purity and uncertainty gap. The first contrast separates stationary mixed-state energy spread from pure-state geometric speed; the second shows why pulse order matters. The speed-limit derivation distinguishes a lower bound from a reachable target. See the [internal audit](audits/05-evolution-audit.md).

Five of seven chapters and 30 of 42 exercise solutions are developed. The course endpoint remains the seven-chapter text, 42 solutions, integrated closing problem, final audit, and versioned assembly. Next: chapter 6, combining systems, joint observables, and entanglement. Final integration and assembly are pending.

## Current reading path

| Chapter | Text | Worked solutions |
|---|---|---|
| 1 | [The geometry of a state](01-geometry-of-state.md) | [Six solutions](solutions/01-state-solutions.md) |
| 2 | [The meaning of quantum phase](02-meaning-of-phase.md) | [Six solutions](solutions/02-phase-solutions.md) |
| 3 | [Squaring quantum operators](03-squaring-operators.md) | [Six solutions](solutions/03-squaring-solutions.md) |
| 4 | [Uncertainty, covariance, and geometric area](04-uncertainty.md) | [Six solutions](solutions/04-uncertainty-solutions.md) |
| 5 | [Evolution, generators, and conserved geometry](05-evolution.md) | [Six solutions](solutions/05-evolution-solutions.md) |

Shared [conventions](conventions.md) and [teaching ledger](ledger.md). The [Q1 research seed](q1-state-phase-geometry.md) is preserved as background, separate from the main reading path.

Verification scripts: [Q1](check_q1.py), [Q2](check_q2.py), [Q3](check_q3.py), [Q4](check_q4.py), [Q5](check_q5.py), [Q6](check_q6.py). Run the current chapter's checks with the following command from the repository root; SymPy is required.

~~~sh
python quantum/check_q6.py
~~~

Q6 checks general qubit generator identities, exact finite rotations, uncertainty transport, pure-state tangent geometry, stationary mixed states, and ordered pulses. It does not prove the general path-length inequality, select a physical Hamiltonian, solve arbitrary time-ordered evolution, or establish infinite-dimensional domains, experimental values, or teaching effectiveness.
