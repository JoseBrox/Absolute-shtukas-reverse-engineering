# Original W many-head ordinary recovery and the actual anchor floor

The primary checker verifies the exact EM interval and successor-cell guards, then checks the floor and reference comparisons on separate finite integral-module fixtures. The companion checker verifies exact endpoint quotient, ordinary anchor floor and contained-bridge identities on separate small finite fixtures. Those fixtures test the algebra, not the existence of a finite W model or the value of the unknown reference residual in the actual W table.

From this directory, in Bash:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-anchor-floor.py | diff -u expected-output-anchor-floor.txt -
```

Both scripts use only Python's standard library.

- [Uniform recovery proof](../../research/foundations-rebuild/cut-count-independent-ordinary-recovery-on-the-original-em-path.md)
- [Exact endpoint carry and anchor floor](../../research/foundations-rebuild/relative-torsion-and-actual-anchor-floor-on-the-original-em-endpoint.md)
