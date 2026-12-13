# Research ledger

## Status — 2026-12-13

This is a research notebook supporting a textbook, not a claim of publication priority. Six checkpoints from the exploratory discussions have been consolidated. The latest connection, conformal and constitutive calculations have received separate model derivation checks; this is not external peer review. Earlier unreviewed results retain their stated status. No numerical claims from earlier chat messages are relied on unless rerun here.

The undergraduate/graduate reading level is an entry point, not a research ceiling. Advanced trails are pursued on their merits and organized into readable chapters and complete proof notes.

| ID | Result | Status / next check |
|---|---|---|
| GA01 | Grade separation of repeated Maxwell derivative; invariants and nullity; stress-energy square and rest-frame boost | Established; check notation consistently in later chapters |
| GA02 | Complex modulation rigidity; local compatibility criterion | Established ingredients / derived presentation; compare Rainich and Bateman literature |
| GA03 | Exact modulation singular spectrum and sharp residual bound | Derived; reproducible numerical check below; priority unresolved |
| GA04 | Null twist obstruction and coupled amplitude–phase residual | Established qualitative ingredients; residual derived; review Frobenius scope and sign conventions |
| GA05 | Sharp temporal and plane-fronted aperture residual bounds | Derived from standard Poincaré inequalities; no claim of universal diffraction or power limit |
| GA06 | Two-field crossing-angle and interference laws | Derived; numerical check below; priority unresolved |
| GA07 | Three-field triangle criterion and attainable proper-energy interval | Derived pointwise; independent proof review and priority check needed |
| GA08 | Commuting vacuum fields; null and non-null sandwich maps | Derived using bivector algebra; known ingredients |
| GA09 | Constant non-null sandwich angular residual and finite-energy obstruction | Derived; independent audit needed |
| GA10 | Universal finite-input pointwise algebraic rigidity | Derived; compare generalized symmetry classification; independent audit needed |
| GA11 | Local rotor product rule, covariant derivative and pure-gauge curvature | Established; chapter 5 distinguishes frame changes from active physical rotations |
| GA12 | Two-probe curvature observability and exact singular spectrum | Separate model proof and full-Gram audit passed; scope clarified: complete calibrated transport responses are assumed, not supplied by Maxwell propagation |
| GA13 | Four-dimensional Hodge invariance and exact conformal Maxwell boundary ambiguity | Established mechanism; fixed two-form/current-three-form convention; boundary metrics match in a neighborhood |
| GA14 | Compact conformal deformation of flat spacetime requires negative averaged null curvature and, under Einstein, negative averaged null energy | Established precedents in Folkestad–Hernández-Cuenca and Ishibashi–Maeda–Mefford; explicit four-dimensional derivation and affine-weight audit |
| GA15 | Sharp inverse-scale contrast/width bound and relaxed-ANEC stability | Derived from the exact averaged identity and Cauchy–Schwarz; sharp smooth-class infimum, not smooth attainment; priority unresolved |
| GA16 | C1 nonlinear derivative-free constitutive laws preserving all vacuum fields are affine with constant axion/admittance and a closed offset | Elementary specialization of known local cohomology; full proof using plane-wave first jets and C1 field-space integration |
| GA17 | Twelve polarized first-jet tests: rank 34 of 36 and sharp constitutive stability coefficient 4−2√2 | Exact symbolic kernel/characteristic-polynomial verification; root independently assembled the block matrix; observer-coordinate normalization explicit |
| GA18 | Four positive-strength null probes are necessary and sufficient for isotropic ideal curvature response | Derived application of established spherical-design geometry; tetrahedron attains condition number 1; transport-data scope retained |

## Verification

On 2026-12-13 a NumPy calculation using default_rng(124) checked 10,000 general electromagnetic fields and 10,000 pairs of null fields in normalized units. The normalized squared singular value discrepancy was 3.775e-15 maximum absolute error; the crossing-angle discrepancy divided by the sum of individual energy densities was 9.291e-16. Reproduce using [checks.py](checks.py). These are consistency checks, not proofs. The two-probe curvature spectrum was additionally checked on 10,000 general complex-vector pairs using default_rng(125); maximum eigenvalue discrepancy divided by a+b was 1.646e-15. Reproducible in checks.py. Other results have not yet been independently or numerically certified.

### Checkpoint 6 verification

All four scripts were executed successfully in the root workspace. Full output and dependency versions are preserved in [verification-20261213.txt](verification-20261213.txt).

| Verification | Evidence |
|---|---|
| General conformal Hodge matrices | 256 random well-conditioned Lorentz metrics; max relative change 1.254217e-15 |
| Hodge square | Max relative error in star squared plus identity 5.800056e-16 |
| Ricci calculation from the metric and Christoffel symbols | Symbolically gives exactly \(2f''/f\) on a null ray for the test family |
| Physical affine tangent | All four geodesic-equation components simplify to zero |
| Integrated curvature test profile | Exact \(-262144\delta^2/45045\); ratio to sharp contrast bound \(65536/45045>1\) |
| Constitutive first-jet matrix | Exact rank 34, two-dimensional kernel, complete characteristic polynomial verified |
| Constant-background coefficient gradients | Exact rank 8 of 8, forcing both four-gradients to vanish |
| Separate two-probe Gram and spectral check | 500 pairs; max normalized error 1.0680128016601864e-15 |
| Tetrahedral null probes | Squared spectrum \((8/3,8/3,8/3)\); max Gram error 8.8817841970012523e-16 |
| Previous three numerical suites | Rerun; previous discrepancies reproduced |

Scripts: [conformal geometry](check_conformal_geometry.py), [constitutive rigidity](check_constitutive_rigidity.py), [probe design](check_probe_design.py). The exact symbolic tests and separate implementations support the derivations. They do not establish publication priority, full physical realizability, or external peer review.

### Interpretation corrected and limitations preserved

Chapter 5's two-probe algebra is correct, but its complete transport responses require additional geometric data. The text now states this before the conditioning formulas. It does not claim that two light beams reconstruct a metric from ordinary Maxwell boundary propagation.

The conformal statement is exact for classical test-field Maxwell equations with a fixed current three-form. It does not hold with every index placement, interior clock, or source normalization fixed simultaneously. The energy obstruction assumes the stated flat reference, exterior matching, completeness and Einstein convention. The ANEC condition is conditional, not asserted universally for arbitrary quantum matter.

The nonlinear constitutive theorem concerns every local solution germ and pointwise laws with no derivatives. Its finite matrix is a first-jet test, not a twelve-illumination boundary-reconstruction theorem. Derivative response can contain exact-form freedoms \(dQ[F]\).

## Bibliographic leads

The following are starting points for targeted priority checks, not an exhaustive or newly verified bibliography. Do not claim originality until the primary results and hypotheses are compared.

- C. Doran and A. Lasenby, *Geometric Algebra for Physicists* (Cambridge University Press, 2003).
- J. Dressel, K. Y. Bliokh and F. Nori, *Spacetime algebra as a powerful tool for electromagnetism*, Physics Reports (2015).
- I. Białynicki-Birula, *Electromagnetic vortex lines riding atop null solutions of the Maxwell equations* (2004).
- C. G. Torre, *The spacetime geometry of a null electromagnetic field* (2014).
- G. Kaiser, *Electromagnetic inertia, reactive energy, and energy flow velocity* (2011).
- J. Pohjanpelto and S. C. Anco, [Generalized symmetries of massless free fields on Minkowski space](https://arxiv.org/abs/0801.1892).
- Rainich algebraic and differential reconstruction; Robinson null congruences; Bateman constructions.

- A. Lasenby, C. Doran and S. Gull, [Gravity, gauge theories and geometric algebra](https://arxiv.org/abs/gr-qc/0405033), Phil. Trans. R. Soc. A 356 (1998), 487–582; DOI 10.1098/rsta.1998.0178. Established precedent for rotor connection and curvature.

Verified primary sources for checkpoint 6:

- J. Côté, V. Faraoni and A. Giusti, [Revisiting the conformal invariance of Maxwell's equations in curved spacetime](https://arxiv.org/abs/1905.09968), General Relativity and Gravitation 51, 117 (2019).
- Å. Folkestad and S. Hernández-Cuenca, [Conformal Rigidity from Focusing](https://arxiv.org/abs/2106.09037), Classical and Quantum Gravity 38, 215005 (2021), especially Eq. (3.1) and Theorems 1–2.
- A. Ishibashi, K. Maeda and E. Mefford, [Achronal averaged null energy condition, weak cosmic censorship, and AdS/CFT duality](https://doi.org/10.1103/PhysRevD.100.066008), Physical Review D 100, 066008 (2019), Eq. (3.39): direct prior art for the negative-square averaged-curvature mechanism.
- S. C. Anco and D. The, [Symmetries, conservation laws, and cohomology of Maxwell's equations using potentials](https://arxiv.org/abs/math-ph/0501052), Acta Applicandae Mathematicae 89, 1–52 (2005), Theorem III.1: direct broad precedent for closed local constitutive expressions.
- P. Delsarte, J. M. Goethals and J. J. Seidel, [Spherical codes and designs](https://doi.org/10.1007/BF03187604), Geometriae Dedicata 6, 363–388 (1977), section 5: the established design framework.

No S5/S6 originality claim follows from these precedents or from the new numerical checks. The finite-probe spectral certificate and the quantitative contrast estimates are preserved for their explicit proofs, interpretability and possible further use, with priority unresolved.

## Next experiments

1. From local first-jet tests to accessible data: determine which controlled boundary experiments can stably constrain the constitutive equivalence class. Separate local algebra, PDE controllability, measurement norms, bandwidth and geometric uncertainty.
2. Extend conformal-energy stability to backgrounds with controlled nonzero null curvature. Retain the weighted background-curvature and endpoint terms; identify which assumptions remove the conformal ambiguity and which merely bound it.
3. Return to the open quantitative twist question. Explore bracket generation for real modulation with weighted horizontal Poincaré estimates. Do not assume that such bounds apply to complex Maxwell multipliers: Cauchy–Riemann kernels can obstruct coercivity.
4. Extend the mutual-invariant approach to four or more fields, where pairwise phase sums are constrained and triangle/polygon closure alone is not sufficient.
5. Investigate derivative, dispersive and nonlinear constitutive response after accounting for exact-form ambiguities. A specified measurement protocol is needed before claiming physical identifiability.

## Editorial gates

Develop examples and exercises, verify every proof and normalization, compare against established formulations, add primary bibliographic references and promote reviewed material into the main text. Preserve useful known results regardless of novelty. Research novelty and educational value are separate measures.
