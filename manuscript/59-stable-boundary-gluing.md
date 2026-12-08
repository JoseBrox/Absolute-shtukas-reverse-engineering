# 59 — Relative section-ring gluing on stable boundary strata

**Status:** explicit relative cohomology and section-ring presentation on a fixed labeled stable dual-graph stratum, from supplied smooth-component presentations; exact log-tricanonical calculation on a reducible genus-two compact-type curve. This covers boundary strata themselves, not all smoothing charts or the universal mass searches. Track F0.5d. Independent review pending. Uses ordinary normalization, Riemann–Roch and the low-degree theorem LA1.

## BG1. Componentwise computation with unit-rank gluing

Let a family of stable marked curves over a characteristic-zero affine base be obtained by gluing pairs of disjoint smooth sections of finitely many smooth proper connected component families $C_i$. Assume the dual graph $\Gamma$ and its labeled branches are fixed. On each component let $D_i$ consist of its marked sections and all its node branches, and put $\ell_i=2g_i-2+\deg D_i\ge1$ by stability. Write
$$L=\big(\omega_{C/S}(\text{all marks})\big)^3,\qquad
L_i=L|_{C_i}=\omega_{C_i/S}(D_i)^3.$$

For every $d\ge1$, sections of $L^d$ are tuples of sections of $L_i^d$ whose evaluations at the two branches of every node agree under the actual line-fiber identification. For odd $d$ the two logarithmic residue frames for the cube differ by a sign; compatible fiber trivializations incorporate this sign. In particular one must glue sections, not merely add their dimensions.

Let $n_i$ be the number of node branches on component $i$. The evaluation to *all* its branch fibers is surjective, since
$$
\deg(L_i^d(-\text{node branches}))
=3d\ell_i-n_i>2g_i-2.
$$
Indeed $n_i=\ell_i-(2g_i-2)-(\text{number of marks on }C_i)$, so the difference from $2g_i-2$ is $(3d-1)\ell_i$ plus that number of marks. Serre duality gives the required vanishing on every fiber. Relative base change and Nakayama therefore give surjectivity of the relative evaluation maps, with locally free kernels. On affine charts trivializing the line fibers and kernels, choose a basis for each branch-vanishing module and a lift of each coordinate branch value. Such lifts are obtained by finite module equations since evaluation is onto.

The exact normalization sequence for $L^d$ now gives an explicit basis of the global section module: take the branch-vanishing bases on the components, extended by zero to the others; then add one tuple per node, taking the chosen lift on each of its two branches with the required matching value and zero on every other branch. For a self-node use the sum of the two branch lifts on that same component. The componentwise evaluations show independence and spanning. The only required gluing matrices are thus fixed node-incidence evaluation maps with unit pivots. Products are computed componentwise in the given rational-function presentations and expanded in these bases. The resulting matrices and their kernels give the section-ring equations on the fixed graph stratum. LA1 permits restricting to degrees at most three for the embedded-curve ideal.

The analogous normalization sequence for the structure sheaf gives
$$
0\to H^1(\Gamma,\mathcal O_S)\to R^1\pi_*\mathcal O_C
\to\bigoplus_iR^1\pi_{i*}\mathcal O_{C_i}\to0 .
$$
Here $H^1(\Gamma,\mathcal O_S)$ is the cokernel of the oriented incidence matrix from vertices to edges; it is free of rank the first Betti number of the graph, as is seen by a spanning tree and the remaining edges. This supplies an explicit presentation of the graph part of the cohomology used for principal-part boundaries. The remaining component cohomology modules are the ordinary ones on the supplied smooth families. On a suitable affine chart their bases can be lifted by module equations. Equivalently one can compute dualizing differentials from component differentials with simple poles at the node branches, opposite paired residues and zero total residue on each component; this is the usual residue description of the dualizing sheaf. It supplies the residue pairing for the principal-part maps.

These are relative calculations on a specified stratum with a fixed graph and supplied component equations, not equations for every family crossing into or out of that stratum.

## BG2. A worked reducible genus-two boundary curve

Let both components be copies of the elliptic curve
$$E:y^2=x^3-x.$$
On the first component take the distinguished mark $P=\infty$ and the node branch $A=(0,0)$; glue it to the point $B=\infty$ on the second component. This is a stable genus-two curve of compact type, with one mark. With the invariant differential $\omega=dx/(2y)$ on each component, the log-tricanonical line has restrictions $\mathcal O(3P+3A)$ and $\mathcal O(3B)$, in the rational frame $\omega^3$.

The six functions
$$1,\ x,\ y,\ 1/x,\ y/x,\ y/x^2$$
are a basis of sections on the first component. Their pole bounds at $P$ and $A$ follow from $\operatorname{ord}_P(x)=-2,\operatorname{ord}_P(y)=-3$ and $\operatorname{ord}_A(x)=2,\operatorname{ord}_A(y)=1$. Independence follows from the pole filtrations: the three functions with poles at $A$ have distinct orders, and the remaining three have distinct orders at $P$. The second component has the basis $1,x,y$ by the same pole orders and genus-one Riemann–Roch.

Use the node coordinates $u=y$ at $A$ and $t=-x/y$ at $B$. In the frame $(du/u)^3$, the function $y/x^2$ multiplied by $\omega^3$ has value $-1$: $x=-u^2+O(u^4)$, and $\omega/du=(3x^2-1)^{-1}$ has value $-1$. At $B$ the leading term of $y$ is $-t^{-3}$, and $\omega/dt$ has value one, so its coefficient in $(dt/t)^3$ is $-1$. Since the two logarithmic dualizing frames have opposite sign across a node, the matching pair of sections is $(y/x^2,-y)$ in the chosen rational frames. The other basis sections with smaller poles at the node branches have zero fiber values.

Thus an actual basis on the nodal curve is the first five functions on the first component paired with zero; the two functions $1,x$ on the second paired with zero; and the indicated matching pair. In degree $d$ the section space has dimension $6d+3d-1=9d-1$, by BG1. The curve is embedded by these eight log-tricanonical sections.

The companion [check_compact_type_boundary.py](../computations/check_compact_type_boundary.py) constructs every product in degrees one through three in the two component function fields, reducing by $y^2=x^3-x$. On the first component the common denominator is $x^{2d}$. Exact rational elimination computes all homogeneous relations; their vanishing is checked by substitution on both components. The executed results are:
- ranks $8,17,26$ in degrees one, two, three;
- kernel dimensions $0,19,94$ respectively;
- the multiples of quadrics in degree three span a space of dimension 93.

Hence this example needs one additional genuinely cubic generator. It confirms why the cubic allowance in LA1 cannot in general be removed. The calculation is on an actual reducible stable curve, not interpolation from smooth fibers.

**Remaining obligation.** BG1 reduces the relative cohomology calculation on any fixed graph stratum to explicit smooth-component bases and branch evaluation. BG2 executes a compact-type boundary case. Neither supplies the simultaneous smoothing parameter charts, normalized blowups and universal bounded mass-cover search in PM4. No universal numerical genus-only constant has been computed. The global arithmetic inequality is separate.
