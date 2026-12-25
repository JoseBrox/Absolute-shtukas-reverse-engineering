# Original W: three signed readouts on the same two-horn receiver

The [article](../../research/foundations-rebuild/three-signed-readouts-on-the-original-two-horn-receiver.md) gives three signed queries on one actual marked grade and a shared last-dilation error enclosure. The exact finite checker tests original affine name signs, own-frame soft clipping, the augmented graph-query identity and the one-denominator length error. It does not evaluate the upstream signed values, compute native common-image length, or decide splitting.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
```

The checker and expected stdout are byte-identical to the accepted originals. No external files or third-party packages are needed.
