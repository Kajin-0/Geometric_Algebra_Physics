# First edition: scope, learning goals, and completion

**First edition v1.0.0 — completed 2026-12-13.**

The completed first edition is a finite, concept-driven introduction to
geometric algebra through electromagnetism. Discovery checkpoints 1–11
supply its source material. This plan records the learning goals, bounded
scope and satisfied completion gates for version 1.0.0.

## The end goal

Produce a self-contained first edition in which a reader who knows ordinary
undergraduate electromagnetism can begin with

$$\partial F=J$$

and choose a geometric operation that answers a physical question. By the
end, the reader can derive and explain conservation and waves, classify a
field using its square, interpret energy flow and interference, test whether
a proposed field change remains a Maxwell solution, and distinguish an
active physical change from a change of frame.

The reader must also be able to state the assumptions under which an
interpretation is valid. A compact equation by itself is not evidence of
understanding.

**The core has five chapters, a short entrance, and one closing capstone.**
The core ends at a complete field analysis using those five chapters.
Later material investigations are optional application studies. They are
not prerequisites for completing the book.

This was the completion target for the now-closed first-edition campaign. A major new result
is not required to finish it. Deeper reasoning is welcome when it improves
an explanation, proof or example within this scope.

## Fixed core table of contents

| Unit | Physical question | Operation | What the reader must be able to do |
|---|---|---|---|
| Entrance: [Reading the field](text/00-reading-map.md) | What object are we manipulating, and what counts as a physical conclusion? | Distinguish representation, law, and inference | Read the conventions; distinguish spacetime geometry from an observer split |
| 1. [One field, one equation](text/01-one-field.md) | Why do conservation and light propagation belong to the same field equation? | Geometric product, grade separation, differentiation | Recover all four Maxwell equations; derive charge continuity and the sourced wave equation; explain why the wave equation alone is insufficient |
| 2. [Squaring a field](text/02-field-geometry.md) | Can algebra distinguish lightlike local energy flow from a field with a local rest frame? | Square, inverse, stress-energy sandwich | Compute both invariants; distinguish simple, null and invertible fields; interpret energy speed and the rest-frame boost |
| 3. [Changing a field](text/03-modulation.md) | Why can a traveling wave have an arbitrary profile while other local changes require sources? | Product rule, duality, kernel versus inverse | Derive non-null modulation rigidity and the null traveling-profile exception; state their local and global scope |
| 4. [Combining fields](text/04-superposition.md) | How can light fields combine into a field with zero local energy flux? | Sum, anticommutator, commutator, sandwich | Analyze two crossing fields; separate interference in energy from invariant geometry; explain why an algebraic field transformation need not preserve Maxwell's equation |
| 5. [Rotating a field](text/05-rotating-fields.md) | What changes when the frame itself changes from point to point? | Rotor, product rule, covariant derivative, derivative commutator | Derive the connection correction; distinguish active changes from a change of local representation; explain pure-frame zero curvature and an independent nonflat connection |
| Closing [field laboratory](text/field-laboratory.md) | Can the five operations explain one field from start to finish? | Select and combine the tools | Analyze the standing-wave example and its variations; identify the material-state assumption that changes a field-only argument |

The chapter titles and this conceptual endpoint are fixed for the first
edition. New numbered core chapters are not part of the current work.

## Core development and optional branches

The completed core chapters follow the sequence physical question →
mathematical operation → interpretable consequence. The table records
which prerequisites and examples were expanded in the core, and which
advanced investigations remain optional. The final audit confirmed that
this separation works across the complete reading route.

| Chapter | Developed in the core | Kept as a clearly optional extension |
|---|---|---|
| 1 | Oriented-area multiplication; explicit basis examples; relative spatial vectors as spacetime bivectors; the full grade-to-components Maxwell expansion; source normalization | Representation-dependent spectral calculations |
| 2 | Pure electric field and one plane wave as contrasting examples; energy identity; stress-energy map and the nonunique rest observer | Operator/spectral refinements beyond the worked rest-frame construction |
| 3 | Constant duality versus a local change; product rule with every factor; null kernel example; changing one wave versus multiplying a composite field | Candidate-field compatibility; §3.2 full singular spectrum; §§3.3–3.4 twist, general coupled modulation and aperture bounds |
| 4 | Two-field worked examples; bilinear versus Hermitian products; local versus global flux; elementary sandwich identity | §4.3 triangle theorem; Fourier obstruction in §4.5; §4.6 universal pointwise classification |
| 5 | A plane-rotation rotor and half-angle before a local rotor; spatial and temporal active-field residuals; complete representation and curvature product rules; a noncommuting constant connection | §§5.4–5.5 calibrated probes, singular spectra and tetrahedral designs; noncoordinate-frame technical details |

No existing proof or result is discarded merely because it moves off the
core route. Stable source paths and the ledger preserve the investigation.

## The teaching pattern

Each core chapter has:

1. One guiding physical question, with a prediction before the calculation.
2. Only the prerequisites needed for that question, introduced before use.
3. One fully worked central derivation, with a vector/tensor translation
   where it helps the reader check meaning.
4. Two short limiting or contrasting examples.
5. A statement of what the result permits, forbids, or leaves undecided.
6. Six exercises with answers: prediction, derivation, translation,
   counterexample, assumption check, and transfer to a related field.

Examples recur across chapters: a uniform electric field, a single traveling
plane wave, two counterpropagating waves, and a field described in a rotating
frame. A relaxing polarization then illustrates additional material state.
Reusing a small set lets the reader accumulate understanding without learning
a new apparatus for every identity.

The conceptual distinctions that must recur are:

- A spacetime object versus its observer-dependent components.
- Algebraic simplicity, nullity and Clifford invertibility.
- A field solution versus an expression with a nonzero Maxwell residual.
- An active change of field versus a change of representation.
- A pointwise identity versus a regional or total-energy statement.
- The Maxwell field law versus a constitutive law and its internal state.
- A physical property versus what a specified measurement can infer.

## Where do the later discoveries go?

The [concept and result map](CONCEPT_MAP.md) assigns all GA01–GA60 entries
to the core or an optional destination. The application studies are:

1. **Light, scale and geometry:** existing chapter 6.
2. **What measurements reveal about a material:** existing chapters 7–8.
3. **Time, work and stable evolution:** existing chapter 9.
4. **Material memory:** existing chapter 10.
5. **Finite descriptions and the limits of local information:** existing
   chapter 11.

Each study has a short conceptual entry point. Exact profile budgets,
conditioning optima, PDE neighborhoods, classifications and operator-domain
proofs remain available on those branches. An optional branch must never
become a hidden prerequisite of the next core chapter.

The original numbers 6–11 remain source identifiers. They no longer define
the default reading sequence or an indefinitely extending series.

## Definition of done

The first edition is complete when all of the following are true:

- [x] The entrance and five chapters use one convention sheet consistently:
      \(c\), metric signature, pseudoscalar, source normalization and
      observer split.
- [x] Every core derivation is self-contained at the intended entry level.
      No unintroduced SVD, exterior-calculus, GR or inverse-problem theorem
      is needed to follow the next core step.
- [x] Each chapter has its central worked example, two limiting comparisons,
      and six exercises with solutions: 30 core exercises.
- [x] The six capstone questions have checked solutions and test
      interpretation as well as manipulation.
- [x] Every promoted claim has a written proof and a focused sign, units,
      degeneracy and scope review. Claims that cannot pass are corrected,
      qualified or kept in an optional research note.
- [x] Every GA01–GA60 entry has a destination and evidence status.
      Research novelty is not a condition of inclusion.
- [x] The core works as one assembled manuscript, with verified links,
      notation, definitions and cross-chapter dependencies.
- [x] A final reading audit checks the learning outcomes against the
      worked examples and answer key.
- [x] The manuscript and source are saved as a versioned first edition;
      the current completion campaign then closes.

The editorial target is roughly **20,000–30,000 words for the complete core
package**, including orientation, capstone and solutions. This is a scope
guide, not a reason to add filler or omit a necessary explanation.
Optional studies and proof archives do not enlarge the core budget.

## Finite completion sequence

| Pass | Work | Exit condition |
|---|---|---|
| Structure — this consolidation | Freeze the core, map results, mark optional routes, add entrance and worked capstone | Reader can see the endpoint and choose a route; all results have a home |
| Core development | Rewrite chapters 1–5 to the teaching pattern; add convention sheet and answer key | Five chapters and 30 core exercises are complete drafts |
| Focused audit | Review promoted core proofs and capstone; correct signs, units, missing prerequisites and overclaims | Every core claim supported or removed from the required route |
| Assembly and closure | Produce the single manuscript, check navigation and learning outcomes, version the release | Definition of done satisfied; first edition closed |

After structure the three completion passes have all been completed.
Earlier next-experiment directions remain parked. A new trail enters this edition only if it resolves
a concrete error or missing prerequisite in an existing lesson; otherwise
it belongs to a possible later project.

## Current status

**Version 1.0.0 is complete. The first-edition campaign is closed.**

The [assembled manuscript](edition/Geometric_Algebra_and_Electromagnetism_v1.0.0.md)
contains the reader entrance, five required chapter routes, worked
capstone, convention reference and all thirty core solutions.
The six capstone questions retain their answer checks.
The [edition guide](edition/README.md) documents the source map and
reproducible Markdown/PDF build.

Three internal full-core reviews checked foundations, field transformations,
and the complete learning/capstone sequence. They found no material
mathematical blocker. The capstone's two remaining uses of "passive frame"
were changed to "change of local representation" to match chapter 5.
The [core audit](research/core-audit-20261213.md) records the inspected
scope and coverage of the learning outcomes.

An independent assembly check compared all 1,783 parsed mathematical
expressions, including 528 display equations, against the selected
source excerpts. All matched in order and content. The 163 heading IDs
are unique, all 63 internal links resolve, and the thirty prompts,
thirty solutions and six capstone checks are retained.
The [edition verification record](research/verification-edition-20261213.txt)
records document preservation, typesetting and reading-copy checks.
These are internal reviews and reproducible checks, not external peer
review or experimental validation.

| Unit | Release status | Complete solutions |
|---|---|---|
| Entrance and convention reference | Included and reviewed | Not applicable |
| Chapter 1 | Included and reviewed | 6 of 6 |
| Chapter 2 | Included and reviewed | 6 of 6 |
| Chapter 3 | Included and reviewed | 6 of 6 |
| Chapter 4 | Included and reviewed | 6 of 6 |
| Chapter 5 | Included and reviewed | 6 of 6 |
| Closing field laboratory | Included and reviewed | 6 of 6 answer checks |

The required source excerpts contain 26,133 whitespace-separated words
after the terminology correction. The assembled file, including its
short preface and navigation markup, contains 26,619. This is within the
scope guide; no expansion was needed.

The optional source archives remain available and retain their existing
proof/priority status. Their outstanding research questions are not
unfinished requirements of this edition. Further work should address
a concrete erratum or a newly stated project goal, rather than continue
the completion campaign indefinitely.
