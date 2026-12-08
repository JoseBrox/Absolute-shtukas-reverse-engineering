# 48 — Symbolic relative cohomology and cubic equations on the non-Weierstrass hyperelliptic chart

**Status:** explicit family covering the smooth pointed non-Weierstrass hyperelliptic locus, relative dualizing/principal-part presentations without a blowup, and uniform symbolic multiplication/ideal equations including irreducible nodal double-cover degenerations in that chart. Actual genus-two polynomial-ring computation executed. The complete stable boundary, arbitrary nonhyperelliptic locus, other marking types and universal compact mass searches remain open. Track F0.5d. Independent review pending. No arithmetic height estimate is assumed.

## RC1. A small algebraic family and a relative cohomology basis

For $g\ge2$ set $F(x)=1+u_1 x+\cdots+u_{2g+1}x^{2g+1}$ with $u_{2g+1}$ a unit. Over the coefficient base, form the projective double cover of the projective $x$-line with affine equation
$$y^2=F(x),\qquad P=(0,1).$$
The branch section at infinity is smooth. One may construct the cover as the finite double cover associated to the line bundle $\mathcal O(g+1)$ and the homogenization of $F$ to degree $2g+2$ with its simple zero at infinity. Work over characteristic zero. The open where $F$ is squarefree is smooth. The locus of $F$ with only simple and double roots gives integral nodal fibers (the odd degree excludes a square), with the same arithmetic genus and smooth distinguished section. The ordinary double-root local model is nodal in each such geometric fiber. Restrict to these loci for stable-curve applications.

Every smooth hyperelliptic curve with a non-Weierstrass distinguished point is represented over an algebraically closed characteristic-zero field: choose a branch value at infinity, take the image of the distinguished point to zero, and normalize the ordinate to value one there. If desired, label another branch value and take it to one, removing the remaining scaling of $x$; the resulting smooth branch-coordinate parameter space has dimension $2g$ with ordered branch labels. In genus two every smooth curve is hyperelliptic, so this covers the whole non-Weierstrass pointed smooth locus. We do not assert that this one parameter space is a full stable-moduli atlas: reducible stable hyperelliptic limits may not be represented, and the Weierstrass section locus requires the different chart of Chapter 25.

Let $Y(x)=\sum_{j\ge0}b_jx^j$ be the formal square root of $F$ with $b_0=1$, obtained recursively by division by 2. Write $B_{k-1}=\sum_{j<k}b_jx^j$. The relative dualizing differential $dx/y$ has divisor $(2g-2)\infty$. This follows on the finite affine double cover from the residue description of the hypersurface dualizing module, including the opposite simple residues on the normalization at a node, and at infinity from the simple odd-degree branching. Thus
$$\omega_i=x^i\,dx/y,\qquad 0\le i<g,$$
is a basis of relative holomorphic dualizing differentials: these sections are independent with the stated pole order at infinity, and the fiber dimensions are $g$ by duality. Over a flat family on the specified stable locus the constant fiber dimensions give base change and a relative basis. The corresponding relative $H^1(\mathcal O)$ has the Serre-dual basis.

The boundary of $x^{-j}$ in the principal-part sequence is paired with $\omega_i$ by the residue, which is the coefficient of $x^{j-1}$ in $x^i/Y(x)$. The first $g$ columns of this boundary matrix are triangular with diagonal one (up to the common sign convention for residues). This is an explicit cohomology presentation with a unit maximal minor on the entire chart. No normalized blowup to solve the boundary equations is required here.

In fact the high-pole lifts themselves are
$$h_k=\frac{y+B_{k-1}(x)}{2x^k}\qquad(k\ge g+1).$$
They have leading coefficient one at $P$, cancel at the conjugate point, are regular at every other affine point including the nodes, and have no pole at infinity for $k\ge g+1$. The pole orders $1,\ldots,g$ are gaps: this follows from the unit triangular boundary matrix, or from the vanishing orders $0,\ldots,g-1$ of the displayed differential basis. Consequently $1,h_{g+1},\ldots,h_k$ give the actual relative sections of $\mathcal O(kP)$ for $k\ge g$, with the high-pole surjections written explicitly. For the coefficient bounds one still has to choose sufficiently small analytic scales and control them uniformly across the entire stable moduli stack, as in PM4.

## RC2. Unit-pivot presentation of the full section ring in small degree

Put $A=6g-6$, so that the log-tricanonical line for the single mark is
$$L=\mathcal O(A\infty+3P).$$
For each $d\ge1$ a basis of $H^0(L^d)$ is given by the following functions:
- $x^i$ for $0\le i\le (3g-3)d$;
- $x^j y$ for $0\le j\le (3g-3)d-g-1$;
- $h_k=(y+B_{k-1})/(2x^k)$ for $1\le k\le3d$.

For the last family we now allow the low pole orders at $P$ because poles at infinity are permitted: their pole order there is at most $2g-1\le6g-6$. The functions cancel at the conjugate point, and all their remaining affine values are regular even at nodes. Their independence follows first from the distinct pole orders at $P$, and then from the distinct even and odd orders at infinity. Their total number is $(6g-3)d+1-g$, the Riemann–Roch dimension of $L^d$ (the dual line has negative degree on the integral fiber). By the same relative base-change argument they form a relative basis on this family.

The degree-one basis has size $5g-2$. More importantly, in every degree $d$ one can select a set of actual products of degree-one basis elements with a unit-triangular transition to the preceding basis:
- the infinity-only monomials $x^i$ are products of $d$ allowed $x$ powers; each $x^j y$ is a product using one $x^j y$ from degree one and $d-1$ allowed $x$ powers, because the upper bound on $j$ is the sum of their upper bounds;
- for every $1\le k\le3d$ choose one product of $h_1,h_2,h_3$ and copies of 1 whose pole orders sum to $k$. It has leading coefficient one at $P$ and no other affine poles. After sorting by pole order and adjoining the infinity-only basis, the transition is triangular with unit pivots.

The degree-$d$ multiplication matrix can therefore be generated without any symbolic matrix inversion or high-degree Grassmannian. Use a common denominator $x^{3d}$ and represent numerators in the two-element polynomial basis $1,y$, reducing every $y^2$ to $F(x)$. For each monomial product eliminate its polar part at $P$ by subtracting the chosen products in decreasing pole order, reading the coefficients from the truncated Taylor expansion $y=Y(x)$. These operations use only polynomial coefficients in $u_1,\ldots,u_{2g+1}$ with rational constants. The resulting numerator has both polynomial coordinates divisible by $x^{3d}$: regularity at both points over $x=0$ gives this directly, since their completed coordinate branches are $y=Y$ and $y=-Y$ and $2Y$ is a unit. The quotient is an infinity-only polynomial, with the displayed allowed degrees (the even and odd pole orders cannot cancel each other). Subtract its chosen monomial products.

Each nonchosen monomial minus the resulting combination of chosen ones is a kernel relation, and these form a basis of the kernel because the chosen products map to a basis. This is a relative presentation with actual polynomial relations valid under specialization to the stable nodal fibers of this chart. In degree three it gives the full cubic slice of LA1, hence its equations cut out each embedded curve. All of these computations are for the unmarked-except-$P$ family. Additional omitted points require more pole functions and separate collision charts.

## RC3. Executed symbolic genus-two calculation

The script [check_symbolic_atlas.py](../computations/check_symbolic_atlas.py) works over the polynomial coefficient ring $\mathbb Q[u_1,\ldots,u_5]$, with $F=1+u_1x+\cdots+u_5x^5$. It performs the multiplication, elimination of polar coefficients, divisibility checks for both numerator coordinates, and degree checks identically in that ring. The symbolic selected products have the required unit pivots. Actual execution with SymPy produced:
- degree 2: 36 monomials, 17 unit-pivot sections, 19 symbolic kernel relations verified;
- degree 3: 120 monomials, 26 unit-pivot sections, 94 symbolic kernel relations verified.

These are polynomial identities, not interpolation from finitely many fibers. The relations are generated by the code rather than written as a long expanded list; the algorithm checks their vanishing by exact polynomial subtraction. The relative cohomology and pole-filtration arguments prove the construction for arbitrary genus in this family. The symbolic run used genus two.

**Remaining limitation.** This is an actual construction on a small geometric family and its specified degenerations, not the full universal stable atlas. The reducible boundary, general nonhyperelliptic curves, extra markings, and the finite semialgebraic cover and mass searches of Chapter 31 have not been executed. No universal numerical comparison constant or GP inequality is obtained here.
