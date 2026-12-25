# Exact controls for the moving bulk boundary and shared compiler

Use Python 3 and SymPy 1.14.0 for the exact integer controls. From the repository root:

```sh
python3 -I -B computations/original-w-bulk-boundary-and-shared-compiler/verify.py | diff -u computations/original-w-bulk-boundary-and-shared-compiler/expected-output.txt -
python3 -I -B computations/original-w-bulk-boundary-and-shared-compiler/verify-compiler.py | diff -u computations/original-w-bulk-boundary-and-shared-compiler/expected-output-compiler.txt -
```

The main replay checks genuine algebraic preimages of synthetic source-specific masks, the bulk and boundary capped quotient, and the whole-nuisance credit. The companion checks the exact coefficient determinant and ordinary guard projection against finite integer profiles. Neither replay evaluates native W weighted loss or resolves the moving all-prime sum.

- [Main article: actual bulk and boundary arithmetic](../../research/foundations-rebuild/fixed-bulk-certificate-and-thin-boundary-residue.md#3-exact-bulk-credit-and-the-nuisance-credited-boundary-residue)
- [Companion: the shared observer and guard compiler](../../research/foundations-rebuild/one-shared-output-complement-for-the-moving-carried-roof.md#2-a-single-shared-output-complement-and-a-single-set-of-guard-copies)
