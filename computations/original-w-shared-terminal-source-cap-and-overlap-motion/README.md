# Original W: shared terminal source cap and overlap motion

The [primary study](../../research/foundations-rebuild/a-joint-source-cap-with-the-same-four-original-selectors.md) keeps the four compensated selectors and changes only the held second-slot contrast band. The [companion](../../research/foundations-rebuild/physical-overlap-credit-and-the-moving-same-terminal-obstruction.md) keeps the original second-slot band and varies the earlier levels; it also gives the exact swept-strip charge modulo actual neutral corrections. Both strictly improve the endpoint bounds on their own genuine grades. Neither computes the sign of the kernel-sum obstruction or supplies a real form.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-overlap-motion.py | diff -u expected-output-overlap-motion.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. The finite controls check exact guard and paid quotient arithmetic; they do not supply a starting W projection table or decide the native kernel sum.
