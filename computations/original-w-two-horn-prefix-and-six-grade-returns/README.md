# Original W: two-horn prefix and six-grade return tests

The [primary study](../../research/foundations-rebuild/the-native-head-return-and-two-routes-to-a-common-class.md) identifies the old-prefix return and the two routes to a common class. The [companion](../../research/foundations-rebuild/the-exact-six-grade-return-on-the-two-original-horns.md) gives the exact six-grade primitive block test and the diagnostic gap-error bound on the same original two horns. These exact programs check identities, rational endpoint guards and finite controls for the algebra and the paid sorts. They do not measure an original W joint-image rank or supply a native common vector.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-six-grade-return.py | diff -u expected-output-six-grade-return.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. No external files or third-party packages are needed.
