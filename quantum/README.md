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

Q8: [chapter 7 — Local phase, electromagnetic curvature, and global consistency](07-local-phase-and-em.md) is developed with [six worked solutions](solutions/07-local-phase-and-em-solutions.md). The product rule leads to a phase-compatible derivative in both column-spinor and even-GA notation. Its commutators recover electric and magnetic curvature, while the Jacobi identity supplies the homogeneous Maxwell identities. The ring anchor gives a flux-dependent spectrum and current and shows how removing the potential transfers its effect into a twisted operator domain. The two contrasts distinguish gauge changes from physical phase imprints, and electromagnetic connections from the Berry connection of a varying internal state. An exact derivative decomposition recovers the quantum metric as a positive kinetic-energy term. See the [internal audit](audits/07-local-phase-and-em-audit.md).

All seven chapters and 42 of 42 exercise solutions are developed. Chapter drafting is complete. The course endpoint still requires the integrated closing problem, final consistency audit, and versioned assembly. Next is that closing integration, using a charged spinor on a flux-threaded ring to connect phase transport, spin–orbital correlations, uncertainty, and kinetic geometry. No additional core chapter is planned.

## Current reading path

| Chapter | Text | Worked solutions |
|---|---|---|
| 1 | [The geometry of a state](01-geometry-of-state.md) | [Six solutions](solutions/01-state-solutions.md) |
| 2 | [The meaning of quantum phase](02-meaning-of-phase.md) | [Six solutions](solutions/02-phase-solutions.md) |
| 3 | [Squaring quantum operators](03-squaring-operators.md) | [Six solutions](solutions/03-squaring-solutions.md) |
| 4 | [Uncertainty, covariance, and geometric area](04-uncertainty.md) | [Six solutions](solutions/04-uncertainty-solutions.md) |
| 5 | [Evolution, generators, and conserved geometry](05-evolution.md) | [Six solutions](solutions/05-evolution-solutions.md) |
| 6 | [Combining systems: local states and joint geometry](06-combining-systems.md) | [Six solutions](solutions/06-combining-systems-solutions.md) |
| 7 | [Local phase, electromagnetic curvature, and global consistency](07-local-phase-and-em.md) | [Six solutions](solutions/07-local-phase-and-em-solutions.md) |

Shared [conventions](conventions.md) and [teaching ledger](ledger.md). The [Q1 research seed](q1-state-phase-geometry.md) is preserved as background, separate from the main reading path.

Verification scripts: [Q1](check_q1.py), [Q2](check_q2.py), [Q3](check_q3.py), [Q4](check_q4.py), [Q5](check_q5.py), [Q6](check_q6.py), [Q7](check_q7.py), [Q8](check_q8.py). Run the current chapter's checks with the following command from the repository root; SymPy is required.

~~~sh
python quantum/check_q8.py
~~~

Q8 checks arbitrary smooth-potential gauge covariance and curvature, the native GA right phase, the flux-threaded ring including both transformed boundary conditions, physical phase imprinting of a normalizable Gaussian, and the projected electromagnetic/Berry connection with its metric remainder. The ring's Fourier-domain argument and global interpretation are written explicitly. Symbolic checks do not establish global gauge classification, self-adjoint domains, experimental persistent currents, autonomous projected dynamics, adiabatic error bounds, or teaching effectiveness.
