# Geometric Algebra and Electromagnetism

**Learn to discover physical meaning by choosing an operation on the field.**

Why do conservation and waves come from the same equation? What does
squaring a field tell us about radiation and energy flow? Which changes
preserve a solution? Why does a rotating description introduce a connection?

This text answers those questions through geometric algebra,
with ordinary electromagnetism as the physical context. It is intended for
upper-level undergraduates and graduate students. The entry point assumes
vector calculus and elementary electromagnetism; the algebra is introduced
as it becomes useful.

## First edition complete - version 1.0.0

The first edition is a complete, bounded course: **five core chapters,
one reader entrance, a convention reference, a worked closing capstone,
and thirty complete exercise solutions**. The capstone adds six closing
questions with answer checks.

Read the [single assembled manuscript](edition/Geometric_Algebra_and_Electromagnetism_v1.0.0.md).
It follows the required conceptual route and collects the answer key
after the capstone. The [edition guide](edition/README.md) explains its
source map and reproducible PDF build. The
[build manifest](edition/build-manifest.json) records source and manuscript
hashes.

The final [core audit](research/core-audit-20261213.md) checks the
mathematical conventions, physical scope, prerequisite chain and learning
outcomes. The [edition verification record](research/verification-edition-20261213.txt)
checks assembly, equations, navigation and the reading PDF.
All 30 core solutions are included:
[chapter 1](text/solutions/01-one-field-solutions.md),
[chapter 2](text/solutions/02-field-geometry-solutions.md),
[chapter 3](text/solutions/03-modulation-solutions.md),
[chapter 4](text/solutions/04-superposition-solutions.md), and
[chapter 5](text/solutions/05-rotating-fields-solutions.md).

**The first-edition completion campaign is closed.** Optional investigations
remain available with their existing evidence status. Future errata or a
new edition can have a separately stated goal; they are not required to
finish this course. [BOOK_PLAN.md](BOOK_PLAN.md) records the completed
definition of done.

## Start here

Read [Reading the field](text/00-reading-map.md) for the conceptual map,
conventions and distinctions that recur throughout the book. Keep the
[convention sheet](text/conventions.md) available as a reference.

| Core chapter | Physical question | Main operation |
|---|---|---|
| [1. One field, one equation](text/01-one-field.md) | Why do conservation and propagation belong together? | Differentiate and separate grades |
| [2. Squaring a field](text/02-field-geometry.md) | When does a field have a local rest frame? | Square, invert, and inspect stress-energy |
| [3. Changing a field](text/03-modulation.md) | Which amplitude or polarization changes remain source-free? | Product rule; kernel versus inverse |
| [4. Combining fields](text/04-superposition.md) | How can light fields combine into zero local energy flux? | Superposition and mutual products |
| [5. Rotating a field](text/05-rotating-fields.md) | What distinguishes a physical rotation, a frame change and curvature? | Rotor, connection and derivative commutator |

Each chapter marks its core route and optional extensions. The core ends
with the [field laboratory](text/field-laboratory.md): a worked standing-wave
analysis connecting Maxwell constraints, invariants, local energy flow,
modulation and a changing frame. It includes six closing questions with
answer checks, plus a short material-memory coda.

## Choose an optional application by its physical question

The later investigations remain available. Their original chapter numbers
are stable source identifiers, not an obligatory continuation of the core.

| Application | Conceptual entry | Full study |
|---|---|---|
| What can light reveal about geometry? | Invariance limits what observations determine; causal structure and absolute scale differ | [Light and spacetime](text/06-what-light-can-reveal.md) |
| What measurements reveal a material? | Separate Maxwell's law from a material law; use a field node to simplify the product rule | [Calibrating a medium](text/07-calibrating-the-medium.md) and [designing measurements](text/08-designing-the-measurement.md) |
| What do time and work reveal? | A derivative has its own field geometry; work depends on paths; material state can survive a field zero | [Time, energy and memory](text/09-time-energy-and-memory.md) |
| How can a field reveal stored material state? | Differentiate to eliminate a hidden coordinate, then recover what was lost | [Reading material memory](text/10-reading-material-memory.md) |
| When is a simple material model adequate? | Geometric closure, positive residuals and the distinction between exact count and useful approximation | [How many resonances?](text/11-how-many-resonances.md) |

The [concept and result map](CONCEPT_MAP.md) places all 60 recorded results
in the core, an extension, or an application study. Full proofs, quantitative
protocols and reproducible checks remain linked from those sources.

## How the text is developed

Begin with a physical question. Apply a natural mathematical operation.
Inspect the identity, kernel or obstruction it produces. Interpret the
answer, then test a limiting case and a possible misconception.

The same fields recur so the reader can accumulate understanding: a
uniform electric field, a traveling wave, two counterpropagating waves, and
a field in a rotating frame. Known results are valuable when their
derivations make the structure clearer.

Geometric algebra does not supply different physical predictions from an
equivalent correct vector, tensor or differential-form formulation. Its
value here is in the operations and connections it makes natural. The
text distinguishes established results, derived specializations with
unverified priority, and open questions.

The [research ledger](research/ledger.md) preserves assumptions, proof
status, corrections and verification. [AGENTS.md](AGENTS.md) records the
current editorial rules. Internal mathematical checks are not external peer
review or experimental validation.

This is a standalone project.
