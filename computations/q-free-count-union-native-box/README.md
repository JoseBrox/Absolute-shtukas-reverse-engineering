# Exact replay: the q-free count union on the native box

This accompanies the [native-box count-row article](../../research/foundations-rebuild/q-free-count-union-on-the-native-four-parameter-box.md). Run from the repository root with Python 3 (standard library only):

```sh
python3 computations/q-free-count-union-native-box/verify.py | diff -u computations/q-free-count-union-native-box/output.txt -
```

The rational calculation checks the conservative uniform left surplus and the \(50\sigma\) tightening bound for representative cells. A separate exact coordinate check gives the two original right lattices on the swept band in the common integral basis. It checks divisibility and a unimodular determinant after the indicated row factors are removed, rather than inverting a nonunit right block at \(3\).

This replay does not simulate Gaussian admission or the physical target graphs. The actual score-only intersection and the right-only depth lower bound are proved in the article.
