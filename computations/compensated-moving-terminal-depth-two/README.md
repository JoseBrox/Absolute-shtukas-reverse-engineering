# Exact replay: compensated moving-terminal windows at depth two

This accompanies the [two-score moving-terminal article](../../research/foundations-rebuild/compensated-moving-terminal-windows-at-depth-two.md). Run from the repository root with Bash and Python 3 (standard library only):

```sh
set -o pipefail
(
  python3 computations/compensated-moving-terminal-depth-two/verify.py &&
  python3 computations/compensated-moving-terminal-depth-two/verify-native-terminal.py
) | diff -u computations/compensated-moving-terminal-depth-two/output.txt -
```

- `verify.py` checks the two independent rational strict clocks, the strict clipped-cap derivative and its sign at interior depths, the ordinary colon shift, and the mesh and capacity constants. The Gaussian regularity and score-tail estimates in the article are analytical.
- `verify-native-terminal.py` checks the primitive finite graph model at the exact compensated masses for \(s=0,b\). Each separate right and left detector vanishes on the corresponding full original signed source modulo \(3\). Their product detects the incorrectly substituted graph lift modulo \(9\), and also detects that the literal low output is not in the higher-terminal strict image modulo \(9\). The check factors over the two source lists, rather than enumerating all their products.

The [native signed-block replay](../primitive-tubes-and-ordinary-meets/verify-native-depth-two.py) checks the literal \((1,1,3,3,3,9)\) Smith factors; the [earlier terminal replay](../moving-terminal-source-envelopes/README.md) checks the one-factor graph spill and original source envelopes. The finite controls do not simulate score admission, compute the actual intersection, or establish a physical lift norm.
