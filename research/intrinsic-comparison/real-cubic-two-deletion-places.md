# A real cubic comparison with two active deletion places

On the same primitive row as the [real quadratic comparison](real-quadratic-joint-overflow.md),
work in the cubic field \(K=\mathbf Q(\theta)\) with
\(\theta=2\cos(2\pi/7)\). Its polynomial \(t^3+t^2-2t-1\) is
irreducible by the rational root test and has discriminant \(49\).
An index of \(7\) would give field discriminant \(1\), excluded by
Minkowski's bound. Thus \(O_K=\mathbf Z[\theta]\), with three real
places and embedding lattice covolume \(7\).

Put \(b=u+1,\ c=2u+1,\ D=ubc\). Use
\(x=(c,-2ub,uc,-b)\) and its measured tail \(y=(-2ub,uc,-b)\).
The factors \(u,b,c\) are pairwise coprime, and the tail is primitive
since \(uc\equiv1\bmod b\). The pair sums, up to sign, are
\(1-2u^2,bc,u\). Excluding \(u=0,-1\), no proper zero sum is possible:
neither \(-1/2\) nor a root of \(2u^2=1\) is an algebraic integer.

## A sharp real deletion bound

Let \(v\ge2\) be the long embedding and \(t_1,t_2\) lie in
\((1/4,2/3)\). Set \(H(v)=2v(v+1)\), \(C(t)=1+2t\), and
\(B(t)=(1+t)\max(1,2t)\). The full and tail heights are
\[
 e^{3h}=H(v)C(t_1)C(t_2),\qquad e^{3h_y}=H(v)B(t_1)B(t_2),
 \qquad h-h_y=\tfrac13\sum_{j=1}^2\log(C(t_j)/B(t_j)).
\]
There are no finite contributions to these heights, by primitivity.

On the entire real line the deleted term is strictly largest only in
\((0,1/\sqrt2)\) or \((-1,-1/\sqrt2)\). Indeed compare \(|1+2t|\)
with \(|t(1+2t)|,\,2|t(t+1)|,\,|1+t|\) in each sign interval.
On the positive winning interval the tail changes from \(1+t\) to
\(2t(1+t)\) at \(1/2\). On the negative interval put \(w=-t\);
the tail changes from \(w(2w-1)\) to \(2w(1-w)\) as \(w\) decreases
through \(3/4\). The ratio of the deleted term to the tail increases
up to and then decreases away from its peak on each interval (equivalently,
use \(1/w\) for the branch with tail \(w(2w-1)\)). Its peak is
\(4/3\), precisely at \(t=1/2,-3/4\).
Three winning places would give \(0<|Nu|<1\). No peak itself is
attainable because the rational peak values are not algebraic integers.
Consequently \(h-h_y<(2/3)\log(4/3)\) on the nondegenerate cubic
fibre. The count below reaches this supremum with both short places
near \(1/2\), even from opposite sides, in a fixed compatible cylinder
with square overflow in all three factors.

## The exact optimized source test

Write \(\omega_{\mathfrak p}=(\log N\mathfrak p)/3\),
\(s_{\mathfrak p}=v_{\mathfrak p}(2)+2v_{\mathfrak p}(D)\), and
\(R_{\rm clip}=\sum\min(3,s_{\mathfrak p})\omega_{\mathfrak p}\).
The [four-form calculation](real-quadratic-all-frame-proximity.md#optimize-the-actual-frames)
applies in field-degree normalization to this same row. The three
retained linear forms are a unit-determinant frame for any choice of
omission. Real optimization uses the full maximum to select which
form is omitted but keeps \(y\) as the numerator. The product formula
and independent finite choices give the exact identity
\[
 M_F:=\max_{T,F}(\Lambda(T,F)-3\sum_{\mathfrak p\in T}\omega_{\mathfrak p})
       =3h_y+h-R_{\rm clip}=4h_y+(h-h_y)-R_{\rm clip}.
\]
An optimizing finite set includes \(s_{\mathfrak p}>3\) and may include
ties. The [pinned condition 260](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L55-L66)
uses \(n=d=3\) here and \(t\) supplied. Its separate
[height gate](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L11-L16)
is \(h_y>A(1+\log49)\), since the list of forms has height zero.
After this gate the requested comparison is
\(R_{\rm clip}\ge h-h_y/(t+1)\). No condition-255 threshold enters.

## Two independently placed short coordinates

Let \(v\in[X,2X]\), \(t_i\in I_i\subset(1/4,2/3)\), where the
intervals lie in a fixed compact subset of that open interval.
Put \(B_0=|I_1||I_2|\) and \(V=XB_0\). For any ideal \(J'\) of norm
\(Q'\), every coset has
\[
     \frac{V}{7Q'}+O_K\bigl((V/Q')^{2/3}+1\bigr)
\]
points in the box. Scale diagonally by determinant one to a cube of
side \(V^{1/3}\). Every nonzero vector of the scaled ideal lattice
still has coordinate product of absolute value at least \(Q'\), so
its first successive minimum is \(\gg (Q')^{1/3}\); Minkowski's
second theorem at covolume \(7Q'\) bounds the third by
\(O((Q')^{1/3})\). Three such independent vectors give a bounded-index
sublattice with a fundamental parallelepiped of diameter
\(O((Q')^{1/3})\). Counting in its finitely many translates by a cube
boundary layer gives the stated uniform bound, including for shrinking
short intervals.

Choose three distinct odd prime ideals \(\lambda_i\), one for each
\(f_i=u,b,c\), with norm \(q_i\). Put \(N_i=q_i^{j_i}\) and prescribe
exact orders \(j_i\ge2\) by choosing one class modulo
\(\lambda_i^{j_i+1}\) for each factor. At the inert dyadic ideal impose
\(u\equiv2\bmod4\); its norm is eight and \(s_{(2)}=3\). All conditions
fit in one CRT cylinder with norm \(Q_J\asymp\prod_iN_i\).
At every other odd prime ideal \(\mathfrak p\), including ramified
ones, the three linear factors give distinct prohibited classes
modulo \(\mathfrak p^2\). For a fixed finite set of such primes, the
coset count gives the relative product of \(1-3/(N\mathfrak p)^2\)
as \(G=V/Q_J\to\infty\).

For the remaining primes, put \(q=N\mathfrak p>Y\). If
\(\mathfrak p^2\mid f_i(u)\), then \(q^2N_i\ll X\) by the factor
norm. Two points from the same refined coset have first
embeddings separated by at least \(Q_Jq^2/B_0\), by the norm of
their difference. Thus the tail size is at most a constant times
\[
   G\sum_{q>Y}q^{-2}+
     \sum_i\frac{\sqrt{X/N_i}}{\log(2+X/N_i)} .
\]
The second term uses the elementary prime counting upper bound
and at most three prime ideals above a rational prime. The Euler
product is positive. We obtain its relative density when \(G\to\infty\)
and \(Q_J/[B_0\sqrt{XN_{\min}}\log(2+X/N_{\min})]\to0\)
in the ranges below; equivalently the three individual tail count
terms must be \(o(G)\). In particular if \(N_i\asymp X^\beta\) and
\(B_0\asymp X^{-\eta}\), then \(\eta+(5/2)\beta<1/2\) suffices.
Both intervals can have width \(X^{-1/10}\) at \(\beta=1/10\).
Centering both at \(1/2\) (or taking a short interval on each side)
then gives loss within \(O(X^{-1/10})\) of the sharp supremum.
For fixed widths we may also use
\(N_i\asymp X^{1/5}(\log X)^\gamma,\ \gamma<2/5\). At
\(\gamma=2/5\), round orders down from a sufficiently small fixed
multiple \(c_0\) of that target. The last tail term divided by \(G\) is
\(O(c_0^{5/2})\); first choose \(c_0\) small and then the fixed \(Y\)
large. This yields a positive lower proportion, not a density
asymptotic at the endpoint.

## Clip and source inequality on the moving family

On the sieve survivors,
\[
   e^{3R_{\rm clip}}=8|ND|^2/\prod_i q_i^{\,2j_i-3}.
\]
In the fixed-width logarithmic range above,
\(h_y=(2/3)\log X+O(1)\), \(\log|ND|=3\log X+O(1)\), and
\[
   R_{\rm clip}=\tfrac{12}{5}h_y-2\gamma\log h_y+O(1),\qquad
   M_F=\tfrac85h_y+2\gamma\log h_y+O(1).
\]
The logarithmic coefficient at the endpoint is \(4/5\).
In particular \(M_F<2h_y\) for sufficiently large points in these
families, by an independent calculation. Every fixed supplied
height gate eventually passes. Neither optimality of the sieve
range nor a general source theorem is claimed.

For a finite exact fixture take
\(u=259534834+727200444\theta+323634644\theta^2\).
The three primes over \(13\) with \(\theta\bmod13=7,8,10\)
have exact order two on \(u,b,c\), respectively. The other odd primes
are squarefree. The short coordinates lie in \((.417,.419)\)
and \((.586,.588)\), so distinct tail coordinates win while the
deleted coordinate beats both. The cap is \(e^{3R_{\rm clip}}=8|ND|^2/13^3\).
For this fixture the [exact checker](../../computations/check_real_cubic_two_deletion_places.py)
tests the valuations, real branch and source comparison by rational
bounds. It proves \(23h_y/20<M_F<6h_y/5\) and checks that this fixture
passes the strict gate exactly for supplied nonnegative integer \(A\le3\).
No estimate of the unspecified source constant is assumed.
