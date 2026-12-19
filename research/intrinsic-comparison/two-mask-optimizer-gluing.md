# The two positive masks: gluing optimal lifts is stronger than gluing data

Use the actual masks \(S=\{d,e,f\}\) at site \(0+\) and
\(T=\{a,b,d\}\) at site \(3+\) on the placed old equalizer \(E\).
They share \(d\), and their union exposes both full pairs
\(af,be\) in each of the two weights. The
[raw cut problem](literal-bit-pasting-on-setwise-cover.md) already
showed that separately liftable data may fail to glue. Here begin
with **raw-compatible** data and ask if their separately
metric-optimal lifts still agree. This is different from the
[two-singleton problem](joint-balanced-literal-cuts.md).

## Two independent real discrepancies

Use the [single-place metric of CP380](real-quotients-on-literal-cuts.md),
\(w_k=u^{-2k}\) for \(k=4,5\), \(W=w_4+w_5\) and \(C=3W\);
count each placed slot once. Record \(x_k\) for the value of word \(x\)
in type \(k\). Raw compatibility fixes the actual total \(B\) by
\[
 a_k+f_k=b_k+e_k=B\quad(k=4,5).
\]
The only missing word is \(c\), forced to be \(c_k=B-d_k\).
Thus the union has just one full old lift; no variational rule
for a fictitious mask touching only partial pairs is needed.

Put \(D=\sum_k w_k d_k\), \(X=\sum_k w_k(e_k+f_k)\).
The separate mask minima have totals
\[
 B_S=(D+X)/C,\qquad B_T=(D+2WB-X)/C.
\]
Write \(\gamma=(D-2WB)/C\) and \(\chi=(X-WB)/C\).
Then \(B_S-B=\gamma+\chi,\ B_T-B=\gamma-\chi\).
Their reconstructed full \(cd\) parts agree precisely if
\(\chi=0\); their common lift can still drift from the union.
The two optimum lifts extend to the union if and only if
\(\gamma=\chi=0\). Their exact **summed** squared excess when
forced to honor the union is
\[
 C|B_S-B|^2+C|B_T-B|^2=2C(|\gamma|^2+|\chi|^2).
\]
Only requiring agreement of the two completed \(cd\) pairs would
choose trial total \(B+\gamma\) and cost \(2C|\chi|^2\);
requiring the actual full-pair totals adds \(2C|\gamma|^2\).
The positive embedding statements also hold in the declared
single complex-place Hermitian version of CP380.
Counting all chart incidences instead multiplies squared
energies uniformly by eight.

The closest repair among raw-feasible unions depends on the metric.
With deviations \(u_{d,k}=d_k-B/2\),
\(u_{e,k}=e_k-B/2,\ u_{f,k}=f_k-B/2\), the union quotient norm is
\[
 \|x\|^2= C|B|^2/2+2\sum_{k,z=d,e,f} w_k|u_{z,k}|^2 .
\]
In this metric the squared dual norms of the orthogonal functionals
\(\gamma,\chi\) are \(2/(3C),1/(3C)\).
Consequently the squared distance to \(\gamma=\chi=0\) is
\((3C/2)|\gamma|^2+3C|\chi|^2\).
The projection changes \(B\) by \(3\gamma/2\),
each \(u_{d,k}\) by \(-3\gamma/4\), and each \(u_{e,k},u_{f,k}\)
by \(-3\chi/2\). It therefore **preserves both retained physical
values of \(d\)** automatically. In contrast, the metric that
counts only the ten visible coordinates has squared norm
\(W|B|^2+\sum_k w_k|d_k|^2+
2\sum_{k,z=e,f}w_k|u_{z,k}|^2\).
Its closest repair has squared distance
\((3C/5)|\gamma|^2+3C|\chi|^2\) and generally moves each \(d_k\)
by \(-3\gamma/5\). These follow by the same orthogonal dual
calculation; the two metric notions should not be interchanged.

For the original monic \(w=U\) order, the single-place quotient
repair has a sharp arithmetic cost. Put \(D_0=U^2d_4+d_5\)
and \(A_0=U^2(a_4+b_4)+a_5+b_5\), \(\eta=1+U^2\).
The projected total is \(B'=D_0/(2\eta)\); its common
shift on \(a,b\) is \((D_0-2A_0)/(4\eta)\) at both weights.
The shift on \(e,f\) is the complementary change in the total.
Thus arithmetic attainment asks precisely
\[
  D_0\in2\eta I_7,\qquad D_0-2A_0\in4\eta I_5 .
\]
At 2 these are divisibilities by \(4R\) and \(4I_5\);
at 3 only \(D_0\in I_7\) remains; at 37 both \(D_0,A_0\)
must lie in \(\eta R\); there are no other local tests.
The least universal integer scale clearing the repair is
\(444=4\cdot3\cdot37\). Sufficiency follows from the ideals
above and \((1+U^2)\mid37\) in the monic order.
For necessity take \(B=A_0=0,d_5=U^5\), all other visible
values zero. Its \(U^5\) coefficient forces the dyadic factor
4 and the triadic factor 3, while modulo \(\eta\) the branch
\(U=-6\bmod37\) forces the factor 37. These are conditions
on attaining the characteristic-zero projection over the order;
they do not add a prime-37 finite primitive ghost.


For an integral pure common-drift example use \(B=0\) and only
\(d_5=18(1+U^2)\); the actual unobserved \(c_5=-d_5\).
Both real sheet optima have the **same integral** total \(6\),
and agree even on the recovered \(c\), but the four observed
full-pair sums force union total zero. For pure seam disagreement,
instead set \(d=0,\ a_5=18(1+U^2),f_5=-a_5\), and all other
exposed values zero. The two real local totals are \(-6,+6\)
while union total is zero. Every chosen physical value fits its
literal ideal.

There is also a sharp comparison with the \(d\)-only quotient.
Let \(\mathcal Q_M\) denote the relaxed quotient norm on mask
\(M\). The two kernels for \(S,T\) are lines: a direction of
total 1 has a 1 on each missing constituent, so the two direction
vectors have squared norms \(C\) and inner product \(W\) (the two
missing \(c\) slots). Both lie in the \(d\)-kernel. Their
orthogonal projections sum to an operator with eigenvalues
\(4/3,2/3\) on their plane, and zero on its complement.
On every feasible union this gives the sharp bounds
\[
 (2/3)\mathcal Q_{S\cup T}^2+(4/3)\mathcal Q_d^2
       \le \mathcal Q_S^2+\mathcal Q_T^2
       \le 2\mathcal Q_{S\cup T}^2.
\]
The two bounds use the line sum and its orthogonal complement;
scaling the line directions makes integral witnesses available.
The unweighted modular comparison has neither sign. A positive
instance is \(B=d=0,\ a_4=6,b_4=-6\), with opposite partners
as required. A negative one is \(B=0\), only \(d_4=d_5=72\)
retained nonzero: its local totals are 24, while the \(d\)-only
total is 36. These are literal masks, not a weighted shortcut.

### Optimizing separately in each chart is stronger still

In the actual 24 chart states every ordered choice of
distinct short/long pair names occurs four times. For one of
the masks \(M\), let \(x_{4i},x_{5i}\) be its six observed
entries, indexed by complementary pair name. A chart using
short \(i\) and long \(j\) has independent best total
\((w_4x_{4i}+w_5x_{5j})/W\). Forcing the actual union total \(B\)
in these independent optima gives total excess
\[
  \Gamma_{\rm chart}=\frac4W\sum_{i\ne j}
       |w_4(x_{4i}-B)+w_5(x_{5j}-B)|^2 .
\]
The global all-incidence excess is
\(24W|B-B_M|^2\). Put \(A_i=w_4(x_{4i}-\bar x_4)\)
and \(L_i=w_5(x_{5i}-\bar x_5)\).
Their exact difference is
\(8(\|A\|^2+\|L\|^2-\operatorname{Re}\langle A,L\rangle)/W\),
from the off-diagonal incidence sum and the two centering identities.
It vanishes exactly when every short reading and every long reading
is separately constant. Hence both masks can preserve their
**chartwise** optima on the union only at zero: the common \(d\)
forces the two short constants and the two long constants to agree
across masks; the full pairs force each constant to be \(B/2\),
whereas the chart optimum would require \(B\) itself.
There are plenty of nonzero both-optimal global sections, as the
positive modular-defect example above shows.

## The exact primitive finite failure

Use a marked monic root \(w\) (\(U\) in the old order, \(V\)
or its shifted image in a relative one), set
\(\eta=1+w^2\), and write \(I_k=w^kR\) with actual finite
physical images \(I_{k,h}\). Let
\[
 y=w^2d_4+d_5,\quad H=y-2\eta B,\qquad
 P=w^2(d_4+e_4+f_4)+(d_5+e_5+f_5)-3\eta B .
\]
With raw full-pair compatibility the other mask's residual is
\(2H-P\). Over the integral order the common old total is
stationary for both masks exactly when \(P=H=0\). In the
**intrinsic finite** primitive equations it suffices that
\(P=0\), \(2H=0\). The graph of genuine reductions is still
\(P=H=0\): lift the free variables
\((B,d_4,e_4,f_4,e_5)\in I_7\oplus I_4^3\oplus I_5\)
and use
\[
  d_5=2\eta B-w^2d_4,\qquad
  f_5=\eta B-w^2(e_4+f_4)-e_5 .
\]
Then obtain the remaining partners by subtraction.
For intrinsic finite solutions add \(H\in I_{5,h}[2]\) to
\(d_5\) and subtract \(H\) from \(f_5\).
Thus the exact extra module is \(I_{5,h}[2]\), not unspecified
root ambiguity. Equivalently on feasible unions \((P,H)\) ranges
over \(I_{5,h}^2\): vary \(d_5,f_5\) and compensate the corresponding
observed partners. The arithmetic and intrinsic quotient detectors
are respectively \(I_{5,h}^2\) and \(I_{5,h}\oplus2I_{5,h}\).

At odd primes the extra module vanishes. At 2 in the old order
it has two coefficient lanes at depth one and seven at every
higher depth. Indeed in the monic basis the first five coefficients
of \(I_5\) are multiples of 6, and the final two arbitrary.
All extras die under one depth reduction. The example
\(B=0,d_5=H,f_5=-H,a_5=H,c_5=-H\), other slots zero,
has raw glue and both locally feasible primitive totals zero
when \(2H=0\), but cannot be the reduction of a jointly stationary
arithmetic union if \(H\ne0\). Choosing \(H=U^5\) gives the
first old depth. In the actual shifted dyadic native, embedded
and saturated orders the extra lengths per \(O/2\) lane at
depths \(1,2,3,\ge4\) are respectively
\((2,2,7,7)\), \((0,2,6,7)\), \((0,4,7,7)\).
These are the top layers of the physical \(I_5\) images (native
monic \(V^7=6^2\), embedded exponents \(2j+7i\), saturation
\(U^{10}\)); they also die on one depth reduction.
No division by \(1+w^2\) is used. Thus a prime at which
that factor is nonunit need not give a new existential ghost.

For **supplied** optimal totals \(B_S,B_T\), let
\(r=B_S-B,\ s=B_S+B_T-2B\) and \(d_0=3\eta\).
Their exact constraints on the raw-compatible data are
\(P=d_0r,\ 2H=d_0s\).
The selected error module in first-and-sum coordinates is
\(I_{7,h}\oplus(I_{7,h}\cap2I_{5,h})\):
necessity uses \(d_0\) invertible modulo \(2\) on the
physical quotient, and sufficiency follows by filling the two
long slots. At 2 this explains why matching complete arithmetic
marks is weaker than matching supplied physical totals. At odd
primes the two supplied errors can be independent, while their
primitive images can still vanish. This statement does not
identify a chosen finite total with an exact real minimum.

There is a cancellation-free description of this selected graph
in the old order. Write \(s=B_S+B_T-2B\) as above and
choose \(\alpha,\beta\in R\) with \(\alpha d_0+2\beta=1\):
for instance \(\alpha=1+U^2+U^4+U^6\) makes
\(\beta=(1-\alpha d_0)/2\) integral. Put \(z=\alpha H+\beta s\).
Then \(H=d_0z,\ s=2z\) and \(z\in I_5\cap(I_7:2)\);
this is reversible in the physical finite modules. Together with
\(r\) and the earlier five free parameters this gives the full
selected profile. In the old monic order the image of this colon
module equals the intrinsic finite colon module (use the same
coefficient masks). Imposing coherent zero errors is a different
operation: it asks \(r=0,2z=0\). Integrally \(z=0\);
after finite reduction dyadic \(z\ne0\) is possible. This is
the exact failure of the coherent equalizer to commute with
reduction, even though each selected local graph does reduce.

At good primes \(p\nmid6\) the old long mark quotients vanish
but a *supplied local total* still may be nonunique. In the monic
chart \(w^7=6^a,\ a=1,2,3\), the relevant exceptional primes
are the divisors of \(6^{2a}+1\), respectively 37, 1297, and
13, 37, 97. This follows by reducing \(w^7\) modulo
\(1+w^2\), giving \(w=-6^a\). Each integer \(6^{2a}+1\)
here is squarefree; the branch is simple, so there is one top
coefficient lane of ambiguity in \(3\eta\) at each such depth.
For a first-depth witness take \(B=0\), only \(d_5=3\eta D\)
nonzero among observations, with
\(D=(F(w)-F(-6^a))/(w+6^a)\), \(F(w)=w^7-6^a\).
Both chosen local totals are \(D\); at the simple branch \(D\)
is a unit and \(3\eta D\) is zero at depth one but not two.
This selected-total clock is distinct from the dyadic extra
physical module and from the integral projection denominator.


## Discrete all-embedding metric: two opposite examples

The following is a **different** declared metric, the
[all-embedding norm of CP381](discrete-all-embedding-cut-metric.md),
not the primitive reduction of the single-place metric above.
On the scalar constant lane use units of 6 for physical coordinates.
For \(E\) the union forces a scalar total \(B\).
Let \(A_{\rm w}=\sum_k w_k(a_k+b_k)\) and reuse \(D,W\)
in these units. The forced total is a nearest integer to both
mask centers precisely when
\[
 |D-2WB|+|A_{\rm w}-WB|\le3W/2 .
\]
Indeed the two signed errors divided by \(3W\) must each have
absolute value at most \(1/2\). Ties are allowed.

In \(F\) the full long pairs fix the reference residue \(r\bmod6\),
not a common total. A union lift preserves both local minima
precisely when \(r\) minimizes both six-residue energies
and the prescribed opposite partners of the full pairs are already
nearest representatives in their own classes. Each unobserved
\(c_k\) then has the same nearest-class test in the two masks.
Thus reference and representative requirements are independent.
The full weighted excess for a mask is its reference cost gap
plus the sum, over its forced hidden partners, of actual squared
cost less their own nearest-class squared costs.

For an \(F\)-only failure, at both weights prescribe
\(a=3,f=-3,b=-3,e=3,d=0\).
The raw \(E\) total is zero, and both discrete \(E\) mask
minima agree with the union. In \(F\) both locally minimize
at residues \(\pm2\) (hidden energy \(6W\) in units \(36\cdot56\)),
while the union forces residue zero (hidden energy \(18W\)).
They can select the same residue and even the same hidden \(c\),
yet incur the exact respective penalty \(12W\) at the union.
For an \(E\)-only failure instead take \(d=6\) in these same
units at both weights and all other exposed values zero.
Both \(E\) mask centers are the integer 2, forcing local
total 2, while the true union forces 0; in \(F\) the zero-residue
zero hidden choices glue. Finally take
\(a=6,f=-6,b=-6,e=6,d=0\), both weights.
The correct \(F\) reference is zero on both masks, but the
forced partners \(\pm6\) are not nearest representatives;
the exact penalty is \(72W\) per mask. This last failure
survives even knowing the reference and the hidden \(c\).

The genuine return \((23)\) carries the masks \(def,abd\) to
\(def,ace\), and the completed pairs \(af,be\) to
\(af,cd\) with their weights. The statements above concern
those carried charts, or the literal original cuts, not an
identification of fixed-word values across weight changes.

[Exact controls](../../computations/check_cp385.py) verify the real projection, mask sets, selected good-prime roots, and scalar residue fixtures. The stated finite and variational identities are proved above.

**Lean certificates.** [The two metric projections and seam squares](../../computations/formal/cp385/MetricProjection.lean), [primitive residual and clearing identities](../../computations/formal/cp385/PrimitiveProjection.lean), [selected-total algebra](../../computations/formal/cp385/SelectedTotal.lean), [monic depth identities](../../computations/formal/cp385/MonicSelectedDepth.lean), and [finite placement and residue fixtures](../../computations/formal/cp385/PlacedMasks.lean) check these parts of the argument separately. They do not formalize the whole marked geometry or establish an inherited adelic metric.
