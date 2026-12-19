# The varying divided pivot and its forced endpoint correction

Keep the actual normalized source chart of
[CP-361](ordinary-integral-schanuel-pivots.md) and the marked
fixed-word logarithm of [CP-365](marked-divided-logarithm.md).
Write $\eta^2-\eta-1=0$. Let the varying pointed divided inputs be $X=a-1$ and $B=b$
through degree six over $A=\mathbb Z[\eta,1/5]$, and put
$$
 Q=B-X-2X^2,\qquad F(W)=6W-\log(1+W),\qquad F(W)=Q.
$$
This computes the local nonpivot $W$ from the supplied data; it
does not generate the external source chart or prove a global
Schanuel statement.

## Uniform recursion on the same marked rows

Start $W_0=0$ and use
$$
 W_{k+1}=[Q+\log(1+W_k)-W_k]/5.
$$
The nonlinear polynomial $\log(1+W)-W$ has at least two pointed
factors in each monomial. If $Q$ begins in degree $d$,
then the iteration advances agreement by $d$ degrees. This
proves exactness after six passes, or three for order at least
two, over every $A$-algebra. Each pass uses the verified
fixed-word logarithm, rowwise arithmetic and the available
unit $1/5$. The scalar square preparation $X^2$ already fits
the scalar coefficient ideals in CP-365: its coefficients
are minus twice the quadratic log coefficients, clearing
each deficient quadratic coefficient. There is no stored $W$.

## Which existing arrows fail

For an old integer word map $T$ acting at every degree, let
$R_TW$ be the new multiplicative endpoint read, i.e.
$1+(R_TW)_i=\prod_j(1+W_j)^{T_{ij}}$. It satisfies
$\log(1+R_TW)=T\log(1+W)$. Thus the exact normalized-forcing
defect is $6(R_TW-TW)$. If the original *named* inputs
$X,B$ both move linearly, the defect is instead
$$
 2((TX)^2-T(X^2))+6(R_TW-TW).
$$
These are different tests. On the original line $X=B=s$ of
one supported cue, the old signed middle transposition sends
the cue to two negative outputs. The new endpoint at each
has $W'=(1+W)^{-1}-1$. The named $B$ correction has divided
degree-two coefficient 8, already nonzero modulo 3, even
though the normalized-$Q$ correction has later first degree.

Keeping the new endpoint requires the unique corrected
$Q'=TQ+6(R_TW-TW)$, and the corresponding correction to
$TB$ includes the displayed quadratic term. These corrected
arrows compose: they are the conjugates of $(X,W)\mapsto
(TX,R_TW)$ by the triangular, invertible pivot coordinates.
That proves coherence, not naturality for the old additive
input map. For the actual two-to-anchor merge the normalized
defect is exactly $6W_1W_2$. With order at least two, its first
degree through six is none at depth one, 6 at dyadic depth two,
5 at triadic depth two, and 4 at either depth three or higher.
For arbitrary pointed input it is none at depth one, 3 at
dyadic depth two, 2 at triadic depth two, and 2 at higher depth.
These sharp examples come directly from $6\binom{i+j}{i}$
on two marked basis inputs. The first pivot error has the
same degree because the new coefficient has unit multiplier 5.

## Ordinary poles versus the ordinary logarithm

At the actual unramified places over 2 and 3, for an ordinary integral supplied $Q$, let $d$ be the first degree with
nonzero residue at 2 or 3. The CP-361 ordinary pivot test gives
first pole in degree $pd$ (when $pd\le6$), with
$p[ s^{pd}]W\equiv q_d^p\pmod p$ for this chart. The
ordinary logarithm can have a different boundary. The formal
inverse $W=f(Q)$ has coefficients in powers one through six
$$
 (1/5,-1/250,13/18750,-53/375000,1481/46875000,
       -52709/7031250000).
$$
Substitution gives the coefficients of $6f(Q)-Q$:
$$
 (1/5,-3/125,13/3125,-53/62500,1481/7812500,-52709/1171875000).
$$
Thus the ordinary logarithm is integral through six at each
of 2 and 3 precisely when the linear coefficient of $Q$ is
divisible by that prime. If it is a unit, the first logarithm
pole is degree 4 at 2 (valuation minus two) and degree 6 at 3
(valuation minus one). The assertion follows by expansion:
after the linear coefficient is divisible, the contributions
from the denominators at these primes have enough linear
factors in degrees at most six. In particular every ordinary
order-at-least-two input gives an integral ordinary logarithm,
even when the pivot itself is not ordinary integral. This is
not recovery of the original ordinary pole.

The [exact checker](../../computations/check_varying_divided_pivot.py)
tests the round trip, endpoint composition, ordinary coefficients
and the first defect degree in six depths for each order regime.
