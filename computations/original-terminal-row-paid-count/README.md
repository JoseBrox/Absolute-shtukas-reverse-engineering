# Original terminal-row paid count

These standard-library exact replays accompany [AP27AY](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/research/foundations-rebuild/paid-counts-and-ordinary-depth-on-the-original-terminal-row.md). Run from this directory with Python 3.10 or later:

```sh
python3 verify.py
python3 verify-corner.py
```

Compare the concatenated standard output to `output.txt`. Neither script needs an input table or a third-party package.

- `verify.py` uses exact integer scores on 40 fixed synthetic fibers. It enumerates the original six right and four left coefficient names, applies both thresholds to each surviving literal word, and computes the resulting scalar gcd. It checks the general two-score subset formula, the simpler right-only count, successive ordinary layers at 2, 3, 5 and 7, and the coordinatewise maximum for separately projected meets. The second test is genuinely active in 828 cases.
- `verify-corner.py` uses exact rational alternating-integral bounds for the normal quantile brackets and rational inequalities for the ordinary count and corner derivative margins. Separately it enumerates all tested right words and checks the greedy coupon count, ordinary caps and a saturated original-word selection.

These are finite algebra and rational-margin controls, not numerical evaluations of the original Gaussian rank table. The exact primitive ordinary cutoff model, the use of the unchanged left test, the critical limit and the common original-word lift are proved in the article. The package concerns one prescribed projected scalar row, not projection of arbitrary full-lattice intersections or a real price reset.
