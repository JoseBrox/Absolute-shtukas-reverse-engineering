"""Clean-environment replay of the Python checkers in computations/CP-*.

Runs each listed script in its own directory with `python -I` and compares its
stdout with the output recorded in the repository: text after stripping trailing
whitespace and blank lines, JSON after parsing. Several scripts may share one
recorded file; they are then concatenated in the listed order. Scripts without a
recorded output are run and their output is written next to this file.

This tests reproducibility only, not mathematical correctness: it re-executes the
repository's own code, it is not a second implementation.

Usage:
    python -I replay.py REPO_ROOT [--only CP-108,...]   # replay
    python -I replay.py --selftest                       # negative controls
Standard library only. CC BY 4.0.
"""
import json
import os
import subprocess
import sys
import time

# (directory, [scripts], recorded output or None, kind)
MANIFEST = [
    *[(f"CP-{n:03d}", ["check.py"], "output.json", "json") for n in range(99, 108)],
    *[(f"CP-{n}", ["check.py"], "output.txt", "text")
      for n in (108, 109, 110, 111, 112, 114, 116, 117, 118, 120, 121, 122)],
    ("CP-113", ["chart.py", "indices.py"], "output.txt", "text"),
    ("CP-115", ["check.py", "finite.py"], "output.txt", "text"),
    ("CP-119", ["check.py"], "output.txt", "text"),
    ("CP-119", ["harmonic.py"], "harmonic.txt", "text"),
    ("CP-119", ["replay.py"], "replay.txt", "text"),
    ("CP-H01", ["certify.py"], "output.txt", "text"),
    ("CP-S04", ["check_ir77_review.py"], "check_ir77_review-output.txt", "text"),
    ("CP-S18", ["check.py"], "output.txt", "text"),
    ("CP-IR77", ["check_profiles.py"], None, "text"),
    ("CP-IR78", ["check_correction.py"], None, "text"),
    ("CP-IR79", ["check_scales.py"], None, "text"),
    ("CP-S17", ["smith_check.py"], None, "text"),
]


def norm_text(s):
    return [line.rstrip() for line in s.splitlines() if line.strip()]


def same(produced, recorded, kind):
    if kind == "json":
        try:
            return json.loads(produced) == json.loads(recorded)
        except ValueError:
            return False
    return norm_text(produced) == norm_text(recorded)


def run(directory, script, timeout=1800):
    t = time.monotonic()
    p = subprocess.run([sys.executable, "-I", script], cwd=directory,
                       capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, time.monotonic() - t


def replay(root, only=None):
    comp = os.path.join(root, "computations")
    here = os.path.dirname(os.path.abspath(__file__))
    bad = 0
    for d, scripts, ref, kind in MANIFEST:
        if only and d not in only:
            continue
        path = os.path.join(comp, d)
        out, rcs, secs = [], [], 0.0
        for s in scripts:
            rc, so, dt = run(path, s)
            out.append(so); rcs.append(rc); secs += dt
        produced = "\n".join(out)
        if ref is None:
            name = f"{d}_{scripts[0][:-3]}_output.txt"
            with open(os.path.join(here, "outputs", name), "w") as f:
                f.write(produced)
            verdict = f"RECORDED outputs/{name}"
        else:
            with open(os.path.join(path, ref)) as f:
                verdict = "IDENTICAL" if same(produced, f.read(), kind) else "DIFFERS"
        ok = all(r == 0 for r in rcs) and verdict != "DIFFERS"
        bad += not ok
        print(f"{d:8} {'+'.join(scripts):34} rc={','.join(map(str, rcs))} "
              f"{secs:7.1f}s {verdict}", flush=True)
    print("ALL PASS" if bad == 0 else f"{bad} FAILURES")
    return bad


def selftest():
    # The comparison must reject a changed digit, a missing line, a reordered
    # pair of lines and a changed JSON value; it must accept trailing spaces.
    ref = "3 frames, 643 partitions\n15 frames, 732 partitions\n"
    assert same(ref + "  \n", ref, "text")
    assert not same(ref.replace("643", "644"), ref, "text")
    assert not same(ref.splitlines()[0], ref, "text")
    assert not same("\n".join(reversed(ref.splitlines())), ref, "text")
    assert same('{"a": [1, 2]}', '{"a":[1,2]}', "json")
    assert not same('{"a": [1, 3]}', '{"a":[1,2]}', "json")
    assert not same("not json", '{"a":[1,2]}', "json")
    # A failing script must be reported through its return code.
    p = subprocess.run([sys.executable, "-I", "-c", "assert 1 == 2"],
                       capture_output=True)
    assert p.returncode != 0
    print("selftest: 8 negative and positive controls pass")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    else:
        only = None
        if "--only" in sys.argv:
            only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
        sys.exit(1 if replay(sys.argv[1], only) else 0)
