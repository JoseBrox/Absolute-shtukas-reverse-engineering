# A moving real quadratic strip with overflow on all three factors

This extends the [real quadratic two-place comparison](real-quadratic-all-frame-proximity.md)
beyond the case of one whole squarefree leg. We use its actual tail and
actual finite set optimization, not a radical inequality in a surrogate
height. No general source inequality is invoked.

In \(O=\mathbf Z[\sqrt2]\), write the embeddings of \(u\) as \(v,\tau\),
and put \(b=u+1,c=2u+1,D=ubc\). Keep the original row
\((c,-2ub,uc,-b)\) and the tail formed by deleting its first term.
The three factors are pairwise coprime. The tail is primitive, because
common divisors would divide \(b\) but \(uc\equiv1\pmod b\);
nondegeneracy follows from the pair sums in the original comparison.
Fix a closed nondegenerate interval \(I\subset(1/4,2/3)\) and
\(v\in[X,2X]\). Write \(h_y,h\) for the corresponding tail and full
heights and \(\Delta=h-h_y\). The exact formulas of the old comparison
give \(h_y=\log X+O_I(1)\), \(\Delta=O_I(1)\) and
\[
  M_F:=\max_{T,F}(\Lambda(T,F)-3\textstyle\sum_{\mathfrak p\in T}\omega_{\mathfrak p})
       =4h_y+\Delta-R_{\rm clip}.
\]
In particular the correct gate is on \(h_y\), not on \(h\).

## Uniform counting with three moving ideal powers

Choose distinct fixed odd prime ideals \(\lambda_1,\lambda_2,\lambda_3\)
with norms \(q_i\), one for each of \(f_i=u,b,c\). Prescribe exact
orders \(j_i\ge2\) in the corresponding factors and impose
\(u\equiv\sqrt2\pmod2\) at the dyadic prime \(w\), so
\(v_w(D)=1\). Additional fixed compatible residue marks at other
primes are allowed provided they are locally squarefree or impose
fixed overflow (and are then omitted from the moving sieve). Each
specified exact order can be imposed by one class modulo
\(\lambda_i^{j_i+1}\), by CRT, because the coefficient two is a unit
at odd places. Let \(N_i=q_i^{j_i}\), \(N_{\min}=\min_i N_i\), and
let \(J\) be the base modulus, with norm \(Q_J\asymp\prod_iN_i\).
The three linear roots are distinct modulo every odd prime, so at
unmarked primes there are precisely three forbidden residue classes
modulo \(\mathfrak p^2\).

For any ideal \(J'\) of norm \(Q'\), the count in this strip and
any one coset modulo \(J'\) is
\[
 \frac{|I|X}{2\sqrt2\,Q'}+O_I(\log(2+X/Q')).
\]
Here uniformity in the coset and the ideal matters. The order is
norm-Euclidean (round the two coefficients of a quotient into
\([-1/2,1/2]\)), so choose a generator \(\alpha\) of \(J'\).
Using powers of the unit \(1+\sqrt2\), arrange
\(1\le |\alpha^-|<1+\sqrt2\), hence \(|\alpha^+|\asymp Q'\).
Write points in the coset as \(u_0+\alpha(m+n\sqrt2)\).
The minus interval gives a translated interval of bounded length for
\(m-n\sqrt2\); the plus interval restricts \(n\) to a block of length
\(X/(2\sqrt2|\alpha^+|)+O_I(1)\), with the first and last bounded
number of indices handled separately. Counting the integers in the
translated minus interval is counting a bounded number of fractional
intervals for \(n\sqrt2\). Its convergent denominators give blocks
with discrepancy \(O(1)\) uniformly in the initial index and shift:
on a block of convergent length the orbit is within one grid spacing
of a rotated uniform grid. The bounded partial quotients of
\(\sqrt2=[1;\overline 2]\) give at most two blocks at each length
and logarithmically many lengths. The displayed count follows,
including for short plus intervals.

For a fixed finite set of unmarked prime ideals, CRT and this estimate
give the finite Euler product relative to the base coset. For the tail
\(N\mathfrak p>Y\), if \(\mathfrak p^2\mid f_i\) then
\((N\mathfrak p)^2N_i\le |N_{K/\mathbf Q}(f_i)|\ll_I X\).
In a single refined class, the nonzero difference of two strip points
has norm a multiple of \(Q_J(N\mathfrak p)^2\), so their first
embeddings are at least \(Q_J(N\mathfrak p)^2/|I|\) apart. The total
number removed is bounded by
\[
 O_I\left(\frac X{Q_J}\sum_{N\mathfrak p>Y}(N\mathfrak p)^{-2}
      +\sum_i\frac{\sqrt{X/N_i}}{\log(2+X/N_i)}\right).
\]
For the last bound, prime ideals of a quadratic field have norm a
rational prime or its square, at most two over each rational prime;
the elementary Chebyshev bound suffices. For example, assume
\(X/Q_J\to\infty\) and
\[
 \frac{Q_J}{\sqrt{X N_{\min}}\log(2+X/N_{\min})}\longrightarrow0.
\]
The tail is then arbitrarily small relative to \(X/Q_J\) after
sending \(Y\) to infinity. The Euler product is positive: odd norms
in this field are at least seven, and the sum of their inverse squares
converges. This proves positive relative density uniformly in these
moving cylinders, with no unspecified assertion of density among
all lattice points. The resulting points are squarefree at every
unmarked odd prime and none of the three legs is squarefree.

An optional quantitative bound takes \(G=X/Q_J\) and
\(Y=c\log(2+G)\) with a small fixed \(c\). The elementary logarithmic
Chebyshev sum bounds the combined norm of the unmarked square moduli
by \(G^{1/2}\). Summing the coset discrepancy over the allowed
classes costs \(O_I(G^{1/2}\log(2+G))\); the reciprocal-square tail
is \(O_I(G/\log(2+G))\), in addition to the three last terms above.
This estimate is uniform over the moving base cosets.

## The optimized price and the actual source cutoff

With just the dyadic condition among fixed marks, exact overflow gives
\[
 R_{\rm clip}=\log|N_{K/\mathbf Q}D|+\tfrac12\log2
                  -\sum_i(j_i-\tfrac32)\log q_i .
\]
At \(w\) the unfolded contribution is reduced by
\(\frac12\log2\); at each chosen odd ideal the unclipped exponent
\(2j_i\) is reduced to three. Any fixed additional allowed overflow
changes the formula by a fixed correction only. Since all three
factors have one large and one bounded positive embedding,
\(\log|N D|=3\log X+O_I(1)\). Taking integer orders with
\(N_i\asymp X^{1/5}(\log X)^\gamma\) for any fixed \(\gamma<2/5\)
satisfies the sieve limit above. This gives
\[
 R_{\rm clip}=\frac{12}{5}h_y-3\gamma\log h_y+O_I(1),\qquad
 M_F=\frac85h_y+3\gamma\log h_y+O_I(1).
\]
At \(\gamma=2/5\), choose a sufficiently small fixed \(c_0>0\)
and round each order down from
\(c_0X^{1/5}(\log X)^{2/5}\). The last tail term divided by
\(X/Q_J\) has an upper limit bounded by a constant times \(c_0^{5/2}\).
First fix \(c_0\) so this is below a quarter of the positive product
constant; then take \(Y\) large enough for the reciprocal-square term.
This gives a positive lower proportion (not the asymptotic Euler product)
also at the logarithmic endpoint and the correction
\(-\tfrac65\log h_y\) in the clipped radical.
This is a proved growth range, not a claim that the exponent is
optimal among all admissible points. The bound is strictly below
\((3+1/(t+1))h_y\) for every fixed source \(t\) once the points are
large enough.

The [pinned condition 260, lines 58–66](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L58-L66)
has parameters \((n,d,t,A)\), here \(n=3,d=2\) (there are four
forms). The hypothesis is
\(h_y>A(1+\log8)\). It is separately satisfied along these
families eventually for every fixed supplied \(A\). The optimized
inequality just derived does not use it as an assumption. No
condition-255 annihilator threshold is imported.

There is also a finite-information consequence on the same fibre.
Keep any fixed compatible finite cylinder and choose the three new
ideals outside it. One branch has fixed squarefree conditions at
unmarked primes and the other has the three growing prescribed orders.
Apply the two counts in the same fixed short relative plus interval
and the same short minus interval inside \(I\); then shrink the two
widths along a diagonal sequence of increasing \(X\). The normalized
real logarithms of all four coordinates can be made arbitrarily close
and all supplied finite marks agree, while the optimized scores differ
by \((3/5)h_y+3\gamma\log h_y+O_I(1)\). The price is not recovered
from those finite marks and close real readings. This does not claim
exact equality of the real coordinates, or different truth values of
the source inequality.

For a named finite example, take
\(u=8545052106297582+6042264289955411\sqrt2\).
Its small embedding lies in \((1/4,1/2)\); the selected split primes
are generated by \(5+2\sqrt2,5+\sqrt2,7+3\sqrt2\) on \(u,b,c\)
respectively, each of order two, with the conjugate primes units.
The exact cap has \(e^{2R_{\rm clip}}=2|ND|^2/(17\cdot23\cdot31)\).
This fixture is not asserted to exceed an unspecified source cutoff.

[Exact controls](../../computations/check_real_quadratic_joint_overflow.py)
check a nonrational fixture, its local orders and cap, and the exponent
bookkeeping. They do not prove the uniform sieve, which is the
argument above.
