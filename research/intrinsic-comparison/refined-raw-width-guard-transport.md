# The raw cubic width guard through two actual refinements

The [raw cubic guard](raw-and-repaired-width-norm-guards.md)
recovers the lost cubic coefficient on a fixed chart. On the
actual adjacent triadic refinements at 2, the guard alone is not
a transported scalar. One extra additive read closes the pair
of one-step observations, and the same coordinate change must
be undone in a determinant norm to the previous marked chart.

## Actual centered coordinate change

Use the [named root refinement](higher-foreign-orbit-adams-return.md)
from order 3 to order 9 to order 27 and its corresponding opposite
ring pullbacks. The actual factors at the three levels have
exponent pairs $(9,3),(27,9),(81,27)$, with $T_j\mapsto T_{j+1}^3$
and the original Hensel centers. On either named branch the two
centered cubic pullbacks have coefficients $(3,1,1)$ for
$U',U'^2,U'^3$ modulo 4. Their direct ninth-power composite has
coefficients $(1,0,0)$ in the same precision, after the correct
coefficient inclusions. This is a statement about centered raw
jets, not an identity on the coefficient fields or the primitive
root marks. For instance the successive centers are
$59,35,27,3$ modulo 64, in order of exponents $3,9,27,81$.

Write the normalized raw unit as $1+bU+cU^2+dU^3$, with
$$
 h=d-bc+b^3/3,\qquad \Gamma=2c-b^2,\qquad A=b-\Gamma.
$$
Both $h$ and $A$ are additive on the normalized unit group:
the quadratic mixed term in $2c-b^2$ cancels on multiplication.
Direct substitution in the centered cube gives
$$
 (b,\Gamma,h)\longmapsto(-b,\Gamma+2b,A-h),\qquad A\longmapsto A.
$$
Thus the two observed cubic values are equivalent to $(h,A)$.
The repaired upper image already carries $b$ and $\Gamma$,
so in its presence no new shear guard beyond $h$ is needed.
If only $b$ is kept, the conditional size of the extra shear
read is $|2E|$, since it reads exactly $2c$. This does not
recover $c$ modulo the old invisible quadratic directions.

On a single local named coefficient ring $E$, or the linked
signs over it, the image of $A$ is precisely the inverse image
of the absolute-trace-zero additive subgroup in the closed
residue field. Indeed its residue is $b+b^2$, hence
Artin–Schreier. On the nilpotent part of the full mod-2 local
algebra, $1+F$ with $F(b)=b^2$ is invertible by its finite
geometric series. In the mod-4 signs every lift of a represented
common value can be attained by changing $b$ by the required
even element; in linked signs the two even elements can be
adjusted separately. In either case these changes shift $A$
by exactly the chosen even element. So the attainable $A$'s
form an index-two subgroup of $E$. Independence of the cubic
factor gives the sharp standalone joint image size $|E|^2/2$.
On a disconnected product the closed test is applied separately
to each component.

There is no uniform **same-recipe additive** correction
$h+g(b,c)$ transforming as $-1$ times itself on every cube edge.
In the mod-4 lower unit group the element $(1,0)$ is sent to
$(-1,1)$, its inverse; any additive correction sums to zero there,
but $A=2$. In the common mod-2 chart take $(\zeta,0)$.
Its cube image minus itself in the lower unit group is
$(0,\zeta)=2(\zeta^2,0)$, killed by any additive correction into
characteristic two, but $A=1$.
This does not rule out a reference level: with a specified
old chart, subtract $A$ at every other level, and the corrected
coordinate multiplies by $-1$ on each cube edge. That is a coherent
*anchored* convention, not a stage-blind identity.

## Norm along a marked edge

Factor an adjacent pullback as its centered coordinate change
over the parent coefficient ring followed by the named coefficient
extension. The determinant norm along the actual marked edge
is therefore the coefficient norm in the new coordinate
followed by the inverse coordinate change. Applying the additive
guards to products of conjugates, its pair is
$$
 (\operatorname{Tr}A-\operatorname{Tr}h,\operatorname{Tr}A).
$$
Two successive norms give ordinary total trace on both guards:
the two involutions cancel. Under the original fixed
$\mathbb F_4$ base the adjacent coefficient degrees are 3 and
3; under the fixed $\mathbb F_{64}$ choice on a named descendant
they are 1 and 3. If comparing both norms all the way to a fixed
bottom field, extending a parent element multiplies its old
trace by the extra degree (or raises its old unit norm to that
power). One must not replace the field trace by the neighboring
trace or omit the centered inverse.

Trace maps the index-two $A$ group onto its parent: closed
absolute trace composes, and the included parent group splits
after division by the odd coefficient degree. Its kernel is
exactly the coefficient trace-zero lane, which is already in
the $A$ group. Thus above a fixed normalized marked norm pair
there are $(|E_{\rm child}|/|E_{\rm parent}|)^2$ possible
transported guard pairs. Pure relative deck differences detect
this fibre exactly, by the odd-degree trace-zero inverse of
CP-371, with no closed label on these additive guards.
This is recovery of the **pair**, not recovery of a hidden
raw quadratic coefficient: e.g. in characteristic two,
$1+\xi U^2$ on a degree-three branch can have norm one and
vanishing pair while remaining nontrivial.

There is a physical sign control before the relative return.
On both actual mod-4 signs take the initially linked units
$1+x_sU-x_s^3U^3/3$ with $x_s=t_s\xi$ on the order-nine cubic over the original base.
Their coefficient norms are exactly one, also after
one-sided physical transport: the three conjugate linear
coefficients have zero first and second elementary sums and
their cubic product cancels the cubic guard term.
Initially the cubic read $h$ is zero on both signs. The
one-sided sign change has nonzero difference in $A$ on the
full common ring, $(\bar i-1)t\xi$ up to order of subtraction.
Here $\bar i$ is reduction in the *nonreduced* common ring:
its closed reduction is 1. The outgoing cube to the order-27
chart exposes the difference in $h$. Separately, the two-edge
calculation above shows that the cubic coordinate is restored
under two successive centered substitutions. Neither comparison is the physical relative return
$A_4$ or $A_{64}$ and imposes no claim about a full raw
endomorphism after that return.

The [exact checker](../../computations/check_refined_width_guard_transport.py)
verifies both marked branches, the coefficients, norm pair
and the nonreduced physical controls.

**Additional Lean check.** The [Lean scalar guard certificate](../../computations/formal/cp372/RawCubicGuard.lean) checks addition and centered cube transport over a commutative ring with $4=0$. It makes no claim about the full physical return or the marked determinant norm.
