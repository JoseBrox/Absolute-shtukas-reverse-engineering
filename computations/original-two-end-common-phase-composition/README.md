# Original two-end common-phase composition

Run both exact controls in this directory:

~~~sh
python3 verify.py
python3 verify-right.py
~~~

Python 3.8+ suffices. The primary composition verifier requires SymPy (verified with 1.14.0); the separately written right-only verifier uses the standard library. No network or data files are needed.

See [the proof](../../research/foundations-rebuild/first-order-two-end-composition-in-the-original-common-phase.md) and [the expected combined output](output.txt). The primary verifier tests the literal positive tag-4 support after the old strict inverse, weighted ordinary overlap, and a disjoint-source control whose projector does not preserve the old lattice. The right-only verifier checks 432 original terminal phases with earlier spill in both directions, including the common label-2 and paid two-pivot controls. Another 372 finite phases also include both original middle collars. Their ratio-3 cases are controls only, not an extension of the stated ratio range.

Both are checks on finite integral diagrams. Neither evaluates the original Gaussian left projection, identifies the common-phase interpolation with AP24b's real-depth model, establishes a physical lift norm, or tests an actual fixed-separated anchor.
