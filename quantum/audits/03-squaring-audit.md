# Chapter 3 internal audit

Date: 2026-12-13, America/New_York.

Status: **PASS for the stated chapter scope after the recorded corrections.**
This is internal mathematical and editorial review, not external peer review.

## Scope and baseline

The task was to develop chapter 3 of the seven-chapter quantum volume, with one guiding question, one worked anchor, two contrasts, and six complete solutions. The finished electromagnetism edition is a separate baseline.

- Quantum parent commit: d7477f16fad114b2bf7aea5b3ced712fb42e16f6.
- Parent tree: ce39588749e91ea94e694927a42c38211a82a0e6.
- Main at the start of this work: ca9d22f5cf841b15b56538ad7683262a8f0ca18d.
- All eleven downloaded quantum baseline files matched their remote Git blob hashes before the three navigation/convention/ledger updates.
- Changes are confined to the quantum directory: chapter 3, its solutions and script, this record, and updates to README, conventions, and ledger. Previous chapter text and checks are not edited.

The volume now has three developed chapters and eighteen worked exercise solutions. The remaining gate is still seven chapters, forty-two solutions, an integrated capstone, final audit, and versioned assembly.

## Mathematical review

A separate reviewer first derived the central identities independently, then read the actual chapter and all six solutions. The checks covered the following.

| Claim | Result and scope |
|---|---|
| Momentum commutator | Product rule gives \([\pi_i,\pi_j]=iq\hbar\epsilon_{ijk}B_k\), including the signed charge |
| Pauli/Clifford square | \(K^2=\pi^2-q\hbar\boldsymbol\sigma\cdot\mathbf B\) in the matrix action; the GA field term is \(-q\hbar\mathbf B\) |
| Full spin-independent kinetic square | Includes both \(\nabla\cdot\mathbf A\) and \(2\mathbf A\cdot\nabla\); no unannounced Coulomb gauge |
| Magnetic moment | \(g=2\) for nonzero charge in the chosen factorized model; it is not inferred from GA or gauge covariance alone |
| Electron sign | For \(q=-e\) and \(B>0\), spin parallel to the field has higher spin energy |
| Uniform magnetic field | Ladder sign, oscillator identity, and spin shifts agree for both signs of \(qB\) |
| Gaussian zero mode | Correct normalized two-dimensional Gaussian and selected spin orientation; nonzero orbital kinetic energy |
| Positivity | Written as a self-adjoint square or positive quadratic form, with domain/boundary conditions stated |
| Three-dimensional scope | A constant longitudinal extension is not in \(L^2(\mathbb R^3)\); transverse zero energy is distinguished from a bound state |
| Gauge transformations | Both \(\pi_i\) and \(D_t\) transform covariantly with the stated phase and potential signs |
| Massive factorization | General two-by-two Hermitian obstruction and explicit four-component realization are correct |
| Low-energy reduction | Rest phase and block equations are exact; lower-component elimination is marked as leading order on appropriate states |
| Time–space square | Magnetic sign is positive and electric sign negative in the specified second-order factor order |
| Lost constraint | Explicit normalized periodic-box mode solves the squared equation while its first-order residual is \(2mc^2\Psi\ne0\) |

The review found no remaining sign, factor, or domain defect within the stated scope. It did not prove general self-adjointness theorems, a quantitative remainder bound for the Dirac reduction, or spectral completeness for arbitrary fields.

## Pedagogical review

A second reviewer read the chapter against the preceding two chapters and the finite volume plan, then read all six solutions. It confirmed the explicit transition from a finite two-level spin state to a spatial wavefunction, and from two-component Pauli action to four-component Dirac action.

The principal route is:

1. Product rule and noncommuting kinetic momenta.
2. Ordered Clifford square and magnetic field.
3. Explicit dynamical assumption and spin energy.
4. Uniform-field cancellation and positivity.
5. Pure-gauge and different-interaction contrasts.
6. Dirac reduction and the information lost by squaring.

All six exercises have worked answers to every requested part. The final problem is the advanced transfer exercise. The review found the chapter coherent and bounded, with no need for further expansion. This judgment is about the manuscript's structure and prerequisites; no student study or measured learning improvement has been performed.

## Executed exact verification

The check script was written separately from the chapter prose, then read and rerun by the chapter author.

~~~sh
python quantum/check_q4.py
~~~

Observed output from the author's run:

~~~text
PASS: 26 exact identities/linear-system checks; SymPy 1.14.0
  general differential identities: 5
  gauge covariance: 4
  free relativistic factorization: 2
  uniform-field spectra: 6
  transverse zero modes: 2
  charge and spin interpretation: 1
  spacetime electromagnetic square: 4
  squaring loses a constraint: 2
Runtime: 0.982 s
~~~

One count means one mathematical identity or linear-system check, not one scalar matrix entry. Runtime is informational and machine dependent.

The general square acts on two arbitrary wavefunction components and arbitrary smooth spacetime-dependent potentials. The full second-order Dirac product acts on four arbitrary components. These checks retain derivatives of the potentials and wavefunctions; they do not replace differential operators by commuting symbols. The Landau and Gaussian checks evaluate both \(qB\) signs. All residuals are exact symbolic zeros; no floating-point tolerance, random sampling, or finite-difference approximation is used.

The Gaussian annihilation is checked computationally; its normalization and longitudinal-domain argument are proved in the solution. The script does not prove the physical choice of Hamiltonian, self-adjoint domains, uniform approximation bounds, experimental magnetic moments, or educational efficacy.

During script development, an initial SymPy linear solver call failed on redundant unsimplified complex equations. Expanding those equations and splitting real and imaginary parts resolved the implementation issue. No physical formula was changed to obtain a pass.

## Corrections made before saving

- Replaced ambiguous “central operator-valued coefficients” with the distinction between commuting with the Clifford basis and not commuting with one another.
- Replaced unqualified “translations” with “kinetic-momentum operations.”
- Displayed the Schrödinger equation next to the chosen factorized Hamiltonian.
- Defined \(K_\perp\) at first use.
- Defined the stationary residual energy \(\varepsilon=E-mc^2\).
- Added the proof that any two-component Hermitian spatial Clifford triple spans the traceless Pauli matrices, closing the generality step in the mass-matrix obstruction.
- Used a finite periodic box for the normalized counterexample to the converse of squaring.
- Qualified identification of \(g\) by \(q\ne0\); the minimally coupled neutral model has zero moment without determining \(g\) through a charge-based definition.
- Corrected the Gurtler–Hestenes locator to section 2, especially equation (2.13), and the Tong Landau locator to section 1.4.

These were mathematical clarity and source-location corrections. They did not change the central identities or spectral formulas.

## Prior art and evidential limits

The author-hosted Gurtler–Hestenes paper was inspected directly for the GA reduction and operator square; the signed-charge conventional reduction was compared with Ben Simons's original lecture notes. The Tong reference is a further-reading pointer whose section locator was checked against the indexed primary table of contents; the full Tong PDF was not accessible through the retrieval service in this session.

The Pauli square, minimal Dirac \(g=2\), Landau ladders, and electromagnetic second-order Dirac equation are established results. No new physical law or research-priority claim is made. The present work organizes these results around a physical question and a transferable mathematical operation. The endpoint of this task is the audited chapter and solutions, not a new research campaign.

[Chapter](../03-squaring-operators.md) · [Solutions](../solutions/03-squaring-solutions.md) · [Checks](../check_q4.py) · [Volume plan](../README.md)
