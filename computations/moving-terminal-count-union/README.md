# Exact replay: moving-terminal count union

This accompanies the [moving-terminal count-union article](../../research/foundations-rebuild/original-count-union-with-a-moving-terminal-aperture.md). Run from the repository root with Python 3 (standard library only):

```sh
python3 computations/moving-terminal-count-union/verify.py | diff -u computations/moving-terminal-count-union/output.txt -
```

This compact replay certifies the uniform left-score reserve at first-row fraction \(9/10\), the native-box endpoint and slope bounds, the \(80\sigma\) tightening constant, and the unchanged right marginal and capacity constants. The [q-free predecessor replay](../q-free-count-union-native-box/README.md) and the [moving-terminal source-envelope replay](../moving-terminal-source-envelopes/README.md) carry the existing signed arithmetic controls. In particular the latter checks earlier spill from the original terminal graph, which is why the envelope pays the entire bad right output.

The replay does not restore original label counts, simulate Gaussian admission, compute the actual family intersection, or construct a physical lift norm.
