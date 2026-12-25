# Exact replay: original W pair and joint gates at negative residual

These checkers accompany both AP27DL articles. Use Bash and Python 3 (standard library only). From this directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-empty-joint-overlap.py | diff -u expected-output-empty-joint-overlap.txt -
```

The first script tests original full-row gates, all-pair versus joint receiver quotients, interval splicing and the paid terminal-shift control. The second tests distinct actual-column pair witnesses in a finite split-frame control and the empty joint overlap obstruction, plus the endpoint inequalities. The accepted transcripts are literal. The controls do not establish native AV positivity, construct a physical W realization, or calibrate a real metric.

- [All three native pairs pass, but the original common output need not glue](../../research/foundations-rebuild/all-original-pairs-pass-locally-but-the-full-source-does-not-glue.md)
- [Three genuine negative-residual readings defeat all pair tests on one full W output](../../research/foundations-rebuild/all-three-original-pairs-pass-but-the-joint-source-fails.md)
