# Even without port stability of its balanced factor: no new full-block product

Use the actual calibrated 240-mark chart. Suppose a balanced binary
physical observation \(K\) is independent of the full literal \(J_A\), so
on each \(A\)-word it divides the four \(B\)-words into two pairs. Require
that \(R=J_A*K\) be its actual independent rank convolution, with normalized
entropy \(3\), preserving all genuine tagged ray ports. Impose the native
comparable, independent and equal-table tests for \(R\) against the stated
old marks. **There is no distinct new \(R\)**, even without any requirement
that \(K\) itself preserve a port. This statement uses the actual incidence
ledger of the chart, not an abstract Bessel bound for arbitrary carriers.

## Exact table stage

An unordered balanced partition of four points is one of the three pure
binary cuts. In the product \(R\) each full \(A\)-word is itself reported,
so the two conditional names may be exchanged independently on each row:
there are \(3^4=81\) products to test. Since \(R\) refines \(J_A\), port
reduction gives
\(\langle R,J_A\rangle=2,\ \langle R,J_B\rangle=1\), hence pure A/B
bit moments \(1,1/2\), respectively. Apply the same independent-signed
split and actual spectator carry identities as in the
[conditional partner tests](conditional-three-output-port-catalogue.md)
with these structural moments. The
[exact checker](../../computations/check_balanced_full_block_product_port_catalogue.py)
finds three physical aliases (the two \(J_A\) literal bit carries and its
complementary parity carry). Of the other 78, only eight pass the necessary
table tests. For **all eight**, Gaussian elimination forces
\[
 \langle R,\pm D_{01}\rangle=\langle R,\pm D_{10}\rangle=0,\qquad
 \langle R,\pm D_{02}\rangle=\langle R,\pm D_{12}\rangle=-\tfrac14 .
 \tag{1}
\]
Signs are separate unknowns. There is no need to ask how the \(K\) factor is
placed in the actual flag chart, or to check its own spectral reduction.

## Fixed-sector rank obstruction

Let \(L=R-J_A-\tfrac12J_B\) by subtraction on fixed, reduced block sectors.
The squared norm is \(1/2\), and (1) holds identically for \(L\) since all
old incidence grades reduce these sectors and are orthogonal to both
joints.

For a diagonal actual grade \(D\) with its fixed opposite \(-D\),
\(\langle L,D\rangle+\langle L,-D\rangle=0\) forces actual reduction by
every fixed \(D\)-eigenspace at the rank level. Indeed for every nontrivial
\(L\)-cut \(Y\) and every fixed upper \(D\)-cut \(V\) with complementary
lower cut \(V^c\), the rank defect
\[
     r(Y)-r(Y\cap V)-r(Y\cap V^c)
\]
is nonnegative. The negative of the summed pairing is its integral with
positive weights over all the respective changes of grades, hence every
defect vanishes. Each cut therefore splits by the fixed upper/lower
projections, and then by their successive eigenspaces. This can be used
over a coefficient field as a necessary condition for any integral
realization and makes no new assertion of module saturation.

Write \(E_i\) for the fixed nonzero grade sector of \(D_{i,1-i}\), \(i=0,1\).
The \(E_i\) are disjoint summands since all nonzero incidence rows of the
ledger belong to a single first-index site. The first equalities of (1)
make \(L\) split on these summands. Write \(r_i\) for its squared norm on
\(E_i\), using the original ambient rank normalization, so
\(r_0+r_1\le1/2\).

On the same raw register basis set
\[
 W_i=D_{i2}-\phi(D_{i,1-i}), \quad
 \phi(0)=0,\;\phi(\pm1)=\pm1,\;\phi(\pm2)=\mp 2/3 .
\]
Within each fixed own-\(D\) eigenspace this is just subtraction of a
constant grade. The two signed pairings shift by opposite numbers, so
\(\langle L,W_i\rangle+\langle L,-W_i\rangle=-1/2\), and at least one
has absolute value at least \(1/4\).

The old ledger gives exact squared norms of \(W_i\) on \(E_i\) and its
complement. On a moved-site target of magnitude 2 the sign minority is
uniformly rotated over the three old incidences. Conditional on the
own-\(D\) target sign, the cross conditional mean is its negative third,
so \(W_i\)'s second moment is \(32/9\) on the target rows. Their mass is
\(2\mu\), \(\mu=.0234\). Common compensators \(\pm(1,1,1)\) cancel.
Only the own-axis filler contributes inside \(E_i\) at own magnitude 1,
with mass and second moment \(\delta=1/4-32\mu/3=.0004\). Only the cross
single-axis filler survives outside \(E_i\), with the same second moment.
Thus the two squared norms are
\[
       \tfrac{64}{9}\mu+\delta=.1668,\qquad
       \delta=.0004 .
\]
These are raw second moments with the original total normalization; no
conditional recentering is needed for Cauchy. The primes and packet pivots
are the old ones, and this is an obstruction in the actual rank quotient,
not a precision-price statement.

Using the achieved sign on both actual split summands, rank Cauchy gives
\[
       \tfrac14\le \sqrt{.1668\,r_i}+
                          \sqrt{.0004(1/2-r_i)}.
\]
If \(r_i\le1/4\), the right side is less than \(.205+.015=.22<1/4\).
Consequently both \(r_0,r_1>1/4\), a contradiction. All eight candidates
fail. The three physical aliases cannot add a distinct actual \(R\)
because their diagonal table and entropy force zero rank distance.

The balanced hypothesis matters: the analogous first sieve for
conditional quarter or three-output factors leaves different rank
equations. Nor is port stability of a general factor deduced from port
stability of its product.
