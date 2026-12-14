# Chapter 4 internal audit

Date: 2026-12-13, America/New_York.

Status: **PASS for the stated chapter scope.**
This is internal mathematical and editorial review, not external peer review.

## Scope and baseline

The task was chapter 4 of the bounded quantum volume: one physical question, one worked spin anchor, two contrasts, and six complete solutions. The transfer example reuses chapter 3's magnetic field. It does not open an additional research campaign.

- Quantum parent commit: d2a85a571f06991e86938e717f2dc464989c6cd3.
- Parent tree: d16c853e047a018a561664f03a530509caa75e05.
- Main at the start of this work: ca9d22f5cf841b15b56538ad7683262a8f0ca18d.
- All fifteen local quantum baseline files and AGENTS.md matched their remote Git blob hashes before editing.
- Changes are confined to the quantum directory: the chapter, six solutions, verification script, this audit, and the README, conventions, and ledger.

The volume now has four developed chapters and twenty-four worked exercise solutions. The endpoint remains seven chapters, forty-two solutions, an integrated capstone, final audit, and versioned assembly.

## Physics and mathematics review

A separate reviewer first derived the central formulas independently, then read the actual chapter and all six solutions. The final read-only verdict was PASS, with no blocking mathematical or physical defect.

| Claim | Result and scope |
|---|---|
| Ordered fluctuation product | Correct \(C_{AB}+iM_{AB}\), including the sign and factor of the commutator term |
| Mixed-state Gram proof | Correct use of \(\delta A\sqrt\rho,\delta B\sqrt\rho\) and the Hilbert–Schmidt inner product |
| Full-relation equality | Correct dependence coefficient for \(V_A>0\); zero-variance cases handled separately |
| Simultaneous sharpness | Correct common-eigenspace support condition, without requiring global operator commutation |
| Robertson equality | Correct extra requirement \(C_{AB}=0\) |
| Arbitrary qubit vectors | Correct means, variances, covariance, and commutator expectation |
| Exact gap | Correct \(|\mathbf a\wedge\mathbf b|^2(1-|\mathbf r|^2)\), with positive bivector norm distinguished from geometric square |
| Physical spin units | Correct \(\hbar^2/4\) scaling of second moments and \(\hbar^4/16\) scaling of the gap |
| Pure-qubit saturation | Correct one-dimensional orthogonal-complement proof and explicit degenerate-observable cases |
| Equatorial anchor | All entries in the purity, covariance, variance, and gap calculations check |
| Variance-sum bound | Correct optimal value, eigenvalues, and attaining states for all axis angles |
| Allowed uncertainty region | An attainable sum bound is correctly distinguished from a complete region description |
| Larger-space contrast | Correct normalized first excited oscillator state, ordered moment \(i/2\), and dimensionless gap \(2\) |
| Magnetic transfer | Correct Gaussian moments and signed ordered cross moment \(iq\hbar B/2\) for both signs of \(qB\) |
| Orbital energy | Correct floor and full attainment conditions, including zero means |
| Spin cancellation | Correctly requires a separate spin choice after orbital saturation |
| Nonuniform field | Correct expectation \(\langle B_z\rangle\); no pointwise or RMS replacement |
| State rotation | Correct invariance of the fixed-observable qubit gap under rotations of the Bloch vector |

Three distinct issues remain separated throughout: a vanishing expectation of a nonzero commutator, saturation of a state-dependent inequality, and minimization across different states. The oscillator calculation prevents the pure-qubit equality from being misread as a general purity theorem.

The domain assumptions are sufficient for the explicit smooth rapidly decaying continuum examples. This review does not establish general self-adjointness theorems or a measurement-disturbance relation.

## Pedagogical review

A second reviewer read the complete chapter and all six solutions against the volume plan, convention sheet, preceding state/phase chapters, and the magnetic example. The final verdict was PASS, with no blocking pedagogical correction.

The manuscript has:

1. A guiding question about simultaneous sharpness and the meaning of a zero bound.
2. One equatorial spin family carrying the covariance, commutator, purity, and saturation discussion.
3. Two explicit contrasts: equality versus global minimization, and qubit versus larger-space purity.
4. Six fully answered exercises, including exceptional cases and physical-unit factors.
5. A magnetic transfer that reuses an established example and a bounded bridge to chapter 5.

The finite-dimensional, qubit, one-dimensional oscillator, and two-dimensional magnetic spaces are identified at their transitions. Covariance is tied to measurements on separate identically prepared ensembles through the variance of \(A+B\), without assuming a classical joint distribution of sharp noncommuting observables. The magnetic Gaussian is not presented as a normalizable three-dimensional zero-energy state.

This is an editorial and mathematical assessment of the actual material, not a student study or a measurement of learning improvement.

## Executed exact verification

The verification script was authored separately from the prose, then read and executed by the chapter author.

~~~sh
python quantum/check_q5.py
~~~

Observed author-run output:

~~~text
PASS: 23 exact identities/moment checks; SymPy 1.14.0
  general qubit identities: 6
  spin units: 1
  anchor and limits: 4
  tight sum bound: 6
  pure oscillator contrast: 3
  magnetic Gaussian: 3
Runtime: 1.411 s
Scope: general real qubit coefficients, exact spectral ingredients and attaining states, and differential moments of explicit normalizable continuum states.
Not checked: general self-adjoint domains, measurement-disturbance relations, experimental uncertainty, or teaching efficacy.
~~~

One check is one grouped mathematical identity or moment statement, not a count of individual scalar matrix entries. Runtime is informational and machine dependent.

The qubit calculations use arbitrary real observable and Bloch coefficients. Physical states still require \(|\mathbf r|\le1\); the polynomial identities hold without imposing that inequality symbolically. The sum-bound section checks the exact characteristic polynomial and explicit attaining vectors, with separate collinear and orthogonal limits.

The oscillator section applies \(P=-i\partial_\xi\) to the explicit normalizable first excited wavefunction and evaluates exact Gaussian integrals. It does not replace the canonical commutator by a finite matrix. The magnetic section differentiates the normalized two-dimensional Gaussian and evaluates its moments for both signs of \(qB\). All checked residuals are exact; no floating-point tolerance, random sample, or finite-difference approximation is used.

The initial script run passed. No physical formula or symbolic workaround was changed to obtain a pass. The author rerun also passed.

## Review refinements

Two optional wording improvements were applied after both reviewers read the draft:

- Define \(\sqrt\rho\) as the positive square root of the density operator.
- Say a state rotation “can change” individual moments, accommodating rotations that leave a state or some moments unchanged.

These changes leave all equations and exercise answers intact. The chapter also incorporates the initial source comparison: it names the exact qubit identity's prior art and does not equate an attainable sum bound with a complete uncertainty region.

## Prior art and source coverage

- Schrödinger's 1930 covariance relation: the translated and annotated [authoritative historical text](https://arxiv.org/abs/quant-ph/9903100) was retrieved, including the full covariance determinant relation.
- Mal, Pramanik, and Majumdar, Physical Review A 87, 012105 (2013): the [full preprint](https://arxiv.org/abs/1206.0884) was inspected. Equation (5) is the same qubit area-times-mixedness identity for unit axes. Allowing arbitrary real observable-vector lengths follows by elementary rescaling and is not a research-priority claim.
- The [2013 erratum](https://doi.org/10.1103/PhysRevA.87.039909) was inspected directly. It corrects qutrit equations (10) and (14), not the qubit equation (5).
- Abbott et al., Mathematics 4, 8 (2016): the [article](https://doi.org/10.3390/math4010008) and [preprint](https://arxiv.org/abs/1512.02383) were inspected for the geometric treatment, sum bound, and distinction between attainability and the entire uncertainty region.
- Gutiérrez-Vega, European Journal of Physics 42, 035401 (2021): the [author's institutional record and abstract](https://research.tec.mx/vivo-tec/display/AcademicArticleSCO_85102169184) establish direct conceptual/visual precedent. The full article was not retrieved in this session; detailed proofs here do not rely on an unseen full text.

The chapter's mathematical mechanisms are established. Its intended contribution is the explicit teaching route from geometric multiplication through fluctuation statistics to magnetic energy, with limiting cases, complete solutions, and declared assumptions. No novelty, experimental finding, or measured teaching-effectiveness claim is made.

[Chapter](../04-uncertainty.md) · [Solutions](../solutions/04-uncertainty-solutions.md) · [Checks](../check_q5.py) · [Volume plan](../README.md)
