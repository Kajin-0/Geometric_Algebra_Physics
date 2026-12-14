# Chapter 6 internal audit

Date: 2026-12-13, America/New_York.

Status: **PASS for the stated chapter scope.**
This is internal mathematical and editorial review, not external peer review.

## Scope and baseline

Chapter 6 extends the spin-only course to two distinguishable qubit subsystems. It contains one exactly solvable interaction anchor, two contrasts, and six complete worked solutions. The required composition and measurement assumptions are stated explicitly.

- Quantum parent commit: 8bbafe46633adddbb0283980d7f05604c69b7d04.
- Parent tree: 2cc228004bd9c6e27970c529aec57d0104dc6756.
- Main at the start and pre-save check: ca9d22f5cf841b15b56538ad7683262a8f0ca18d.
- All 121 baseline local files matched their remote Git blob hashes before edits, including 23 quantum files and 98 electromagnetism files.
- The change set has four new files (chapter, solutions, check script, audit) and three updates (quantum README, conventions, ledger).

Six of seven chapters and 36 of 42 worked solutions are now developed. The bounded endpoint remains seven chapters, forty-two solutions, an integrated capstone, final audit, and versioned assembly. This work does not reopen the completed electromagnetism edition.

## Independent physics review of the actual manuscript

A separate reviewer derived the planned formulas independently, then read the full actual chapter and all six solutions. The final verdict was PASS, with no required physics, sign, normalization, or domain correction.

| Claim | Checked conclusion and boundary |
|---|---|
| Composition | Two commuting local Pauli copies act on the assumed complex tensor product |
| Shared imaginary structure | \(E=(1-I_AI_B)/2\) is a central projector selecting the 32-real-dimensional ideal; \(I_AE=I_BE\) and \((I_AE)^2=-E\) |
| Joint density sectors | Correct \(1/4\) normalization, local moments, joint probabilities, and positivity qualification |
| Partial trace | Correct reduced operators and operational definition; not identified with a physical measurement |
| Purity accounting | Correct Frobenius-norm identity; no additive-entropy interpretation |
| Correlation | \(\Gamma=0\) exactly characterizes products, while separable mixtures can have nonzero \(\Gamma\) |
| Pure-state coefficient matrix | Correct \(\rho_A=WW^\dagger\), \(\rho_B=W^TW^*\), and conjugated Bob Schmidt basis |
| Pure-state entanglement | Correct determinant/concurrence/Bloch-length identities, conditional on joint purity |
| Chapter 4 bridge | Full local uncertainty gap equals observable area squared times concurrence squared for a pure pair; zero-area and physical-spin factors handled |
| Anchor | Correct \(X_AY_B\) sign, all local and joint moments, purity, concurrence, and endpoint states |
| Reduced dynamics | Correct general commutator, column indices, connected-correlation decomposition, and local purity derivative |
| Separable derivative example | Correct \(\dot{\mathbf r}=-\kappa e_z/2\), \(\dot{\mathcal P}_A=-\kappa/4\); conclusion restricted to the stated instant |
| Bell witness | Correct projector, separable bound, anchor detection, and missed \(\Phi^-\) example |
| Conditional states | Correct unnormalized map, branch probability, normalization restriction, and reversed \(Y\) sign |
| Nonselective local operations | Correct complete-Kraus proof; conditional ensembles distinguished from unconditional statistics |

The review found every exercise fully answered. It checked the mathematical scope of the claims and did not constitute an experimental or external peer review.

## Pedagogical review of the actual manuscript

A separate reviewer read the full chapter and all six solutions. The final verdict was PASS, with no blocking pedagogical defect.

The sequence introduces four joint amplitudes and the tensor postulate before the optional real-algebra projector. It then defines measurable joint coefficients before reduction, entanglement, and interaction-dependent local motion. The anchor connects these definitions to a single evolving state. The first contrast separates entangled, separable-correlated, and independent states with the same local statistics. The second separates conditional state assignment, physical joint-state change, and partial trace as a restriction of description.

Two wording refinements were adopted:

1. The initial purity loss is quadratic, while concurrence grows linearly for small positive time. The revised solution names the quantity attached to each order.
2. The repeated-copy indistinguishability statement explicitly refers to independently prepared copies.

The review also confirmed that the bridge to the final chapter distinguishes state-space phase geometry from a connection over physical spacetime. No new chapter or research campaign was added.

## Executed exact verification

The script was authored separately from the prose. The chapter author read it in full, inspected the later single-check addition, and executed the final version:

~~~sh
python quantum/check_q7.py
~~~

Observed author-run output:

~~~text
PASS: 41 exact identities/reduction checks; SymPy 1.14.0
  composite algebra: 3
  joint state and reductions: 6
  local rotations: 1
  general pure states: 5
  entangling anchor: 9
  correlations and reduced dynamics: 5
  correlations and entanglement witness: 5
  local measurements and no signalling: 7
Runtime: 1.376 s
Scope: general two-qubit Fano identities, complex pure-state reductions, exact entangling evolution, correlation-dependent local dynamics, witness formulas, and conditional/nonselective local measurements.
Not checked: the separable fidelity inequality beyond its algebraic ingredients, complete mixed-state entanglement classification, a physical implementation of the coupling, experimental values, or teaching efficacy.
~~~

Each count is one grouped mathematical statement, not an individual matrix entry. Runtime is informational and machine dependent.

Coverage and qualifications:

- All fifteen real density coefficients are retained symbolically. Positivity and unit measurement axes are physical restrictions stated in the text; the polynomial checks do not infer them.
- General pure-state checks retain four arbitrary complex amplitudes. They verify unnormalized polynomial identities before applying the nonzero-norm normalization, avoiding division at a zero vector.
- A continuous local \(z\)-rotation checks the tensor-index convention on an otherwise arbitrary joint state. The general two-sided rotation law has a written proof.
- The general interaction check includes every local field and all nine real couplings, verifying both reduced Bloch equations. The manuscript focuses on Alice's equation and the local purity rate.
- The separable derivative counterexample uses the actual joint Hamiltonian commutator, followed by the partial trace and purity derivative. It is not tested by substituting into the target scalar formula alone.
- The conditional-state check uses the one-sided partial-trace expression. The written argument supplies projector idempotence for a unit axis and the positive-probability normalization condition.
- A fully general complex local Kraus operator checks partial-trace cyclicity. The complete-Kraus sum has a written no-signalling proof. Explicit \(X,Z\) operations check both conditioned and unconditioned cases; the \(Y\) sign follows from the general map and is derived in the solutions.
- The separable witness inequality is proved by Cauchy–Schwarz and convexity. The script checks its algebraic ingredients, anchor values, and explicit failure to detect an orthogonal Bell state.

All residuals are exact. There is no random sample, floating-point tolerance, finite-difference derivative, or numerical entanglement classifier.

## Implementation and review history

The initial script contained 40 grouped checks and passed its first executed run. Once the manuscript included the explicit separable purity-rate counterexample, one focused grouped check was added; the resulting 41-check version passed on its first run. The chapter author's final rerun also passed.

The simplifier uses exact exponential rewriting before expansion and simplification, following the established method in the preceding chapter's script. No formula, target identity, tolerance, or approximation was changed to obtain a pass. No failed physics avenue occurred in this chapter-development task.

Advance review addressed the composite algebra's common imaginary structure, coefficient-matrix transpose, global-purity premise, connected correlation versus entanglement, and nonselective versus conditional operations before the manuscript was written. Both final reviews inspected the actual complete files. The two pedagogical refinements above were incorporated without changing any mathematical conclusion.

## Primary sources and retrieval scope

- Havel and Doran's [author preprint](https://arxiv.org/pdf/quant-ph/0004031), *Geometric Algebra in Quantum Information Processing*, was retrieved. Equation (3.19) and its surrounding discussion directly establish the common-imaginary correlator and dimension reduction; equations (3.28)–(3.29) give the singular-value/Schmidt bridge. The chapter uses its own explicitly declared row-A, column-B coefficient convention.
- Wootters's [author preprint](https://arxiv.org/pdf/quant-ph/9709029), *Entanglement of Formation of an Arbitrary State of Two Qubits*, was retrieved. The pure-state discussion around equations (6)–(8) supplies direct concurrence precedent. The publication record was checked: *Physical Review Letters* 80, 2245–2248 (1998), DOI 10.1103/PhysRevLett.80.2245. The manuscript does not import a pure-state formula as a general mixed-state measure.
- Preskill's original [chapter 2 lecture notes](https://www.preskill.caltech.edu/ph219/chap2_15.pdf), updated July 2015, were retrieved. The passages around equations (2.61)–(2.69) establish the composition and reduced-density construction. Sections 2.4 and 2.5, including the explicit \(Z/X\) ensemble comparison in section 2.5.3, supply the Schmidt and local-statistics context.
- Preskill's original [chapter 3 lecture notes](https://www.preskill.caltech.edu/ph219/chap3_15.pdf) were retrieved. The generalized-measurement completeness discussion and section 3.2.1's operator-sum representation provide the channel framework used in the written local-operation proof.

The composite GA framework, concurrence, reduced-state descriptions, and no-signalling argument are established theory. The interaction decomposition and uncertainty-gap bridge follow from the displayed elementary identities. The chapter makes an expository contribution through their sequence and physical interpretation; it claims neither new physical law nor established research priority. No student study has tested the educational outcome.

[Chapter](../06-combining-systems.md) · [Solutions](../solutions/06-combining-systems-solutions.md) · [Checks](../check_q7.py) · [Volume plan](../README.md)
