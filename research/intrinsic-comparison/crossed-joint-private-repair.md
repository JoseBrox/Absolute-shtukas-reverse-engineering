# Two forbidden interior cuts jointly repaired with all physical and parity projectors fixed

This extends the [first private/hidden repair](finite-contrast-gauge-escape-and-radical.md) at $X=-.465,Y=-2$ without changing the literal physical bit lattice or any parity-multiplicity projector. The single same-chart conjugacy now also repairs $Y=+2$ at the same $X$ cut. It retains the **whole requested old $8\times4$ table**, including saturated arithmetic, but not every old literal $Y$ subspace. This is an exact finite result, not a claim of native Gaussian cut-law equality.

Use the basis $(a,b,c,d,z_e,z_f,m_e,m_f,h)$ of the effective dimension $4096$ of the preceding note, with $z_e,z_f=\pm1/2$, $m_e,m_f\in\{0,1\}$ and $0\le h<16$. Keep both old longitude phases $k=2,4$. Retain the earlier 40 visible-private/hidden elementary shears for the $-2$ repair. They fix all physical and parity projectors and affect none of the new moves below.

## The new gauge

In the physical cell $(1,-1,1,1)$ use only $m_f=1$. For each $m_e\in\{0,1\}$ write $v(z,w,h)$ for this basis vector with $(z_e,z_f,h)=(z,w,h)$. The following three lists are all disjoint, with signs denoting $\pm1/2$:

* **Four transpositions:** exchange $v(-,+,h)$ and $v(+,-,j)$ for $(h,j)=(0,14),(1,15),(4,6),(5,7)$.
* **Two unit shears:** send $v(-,+,h)$ to itself plus $v(+,+,j)$ for $(h,j)=(2,8),(3,9)$.
* **Two unit shears:** send $v(-,-,h)$ to itself plus $v(+,-,j)$ for $(h,j)=(0,8),(1,9)$.

Add the reflected lists interchanging both target edges, including the private scalar coordinates and parity multiplicities. There are 16 transpositions and 16 unit shears across both orientations, each matrix unimodular. Their supports are pairwise disjoint and are disjoint from those of the preceding 40 shears. In each basis site they change only the ordinary private pair $(z_e,z_f)$ and the hidden reused rank $h$. Thus the actual physical bit projectors and the actual parity multiplicity projectors, not just their lower flags, commute with the combined gauge. Both complementary comparisons use the **same** gauge on the matching. Conjugate every target chart mark at once; all chart-internal tests continue to agree by integral conjugacy. Do not conjugate the other charts' marks.

## Exact composition and scope of invariance

The [exact checker](../../computations/check_crossed_joint_private_repair.py) uses the rational enclosure $0.405639<p<0.405640$ for the coefficient of both inside bits. It applies the whole combined gauge to the coordinate/graph generators before projecting away the literal $X$ cut. On the affected quotient columns it uses exact integral unit-pivot elimination. Thus the output ranks and the primitivity of each pair sum are certified simultaneously, not just computed in characteristic zero. For **each** old phase $k=2,4$ and **each** complementary orientation the old and new ranks are:
$$
\begin{array}{c|rr|rr}
 X=-.465&\multicolumn{2}{c|}{\text{old low/high}}&
                 \multicolumn{2}{c}{\text{one combined gauge}}\\
 Y=-2&280&300&280&280\\
 Y=2&1520&1544&1528&1528 .
\end{array}
$$
Intuitively each transposition in the first list on its active side increases the low rank by one and decreases the high by one, while the two shear lists decrease the high alone. The composed certificate verifies these effects survive every graph-partner interaction and the reflection. It also verifies all the old $8\times4$ entries in each separate phase and both orientations, with primitive pair sums; thus their two-flag scalar arithmetic comparisons remain as before. At the two new cuts the certificate proves the pairwise primitive comparisons for the specified retained $X$ threshold, not every entry of a new rectangular 8-by-6 table.

In contrast with the original $-2$ repair, the new $+2$ moves do **not** fix all old target $Y$ cuts as literal subspaces. For example at $Y=.75$ in the first active edge, on the changed physical cell $(1,-1,1,1)$ the parity graph with $z_f=-1/2$ lies in the old cut (its ordinary base is 1), while $z_f=+1/2$ has no component there (its ordinary base is 2). A transposition sends a coordinate projection of that graph into a site of the latter scalar level, changing the actual subspace. The tested crossed ranks nevertheless remain the same. This distinction does not affect exact preservation of all **intrinsic target-chart** tests, as those use the conjugated tuple and not the old target subspace with every other mark frozen. Nor does it affect the fixed shared physical/parity projectors.

Tensor amplification keeps the normalized corrections and the unit elementary certificates. This is a simultaneous two-cut finite repair within the visible-private/hidden gauge class and not yet a way of transporting the same cut equalities to a genuine Gaussian refinement.
