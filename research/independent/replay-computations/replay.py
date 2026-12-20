"""Read-only replay of the checkers pinned in PR #61 (standard library only)."""

# Original replay by Xavier Callens (@xaviercallens), PR #61, CC BY 4.0.
# Adaptation: explicit counts and selection validation, read-only capture checks,
# and strict, documented output comparisons.
import argparse
from decimal import Decimal
import json
from pathlib import Path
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

def text_lines(value):
    """Keep interior blank lines; ignore trailing spaces/tabs and final blanks."""
    lines = [s.rstrip(" \t") for s in value.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def nonstandard_number(value):
    raise ValueError(f"invalid JSON number {value}")


def parse_json(value):
    return json.loads(value, object_pairs_hook=unique_object, parse_int=Decimal,
                      parse_float=Decimal, parse_constant=nonstandard_number)


def same_json(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same_json(v, b[k]) for k, v in a.items())
    if isinstance(a, list):
        return len(a) == len(b) and all(same_json(x, y) for x, y in zip(a, b))
    return a == b


def same(produced, recorded, kind):
    if kind == "text":
        return text_lines(produced) == text_lines(recorded)
    try:
        return same_json(parse_json(produced), parse_json(recorded))
    except (ValueError, ArithmeticError, RecursionError):
        return False


def counts(groups):
    return len({d for d, *_ in groups}), len(groups), sum(len(s) for _, s, *_ in groups)


def select(value):
    if value is None:
        return MANIFEST
    names = {name.strip() for name in value.split(",")}
    if "" in names:
        raise ValueError("--only requires nonempty, comma-separated CP directories")
    unknown = names - {d for d, *_ in MANIFEST}
    if unknown:
        raise ValueError(f"--only contains unknown CP directories: {', '.join(sorted(unknown))}")
    return [group for group in MANIFEST if group[0] in names]


def run(directory, script):
    return subprocess.run([sys.executable, "-I", script], cwd=directory,
                          capture_output=True, encoding="utf-8", timeout=1800)


def verify(group, computations, captures):
    d, scripts, ref, kind = group
    path = computations / d
    if ref is None:
        expected = captures / f"{d}_{Path(scripts[0]).stem}_output.txt"
        baseline = f"capture {expected.name}"
    else:
        expected = path / ref
        baseline = f"{d}/{ref}"
    start = time.monotonic()
    try:
        jobs = [run(path, script) for script in scripts]
        for script, job in zip(scripts, jobs):
            if job.returncode:
                error = job.stderr.strip() or "no stderr"
                return False, f"{script} exited {job.returncode}: {error}"
        produced = "".join(job.stdout for job in jobs)
        match = same(produced, expected.read_text(encoding="utf-8"), kind)
    except (OSError, UnicodeError, subprocess.TimeoutExpired) as error:
        return False, str(error)
    elapsed = time.monotonic() - start
    return match, f"{'MATCH' if match else 'DIFFERS'} {baseline} ({elapsed:.1f}s)"


def replay(root, groups):
    computations = root / "computations"
    captures = Path(__file__).resolve().with_name("outputs")
    failed = 0
    for group in groups:
        d, scripts, _, _ = group
        ok, message = verify(group, computations, captures)
        failed += not ok
        print(f"{d:8} {'+'.join(scripts):28} {message}", flush=True)
    directories, groups_run, scripts = counts(groups)
    print(f"Selected {directories} directories, {groups_run} groups, "
          f"{scripts} scripts in the selection: {groups_run - failed} groups passed, "
          f"{failed} failed.")
    return int(bool(failed))


def selftest():
    from unittest.mock import patch

    reference = "3 frames, 643 partitions\n\n15 frames, 732 partitions\n"
    assert same(reference.replace("\n", " \t\r\n") + "\n", reference, "text")
    assert not same(reference.replace("\n\n", "\n"), reference, "text")
    assert not same(reference.replace("643", "644"), reference, "text")
    assert not same(reference.splitlines()[0], reference, "text")
    assert not same("\n".join(reversed(reference.splitlines())), reference, "text")
    assert same('{"a":[true,1.00],"b":null}', '{"b":null,"a":[true,1]}', "json")
    assert not same('{"a":[true]}', '{"a":[1]}', "json")
    assert not same('{"a":[1,2]}', '{"a":[2,1]}', "json")
    assert not same('{"a":1.000000000000000001}', '{"a":1}', "json")
    assert not same('{"a":0,"a":1}', '{"a":1}', "json")
    assert not same('{"a":NaN}', '{"a":NaN}', "json")
    assert not same("not JSON", '{"a":1}', "json")
    assert counts(select(None)) == (31, 33, 35)
    assert counts(select("CP-113,CP-115")) == (2, 2, 4)
    for invalid in ("", " , ", "CP-typo", "CP-113,CP-typo", "CP-113,"):
        try:
            select(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted empty or unknown selection {invalid!r}")

    capture = select("CP-IR77")[0]
    shared = select("CP-113")[0]
    comp, captures = Path("computations"), Path("outputs")
    success = subprocess.CompletedProcess([], 0, "observed\n", "")
    failure = subprocess.CompletedProcess([], 1, "observed\n", "assertion failed")
    with patch(__name__ + ".run", return_value=success), \
         patch.object(Path, "write_text", side_effect=AssertionError("unexpected write")), \
         patch.object(Path, "read_text", autospec=True, return_value="observed\n") as read:
        assert verify(capture, comp, captures)[0]
        read.assert_called_once_with(captures / "CP-IR77_check_profiles_output.txt", encoding="utf-8")
        assert verify(capture, comp, captures)[1].startswith("MATCH capture CP-IR77_")
        read.return_value = "tampered\n"
        assert not verify(capture, comp, captures)[0]
        read.side_effect = FileNotFoundError("missing capture")
        assert not verify(capture, comp, captures)[0]
    with patch(__name__ + ".run", return_value=failure), \
         patch.object(Path, "read_text", return_value="observed\n"):
        assert not verify(capture, comp, captures)[0]
    with patch(__name__ + ".run", side_effect=[
            subprocess.CompletedProcess([], 0, "first\n", ""),
            subprocess.CompletedProcess([], 0, "second\n", ""),
         ]), patch.object(Path, "read_text", return_value="first\nsecond\n"):
        assert verify(shared, comp, captures)[0]
    print("Self-tests passed: selection, text, strict JSON, concatenation, "
          "capture, and failing-script controls.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, help="pinned extracted checkout")
    parser.add_argument("--only", metavar="CP-1,CP-2", help="restrict to named CP directories")
    parser.add_argument("--selftest", action="store_true", help="run comparison controls only")
    args = parser.parse_args(argv)
    if args.selftest:
        if args.root is not None or args.only is not None:
            parser.error("--selftest cannot be combined with a checkout or --only")
        selftest()
        return 0
    if args.root is None:
        parser.error("a checkout path is required unless using --selftest")
    try:
        groups = select(args.only)
    except ValueError as error:
        parser.error(str(error))
    return replay(args.root, groups)


if __name__ == "__main__":
    sys.exit(main())
