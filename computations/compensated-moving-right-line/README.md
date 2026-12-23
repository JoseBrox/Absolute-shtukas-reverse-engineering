# Replay: the compensated moving-right line

This accompanies [Growing families on the compensated moving-right line](../../research/foundations-rebuild/growing-compensated-moving-right-windows.md). From this directory, with Python 3 and SymPy:

~~~sh
python3 verify.py | diff -u output.txt -
~~~

The three sampled grids are the endpoints, endpoints plus midpoint, and an irregular grid. They give 40, 60 and 144 literal right-atom/left-axis cells, respectively. For every cell the script uses the original signed columns, constructs a determinant-one CRT chart for the sampled strict images, compares their original Hermite normal forms, and checks the ordinary all-reading meet against a scaled-dual computation. It verifies the marginal means and the endpoint and sampled-event probabilities; the exact dyadic pulse ranks in the three grids are \(0,\ 1/138240000,\ 199/18816000000\).

The replay tests the strict integer blocks and their exact rank weights. It does not simulate the actual Gaussian source cuts, prove their loss bound, or assign a metric to the physical graphs.
