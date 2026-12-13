# Research ledger

## Status — 2026-12-13

This is a research notebook supporting a textbook, not a claim of publication priority. Seven checkpoints from the exploratory discussions have been consolidated. The latest source-calibrated reconstruction, stability, axion-gradient and boundary-identity calculations have received separate model derivation checks, with exact symbolic certificates for the finite local algebra; this is not external peer review. Earlier unreviewed results retain their stated status. No numerical claims from earlier chat messages are relied on unless rerun here.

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
| GA19 | Source-calibrated constitutive reconstruction from nodal fields: 35 of 36 parameters; twelve separable or nine general closed jets are sufficient and minimal | Exact kernels and integer 35-by-35 minors; explicit nine-jet construction using three-for-four mixing; conditional on actual interior fields, derivatives and calibrated currents |
| GA20 | Fifteen-profile sourced design has optimal common static squared weight 2√2, condition number √(4+3√2), and sharp inverse coefficient 1/√(4−2√2) | Full symbolic Gram polynomial; optimum is within the declared one-parameter family and observer normalization, not universal apparatus optimality |
| GA21 | Real-time full field nodes exactly cancel material-gradient terms; source, node and jet errors obey an explicit least-squares bound | Product-rule proof; alternation norm exactly √3; explicit counterexample rules out approximate-node guarantees without a coefficient-gradient bound |
| GA22 | One mixed field recovers the remaining axion four-gradient iff F wedge F is nonzero; balanced parallel E and cB give condition number one | Exact determinant, inverse and full singular spectrum; requires derivatives of recovered trace-free law; regional internal-data uniqueness up to one constant on connected regions |
| GA23 | Full fixed-frequency phasor nodes give only spatial jets: rank 31 and a five-dimensional invisible family for unrestricted K | Exact 56-by-36 design from all fourteen closed spatial-jet basis elements; wedge-self-adjoint restriction reduces that kernel to scalar identity |
| GA24 | Spacetime adjoint Green identity and boundary-collar diffeomorphism invariance expose the local-to-boundary gap | Established mechanisms; explicit source signs, initial/final caps and fixed-source qualifications; no unrestricted boundary reconstruction theorem |

## Verification

On 2026-12-13 a NumPy calculation using default_rng(124) checked 10,000 general electromagnetic fields and 10,000 pairs of null fields in normalized units. The normalized squared singular value discrepancy was 3.775e-15 maximum absolute error; the crossing-angle discrepancy divided by the sum of individual energy densities was 9.291e-16. Reproduce using [checks.py](checks.py). These are consistency checks, not proofs. The two-probe curvature spectrum was additionally checked on 10,000 general complex-vector pairs using default_rng(125); maximum eigenvalue discrepancy divided by a+b was 1.646e-15. Reproducible in checks.py. Additional verification is recorded by checkpoint below; results without such a record retain their earlier status.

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

### Checkpoint 7 verification

The main text is [chapter 7](../text/07-calibrating-the-medium.md), with three complete companion notes: [source tomography](source-tomography.md), [nodal stability and axion gradients](nodal-stability-and-axion-gradient.md), and [boundary versus local data](boundary-versus-local-data.md). Separate model reviewers checked the three proof areas, and then checked the corresponding main-text sections. The root workspace executed both new scripts successfully. Full outputs and dependency versions are in [verification-checkpoint7-20261213.txt](verification-checkpoint7-20261213.txt).

| Verification | Evidence |
|---|---|
| Minimal twelve separable source/jet data sets | Exact rank 35; integer minor 32768; σmin = 0.3167313660562803; quotient condition number 8.938921715806615 |
| Minimal nine general closed source/jet data sets | Exact rank 35; integer minor 131072; three grouping determinants 2, 2, −2; σmin = 0.17769760098223764; condition number 27.48362876050045 |
| Stable fifteen-profile design | Complete symbolic characteristic polynomial for arbitrary static weight w; at w = 2√2, σmin = 1.0823922002923938 and condition number 2.8709999455101505 |
| Sharp current-error amplification | Norm 0.001 of current error produces reconstruction error 0.0009238795325105953; theoretical bound 0.0009238795325112873 |
| Full first-jet alternation | Exact Alt Altᵀ = 3I; full closed-jet dimension 20 |
| Spatial-only node obstruction | Closed spatial-jet dimension 14; complete observation rank 31; exact five-dimensional kernel; intersection with wedge-self-adjoint class is one-dimensional |
| Axion-gradient map | Exact determinant −(e·b)²; left and right inverse checks; Gram polynomial [λ²−Sλ+(e·b)²]² |
| Limiting backgrounds | Pure electric map rank 2; balanced parallel electric/magnetic map has four equal singular values |
| Approximate-node limitation | Explicit symbolic source Mδ at zero constitutive value and zero field derivatives |

Scripts: [check_source_tomography.py](check_source_tomography.py) and [check_nodal_stability.py](check_nodal_stability.py). The minimality claims count pointwise current readouts with measured first jets, for the unrestricted real local linear law. They do not count boundary illuminations, field samples used to estimate derivatives, or the separately centered preparations needed to scan a region.

The fifteen-profile constants require the specified realized design and normalization. Measured designs require their own singular values. Nodal data alone leave an arbitrary scalar function, not merely a constant; reducing it to a global constant requires the additional nondegenerate-field data and neighboring constitutive calibration. An instantaneous real-time node is not a full phasor node, and the cancellation is not established for dispersive memory.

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

Verified primary sources for checkpoint 7:

- Yu. N. Obukhov and F. W. Hehl, [Measuring a piecewise constant axion field in classical electrodynamics](https://arxiv.org/abs/physics/0504172), Physics Letters A 341, 357–365 (2005). Direct precedent for constant bulk-axion invisibility and interface sensitivity to axion differences.
- C. Guo and G. Bal, [Reconstruction of complex-valued tensors in the Maxwell system from knowledge of internal magnetic fields](https://arxiv.org/abs/1308.5872), Inverse Problems and Imaging 8(4), 1033–1051 (2014). A distinct restricted internal-data problem, with rank hypotheses and a two-derivative loss.
- V. Pohjola, [On quantitative Runge approximation for the time harmonic Maxwell equations](https://arxiv.org/abs/2105.15058), Theorems 1.1–1.2. Approximation of same-medium local solutions, quantitative costs and conditional Cauchy stability under explicit positive-definite Lipschitz coefficient hypotheses.
- S. Holman and V. Torega, [Boundary Recovery of Anisotropic Electromagnetic Parameters for the Time Harmonic Maxwell's Equations](https://arxiv.org/abs/2303.06688), DOI 10.1007/s12220-023-01499-0. Boundary recovery and boundary-fixing diffeomorphism nonuniqueness.
- F. W. Hehl, Y. Itin and Yu. N. Obukhov, [On Kottler's path](https://arxiv.org/abs/1607.06159), section 9.4. Wedge-self-adjoint/skewon-free structure is distinct from ordinary port reciprocity.

The exact nine/twelve/fifteen constructions are recorded as derived finite-dimensional results with unresolved priority. No new force law, axion particle, experimentally realized apparatus, general inverse-boundary theorem, or S5/S6 breakthrough is claimed. Their immediate value is a constructive and falsifiable statement about which local data determine which material properties, with exact failures as well as successful inversions.

## Next experiments

1. Choose a concrete constitutive class and a physically specified internal-source/field-sampling system. Establish control of actual nodal jets or replace them with a realizable design. Propagate bandwidth, finite-difference, node and source calibration errors through the measured matrix; do not infer control from target rank.
2. Pursue restricted spatial/phasor data after the rank-31 obstruction: in a wedge-self-adjoint class only the scalar identity remains invisible. Determine minimal finite designs and their conditioning for that reduced parameter space, keeping port reciprocity distinct.
3. Develop the axion-gradient consistency test: quantify how source, recovered-coefficient derivative and mixed-field errors affect dp and loop integrals. Compare local reconstruction with interface measurements relative to a calibrated reference medium.
4. Extend conformal-energy stability to backgrounds with controlled nonzero null curvature. Retain the weighted background-curvature and endpoint terms; identify which assumptions remove the conformal ambiguity and which merely bound it.
5. Return to the open quantitative twist question. Explore bracket generation for real modulation with weighted horizontal Poincaré estimates. Do not assume that such bounds apply to complex Maxwell multipliers: Cauchy–Riemann kernels can obstruct coercivity.
6. Extend the mutual-invariant approach to four or more fields, where pairwise phase sums are constrained and triangle/polygon closure alone is not sufficient.
7. Investigate derivative, dispersive and nonlinear constitutive response after accounting for exact-form ambiguities. Re-derive the data model before using instantaneous nodal cancellations.

## Editorial gates

Develop examples and exercises, verify every proof and normalization, compare against established formulations, add primary bibliographic references and promote reviewed material into the main text. Preserve useful known results regardless of novelty. Research novelty and educational value are separate measures.
