# Chapter 7 internal audit

Date: 2026-12-13, America/New_York.

Status: **PASS for the stated scope after the Gaussian assumption clarification below.**
This is internal mathematical and editorial review, not external peer review.

## Scope and baseline

The final core chapter connects local phase conventions to electromagnetic curvature and global holonomy. It contains one flux-threaded ring anchor, two contrasts, and six fully solved exercises. The final comparison connects the course's quantum metric to a spatial kinetic quadratic form without assuming autonomous projected dynamics.

- Quantum parent commit: 8e736cfd929b5c4ee0de5c302747376e6d1bb8db.
- Parent tree: 39111f9bbc4e8774b9a47d5e1f1df0db4ed31b5a.
- Main at the start: ca9d22f5cf841b15b56538ad7683262a8f0ca18d.
- All 125 baseline local source files matched remote Git blob hashes before edits, including 27 quantum files and 98 electromagnetism files.
- Four files are new: chapter, solutions, check script, audit. Three quantum files are updated: README, conventions, ledger.

Seven core chapters and 42 worked solutions are now developed. This closes chapter drafting. The integrated closing problem, final consistency audit, and versioned assembly remain the finite completion gate.

## Physics and pedagogical reviews of the actual files

Separate reviewers first assessed the proposed derivations, then read the actual complete chapter and all six solutions. The final reviews found all displayed formulas and the conceptual sequence correct, subject to one explicit assumption correction.

**Required clarification, adopted:** the original Gaussian example specified \(\mathbf A=0\) but left the surrounding scalar potential \(\Phi\) unspecified. The solutions gave absolute free-particle energies. The chapter now explicitly sets \(\mathbf A=0,\Phi=0\), and solution 5 explicitly uses \(H=p^2/(2m)\). With a general unchanged scalar potential, both absolute energies would contain the same additional expectation \(q\langle\Phi\rangle\); their stated difference was already correct.

Both reviewers stated that after this clarification no further physics or pedagogical correction was required. The chapter author applied and checked the exact requested changes. No equation or target identity was altered.

| Topic | Reviewed conclusion |
|---|---|
| Local phase covariance | Correct product rule, \(a'=a+d\lambda\), and signed SI potential transformations |
| Temporal operator convention | \(\mathscr D_t\) is inverse-time; \(D_t=i\hbar\mathscr D_t\) retains chapter 3's energy units |
| Even-GA right action | Fixed \(B_0=Ie_3\), correct right derivative and curvature action, node qualification retained |
| Curvature signs | Correct spatial and time–space commutators, mechanical momenta, and energy-valued commutator |
| Clifford square | Correct magnetic contribution and relation to chapter 3 |
| Jacobi identities | Correct homogeneous Maxwell components under smooth-potential assumptions; no source-law inference |
| Holonomy | Correct endpoint gauge factors and distinction between connection transport and full Schrödinger dynamics |
| Ring model | Fixed laboratory spinor, specified one-dimensional Hamiltonian, and both periodic boundary conditions |
| Ring spectrum and domain | Complete Fourier basis, signed flux parameter, and self-adjoint realization stated and justified |
| Gauge removal | Both boundary conditions transform; noninteger flux gives a twisted domain on a cut |
| Global gauge criterion | The \(U(1)\) factor must be single-valued; a real gauge representative can wind |
| Flux periodicity | Correct relabeling and positive period; no quantization of external flux or full-space gauge equivalence asserted |
| Ring current | Correct charge-current sign, flux derivative, and degenerate branch interpretation |
| Phase imprint | Correct invariant gauge current and physical state-only current shift; Gaussian free assumption now explicit |
| Time-dependent gauge | Correct additional Hamiltonian term; no general instantaneous-spectrum invariance claim |
| EM/Berry connection | Correct coefficient connection, inverse basis/coefficient phases, and loop-phase signs |
| Metric contribution | Exact spatial derivative norm identity and positive kinetic term, with dynamical restrictions explicit |
| Helical spin ray | Correct connection, metric, zero-curvature comparison, and constant-ray endpoint limits |

The pedagogical review confirmed the physical-question-first sequence, the explicit GA/column-spinor bridge, the complete anchor and two contrasts, all six exercise–solution matches, and the finite closing direction. The metric bridge was judged useful because it reconnects a previously defined geometric quantity to a concrete energy cost.

## Executed exact verification

The script was authored separately from the prose, read in full by the chapter author, and executed:

~~~sh
python quantum/check_q8.py
~~~

Observed author-run output:

~~~text
PASS: 36 exact identities/operator checks; SymPy 1.14.0
  local phase and covariance: 5
  curvature and the Clifford square: 7
  native GA right phase: 3
  flux-threaded ring: 9
  gauge versus phase imprint: 5
  electromagnetic and Berry connections: 7
Runtime: 1.836 s
Scope: arbitrary smooth electromagnetic potentials and test fields, native GA right phase, the exact flux-threaded ring, physical phase imprinting, and the projected Berry/EM connection with its metric remainder.
Not checked: quantum or electromagnetic dynamical postulates, global gauge classifications, self-adjointness or spectral completeness proofs, experimental persistent currents, adiabatic error bounds, or teaching efficacy.
~~~

One check is a grouped mathematical statement, not a count of individual matrix entries. Runtime is informational and machine dependent.

Coverage and limits:

- Covariance and curvature use actual ordered derivatives of arbitrary smooth spacetime-dependent potentials and arbitrary test fields. The time-dependent Schrödinger residual is checked, including the scalar-potential transformation.
- The Pauli-representation Clifford square acts on two independent component functions and retains the local magnetic curvature term. Smooth-potential divergence and curl identities and the spatial/mixed Jacobi expressions are checked.
- The native GA checks use a general even matrix representative with four real coefficient functions. The reference first column translates the right \(iZ\) phase to the ordinary complex scalar phase.
- Ring checks retain both endpoint value and derivative conditions, normalized modes, mechanical momentum, spectrum, current from the wavefunction, current from the energy derivative, holonomy, integer winding, period relabeling, and opposite currents at a crossing.
- Symbolic ring modes do not prove self-adjointness or completeness. Solution 3 supplies the Fourier-domain argument for the stipulated model; solution 4 maps that domain under the gauge removal.
- The current transformation is checked on a general smooth real-amplitude/phase patch. The unnormalized current formula and the written product-rule proof also cover zeros of the wavefunction.
- The physical phase-imprint check integrates a normalizable one-dimensional Gaussian exactly. It uses the free kinetic Hamiltonian, matching the corrected prose.
- The Berry comparison keeps arbitrary local tangent coefficients of a normalized qubit section and arbitrary complex coefficient amplitude and derivative. It checks the projected connection, perpendicular derivative, exact norm decomposition, and inverse rephasing. Summing the per-direction identity gives the spatial kinetic form.

No random sample, floating-point tolerance, finite-difference derivative, numerical spectral truncation, or adiabatic approximation is used in these checks.

## Implementation history

The script author's first execution stopped in the general-current calculation. SymPy retained expressions such as the conjugate of a derivative of a declared real function minus that same derivative.

The current implementation was changed from a conjugate taken after differentiation to differentiation of the conjugated smooth field. For real coordinates these are mathematically identical; the latter order lets SymPy apply real-function assumptions before differentiating. The next script-author execution passed all 36 grouped checks, and the chapter-author execution reproduced the pass.

No physical formula, target identity, tolerance, or approximation was changed to produce a passing result. The prose's independent Gaussian assumption clarification is distinct from this symbolic-representation issue.

## Primary sources and retrieval scope

- Gurtler and Hestenes's [author-hosted text](https://davidhestenes.net/geocalc/pdf/Consistency.pdf) was retrieved, and equations (2.11)–(2.13) inspected. They give the right-acting \(i\sigma_3\) kinetic and energy operators and the Pauli square. The chapter converts the comparison to its already stated SI signed-charge conventions and does not adopt unrelated interpretive claims.
- The original Aharonov–Bohm [publisher PDF](https://journals.aps.org/pr/pdf/10.1103/PhysRev.115.485) was retrieved. Section 2's field-excluded paths, loop phase, and multiply connected obstruction were inspected. The chapter's ring is a self-contained exact model of the same holonomy mechanism, rather than a new experimental claim.
- MIT's [Lecture 14 resource description](https://ocw.mit.edu/courses/8-511-theory-of-solids-i-fall-2004/resources/lec14/) explicitly identifies the flux-removal/twisted-boundary relation and verifies the course and instructor. The linked one-page PDF was retrieved, but its text extraction supplied little usable detail. It is used as a prior-art pointer; the chapter's precise signs and operator-domain proof are given independently.
- Jaffe's [original MIT notes](https://ocw.mit.edu/courses/8-06-quantum-physics-iii-spring-2016/3e3e804176b9c697b16abd811b5dfa89_MIT8_06S16_Supplementry.pdf) were retrieved. Section 4's exterior solenoid potential, path phases, and local removal of the potential were inspected. Charge and unit conventions are translated rather than copied.
- Berry's publisher record and abstract establish the 1984 phase result and publication metadata. A [university-hosted scan](https://www.physics.mcgill.ca/~keshav/551III/berryphase2.pdf) was retrieved, but the text extraction exposed its cover metadata rather than the mathematical body. The phase signs in this chapter rely on the volume's explicit horizontal-transport derivation and the coefficient transformation, not on an unread scanned equation.
- Dalibard et al.'s [preprint](https://arxiv.org/pdf/1008.5378) and [author-hosted published article](https://www.phys.ens.psl.eu/~dalibard/publications/2011_RMP.pdf) were retrieved. Equations (6)–(9), the surrounding geometric-potential discussion, and the nearby adiabatic restrictions provide direct precedent. The published record is *Reviews of Modern Physics* 83, 1523–1543 (2011), DOI 10.1103/RevModPhys.83.1523. Their momentum-valued connection is \(-\hbar\mathcal A_{\mathrm B}\) in this volume's sign convention.

These sources establish prior art for the central mechanisms. The exact metric norm split follows from orthogonal projection, and its organization alongside the phase connection is an expository choice. Neither research priority nor learning effectiveness has been demonstrated.

[Chapter](../07-local-phase-and-em.md) · [Solutions](../solutions/07-local-phase-and-em-solutions.md) · [Checks](../check_q8.py) · [Volume plan](../README.md)
