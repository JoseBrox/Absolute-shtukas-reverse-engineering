# Exact controls for the native continuous magnitude core

These scripts accompany [Native continuous magnitude core and actual score obstruction](../../research/foundations-rebuild/native-continuous-magnitude-core-and-actual-score-obstruction.md). They use exact integer and rational arithmetic. The finite controls do not realize W’s full Gaussian diagram.

Requires Python 3 and SymPy. From this directory run:

```sh
printf '%s\n' '$ python verify.py'
python verify.py
printf '%s\n' '$ python verify-opposite.py'
python verify-opposite.py
```

Compare with [output.txt](output.txt).

- `verify.py` checks the inner unimodular bases, 216 typed grid and band identities, 47,508 finite rational quantile rank instances of the sharp lower construction, and the cone and middle-threshold Gaussian certificates.
- `verify-opposite.py` checks four exact Gaussian quantile brackets uniformly on the W parameter cube, the certificate for the actual residual right cutoff, and a finite reflected stochastic-order control.

The rank examples show what the opposite-pair data alone permit. They do not determine the rank of the actual W core. The W residual cutoff and stochastic estimates concern one literal named word’s generic source admission, not a sum of raw images.
