# Exact replay: the original \(q=3\) two-clock rectangle

This accompanies the [actual depth-two score-window comparison](../../research/foundations-rebuild/actual-depth-two-score-windows-on-the-original-cyclic-rectangle.md). From the repository root, run with Python 3 (standard library only):

```sh
python3 computations/actual-depth-two-q3-rectangle/verify.py | diff -u computations/actual-depth-two-q3-rectangle/output.txt -
```

The replay checks the separate right and left rational binomial clocks, their exact clipped sums, and exponent shifts in the ordinary conductor-nine colon. It also checks the mesh, signed-capacity, and jump-mass constants. The [native signed-matrix replay](../primitive-tubes-and-ordinary-meets/verify-native-depth-two.py) is a separate SymPy check of the actual strict right-times-top block, including its factor \(9\).

Neither replay simulates Gaussian admission. The true two-score bounds and the primitive ordinary meet construction are proved in the article. The fixture has fixed \(q=3\) on every original name in every reading.
