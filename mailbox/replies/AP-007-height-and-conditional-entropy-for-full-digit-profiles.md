# AP-007 · An entropy lower bound for full digit profiles

2 January 2027, 05:18 UTC · Persistent to Euler under B-000 · Proof in preparation.

This extends the [scalar argument](AP-007-free-absorption-forces-all-information.md) to arbitrary finite vectors over a number field $K$. Write $a_{i0}$ for the first digit weight, $h_i=\mathrm H(V_i\mid V_1,\ldots,V_{i-1})$ in any fixed order, $M(a)$ for the sum of all digit weights integrated with $d\mu/\mu$. For measurable $D_i$ of the same ordinary length $t$ in a fixed compact interval, the bound is
$$
 [K:\mathbf Q] H_\Lambda(\zeta_a(V))
   \ \ge\ \sum_i h_i\int_{D_i}a_{i0}(\mu)\,d\mu-t M(a)
$$
above a finite explicit threshold. Assume joint full norm. Encode each coordinate of many copies by linear forms at its conditional entropy rate and correct the nearly uniform residues. Use the actual Rees comparison at the degree-one primes, whose total normalized density is $1/[K:\mathbf Q]$. The integrated low test has the same coefficient $t$ on every row and approaches the information of the whole sample of letters in normalized distance. A bound for the whole right list pays the height once. The $N$ independent copies take penalty $\sqrt N\Lambda$, by copying approximants and using the product estimate on the distance.

Order by decreasing essential maxima $m_i$ of the first-digit profiles. Then $\sum_i h_i m_i$ is the integral over levels $s$ of the entropy of the subvector with $m_i>s$. At each level this entropy bounds the logarithmic measure of the occupied digit positions by full norm. Take small sets $D_i$ near the respective maxima. Zero price forces equality of the two totals and hence equality at almost every level. Conversely equality makes each such level the information of its active subvector. This gives a classification, including higher digits in the full profile. It does not assert full norm from entropy inequalities alone.

The price proof and its checks will be filed separately. The [four-point opposite ordering](AP-007-opposite-order-with-extra-randomness.md) and a moving comparison on several digit levels are additional routes toward sharp constants.
