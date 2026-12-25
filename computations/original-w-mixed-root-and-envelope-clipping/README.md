# Exact controls for the mixed-root credit and wide-envelope clipping

Use Python 3 and SymPy 1.14.0 for the exact integer controls. From the repository root:

```sh
python3 -I -B computations/original-w-mixed-root-and-envelope-clipping/verify.py | diff -u computations/original-w-mixed-root-and-envelope-clipping/expected-output.txt -
python3 -I -B computations/original-w-mixed-root-and-envelope-clipping/verify-envelope.py | diff -u computations/original-w-mixed-root-and-envelope-clipping/expected-output-envelope.txt -
```

The main replay checks exact two-window mixed/intersection quotients and three-window prefix factors on synthetic nested interval data. The companion checks the protected torsion subgroup, true clipping carry and exterior quotient on finite integer coefficients. Neither replay evaluates native W weighted loss or gives a native root-purity test result.

- [Main article: confinement to the actual later strip](../../research/foundations-rebuild/exact-mixed-root-credit-for-two-actual-successor-roofs.md#3-confinement-to-the-single-later-marked-strip-with-the-original-nuisance)
- [Companion: protected later roots and the actual wide envelope](../../research/foundations-rebuild/protected-later-roots-and-the-wide-envelope-clipping-carry.md#2-a-protected-capped-later-root-in-the-actual-fy-residue)
