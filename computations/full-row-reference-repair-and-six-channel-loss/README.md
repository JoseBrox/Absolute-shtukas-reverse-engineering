# Exact replay: the full-row reference repair and six-channel loss

This same-landing bundle accompanies **A fixed reference and six native loss channels on the full W three-row target** and **A full-row reference star and the failure of uncorrected inverse reduction**. Run in Bash from this directory with Python 3 (standard library only):

```bash
set -o pipefail
python3 verify.py | diff -u output.txt -
python3 verify-reference-star.py | diff -u output-reference-star.txt -
```

The two outputs match their accepted transcripts byte for byte. The primary checks 13,747 anchored three-row raw cases, including 360 nonzero paid-slot repairs, and 81 actual BN coefficient-tuple controls. The companion checks 1,008 anchored repairs and 1,445 old-reference and triangular-response controls. These exact finite algebra tests do not construct the native score table, generate actual W admissions, or equip its ordinary sources with a real metric.
