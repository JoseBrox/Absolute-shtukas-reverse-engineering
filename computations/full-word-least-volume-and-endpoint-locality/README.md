# Full original W word lift cost and endpoint locality

These two Python 3 standard-library checkers accompany *Least full-word lift cost and endpoint locality on three original W rows* and *Rank-sensitive least volumes on the full original W anchor*. Run both from this directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-rank-sensitive.py | diff -u expected-output-rank-sensitive.txt -
```

The first checks exact rational support margins, weighted nuisance-word counting and determinant rank-locality controls. The second checks the exact finite kernel-projection identity, affected-rank bound and original coefficient readout counts. These controls do not build the native W realization, infer numerical real costs from native scalar ranks, or compute a least optimiser on that geometry. The real estimates in both notes require one faithful common finite ordinary/real realization with the same supplied complete-word form used throughout. The original source-strip formula is a separate native rank statement. The same-model detector deduction uses generic marked rank, not ordinary prime-depth length.
