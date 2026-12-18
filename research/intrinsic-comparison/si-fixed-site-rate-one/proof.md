# Proofs of the fixed-site rate and the rectangular bounds

Use the [single-block convention](README.md#the-four-sites) throughout.
All tensor products are ordinary tensor products. Write $G_j=\mathbb F_2^j$
and $\chi_v(u)=(-1)^{u\cdot v}$. Walsh inversion uses the factor $1/|G_j|$.
The ground field $K$ has characteristic zero, so the sign characters split,
their orders are invertible and every finite number of distinct nodes is
available. For a more general finite abelian character table one would need
the requisite roots of unity and characteristic prime to the group order.

## 1. SI-R1. The upper bound

Flatten $ab$ against $cd$. Over $K((s))$ the image matrix factors through
the $N^2$ input pairs, where $N=2^n$. All its entries are integral at $s=0$
after summation. Its reduction is the $AB$ by $AB$ identity. Its determinant
is therefore a unit and $AB\le N^2$. The individual cuts also give
$A,B\le N$ by the same minor argument. This proves $R_K\le1$.

### Finite non-attainment

For one positive unassisted block the [paper audit](https://github.com/artuskg/serious-integers-public/blob/471f692392e80a5dd5f0b1b2d4cbff85cd45a385/attacks/wave-24/crossed_wires/audit.md?plain=1#L100-L106)
of the Sylvester bound gives a stronger conclusion. The Walsh matrix
$H$ is invertible since $HH^{\mathsf T}=NI$. Over $K((s))$ the four maps
give $I_A\otimes I_B+sE$ after summation, with entries of $E$ in $K[[s]]$.
Thus [Theorem 1.16 and Corollary 1.17(i)](https://github.com/artuskg/serious-integers-public/blob/471f692392e80a5dd5f0b1b2d4cbff85cd45a385/attacks/wave-24/repro/wires/rate.md#every-finite-score-is-strictly-smaller)
give $A+B\le N+1$. Now $4AB\le(A+B)^2$. Since $AB$ is integral and
$N$ is even for $n\ge1$,

$$
 AB\le\left\lfloor\frac{(N+1)^2}{4}\right\rfloor
 =\frac{N(N+2)}4=2^{2n-2}+2^{n-1}<N^2.
$$

Hence $\log_2(AB)/(2n)<1$ at every positive finite copy count. This
strict inequality is a paper corollary. The Lean proof of $R_K=1$ uses
only the weaker flattening bound for its upper estimate.

For $A=B$ we get $A\le N/2=2^{n-1}$, so the overhead $n-\log_2 A$ is
at least one copy. The optimal sides at $n=1,2,3$ are $1,2,4$.
For the first two, take $m=n-1$ and $k=1$ in §2. For the third, project
legs $a,c$ of the rational $5\times4$ degeneration of
[Theorem 1.14(a) and Corollary 1.17(ii)](https://github.com/artuskg/serious-integers-public/blob/471f692392e80a5dd5f0b1b2d4cbff85cd45a385/attacks/wave-24/crossed_wires/audit.md?plain=1#L133)
onto the same four coordinates. This gives $4\times4$ over $\mathbb Q$
and hence over $K$.

The maximum product $M_K(n)$ for general $n$ remains open. Neither
$M_K(n)=\Theta(N^2)$ nor $M_K(n)=o(N^2)$ is known.

## 2. SI-J. Finite jets over the ground field

**Claim.** Let $m,k\ge0$, $n=m+k>0$ and $m<2^k$. There is a block
$A=B=b=2^m$ over $K$. Put $q=b-1$, $L=b+m$ and $r=2^k$.
In particular $m\le q$. We describe the argument of `Jets.blocks`.

### A basis of square-root jets

Work modulo $t^L$. We can choose $a_1,\ldots,a_m$ in $K$ such that the
products

$$
 W_v(t)=\prod_{j:v_j=1}R_j(t),\qquad R_j(0)=1,\qquad
 R_j(t)^2\equiv 1+a_jt\pmod {t^L}
$$

form a basis modulo $t^b$. Use polynomial representatives. The roots exist
by solving successively for each coefficient with leading multiplier $2$.

Start with $1$. Suppose the old products span modulo $t^h$, where $h$
is their number and $2h\le L$. For $0\le j<h$ make linear combinations
$t^j H_j(t)$ congruent to $t^j$ modulo $t^h$, so $H_j(0)=1$.
Dilate the old roots by $t\mapsto zt$ and adjoin $R^2\equiv1+t$.
For $z\ne0$ the doubled span contains
$t^jH_j(zt)$ and $t^jH_j(zt)R(t)$ by scaling the combinations by $z^{-j}$.
The determinant of these columns modulo $t^{2h}$ is polynomial in $z$.
At $z=0$ a dependence would give $P+QR\equiv0$ for polynomials of degree
less than $h$. Then $P^2-(1+t)Q^2$ vanishes modulo $t^{2h}$ and has
degree less than $2h$, so it is zero. The orders at $-1$ have opposite
parity unless both polynomials vanish. Choose a nonzero $z$ off the
finite zero set of the determinant. This proves the induction.

### Extracting one coefficient from three factors

Write $x=(u,g)\in G_m\times G_k$. Choose distinct $z_g\in K$ and inverse
Vandermonde weights $H_{dg}$ satisfying
$\sum_g H_{dg}z_g^e=\delta_{de}$ for $0\le d,e\le m$. This is where
$r>m$ is used. Put
$S_v(u,g)=\chi_v(u)W_v(z_gs)$. For a linear combination $P$ of the
$W_v$, let $\widetilde P$ denote the same combination of signals $S_v$.

There are polynomial weights $\rho_{ug}$, independent of the three indices,
such that

$$
 \sum_{u,g}\rho_{ug}S_i(u,g)S_j(u,g)S_l(u,g)
 \equiv s^m[t^q]\,(W_i W_j W_l)\pmod {s^L}. \tag{1}
$$

Indeed, set $v=i+j+l$ in $G_m$. Each squared factor contributes a linear
polynomial, so $W_i W_j W_l\equiv W_v p$ modulo $t^L$ with $\deg p\le m$.
For each $g$ prescribe the Walsh transform in $u$ by

$$
 \sum_u\chi_v(u)\rho_{ug}\equiv
 W_v(z_gs)^{-1}\sum_{d=0}^m H_{dg}([t^{q-d}]W_v)s^{m-d}
 \pmod {s^L}.
$$

All inverses exist in the jet ring. Invert the transform and choose
polynomial representatives. The left side of (1) now sums the displayed
right side against $W_v(z_gs)p(z_gs)$. Applying the moment equations
term by term to $p$ gives exactly (1), since $q<L$.

### The four maps

Take combinations $P_i\equiv t^{q-i}$ and $Q_h\equiv t^h$ modulo $t^b$,
with $0\le i,h<b$. On $x$ use
$a_{ix}=s^i\widetilde P_i(x)$ and
$c_{hx}=s^{-m-h}\rho_x\widetilde Q_h(x)$.
On $y=(v,w)\in G_m\times G_k$ put

$$
 b_{jy}=\delta_{jv},\qquad
 d_{ly}=\delta_{lv}\,r^{-1}\sum_g\chi_w(g)W_v(z_gs).
$$

Summing over $y$ gives $\delta_{jl}S_j(x)$. Extend (1) by linearity.
For $j=l$ the resulting entry is

$$
 s^{i-h}[t^q]\,(P_iW_jQ_h)+O(s^{L+i-m-h}).
$$

Here and below $O(s^a)$ means divisibility in the formal Laurent series
field by $s^a$ with regular quotient. The error exponent is at least $b-(b-1)=1$.
For $i<h$ the coefficient is zero, for $i=h$ it is $W_j(0)=1$, and
for $i>h$ the shift is positive. This proves the block using four finite
Laurent polynomials.

Take $m=k^2$ for $k\ge5$. The strict inequality $k^2<2^k$ holds at five
and persists since $(1+1/k)^2<2$. The scores $k/(k+1)$ approach one.
Together with §1 this proves **SI-R1** over every characteristic-zero field.

## 3. SI-C. Rectangles from a multiquadratic curve

Here $1\le m\le n$, $b=2^m$, $r=2^{n-m}$ and $N=br$. Define

$$
 e=mb/2,\qquad g=1+(m-3)b/4,\qquad
 A_0=N-e-2g,\qquad A_1=N-e-g.
$$

Each positive $A_i$ gives an $A_i\times b$ block. The first bound comes
from a degree count and the second from choosing an ordinary point for
a linear system. The [formal-series proof](certificates.md) gives another
derivation of $A_1$ and tests two explicit instances.

Use the smooth projective curve with function field
$\mathbb Q(t)(w_1,\ldots,w_m)$, $w_i^2=t+i^2$. The distinct simple zeros
prove independence of the square classes even over algebraically closed
constants. The degree is $b$, with sign group $G_m$. Each finite branch
value $-i^2$ has inertia two. At infinity ratios $w_i/w_1$ are units
with split square roots in the completed base field, and $w_1$ accounts
for ramification two. Thus Riemann–Hurwitz gives
$2g-2=-2b+(m+1)b/2$. Let $I$ be the reduced divisor over infinity,
$E=mI$, and $h_S=\prod_{i\in S}w_i$. Then $\deg E=e$ and each $h_S$
has pole divisor at most $E$.

Over a splitting field $F$ for the chosen fibres, take an unramified point
$O$ and $r$ distinct unramified finite fibres away from $O$, all avoiding
the branch values and infinity. Let $D$ be their sum, so $D\sim2rI$
by the polynomial with these base roots. Set $\kappa=2r-m>0$ when
$A_1>0$. Below $L(T)$ denotes the rational functions with divisor at
least $-T$, together with zero.

1. For $q=N-e-1$ the evaluation $L(E+qO)\to F^N$ over the splitting
   field is injective because the kernel divisor has degree $-1$.
2. For $q=N-e+g-1$, the kernel is isomorphic to $L(qO-\kappa I)$,
   of divisor degree $g-1$. By Riemann–Roch its dimension equals that
   of $L(K_X+\kappa I-qO)$, with $K_X$ a canonical divisor.
   The system $L(K_X+\kappa I)$ has dimension $q$ since
   $L(-\kappa I)=0$. Its first $q$ Taylor coefficients at an ordinary
   point impose $q$ independent conditions. Indeed the Wronskian of
   a basis in a local trivialization is nonzero in characteristic zero.
   To see this, divide by the first nonzero function and expand the
   Wronskian along the constant column. The derivatives of the remaining
   ratios are independent over the constants, since a constant combination
   would contradict the original independence. Induct on the number of
   functions, using that the constants of differentiation in a separating
   parameter on this geometrically integral curve are the ground field.
   Only finitely many points are exceptional. The empty system needs
   no condition. Thus the kernel is zero for general $O$.

We use the standard Riemann–Hurwitz and Riemann–Roch theorems for smooth
projective curves (Hartshorne, *Algebraic Geometry*, IV.2, Corollary 2.4
and IV.1, Theorem 1.3). In genus zero one may simply use linear equivalence
of equal-degree divisors on the split projective line. No coordinate
change combining distinct poles is required.

### From evaluation to a block

Write $z=t-t(O)$. Among $0\le\mu\le q$, keep those for which both $\mu$
and $q-\mu$ occur as exact pole orders at $O$ of functions regular elsewhere.
Order zero is allowed. At most $g$ orders are missing, by the dimension
jumps of $L(jO)$ and Riemann–Roch for large $j$. Reflection therefore
leaves at least $q+1-2g$ labels, giving $A_0$ and $A_1$ respectively.
Select that many in increasing order $\mu_i$, and normalize $F_a$ of
order $a$ to start with $z^{-a}$, taking $F_0=1$.

Injectivity lets us express $[z^{-q}]f$ on $L(E+qO)$ as a linear
combination $\sum_x\lambda_x f(x)$ of node evaluations. For $i\le h$,
$h_S F_{\mu_i}F_{q-\mu_h}$ belongs to this space. Its extracted coefficient
is zero for $i<h$ and $h_S(O)\ne0$ on the diagonal.

Index each node $x=(u,\gamma)$ by its signs and its fibre, using $k=n-m$
bits for the latter. Write $h_S(x)=\chi_S(u)W_S(\gamma)$ for a chosen
positive-sign sheet (a choice of roots, independent of any ordering of
the field). On $y=(v,w)$ take $b_{Sy}=\delta_{Sv}$ and

$$
 d_{Ty}=\frac{\delta_{Tv}}{r h_T(O)}
       \sum_\gamma\chi_w(\gamma)W_T(\gamma).
$$

Walsh inversion produces $\delta_{ST}h_S(x)/h_S(O)$, since the supports
for distinct sign labels are disjoint. For a parameter $v_0$ take

$$
 a_{ix}=v_0^{\mu_i} F_{\mu_i}(x),\qquad
 c_{hx}=v_0^{-\mu_h}\lambda_x F_{q-\mu_h}(x).
$$

The terms $i<h$ vanish identically after summation, the diagonal is one,
and the other terms have positive exponent. There are no additional legs.

### Returning to rational coefficients

Work over $\mathbb Q((s))$. Choose $O$ above $t=s$ and the fibres
$t=(\gamma+1)s$ for integers $1\le\gamma\le r$. Use roots with constant
terms $i$ and their negatives. They split by the binomial series and
the point above the indeterminate $s$ avoids every fixed finite exceptional
set. This explains the general-point argument independently of the
[special choice at zero](certificates.md#3-two-fixed-interpolation-tests).

Replace $v_0$ by $s^H$ with a positive integer $H$ large enough that
each of the finitely many terms with $i>h$ after summation has order at
least one. The exact cancellations and diagonal identities persist.
Choose $D_0\ge0$ bounding the pole orders of all four resulting maps.
Truncate each through exponent $3D_0$. Every changed product contains
an omitted factor of order at least $3D_0+1$ and three factors of order
at least $-D_0$. Thus all coefficients through zero agree. These are
finite rational maps at the **same** $n$. Extend scalars to $K$.

This construction also gives the rate independently. For $m=k^2$,
$n=m+k$, one has $(e+2g)/N=O(k^2/2^k)$ and $b=2^{n-k}$. Hence even
$A_0/N\to1$ and $\log_2(A_0b)/(2n)\to1$.

## 4. SI-P. The conditional price consequence

Suppose a finite real functional $H$ on the nonzero tensors under
consideration is additive on tensor products, nonincreasing under these
four-site degenerations and equal to $5\ln(AB)$ on the target block.
Then $nH(\mathrm{Cl})\ge5\ln(AB)$, so SI-R1 gives
$H(\mathrm{Cl})\ge10\ln2$.

For a cut with one side $U$, let $r_U$ be its matrix rank. The functional
$2\ln r_{ab}+\ln r_{ac}+3\ln r_{ad}$ satisfies the three requirements
by multiplicativity of rank, specialization of minors and block ranks
$(AB,1,AB)$. The cluster ranks are $(4,2,4)$, since the middle flattening
has the binary sign matrix on its support and the other two are signed
permutations. This gives $11\ln2$. Thus the three laws alone do not
force equality. An upper bound or additional plane laws would be needed
for the named price. The price applications 1.7(c) and 1.10(b) are
withheld here.
