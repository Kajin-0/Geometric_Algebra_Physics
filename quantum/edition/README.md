# Quantum volume - first edition, version 1.0.0

**Geometric Algebra and Quantum Mechanics**  
*Learning physics through states, phases, and operations*  
Volume II - 13 December 2026

Read the [complete assembled manuscript](Geometric_Algebra_and_Quantum_Mechanics_v1.0.0.md).
It contains a reader guide, all seven core chapters, the integrated ring
capstone, the convention reference, and all 42 worked exercise solutions.
The individual [chapter sources](../README.md) remain editable and are the
authoritative inputs to the assembly.

## Build the manuscript

From the repository root:

~~~sh
python quantum/build_edition.py
~~~

The Markdown build uses Python's standard library. It writes the versioned
manuscript and [build-manifest.json](build-manifest.json). The manifest records
every source and assembly input hash, the ordered mathematical payload,
chapter and solution counts, heading and link counts, and the assembled
Markdown hash.

[route.json](route.json) declares the 17 required source units in reading order.
Every unit is included in full. The builder gives headings unique edition
anchors and resolves local cross-references within the assembled book.
Links to scripts and source records remain links to the quantum branch.
It fails on a missing input, unresolved local link, duplicated anchor,
unexpected solution count, or changed mathematical payload. It does not
rewrite the source chapters or the completed electromagnetism edition.

## Build the reading PDF

~~~sh
python quantum/build_edition.py \
  --pdf output/pdf/Geometric_Algebra_and_Quantum_Mechanics_v1.0.0.pdf
~~~

PDF export requires Pandoc, Matplotlib, Latin Modern fonts, and a configured XeLaTeX or
Tectonic installation. Automatic engine selection checks for the XeLaTeX
format and otherwise uses Tectonic. Tectonic may retrieve TeX resources on a
first build; later builds can reuse its cache.

Use `--pdf-engine xelatex` or `--pdf-engine tectonic` to choose explicitly.
Use `--work-dir /absolute/build/directory` to retain the generated TeX and
compiler logs. Mathematical expressions are typeset with text and vector
glyphs. Before compilation, the builder verifies that Pandoc parsed every
mathematical expression in the same order and with the same payload as the
assembled source.

The capstone's [two-panel figure](../figures/capstone-energy-and-current.svg)
is rebuilt as vector PDF from its [plotting source](../plot_capstone.py).
The builder disables prose superscript/subscript parsing, preserving any
ordinary caret or underscore as text outside mathematical delimiters.

PDF-only adjustments allow line breaks after top-level commas in inline
mathematics, disambiguate a commutator at the start of an aligned formula,
normalize dash punctuation, and give front matter Roman page numbers.
The reviewed mathematical
Markdown remains unchanged. An adjacent `.build.json` report records the
engine versions, PDF and manuscript checksums, mathematical parse check,
and compiler warnings. PDF bytes can differ across font and engine versions.

## Completion boundary

This is the bounded quantum course: seven chapters, 42 worked exercises, one
integrated capstone, and the convention reference. The mathematical and
pedagogical review records are kept outside the student reading path.
Further errata should identify a concrete correction. A new research
investigation or a further volume requires its own scope and endpoint.
