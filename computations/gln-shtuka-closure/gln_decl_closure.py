#!/usr/bin/env python3
"""Deterministic lexical reading inventory, not Lean's elaborated dependencies."""
import argparse
from collections import Counter, defaultdict, deque
import csv
from dataclasses import dataclass
import json
from pathlib import Path
import re
import sys

PART = r"(?:[^\W\d][\w']*|«[^»\n]+»)"
NAME = rf"{PART}(?:\.{PART})*"
TOKEN = re.compile(rf"(?<![\w'.]){NAME}")
# The pinned file convention is column-zero declaration/command starts.
DECL = re.compile(
    r"^(?:@\[[^\n]*?\][ \t]+)*"
    r"(?:(?:private|protected|noncomputable|partial|unsafe|local|scoped)[ \t]+)*"
    rf"(def|abbrev|structure|class|instance|theorem|lemma|inductive|opaque|axiom)[ \t]+({NAME})"
    r"(?=[ \t:({\[]|$)"
)
COMMAND = re.compile(
    r"^(?:namespace|(?:noncomputable[ \t]+)?section|end|open|new_file|variable[s]?|"
    r"include|omit|set_option|attribute|import|universe[s]?|macro(?:_rules)?|"
    r"elab(?:_rules)?|(?:local[ \t]+|scoped[ \t]+)?notation|syntax|export|"
    r"infix[lr]?|prefix|postfix|#\w+)(?=[ \t]|$)"
)
QUALIFIED = re.compile(rf"\A{NAME}\Z")
RAW_STRING = re.compile(r'r(#[#]*)?"')
CHAR_LITERAL = re.compile(r"'(?:\\[^\n]|[^'\\\n])'")
OWNER_KINDS = {"structure", "class", "inductive", "def", "abbrev"}


def mask_noncode(source):
    """Replace comments and literals with spaces, retaining positions and line breaks."""
    def masked(part):
        return "".join("\n" if c == "\n" else " " for c in part)

    out, i = [], 0
    while i < len(source):
        if source.startswith("--", i):
            j = source.find("\n", i)
            if j < 0:
                j = len(source)
        elif source.startswith("/-", i):
            depth, j = 1, i + 2
            while depth and j < len(source):
                if source.startswith("/-", j):
                    depth, j = depth + 1, j + 2
                elif source.startswith("-/", j):
                    depth, j = depth - 1, j + 2
                else:
                    j += 1
        elif source[i] == '"':
            j = i + 1
            while j < len(source):
                if source[j] == "\\":
                    j += 2
                elif source[j] == '"':
                    j += 1
                    break
                else:
                    j += 1
        elif source[i] == "«":
            j = source.find("»", i + 1)
            if j < 0:
                out.append(source[i:])
                break
            out.append(source[i:j + 1])
            i = j + 1
            continue
        else:
            before = i == 0 or not (source[i - 1].isalnum() or source[i - 1] in "_'")
            raw = RAW_STRING.match(source, i) if source[i] == "r" and before else None
            char = CHAR_LITERAL.match(source, i) if source[i] == "'" and before else None
            if raw:
                close = '"' + (raw.group(1) or "")
                end = source.find(close, raw.end())
                j = len(source) if end < 0 else end + len(close)
            elif char:
                j = char.end()
            else:
                out.append(source[i])
                i += 1
                continue
        out.append(masked(source[i:j]))
        i = j
    return "".join(out)


@dataclass(frozen=True)
class Decl:
    name: str
    kind: str
    start: int
    end: int
    namespace: tuple
    opens: tuple
    tokens: tuple
    sorry: bool


def absolute(name, ns):
    if name.startswith("_root_."):
        return tuple(name.removeprefix("_root_.").split("."))
    return ns + tuple(name.split("."))


def open_entries(arg):
    """Read plain opens and one simple selective open, but not notation/private opens."""
    if arg.startswith(("scoped ", "private ")) or any(
        x in arg.split() for x in ("hiding", "renaming", "from")
    ):
        return ()
    match = re.fullmatch(rf"({NAME})\s+\(([^()]*)\)", arg)
    if match:
        only = frozenset(match.group(2).split())
        return ((match.group(1), only),) if all(QUALIFIED.fullmatch(x) for x in only) else ()
    parts = arg.split()
    return tuple((p, None) for p in parts) if all(QUALIFIED.fullmatch(x) for x in parts) else ()


def declarations(source):
    lines = mask_noncode(source).splitlines()
    starts = [
        i for i, line in enumerate(lines)
        if DECL.match(line) or COMMAND.match(line) or line.startswith("@[")
    ]
    ends = starts[1:] + [len(lines)]
    ns, opens, variables = (), (), ()
    scopes, pending_opens = [], ()
    result = {}
    for i, end in zip(starts, ends):
        line = lines[i]
        block = "\n".join(lines[i:end]).rstrip()
        if line.startswith("namespace "):
            name = line.split(maxsplit=1)[1].strip()
            scopes.append((name, ns, opens, variables))
            ns = absolute(name, ns)
        elif re.fullmatch(r"(?:noncomputable\s+)?section(?:\s+\S+)?\s*", line):
            words = line.split()
            name = None if words[-1] == "section" else words[-1]
            scopes.append((name, ns, opens, variables))
        elif re.fullmatch(r"end(?:\s+\S+)?\s*", line):
            words = line.split()
            name = words[1] if len(words) == 2 else None
            if scopes and (name is None or scopes[-1][0] == name):
                _, ns, opens, variables = scopes.pop()
        elif re.match(r"^new_file(?:\s|$)", line):
            opens, variables, pending_opens = (), (), ()
        elif line.startswith("open "):
            arg = line[5:].strip()
            one_shot = arg.endswith(" in")
            o = open_entries(arg[:-3] if one_shot else arg)
            if one_shot:
                pending_opens += o
            else:
                opens += o
        elif re.match(r"^(?:variables?|include)(?:\s|$)", line):
            variables += tuple(TOKEN.findall(block))
        elif (match := DECL.match(line)):
            kind, name = match.groups()
            if kind == "instance" and name in {"priority", "where"}:
                pending_opens = ()
                continue
            full = ".".join(absolute(name, ns))
            body_tokens = tuple(TOKEN.findall(block))
            if full not in result:
                result[full] = Decl(
                    full, kind, i + 1, i + len(block.splitlines()), ns,
                    opens + pending_opens, tuple(sorted(set(body_tokens + variables))),
                    "sorry" in body_tokens,
                )
            pending_opens = ()
        elif not line.startswith("@["):
            pending_opens = ()
    return result


def direct_hits(token, decl, decls):
    if token.startswith("_root_."):
        name = token.removeprefix("_root_.")
        return (name,) if name in decls else ()
    ns = decl.namespace
    prefixes = tuple(".".join(ns[:k]) for k in range(len(ns), 0, -1))
    candidates = [token, *(p + "." + token for p in prefixes)]
    head = token.split(".", 1)[0]
    for opened, only in decl.opens:
        if only is not None and head not in only:
            continue
        candidates.append(opened + "." + token)
        candidates.extend(p + "." + opened + "." + token for p in prefixes)
    return tuple(sorted({name for name in candidates if name in decls}))


def inventory(root, decls):
    """Monotone least fixed point for the chosen direct and field heuristics."""
    methods = defaultdict(lambda: defaultdict(set))
    for name in decls:
        if "." in name:
            owner, member = name.rsplit(".", 1)
            methods[owner][member].add(name)
    namespaces = frozenset(
        ".".join(parts[:k])
        for name in decls
        for parts in (name.split("."),)
        for k in range(1, len(parts))
    )
    seen, todo, requested = {root}, deque([root]), set()
    active = defaultdict(set)

    def visit(names):
        for name in sorted(names):
            if name not in seen:
                seen.add(name)
                todo.append(name)

    while todo:
        d = decls[todo.popleft()]
        if d.kind in OWNER_KINDS and d.name in methods:
            for field, names in sorted(methods[d.name].items()):
                active[field].update(names)
                if field in requested:
                    visit(names)
        for token in d.tokens:
            hits = direct_hits(token, d, decls)
            if hits:
                visit(hits)
            elif "." in token and not token.startswith("_root_."):
                head, *fields = token.split(".")
                if head not in namespaces:
                    for field in fields:
                        requested.add(field)
                        visit(active[field])
    return sorted((decls[name] for name in seen), key=lambda d: (d.start, d.name))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", help="fully qualified declaration name, or its start line")
    parser.add_argument("--comparator", type=Path, help="read comparator theorem_names as data")
    parser.add_argument("--stats", action="store_true", help="write lexical inventory counts to stderr")
    args = parser.parse_args(argv)
    decls = declarations(args.source.read_text(encoding="utf-8"))
    root = args.target
    if root.isdecimal():
        root = next((d.name for d in decls.values() if d.start == int(root)), "")
    if root not in decls:
        parser.error(f"no indexed declaration for {args.target!r}")
    rows = inventory(root, decls)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("line_start", "line_end", "kind", "name"))
    writer.writerows((d.start, d.end, d.kind, d.name) for d in rows)
    if args.stats:
        holes = [d.name for d in rows if d.sorry]
        stats = dict(
            target=root, indexed=len(decls), declarations=len(rows),
            by_kind=dict(Counter(d.kind for d in rows)), lexical_sorry=len(holes),
        )
        if args.comparator:
            listed = set(json.loads(args.comparator.read_text(encoding="utf-8"))["theorem_names"])
            stats.update(
                comparator_names=len(listed),
                lexical_sorry_listed=sum(hole in listed for hole in holes),
                lexical_sorry_not_listed=sorted(set(holes) - listed),
            )
        print(json.dumps(stats, ensure_ascii=False, sort_keys=True), file=sys.stderr)


if __name__ == "__main__":
    main()
