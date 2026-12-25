# Exact replay: variable middle corridors and detector capacity

This same-landing bundle accompanies **Variable middle corridors on original active-total grades** and **Middle-detector capacity on actual graded W words**. Run in Bash from this directory with Python 3 (standard library only):

```bash
set -o pipefail
python3 verify.py | diff -u output.txt -
python3 verify-detector-capacity.py | diff -u output-detector-capacity.txt -
```

The two outputs match their accepted transcripts byte for byte. The primary checks 4,750 anchored coefficient corrections, 300 prior-kernel and effective-clock cases and 1,820 gap widths. The companion runs 3,072 component-gap and 1,536 kernel-capacity checks, including 30 strict cases. They check exact algebra, not the actual score support, native Gaussian table, or existence of a fixed real physical model.
