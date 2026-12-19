# The same-fibre height and cap after number-field change

The [rational same-fibre calculation](many-term-same-fibre-height-and-overflow.md)
uses the pinned condition-255 simplex. Over every number field, even
allowing all field-linear annihilators, its shortest relation on the
chosen tail has exactly the same absolute height. The capped radical
does change; its exact losses are controlled by ramification. The
sharp root-discriminant bound already occurs on the positive-density
subclasses of the rational comparison.

## The shortest relation does not get shorter

Keep $Q>1$, $a=u\ge1$, $g=(a+1,Q-1)$,
$b=(a+1)/g,c=(Qa+1)/g$, and the primitive tail
$y=(-Qab,ac,-b)$. Its absolute height in every number field is
$\log(Qab)$. Its covector kernel over any number field $K$ has the
basis
$$
 v=(a,a+1,a),\qquad w=(c,Qb,0),\qquad v\times w=y .
$$
Since $y$ is primitive, at each finite place at least one of the
two-by-two minors has absolute value one. Therefore the sup norm
of $z=t v+s w$ there is exactly $\max(|t|,|s|)$: integrality gives
one inequality, and the inverse of that minor gives the other.
The product formula applies with the same absolute normalization
as the source height (the usual infinite multiplicities and
division by $[K:\mathbb Q]$).

If $g=Q-1\ge2$, use $v-w=(-b,-b,a)$ instead of $v$.
Normalizing $t=1$ when $t\ne0$ exposes $a$ in the last row
at every infinite embedding and yields height at least $\log a$.
When $t=0$, $w$ has height $\log(Qb)\ge\log a$.
The rational witness $v-w$ gives equality.
If $g=1$, the second coordinate is $(a+1)(t+Qs)$.
If $t+Qs\ne0$, its normalization gives $h(z)\ge\log(a+1)$.
Otherwise the vector is a multiple of $(1,0,-Qa)$, again no
shorter. The rational witness $v$ attains $\log(a+1)$.

For $1<g<Q-1$, put $r=|s/t|$ at an infinite place where $t\ne0$.
The third row gives $\|z\|\ge(a+1)|s|$ if
$r\le a/(a+1)$, and the second row gives it if
$r\ge g/(Q-g)$, by the reverse triangle inequality.
The two ranges cover whenever $a(Q-2g)\ge g$. Then the finite
isometry and product formula give $h(z)\ge\log(a+1)$ if $s\ne0$;
if $s=0$, the rational direction $v$ attains that height.
Because $g\mid Q-1$ is a proper divisor and $g\mid a+1$, the
sole exception shape is $Q=2g+1,a=g-1$.

For that shape and $a\ge2$, put $B=a/g$ and $Z=t/s+1$ when
$s\ne0$. The normalized first and third rows (divide by $gs$)
are $1+BZ$ and $B(Z-1)$. Their squared absolute values have
weighted mean $B+B^2|Z|^2\ge |Z|$, using weights
$B/(1+B),1/(1+B)$ and $4B^3\ge1$. Thus
$\|z\|\ge g\sqrt{|s(t+s)|}$ at infinity.
In the tiny case $(Q,g,a)=(5,2,1)$ put $Z=t/s+2$;
the corresponding normalized second and third rows are
$Z+1/2,(Z-2)/2$, with mean squares $(5/8)(1+|Z|^2)\ge |Z|$.
This gives $2\sqrt{|s(t+2s)|}$. These inequalities hold
for real and complex embeddings. At finite places the isometry
bounds each of the integral linear factors by $\|z\|$. Applying
the product formula proves the desired bound in both cases.
If the auxiliary product is zero, the direction is rational:
$s=0$ gives $v$, and $t=-s$ or $t=-2s$ in the respective cases
gives a vector of height at least $\log g$. So the minimum is
exactly $\log a$ in the first case above, and $\log(a+1)$
elsewhere, without a field-dependent Northcott cutoff.

## Exact cap guard and sharpness

Write $d=[K:\mathbb Q]$ and $S_\ell=v_\ell(Q)+2v_\ell(abc)$
on the primitive tuple. The place $\mathfrak q$ above $\ell$
has total marked order $e_{\mathfrak q}S_\ell$, so the absolute
weight on $\log\ell$ is
$$
 \theta_\ell(S)=d^{-1}\sum_{\mathfrak q\mid\ell}
           f_{\mathfrak q}\min(3,e_{\mathfrak q}S).
$$
Hence $0\le R_{\mathbb Q}-R_K\le (3/d)\log|\mathrm{disc}\,K|$.
Indeed each branch loss is bounded by $3f(e-1)/d$, and
the local different exponent is at least $e-1$. The same
argument in a tower gives $3$ times the difference of the
log root discriminants, using the relative discriminant formula.
For a [proof of the different bound](https://kconrad.math.uconn.edu/blurbs/gradnumthy/different.pdf#page=12),
see Theorem 4.13 there. The bound is sharp within the admitted
CP-370 family: at $p=5,Q=6,k=2$ the marked sum is 4, and in
$\mathbb Q(\sqrt5)$ the exact normalized loss is
$\frac32\log5$, with no other ramified prime. Continuing to
$\mathbb Q(\zeta_5)$ gives weights $3,3/2,3/4$ at 5 and equality
in the bound at both tower steps.

On a fixed positive-density progression of CP-370, further refine
at the finitely many ramified primes to fix their exact orders at
an admitted point. This does not force any new square, so the
same sieve gives positive density and the exact cap loss is a
constant. The original positive limit for
$\exp(R_{\mathbb Q})/\exp(3h)$ is multiplied by
$\prod_{\ell\text{ ramified}}\ell^{\theta_\ell(S_\ell)-\min(3,S_\ell)}$.
Both pinned condition-255 height gates are eventually satisfied
on the same tail, using the exact annihilator height and the
source's discriminant cutoff. At the selected prime, the three
exact baseline orders $e_{\mathfrak q}k$ still exist, but the
caps for $k=1$ and $2$ coalesce on ramified branches. The
normalized distinction between those states is exactly
$d^{-1}\sum_{e_{\mathfrak q}=1}f_{\mathfrak q}\log p$. More generally,
at ramified primes not dividing $pQ$, the sum $S_\ell$ is $2$ or
$0$ depending on whether $\ell$ divides the squarefree part.
The state $2$ is forced at 3 if $3\nmid pQ$, since the three
linear root classes exhaust its residues. For every other such
ramified prime, any choice of occurrence or nonoccurrence can
be made: take a lift of one root with exact order one, or a
nonroot mod $\ell$, respectively. Both choices leave a
positive-density sieve progression. Thus all the corresponding
finite subset sums of losses are attained as constant corrections
on positive-density subfamilies. The discriminant bound above is
uniform; the subset-sum formula gives the sharp asymptotic loss
for a specified field and original progression.
No general assertion of condition 255 or many-term abc follows.

The [exact checker](../../computations/check_number_field_height_guard.py)
verifies the saturated basis, rational sharp witnesses, exceptional
archimedean certificates and normalized cap and tower data.

**Additional Lean check.** The [Lean complex certificate](../../computations/formal/cp371/ExceptionalArchBounds.lean) checks the two exceptional local norm estimates. The global product formula and discriminant comparison remain written proofs.
