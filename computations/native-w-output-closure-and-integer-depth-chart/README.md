# Native W output closure and its integer depth chart

These exact controls accompany [the primary DB proof](../../research/foundations-rebuild/source-first-integral-lift-of-a-native-w-depth-chart.md) and [its companion](../../research/foundations-rebuild/finite-native-closure-of-the-full-w-output-test.md). Run with Python 3 and SymPy (the native-closure checker uses only the standard library):

```bash
set -o pipefail
python3 -B verify.py | diff -u output.txt -
python3 -B verify-native-closure.py | diff -u output-native-closure.txt -
```

The first checker tests the two-block lift, ordinary kernel versus fresh controls and the separate-slot boundary calculation. The second tests a finite split orbit, forced rows, paid membership and receiver-grade counting. The transcripts are verbatim stdout, including their final line feeds. These controls do not simulate the original W score law, construct a faithful physical word model, or supply an inherited physical norm.
