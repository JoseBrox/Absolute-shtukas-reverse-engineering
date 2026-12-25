# Exact replay: sharp integral rounding of original sections

Accompanies [Sharp integral rounding of the canonical quotient on original cuts](../../research/foundations-rebuild/sharp-integral-rounding-on-original-cuts.md). From this directory use Python 3 (standard library only), with Bash for the exact transcript comparison:

```bash
set -o pipefail
python3 verify.py | diff -u output.txt -
```

[Expected stdout](output.txt) is the accepted checker transcript, with no added command lines. The checker uses only integers and rational numbers. It checks literal marker synthesis, reconstructs the CE forests and unused suffix blocks for \(k=3,\ldots,7\), certifies the exact Gram and attaining witnesses in full \(k=3\) examples with one and two physical axes, and tests 729 own-triple coefficient choices and 300 rows of mixed full-matrix competitors. A separate unit-entry control checks why the uniqueness argument needs the actual coefficient vector. The proof, not sampling, gives the bounds for arbitrary competitors and arities; admission comes from the original CD score windows and CH's selected operator.
