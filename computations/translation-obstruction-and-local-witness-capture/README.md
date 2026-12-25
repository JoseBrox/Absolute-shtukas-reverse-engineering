# Exact replay: translation obstruction and local witness capture

This same-landing bundle accompanies **Translation obstruction on a single original word row** and **Capturing a native rank-two witness at 3**. Run in this directory with Python 3.10 or later (standard library only), using Bash for exact transcript comparisons:

```bash
set -o pipefail
python3 verify.py | diff -u output.txt -
python3 verify-local-witness.py | diff -u output-local-witness.txt -
```

The transcripts are byte-identical to their accepted outputs. The first checker runs 8,208 original tap translations and 84 integral Walsh rows modulo 3, and tests the zero-chart obstruction and repeated-character sharpness. The second runs 80 finite rank-two controls and 1,600 alternating-projection filtration controls. The latter are algebraic fixtures: the companion proof lifts a selected native witness in its actual 3-local representation. Neither checker constructs a full physical finite model or supplies an inherited real norm.
