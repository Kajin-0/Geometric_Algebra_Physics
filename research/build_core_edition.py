#!/usr/bin/env python3
"""Assemble the finite GA/EM first edition from its reviewed source routes.

Examples (run at repository root):
    python research/build_core_edition.py
    python research/build_core_edition.py --pdf output/pdf/Geometric_Algebra_and_Electromagnetism_v1.0.0.pdf

Markdown assembly uses only Python's standard library. PDF export additionally
uses Pandoc, XeLaTeX or Tectonic, and Matplotlib (for the existing figure). Source
chapters and optional archives are never rewritten by this program.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "edition"
CONFIG = EDITION / "core-route.json"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def slug(text: str) -> str:
    text = re.sub(r"\\[()[\]]", "", text).lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return re.sub(r"\s+", "-", text.strip())


def excerpt(unit: dict) -> str:
    text = (ROOT / unit["path"]).read_text()
    if unit.get("stop"):
        marker = unit["stop"]
        if text.count(marker) != 1:
            raise ValueError(f"Ambiguous stop marker: {unit['path']}: {marker}")
        text = text[:text.index(marker)]
    for start, end in unit.get("omit", []):
        if text.count(start) != 1 or text.count(end) != 1:
            raise ValueError(f"Ambiguous omitted interval: {unit['path']}")
        a, b = text.index(start), text.index(end)
        if b <= a:
            raise ValueError(f"Reversed omitted interval: {unit['path']}")
        text = text[:a] + text[b:]
    return text.strip() + "\n"


def navigation(text: str, unit: dict, config: dict) -> str:
    """Adapt reading directions only; preserve the mathematical narrative."""
    key = unit["id"]
    source = f"{config['repository']}/blob/main/{unit['path']}"
    if key == "ch2":
        text = text.replace(
            "The projector paragraph is an optional\nalgebraic reformulation.",
            f"The optional projector reformulation remains in the\n[online source]({source}).")
    if key == "ch3":
        text = text.replace(
            "Candidate-field compatibility and\n§§3.2–3.4 are optional extensions.",
            f"Candidate-field compatibility and\n§§3.2–3.4 remain optional extensions in the [online source]({source}).")
        text = text.replace(
            "The material below preserves\nthe more demanding compatibility and quantitative extensions.",
            f"The [online source]({source}) preserves\nthe more demanding compatibility and quantitative extensions.")
    if key == "ch4":
        old = ("**Core route.** Read §§4.1–4.2, skip the optional §4.3, and continue with\n"
               "§§4.4–4.5 through the six core exercises. The angular/Fourier argument\n"
               "and §4.6 are optional.")
        new = ("**Core route.** This edition includes §§4.1–4.2 and §§4.4–4.5,\n"
               "followed by the six core exercises. Optional §4.3 and the later\n"
               f"angular/Fourier and classification results remain in the [online source]({source}).")
        if old not in text:
            raise ValueError("Chapter 4 route text changed; review assembly navigation.")
        text = text.replace(old, new)
        text = text.replace(
            "The following material retains the optional angular/Fourier obstruction\nand universal classification.",
            f"The [online source]({source}) retains the optional angular/Fourier\nobstruction and universal classification.")
    if key == "ch5":
        text = text.replace(
            "The noncoordinate-frame note and §§5.4–5.6 are optional; their\nmeasurement and design results are not prerequisites for the capstone.",
            f"The noncoordinate-frame note and §§5.4–5.6 remain in the\n[online source]({source}); they are not prerequisites for the capstone.")
        text = text.replace(
            "[field laboratory](field-laboratory.md), or choose an optional extension\nbelow. The original extension proofs and research exercises remain\navailable for readers who want to study curvature inference.",
            f"[field laboratory](field-laboratory.md). The [online source]({source})\n"
            "retains the optional extension proofs and research exercises on\ncurvature inference.")
    if unit["kind"] == "solutions":
        number = key.removeprefix("solutions")
        text = text.replace(f"# Chapter {number}: worked solutions",
                            f"# Worked solutions - chapter {number}", 1)
    if key == "conventions":
        text = text.replace("# Conventions for the core text",
                            "# Convention reference", 1)
    return text


def math_delimiters(text: str) -> str:
    # Normalize isolated display delimiters and inline LaTeX delimiters
    # in the assembled copy; the source files remain untouched.
    text = re.sub(r"(?m)^\$[ \t]*$", "$$", text)
    text = text.replace(r"\[", "$$").replace(r"\]", "$$")
    text = text.replace(r"\(", "$").replace(r"\)", "$")
    return text


def headers(text: str, unit_id: str) -> tuple[str, dict[str, str]]:
    seen: dict[str, int] = {}
    anchors: dict[str, str] = {}
    first = True
    lines = []
    for line in text.splitlines():
        match = re.match(r"^(#{1,6})\s+(.+)$", line)
        if not match:
            lines.append(line)
            continue
        level, title = match.groups()
        source_slug = slug(title)
        number = seen.get(source_slug, 0)
        seen[source_slug] = number + 1
        local_slug = source_slug if number == 0 else f"{source_slug}-{number}"
        anchor = unit_id if first else f"{unit_id}-{local_slug}"
        anchors[local_slug] = anchor
        if first:
            anchors[""] = anchor
        first = False
        lines.append(f"{level} {title} {{#{anchor}}}")
    if first:
        raise ValueError(f"No heading found for {unit_id}")
    return "\n".join(lines) + "\n", anchors


def assemble(config: dict) -> tuple[Path, dict]:
    units = config["units"]
    pieces, maps, sources = {}, {}, {}
    for unit in units:
        source_path = (ROOT / unit["path"]).resolve()
        raw = excerpt(unit)
        prepared = navigation(raw, unit, config)
        prepared, anchors = headers(prepared, unit["id"])
        pieces[source_path] = prepared
        maps[source_path] = anchors
        sources[unit["path"]] = {
            "unit": unit["id"], "kind": unit["kind"],
            "source_sha256": sha256(source_path.read_bytes()),
            "required_excerpt_sha256": sha256(raw.encode()),
            "required_excerpt_words": len(raw.split()),
        }

    relative_links = 0
    internal_links = 0

    def rewrite(text: str, source_path: Path) -> str:
        nonlocal relative_links, internal_links

        def link(match):
            nonlocal relative_links, internal_links
            bang, label, url = match.groups()
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url):
                return match.group(0)
            path, mark, fragment = url.partition("#")
            target = (source_path.parent / path).resolve() if path else source_path
            if not target.is_file():
                raise ValueError(f"Broken source link: {source_path}: {url}")
            relative_links += 1
            if bang:
                destination = os.path.relpath(target, EDITION)
            elif target in maps and fragment in maps[target]:
                destination = "#" + maps[target][fragment]
                internal_links += 1
            else:
                relative = target.relative_to(ROOT).as_posix()
                destination = f"{config['repository']}/blob/main/{quote(relative)}"
                if mark:
                    destination += "#" + fragment
            return f"{bang}[{label}]({destination})"

        return re.sub(r"(!?)\[([^\]]*)\]\(([^)]+)\)", link, text)

    front = (EDITION / "preface.md").read_text().strip()
    front, _ = headers(front, "edition")
    meta = (
        "---\n"
        f'title: "{config["title"]}"\n'
        f'subtitle: "{config["subtitle"]}"\n'
        f'date: "First edition - Version {config["version"]} - 13 December 2026"\n'
        "lang: en-US\n"
        "---\n\n"
    )
    chunks = [front]
    for unit in units:
        path = (ROOT / unit["path"]).resolve()
        chunks.append(rewrite(pieces[path], path))
    manuscript = math_delimiters(meta + "\n\n".join(chunks)).strip() + "\n"
    found_ids = re.findall(r"\{#([^}]+)\}", manuscript)
    if len(found_ids) != len(set(found_ids)):
        raise ValueError("Duplicate edition heading IDs.")
    refs = re.findall(r"\]\(#([^)]+)\)", manuscript)
    missing = sorted(set(refs) - set(found_ids))
    if missing:
        raise ValueError(f"Broken edition anchors: {missing}")
    if manuscript.count("$$") % 2:
        raise ValueError("Unbalanced display math in assembled edition.")

    output = EDITION / f"Geometric_Algebra_and_Electromagnetism_v{config['version']}.md"
    output.write_text(manuscript)
    manifest = {
        "version": config["version"], "date": config["date"],
        "source_base_commit": config["source_base_commit"],
        "required_units": len(units), "chapters": 5,
        "core_solutions": 30, "capstone_answer_checks": 6,
        "source_required_words": sum(v["required_excerpt_words"] for v in sources.values()),
        "assembled_whitespace_words": len(manuscript.split()),
        "headings": len(found_ids), "internal_link_occurrences": len(refs),
        "rewritten_source_relative_links": relative_links,
        "rewritten_internal_links": internal_links,
        "manuscript": output.name,
        "manuscript_sha256": sha256(output.read_bytes()),
        "sources": sources,
        "assembly_inputs": {
            p: sha256((ROOT / p).read_bytes())
            for p in ["edition/core-route.json", "edition/preface.md",
                      "edition/pdf-preamble.tex", "research/build_core_edition.py",
                      "research/plot_chapter4_geometry.py", "text/figures/04-crossing-fields.svg"]
        },
    }
    (EDITION / "build-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    return output, manifest


def export_pdf(markdown: Path, output: Path, work: Path, engine: str = "auto") -> dict:
    """Typeset exact mathematical text with LaTeX rather than raster equations."""
    work.mkdir(parents=True, exist_ok=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    module_path = ROOT / "research" / "plot_chapter4_geometry.py"
    spec = importlib.util.spec_from_file_location("chapter4_figure", module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    figure = work / "04-crossing-fields.pdf"
    with module.plt.rc_context({
        "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
        "text.usetex": False, "savefig.facecolor": "white",
    }):
        fig = module.build_figure()
        fig.savefig(figure, format="pdf",
                    metadata={"CreationDate": None, "ModDate": None})
        module.plt.close(fig)

    text = markdown.read_text().replace(
        "../text/figures/04-crossing-fields.svg", figure.as_posix())
    prepared = work / "manuscript.md"
    prepared.write_text(text)
    tex = work / "manuscript.tex"
    command = [
        "pandoc", str(prepared), "--from=markdown+tex_math_dollars+header_attributes",
        "--to=latex", "--standalone", "--top-level-division=chapter",
        "--toc", "--toc-depth=2",
        "--variable=documentclass:report", "--variable=classoption:oneside",
        "--variable=fontsize:11pt",
        "--variable=mainfont:Latin Modern Roman",
        "--variable=sansfont:Latin Modern Sans",
        "--variable=monofont:Latin Modern Mono",
        "--variable=geometry:letterpaper,margin=0.9in,headsep=0.22in",
        "--include-in-header=" + str(EDITION / "pdf-preamble.tex"),
        "--output=" + str(tex),
    ]
    subprocess.run(command, check=True, capture_output=True, text=True)
    # Long inline lists may break after a top-level comma. This changes
    # typesetting only; the reviewed Markdown math payload remains exact.
    def inline_breaks(match):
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
    typeset = re.sub(r"\\\((.*?)\\\)", inline_breaks,
                     tex.read_text(), flags=re.DOTALL)
    # The short orientation has many small paragraphs. Slightly tighter
    # paragraph spacing keeps its closing lines with the completion section.
    reading = r"\chapter{Reading the field}\label{reading}"
    if typeset.count(reading) != 1:
        raise ValueError("Reading-map heading changed; review PDF pagination.")
    start = typeset.index(reading) + len(reading)
    finish = typeset.index(r"\chapter{", start)
    typeset = (typeset[:start] + "\n\\begingroup\n\\setlength{\\parskip}{0.25em}\n"
               + typeset[start:finish] + "\n\\endgroup\n" + typeset[finish:])
    tex.write_text(typeset)
    if engine == "auto":
        # A TeX binary can exist without its format/resource files.
        configured = subprocess.run(["kpsewhich", "xelatex.fmt"], capture_output=True).returncode == 0 if shutil.which("kpsewhich") else False
        engine = "xelatex" if configured else "tectonic"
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
        "undefined_references": re.findall(r".*(?:undefined references|undefined on input line|Rerun to get cross-references right).*", log),
    }
    report = {
        "pdf": output.name, "pdf_sha256": sha256(output.read_bytes()),
        "bytes": output.stat().st_size, "engine": engine,
        "pass_control": "automatic convergence" if engine == "tectonic" else len(history),
        "reference_state_stable": not warnings["undefined_references"],
        "pandoc": subprocess.check_output(["pandoc", "--version"], text=True).splitlines()[0],
        "engine_version": subprocess.check_output([engine, "--version"], text=True).splitlines()[0],
        "warnings": warnings,
    }
    output.with_suffix(".build.json").write_text(json.dumps(report, indent=2) + "\n")
    return report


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path, help="also export the assembled course as a PDF")
    parser.add_argument("--work-dir", type=Path, help="retain TeX, logs and figure conversion here")
    parser.add_argument("--pdf-engine", choices=["auto", "xelatex", "tectonic"], default="auto")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text())
    markdown, manifest = assemble(config)
    print(json.dumps({k: manifest[k] for k in [
        "version", "required_units", "source_required_words",
        "assembled_whitespace_words", "headings", "internal_link_occurrences",
        "manuscript_sha256",
    ]}, indent=2), flush=True)
    if args.pdf:
        if args.work_dir:
            report = export_pdf(markdown, args.pdf.resolve(), args.work_dir.resolve(), args.pdf_engine)
        else:
            with tempfile.TemporaryDirectory(prefix="ga-em-edition-") as folder:
                report = export_pdf(markdown, args.pdf.resolve(), Path(folder), args.pdf_engine)
        print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
