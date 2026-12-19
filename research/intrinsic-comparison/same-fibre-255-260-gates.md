# The exact shortest annihilator on the native positive fibre

Use the totally positive parameters of the
[quadratic](real-quadratic-joint-overflow.md) and
[cubic](real-cubic-two-deletion-places.md) comparisons, in their
actual field \(K\) of degree \(d\). Write \(b=u+1,\ c=2u+1\)
and \(y=(-2ub,uc,-b)\) for the primitive measured tail.
We compare the separate gates in the pinned Alpöge source,
not the validity of the general source theorems.

## Shortest field-linear direction

Let \(v=(u,b,u)\), \(w=(1,0,-2u)\).
The cross product \(v\times w=y\) is primitive at every finite
place: if \(b\) is not a unit then \(uc\equiv1\bmod b\)
is a unit there. At each finite place an integral two-row
minor of the matrix with columns \(v,w\) is a unit.
It follows for every \(t,s\in K\) that
\(\|tv+sw\|_{\mathfrak p}=\max(|t|_{\mathfrak p},|s|_{\mathfrak p})\):
one inequality is integrality of all the entries, the other
is the inverse of that unit minor. The same holds after field
extension, including ramified places. These two columns span
the full annihilator of \(y\).

If \(t\ne0\), normalize projectively to \(t=1\). Its middle
coordinate is \(b\) at each archimedean embedding, and its finite
maxima are at least one, so its height is at least \(h(b)\).
The vector \(v\) attains that height at all places. If \(t=0\),
the only projective direction is \(w\). Put
\[
  A_b=\frac1d\sum_\sigma\log(1+\sigma u),\qquad
  A_w=\frac1d\sum_\sigma\log\max(1,2\sigma u).
\]
The exact shortest nonzero annihilator height is
\(\rho_K(y)=\min(A_b,A_w)\), and \(h_y=A_b+A_w\):
indeed the real primitive tail maximum is
\((1+\sigma u)\max(1,2\sigma u)\) and the finite maxima are one.
Extension does not shorten this minimum in absolute-height
normalization, although field-degree and discriminant parameters
of the source gate are not invariant under changing fields.

The shortest directions are also rigid in these two actual
fields (not in arbitrary extensions). In the \(t=1\) branch,
if equality holds then the finite isometry forces \(s\in O_K\).
At a real embedding the inequalities
\(|u+s|\le u+1,\ |u-2us|\le u+1\) give
\(-\min(2u+1,1/(2u))\le s\le1\), hence
\(-5/3\le s\le1\) by splitting at \(u=1/3\).
A nonrational integer in either prime-degree field generates
it. In the quadratic case its conjugate gap is at least
\(\sqrt8>8/3\). In the cubic case its Vandermonde product
is at most \((8/3)^3/4=128/27<7=\sqrt{49}\), again impossible
by the integral index-discriminant formula. So \(s\) is a
rational integer, and the long embedding \(u\ge2\) forces
\(s>-1\). Both \(s=0,1\) realize the height \(A_b\).
Consequently when \(A_b<A_w\) there are exactly two shortest
directions in \(K\), \(v\) and \(v+w\); when \(A_w<A_b\) there
is just \(w\). Equality would give all three.

## The gates on the same row

Use the [pinned condition 255, lines 73–84](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L73-L84):
in dimension three take the three coordinate forms and their sum,
whose list height is zero and every three-element frame has unit
determinant. The exclusion of **all** nonzero field-linear covectors
of height at most the specified cutoff is exactly
\[
            \rho_K(y)>A_{255}(1+\log|\Delta_K|).
\]
The source also asks that \(h_y\) strictly exceed this cutoff,
which is automatic if the shortest-annihilator gate passes.
The [condition 260 gate](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L55-L66)
instead requires only \(h_y>A_{260}(1+\log|\Delta_K|)\).
Even on this same fibre, neither identifies the two supplied
constants.

For the comparison on the same forms, the finite-place minimum
of 255 is the same clipped radical \(R_{\rm clip}\) of the native
row. The required radical comparison there is
\(R_{\rm clip}\ge(1-\epsilon)h_y\), with
\(\epsilon=1/(t+1)\); the optimized 260 comparison is
\(R_{\rm clip}\ge (1-\epsilon)h_y+\Delta\), with
\(\Delta=h-h_y>0\) the real deletion loss on the named strips.
The independent CP388/CP393 estimates on the controlled
sieve families exceed both bounds for sufficiently large
points. Also \(A_b,A_w=(\log v)/d+O(1)\) with long embedding
\(v\). Thus every pair of fixed supplied source cutoffs
eventually passes simultaneously **on those same moving
families**, without invoking either general theorem.

The [published proof assembly for 255](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceTheoremEstimates/CCComputable.lean#L323-L345) chooses a concrete
constant at least \(2(t+1)C(3,4)+1=98304(t+1)+1\),
using the source’s [maximum definition](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/KappaConstants/FinitePlaceNumberField.lean#L23-L25)
and [\(C(n,q)=2(n+1)!q^{n+2}\)](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/AbcPolynomialMethod/SubspaceTheoremEstimates/Factorial2.lean#L10).
This is a lower bound for that chosen witness, not a necessity
bound on every possible constant. None of the named finite fixtures passes this explicit
source-chosen 255 threshold.
In particular a gate comparison at a supplied small integer
does not estimate the source's constants.

## A switch of shortest direction and the gap in the gates

On the named strips let \(v\) be the long embedding,
\(\tau\) run over the short embeddings and
\[
 T_{\rm ratio}=\frac{2v}{1+v}
          \prod_{\tau}\frac{\max(1,2\tau)}{1+\tau}.
\]
Then \(A_w-A_b=(1/d)\log T_{\rm ratio}\), so
\(h_y-2\rho_K(y)=|\log T_{\rm ratio}|/d\).
In the quadratic strip \(v-\tau\) is a positive even
multiple of \(\sqrt2\); with \(\tau<2/3\), the actual long
value exceeds 3. Thus \(2v/(1+v)>3/2\), and the short
factor is at least \(2/3\). The shortest direction is
attained by \(v=(u,b,u)\) in the column notation above,
with \(A_b<A_w\).

In the cubic strip the two short factors can both be near
\(2/3\) (both real arguments near \(1/2\)), giving
\(T_{\rm ratio}<1\) for large \(v\). In fixed short intervals
closer to the lower end \(1/4\), both factors are close to
\(4/5\), giving \(T_{\rm ratio}>1\) eventually. The
existing two-short-place sieve supplies both branches even
in a common compatible fixed finite cylinder (or in the
stated moving-order families). When \(T_{\rm ratio}<1\)
the sole shortest projective direction is the zero-middle
one; when \(T_{\rm ratio}>1\) the middle-coordinate
lower bound is sharp. A tie cannot occur for the actual
cubic inputs \(u\equiv2\bmod4\): the product of the selected
embeddings \(\sigma u>1/2\) is nonrational if there are one
or two, because the field is cyclic cubic and \(Nu\) is
rational. If all three are selected, the equality would
read \(8Nu=Nb\), impossible since \(Nb\) is odd.
The named cubic fixture is on the \(A_b<A_w\) branch.
For a second exact example in the same selected finite cylinder
take
\[
  u=17492419542+49012670404\theta+21812690388\theta^2,
  \qquad \theta=2\cos(2\pi/7).
\]
Its short places lie near \(0.4531,0.5075\), with \(A_w<A_b\).
As in CP393 the three split primes over 13 have exact order
two on their respective factors, the dyadic order is one,
and the remaining odd factors are squarefree. Both finite
cubic fixtures clear the same supplied integer gates \(3,1\)
for 260 and 255 respectively; their different minimizers do
not require different selected prime orders.

In fact the dyadic marks bound the gap uniformly.
For the quadratic \(Nu\) is a positive even integer, so
\(v>3\) and \(1<T_{\rm ratio}<8/5\).
For the cubic \(Nu\ge8\), since the dyadic prime is inert
and \(u\in2O_K\); hence \(v>18\). Each short factor is
in \([2/3,4/5)\), so \(16/19<T_{\rm ratio}<32/25\).
It follows that \(0<h_y-2\rho_K(y)<(\log(8/5))/2\) in
the quadratic and \(<(\log(32/25))/3\) in the cubic.
The upper bounds are sharp along the existing strips
by choosing short places tending to \(1/4\) or \(2/3\)
and long place tending to infinity. In the cubic the
infimum zero is approached by both short arguments
tending to \(\sqrt2-1\); no tie is needed.
The growing factor between the supplied gates is therefore
two, with a bounded real correction on these named strips.

For fixed short coordinates, write
\(C_b=\prod(1+\tau)\), \(C_w=\prod\max(1,2\tau)\)
and \(T_j=A_j(1+\log|\Delta_K|)\).
The exact long-coordinate thresholds are
\[
  \begin{split}
  255:\quad v&>\max(e^{dT_{255}}/C_b-1,\ e^{dT_{255}}/(2C_w)),\\
  260:\quad v&>(\sqrt{1+2e^{dT_{260}}/(C_b C_w)}-1)/2.
  \end{split}
\]
They follow by solving the positive monotone height expressions,
not by replacing the two independently defined source constants.

For a **common supplied** integer \(A\), the exact shortest
gate is equivalent to
\(h_y>2A(1+\log|\Delta_K|)+|\log T_{\rm ratio}|/d\).
Thus the named cubic fixture passes the strict 260 height
gate for \(A=2,3\) but fails the 255 gate for those supplied
values; both pass when \(A\le1\) (nonnegative integers).
This separation also occurs for arbitrarily large common
supplied \(A\): use the existing strips at
\(X=\exp(c d A(1+\log|\Delta_K|))\), \(1/2<c<1\).
Then \(h_y=2cA(1+\log|\Delta_K|)+O(1)\) and
\(\rho=cA(1+\log|\Delta_K|)+O(1)\). Sieve existence here
is exactly the already proved one on these strips.
The comparison separates two logical hypotheses, not two
outcomes of the claimed source theorems.

[Exact controls](../../computations/check_same_fibre_255_260_gates.py)
verify the annihilator identity and named quadratic/cubic gate
comparisons.
