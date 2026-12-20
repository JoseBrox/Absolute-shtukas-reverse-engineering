# Clean-environment replay of the Python checkers in `computations/CP-*`

**Status (vocabulary of [STATUS.md](../../../manuscript/STATUS.md)):** experimental, reproducibility only. No claim of the repository changes status. Independent review: none yet; the replay and this note were produced with AI assistance (one model family) and have not been checked by a second one.

**Scope.** Every Python script under `computations/CP-*` at main [`c580d35`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c580d35861806ca972b2431997368b0521a80e2c), 35 scripts in 34 directories (CP-099 to CP-122, CP-H01, CP-IR77 to CP-IR79, CP-S04, CP-S17, CP-S18), run in a fresh environment and compared with the output recorded next to them.

## Result

| | Scripts | Outcome |
|---|---|---|
| Recorded output present | 31 | all exit 0 and reproduce the recorded output (text identical after trailing whitespace, JSON equal after parsing) |
| No recorded output | 4 (CP-IR77, CP-IR78, CP-IR79, CP-S17) | all exit 0; their output is now recorded in [`outputs/`](outputs) |
| Total | 35 | 35 pass, 0 differ, 0 fail |

Full per-script log with timings: [`results.txt`](results.txt).

Two layout facts that a naive replay gets wrong, recorded in the manifest of `replay.py`:
- `CP-113/output.txt` is the output of `chart.py` followed by `indices.py`, and `CP-115/output.txt` is `check.py` followed by `finite.py`.
- `CP-119/output.txt` belongs to `check.py` only; `harmonic.py` and `replay.py` have their own `harmonic.txt` and `replay.txt`.

## Environment and command

Linux x86_64, Python 3.12.13, SymPy 1.14.0 (the versions named in the scripts' headers), in a new virtual environment with nothing else installed; source extracted with `git archive c580d35 computations` so no earlier run could leave files behind.

    python3.12 -m venv v && v/bin/pip install sympy==1.14.0
    v/bin/python -I replay.py --selftest
    v/bin/python -I replay.py /path/to/checkout          # about 15 min on 2 cores

`replay.py` uses the standard library only. `--selftest` checks the comparison itself: it must accept trailing spaces and reject a changed digit, a missing line, two swapped lines, a changed JSON value, non-JSON output, and a script that fails an assertion (8 controls).

## What this does not show

- It re-executes the repository's own code. It is **not** a second implementation: a mistake shared by a checker and the claim it supports would reproduce just as well. It shows that the recorded outputs are what these scripts print today, with pinned versions.
- Not run: the JavaScript and C++ files (`CP-S04/check_transport_refinement.js`, `CP-106/cycle.cpp`) and the many top-level `computations/*.py` and `*.js` checkers outside the `CP-*` directories.
- No statement of the manuscript is checked here beyond what each script itself asserts.

A natural next step, if useful, is a genuinely independent re-implementation (exact rationals, written separately, with tests that must fail when a hypothesis is removed) of one checker that the maintainer considers load-bearing.

Licence: CC BY 4.0, as the repository.
