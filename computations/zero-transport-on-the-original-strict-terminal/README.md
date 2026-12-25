# Original strict terminal target: exact finite replay

This bundle accompanies [AP27CI](../../research/foundations-rebuild/zero-transport-on-the-original-strict-terminal.md).

Run the exact verifier from this directory (Python 3 with SymPy; tested with SymPy 1.14.0):

```bash
set -o pipefail
python3 -B verify.py | diff -u output.txt -
```

The checker keeps the six W right coefficient columns unchanged. Split integral fixtures vary the terminal shear. Actual finite column images are computed as preimage lattices in Hermite normal form; purity is **not** imposed on an image. The third-coordinate gate is recovered independently from rational equations in the dual lattice. The script also checks the rank of the real Gram change and the product-form radial block identity using exact rational arithmetic. It uses no random data and no project imports.

[`output.txt`](output.txt) is the verbatim stdout, including its final newline. The finite controls certify coefficient identities, not the original continuous rank table. For the actual positive band projection, see AP27AV in the article. The result is only about strict sources; it asserts nothing about summed supporting windows or their word powers.
