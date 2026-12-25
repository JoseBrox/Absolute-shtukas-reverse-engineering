# Original W: coupled sparse paid survivor filtration

The [primary study](../../research/foundations-rebuild/the-coupled-paid-survivor-filtration-on-the-original-head.md) keeps the three paid coordinates on one genuine sparse survivor graph and tests the coupled corrected head. The [companion](../../research/foundations-rebuild/three-paid-defects-on-one-original-full-output.md) realizes all three unadjusted failures together on one genuine nine-reading full output. The checkers verify exact physical endpoint margins, literal row identities and finite paid controls. They do not measure unrestricted native mixed ranks or construct a real metric.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-three-defects.py | diff -u expected-output-three-defects.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. No external files or third-party packages are needed.
