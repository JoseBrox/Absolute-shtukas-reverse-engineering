#!/usr/bin/env python3
"""Typeset the AP-007 book from the canonical build.py TeX-only edition.

Run with --output DIR for a new scratch build, or with --check to reproduce
the tracked release. The native volume and the sources are never written.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

import fitz


ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "manuscript" / "print"
EDITION = HERE / "rebuild"
NAMES = ("manuscript.tex", "manuscript.pdf", "sources.json")


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def once(source, old, new):
    require(source.count(old) == 1, f"Unexpected template for {old!r}")
    return source.replace(old, new)


def balance(s):
    """Add line breaks in long formulas, and allocate table widths by content."""
    # The left-hand strings identify the display. Start the new line at
    # the right-hand string. Never remove a symbol or move an equation tag.
    breaks = (
        (r"u>v>0,", r"u>v>0,"),
        (r"u+v\in[s_1-m_1,s_1+m_1]", r"u\in[s_3-m_3"),
        (r"A=\mathbb Z\langle u,x,y\rangle,", r"U_-=C"),
        (r"C_h(L,J_i)=25m", r"C_h(L,H)"),
        (r"P_j=\{S_1\ge-U_j\}", r"P'=\{S_1"),
        (r"A=\pi_{a_*}(-3y_1+2y_2)", r"E=-C/3"),
        (r"P(c_1),\ R(b_1),\ P(c_2)", r"\begin{split}"),
        (r"F\subset P(-f_-)\quad\text{in the earlier frame}", r"P(-f_-)="),
        (r"a=a_0-r/2-\theta,", r"s=t_0-7r/8"),
        (r"a=\min_i a_i-\tau,\quad b=\max_i a_i+\tau,", r"d=\max_i u_i"),
        (r"=\mathcal B(a_0,u_0,t_0),\qquad g(z)=", r"g(z)="),
        (r"\tau=-r+\theta,\quad|\theta|\le\eta/8,\quad 0<\eta<r/32.", r"t_0=t_m-"),
        (r"\sum_{\text{retained exterior names}} c_w^2", r"= (2^2+"),
    )
    for key, cut in breaks:
        require(s.count(key) == 1, f"Check line break in {key}")
        i = s.index(key)
        left = s.rindex(r"\[", 0, i) + 2
        right = s.index(r"\]", i)
        formula = s[left:right]
        body, tag, tail = formula.partition(r"\tag{")
        require(body.count(cut) == 1 and len(body) < 800, key)
        a, b = body.split(cut)
        a = re.sub(r"\s*(?:\\q?quad)?\s*$", "", a)
        b = cut + b
        if r"\begin{split}" in b:
            b = b.replace("{split}", "{aligned}")
        out = r"\begin{gathered}" + "\n" + a.strip() + r"\\" + "\n"
        out += b.strip() + "\n" + r"\end{gathered}" + tag + tail.rstrip()
        s = s[:left] + "\n" + out + "\n" + s[right:]
    s = once(s, r"b=a_0+4r+\theta,\quad" + "\n   f=t_0-r+",
             r"b=a_0+4r+\theta,\\" + "\n   f=t_0-r+")
    # Keep the header row compact without scaling the numerical data.
    s = once(s, r"\text{subset quotient rank}&\text{enlarged span}&\text{sharp graph rank}",
             r"\substack{\text{subset}\\\text{quotient rank}}&"
             r"\substack{\text{enlarged}\\\text{span}}&\substack{\text{sharp}\\\text{graph rank}}")
    tables = (
        (r"\dim(\ker\alpha_L\cap\ker\alpha_R)", (8, 14, 14, 14, 14, 14, 22)),
        ("Least raw multipliers", (10, 11, 4, 9, 12, 21, 10, 10, 13)),
        ("Certificate-set size range", (10, 16, 11, 9, 9, 9, 9, 12, 15)),
    )
    for key, shares in tables:
        first = s.index(key)
        left = s.rindex(r"\begin{longtable}", 0, first)
        right = s.index(r"\end{longtable}", first) + len(r"\end{longtable}")
        table = s[left:right]
        pattern = r"\\real\{0\.\d+\}"
        require(len(re.findall(pattern, table)) == len(shares) and sum(shares) == 100, key)
        parts = iter(shares)
        table = re.sub(pattern, lambda _: r"\real{0.%02d}" % next(parts), table)
        s = (s[:left] + r"\begingroup\small\setlength{\tabcolsep}{3pt}" +
             "\n" + table + "\n" + r"\endgroup" + s[right:])
    return s


def format_book(raw):
    """The AP-007 print settings affect line and page breaking only."""
    s = balance(raw.decode())
    s = once(s, "textwidth=6.5in,right=1in", "textwidth=6.86in,hcentering")
    require(r"\documentclass[" + "\n  10pt," in s, "Check the book type size")
    s = once(s, r"\usepackage{parskip}", r"\usepackage[skip=1.5pt plus 2pt]{parskip}")
    s = once(s, r"\begin{document}", r"""
% Keep the section number and page in the running head, even in long chapters.
\setlength{\headheight}{13pt}
\setlength{\headsep}{10pt}
\setlength{\footskip}{19pt}
\makeatletter
% Full section numbers and four-digit page numbers must fit in the contents.
\renewcommand{\@pnumwidth}{3.35em}
\renewcommand{\@tocrmarg}{4.2em}
\renewcommand*{\l@section}{\@dottedtocline{1}{1.5em}{4.3em}}
\renewcommand*{\l@subsection}{\@dottedtocline{2}{5.8em}{5.5em}}
\def\ps@equations{%
  \let\@oddfoot\@empty\let\@evenfoot\@empty
  \def\@oddhead{\special{pdf:nolink}\small\ifnum\value{chapter}>0
    \ifnum\value{section}>0 \S\,\thesection\else\thechapter\fi\fi
    \hfil\thepage\special{pdf:link}}%
  \let\@evenhead\@oddhead}
\makeatother
\pagestyle{equations}
\AddToHook{begindocument/end}{\addtolength{\abovedisplayskip}{-1.5pt}\addtolength{\belowdisplayskip}{-1.5pt}}
\AddToHook{begindocument/end}{\linespread{0.97}\selectfont}
\begin{document}""".lstrip())
    # Long literal provenance identifiers that start a source line. Do not
    # touch identifiers in link targets or verbatim examples.
    pat = re.compile(r"^(\s*(?:\\\(|\(|\\text(?:tt|bf)\{)?)([0-9a-f]{64})(?=$|[\s).,;:}\\])")
    count = 0
    lines = []
    code = False
    for line in s.splitlines():
        if re.search(r"\\begin\{(?:Verbatim|Highlighting)\}", line):
            code = True
        match = pat.match(line)
        if match and not code and "://" not in line:
            key = match.group(2)
            split = r"\allowbreak{}".join([key[:32], key[32:48], key[48:]])
            new = line.replace(key, split, 1)
            require(new.replace(split, key, 1) == line, "Identifier mismatch")
            line = new
            count += 1
        lines.append(line if code else line.rstrip())
        if re.search(r"\\end\{(?:Verbatim|Highlighting)\}", line):
            code = False
    require(not code, "Unclosed example")
    return ("\n".join(lines) + "\n").encode(), count


def compile_tex(stage, epoch):
    env = dict(os.environ, SOURCE_DATE_EPOCH=str(epoch), FORCE_SOURCE_DATE="1",
               TZ="UTC", LC_ALL="C.UTF-8", openin_any="p", openout_any="p")
    old = None
    for turn in range(1, 5):
        print(f"XeLaTeX pass {turn}", flush=True)
        args = ["xelatex", "-no-shell-escape", "-file-line-error",
                "-interaction=nonstopmode", "-halt-on-error", "manuscript.tex"]
        p = subprocess.run(args, cwd=stage, env=env, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
        log = (stage / "manuscript.log").read_text(errors="replace")
        require(p.returncode == 0, p.stdout.decode(errors="replace")[-3500:])
        current = [(stage / f"manuscript.{ext}").read_bytes()
                   for ext in ("aux", "toc", "out") if (stage / f"manuscript.{ext}").exists()]
        if current == old and "Rerun to get" not in log:
            break
        old = current
    else:
        raise RuntimeError("Cross-references did not converge")
    errors = [line for line in log.splitlines() if re.search(
        r"Missing character:|Overfull |undefined references|Citation .+ undefined|"
        r"^!|multiply defined|destination with the same identifier", line)]
    require(not errors, "\n".join(errors[:30]))
    return subprocess.check_output(["xelatex", "--version"]).decode().splitlines()[0]



def validate_sources(manifest):
    key = {k: manifest[k] for k in ("navigation_baseline", "inputs", "builder_sha256")}
    require(manifest["edition"] == "rebuild" and not manifest["unresolved"],
            "Unresolved links in equation-first edition")
    require(sha(encode(key)) == manifest["source_digest"], "Incorrect source digest")
    require(sha((HERE / "build.py").read_bytes()) == key["builder_sha256"],
            "Canonical builder changed")
    for item in key["inputs"]:
        require(item["scope"] == "repository", item["path"])
        data = (ROOT / item["path"]).read_bytes()
        require(len(data) == item["bytes"] and sha(data) == item["sha256"], item["path"])
        if item["kind"] == "proof":
            require(item["matches_navigation_revision"],
                    f"Update source-revision.txt for {item['path']}")


def inspect_pdf(path):
    """Compare every decoded page stream, bookmark, and visible link."""
    pages = []
    internal = external = 0
    with fitz.open(path) as doc:
        toc = doc.get_toc()
        require(toc and all(0 < item[2] <= len(doc) for item in toc),
                "Broken PDF outline")
        for p in doc:
            links = []
            for link in p.get_links():
                r = link["from"]
                require(25 < r.y1 and r.y0 < p.rect.height - 25,
                        f"Link on page {p.number + 1} extends into a running head or foot")
                if "uri" in link:
                    require(link["uri"].strip(), "Empty external link")
                    external += 1
                else:
                    require(0 <= link.get("page", -1) < len(doc),
                            f"Unresolved link on page {p.number + 1}")
                    internal += 1
                links.append({k: v for k, v in link.items() if k != "xref"})
            pages.append((p.rect, sha(p.read_contents()), links))
    info = {"pages": len(pages), "bookmarks": len(toc),
            "internal_links": internal, "external_links": external}
    return info, pages, toc


def finish(stock, stage, output, engine, script=Path(__file__)):
    src = (stock / "sources.json").read_bytes()
    m = json.loads(src)
    validate_sources(m)
    raw = (stock / "manuscript.tex").read_bytes()
    require(sha(raw) == m["outputs"]["manuscript.tex"], "Stock TeX mismatch")
    tex, count = format_book(raw)
    require(tex == (stage / "manuscript.tex").read_bytes(), "Formatted TeX mismatch")
    before = inspect_pdf(stage / "manuscript.pdf")
    print("Original PDF", before[0], flush=True)
    m["tex_engine"] = engine
    m["rebuild_placement_profile"] = {
        "script": "manuscript/print/render-rebuild.py",
        "script_sha256": sha(script.read_bytes()),
        "canonical_manifest_sha256": sha(src),
        "canonical_tex_sha256": sha(raw),
        "identifier_wraps": count,
        "type_pt": 10, "text_width_inches": 6.86, "leading_factor": 0.97,
        "navigation": before[0],
    }
    for name in NAMES[:2]:
        m["outputs"][name] = sha((stage / name).read_bytes())
    # The existing compactors expect a 'rebuild' directory next to their
    # scripts. Copy the scripts and products into a fresh private directory.
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        work = base / "rebuild"
        work.mkdir()
        pdf = work / "manuscript.pdf"
        for name in NAMES[:2]:
            shutil.copyfile(stage / name, work / name)
        manifest = work / "sources.json"
        manifest.write_bytes(encode(m))
        for suffix in ("", "-strong", "-dedup"):
            name = "compact-rebuild-pdf" + suffix + ".py"
            shutil.copyfile(HERE / name, base / name)
            subprocess.run([sys.executable, "-B", str(base / name)], cwd=base, check=True)
        m = json.loads(manifest.read_bytes())
        prev = sha(pdf.read_bytes())
        require(prev == m["outputs"]["manuscript.pdf"], "Incorrect PDF digest")
        compact = HERE / "compact-rebuild-pdf-structural.py"
        packed = base / "packed.pdf"
        subprocess.run([sys.executable, "-B", str(compact), "--source", str(pdf),
                        "--expected-sha", prev, "--output", str(packed)], cwd=base, check=True)
        require(inspect_pdf(packed) == before, "PDF packing changed pages or links")
        m["pdf_compaction"]["structural"] = {
            "script": str(compact.relative_to(ROOT)),
            "script_sha256": sha(compact.read_bytes()),
            "input_sha256": prev,
        }
        m["outputs"]["manuscript.pdf"] = sha(packed.read_bytes())
        validate_sources(m)
        output.mkdir(parents=True, exist_ok=False)
        shutil.copyfile(work / "manuscript.tex", output / "manuscript.tex")
        shutil.copyfile(packed, output / "manuscript.pdf")
        (output / "sources.json").write_bytes(encode(m))
        print("PDF bytes", packed.stat().st_size, "digest", m["source_digest"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true")
    action.add_argument("--output", type=Path, help="New directory for all three products")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        stock = base / "stock"
        stage = base / "stage"
        stage.mkdir()
        output = base / "check" if args.check else args.output.resolve()
        require(not output.exists(), "Use a fresh output directory")
        subprocess.run([sys.executable, str(HERE / "build.py"), "--root", str(ROOT),
                        "--edition", "rebuild", "--engine", "xelatex", "--strict-links",
                        "--tex-only", "--no-combined", "--output", str(stock)],
                       cwd=ROOT, check=True)
        m = json.loads((stock / "sources.json").read_bytes())
        validate_sources(m)
        tex, _ = format_book((stock / "manuscript.tex").read_bytes())
        (stage / "manuscript.tex").write_bytes(tex)
        engine = compile_tex(stage, m["source_date_epoch"])
        finish(stock, stage, output, engine)
        if args.check:
            for name in NAMES:
                require((output / name).read_bytes() == (EDITION / name).read_bytes(),
                        f"Stale {name}")
            print("All three products match exactly.")


if __name__ == "__main__":
    main()
