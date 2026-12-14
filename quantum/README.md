# Geometric Algebra and Quantum Mechanics — volume II, v1.0.0

The bounded quantum course is complete. Read the [assembled v1.0.0 manuscript](edition/Geometric_Algebra_and_Quantum_Mechanics_v1.0.0.md), beginning with the [reader guide](00-reader-guide.md). The [edition instructions](edition/README.md) explain how to reproduce the Markdown and reading PDF.

This volume is maintained independently on the quantum-mechanics branch. The electromagnetism v1.0.0 edition is frozen; do not modify it or merge this project into Gedanken. Version 1.0.0 identifies the assembled teaching edition, not external peer review or a research-priority claim.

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

The completed course has seven chapters with one central example, two contrasts and six worked exercises each (42 total), a convention reference, and a closing integrated problem. Dirac theory and multipartite generalization require explicit bridges; ordinary GA is not claimed to derive Born probabilities, spin quantization or quantum dynamics. Established results are used for insight, with research records kept separate from student-facing lessons.

## Status

Q9 closes the course with [one spinor on a flux-threaded ring](capstone.md). The capstone connects the periodic GA rotor, local spin direction, orbital partial trace, concurrence, full uncertainty gap, Berry/electromagnetic comparison phases, current, kinetic energy and exact evolution. Its six closing checks distinguish zero current from stationarity and a coherent preparation from a separable mixture with the same coarse observations.

The [full-volume audit](audits/volume-v1.0.0-audit.md) records the mathematical and pedagogical reviews, two capstone endpoint qualifications and targeted typography corrections. [The complete verification run](audits/verification-v1.0.0.txt) passed all nine scripts: 307 grouped exact checks, including the preserved seed, seven chapters and 43 capstone checks. These counts include overlapping identities and do not establish experimental or teaching effectiveness.

The versioned assembly contains 17 source units: reader guide, seven chapters, capstone, conventions and seven solution files. Its [manifest](edition/build-manifest.json) preserves source/input hashes and checks that every mathematical expression survives assembly in order. The reading PDF has 123 pages, including its title and contents, with a vector capstone figure. The [edition verification record](audits/edition-verification-v1.0.0.json) records the final manuscript/PDF checksums and rendering checks.

## Reading path

| Chapter | Text | Worked solutions |
|---|---|---|
| 1 | [The geometry of a state](01-geometry-of-state.md) | [Six solutions](solutions/01-state-solutions.md) |
| 2 | [The meaning of quantum phase](02-meaning-of-phase.md) | [Six solutions](solutions/02-phase-solutions.md) |
| 3 | [Squaring quantum operators](03-squaring-operators.md) | [Six solutions](solutions/03-squaring-solutions.md) |
| 4 | [Uncertainty, covariance, and geometric area](04-uncertainty.md) | [Six solutions](solutions/04-uncertainty-solutions.md) |
| 5 | [Evolution, generators, and conserved geometry](05-evolution.md) | [Six solutions](solutions/05-evolution-solutions.md) |
| 6 | [Combining systems: local states and joint geometry](06-combining-systems.md) | [Six solutions](solutions/06-combining-systems-solutions.md) |
| 7 | [Local phase, electromagnetic curvature, and global consistency](07-local-phase-and-em.md) | [Six solutions](solutions/07-local-phase-and-em-solutions.md) |

Begin with the [reader guide](00-reader-guide.md), then read the chapters in order and finish with the [integrated capstone](capstone.md). Keep the shared [conventions](conventions.md) nearby. The [teaching ledger](ledger.md) and [Q1 research seed](q1-state-phase-geometry.md) are preserved as background, outside the main reading path.

## Reproduction and completion boundary

Verification scripts: [Q1](check_q1.py), [Q2](check_q2.py), [Q3](check_q3.py), [Q4](check_q4.py), [Q5](check_q5.py), [Q6](check_q6.py), [Q7](check_q7.py), [Q8](check_q8.py), and [capstone](check_capstone.py). From the repository root, run the capstone checks with SymPy installed:

~~~sh
python quantum/check_capstone.py
~~~

Build the manuscript with:

~~~sh
python quantum/build_edition.py
~~~

The [edition instructions](edition/README.md) describe PDF export and its dependencies. The [plot source](plot_capstone.py) evaluates the capstone's exact formulas to reproduce the editable vector figure.

The finite completion gates are satisfied:

- [x] Seven core chapters with 42 complete exercise solutions.
- [x] Reader entrance and shared conventions.
- [x] Integrated capstone with six closing answer checks.
- [x] Full mathematical and pedagogical review, with corrections incorporated.
- [x] Executed verification suite and documented limits.
- [x] Reproducible versioned manuscript and inspected reading PDF.

The first quantum-edition completion campaign is closed. Preserve this edition and its evidence. Future work should identify a concrete erratum or a separately stated new scope and endpoint; no eighth core chapter or new investigation follows automatically.
