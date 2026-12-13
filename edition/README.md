# First edition - version 1.0.0

**Geometric Algebra and Electromagnetism**  
*Learning physics by choosing an operation on the field*  
13 December 2026

Read the [complete assembled manuscript](Geometric_Algebra_and_Electromagnetism_v1.0.0.md).
It contains the reader entrance, five required chapters, the closing
field laboratory, the convention reference, and all thirty worked
solutions. The capstone also includes six closing answer checks.

The editable chapter sources remain under [text](../text).
Optional investigations retain their original paths and evidence status;
they are linked from the course rather than inserted as prerequisites.
Chapter 4 retains the source numbering, with optional §4.3 omitted.

## Build the manuscript

From the repository root:

```bash
python research/build_core_edition.py
```

The Markdown build uses only Python's standard library. It writes the
versioned manuscript and [build-manifest.json](build-manifest.json).
The manifest records source and excerpt hashes, included units, heading
and link counts, and the exact assembled Markdown hash.

[core-route.json](core-route.json) declares the required source routes
using explicit heading markers. The builder fails if a marker is missing
or ambiguous, an input link is broken, or an assembled internal anchor
does not resolve. It never rewrites the chapter sources.

## Build the reading PDF

```bash
python research/build_core_edition.py \
  --pdf output/pdf/Geometric_Algebra_and_Electromagnetism_v1.0.0.pdf
```

PDF export requires Pandoc, Matplotlib, Latin Modern fonts, and either
a configured XeLaTeX installation or Tectonic. The automatic engine
choice checks for the XeLaTeX format; it uses Tectonic if that format
is unavailable. Tectonic may retrieve its TeX resource bundle on the
first build. Subsequent builds can reuse the cache.

Use `--pdf-engine xelatex` or `--pdf-engine tectonic` to select the
engine explicitly. Add `--work-dir /absolute/build/directory` to retain
the generated TeX, compiler logs and vector-figure conversion.

The mathematical expressions are typeset as text and vector glyphs.
The existing chapter-4 figure is rebuilt as a vector PDF from its
original plotting source. PDF export also writes a small adjacent
`.build.json` report with the engine version, PDF checksum and warnings.
Byte-identical PDF output is not promised across font or engine versions.

## Evidence and release boundary

The [full-core audit](../research/core-audit-20261213.md) records the
mathematical and learning reviews, the single capstone terminology
correction, and coverage of the promised outcomes.
The [edition verification record](../research/verification-edition-20261213.txt)
records assembly, mathematical-content preservation, navigation,
rendering and the release checks.

Version 1.0.0 closes the finite first-edition completion campaign.
Future errata or a new edition should identify a concrete new scope;
the optional research archive is not an automatic continuation.
