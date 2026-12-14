# Chapter 5 internal audit

Date: 2026-12-13, America/New_York.

Status: **PASS for the stated chapter scope.**
This is internal mathematical and editorial review, not external peer review.

## Scope and baseline

The task was chapter 5 of the bounded quantum volume: one guiding physical question, one precessing-spin anchor, two contrasts, and six complete solutions. The chapter returns explicitly to a spin-only qubit and develops evolution, conservation, speed, and chronological composition.

- Quantum parent commit: 6a01a1da8c107f38667c2ceae06c3a4977cd6508.
- Parent tree: 37bc721743f3998eaa6ce2a690f2685b43d8da02.
- Main at the start of this work: ca9d22f5cf841b15b56538ad7683262a8f0ca18d.
- All 117 baseline local files matched their remote Git blob hashes before edits; these included 19 quantum files and the 98-file electromagnetism baseline.
- Changes are confined to the quantum directory: the new chapter, solutions, check script and audit, and updates to README, conventions and ledger.

The volume now has five developed chapters and thirty worked exercise solutions. Its endpoint remains seven chapters, forty-two solutions, an integrated capstone, final audit, and versioned assembly. This task does not reopen the completed electromagnetism edition.

## Independent physics derivation and actual-manuscript review

A separate reviewer independently derived the planned central formulas, then read the complete actual chapter and all six solutions. The final verdict was PASS, with no blocking mathematical, physical, sign, or scope defect and no requested physics correction.

| Claim | Result and scope |
|---|---|
| Hermitian generator | Correct \(H=i\hbar\dot U U^\dagger\), conditional on differentiable unitary dynamics |
| Converse unitarity | Correct finite-dimensional product-derivative argument for Hermitian \(H(t)\) |
| Density evolution | Correct \(\dot\rho=-i[H,\rho]/\hbar\) |
| Stationarity | Correct constant-Hamiltonian commutation criterion |
| Scalar phase and rotor | Correct distinction between \(e^{-i\phi_0}\), the even propagator rotor \(R\), and the even state representative \(S_\psi\) |
| Right-phase bridge | Correct \(S_\psi(t)=R(t)S_\psi(0)e^{-I e_3\phi_0(t)}\) |
| Rotor and Bloch equations | Correct derivative, reverse derivative, cross-product sign, half angles, and zero-generator case |
| Spectrum and purity | Correct preservation under arbitrary unitary conjugation, including driven dynamics |
| Expectation evolution | Correct explicit-time term and commutator sign |
| Conservation | Correct distinction between every-state conservation and one state's constant expectation |
| Heisenberg picture | Correct opposite coefficient-axis rotation and \(H_H=U^\dagger H(t)U\) under general driving |
| Precession anchor | Density, ket phases, time table, probability, purity, energy moments, trace distance, and uncertainty gap agree |
| Mixed half-turn | Correct separation of antipodal interior Bloch vectors from orthogonal supports |
| Energy variance and motion | Exact instantaneous qubit identity, including time-dependent generators |
| Trace-distance speed | Correct factor \(1/2\), bound, and equality/zero cases |
| Pure-state metric | Correct phase removal, \(\Delta H/\hbar\) speed, and chapter 2 metric normalization |
| Endpoint bound | Correct shortest-distance versus path-length argument for the stated qubit geometry |
| Orthogonalization | Correct factor \(\pi/2\), constant-\(H\) condition, attaining example, and zero-variance treatment |
| Target reachability | Correct off-equatorial survival probability and \(\theta=\pi/3\) calculations |
| Observable time scale | Correct nonzero-derivative condition and distinction from a time observable |
| Ordered pulses | Correct products, ket phases, final Bloch vectors and measurable probability difference |
| Different-time commutator | Correct \(i\hbar^2/2\) factor and vector order |
| Time-ordering criterion | Pairwise commutation stated as sufficient, allowing exceptional endpoint equalities |
| Magnetic realization | Correct signed-charge precession, electron direction, torque equation, and spin-only scope |

The review explicitly checked that stationary pure eigenstates are included in equality of the trace-distance speed bound, while stationary mixed states with nonzero generator have positive energy spread and strict inequality. It also checked that a finite lower bound is never promoted to an existence theorem for an orthogonal target.

The physics reviewer did not rerun the script. Its result is an analytical audit of the actual prose, derivations, and solutions.

## Pedagogical review

A second reviewer read the actual chapter and all six solutions against the preceding material, conventions, and finite course plan. The final verdict was PASS, with no blocking pedagogical correction and no requested expansion.

The teaching structure is:

1. A physical question about stationarity, motion, and the meaning of an energy spread.
2. An assumed unitary map and its infinitesimal generator.
3. A rotor derivative and explicit Bloch motion.
4. Spectrum preservation, conservation criteria, and the two pictures.
5. One variable-purity precession anchor reusing chapter 4's uncertainty gap.
6. A stationary mixed-state contrast and a carefully delimited pure-state speed bound.
7. A second contrast showing the physical effect of reversing pulse order.
8. A bridge to composite states without developing the next chapter prematurely.

All six exercises have complete answers to every requested part. The reviews found the main potential confusions resolved: scalar phase versus spatial rotation, generator identification versus a physical dynamical postulate, purity versus energy conservation, selected-state versus all-state assertions, mixed versus pure-state speed, a time bound versus a reachable target, and an integrated Hamiltonian versus its ordered action.

The review assesses the material's reasoning and organization. No student study or measured learning improvement has been performed.

## Executed exact verification

The check script was authored separately from the prose, then read in full and rerun by the chapter author.

~~~sh
python quantum/check_q6.py
~~~

Observed author-run output:

~~~text
PASS: 30 exact identities/propagator checks; SymPy 1.14.0
  general evolution identities: 6
  rotor and picture conventions: 4
  precession anchor: 7
  stationary state contrast: 2
  pure projective speed: 6
  pulse order: 5
Runtime: 0.601 s
Scope: general qubit generator identities, exact finite rotations, uncertainty transport, pure-state tangent geometry, stationary mixed states, and ordered pulses.
Not checked: the general path-length inequality, physical Hamiltonian selection, arbitrary time-ordered solutions, infinite-dimensional domains, experimental values, or teaching efficacy.
~~~

One check means one grouped mathematical statement, not a count of scalar entries. Runtime is informational and machine dependent.

The general generator identities use arbitrary real \(\boldsymbol\Omega,\mathbf r,\mathbf a,h_0\). Physical density operators require \(|\mathbf r|\le1\), and the anchor has \(0\le\eta\le1\); these restrictions are stated in the manuscript rather than inferred by a symbolic polynomial check.

The pure-state checks include both the explicit equatorial orbit with an arbitrary scalar-energy phase and a general sphere section evolving under an arbitrary qubit Hamiltonian. They verify the projected tangent geometry, not only a special rotation. The pulse checks use exact quarter-turn matrices and a general different-time Hamiltonian commutator.

All residuals are exact. No random sample, floating-point tolerance, finite-difference approximation, or finite matrix replacement for a canonical commutator is used.

The global endpoint inequality is proved in the text from the qubit sphere's metric and shortest arc. The script verifies its tangent ingredients and one attaining orthogonalization example; it does not replace that geometric proof.

## Implementation history and review decisions

An initial script run left an exact half-angle trigonometric zero unsimplified in the uncertainty-gap check. A subsequent attempt to add exponential rewriting after trigonometric simplification spent excessive time in the heuristic simplifier and was interrupted. The final normalizer rewrites trigonometric expressions to exact exponentials before expansion and simplification.

This resolved the implementation issue. No physical formula, target identity, numerical tolerance, or approximation was changed to obtain a pass. Both the script author's final execution and the chapter author's independent rerun passed.

The advance reviews identified convention hazards before the prose was written: the even-state right-phase bridge, the driven Heisenberg generator, selected-state conservation, metric factors, target reachability, and spin-only field assumptions. These were incorporated into the initial manuscript. Both final reviews of the actual files passed without requiring an additional physics or pedagogical correction. A typographical error in the convention update was corrected before saving.

## Primary sources and limits of retrieval

- Hestenes's [author-hosted Oersted lecture manuscript](https://davidhestenes.net/geocalc/pdf/OerstedMedalLecture.pdf) was retrieved and the passages around equations (101)–(105) inspected. They establish direct GA precedent for the rotor derivative, spin precession, and magnetic evolution. The chapter uses its own stated SI signed-charge convention and does not adopt unrelated interpretations of literal internal spin motion.
- MIT's original [lecture 7 PDF](https://ocw.mit.edu/courses/8-321-quantum-theory-i-fall-2017/42767c0b651a33268189c7ef1f87630e_MIT8_321F17_lec7.pdf) and [lecture 8 PDF](https://ocw.mit.edu/courses/8-321-quantum-theory-i-fall-2017/579cb61c4eaa494b9adb90830d921099_MIT8_321F17_lec8.pdf) were retrieved directly. The spin-precession/picture and chronological-product discussions provide a conventional comparison.
- The Anandan–Aharonov [publisher record and abstract](https://doi.org/10.1103/PhysRevLett.65.1697) confirm the established energy-uncertainty/projective-length connection and publication details. The [author-hosted scan](https://www.tau.ac.il/~yakir/yahp/yh64) was located, but its full text was not available through the text retrieval used here; a separate full-text mirror also failed. The chapter's detailed equations and metric factors are independently derived and do not rely on an unseen full text.

The rotor dynamics, conservation mechanisms, pure-state speed relation and chronological products are established. The qubit variance/motion decomposition and preserved uncertainty gap follow directly from the displayed elementary formulas. Their instructional use is not a claim of research priority or demonstrated educational effectiveness.

[Chapter](../05-evolution.md) · [Solutions](../solutions/05-evolution-solutions.md) · [Checks](../check_q6.py) · [Volume plan](../README.md)
