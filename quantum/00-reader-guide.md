# Before you begin: learn physics by choosing an operation

What can a mathematical representation help you notice? This book approaches geometric algebra through that question. It begins with a familiar physical system, a spin one-half degree of freedom, and introduces an algebraic operation when it answers a concrete question about the state.

The goal is to learn a habit of reasoning: choose an operation, carry it out, identify the physical information it exposes, and state the assumptions that make the interpretation valid. A shorter formula is useful when it makes that chain easier to see.

## Who is this book for?

The intended reader knows introductory quantum mechanics and is comfortable with complex amplitudes, inner products, two-by-two matrices, probability and expectation values, basic differentiation and integration, and the Schrödinger equation. Familiarity with elementary electromagnetism helps in chapters 3 and 7. No previous course in geometric algebra or differential geometry is required.

The opening chapter constructs the necessary three-dimensional geometric algebra and its Pauli-matrix representation. Later chapters explain each enlargement of the mathematical setting: from a spin alone to a moving spinor, from one subsystem to a tensor product, and from a local derivative identity to an operator with boundary conditions.

This is a conceptually organized companion to quantum mechanics. The Born rule, state space, tensor-product composition, and appropriate dynamical laws are physical inputs. The book shows what geometric manipulations reveal after those inputs have been specified. It does not claim that real algebra alone selects all the postulates of quantum theory.

## The route through seven questions

Read the chapters in order on a first pass. Each core chapter contains a guiding question, a worked central example, two illuminating comparisons and six exercises. Complete solutions follow the main text.

| Chapter | Physical question | Main operation | A conclusion to understand |
|---|---|---|---|
| [1. State geometry](01-geometry-of-state.md) | What does a spin direction retain and discard? | Rotor sandwich, projector, density square | Quotienting global phase, dephasing and ensemble averaging remove different information |
| [2. Quantum phase](02-meaning-of-phase.md) | What do cyclic comparisons reveal? | Ordered products and parallel transport | Pairwise probabilities can miss orientation and geometric phase |
| [3. Operator squares](03-squaring-operators.md) | Where do dispersion and magnetic spin terms enter? | Factorization with noncommuting derivatives | The antisymmetric part of a kinetic square retains magnetic curvature |
| [4. Uncertainty](04-uncertainty.md) | What prevents simultaneous sharp values? | Centered products and a Gram determinant | Covariance and commutator expectation jointly constrain preparation spreads |
| [5. Evolution](05-evolution.md) | What does unitary motion preserve? | Differentiation and rotor evolution | Purity, energy conservation and projective speed answer distinct questions |
| [6. Combining systems](06-combining-systems.md) | What does entanglement change locally? | Tensor products, reductions and correlations | A pure joint state can have mixed reductions; correlations contain information absent locally |
| [7. Local phase and electromagnetism](07-local-phase-and-em.md) | How should nearby phases be compared? | Covariant derivative, curvature and holonomy | A locally removable potential can leave a global boundary twist; ray variation contributes kinetic energy |

Chapter 2's controlled-comparison paragraph gives an operational preview of an auxiliary system. Its formal tensor-product setting is developed in chapter 6; the intervening geometric-phase derivation can be followed directly using projectors and overlaps.

The [closing capstone](capstone.md) uses one charged spinor on a flux-threaded ring to connect these conclusions. Its six answer checks include states with zero current but changing conditional spin, states with nonzero current but a stationary ray, and a mixed preparation that reproduces selected observations of an entangled state.

## Three representations, with an explicit bridge

The same two-level spin calculation may appear in three forms:

| Description | Object | What it makes easy to inspect |
|---|---|---|
| Geometric algebra | Vectors, bivectors, rotors and projectors in \(\mathrm{Cl}(3,0)\) | Orientation, rotation, symmetric and antisymmetric products |
| Column-spinor representation | Complex two-component vectors and Pauli matrices | Amplitudes, components and comparison with standard courses |
| Density-operator representation | \(\rho=(1+\mathbf r\cdot\boldsymbol\sigma)/2\) | Mixed states, accessible statistics and partial traces |

These descriptions are related explicitly. A single three-dimensional rotor represents a pure qubit after a reference ket is chosen. An arbitrary mixed state requires a density operator. Composite systems require the tensor-product bridge in chapter 6. A wavefunction that also depends on position carries more information than a spin-only Bloch vector.

Watch the side on which an operation acts. A physical spin rotation is a left rotor action. A column-spinor phase becomes a right action by the fixed reference bivector in the even-GA representation. Chapter 1 derives the distinction; the convention reference keeps it available later.

## A practical way to work through a section

Before following an equation, say what is being held fixed: the prepared state, its phase convention, the measuring axis, the potential, or the operator domain. Then identify the operation. Are you squaring a density, multiplying projectors in an order, tracing a subsystem, commuting derivatives, or evolving with a Hamiltonian?

After the calculation, ask what the result lets you predict. A purity is a state property. A probability needs a specified measurement. A loop phase needs a comparison prescription. A kinetic-energy identity needs a Hamiltonian or quadratic form. Finally, check one limiting case and one case in which a required assumption fails.

The worked exercises follow this pattern. They include prediction, derivation, translation, counterexample, assumption checking and transfer to a new setting. Attempt the problem before reading its solution; the full derivations are supplied so that an incorrect sign or hidden assumption can be located.

## Four distinctions to keep visible

**Local and global.** A differential identity holds where its fields are smooth. A statement about a ring, a closed surface or a wavefunction domain also needs global information. Chapter 7 makes the difference operational through a flux-dependent spectrum.

**Pure and mixed.** A unit Bloch direction describes a pure spin ray. Shortening the Bloch vector changes the density and its purity. A reduction of a pure composite state can be mixed, and the same reduced state can also arise from a separable mixture. Joint information decides which preparation is present.

**Identity and dynamics.** Multiplying operators or decomposing a derivative can produce an exact identity. Choosing a Hamiltonian, asserting autonomous dynamics in a selected family, or making an adiabatic approximation is a further step. The capstone calculates the perpendicular residual that tests such a projection.

**Representation and physical input.** Geometric algebra reveals useful relations among established quantities. Equivalent matrix, vector and differential-form descriptions can reproduce the same predictions. The educational aim is to make the relations and their physical meaning easier to discover and remember.

## What completion means

By the end, you should be able to translate a pure spinor into a rotor and projector, retain phase information in ordered products, square a kinetic operator without losing commutators, evaluate a full preparation-uncertainty gap, distinguish conserved state geometry from energy conservation, reduce a composite state correctly, and track both local curvature and global phase consistency.

The seven chapters, 42 worked exercise solutions, convention reference and closing capstone form the complete course. More general Dirac geometry, many-body theory and research extensions are possible subsequent subjects; they are not prerequisites left unfinished here.

Keep the [convention reference](conventions.md) nearby when comparing sources. In particular, this volume uses \(\mathcal A_{\mathrm B}=-i\langle u|du\rangle\), so horizontal geometric phase has the sign \(-\oint\mathcal A_{\mathrm B}\). The definitions, rather than an isolated remembered sign, determine every calculation.
