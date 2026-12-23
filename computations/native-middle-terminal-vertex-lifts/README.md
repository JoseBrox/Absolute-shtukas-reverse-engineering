# Exact replays: one-vertex lifts on the original middle-terminal rectangle

This accompanies the [article](../../research/foundations-rebuild/one-vertex-lifts-on-the-original-middle-terminal-rectangle.md). Run from the repository root with Bash, Python 3 and SymPy:

```sh
set -o pipefail
(
  python3 computations/native-middle-terminal-vertex-lifts/verify.py &&
  python3 computations/native-middle-terminal-vertex-lifts/verify-opposite.py
) | diff -u computations/native-middle-terminal-vertex-lifts/output.txt -
```

- `verify.py` uses an 18-coordinate primitive opposite-frame model. It checks integral \(3\)-basis lifts and the literal upper-vertex splice, mixed differences in common tags, a wrong-frame \(3-\) suffix, and splitting-volume monotonicity.
- `verify-opposite.py` independently constructs nine right maps in a different 14-coordinate model. It checks the full same-basis squared-volume identity, lower-endpoint angle control and the orthogonal-tail tradeoff in that finite model. A separate sparse test at the article's finite aperture indices detects an inadmissible \(2-\) constituent and checks its cancellation in the summed lift.

These are finite exact controls. Neither supplies a Gaussian metric or spill coefficient, tests actual summed-score admission, or computes a least-real physical lift.
