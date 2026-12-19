# Collective degree and short windows

Use the [fifteen-slot test](torsion.md#the-grid) at $j=4$.
Two different questions arise. How large must a polynomial be to vanish
on every legal row of every bad set? How many choices does one lose by
avoiding its zeros on rational points? The gap below explains why
a large answer to the first question is compatible with a much smaller
answer to the second.

## SI-15. Collective equations after the pair factors

Let $G$ be the union of legal rows of **all** finite bad sets. For a
set $A$ of rows write $I(A)$ for its rational vanishing ideal and
$d(A)$ for the least maximum individual degree of a nonzero member,
with value $\infty$ if none exists. On each pair of coordinates take
the [following curves](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/grid_price.md#L29-L44), allowing
swaps and independent complements $z\mapsto1-z$.

1. $(u^a,u^b)$ for positive coprime $a,b$ with $a+b\le346$.
2. $(u^a,(u/(2-u))^b)$ for positive $a,b$ with $a+b\le346$ and $b$
   even, without a coprimality restriction.

Let $F$ be the product of their distinct irreducible equations over all
pairs. Put $G^\circ=G\cap\{F\ne0\}$. For the upper bound take as input
the [rational neighbour estimate](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/grid_price.md#L106-L147),
including equality. Each earlier letter costs at most
$R=2+8\cdot18201+16\cdot29756=621706$ choices. Thus $14R=8703884$.

**SI-15 · Proved obstruction.** There is a squarefree product $J$ of
$N$ irreducible equations, each involving all fifteen variables. Put
$G^*=G^\circ\cap\{J\ne0\}$, $D=N12^{14}$ and $P_0=N2^{10}12^4$. Then

$$
 I(G^\circ)=J I(G^*),\qquad d(G^\circ)\ge D+d(G^*),\qquad
 b_4\le d(G^*)+14R+P_0 .
$$

Every nonzero annihilator on $G^\circ$ contains **one monomial**
whose fifteen exponents are all at least $D>10^{105}$. This persists
on arbitrarily high fifteen-point witnesses after any finite further
exclusions by nonzero polynomials on proper subsets of the slots.
In particular a sum of polynomials each missing some slot cannot work.
The upper reduction is **conditional** on the neighbour bound and
the [finite counts](count_slots.expected.txt). It applies to $G^*$
**without** those further exclusions and costs $14R+P_0<10^{98}$.
The residual degree $d(G^*)$ remains open.

### Construction and degree

Following [the construction](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/slots_and_windows.md#L23-L54),
factor $1-T^{12}$ into

$$
 C=(1-T,1+T,1+T+T^2,1-T+T^2,1+T^2,1-T^2+T^4).
$$

These are pairwise coprime, squarefree and equal to one at zero.
For $k\in\mathbb Z^6$ write $f=\prod C_r^{k_r}$ and let $u,v$ be
the numerator and denominator degrees. Thus $u+v$ is the weighted
absolute sum with weights $(1,1,2,2,2,4)$. Require
$f'(0)=-k_1+k_2+k_3-k_4>0$.

Let $c_l$ count ordered lists of seven such vectors with $\sum u=l$,
$\sum v=191-l$ for $0\le l\le95$. Choose two ordered lists independently
with the same $l$. Use $\sigma_i=1$ on the first seven and $-1$ on the
second seven. Choose $L_i(X)=X$ or $1-X$ independently. The equation
is the primitive equation of the image of fourteen independent parameters

$$
 L_i(X_i)=T_i^{-12},\qquad
 Y=\prod_{i=1}^{14} f_i(T_i)^{\sigma_i}. \tag{4}
$$

The combined numerator and denominator degrees are both 191. We claim

$$
 N=2^{14}\sum_{l=0}^{95}c_l^2 .
$$

Over $\mathbb C(X_1,\ldots,X_{14})$ the radicals have degree $12^{14}$
by their independent rotations. Equality of two rotated products forces
each pair of one-variable factors to be proportional. Evaluation at zero
fixes the proportionality constant at one, and the nonzero first derivative
fixes each rotation. The full orbit gives the minimal polynomial in $Y$,
defined over the rational function field over $\mathbb Q$ by symmetry.
After clearing denominators and taking primitive part, Gauss's lemma
gives an absolutely irreducible generator of the kernel. Full orbit size
also gives equality of the image and parameter function fields.

The leading coefficient in $Y$ divides a product of powers of $X_i$ and
$1-X_i$. Indeed poles come only from the inversion and factors of
$1-T_i^{12}=(L_i-1)/L_i$. Thus at every interior prefix the roots are
exactly the branch products in (4), allowing collisions. At a zero of
$L_i$ local continuation cycles the twelve branches nontrivially,
whereas the other orientation gives unramified meromorphic branches.
Consequently equal equations must use equal orientations. With these
fixed, equality of roots again identifies the factors up to rotations.
The ratio of positive derivatives must be a positive real twelfth root
of unity, hence one. Coprimality recovers $k$. This proves distinctness.

The degree in $Y$ is $12^{14}$. In $X_i$ it is
$12^{13}\max(u_i,v_i)$. Indeed, with the other coordinates and $Y$
independent, the other thirteen radicals have degree $12^{13}$. The
remaining rational function then takes a transcendental value. Its
numerator minus an indeterminate times its denominator is irreducible
by coprimality and linearity in the indeterminate. By the symmetry of
the lists the first fourteen degrees of $J$ are equal, each at least
$N12^{13}\cdot191/14>D$.

As one $X_i$ tends to infinity with the others generic, all roots in
$Y$ stay bounded since $T_i$ tends to zero. No coefficient can have
greater degree in that $X_i$ than the leading coefficient in $Y$.
The latter factors into one-variable factors and attains all its top
degrees simultaneously. Multiplying the equations preserves that
monomial. In any monomial order it is the leading monomial of $J$.

### Why these are genuine bad rows

For this argument measure the score in bits and prove it positive.
Use [the parameter boxes](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/slots_and_windows.md#L56-L85)
with $\delta=10^{-7}$ and arbitrarily large integers $m$. Choose each
$p_i$ in a separate disjoint interval of length proportional to $m$,
within the top thousandth of $[m,(1+\delta)m]$ for the first list
and the bottom thousandth for the second. Set $T_i=\pm2^{p_i}$.
Some $u_i+v_i$ in the first list is odd, so a fixed sign choice makes
$Y$ positive for large $m$. The unit absolute leading coefficients give

$$
 \log_2 |Y|\le -(191-2l)\delta m+382\delta m/1000+o(1)<0 .
$$

Write $Y=A/H$ in lowest terms. Then

$$
 12(1+\delta)m<\log_2 H\le191(1+\delta)m+O(1).
$$

Indeed the raw denominator gives at least $191m-O(1)$ bits. Within
a parameter, distinct factors have bounded gcd by Bézout. Across
parameters any common divisor divides $2^{12\gcd(p_i,p_j)}-1$.
The distinct exponents differ by at most $\delta m$. Summing over
numerator-denominator pairs with multiplicities loses at most
$191^2\cdot12\delta m+O(1)$ bits. Thus $Y$ differs from the other
fourteen letters, which themselves have distinct heights $h_i=12p_i$.

Every factor value is odd and congruent to one modulo $2^m$.
After removing the odd gcd we still have $2^m\mid H-A$. Outside 2
the primes of $AH$ already occur in $\prod_i(2^{12p_i}-1)$.
For **any** legal row containing $Y$ the radical therefore costs at most

$$
 1+\sum_{i=1}^{14} h_i+\log_2 H-m .
$$

This charges even the omitted letters. The sum of slot heights is
at least $\sum h_i+\log_2 H-168\delta m$, since each replacement
for an omitted letter loses at most $12\delta m$. The gains are
nonnegative. Hence the score in bits is at least

$$
 \left(1-\frac{359(1+\delta)}{360}
          -\frac{359}{360}168\delta\right)m-O(1)>0 .
$$

Without $Y$, fifteen slots force a repeat. This saves at least $12m$
bits against the distinct heights, whereas the loss is at most
$1+180(1+\delta)m/360$. Thus **all** tests pass, with any permitted
repetitions.

The boxes are Zariski dense together by clearing denominators and
interpolating in each parameter. No nonzero polynomial on a proper
subset of slots is divisible by the full equation. Multiplying a
candidate annihilator by $F$ and all further proper-subset exclusions
therefore forces the equation to divide the candidate itself.
This works at arbitrarily large heights. Unique factorization gives
divisibility by $J$, hence the simultaneous monomial claim by taking
leading terms. Finally $JQ$ vanishes on $G^\circ$ exactly when $Q$
vanishes on $G^*$. This proves the ideal identity and degree bound.

### Avoidance by phases

For an interior prefix let $t_i=L_i(X_i)^{-1/12}>1$ on the positive
branch. For each twelfth root of unity $\zeta$ form the phase

$$
 r_i(\zeta,t)=f_i(\zeta t)/f_i(\bar\zeta t).
$$

A real product requires $\prod r_i(\zeta_i,t_i)^{\sigma_i}=1$.
A constant ratio of two phase functions is one by evaluation at zero.
At most two rotations give an identical phase function, since its
derivative at zero is $f_i'(0)(\zeta-\bar\zeta)$.

Choose the first ten letters so that for **every** admissible initial
list equality of two phase products implies equality of the individual
phase functions. At a new letter a constant ratio uses the induction
hypothesis. Otherwise a nonconstant rational function must take a
prescribed value. Its numerator and denominator have degrees at most
$2(u_i+v_i)\le382$, so the allowance of 764 excluded values suffices.
There are at most 133 preceding ratios per position (one diagonal
and 132 ordered unequal choices) and 132 unequal choices at the new one.

Let $g_0=1$. For $1\le i<7$ count by $g_i$ the oriented lists of length
$i$ with positive derivatives and weight at most $191-(7-i)$.
Set $g_7=2^7\sum c_l$. Dropping the matching condition between lists
gives the [union bounds](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/slots_and_windows.md#L87-L116)

$$
 E_j=764\cdot132\cdot133^{j-1}
      g_{\min(j,7)}g_{\max(0,j-7)},\qquad 1\le j\le10.
$$

The finite calculation gives $\max E_j<P_0$. Choose letters 11–14
without further phase conditions. For each equation fix the last four
rotations. Any two first-ten choices yielding a real product now have
identical individual phase functions, so at most $2^{10}$ choices
remain. All equations together forbid at most $N2^{10}12^4=P_0$
final values, even allowing irrational radicals.

Exclude the $F$ neighbours at every step. If a bad set had more than
$d(G^*)+14R+P_0$ elements with $d(G^*)$ finite, every prefix would
have more than $d(G^*)$ successors. All leaves are injective legal
rows in $G^*$. Backward univariate interpolation in successive
coordinates contradicts a nonzero annihilator of that cap.

### Exact arithmetic

For a signed exponent of weight $w$ and derivative coefficient $s$ use

$$
 \frac{1-x^w y^w}{(1-x^w t^s)(1-y^w t^{-s})}.
$$

The [checker](count_slots.py) tracks total weight and packs the positive
weight in 256-bit digits. The first four factors have derivative
coefficients $-1,1,1,-1$. Retain positive derivative sums, then include
the two zero-derivative factors. Powers through seven give the lists.
The number of signed tuples of length 42 and absolute sum at most 191
is bounded by $2^{42}\binom{233}{42}<2^{256}$, so coefficient packing
has no carries. Replacing $f(T)$ by $1/f(-T)$ swaps numerator and
denominator weights and preserves the derivative. The program checks
this symmetry and the [exact totals](count_slots.expected.txt), including

$$
 D=6^{10}P_0>10^{105},\qquad
 \max E_j<P_0,\qquad 14R+P_0<10^{98}.
$$

## SI-W. Short windows

**Conditional on (2) and (3) of the [torsion note](torsion.md).**
This second argument uses neither the neighbour bound nor the
collective degree calculation. Set $n_0=2^{20}$, $X=2^n$ for integral
$n\ge n_0$. Let $W$ be the supremum of bad cardinalities with both
of the following restrictions, over all such $n$ and placements.

1. The denominators lie in $[X,2X)$ and their spread is at most
   $(n+1)X^{119/120}$.
2. All points lie in one half of $(0,1)$, with extremes $m,M$ satisfying
   $M-m\le2^{21}X^{-3/40}m(1-M)$.

Let $d^W$ be the collective least maximum individual degree for
**injective** fifteen-rows from these windows. Then $W\le b_4$ and
$W\le d^W+14$. For the latter, choose letters successively in a window
larger than $d^W+14$, excluding earlier choices. Backward interpolation
again contradicts the degree cap. Neither inequality reverses by
this argument.

**The sufficient inequality $W\le c(8,3)$ is unproved.** Under that hypothesis
both $h_5\le c(15,2)\Delta^{1/3}$ for quadratic fields and
$h_2\le c(8,3)\Delta^{1/4}$ for cubic fields follow. The alternative
sufficient cap $d^W\le c(8,3)-14$ is likewise **unproved**.

### Cover and cost

Follow [the window argument](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/slots_and_windows.md#L118-L165).
Use the same selected set throughout for each field. For quadratics
take $H_0=4\Delta^{5/2}$, $\kappa=53/240$, $R_i/H_i\le4$.
For cubics take $H_0=36\Delta^3$, $\kappa=9/40$, $R_i/H_i\le9/4$.
Here $R_i$ denotes the exterior radical in (1), distinct from the
neighbour count $R$ above.

Denominators below $2^{n_0}$ contribute at most $L_0=2^{2n_0}$
distinct points by summing $H-1$. When the larger range is nonempty,
$\Delta^3\ge2^{n_0}/36$, so $K=2^{-20}\Delta^\kappa\ge1$.
In either case $X^{3/40}\le H_0^{3/40}<2^{21}K$, using
$3/16\le53/240$ for quadratics. Thus bins of fineness $K$ satisfy
the required relative spread. Substitution into (1) at $j=4$ leaves
the respective lower bounds

$$
 -100\log2-(30+1/12)\log2-\log6,\qquad
 -100\log2-\log6-15\log(9/4)-(\log36)/24 .
$$

Both exceed $-320$, so every subcell remains bad.

Divide $[X,2X)$ into $\lceil X^{1/120}/(n+1)\rceil$ equal half-open
pieces. Intersect with the relative bins for height at most $2X$,
split at $1/2$. Since $n+1\le2^{n/120}$ at $n_0$ and the right side
grows faster thereafter, the ceiling costs at most twice its argument.
There are at most $2+2(2K+1)n\log2\le8K(n+1)$ relative bins.
Each intersection contains at most $W$ points. The total number of
intersections across the large range is at most

$$
 16K\sum_{n_0\le n,\ 2^n\le H_0}2^{n/120}
 \le 2880K H_0^{1/120}
 \le (5760/2^{20})\Delta^\nu < \Delta^\nu/128 .
$$

Here $(1-2^{-1/120})^{-1}<180$ follows from $(180/179)^{120}<2$,
and $36^{1/120}<2$. The exponents are $29/120$ for quadratics
and $1/4$ for cubics. The count is zero if the large range is empty.

Finally (2) and (3) give respectively

$$
 h_5\le 1+2L_0+(W/64)\Delta^{29/120},\qquad
 h_2\le 2+3L_0+(3W/128)\Delta^{1/4}.
$$

Since $c(15,2)>c(8,3)>16L_0$ and $\Delta\ge1$, the proposed bound
on $W$ would suffice. This route bypasses an upper estimate for the
unrestricted grid. It establishes neither numerical price on $b_4$.
