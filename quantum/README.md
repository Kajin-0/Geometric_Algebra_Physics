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
Q1: initial spinor dictionary, triple-product geometry and projected-curvature calculation complete as a research/teaching seed. Neither chapter 1 nor chapter 2 is yet a complete six-exercise teaching draft. Next: develop chapter 1 and quantify the information discarded by a spin direction (including the distinction between incoherent mixtures and coherent superposition), then chapter 2. No automatic expansion beyond this scope.

Read [Q1](q1-state-phase-geometry.md). Verification: [check_q1.py](check_q1.py).
