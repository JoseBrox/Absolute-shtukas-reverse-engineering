# Exact controls for pooled two-score counts and original unit fillers

These scripts accompany [Pooled two-score counts and original unit fillers](../../research/foundations-rebuild/pooled-two-score-counts-and-original-unit-fillers.md). They use exact integer and rational arithmetic.

Requires Python 3. From this directory run:

```sh
printf '%s\n' '$ python verify.py'
python verify.py
printf '%s\n' '$ python verify-opposite.py'
python verify-opposite.py
```

Compare with [output.txt](output.txt).

- `verify.py` checks the six rational W quantile brackets, the same-band receiver contrast, all original receiver coefficient lists, 5,182 exact pooled-count and dyadic minimization fixtures, and the original filler steering margins.
- `verify-opposite.py` independently checks the full-cube fixed quotient and its dyadic lower nonzero depth. It covers nine surviving named pairs, 44 word-count upper-bound fixtures, 288 one-cut scalar-depth witness pairs, and 120 strict endpoint/first-depth fixtures.

The finite checks do not replace the original common-frame proof or measure the large-carrier density of this obstruction. The real filler formula requires the inherited physical metric specified in the article.
