# Coupled cyclotomic metric probes on a fixed placed cut

Keep the actual full one-bit literal cut and the all-embedding
metric of [CP381](discrete-all-embedding-cut-metric.md). Unlike the
[quintic-axis result](quintic-cyclic-metric-gap.md), allow genuine
mixed coefficients in \(\mathbb Z[\zeta_3,\zeta_5]\).
The coefficient grid has three rows and five columns, with its last
row and column fixed to zero as gauge. For \(E\) the optimum uses one
common two-dimensional real shift, not three unrelated cyclic cuts.
Coupling the three individually optimized *row* problems costs at
most 2 in normalized units, sharply. This is a fixed placed grid
statement, not a bound for unstructured lattices.

## A single two-coordinate rounding problem

In a fixed monic lane write the weighted target rows of the common
total \(6b\) as \((\alpha_j,\beta_j,0)\), \(0\le j<5\), as in
CP383, with \(C=3(w_4+w_5)\).
For chosen integer column coordinates \((c_j,d_j)\) put
\(v_j=(c_j-\alpha_j,d_j-\beta_j)\).
Write \(Q_3(x,y)=x^2+y^2+(x-y)^2\).
Apart from the shared constant and the normalizing factor
\(36\cdot7u^{2j_{\rm lane}} C\), the variable squared energy is
\[
  \sum_{j<k}Q_3(v_j-v_k)=5\min_{\mu\in\mathbb R^2}
                      \sum_j Q_3(v_j-\mu).
\]
This follows either by expanding the sum or using the two
cyclotomic trace factors. The optimal \(\mu\) is the mean of the
five errors. For fixed \(\mu\) each integer column rounds separately
in the fixed hexagon
\[
  |2x-y|\le1,\quad |2y-x|\le1,\quad |x+y|\le1 .
\]
These are the comparisons with the six neighbors
\(\pm(1,0),\pm(0,1),\pm(1,1)\). They suffice: any lattice shift
is a nonnegative integer combination of two adjacent such neighbors,
whose mutual inner product for \(Q_3\) is positive and whose
quadratic norm is 2. Hence its quadratic cost dominates the sum
of the individual linear comparison bounds. At a joint optimum
a column cannot be on a rounding tie: changing that column at
the old mean does not increase the value, and recomputing the
changed mean strictly lowers it. Thus the exact optimum can be
found on the cells of the common-shift diagram modulo \(\mathbb Z^2\),
by testing the mean of the rounding choice in each cell.
This is a finite formula for the fixed grid, with both axes coupled.

## Exact coupling bound over the three separately rounded rows

Write \(p,-q,-r\) for the three chosen error lifts, for rows
\(\alpha,\beta,\alpha-\beta\), obtained by individually optimizing
their cyclic cuts. Each has width less than 1. Their sum
\(k=p-q-r\) is an integer per column, so after common gauges its
levels are among \(0,1,2\).
Choose a permutation of the three branches. Subtract 1 from the
first branch on columns with \(k\ge1\), and subtract 1 from the
second branch on columns with \(k=2\). The three signed rows now
sum to zero and reconstruct a genuine integer coefficient grid.
On a pair of columns whose levels differ by \(m=1\) or \(2\),
orient from high to low. Exactly \(m\) distinct branches are
changed by \(-1\); each is selected with probability \(m/3\).
The sum of the three old oriented errors is \(m\). Thus the
mean cost change on that pair is \(m-2m^2/3\).
If \(N_i\) is the number of pairs spanning a level difference
\(i\), one of the six repairs costs at most
\((N_1-2N_2)/3\le2\), since \(N_1=n_1(n_0+n_2)\le6\).
The joint cost is bounded below by the sum of the three row
optima by projection. If all three levels appear the upper bound
improves to at most \(4/3\). The bound 2 is relative to the
three separately **circle-rounded** optima; any excess of those
optima over the literal scalar probes is additional.

The bound is attained on actual data. In the site-3 cut, put
\(6(1-\zeta_3)(1+\zeta_5)\) on one short and one long observed
slot, all others zero. Two columns have target \((1/3,-1/3)\)
and the other three target zero. The within-cluster columns
can be taken identical: replacing a cluster by the one member
minimizing the sum of its interactions with the other cluster
does not increase those interactions and kills its internal cost.
On each of the six cross edges the true hexagonal error is \(2/3\)
and the independent three row errors sum to \(1/3\).
This gives exact excess 2. Each row pair by itself had no
quintic arc obstruction.

There is also a genuine two-axis perturbation on the actual
short and long \(b\) reads. Use
\(6[(1-\zeta_3)(1+\zeta_5)+3\zeta_5^2]\) short and
\(6[(1-\zeta_3)(1+\zeta_5)-5\zeta_5^2]\) long.
Then row targets are
\((e_0+e_1)/3+\varepsilon e_2\) and \(-(e_0+e_1)/3\),
with \(\varepsilon=(3u^2-5)/(3(1+u^2))\in(0,1/6)\).
The separate row optima choose coefficient arrays
\(0,0,e_0+e_1\), violating the row triangle. Crossing either
of columns 0 and 1 to column 2 reduces the cheapest repair
by \(2\varepsilon\) compared to the unperturbed \(1/3\);
the other four cross edges are unchanged. Each cross edge
must pay at least its cheapest repair, since an integer correction
must change at least one of its three scalar differences.
The common all-zero output uses that cheapest repair everywhere,
so the exact excess is \(2-4\varepsilon\). The two row directions
are now genuinely independent. No extra factor of two is applied
to these mixed-axis energies.

## The generated congruence can already fail across rows

On the constant lane use units of 6 and relative weight \(t=u^2\).
In the actual site-3 cut put only
\(b_{\rm short}=-1-\zeta_3\zeta_5\) and
\(d_{\rm short}=-1+\zeta_3\), other observed slots zero.
In row pairs \(0,\ 1,\ 01\) the two short observations are
\((-e_0,-e_0),\,(-e_1,e_0),\,(-e_0+e_1,-2e_0)\).
This is a genuine mixed grid, with a rank-two minor of determinant
one. The optimal quintic references are respectively
\(0,0,-e_0\bmod6\), with hidden costs \(8t,8t,12t+12\)
in units \(36\cdot7w_5\). These may be checked by the six scalar
residue choices on each of the column pair types; their minima
also lift within each row. However reference \(01\) must be
the difference of the other two *modulo 6*, and is not.

Any nonzero residue in the first two rows charges at least
\(4(t+3)\) on their four zero observations alone, i.e. at least
\(12-4t\) more than their independent minimum. Row 0 attains
that increase at reference \(-e_0\), making its two other
residuals zero; row 1 cannot attain it because the two observations
there are unequal. If both references are zero the third row
instead costs \(26t\), a larger increase since \(t>5/3\).
The actual references \((-e_0,0)\) are compatible with the
third independent optimum also at the level of lifts: take
row 1's old anti-fill and row 0's zero values on the two
nonzero observations, with \(-e_0\) on the other four.
The difference row is exactly the optimum
\((-e_1,e_0)\) and four copies of \(-e_0\).
Thus the exact total extra cost is \(12-4t\), in the stated
units. This is a congruence obstruction across rows, not merely
a failure of rounding inside one quintic hidden slot.

[Exact finite controls](../../computations/check_cp384.py) check named instances of the relevant formulas; the general scoped statements are derived above.
