# Research ledger

## Status — 2026-12-13

This is a research notebook supporting a textbook, not a claim of publication priority. Four checkpoints from the exploratory discussions have been consolidated. The derivations are author-level working proofs, not independently audited. No numerical claims from earlier chat messages are relied on unless rerun here.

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

## Verification

On 2026-12-13 a NumPy calculation using default_rng(124) checked 10,000 general electromagnetic fields and 10,000 pairs of null fields in normalized units. The normalized squared singular value discrepancy was 3.775e-15 maximum absolute error; the crossing-angle discrepancy divided by the sum of individual energy densities was 9.291e-16. Reproduce using [checks.py](checks.py). These are consistency checks, not proofs. Other results have not yet been independently or numerically certified.

## Bibliographic leads

The following are starting points for targeted priority checks, not an exhaustive or newly verified bibliography. Do not claim originality until the primary results and hypotheses are compared.

- C. Doran and A. Lasenby, *Geometric Algebra for Physicists* (Cambridge University Press, 2003).
- J. Dressel, K. Y. Bliokh and F. Nori, *Spacetime algebra as a powerful tool for electromagnetism*, Physics Reports (2015).
- I. Białynicki-Birula, *Electromagnetic vortex lines riding atop null solutions of the Maxwell equations* (2004).
- C. G. Torre, *The spacetime geometry of a null electromagnetic field* (2014).
- G. Kaiser, *Electromagnetic inertia, reactive energy, and energy flow velocity* (2011).
- J. Pohjanpelto and S. C. Anco, [Generalized symmetries of massless free fields on Minkowski space](https://arxiv.org/abs/0801.1892).
- Rainich algebraic and differential reconstruction; Robinson null congruences; Bateman constructions.

## Next experiments

1. Rotate the field with a spacetime-dependent rotor. Derive product-rule connection terms explicitly, distinguish active field rotations from passive frame changes, and test covariance with a transformed derivative. In particular distinguish flat pure-gauge connections from spacetime curvature.
2. Return to the open quantitative twist question. Explore bracket generation for real modulation with weighted horizontal Poincaré estimates. Do not assume that such bounds apply to complex Maxwell multipliers: Cauchy–Riemann kernels can obstruct coercivity.
3. Extend the mutual-invariant approach to four or more fields, where pairwise phase sums are constrained and triangle/polygon closure alone is not sufficient.
4. Investigate constitutive maps on bivectors and the distinction between geometric constraints and physical material assumptions.

## Editorial gates

Develop examples and exercises, verify every proof and normalization, compare against established formulations, add primary bibliographic references and promote reviewed material into the main text. Preserve useful known results regardless of novelty. Research novelty and educational value are separate measures.
