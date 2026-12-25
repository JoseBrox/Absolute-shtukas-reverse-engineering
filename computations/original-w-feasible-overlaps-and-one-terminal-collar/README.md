# Original W: feasible overlaps and one terminal collar

The [primary study](../../research/foundations-rebuild/actual-feasible-overlaps-and-one-original-terminal-collar.md) gives exact ordered loss and a one-terminal-envelope comparison on original full outputs with genuinely different local source bands. The [companion](../../research/foundations-rebuild/strict-native-insertion-with-arbitrarily-many-moving-terminal-bands.md) gives a strict insertion and its exact debit on a flat subgroup carried by one old common source. They do not determine the sign of the final native kernel-sum obstruction or produce a real form.

Run with Python 3 and its standard library in this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-moving-terminal-insertion.py | diff -u expected-output-moving-terminal-insertion.txt -
```

All four replay files are byte-identical to the accepted originals. The finite controls check guards, paid identities and exact bookkeeping; they do not supply a finite physical realization of W.
