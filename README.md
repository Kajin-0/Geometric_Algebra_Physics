# Geometric Algebra and Electromagnetism

**A concept-driven introduction to discovering physics through geometric algebra.**

What can we learn from Maxwell's equations by treating the electromagnetic field as a geometric object rather than as two separate three-dimensional vectors?

This developing text is intended for upper-level undergraduates and graduate students in physics and engineering. Familiarity with elementary electromagnetism and vector calculus is helpful; geometric algebra is developed as needed. The aim is not to replace mathematical rigor with notation, but to make the mathematical operations that reveal physical meaning more natural.

The reading path begins accessibly and follows promising consequences into advanced research. Its entry level does not impose a ceiling on mathematical depth or physical significance.

## Reading path

1. [One field, one equation](text/01-one-field.md) — the geometric product, spacetime bivectors, conservation and waves.
2. [Squaring a field](text/02-field-geometry.md) — invariants, nullity, energy flow, and electromagnetic rest frames.
3. [Changing a field](text/03-modulation.md) — duality, exact modulation, local rigidity, twist and confinement.
4. [Combining fields](text/04-superposition.md) — crossing radiation, interference, mutual invariants and nonlinear composition.
5. [Rotating a field](text/05-rotating-fields.md) — covariant differentiation, curvature, and electromagnetic probe observability.
6. [What can light reveal about spacetime?](text/06-what-light-can-reveal.md) — conformal ambiguity, gravitational energy constraints, and constitutive rigidity.
7. [What must we measure to learn the medium?](text/07-calibrating-the-medium.md) — field nodes, minimal source-calibrated reconstruction, error bounds, and the measurable meaning of the pseudoscalar invariant.
8. [Design fields without knowing the material](text/08-designing-the-measurement.md) — prescribed voltage and charge controls, six scalar dielectric readings, uniform conditioning, and virtual nodes for inhomogeneous materials.
9. [What can a field's zero crossing reveal?](text/09-time-energy-and-memory.md) — temporal bivector geometry, optimal measurements, work cycles, hyperbolicity, and the information hidden in material memory.
10. [How can we read a material's memory?](text/10-reading-material-memory.md) — state cancellation, minimal cubic current, two-tone reconstruction, optimal polarization geometry, and the sixth-derivative signature of multiple resonances.
11. [How many resonances can a field reveal?](text/11-how-many-resonances.md) — exact resonance counts, spectral volumes, finite-time model error, robust prediction from noisy moments, and passive continua invisible to every initial derivative.

The first eleven chapters are working drafts. Read them in order or follow a physical question of interest. Advanced companion notes develop [conformal energy rigidity](research/conformal-energy-rigidity.md), [constitutive classification and a finite stability bound](research/constitutive-rigidity.md), and [ideal radiation-probe design](research/chapter5-audit-and-probe-design.md).

Chapter 7 is supported by complete notes on [finite source-calibrated tomography](research/source-tomography.md), [nodal stability and axion-gradient recovery](research/nodal-stability-and-axion-gradient.md), and [the distinction between local and boundary data](research/boundary-versus-local-data.md). Nine general closed field jets are sufficient and minimal for the stated 35-parameter local data problem; a fifteen-profile construction gives a better-conditioned alternative. These are conditional internal-data results, with field-control and measurement assumptions stated explicitly.

Chapter 8 specifies a concrete ideal control model: a dielectric sphere with prescribed quadratic boundary voltages and calibrated uniform charge. [Six scalar internal readings](research/controlled-electrostatic-tomography.md) determine any homogeneous symmetric positive definite permittivity, with a sharp worst-case conditioning choice from known material bounds. [Nine fixed-charge voltage preparations](research/controlled-data-audit.md) extend the method to sufficiently small smooth inhomogeneities using measured internal fields. Further notes cover [virtual Maxwell nodes](research/virtual-nodal-data.md) and [restricted spatial constitutive reconstruction](research/skewon-free-spatial-tomography.md).

Chapter 9 resolves the four spatially hidden constitutive directions using [one nonsimple temporal field derivative](research/temporal-skewon-tomography.md), with sharp conditioning and an [exact tradeoff between temporal profiles and total measurements](research/temporal-data-budget.md). [Prescribed initial excitation data](research/transient-control-and-memory.md) give a conditional control construction. [Work geometry and passive memory](research/skewon-physical-scope.md) distinguish instantaneous skewons from passive gyroscopic dispersion. In the [vacuum spatial-equivalence class](research/vacuum-spatial-hyperbolicity.md), weak hyperbolicity on the measured time slice removes the four hidden instantaneous responses. Explicit passive memory counterexamples show why the material model belongs in the inference.

Chapter 10 identifies a specified passive gyroscopic Lorentz law despite unknown initial polarization. [One smooth cubic current](research/memory-time-reconstruction.md) identifies all six coefficients from a finite exact record, and cubic degree is minimal within the stated fixed-polynomial control class. [Two nonparallel impulses](research/memory-impulse-reconstruction.md) also recover an unknown scalar background by cancelling prior state; three directions handle an anisotropic background. [Two prescribed current tones](research/memory-frequency-reconstruction.md) give a minimal steady-frequency alternative. The impulse analysis finds a sixth-derivative variance certificate for distinct resonances. [State recovery, reset bounds and an explicit passive delay counterexample](research/memory-identifiability-scope.md) delimit what finite records can establish.

Chapter 11 follows the positive common-damping, nongyroscopic resonance mixture. [Exact moment reconstruction](research/resonance-moment-reconstruction.md) needs derivative jumps through order \(4r\) when the count \(r\) is known, and through \(4r+2\) to certify it; both bounds are sharp in the stated ideal data class. The same positive residual that certifies a finite count [bounds the complete incremental field error](research/resonance-resolution-and-noise.md) of an \(r\)-resonance approximation. [Exterior-volume geometry and spectral localization](research/resonance-geometry-and-prior-art.md) give statements that survive measurement error, while [response envelopes](research/resonance-response-envelopes.md) predict observable intervals without deciding an exact count. An advanced passive lognormal continuum has identical initial derivatives to every order but different complete responses, exposing the role of analyticity and spectral support. These are explicit electromagnetic applications of classical moment and quadrature methods, with publication priority for the specialized results unverified.

## Method

Begin with a physical equation, perform a mathematically natural operation, inspect its algebraic consequences, and interpret what they require or prohibit physically. Ask what happens when the relevant object is singular, when an operation is reversed, or when its parameters vary in spacetime. Work through concrete examples before generalizing.

Known results are valuable when their derivations reveal structure. Novel results are welcome but not required. The text distinguishes established physics, derived results whose priority remains open, and conjectures. No result is promoted solely because of novelty or a subjective significance score.

See [research ledger](research/ledger.md) for assumptions, proof status, outstanding checks and future directions. See [AGENTS.md](AGENTS.md) for editorial and research standards.

This is a standalone project, not part of another research campaign. No external numerical validation or independent peer review is implied by the present draft.
