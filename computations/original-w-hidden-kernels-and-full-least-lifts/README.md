# Original W hidden kernels and full least lifts

These Python 3 standard-library checkers accompany *Hidden original-word kernels and the full least-lift gap* and *The hidden interface in the original W least-lift problem*. Run both from this directory:

```bash
set -eo pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-hidden-interface.py | diff -u expected-output-hidden-interface.txt -
```

The first checks exact coefficient relations, rational score margins, Hilbert gap algebra and distinct hidden word indices. The second checks the literal coefficients, numerical gaps and abstract Schur and adjoint identities. Neither simulates native W geometry or constructs a faithful common physical realization. The verified positive least-norm change is for a substantial summed margin on the fixed earlier CM target under the stated supplied form and additional literal patch split. A lost small-margin kernel class alone does not imply a least-norm change on a late target or a fine mesh.
