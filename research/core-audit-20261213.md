# First-edition core audit

**Date:** 2026-12-13  
**Result:** PASS for mathematical consistency, conceptual dependencies,
exercise coverage and capstone interpretation. Assembly, navigation,
rendering and versioned-release checks remain a separate completion gate.

## Scope and method

This audit follows the finite edition defined in
[BOOK_PLAN.md](../BOOK_PLAN.md): the reader entrance, convention sheet,
five required chapter routes, thirty worked solutions and closing field
laboratory. It tests whether those units work as one learning sequence.
It does not reopen the discovery campaign or promote optional research.

Three separate internal reviews contributed:

| Review | Material inspected | Reported result |
|---|---|---|
| Foundations | Entrance, convention sheet, required chapters 1–2, all twelve corresponding solutions and the foundational capstone calculations | PASS; no material mathematical or prerequisite issue |
| Transformations | Convention sheet, required chapters 3–5, all eighteen corresponding solutions and transitions between these chapters | PASS; no material sign, scope or interpretation issue |
| Learning and capstone | Editorial instructions and plan; entrance, conventions, all five required chapter routes, all thirty solutions and the complete capstone | PASS; one terminology alignment identified and corrected |

The learning/capstone reviewer read the complete required sequence and
manually checked the capstone's Maxwell equations, invariant square,
energy and flux, signed rest boost, standing-wave classifications,
energy conservation, dense-non-null rigidity, active-rotation residual
and polarization work identity. The first two rows record the separate
reviewers' reported inspections; they are not additional work claimed by
the learning reviewer. No broad computational suites were rerun for this
cross-chapter audit.

## Correction made

The only source-text correction from this pass is in
[field-laboratory.md](../text/field-laboratory.md), closing question 6 and
answer check 6. “Passive frame description/change” was replaced by
“change of local representation.”

The displayed equations were already correct. The wording now matches
chapter 5's explicit convention: the adopted map
\(X'=RX\widetilde R\) transforms field, observer, source and derivative
basis together. Ordinary passive coefficient re-expansion in a rotated
basis instead uses the inverse sandwich when packaged in the old basis.
The correction prevents the capstone from blurring that distinction.
Both replacements were inspected in the actual source.

## Learning-outcome coverage

| Required understanding | Teaching and assessment | Finding |
|---|---|---|
| Recover all four Maxwell equations and distinguish spacetime grades from observer-relative sectors | Chapter 1 §1.2, solution 3; capstone question 1 | Complete |
| Derive continuity and propagation while retaining the first-order constraints | Chapter 1 §§1.3–1.4, solutions 2, 4 and 6; capstone question 1 | Complete |
| Distinguish simple, null, zero and invertible fields | Chapter 2 §2.1, solutions 1–3 and 5; capstone question 2 | Complete |
| Interpret energy flow, construct a local rest observer and distinguish its boost from the flux ratio | Chapter 2 §§2.2–2.4, solutions 4–6; chapter 4 solution 3; capstone questions 3–4 | Complete |
| Separate invariant mutual geometry from positive-energy interference | Chapter 2's complex-product comparison; chapter 4 §§4.1–4.2 and solutions 1, 2 and 5 | Complete |
| Test local modulation through the product rule, inverse and null kernel | Chapter 3 §3.1 and all six solutions; capstone question 5 | Complete |
| Distinguish algebraic preservation, physical field change and local representation | Chapters 3–5 and their counterexamples; capstone question 6 | Complete |
| Derive the connection and distinguish frame variation, curvature and one probe's response | Chapter 5 §§5.1–5.3, solutions 2, 5 and 6 | Complete |
| State smoothness, degeneracy, local/global and material-state assumptions | Assumption-check exercises throughout; capstone and its self-contained memory coda | Complete |

No required calculation silently depends on an optional spectral,
reconstruction, exterior-calculus or general-relativity theorem.
Terms introduced only to state a boundary of interpretation are not
used as unproved computational prerequisites.

The repeated examples support the dependency chain. Chapter 2's crossed
field reappears as unequal counterpropagating constituents in chapter 4,
then as a varying local configuration in the capstone. Chapter 4's
fixed-argument rotation counterexample prepares chapter 5's treatment
of the derivative basis. The memory coda supplies its own differential
equation and work identity rather than requiring the later material
studies.

## Existing verification evidence

The chapter-development passes already reproduced the following exact
symbolic checks. These are historical verification results, not reruns
performed during this audit.

| Record | Exact identities | Groups |
|---|---:|---:|
| [Chapter 1](verification-chapter1-20261213.txt) | 125 | 12 |
| [Chapter 2](verification-chapter2-20261213.txt) | 76 | 9 |
| [Chapter 3](verification-chapter3-20261213.txt) | 77 | 10 |
| [Chapter 4](verification-chapter4-20261213.txt) | 81 | 9 |
| [Chapter 5](verification-chapter5-20261213.txt) | 74 | 8 |
| **Chapter total** | **433** | **48** |

The earlier [editorial/capstone record](verification-editorial-20261213.txt)
separately reports fifteen checked symbolic identities. The new audit
adds a continuous reading and interpretation check to this evidence.
These are internal mathematical and editorial reviews, not external
peer review or experimental validation.

## Assembly boundary

The preassembly extraction contains **26,131 whitespace-separated words**:
1,457 in the entrance, 1,293 in the convention sheet, 15,066 across
the required chapter routes, 1,633 in the capstone and 6,682 in the
solutions. This falls within the planned 20,000–30,000-word package;
no expansion is needed to meet the scope guide.

The required extraction omits chapter 2's projector subsection;
chapter 3's candidate-field compatibility and subsequent extensions;
chapter 4 §4.3 and the angular/Fourier and universal-classification
extensions; and chapter 5's noncoordinate-frame note and subsequent
probe material. All remain in their original source files with their
existing evidence status. None was re-audited or promoted here.

At the conclusion of this reading audit, assembly and release were the
next gate. That gate was subsequently completed as version 1.0.0;
the separate [edition verification record](verification-edition-20261213.txt)
records mathematical-content preservation, navigation and rendering.
The two terminology replacements add two whitespace-separated words,
so the final required source excerpts contain 26,133 words. This audit's
preassembly count above describes the text before those replacements.
