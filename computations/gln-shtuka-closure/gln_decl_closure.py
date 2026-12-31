#!/usr/bin/env python3
"""Approximate dependency closure of a declaration of constantterm/gln `Challenge.lean`, by name resolution.

Usage: python3 gln_decl_closure.py Challenge.lean <line of the root declaration> > closure.csv

`Challenge.lean` is a concatenation of files, each starting with `section` / `new_file` (namespaces and
`open`s are reset there). For every declaration
the script records its full name (current `namespace` stack) and the namespaces opened in its file block. An
identifier `t` met in a reached declaration resolves, as Lean would try, to `N.t` for each prefix `N` of the
current namespace, then to `O.t` for each opened namespace `O`, then to `t` itself. A dotted identifier `x.f`
whose head `x` is not a known namespace (generalized field notation on a variable, e.g. `W.Flag`) resolves to
`S.f` for every structure or class `S` already reached. Names declared in Lean core or Mathlib are ignored.

Limits: no type information, so field notation may over-include homonymous fields of reached structures, and
`export`, `local notation`, `variable` instance arguments and macros are not followed. The output is a reading
aid, not Lean's dependency set (which only the elaborator, e.g. `#print axioms` or `Lean.Environment`, gives).
Pure standard library.
"""
import re
import sys

DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(def|abbrev|structure|class|instance|theorem|lemma|inductive|opaque|axiom)\s+([^\s:({\[]+)")
IDENT = re.compile(r"(?<![\w'.])[^\W\d][\w'.]*")


def parse(lines):
    ns, opens, decls = [], [], []
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if s == "new_file":
            opens, ns = [], []
        m = re.match(r"^namespace\s+(\S+)", s)
        if m:
            ns.append(m.group(1))
            continue
        m = re.match(r"^end\s+(\S+)$", s)
        if m and m.group(1) in ns:
            while ns and ns.pop() != m.group(1):
                pass
            continue
        m = re.match(r"^open\s+(?:scoped\s+)?(.*?)(?:\s+in)?$", s)
        if m and "(" not in m.group(1):
            opens.extend(m.group(1).split())
            continue
        m = DECL.match(line)
        if m:
            decls.append({"start": i, "end": None, "name": ".".join(ns + [m.group(2)]), "kind": m.group(1),
                          "ns": ".".join(ns), "opens": list(opens)})
    for k, d in enumerate(decls):
        d["end"] = decls[k + 1]["start"] - 1 if k + 1 < len(decls) else len(lines)
    return decls


def candidates(tok, d, opened_full):
    prefixes = []
    parts = d["ns"].split(".") if d["ns"] else []
    for k in range(len(parts), 0, -1):
        prefixes.append(".".join(parts[:k]))
    for o in d["opens"]:
        prefixes.append(o)
        for k in range(len(parts), 0, -1):
            prefixes.append(".".join(parts[:k]) + "." + o)
    out = [p + "." + tok for p in prefixes] + [tok]
    return out


def main():
    lines = open(sys.argv[1], encoding="utf-8").read().split("\n")
    root_line = int(sys.argv[2])
    decls = parse(lines)
    names = {d["name"]: d for d in decls}
    namespaces = {d["name"].rsplit(".", 1)[0] for d in decls if "." in d["name"]}
    root = next(d for d in decls if d["start"] == root_line)
    seen, todo = {root["name"]}, [root]
    while todo:
        d = todo.pop()
        text = re.sub(r"--.*", "", "\n".join(lines[d["start"] - 1 : d["end"]]))
        structs = [n for n in seen if names[n]["kind"] in ("structure", "class")]
        for tok in set(IDENT.findall(text)):
            hits = [c for c in candidates(tok, d, None) if c in names]
            if not hits and "." in tok:
                head, field = tok.split(".", 1)
                if not any(ns == head or ns.endswith("." + head) for ns in namespaces):
                    hits = [s + "." + field for s in structs if s + "." + field in names]
            for h in hits[:1] if "." not in tok or hits[:1] else hits:
                if h not in seen:
                    seen.add(h)
                    todo.append(names[h])
    print("line_start,line_end,kind,name")
    for n in sorted(seen, key=lambda n: names[n]["start"]):
        d = names[n]
        print(f"{d['start']},{d['end']},{d['kind']},{n}")


if __name__ == "__main__":
    main()
