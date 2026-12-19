# A genuinely Gaussian capped-height fibre

The [rational same-fibre result](many-term-same-fibre-height-and-overflow.md)
and [its field extension](height-and-cap-after-number-field-change.md)
started with rational projective points. Here the same literal
four-term simplex has genuinely nonrational parameters in $\mathbb Q(i)$.
On positive-density Gaussian progressions the exact projective
height, shortest relation and capped finite term can all be computed.
The two primes above 5 have different marked states when $k=1,2$.
None of the points in this family is obtained by base-changing a rational point.

## The same prescribed tail and both exact heights

For $u=m+ni$ with $m,n\ge1$, write $b=u+1$, $c=2u+1$, $D=ubc$.
Use
$$
 x=(c,-2ub,uc,-b),\qquad y=(-2ub,uc,-b).
$$
The sum is zero. Its proper pair sums are the nonzero values
$\pm u,\pm bc,\pm(1-2u^2)$, proving nondegeneracy. The three
factors $u,b,c$ are pairwise coprime in $\mathbb Z[i]$, and $c$
is coprime to 2. In particular $uc\equiv1\pmod b$, so the tail and
full vector are primitive at every finite place. Their two pair
products are $(-2D,-D)$; the complete projective output is fixed
at $(2:1)$, while $x_2/x_0=u$ is nonreal (using zero-based indices).
At the complex place $H=2|u||b|$ is the maximum: in particular
$|2b|^2-|c|^2=4m+3>0$. The tail retains this maximum. Hence
$h(x)=h(y)=\log H$ in the source normalization.

The kernel basis $v=(u,b,u)$, $w=(1,0,-2u)$ satisfies
$v\times w=y$. Each finite place has a unit maximal minor and
therefore the norm of $tv+sw$ there is exactly $\max(|t|,|s|)$.
For $t\ne0$ normalize it to 1: the middle row has modulus $|b|$
at each infinite embedding. For $t=0$ the projective height is
$\log(2|u|)\ge\log|b|$. The vector $v$ attains $\log|b|$.
This also holds over every number field containing the Gaussian
field; it uses the actual primitive kernel, not a rational
approximation to $u$. On the Gaussian [pinned condition-255
simplex](https://raw.githubusercontent.com/AndrewVSutherland/alpoge-anon-claude/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean)
the list height of the coordinate forms and their sum is zero.
The two strict tests hold exactly when the shortest relation
height $\log|b|$ exceeds the supplied threshold
$A(3,4,2,t)(1+\log4)$, since $H\ge|b|$. The finite terms below
use actual Gaussian prime-ideal orders and weights $\log N\mathfrak p/2$.

## Exact cap on positive-density branches

At $w=(1+i)$ prescribe $u\equiv i\pmod{w^2}$ so $v_w(D)=1$.
At the conjugate prime $\bar\pi=(2-i)$ prescribe $u\equiv1$,
while at $\pi=(2+i)$ choose $u\equiv1\pmod\pi$ for $k=0$,
or $u\equiv\pi^k\pmod{\pi^{k+1}}$ for $k=1,2$ (using the
displayed generator). These give $v_\pi(D)=k$ and
$v_{\bar\pi}(D)=0$, keeping the same full folded point.
The clipped exponents at $\pi$ are $0,2,3$ and at $\bar\pi$
remain zero. This split marking cannot occur after merely
extending the valuations of a rational point.

Require $D$ squarefree away from $\pi$. At any prime ideal
$\mathfrak p\nmid w\pi\bar\pi$, there are exactly three excluded
classes modulo $\mathfrak p^2$ from the three distinct roots of
the linear factors. In expanding homothetic first-quadrant Gaussian boxes, or either
of their two open triangular halves, the relative density in the
Gaussian lattice is
$$
  \frac1{100\cdot5^k}
  \prod_{\mathfrak p\nmid w\pi\bar\pi}
      \left(1-\frac3{(N\mathfrak p)^2}\right)>0.
$$
Finite-prime density follows by CRT and lattice counting. For
the tail in a box of side $X$, any prime square dividing a
nonzero linear factor has $q=N\mathfrak p\ll X$. Each coset
of its square ideal has lattice spacing $q$, so the number
of points is $O(X^2/q^2+X/q+1)$. There are $O(Y)$ ideals of
norm at most $Y$, by the PID and the Gaussian lattice count.
Thus the tail beyond $Y$ is $O(X^2/Y+X\log X+X)$, and
taking the limits proves the infinite product. This argument
does not transfer the one-dimensional rational sieve bound to
Gaussian ideals.

The sum of marked orders at a prime ideal is
$v_{\mathfrak p}(2)+2v_{\mathfrak p}(D)$. Put $d_k=(2k-3)_+$.
The overflow ideal is $w\pi^{d_k}$ on the admitted branches.
Since the absolute product of the four coordinates is $2|D|^2$,
$$
 \frac{\exp R_{\rm clip}}{H^3}
    =\frac{1}{\sqrt{2\cdot5^{d_k}}}
          \left|1+\frac{1}{4u(u+1)}\right|.
$$
The equality follows from $c^2=4ub+1$. The modulus factor
tends to one with error $O(|u|^{-2})$. It is at least one exactly
on the lower wedge $n\le m$ of these integer points: the sign
of its square minus one is the sign of
$8\Re(u(u+1))+1$. Thus the sharp common additive guard on the
lower wedge is $R_{\rm clip}\ge3h-\tfrac12\log10$, attained
asymptotically on the positive-density $k=2$ branch. On the other
wedge the same asymptotic guard is not a finite all-point constant;
adding $1/H$ to the loss suffices by the elementary modulus
bound. These are exact comparisons on this fibre, not a general
proof of the source condition.

## Why finite observations still cannot certify the bound

In a finite observation cylinder through any admitted $u_0$,
prescribe sufficiently deep Gaussian congruences to retain each
exact observed valuation and each prescribed unit digit.
Polynomial coordinates make this possible and the product point
is still $(2:1)$. The same squarefree sieve retains positive density
of good points in every such refinement. Conversely at a new
prime ideal $\lambda$ choose $u\equiv\lambda^j\pmod{\lambda^{j+1}}$
using a generator. CRT still permits arbitrarily large points
in the lower wedge, hence both height tests pass. The unobserved
overflow is at least $(2j-3)\log N\lambda/2$, so $3h-R_{\rm clip}$
is unbounded in that same finite cylinder. This does not claim
equality of the unobserved marks or contradict the lower
coefficient in condition 255.

The [Gaussian integer checker](../../computations/check_gaussian_same_fibre_height.py)
uses exact complex/integer arithmetic for saturation, heights,
prime masks and the cap identity on the three branches.

**Lean verification.** [The algebraic and complex-height
certificate](../../computations/formal/cp372/GaussianSameFibre.lean)
checks the primitive minor, kernel reconstruction, the full
four-row complex maximum and the wedge identity. It does not
formalize the ideal sieve or the condition-255 comparison.
