# Replaying the Python checkers in CP directories

**Experimental support only.** This replay checks reproducibility, not the mathematical claims. It reruns the repository's existing code; it is not an independent implementation. It does not change any manuscript claim or status.

Original replay, report and captured outputs by [Xavier Callens (@xaviercallens)](https://github.com/xaviercallens) in [PR #61](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/61), with AI assistance disclosed there. The read-only comparison and input validation in this version are adaptations. Licence: CC BY 4.0.

## Scope

The manifest covers **35 Python scripts, in 33 comparison groups across 31 directories**, from the pinned [c580d35 snapshot](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c580d35861806ca972b2431997368b0521a80e2c): CP-099 through CP-122, CP-H01, CP-IR77–79, CP-S04, CP-S17 and CP-S18. This is not a scan of later checkers, top-level files in computations, or the JavaScript and C++ checkers.

- **31 scripts** have existing repository baselines, in 29 comparison groups. CP-113 concatenates chart.py then indices.py; CP-115 concatenates check.py then finite.py. Each of the three CP-119 scripts has its own output file.
- **Four scripts** had no baseline in that snapshot: CP-IR77, CP-IR78, CP-IR79 and CP-S17. The contents of [outputs/](outputs/) are the contributor's captures. The runner compares them read-only as it does the repository baselines; it never creates or refreshes an output file.

[results.txt](results.txt) is the original PR run log (Linux x86_64, Python 3.12.13, SymPy 1.14.0). Its four “RECORDED” entries describe capture in that run, not the comparison now performed by the runner.

## Reproduce

Use the exact source snapshot, an isolated Python 3.12 environment, and SymPy 1.14.0. The optional selector validates directory names and refuses an empty selection. A selected group fails if a subprocess fails, a baseline is missing, or its output differs.

    git archive c580d35861806ca972b2431997368b0521a80e2c computations | tar -x -C /path/to/empty-directory
    python3.12 -m venv v
    v/bin/pip install sympy==1.14.0
    v/bin/python -I replay.py --selftest
    v/bin/python -I replay.py /path/to/empty-directory
    v/bin/python -I replay.py /path/to/empty-directory --only CP-113,CP-115

Text comparison normalizes line endings, strips trailing spaces and tabs on each line, and ignores terminal blank lines. It preserves interior blank lines and line order. Multiple scripts sharing a baseline are concatenated in the listed order before normalization. JSON comparison ignores formatting and object member order, compares numbers exactly, and preserves value types and array order; for example, true is not the number 1. Duplicate keys and nonstandard numbers such as NaN are rejected.
