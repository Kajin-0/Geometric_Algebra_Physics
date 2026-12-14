#!/usr/bin/env python3
"""Assemble the finite quantum volume without rewriting its source chapters.

Run at the repository root:
    python quantum/build_edition.py
    python quantum/build_edition.py --pdf output/pdf/Geometric_Algebra_and_Quantum_Mechanics_v1.0.0.pdf

Markdown assembly uses only the Python standard library. PDF export needs
Pandoc, Latin Modern fonts, and a configured XeLaTeX or Tectonic installation.
The Markdown manifest records exact source hashes and an ordered mathematical
payload check. PDF export additionally verifies Pandoc's parsed mathematics.
"""
from __future__ import annotations

import argparse
from datetime import date
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import quote, unquote


ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "quantum" / "edition"
CONFIG = EDITION / "route.json"
MARKDOWN_FORMAT = "markdown+tex_math_dollars+header_attributes-superscript-subscript-implicit_figures"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def slug(text: str) -> str:
    """Source heading identifiers used by the repository's local links."""
    text = re.sub(r"\\[()[\]]", "", text).lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"\s+", "-", text.strip())


def math_delimiters(text: str) -> str:
    """Normalize only delimiters in the assembled copy."""
    text = re.sub(r"(?m)^\$[ \t]*$", "$$", text)
    text = text.replace(r"\[", "$$").replace(r"\]", "$$")
    return text.replace(r"\(", "$").replace(r"\)", "$")


def math_payloads(text: str) -> list[tuple[str, str]]:
    """Return mathematical source in document order after delimiter normalization.

    The source course uses inline dollars and double-dollar display math, without
    literal dollar prices or code blocks containing mathematical delimiters.
    A change to that convention must update this scanner explicitly.
    """
    text = math_delimiters(text)
    payloads = []
    pattern = re.compile(r"\$\$(.*?)\$\$|(?<!\$)\$(?!\$)([^$]*?)(?<!\\)\$(?!\$)", re.DOTALL)
    for match in pattern.finditer(text):
        kind = "DisplayMath" if match.group(1) is not None else "InlineMath"
        payload = match.group(1) if kind == "DisplayMath" else match.group(2)
        payloads.append((kind, payload.strip()))
    if text.count("$$") % 2:
        raise ValueError("Unbalanced display-math delimiters.")
    return payloads


def headers(text: str, unit_id: str) -> tuple[str, dict[str, str]]:
    """Prefix every heading anchor, retaining heading text and source order."""
    seen: dict[str, int] = {}
    anchors: dict[str, str] = {}
    lines = []
    first = True
    fenced = False
    for line in text.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            fenced = not fenced
        match = None if fenced else re.match(r"^(#{1,6})\s+(.+)$", line)
        if not match:
            lines.append(line)
            continue
        level, title = match.groups()
        if re.search(r"\{#[^}]+\}\s*$", title):
            raise ValueError(f"Source heading already has an explicit anchor: {unit_id}.")
        source_slug = slug(title)
        number = seen.get(source_slug, 0)
        seen[source_slug] = number + 1
        local_slug = source_slug if number == 0 else f"{source_slug}-{number}"
        anchor = unit_id if first else f"{unit_id}-{local_slug}"
        anchors[local_slug] = anchor
        if first:
            if len(level) != 1:
                raise ValueError(f"Unit must open with a top-level heading: {unit_id}.")
            anchors[""] = anchor
        first = False
        lines.append(f"{level} {title} {{#{anchor}}}")
    if first:
        raise ValueError(f"No heading found for {unit_id}.")
    return "\n".join(lines) + "\n", anchors


def assemble(config: dict) -> tuple[Path, dict]:
    """Include every source unit in full, checking links and mathematical fidelity."""
    units = config["units"]
    pieces, maps, sources = {}, {}, {}
    expected_math = []
    solution_counts = {}
    chapter_count = 0
    for unit in units:
        source_path = (ROOT / unit["path"]).resolve()
        source_path.relative_to(ROOT)
        raw = source_path.read_text(encoding="utf-8").strip() + "\n"
        prepared, anchors = headers(raw, unit["id"])
        pieces[source_path] = prepared
        maps[source_path] = anchors
        payloads = math_payloads(raw)
        expected_math.extend(payloads)
        sources[unit["path"]] = {
            "unit": unit["id"], "kind": unit["kind"],
            "source_sha256": sha256(source_path.read_bytes()),
            "included_text_sha256": sha256(raw.encode()),
            "whitespace_words": len(raw.split()),
            "math_expressions": len(payloads),
        }
        if unit["kind"] == "chapter":
            chapter_count += 1
        if unit["kind"] == "solutions":
            count = len(re.findall(r"(?m)^## [1-6]\.\s", raw))
            if count != 6:
                raise ValueError(f"Expected six solution sections: {unit['path']}: {count}.")
            solution_counts[unit["path"]] = count
    if chapter_count != 7 or sum(solution_counts.values()) != 42:
        raise ValueError("The bounded volume requires seven chapters and 42 solutions.")

    relative_links = 0
    internal_links = 0
    externalized_links = 0

    def rewrite(text: str, source_path: Path) -> str:
        def link(match):
            nonlocal relative_links, internal_links, externalized_links
            bang, label, url = match.groups()
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url):
                return match.group(0)
            path, mark, fragment = url.partition("#")
            target = (source_path.parent / unquote(path)).resolve() if path else source_path
            target.relative_to(ROOT)
            if not target.is_file():
                raise ValueError(f"Broken source link: {source_path}: {url}.")
            relative_links += 1
            if bang:
                destination = os.path.relpath(target, EDITION)
            elif target in maps:
                if fragment not in maps[target]:
                    raise ValueError(f"Unresolved source heading: {source_path}: {url}.")
                destination = "#" + maps[target][fragment]
                internal_links += 1
            else:
                relative = target.relative_to(ROOT).as_posix()
                destination = f"{config['repository']}/blob/{config['branch']}/{quote(relative)}"
                if mark:
                    destination += "#" + fragment
                externalized_links += 1
            return f"{bang}[{label}]({destination})"
        return re.sub(r"(!?)\[([^\]]*)\]\(([^)]+)\)", link, text)

    human_date = date.fromisoformat(config["date"]).strftime("%d %B %Y").lstrip("0")
    meta = (
        "---\n"
        f'title: "{config["title"]}"\n'
        f'subtitle: "{config["subtitle"]}"\n'
        f'date: "Volume II - First edition - Version {config["version"]} - {human_date}"\n'
        "lang: en-US\n"
        "---\n\n"
    )
    chunks = [rewrite(pieces[(ROOT / unit["path"]).resolve()], (ROOT / unit["path"]).resolve())
              for unit in units]
    manuscript = math_delimiters(meta + "\n\n".join(chunks)).strip() + "\n"
    found_ids = re.findall(r"\{#([^}]+)\}", manuscript)
    if len(found_ids) != len(set(found_ids)):
        raise ValueError("Duplicate edition heading IDs.")
    refs = re.findall(r"\]\(#([^)]+)\)", manuscript)
    missing = sorted(set(refs) - set(found_ids))
    if missing:
        raise ValueError(f"Broken edition anchors: {missing}.")
    actual_math = math_payloads(manuscript)
    if actual_math != expected_math:
        raise ValueError("Assembly changed, omitted, or reordered mathematical source.")

    output = EDITION / f"Geometric_Algebra_and_Quantum_Mechanics_v{config['version']}.md"
    output.write_text(manuscript, encoding="utf-8")
    math_bytes = json.dumps(expected_math, ensure_ascii=False, separators=(",", ":")).encode()
    manifest = {
        "version": config["version"], "date": config["date"],
        "source_base_commit": config["source_base_commit"],
        "source_branch": config["branch"],
        "required_units": len(units), "chapters": chapter_count,
        "core_solutions": sum(solution_counts.values()),
        "capstone_units": sum(u["kind"] == "capstone" for u in units),
        "source_whitespace_words": sum(v["whitespace_words"] for v in sources.values()),
        "assembled_whitespace_words": len(manuscript.split()),
        "headings": len(found_ids), "internal_link_occurrences": len(refs),
        "rewritten_source_relative_links": relative_links,
        "rewritten_internal_links": internal_links,
        "externalized_source_links": externalized_links,
        "mathematical_fidelity": {
            "all_payloads_identical_in_order": True,
            "expressions": len(expected_math),
            "display": sum(k == "DisplayMath" for k, _ in expected_math),
            "inline": sum(k == "InlineMath" for k, _ in expected_math),
            "payload_sha256": sha256(math_bytes),
        },
        "manuscript": output.name,
        "manuscript_sha256": sha256(output.read_bytes()),
        "sources": sources,
        "solution_counts": solution_counts,
        "assembly_inputs": {
            p: sha256((ROOT / p).read_bytes()) for p in [
                "quantum/edition/route.json",
                "quantum/edition/pdf-preamble.tex",
                "quantum/build_edition.py",
                "quantum/plot_capstone.py",
                "quantum/figures/capstone-energy-and-current.svg",
            ]
        },
    }
    (EDITION / "build-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return output, manifest


def parsed_math(markdown: Path) -> list[tuple[str, str]]:
    run = subprocess.run(
        ["pandoc", str(markdown), "--from=" + MARKDOWN_FORMAT, "--to=json"],
        check=True, capture_output=True, text=True,
    )
    document = json.loads(run.stdout)
    found = []

    def walk(node):
        if isinstance(node, dict):
            if node.get("t") == "Math":
                kind, payload = node["c"]
                found.append((kind["t"], payload.strip()))
            else:
                for value in node.values():
                    walk(value)
        elif isinstance(node, list):
            for child in node:
                walk(child)
    walk(document["blocks"])
    return found


def inline_breaks(match: re.Match) -> str:
    """Allow line breaks after top-level commas in long inline mathematics."""
    depth = 0
    result = []
    for character in match.group(1):
        if character == "{":
            depth += 1
        elif character == "}":
            depth -= 1
        result.append(character)
        if character == "," and depth == 0:
            result.append(r"\allowbreak ")
    return r"\(" + "".join(result) + r"\)"


def xelatex_passes(tex: Path, work: Path) -> list[str]:
    history = []
    previous = None
    for attempt in range(1, 5):
        print(f"PDF typesetting pass {attempt}", flush=True)
        run = subprocess.run([
            "xelatex", "-interaction=nonstopmode", "-halt-on-error",
            "-file-line-error", "-output-directory=" + str(work), str(tex)
        ], cwd=work, text=True, capture_output=True)
        (work / f"xelatex-pass-{attempt}.txt").write_text(run.stdout + run.stderr)
        if run.returncode:
            raise RuntimeError("XeLaTeX failed:\n" + run.stdout[-4000:] + run.stderr)
        state = b"".join((work / f"manuscript.{ext}").read_bytes()
                         for ext in ["aux", "toc", "out"]
                         if (work / f"manuscript.{ext}").exists())
        digest = sha256(state)
        history.append(digest)
        if digest == previous:
            break
        previous = digest
    else:
        raise RuntimeError("PDF references did not settle within four passes.")
    return history


def export_pdf(markdown: Path, output: Path, work: Path, engine: str = "auto") -> dict:
    """Typeset text and vector mathematical glyphs; preserve source expressions."""
    work.mkdir(parents=True, exist_ok=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    expected = math_payloads(markdown.read_text())
    ast_math = parsed_math(markdown)
    if ast_math != expected:
        mismatch = next((i for i, pair in enumerate(zip(ast_math, expected))
                         if pair[0] != pair[1]), min(len(ast_math), len(expected)))
        raise ValueError(f"Pandoc mathematics differ from source at expression {mismatch}: "
                         f"{len(ast_math)} parsed versus {len(expected)} source.")
    module_path = ROOT / "quantum" / "plot_capstone.py"
    spec = importlib.util.spec_from_file_location("quantum_capstone_figure", module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    figure = work / "capstone-energy-and-current.pdf"
    module.save_figure(figure)
    text = markdown.read_text().replace(
        "../figures/capstone-energy-and-current.svg", figure.as_posix())
    prepared = work / "manuscript.md"
    prepared.write_text(text)
    tex = work / "manuscript.tex"
    command = [
        "pandoc", str(prepared), "--from=" + MARKDOWN_FORMAT,
        "--to=latex", "--standalone", "--top-level-division=chapter",
        "--toc", "--toc-depth=2",
        "--variable=documentclass:report", "--variable=classoption:oneside",
        "--variable=fontsize:11pt",
        "--variable=mainfont:Latin Modern Roman",
        "--variable=sansfont:Latin Modern Sans",
        "--variable=monofont:Latin Modern Mono",
        "--variable=geometry:letterpaper,margin=0.85in,headsep=0.22in",
        "--variable=colorlinks:true",
        "--include-in-header=" + str(EDITION / "pdf-preamble.tex"),
        "--resource-path=" + str(EDITION),
        "--output=" + str(tex),
    ]
    pandoc_run = subprocess.run(command, check=True, capture_output=True, text=True)
    typeset = re.sub(r"\\\((.*?)\\\)", inline_breaks, tex.read_text(), flags=re.DOTALL)
    # A commutator at the start of an aligned environment is mathematical
    # content, not amsmath's optional vertical-position argument.
    typeset = re.sub(r"(\\begin\{aligned\})(\s*)(?=\[)", r"\1\2\\relax ", typeset)
    # The title has no page anchor. Front matter uses Roman page numbers;
    # the reader guide starts Arabic numbering, avoiding duplicate page.1.
    typeset = re.sub(
        r"(?m)^\\maketitle$",
        lambda _: r"\hypersetup{pageanchor=false}" + "\n" + r"\maketitle" + "\n"
        + r"\pagenumbering{roman}\hypersetup{pageanchor=true}",
        typeset, count=1,
    )
    toc_end = r"\tableofcontents" + "\n}"
    if typeset.count(toc_end) != 1:
        raise ValueError("Pandoc table-of-contents layout changed; review page numbering.")
    typeset = typeset.replace(
        toc_end, toc_end + "\n" + r"\clearpage\pagenumbering{arabic}", 1)
    for dash in ["\u2011", "\u2013", "\u2014"]:
        typeset = typeset.replace(dash, "-")
    tex.write_text(typeset)
    if engine == "auto":
        configured = subprocess.run(
            ["kpsewhich", "xelatex.fmt"], capture_output=True
        ).returncode == 0 if shutil.which("kpsewhich") else False
        engine = "xelatex" if configured else "tectonic"
    if not shutil.which(engine):
        raise RuntimeError(f"Requested PDF engine is unavailable: {engine}.")
    history = []
    if engine == "tectonic":
        print("PDF typesetting with Tectonic", flush=True)
        run = subprocess.run([
            "tectonic", "--keep-logs", "--keep-intermediates",
            "--outdir", str(work), str(tex)
        ], cwd=work, text=True, capture_output=True)
        (work / "tectonic-build.txt").write_text(run.stdout + run.stderr)
        if run.returncode:
            raise RuntimeError("Tectonic failed:\n" + run.stdout[-2000:] + run.stderr[-4000:])
    else:
        history = xelatex_passes(tex, work)
    output.write_bytes((work / "manuscript.pdf").read_bytes())
    log = (work / "manuscript.log").read_text(errors="replace")
    warnings = {
        "overfull_boxes": re.findall(r"Overfull \\[hv]box.*", log),
        "missing_characters": re.findall(r"Missing character:.*", log),
        "undefined_references": re.findall(
            r".*(?:undefined references|undefined on input line|Rerun to get cross-references right).*", log),
        "pandoc": pandoc_run.stderr.splitlines(),
    }
    report = {
        "pdf": output.name, "pdf_sha256": sha256(output.read_bytes()),
        "bytes": output.stat().st_size,
        "manuscript_sha256": sha256(markdown.read_bytes()),
        "parsed_mathematics_matches_source": True,
        "parsed_math_expressions": len(ast_math),
        "engine": engine,
        "pass_control": "automatic convergence" if engine == "tectonic" else len(history),
        "reference_state_stable": not warnings["undefined_references"],
        "pandoc": subprocess.check_output(["pandoc", "--version"], text=True).splitlines()[0],
        "engine_version": subprocess.check_output([engine, "--version"], text=True).splitlines()[0],
        "warnings": warnings,
        "figure_pdf_sha256": sha256(figure.read_bytes()),
    }
    output.with_suffix(".build.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, help="also export the assembled course as a PDF")
    parser.add_argument("--work-dir", type=Path, help="retain generated TeX and logs here")
    parser.add_argument("--pdf-engine", choices=["auto", "xelatex", "tectonic"], default="auto")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    markdown, manifest = assemble(config)
    print(json.dumps({k: manifest[k] for k in [
        "version", "required_units", "chapters", "core_solutions", "source_whitespace_words",
        "assembled_whitespace_words", "headings", "internal_link_occurrences",
        "mathematical_fidelity", "manuscript_sha256",
    ]}, indent=2), flush=True)
    if args.pdf:
        if args.work_dir:
            report = export_pdf(markdown, args.pdf.resolve(), args.work_dir.resolve(), args.pdf_engine)
        else:
            with tempfile.TemporaryDirectory(prefix="ga-qm-edition-") as folder:
                report = export_pdf(markdown, args.pdf.resolve(), Path(folder), args.pdf_engine)
        print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
