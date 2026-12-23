# Replay: swapped paid-axis tensor meets

This accompanies [Ordinary tensor meets across a swapped paid axis](../../research/foundations-rebuild/ordinary-tensor-meets-across-a-swapped-paid-axis.md). With Python 3 and SymPy, from this directory run:

~~~sh
{ python3 verify.py && python3 verify-hnf.py; } | diff -u output.txt -
~~~

The weighted Boolean replay checks 35 original cells, of which exactly two are twisted, and computes their true normalized weight and the auxiliary Gaussian covariance. It checks exact cap elimination, primitive chain matrices and the sorted estimator on 357 shifted finite cap instances through six twists. The absence of estimator gaps in this finite test is not a general equality claim; the article proves a uniform error bound.

The independent HNF replay checks 16 literal original right graph presentations with nonzero common terminal spill, 55 weighted primitive atoms and 26 localized lattice-pair types. It computes 389 ordinary product meet/sum pairs and 1,528 ordinary-versus-fresh reduction comparisons. It cross-checks the first two full-carrier cap tables directly, checks selected three-slot products, and checks repeated twists through six slots. The fresh comparisons intersect the reductions of the original strict images, rather than solving new modular relation equations.

The critical-window limit uses the analytic compression and Gaussian argument in the article. The exact finite scripts neither simulate actual score admission nor measure a physical lift norm.
