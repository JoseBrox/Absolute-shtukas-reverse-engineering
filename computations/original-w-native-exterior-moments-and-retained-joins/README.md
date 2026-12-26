# Exact replay: the native exterior moments and retained diagonal joins

[The fixed-cap all-prime moment proof](../../research/foundations-rebuild/all-prime-moments-for-the-actual-primitive-hull-exterior.md) and [the vanishing fixed retained node proof](../../research/foundations-rebuild/native-diagonal-join-primes-and-disappearing-retained-node.md) form one AP28AB family. Both checkers are standalone and need neither stdin nor earlier paper bytes. The Gram/moment checker uses the Python standard library. The separate retained-node checker uses exact SymPy integer normal forms (tested on CPython 3.12.16 and SymPy 1.14.0).

```sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B verify.py >"$tmp/main"
cmp "$tmp/main" expected-output.txt
python3 -B verify-retained-node.py >"$tmp/node"
cmp "$tmp/node" expected-output-retained-node.txt
```

- [Gram/moment verifier](verify.py), [188-byte expected stdout](expected-output.txt): exact **regularized** signed Gram determinants and cofinal threshold arithmetic.
- [Retained-node verifier](verify-retained-node.py), [225-byte expected stdout](expected-output-retained-node.txt): finite filtered quotient algebra and fixed-address domination arithmetic.
- Mathematical scope uses [the immutable ordinary measured prime-power reconstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/geometry-from-prime-power-tests.md), not an extra runtime input.

The checker fixtures do not evaluate native local deficits or prove that prime/support weight escapes along the moving nodes. Fixed-cap moments do not control the full weighted first moment. Uncapped all-prime convergence for any fixed retained node does not imply a bound on the sum over all moving nodes.
