#!/usr/bin/env python3
"""Build the reader's TeX and PDF from the equation-first guide's Markdown."""
import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import quote, urlsplit

REMOTE = "https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/"
# Pandoc’s GFM reader recognizes GitHub’s protected inline math and math fences.
READER = "gfm+smart"
TITLE = "A guide to the equation-first foundations"


def run(args, cwd, env=None, data=None):
    result = subprocess.run(args, cwd=cwd, env=env, input=data, capture_output=True)
    if result.returncode:
        raise SystemExit((result.stderr or result.stdout)[-16000:].decode(errors="replace"))
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cloud-tex-tree", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--tex-output", type=Path, help="LaTeX source (default: GUIDE.tex)")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    root = directory.parents[1]
    source = directory / "GUIDE.md"
    output = args.output.resolve() if args.output else directory / "GUIDE.pdf"
    tex_output = args.tex_output.resolve() if args.tex_output else directory / "GUIDE.tex"
    ast = json.loads(run(["pandoc", "-f", READER, "-t", "json", str(source)], directory))
    if ast["blocks"][0]["t"] != "Header" or ast["blocks"][0]["c"][0] != 1:
        raise SystemExit("Expected the guide title as the first heading")
    ast["blocks"].pop(0)

    def visit(node):
        if isinstance(node, dict):
            if node.get("t") == "Header":
                node["c"][0] -= 1
            if node.get("t") == "Link":
                target = node["c"][2]
                url = urlsplit(target[0])
                if not url.scheme and not url.netloc and url.path:
                    p = (directory / url.path).resolve()
                    if not p.is_file():
                        raise SystemExit(f"Broken guide link: {target[0]}")
                    target[0] = REMOTE + quote(p.relative_to(root).as_posix(), safe="/-._~") + (
                        "#" + quote(url.fragment, safe="-._~") if url.fragment else ""
                    )
            for value in node.values():
                visit(value)
        elif isinstance(node, list):
            for value in node:
                visit(value)

    visit(ast["blocks"])
    with tempfile.TemporaryDirectory(prefix="shtuka-guide-") as path:
        stage = Path(path)
        # Match the manuscript's Unicode-safe fonts; no mutable user font cache.
        env = dict(os.environ, SOURCE_DATE_EPOCH="1797811200", FORCE_SOURCE_DATE="1", TZ="UTC",
                   LC_ALL="C.UTF-8", openin_any="p", openout_any="p")
        for var in ("TEXMFVAR", "TEXMFCONFIG", "TEXMFCACHE", "XDG_CACHE_HOME"):
            folder = stage / var.lower()
            folder.mkdir()
            env[var] = str(folder)
        if args.cloud_tex_tree:
            env["TEXMF"] = "{/usr/share/texlive/texmf-dist,/usr/share/texmf," + env["TEXMFVAR"] + "}"
        (stage / "header.tex").write_text(r"""
\setlength{\emergencystretch}{3em}
\makeatletter
\renewcommand*\l@section{\@dottedtocline{1}{0em}{2.6em}}
\makeatother
\let\guideTOC\tableofcontents
\renewcommand*\tableofcontents{\guideTOC\clearpage}
""")
        tex = run(["pandoc", "-f", "json", "-t", "latex", "--standalone",
                   "--toc", "--toc-depth=1", "--number-sections", "--fail-if-warnings",
                   "--include-in-header=header.tex", "--pdf-engine=xelatex", "-M", "title=" + TITLE,
                   "-V", "documentclass=article", "-V", "fontsize=12pt", "-V", "geometry=a4paper,hmargin=28mm,vmargin=26.5mm",
                   "-V", "mainfont=DejaVu Serif", "-V", "mathfont=Latin Modern Math",
                   "-V", "monofont=DejaVu Sans Mono", "-V", "colorlinks=true",
                   "-V", "urlcolor=MidnightBlue", "-V", "linkcolor=MidnightBlue"],
                  stage, env, json.dumps(ast).encode())
        (stage / "guide.tex").write_bytes(tex)
        prev = None
        for _ in range(4):
            run(["xelatex", "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
                 "-file-line-error", "guide.tex"], stage, env)
            state = tuple((stage / f"guide.{suffix}").read_bytes()
                          for suffix in ("aux", "toc", "out") if (stage / f"guide.{suffix}").is_file())
            log = (stage / "guide.log").read_text(errors="replace")
            if "Missing character:" in log:
                raise SystemExit("Missing guide glyph: " + next(line for line in log.splitlines() if "Missing character:" in line))
            if state == prev and "Rerun to get" not in log:
                break
            prev = state
        else:
            raise SystemExit("Guide cross-references did not stabilize")
        output.write_bytes((stage / "guide.pdf").read_bytes())
        tex_output.write_bytes(tex)


if __name__ == "__main__":
    main()
