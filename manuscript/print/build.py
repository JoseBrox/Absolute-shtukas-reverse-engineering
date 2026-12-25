#!/usr/bin/env python3
"""Build a pinned, auditable Markdown / Unicode LaTeX manuscript edition."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote, urlsplit

READER = "markdown+gfm_auto_identifiers+tex_math_single_backslash+tex_math_dollars+raw_tex+raw_html"
WRITER_MD = "markdown+tex_math_dollars+raw_tex+raw_attribute+fenced_divs"
PRODUCTS = ("combined.md", "manuscript.tex", "manuscript.pdf", "sources.json")
FONT_DEFAULTS = {
    "mainfont": "DejaVu Serif",
    "sansfont": "DejaVu Sans",
    "monofont": "DejaVu Sans Mono",
    "mathfont": "Latin Modern Math",
}
META_KEYS = {
    "title", "subtitle", "author", "date", "lang", "abstract",
    "description", "keywords", "documentclass", "fontsize", "geometry",
    "classoption", "toc-depth", "mainfont", "sansfont", "monofont", "mathfont",
}
FORBIDDEN_TEX = re.compile(
    r"\\(?:directlua|latelua|luaexec|luafunction|input|include|includeonly|openin|openout|read|readline|write|write18|special|"
    r"catcode|mathcode|lccode|uccode|endlinechar|escapechar|everyjob|everyeof|"
    r"def|gdef|edef|xdef|let|futurelet|csname|newcommand|renewcommand|providecommand|"
    r"newenvironment|renewenvironment|usepackage|documentclass|"
    r"pdfextension|pdfvariable|shipout|scantokens|jobname)(?![A-Za-z@])|\^\^|\\begin\s*\{document\}|\\end\s*\{document\}",
    re.I,
)
RAW_ENV = re.compile(r"\\(?:begin|end)\s*\{([^{}]+)\}")
ALLOWED_ENVS = {
    'equation', 'equation*', 'displaymath', 'math', 'align', 'align*',
    'alignat', 'alignat*', 'aligned', 'alignedat', 'split', 'gather',
    'gather*', 'gathered', 'multline', 'multline*', 'cases', 'array',
    'smallmatrix', 'matrix', 'pmatrix', 'bmatrix', 'Bmatrix', 'vmatrix',
    'Vmatrix', 'subarray', 'flalign', 'flalign*', 'dcases', 'dcases*',
    'rcases', 'rcases*', 'drcases', 'drcases*',
}
TEX_HEADER = r"""
\usepackage{mathtools}
\usepackage{amssymb}
% Cover mathematical symbols in prose when the book font lacks them.
\usepackage{newunicodechar}
\newunicodechar{∎}{\ensuremath{\blacksquare}}
\newunicodechar{ℓ}{\ensuremath{\ell}}
\newunicodechar{≅}{\ensuremath{\cong}}
\usepackage{fvextra}
\fvset{breaklines=true,breakanywhere=true,fontsize=\small}
\setlength{\emergencystretch}{3em}
\setlength{\hfuzz}{0.5pt}
"""


class BuildError(RuntimeError):
    pass


def hashes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_bytes(node) -> bytes:
    return (json.dumps(node, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def run(args, *, data=None, cwd=None, env=None, fatal=True, quiet=False):
    result = subprocess.run(
        [str(x) for x in args], input=data, cwd=cwd, env=env,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if result.returncode and fatal:
        detail = (result.stdout + result.stderr).decode(errors="replace").strip().splitlines()
        raise BuildError(f"{' '.join(map(str, args))} (exit {result.returncode})\n" + "\n".join(detail[-60:]))
    if result.stderr and not quiet and not result.returncode:
        print(result.stderr.decode(errors="replace").rstrip(), file=sys.stderr)
    return result


def git(root: Path, *args, fatal=True) -> subprocess.CompletedProcess:
    return run(["git", "-C", root, *args], fatal=fatal, quiet=True)


def gitstr(root: Path, *args, fatal=True) -> str:
    return git(root, *args, fatal=fatal).stdout.decode().strip()


def node(t, c=None):
    return {"t": t} if c is None else {"t": t, "c": c}


def seq_text(text: str):
    words = text.split()
    return [v for i, word in enumerate(words) for v in ([node("Space")] if i else []) + [node("Str", word)]]


def rich_text(ns):
    if isinstance(ns, list):
        return "".join(rich_text(t) for t in ns)
    if not isinstance(ns, dict):
        return ""
    t, c = ns.get("t"), ns.get("c")
    if t in {"Str", "MetaString"}:
        return c
    if t in {"Space", "SoftBreak", "LineBreak"}:
        return " "
    if t == "Code":
        return c[1]
    if t in {"Emph", "Strong", "SmallCaps", "MetaInlines", "MetaBlocks", "Para", "Plain"}:
        return rich_text(c)
    return ""


def value_meta(text: str):
    return node("MetaInlines", seq_text(text))


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "-", text.lower()).strip("-") or "section"


def ast_maps(obj):
    if isinstance(obj, dict):
        if "t" in obj:
            yield obj
        if "c" in obj:
            yield from ast_maps(obj["c"])
    elif isinstance(obj, list):
        for x in obj:
            yield from ast_maps(x)


def decode_utf(data: bytes, origin: str) -> str:
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise BuildError(f"Non-UTF-8 Markdown: {origin}: {exc}") from exc


def normalize_display_source(txt: str, origin: str):
    """Make standalone GitHub display equations explicit to Pandoc."""
    result = []
    fence = None
    math = None
    for i, line in enumerate(txt.splitlines(keepends=True), 1):
        m = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if m and not math:
            mark = m.group(1)
            if not fence:
                fence = mark
            elif mark[0] == fence[0] and len(mark) >= len(fence) and not m.group(2).strip():
                fence = None
            result.append(line)
            continue
        delim = re.fullmatch(r"([ \t]{0,3})([$]{1,2})[ \t]*\r?\n?", line)
        if not fence and delim:
            indent, kind = delim.groups()
            if kind == "$":
                raise BuildError(f"{origin}:{i}: lone standalone $ marker; use paired standalone $$ or \\[ and \\]")
            if math:
                if math[0] != kind:
                    raise BuildError(f"{origin}:{i}: display delimiter {kind!r} does not match {math[0]!r} at line {math[1]}")
                result.append(indent + "\\]\n\n")
                math = None
            else:
                math = (kind, i)
                result.append("\n" + indent + "\\[\n")
            continue
        if not fence and not math:
            # GitHub's special inline math delimiter: dollar, backtick,
            # TeX content, backtick, dollar. Pandoc otherwise retains ticks.
            line = re.sub(r"(?<!\\)[$]\x60([^\x60\r\n]+)\x60[$]", lambda m: "$" + m.group(1) + "$", line)
        result.append(line)
    if math:
        raise BuildError(f"{origin}:{math[1]}: unclosed standalone {math[0]!r} display")
    return "".join(result)


def guard_math_source(data: bytes, origin: str):
    """Catch unbalanced explicit TeX Markdown math markers outside literal code."""
    stack = []
    fence = None
    for i, line in enumerate(decode_utf(data, origin).splitlines(), 1):
        m = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if m:
            marker = m.group(1)
            if not fence:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not m.group(2).strip():
                fence = None
            continue
        if fence or line.startswith("    ") and not stack:
            continue
        line = re.sub(r"(`+).*?\1", "", line)
        for t in re.finditer(r"(?<!\\)(?:\\\\)*\\([()\[\]])", line):
            ch = t.group(1)
            if ch in "([":
                if stack:
                    raise BuildError(f"{origin}:{i}: nested explicit math marker; start at line {stack[-1][1]}")
                stack.append((ch, i))
            elif not stack or {"(": ")", "[": "]"}[stack[-1][0]] != ch:
                raise BuildError(f"{origin}:{i}: unmatched explicit math closer \\{ch}")
            else:
                stack.pop()
    if fence:
        raise BuildError(f"{origin}: unclosed Markdown code fence")
    if stack:
        raise BuildError(f"{origin}:{stack[-1][1]}: unclosed explicit math marker")


def safe_tex(tex: str, origin: str, *, raw=False):
    bad = FORBIDDEN_TEX.search(tex)
    if bad:
        raise BuildError(f"{origin}: unsafe or unsupported raw TeX command: {bad.group()!r}")
    environments = list(RAW_ENV.finditer(tex))
    if raw and not (environments and tex.lstrip().startswith(r"\begin")):
        raise BuildError(f"{origin}: unsupported raw TeX outside a declared math environment: {tex[:100]!r}")
    for m in environments:
        if m.group(1) not in ALLOWED_ENVS:
            raise BuildError(f"{origin}: unsupported raw TeX environment {m.group(1)!r}")


def normalize_display_tag(tex: str, origin: str) -> str:
    """Preserve a single visible tag that amsmath forbids inside split/aligned."""
    spans = list(RAW_ENV.finditer(tex))
    matches = list(re.finditer(r"(?<!\\)\\tag\s*\*?\s*\{", tex))
    if not spans or not matches:
        return tex
    regions, stack = [], []
    for m in spans:
        if m.group().startswith(r"\begin"):
            stack.append(m)
        elif stack and stack[-1].group(1) == m.group(1):
            b = stack.pop()
            if b.group(1) in {"split", "aligned", "alignedat", "gathered"}:
                regions.append((b.end(), m.start()))
    inner = [m for m in matches if any(a <= m.start() < b for a, b in regions)]
    if not inner:
        return tex
    if len(matches) != 1:
        raise BuildError(f"{origin}: cannot relocate several display equation tags; put tags in correct outer environments explicitly")
    m = inner[0]
    depth, j = 1, m.end()
    while depth and j < len(tex):
        if tex[j] == "\\":
            j += 2
            continue
        if tex[j] == "{":
            depth += 1
        elif tex[j] == "}":
            depth -= 1
        j += 1
    if depth:
        raise BuildError(f"{origin}: unterminated equation tag")
    tag = tex[m.start():j]
    return (tex[:m.start()] + tex[j:]).rstrip() + "\n" + tag + "\n"


def normalize_split_alignment(tex: str) -> str:
    """Only convert split rows with more than one top-level ampersand."""
    stack, replacements = [], []
    depth = 0
    tokens = re.compile(r"\\(?:begin|end)\s*\{([^{}]+)\}|\\\\|\\.|[%{}&]", re.S)
    skip = 0
    for m in tokens.finditer(tex):
        if m.start() < skip:
            continue
        token = m.group()
        if token == "%":
            nxt = tex.find("\n", m.end())
            skip = len(tex) if nxt < 0 else nxt + 1
        elif token.startswith(r"\begin") and m.group(1):
            stack.append([m.group(1), m, depth, 0, False])
        elif token.startswith(r"\end") and m.group(1):
            if stack and stack[-1][0] == m.group(1):
                name, opening, _, _, multiple = stack.pop()
                if name == "split" and multiple:
                    replacements.append((opening.start(1), opening.end(1)))
                    replacements.append((m.start(1), m.end(1)))
        elif token == "{":
            depth += 1
        elif token == "}":
            depth -= 1
        elif stack and stack[-1][0] == "split" and stack[-1][2] == depth:
            if token == "&":
                stack[-1][3] += 1
                stack[-1][4] |= stack[-1][3] > 1
            elif token == r"\\":
                stack[-1][3] = 0
    for i, j in sorted(replacements, reverse=True):
        tex = tex[:i] + "aligned" + tex[j:]
    return tex


def read_doc(data: bytes, origin: str, pandoc: str) -> dict:
    txt = decode_utf(data, origin)
    # Convert only structural HTML auto-generated anchors; don't discard body HTML.
    # This representation is a native Pandoc Span and survives LaTeX.
    txt = re.sub(
        r'<a\s+(?:id|name)="([A-Za-z0-9_.:-]+)"\s*>\s*</a>',
        r'[]{#\1}', txt, flags=re.I,
    )
    txt = normalize_display_source(txt, origin)
    guard_math_source(txt.encode(), origin)
    p = run([pandoc, "--from", READER, "--to", "json", "--fail-if-warnings"], data=txt.encode())
    doc = json.loads(p.stdout)
    for n in ast_maps(doc.get("blocks", [])):
        t, c = n["t"], n.get("c")
        if t in {"RawBlock", "RawInline"}:
            form, raw = c
            if form not in ("tex", "latex"):
                raise BuildError(f"{origin}: unsupported raw {form}: {raw[:140]!r}; use native Markdown or give an explicit conversion")
            safe_tex(raw, origin, raw=True)
        if t == "Math":
            safe_tex(c[1], origin)
            if c[0]["t"] == "DisplayMath":
                c[1] = normalize_display_tag(c[1], origin)
                c[1] = normalize_split_alignment(c[1])
    return doc


def attrs(n):
    t, c = n["t"], n.get("c")
    if t == "Header":
        return c[1]
    if t in {"Div", "Span", "CodeBlock", "Code", "Link", "Image", "Table", "Figure"}:
        return c[0]
    return None


def normalize_path(path: str) -> str:
    if "\\" in path or "\x00" in path:
        raise BuildError(f"Invalid source path: {path!r}")
    n = posixpath.normpath(path)
    if n in {"", ".", ".."} or n.startswith(("../", "/")):
        raise BuildError(f"Path escapes repository or is empty: {path!r}")
    return n


def local_file(root: Path, rel: str) -> Path:
    p = root.joinpath(*PurePosixPath(normalize_path(rel)).parts).resolve()
    if not p.is_relative_to(root):
        raise BuildError(f"Path escapes repository: {rel!r}")
    return p


def source_path(root: Path, p: Path):
    try:
        return p.resolve().relative_to(root).as_posix()
    except ValueError:
        return None


class Edition:
    def __init__(self, root, edition, out, args):
        self.root, self.edition, self.out, self.args = root, edition, out, args
        self.builder_sha = hashes(Path(__file__).read_bytes())
        self.nav_cache = {}
        self.asset_bytes = {}
        self.warnings = set()
        self.inputs = []
        self.labels = {}
        self.items = []
        self.parts = {}
        self.intro_meta = {}
        self.api = None
        self.github_url = self.get_github()
        navpath = edition / "source-revision.txt"
        rev = args.revision or (navpath.read_text().strip() if navpath.is_file() else "HEAD")
        if not rev or rev.startswith("-"):
            raise BuildError("Invalid source revision")
        self.base = gitstr(root, "rev-parse", "--verify", f"{rev}^{{commit}}")
        self.epoch = gitstr(root, "show", "-s", "--format=%ct", self.base)
        self.has_pin = navpath.is_file() or bool(args.revision)
        if not self.has_pin:
            self.warn("No source-revision.txt or --revision; using HEAD as navigation baseline. Pin it before committing generated output.")

    def get_github(self):
        if self.args.repository_url:
            u = self.args.repository_url.rstrip("/")
        else:
            rem = gitstr(self.root, "remote", "get-url", "origin", fatal=False)
            m = re.fullmatch(r"(?:https://github\.com/|git@github\.com:)([^/]+/[^/]+?)(?:\.git)?", rem)
            if not m:
                raise BuildError("Origin is not a GitHub URL; pass --repository-url https://github.com/OWNER/REPOSITORY")
            u = "https://github.com/" + m.group(1)
        if not re.fullmatch(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", u):
            raise BuildError(f"Unsupported repository URL: {u}")
        return u

    def warn(self, msg):
        self.warnings.add(msg)

    def exists_at(self, ref, rel):
        return git(self.root, "cat-file", "-e", f"{ref}:{rel}", fatal=False).returncode == 0

    def nav_ref_for(self, rel):
        if rel in self.nav_cache:
            return self.nav_cache[rel]
        if self.exists_at(self.base, rel):
            ref = self.base
        else:
            ref = gitstr(self.root, "log", "-1", "--format=%H", self.base, "--", rel, fatal=False)
            if not ref or not self.exists_at(ref, rel):
                ref = None
        self.nav_cache[rel] = ref
        return ref

    def repo_url(self, rel, fragment="", query=""):
        ref = self.nav_ref_for(rel)
        if ref is None:
            if self.args.strict_links:
                raise BuildError(f"No tracked revision at or before the navigation baseline for link target {rel}")
            if local_file(self.root, rel).exists():
                self.warn(f"Navigation target beyond the baseline: {rel}; preserved as an explicitly mutable main-branch link")
                ref = "main"
            else:
                self.warn(f"Unresolved tracked navigation target: {rel}; preserved as a baseline link")
                ref = self.base
        typ = "tree" if local_file(self.root, rel).is_dir() else "blob"
        url = f"{self.github_url}/{typ}/{ref}/{quote(rel, safe='/')}"
        if query:
            url += "?" + query
        if fragment:
            url += "#" + quote(unquote(fragment), safe="-_.:/")
        return url

    def add_input(self, kind, src, data, **extra):
        local = source_path(self.root, src)
        name = local or src.relative_to(self.edition).as_posix()
        self.inputs.append({
            "kind": kind, "path": name, "scope": "repository" if local else "edition",
            "bytes": len(data), "sha256": hashes(data), **extra,
        })
        return local

    def load_piece(self, kind, src, title, prefix):
        data = src.read_bytes()
        local = source_path(self.root, src)
        extra = {}
        if kind == "proof" or (kind == "bibliography" and src == self.root / "references.md"):
            ref = self.nav_ref_for(local)
            if ref:
                baseline = git(self.root, "show", f"{ref}:{local}").stdout
                extra = {"navigation_revision": ref, "matches_navigation_revision": baseline == data}
            else:
                extra = {"navigation_revision": None, "matches_navigation_revision": None}
        self.add_input(kind, src, data, **extra)
        origin = local or src.name
        doc = read_doc(data, origin, self.args.pandoc)
        if self.api and self.api != doc["pandoc-api-version"]:
            raise BuildError("Inconsistent Pandoc API versions")
        self.api = doc["pandoc-api-version"]
        if kind == "intro":
            self.intro_meta = doc["meta"]
            unwanted = set(self.intro_meta) - META_KEYS
            if unwanted:
                raise BuildError(f"Unsupported intro YAML fields: {', '.join(sorted(unwanted))}")
            for n in ast_maps(list(self.intro_meta.values())):
                if n["t"] in {"RawBlock", "RawInline", "Image"}:
                    raise BuildError("Raw content and media are not allowed in intro YAML")
                if n["t"] == "Math":
                    safe_tex(n["c"][1], origin)
        elif doc["meta"]:
            nonempty = [k for k in doc["meta"] if k not in {"title"}]
            if nonempty:
                raise BuildError(f"{origin}: metadata would be discarded outside introduction: {', '.join(nonempty)}")
        anchors = {}
        headers = [n for n in ast_maps(doc["blocks"]) if n["t"] == "Header"]
        for n in ast_maps(doc["blocks"]):
            at = attrs(n)
            if not at or not at[0]:
                continue
            original = at[0]
            if original in anchors:
                raise BuildError(f"{origin}: duplicate anchor {original!r}")
            at[0] = f"{prefix}--{original}"
            anchors[original] = at[0]
        if local:
            if local in self.labels:
                raise BuildError(f"Same document included more than once: {local}")
            self.labels[local] = (prefix, anchors)
        if headers:
            smallest = min(n["c"][0] for n in headers)
            for head in headers:
                h = 2 + head["c"][0] - smallest
                if h > 6:
                    raise BuildError(f"{origin}: heading deeper than the supported chapter/section structure")
                head["c"][0] = h
        self.items.append((kind, src, local, title, prefix, anchors, doc["blocks"], extra))

    def resolve(self, raw, *, local, anchors, origin):
        x = urlsplit(raw)
        if x.scheme:
            if x.scheme not in {"https", "http", "mailto"}:
                raise BuildError(f"{origin}: unsupported URI scheme in {raw!r}")
            return raw
        if x.netloc:
            return "https:" + raw
        fragment = unquote(x.fragment)
        if not x.path and fragment:
            if fragment in anchors:
                return "#" + anchors[fragment]
            self.warn(f"{origin}: unresolved local anchor {fragment!r}")
            if self.args.strict_links or not local:
                raise BuildError(f"{origin}: missing local anchor {fragment!r}")
            return self.repo_url(local, fragment, x.query)
        if not x.path:
            raise BuildError(f"{origin}: unsupported empty link target {raw!r}")
        p = unquote(x.path)
        joined = normalize_path(p.lstrip("/") if p.startswith("/") else posixpath.join(posixpath.dirname(local or ""), p))
        if joined in self.labels and not x.query:
            prefix, other = self.labels[joined]
            if not fragment:
                return "#" + prefix
            if fragment in other:
                return "#" + other[fragment]
            self.warn(f"{origin}: anchor {fragment!r} absent from included target {joined}; kept its original versioned link")
            if self.args.strict_links:
                raise BuildError(f"{origin}: anchor {fragment!r} not in {joined}")
        return self.repo_url(joined, fragment, x.query)

    def image(self, raw, local, origin):
        x = urlsplit(raw)
        if x.scheme or x.netloc or x.query or x.fragment:
            raise BuildError(f"{origin}: images must be local and versionable, not {raw!r}")
        p = unquote(x.path)
        name = normalize_path(p.lstrip("/") if p.startswith("/") else posixpath.join(posixpath.dirname(local or ""), p))
        src = local_file(self.root, name)
        ext = src.suffix.lower()
        if not src.is_file() or ext not in {".png", ".jpeg", ".jpg", ".pdf"}:
            raise BuildError(f"{origin}: missing or unsupported local image {name!r}; use PNG/JPEG/PDF")
        data = src.read_bytes()
        if ext == ".png" and not data.startswith(b"\x89PNG\r\n\x1a\n"):
            raise BuildError(f"{origin}: invalid PNG signature for {name}")
        if ext in {".jpg", ".jpeg"} and not data.startswith(b"\xff\xd8"):
            raise BuildError(f"{origin}: invalid JPEG signature for {name}")
        if ext == ".pdf" and not data.startswith(b"%PDF-"):
            raise BuildError(f"{origin}: invalid PDF signature for {name}")
        dest = f"assets/{hashes(data)}{ext}"
        if dest not in self.asset_bytes:
            self.add_input("asset", src, data, output=dest)
            self.asset_bytes[dest] = data
        return dest

    def assemble(self):
        intro, entries = self.edition / "intro.md", self.edition / "proofs.tsv"
        if not intro.is_file() or not entries.is_file():
            raise BuildError(f"Edition needs intro.md and proofs.tsv: {self.edition}")
        self.add_input("proofs-manifest", entries, entries.read_bytes())
        self.load_piece("intro", intro, "Introduction", "introduction")
        seen = set()
        next_part = None
        for lineno, line in enumerate(entries.read_text(encoding="utf-8-sig").splitlines(), 1):
            part = re.match(r"^\s*#\s*part:\s*(.*?)\s*$", line, re.I)
            if part:
                if not part.group(1) or next_part is not None:
                    raise BuildError(f"{entries}:{lineno}: empty part or previous part has no proofs")
                next_part = part.group(1)
                continue
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            a = line.split("\t")
            if len(a) != 2 or not a[0].strip() or not a[1].strip():
                raise BuildError(f"{entries}:{lineno}: expected path TAB title")
            rel, title = normalize_path(a[0].strip()), a[1].strip()
            if rel in seen:
                raise BuildError(f"{entries}:{lineno}: repeated proof {rel}")
            seen.add(rel)
            src = local_file(self.root, rel)
            if not src.is_file() or src.suffix.lower() not in {".md", ".markdown"}:
                raise BuildError(f"{entries}:{lineno}: source isn't a Markdown file: {rel}")
            prefix = "proof-" + slug(src.stem) + "-" + hashes(rel.encode())[:10]
            if next_part is not None:
                self.parts[prefix] = next_part
                next_part = None
            self.load_piece("proof", src, title, prefix)
        if next_part is not None:
            raise BuildError(f"{entries}: final part has no proofs")
        if self.parts and self.items[1][4] not in self.parts:
            raise BuildError(f"{entries}: put a part marker before the first proof when grouping the edition")
        if not seen:
            raise BuildError(f"Empty proof manifest: {entries}")
        bib = self.edition / "bibliography.md"
        if not bib.is_file():
            bib = self.root / "references.md"
            if not bib.is_file():
                raise BuildError("No bibliography.md or repository references.md: a source bibliography is required")
            self.warn("Using the complete repository bibliography; supply edition bibliography.md for a curated list.")
        self.load_piece("bibliography", bib, "Bibliography and references", "bibliography")
        blocks = []
        for kind, src, local, title, prefix, anchors, bs, extra in self.items:
            label = local or src.name
            for n in ast_maps(bs):
                if n["t"] == "Link":
                    n["c"][2][0] = self.resolve(n["c"][2][0], local=local, anchors=anchors, origin=label)
                elif n["t"] == "Image":
                    n["c"][2][0] = self.image(n["c"][2][0], local, label)
            chapter = self.parts.get(prefix)
            if chapter:
                part_id = "part-" + slug(chapter) + "-" + hashes(prefix.encode())[:8]
                blocks.append(node("Header", [1, [part_id, [], []], seq_text(chapter)]))
            level = 2 if self.parts and kind == "proof" else 1
            if level == 2:
                for n in ast_maps(bs):
                    if n["t"] == "Header":
                        if n["c"][0] >= 6:
                            raise BuildError(f"{label}: grouping would create a heading beyond level six")
                        n["c"][0] += 1
            blocks.append(node("Header", [level, [prefix, [], []], seq_text(title)]))
            if kind == "proof" or extra:
                if not extra.get("navigation_revision"):
                    self.warn(f"No immutable GitHub source for {label}; the current bytes are recorded in sources.json.")
                caption = [
                    node("Str", "Source"), node("Str", ":"), node("Space"),
                    node("Code", [["", [], []], label]),
                ]
                if extra.get("navigation_revision"):
                    caption += [node("Space"), node("Link", [["", [], []], seq_text("pinned repository snapshot"), [self.repo_url(local), ""]])]
                    if not extra.get("matches_navigation_revision"):
                        caption += [node("Space")] + seq_text("(this edition uses updated source bytes; see sources.json).")
                blocks.append(node("Para", caption))
            blocks.extend(bs)
        for n in ast_maps(list(self.intro_meta.values())):
            if n["t"] == "Link":
                intro = self.items[0]
                n["c"][2][0] = self.resolve(n["c"][2][0], local=intro[2], anchors=intro[5], origin="intro metadata")
        meta = {**self.intro_meta}
        meta.setdefault("title", value_meta(self.edition.name.replace("-", " ").title()))
        meta.setdefault("lang", value_meta("en"))
        # Rendering settings are controlled by this program, not raw preamble code.
        for key, default in {
            **FONT_DEFAULTS, "documentclass": "book", "fontsize": "11pt",
            "geometry": "margin=1in", "classoption": "oneside",
        }.items():
            meta.setdefault(key, value_meta(default))
        allowed_classes = {"book", "report", "article", "scrbook", "scrreprt", "scrartcl"}
        if rich_text(meta["documentclass"]).strip() not in allowed_classes:
            raise BuildError("intro documentclass must be book, report, article, scrbook, scrreprt, or scrartcl")
        # These fields are interpolated as LaTeX options in the Pandoc template.
        for key in ("documentclass", "fontsize", "geometry", "classoption", *FONT_DEFAULTS):
            for m in ast_maps(meta[key]):
                if m["t"] == "Str" and re.search(r"[^A-Za-z0-9 .,+*=_:-]", m["c"]):
                    raise BuildError(f"Unsafe TeX option character in intro metadata {key}")
        source_note = [
            node("Plain", seq_text("Edition navigation baseline:") + [node("Space"), node("Code", [["", [], []], self.base])]),
            node("Plain", seq_text("Source bytes and navigation revisions are recorded in the accompanying sources.json.")),
        ]
        blocks[1:1] = [node("BlockQuote", source_note)]
        return {"pandoc-api-version": self.api, "meta": meta, "blocks": blocks}

    def render(self, stage):
        obj = self.assemble()
        ast = json_bytes(obj)
        for name, data in self.asset_bytes.items():
            f = stage / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
        env = os.environ.copy()
        env.update({
            "SOURCE_DATE_EPOCH": self.epoch, "FORCE_SOURCE_DATE": "1", "TZ": "UTC",
            "LC_ALL": "C.UTF-8", "openin_any": "p", "openout_any": "p",
        })
        # No tool should update user or system TeX/font caches. Existing format
        # search paths may still be supplied with TEXFORMATS.
        for key, name in (("TEXMFVAR", "texmf-var"), ("TEXMFCONFIG", "texmf-config"),
                          ("TEXMFCACHE", "texmf-cache"), ("XDG_CACHE_HOME", "xdg-cache")):
            scratch = stage / name
            scratch.mkdir()
            env[key] = str(scratch)
        if self.args.cloud_tex_tree:
            env["TEXMF"] = "{/usr/share/texlive/texmf-dist,/usr/share/texmf," + env["TEXMFVAR"] + "}"
        engine = self.args.engine
        header = stage / "print-header.tex"
        print_header = TEX_HEADER
        if self.edition.name == "rebuild":
            # Keep full literal provenance identifiers visible in the equation-first edition.
            print_header += r"\AtBeginDocument{\emergencystretch=9em\relax\tolerance=2500\relax}" + "\n"
        header.write_text(print_header, encoding="utf-8")
        md = run([self.args.pandoc, "--from=json", "--to", WRITER_MD, "--standalone", "--wrap=none", "--fail-if-warnings"], data=ast, cwd=stage, env=env)
        (stage / "combined.md").write_bytes(md.stdout)
        article = rich_text(self.intro_meta.get("documentclass", {})).strip() in {"article", "scrartcl"}
        tex = run(
            [self.args.pandoc, "--from=json", "--to=latex", "--standalone", f"--pdf-engine={engine}",
             "--toc", f"--toc-depth={2 if article else 1}", "--number-sections", "--top-level-division", "section" if article else "chapter",
             "--include-in-header", header.name, "--fail-if-warnings"],
            data=ast, cwd=stage, env=env,
        )
        tex_bytes = tex.stdout.replace(b"\\begin{verbatim}", b"\\begin{Verbatim}").replace(
            b"\\end{verbatim}", b"\\end{Verbatim}"
        )
        (stage / "manuscript.tex").write_bytes(tex_bytes)
        if not self.args.tex_only:
            previous_aux = None
            for pass_ in range(1, 5):
                run([engine, "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error",
                     "-file-line-error", "manuscript.tex"], cwd=stage, env=env, quiet=True)
                logfile = (stage / "manuscript.log").read_text(encoding="utf-8", errors="replace")
                glyphs = [x for x in logfile.splitlines() if "Missing character:" in x]
                if glyphs:
                    raise BuildError("LaTeX dropped glyphs; select a font or use explicit TeX math:\n" + "\n".join(dict.fromkeys(glyphs)))
                aux = tuple((stage / f"manuscript.{ext}").read_bytes() for ext in ("aux", "toc", "out") if (stage / f"manuscript.{ext}").is_file())
                if aux == previous_aux and "Rerun to get" not in logfile and "Rerun to get outlines right" not in logfile:
                    break
                previous_aux = aux
            else:
                raise BuildError("LaTeX cross-references did not stabilize after four passes")
            if re.search(r"(?:There were undefined references|Citation .{1,100} undefined)", logfile):
                raise BuildError("LaTeX reported unresolved \u005cref or \u005ccite; use named Markdown links or add actual bibliography entries")
            if (stage / "manuscript.pdf").stat().st_size < 500:
                raise BuildError("LaTeX produced an invalid or empty PDF")
        pv = run([self.args.pandoc, "--version"], env=env).stdout.decode().splitlines()[0]
        lv = None if self.args.tex_only else run([engine, "--version"], env=env).stdout.decode().splitlines()[0]
        manifest = {
            "format": 1, "edition": self.edition.name, "repository": self.github_url,
            "navigation_baseline": self.base, "source_date_epoch": int(self.epoch),
            "inputs": self.inputs, "builder_sha256": self.builder_sha,
            "pandoc": pv, "tex_engine": lv, "unresolved": sorted(self.warnings - {msg for msg in self.warnings if msg.startswith("Using ")}),
            "outputs": {name: hashes((stage / name).read_bytes()) for name in (*PRODUCTS[:-1], *self.asset_bytes) if (stage / name).is_file()},
        }
        manifest["source_digest"] = hashes(json_bytes({k: manifest[k] for k in ("navigation_baseline", "inputs", "builder_sha256")}))
        (stage / "sources.json").write_bytes(json_bytes(manifest))
        for warning in sorted(self.warnings):
            print(f"{self.edition.name}: {warning}", file=sys.stderr)

    def install(self, stage):
        names = [name for name in (*PRODUCTS, *self.asset_bytes) if (stage / name).is_file()]
        if self.args.check:
            stale = [
                name for name in names
                if not (name == "combined.md" and not (self.out / name).is_file())
                and (not (self.out / name).is_file() or (self.out / name).read_bytes() != (stage / name).read_bytes())
            ]
            if stale:
                raise BuildError(f"{self.edition.name}: missing or stale outputs: {', '.join(stale)}")
            print(f"{self.edition.name}: outputs are current (including exact PDF bytes)" if not self.args.tex_only else f"{self.edition.name}: TeX-only outputs are current")
            return
        self.out.mkdir(parents=True, exist_ok=True)
        for name in names:
            if name == "combined.md" and self.args.no_combined:
                continue
            dest = self.out / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as t:
                t.write((stage / name).read_bytes())
            os.replace(t.name, dest)
            dest.chmod(0o644)
        if self.args.tex_only:
            print(f"{self.edition.name}: TeX-only; any pre-existing PDF was left unchanged")
        else:
            print(f"{self.edition.name}: {self.out / 'manuscript.pdf'}")


def args_for(argv):
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("repo_dir", type=Path, nargs="?", help="repository (optional positional form)")
    a.add_argument("edition_dir", type=Path, nargs="?", help="specific edition directory (optional positional form)")
    a.add_argument("--root", type=Path, help="repository checkout")
    a.add_argument("--edition", choices=["native", "rebuild", "all"], default="all")
    a.add_argument("--editions-dir", type=Path, help="parent for native/rebuild (default: ROOT/manuscript/print)")
    a.add_argument("--output", type=Path, help="directory for generated files; one explicit edition only")
    a.add_argument("--revision", help="immutable navigation pin; default edition source-revision.txt then HEAD")
    a.add_argument("--repository-url", help="GitHub basis if git origin is not GitHub")
    a.add_argument("--pandoc", default="pandoc")
    a.add_argument("--engine", choices=["lualatex", "xelatex"], default="lualatex",
                   help="Unicode PDF engine (default: lualatex; xelatex is a supported alternative)")
    a.add_argument("--cloud-tex-tree", action="store_true",
                   help="use explicit Debian TeX tree paths if the system ls-R cache is missing")
    a.add_argument("--strict-links", action="store_true")
    a.add_argument("--tex-only", action="store_true")
    a.add_argument("--no-combined", action="store_true", help="omit optional combined.md from installed outputs")
    a.add_argument("--check", action="store_true", help="rebuild in scratch and compare; never touch outputs")
    return a.parse_args(argv)


def main(argv=None):
    args = args_for(argv)
    try:
        if args.repo_dir and args.root:
            raise BuildError("Specify the repository only once")
        root = (args.root or args.repo_dir or Path(__file__).resolve().parents[2]).resolve()
        if gitstr(root, "rev-parse", "--show-toplevel") != str(root):
            raise BuildError(f"Not the repository root: {root}")
        if args.edition_dir:
            editions = [args.edition_dir]
        else:
            parent = args.editions_dir or root / "manuscript" / "print"
            editions = [parent / e for e in ("native", "rebuild")] if args.edition == "all" else [parent / args.edition]
        if args.output and len(editions) != 1:
            raise BuildError("--output requires one edition")
        for exe in ([args.pandoc] if args.tex_only else [args.pandoc, args.engine]):
            if not shutil.which(exe):
                raise BuildError(f"Required executable not found: {exe}")
        for folder in editions:
            dest = (args.output or folder).resolve()
            with tempfile.TemporaryDirectory(prefix="shtuka-print-") as directory:
                builder = Edition(root, folder.resolve(), dest, args)
                stage = Path(directory)
                builder.render(stage)
                builder.install(stage)
        return 0
    except (BuildError, OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"manuscript build: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
