# Exact controls for the same-terminal score mask and overlap carry

The paired AP27EQ proofs are [the terminal-score-only mask obstruction](../../research/foundations-rebuild/no-terminal-score-mask-splits-the-original-same-source-kernel.md) and [the exact overlap carry](../../research/foundations-rebuild/exact-overlap-carry-for-the-original-same-terminal-quotient.md). These files are exact, separate replays of the two frozen checks.

Run from this directory:

```sh
python3 verify.py | diff -u expected-output.txt -
python3 verify-overlap-carry.py | diff -u expected-output-overlap-carry.txt -
```

The first checker tests prefix-increment domination on finite module images, exact rank-capacity and paid arithmetic, and the rational interval geometry. The second tests determinant constants of the signed presentation and ordinary, directly fresh, and higher-to-lower finite subgroup comparisons. These controls neither estimate native W transition entries nor supply a uniform conductor. The proofs do not evaluate the unrestricted proper/proper kernel sum.
